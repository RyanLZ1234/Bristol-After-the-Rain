"""Regression gate for the five flights between Park Row and Woodland Road.
Run in Blender on the saved project. All values in metres. The route tests
clearance in the saved scene including people and planted objects, then
compares every tread against the procedural schedule. Not an access survey.
"""
import bpy,sys,os,math
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import parkbed as geo, campus_grade as cg
from campus_steps import FLOOR
def run(strict=False,route_only=False):
    s=bpy.context.scene
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get()
    down=Vector((0.,0.,-1.))
    floors=[]
    for ob in s.objects:
        if ob.type!='MESH':continue
        mesh=ob.data
        if not (FLOOR in [c.name for c in ob.users_collection] or 'National Grid' in ob.name):continue
        x=ob.matrix_world
        corners=np.array([x@Vector(p) for p in ob.bound_box])
        lo,hi=corners.min(0),corners.max(0)
        floors.append((ob.name,lo,hi,BVHTree.FromObject(ob,dg),x.inverted()))
    assert floors
    def ground(x,y):
        p,q=geo.world(x,y)
        results=[]
        for obj,lo,hi,bv,m in floors:
            if lo[0]<=p<=hi[0] and lo[1]<=q<=hi[1]:
                point,normal,f,d=bv.ray_cast(m@Vector((p,q,120)),down,150)
                if point is not None:results.append((120-d,obj))
        if not results:raise ValueError(('gap',x,y))
        return max(results)
    if route_only:
        # Equal chainage, about 20 samples per metre. Retain actual AOD
        # levels from the saved project, including the heel of each step.
        path=np.asarray(cg.ROUTE)
        span=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
        u=np.linspace(0,span[-1],round(span[-1]*20)+1)
        pts=np.stack([np.interp(u,span,a) for a in path.T],axis=1)
        track=[[float(t) for t in (*geo.world(x,y),ground(x,y)[0])] for x,y in pts]
        return track,float(span[-1])
    errors=[];fail=[];num=0
    def flag(kind,*values):
        fail.append(kind)
        if len(fail)<18:print('ISSUE',kind,*values)
    for j,(a,b,z0,z1,n,l,r) in enumerate(cg.X_FLIGHTS+[cg.Y_FLIGHT]):
        local=[]
        for k in range(n):
            u=a+(k+.5)*(b-a)/n;expected=z0+(z1-z0)*k/n
            num+=1
            for v in np.linspace(l+.069,r-.069,11):
                x,y=(u,v) if j<4 else (v,u)
                z,obj=ground(x,y)
                if abs(z-expected)>.012:flag('tread',j+1,k+1,round(x,3),round(y,3),round(z-expected,4),obj)
                local.append(abs(z-expected))
        errors.extend(local)
        print('Flight',j+1,'n',n,'drop',round(z0-z1,3),'tread max',round(max(local),4))
    prev=None;stride=[];eye=[];length=0;blocks={};points=0;step=[]
    for p,q in zip(cg.ROUTE,cg.ROUTE[1:]):
        distance=math.dist(p,q);length+=distance
        nx=(q[1]-p[1])/distance;ny=(p[0]-q[0])/distance
        for t in np.linspace(0,1,math.ceil(distance/.057),endpoint=False):
            x=p[0]+(q[0]-p[0])*t;y=p[1]+(q[1]-p[1])*t
            z,obj=ground(x,y)
            points+=1;eye.append(z)
            if prev is not None:
                rise=z-prev
                stride.append(abs(rise))
                if abs(rise)>.106:step.append(round(rise,3))
                if abs(rise)>.191:flag('stride',round(x,3),round(y,3),round(rise,3),obj)
            prev=z
            for offset in [0.,-.255,.255,-.127,.127]:
                X,Y=x+nx*offset,y+ny*offset
                P,Q=geo.world(X,Y)
                hit,pt,no,ix,o,m=s.ray_cast(dg,Vector((P,Q,z+1.898)),down,distance=1.664)
                if hit:
                    if o.name not in blocks:flag('body',round(X,3),round(Y,3),round(pt.z-z,3),o.name)
                    blocks[o.name]=blocks.get(o.name,0)+1
    print('Flight check',num,'steps',len(errors),'footing checks, max delta',round(max(errors),4))
    print('Path',round(length,2),'m',points,'positions',points*5,'clearance samples',round(min(eye),3),'to',round(max(eye),3),'AOD')
    print('Stride max',round(max(stride),4),'rises >.106',len(step), 'up',sum(i>0 for i in step),'down',sum(i<0 for i in step))
    print('Blocked by',blocks)
    print('Issues',len(fail))
    if strict:assert not fail
    return not fail
if __name__=='__main__':run('--strict' in sys.argv)
