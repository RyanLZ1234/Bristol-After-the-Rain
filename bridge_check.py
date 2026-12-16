"""Multi-level walk through the saved Park Street viaduct.
Blender in background, new process. Approximated flight cuts are checked
against actual geometry, including nosings, street actors and the lower sky.
Estimates are not a stair design. Coordinates are project metres AOD.
"""
import os,sys,math,bpy,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from collections import Counter
from pathlib import Path
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bridge_grade as g
import viaduct as v
def path():
    w=g.WEST;e=g.EAST;a=g.WEST_TOP;b=g.EAST_TOP
    # Lower road is traversed on the south pavement. Cross on the far
    # side of the portal, outside the protective kerbed island.
    ctrl=[(16.68,6.332,g.street(16.68)),(g.WEST_X,6.822,a),(g.WEST_X,8.977,a),
        (g.WEST_X,16.068,g.WEST_MID),(g.WEST_X,17.08,g.WEST_MID),(22.565,17.08,g.WEST_MID),
        (22.565,16.068,g.WEST_MID),(22.565,11.917,g.WEST_LOW),(22.565,10.947,g.WEST_LOW),
        (23.586,10.947,g.WEST_LOW),(24.864,10.947,w),(27.516,10.947,w),
        (27.722,8.691,13.28),(28.20,0.,12.911),(28.755,-9.277,12.479),
        (28.839,-9.773,12.478),(30.202,-9.838,12.371),(33.73,-9.824,12.448),
        (35.265,-9.869,12.69),(35.47,-9.895,e),(37.137,-9.781,e),
        (37.137,-10.368,e),(37.137,-14.822,g.EAST_MID),(37.137,-15.801,g.EAST_MID),
        (g.EAST_X,-15.801,g.EAST_MID),(g.EAST_X,-14.822,g.EAST_MID),(g.EAST_X,-8.977,b),
        (g.EAST_X,-6.29,b),(34.114,-6.116,g.street(34.114)),(28.1,-6.417,g.street(28.1)),
        (24.59,-6.31,g.street(24.59)),
        (20.32,-6.364,g.street(20.32)),(16.68,-6.306,g.street(16.68)),(16.68,-4.4,18.03),
        (16.68,4.68,18.03),(16.68,6.332,g.street(16.68))]
    pts=np.array(ctrl);ret=[pts[0]]
    for p,q,r in zip(pts,pts[1:],pts[2:]):
        u=p-q;t=r-q
        if np.dot(u[:2],t[:2])<-.96*np.linalg.norm(u[:2])*np.linalg.norm(t[:2]):
            ret.append(q);continue
        a=q+u*min(.341,.462/np.linalg.norm(u[:2]))
        b=q+t*min(.341,.462/np.linalg.norm(t[:2]))
        for f in np.linspace(0,1,17):ret.append(a*(1-f)**2+2*q*f*(1-f)+b*f*f)
    ret.append(pts[-1])
    return np.array(ret)
def resample(points,spacing=.047):
    w=np.hypot(*np.diff(points[:,:2],axis=0).T)
    lengths=np.r_[0,w.cumsum()]
    u=np.linspace(0,lengths[-1],int(math.ceil(lengths[-1]/spacing))+1)
    return np.stack([np.interp(u,lengths,c) for c in points.T],1),u
def run(strict=False,route_only=False):
    sc=bpy.context.scene
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get()
    down=Vector((0.,0.,-1.));up=-down
    beds=[]
    for obj in sc.objects:
        if obj.type!='MESH' or not ('National Grid' in obj.name or obj.name.startswith('Pennant granite  |') or
                'granite edging' in obj.name or v.WALK in [c.name for c in obj.users_collection]):continue
        mat=obj.matrix_world
        a=np.array([mat@Vector(k) for k in obj.bound_box])
        beds.append((obj.name,a.min(0),a.max(0),BVHTree.FromObject(obj,dg),mat.inverted()))
    def level(x,y,h):
        origin=Vector(g.world(x,y,h+.46))
        X,Y,Z=origin
        result=[]
        for name,a,b,bvh,iv in beds:
            if a[0]<=X<=b[0] and a[1]<=Y<=b[1] and b[2]>=Z-1.02 and a[2]<=Z:
                p,n,i,d=bvh.ray_cast(iv@origin,down,1.02)
                if p is not None:result.append((Z-d,name))
        return max(result,default=(float('nan'),'missing'))
    pts,u=resample(path())
    route=[];errs=[];hits=Counter()
    for i,(x,y,h) in enumerate(pts):
        z,o=level(x,y,h)
        if not math.isfinite(z) or abs(h-z)>.293:errs.append((i,*np.round([x,y,h,z],3),o))
        hits[o]+=1
        route.append(g.world(x,y,z))
    route=np.array(route)
    if route_only:
        if errs:raise RuntimeError(errs[:3])
        return route,u[-1]
    print('Bridge route',len(pts),'sampled positions',round(u[-1],3),'m','range',np.nanmin(route[:,2]),np.nanmax(route[:,2]))
    print('Surface count',len(hits),'gaps',len(errs),'examples',str(errs[:3]))
    high=np.where(abs(np.diff(route[:,2]))>.222)[0]
    print('Jumps',len(high),[(j,np.round(pts[j,:2],3).tolist(),np.round(route[j:j+2,2],3).tolist()) for j in high[:6]])
    def ray(pos,vec,L):
        hit,q,n,k,obj,m=sc.ray_cast(dg,Vector(pos),vec,distance=L)
        return (obj.name,q.z) if hit else (None,None)
    offsets=[(0,0)]+[(.194*math.cos(i*math.pi/4),.194*math.sin(i*math.pi/4)) for i in range(8)]
    obstruction=Counter();first={};contact=[];total=0
    for i,(X,Y,Z) in enumerate(route):
        if not np.isfinite(Z):continue
        for dx,dy in offsets:
            total+=1
            name,z=ray((X+dx,Y+dy,Z+.253),up,1.626)
            if name is not None:
                obstruction[name]+=1
                if name not in first:first[name]=[i,round(float(u[i]),3),np.round(pts[i,:2],3).tolist(),round(z-Z,3)]
        if i%2==0:
            name,z=ray((X,Y,Z+.346),down,.621)
            if not name or abs(z-Z)>.035:contact.append((i,round(float(u[i]),2),name,round(z-Z,3) if name else 'gap'))
    print('Body clearance',total,'blocked',sum(obstruction.values()))
    for k,n in obstruction.most_common(18):print(k,n,first[k])
    print('Foot support',math.ceil(len(pts)/2),'other hits',len(contact),contact[:5])
    tread=[];count=0;peak=0.
    for name,(x0,y0,x1,y1,z0,z1,n,width) in g.FLIGHTS.items():
        ux=x1-x0;uy=y1-y0;L=math.hypot(ux,uy)
        for j in range(n):
            expected=z0+(z1-z0)*(j+1)/n
            for t in [.17,.52,.82]:
                for lateral in [-.314,0.,.314]:
                    X=x0+ux*(j+t)/n+lateral*uy/L
                    Y=y0+uy*(j+t)/n-lateral*ux/L
                    hit,h=ray(g.world(X,Y,expected+.461),down,.669)
                    delta=abs(h-expected) if hit else float('inf')
                    peak=max(peak,delta);count+=1
                    if delta>.007:tread.append((name,j,hit,round(delta,4)))
    print('Tread contact',count,'worst (mm)',round(peak*1000,3),'misses',len(tread),tread[:5])
    top=[];bottom=[]
    for y in np.linspace(-8.913,8.913,79):
        for x in np.linspace(30.28,33.28,13)-.045*y:
            z0,t=level(x,y,13.018 if y>0 else 12.718)
            name,z=ray(g.world(x,y,z0+.15),up,8.71)
            top.append((z-z0 if z else -1,name,float(x),float(y)))
            q,r=level(x,y,18.41);bottom.append(q)
    print('Under-road rays',len(top),'minimum clearance (m)',min(top),'upper deck',min(bottom),max(bottom))
    if strict:
        assert not (errs or high.size or obstruction or contact or tread)
        assert min(top)[0]>4.04 and min(bottom)>17.9
    return route,u[-1]
if __name__=='__main__':run('--strict' in sys.argv)
