"""Reopen a saved city and check the road overlays against the saved road.

Blender -b <file> -P road_qa.py -- <name>
Pixel distances are to the nearest projected pigmented triangle in the right
class, excluding traffic and texture wear. Measurements used for fitting.
"""
import sys,os,csv,math,collections
from pathlib import Path
import bpy,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0,os.path.dirname(__file__))
from road_survey import READINGS,origin,rotation
from road_skin import local,COURSE,FILM,STUD,clip,box2,bins,signed
sc=bpy.context.scene
tag=sys.argv[-1] if '--' in sys.argv else 'temp'
outdir=Path(__file__).parent/'checks'
def mesh(o):
    v=np.empty(3*len(o.data.vertices),'f')
    o.data.vertices.foreach_get('co',v)
    T=np.array(o.matrix_world)
    v=v.reshape(-1,3)@T[:3,:3].T+T[:3,3]
    f=np.empty(3*len(o.data.loop_triangles),'i')
    m=np.empty(len(o.data.loop_triangles),'i')
    o.data.loop_triangles.foreach_get('vertices',f)
    o.data.loop_triangles.foreach_get('material_index',m)
    return v,f.reshape(-1,3),m
def floor_index():
    v=[];f=[]
    for o in sc.objects:
        if not o.name.startswith(('Asphalt   •','Deck   •')):continue
        x,t,_=mesh(o);f.extend((t+len(v)).tolist());v.extend(x.tolist())
    return BVHTree.FromPolygons(v,f,all_triangles=True)
def nearest(tris,p):
    # Vectorised closest point in screen space. Pixel pitch is isotropic.
    t=tris-np.array(p)
    dt=t[:,[1,2,0]]-t
    c=t[:,:,0]*dt[:,:,1]-t[:,:,1]*dt[:,:,0]
    if (((c>=0).all(1))|((c<=0).all(1))).any():return 0.
    a=-(dt*t).sum(2)/(dt**2).sum(2).clip(1e-10,None)
    v=t+a.clip(0,1)[:,:,None]*dt
    return float(np.sqrt((v**2).sum(2).min()))
def cellgroup(name,material,s,d):
    if not -90<s<-21:return None
    m=material.lower()
    if 'cab rank' in m:
        from road_paint import TAXI
        if d>TAXI(s)+.069:return 'legend'
    if 'stop paint' in m:
        if s<-51.8 and d>-2.86:return 'legend'
    if 'white' in m and -1.1<d<1.9:return 'centre'
    if not ('ochre' in m or 'restricted' in m or 'stop cage' in m or 'cab rank' in m):return None
    if s<-51.8:
        if d<-3.55:return 'yellow'
        if d<-.9:return 'taxi'
    elif -2.295<d<-.99:return 'red'
    return None

def overlap(ledger,k,polygon):
    # Find previously emitted triangles on the same level with a positive
    # overlap. Ignore sub-mm precision seams and shared corners.
    b=box2(polygon);x,y,u,v=b;over=0.
    visited=set()
    for ij in bins(b):
        cell=ledger[k,ij]
        for rect,other in cell:
            if id(other) in visited:continue
            visited.add(id(other))
            if rect[0]>=u or rect[1]>=v or rect[2]<=x or rect[3]<=y:continue
            q=other
            for a,c in zip(polygon,polygon[1:]+polygon[:1]):
                q=clip(q,(a[1]-c[1],c[0]-a[0],a[0]*c[1]-c[0]*a[1]))
                if len(q)<3:break
            if len(q)>=3:
                over+=abs(sum(signed(q[0],a,c) for a,c in zip(q[1:],q[2:])))*.5
        cell.append((b,polygon))
    return over

def audit():
    road=floor_index();down=Vector((0,0,-1));inventory=[]
    refs=collections.defaultdict(list);ledger=collections.defaultdict(list)
    issues=[];overlaps=[];total=0
    for obj in sc.objects:
        name=obj.name;old=name.startswith(('White lines •','Crossing approaches  |'))
        if not (old or name.startswith('Inlay •')):continue
        points,faces,mat=mesh(obj)
        if not len(faces):continue
        v=(points-np.asarray(origin))@np.asarray(rotation)
        screen=np.column_stack((640.-3581.3523*v[:,0]/v[:,2],853.5+3581.3523*v[:,1]/v[:,2]))
        for i,material in enumerate(obj.data.materials):
            todo=faces[mat==i]
            if not len(todo):continue
            triangles=points[todo];cg=triangles.mean(axis=1)
            for j in np.where((cg[:,0]<-105.)&(cg[:,0]>-160.)&(cg[:,1]<-141.)&(cg[:,1]>-210.))[0]:
                if np.any(v[todo[j],2]>-2.):continue
                group=cellgroup(name,material.name,*local(*cg[j,:2]))
                if group:refs[group].append(screen[todo[j]])
            if old:continue
            total+=len(todo)
            family=material.get('surface_family')
            height=COURSE if family.startswith('asphalt') else STUD if 'inset square' in material.name else FILM
            vec=np.cross(triangles[:,1]-triangles[:,0],triangles[:,2]-triangles[:,0])
            bad=np.count_nonzero(vec[:,2]<=1e-10)
            if bad:issues.append((name,'inverted',bad))
            area=vec[:,2].sum()*.5
            residual=[];gaps=0;over=0.;peak=0.
            for centre,tri in zip(cg,triangles.tolist()):
                hit=road.ray_cast(Vector((centre[0],centre[1],centre[2]+.1)),down,.25)[0]
                if hit is None:gaps+=1
                else:residual.append(centre[2]-hit.z-height)
                shared=overlap(ledger,height,[p[:2] for p in tri])
                over+=shared;peak=max(peak,shared)
                if shared>.00001:
                    overlaps.append((name,material.name,round(shared,6),*np.round(local(*centre[:2]),4)))
            deviation=max(map(abs,residual),default=0.)
            if gaps or deviation>.00027:issues.append((name,material.name,gaps,round(deviation,6)))
            inventory.append([name,material.name,len(todo),round(area,5),height,
                  round(deviation*1000,4),gaps,bad,round(over,6),round(peak,6)])
    for ext,fields,rows in [('inlays','object material samples area_m2 lift_m max_error_mm missed negative overlaps_m2 largest_m2',inventory),
                         ('joins','object material overlap_m2 station offset',overlaps)]:
        with (outdir/(tag+'-'+ext+'.csv')).open('w',encoding='utf-8-sig',newline='') as fd:
            w=csv.writer(fd);w.writerow(fields.split());w.writerows(rows)
    print('Road contact',total,'triangles',len(inventory),'groups',flush=True)
    if inventory:
        print('   support error max mm',max(row[5] for row in inventory),'gaps',sum(row[6] for row in inventory),
              'inverted',sum(row[7] for row in inventory),'overlap m2',round(sum(row[8] for row in inventory),6))
        print('   intersections above 10 mm2',len(overlaps),'largest',sorted(overlaps,key=lambda x:-x[2])[:4])
        print('   contact errors',issues[:4])
    rows=[];stats=collections.defaultdict(list)
    for kind,parts in [('yellow',['outer yellow','inner yellow']),('taxi',['taxi seam']),
                       ('red',['red edge']),('centre',['centre start','centre finish','centre tangent','centre middle'])]:
        tris=np.asarray(refs[kind])
        if not len(tris):raise RuntimeError('Missing reference class '+kind)
        for part in parts:
            for x,y in READINGS[part]:
                err=nearest(tris,(x,y+1180))
                rows.append([kind,part,x,y+1180,round(err,2)])
                stats[kind].append(err);stats['overall'].append(err)
    for key,values in stats.items():
        print('   nearest projected surface',key,len(values),'mean, median, p90, max px',np.round([np.mean(values),*np.percentile(values,[50,90,100])],2))
    with (outdir/(tag+'-projected.csv')).open('w',encoding='utf-8-sig',newline='') as fd:
        w=csv.writer(fd);w.writerow(['type','observation','u','v','to_ink_px']);w.writerows(rows)
    if issues:raise ValueError('Road inlay check',issues[:5])
if __name__=='__main__':audit()
