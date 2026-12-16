"""Compare the saved solid tops to their substrate. No timing or engine limits."""
import bpy,numpy as np,os,sys,csv
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from pathlib import Path
sys.path.insert(0,os.getcwd())
from park_flags import DEPOT
from paving_stone import level,DOWN
def flagtest(tag,george=False):
    if george:from george_pave import ARCHIVE,COURSES,sd,xy,shelf
    else:
        from park_flags import ARCHIVE,COURSES
        from park_grade import sd,xy
    bpy.context.view_layer.update()
    faults=[];total=np.zeros(5,int)
    D=np.load(ARCHIVE)
    for k,label in COURSES.items():
        inds=[];verts=[]
        for o in bpy.context.scene.objects:
            if o.type!='MESH' or not o.name.startswith('Flags • '+label):continue
            v=np.empty((len(o.data.vertices),3),'f')
            o.data.vertices.foreach_get('co',v.ravel())
            M=np.array(o.matrix_world)
            v=v@M[:3,:3].T+M[:3,3]
            f=np.empty((len(o.data.loop_triangles),3),'i')
            o.data.loop_triangles.foreach_get('vertices',f.ravel())
            p,q,r=v[f].transpose(1,0,2)
            a,b,c=np.cross(q-p,r-p).T
            f=f[c>.71*np.hypot(a,b)+1.e-9]
            inds.extend((f+len(verts)).tolist());verts.extend(v.tolist())
        if not inds:raise RuntimeError(("Missing flags",label))
        tree=BVHTree.FromPolygons(verts,inds,all_triangles=True)
        data=D['P'+str(k)];V=D['V'+str(k)]
        count=np.zeros(5,int)
        for j,(i,n,f,A) in enumerate(data):
            ring=V[int(i):int(i+n)]
            s,d=ring.mean(axis=0)
            H=shelf(s,d) if george else sd((s,d))[2]+.127
            if H is None:raise RuntimeError(("Missing base",label,j))
            U=ring-[s,d]
            m=(U+np.roll(U,1,axis=0))*.5
            points=np.concatenate(([[s,d]],U*.713+[s,d],m*.823+[s,d],m*.417+[s,d]))
            if f==0:points=points[:5]
            found=[]
            for a,b in points:
                x,y=xy(a,b);base=level(x,y,H,DEPOT)
                if base is None:continue
                hit=tree.ray_cast(Vector((x,y,H+.69)),DOWN,1.38)[0]
                if hit is not None:found.append((hit.z-base)*1000)
            count[0]+=1;count[1]+=len(found)
            if not found or min(found)<.23 or max(found)>21.:
                m,M=(min(found),max(found)) if found else (-999.,-999.)
                count[2]+=int(not found)
                count[3]+=int(bool(found) and m<.23);count[4]+=int(bool(found) and M>21.)
                faults.append((k,j,int(f),round(s,4),round(d,4),round(m,3),round(M,3),len(found)))
        print('FLAGS',k,count.tolist(),flush=True);total+=count
    print('FLAGS TOTAL stone, hits, missing, low, proud',total.tolist(),flush=True)
    target=Path('checks')/(tag+('-george-paving.csv' if george else '-paving.csv'))
    with target.open('w',encoding='utf-8',newline='')as fp:
        w=csv.writer(fp)
        w.writerow(['key','number','type','station_m','offset_m','lowest_mm','highest_mm','samples']);w.writerows(faults)
def villas(tag):
    # The villas flags, unlike Georgian & Park, are drawn in a bent strip.
    # Every finished block ends in one cap polygon. Sample that exact cap
    # independent of the random layout generator and its initial seed.
    import george_grade as gg
    dest=Path('checks')/(tag+'-villas-paving.csv')
    with dest.open('w',encoding='utf-8',newline='') as fp:
        writer=csv.writer(fp)
        writer.writerow(['name','piece','t','w','lowest_mm','highest_mm','hits'])
        for label,keys in [('Flags • Brandon Villas',DEPOT),('Sets • Charlotte gutter',('asphalt',))]:
            count=hits=bad=0
            for o in bpy.context.scene.objects:
                if o.type!='MESH' or not o.name.startswith(label):continue
                v=np.empty((len(o.data.vertices),3),'f')
                o.data.vertices.foreach_get('co',v.ravel())
                M=np.array(o.matrix_world)
                v=v@M[:3,:3].T+M[:3,3]
                n=0
                for p in o.data.polygons:
                    if not all(i%3==2 for i in p.vertices):continue
                    q=v[list(p.vertices)]
                    centre=q.mean(0);n+=1
                    darts=np.r_[centre[None,:],centre*.27+q*.73]
                    gap=[]
                    for x,y,z in darts:
                        base=level(x,y,z,keys)
                        if base is not None:gap.append((z-base)*1000.)
                    count+=1;hits+=len(gap)
                    if len(gap)<len(darts) or min(gap)<.2 or max(gap)>21.:
                        t,w=gg.frame_pts(centre)
                        bad+=1
                        writer.writerow([label,count,round(t,4),round(w,4),round(min(gap,default=-99.),4),round(max(gap,default=-99.),4),len(gap)])
                if n!=o['Sett count']:raise AssertionError((n,o['Sett count']))
            print('VILLAS',label,count,hits,bad,flush=True)
if __name__=='__main__':
    flagtest(sys.argv[-1]);flagtest(sys.argv[-1],True)
    villas(sys.argv[-1])
