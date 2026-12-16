"""Lower Woodland Road: test the actual saved entrance treads against terrain."""
from pathlib import Path
import sys,os
sys.path.insert(0,os.getcwd())
import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from wood_side import pavement,route,HOUSES,ceil,floor_z
from math import sin,cos

def test():
    c=route('Woodland Road')
    nstep=npoint=0;covered=[];missing=[];peak=-100.
    deps=bpy.context.evaluated_depsgraph_get()
    for j,(i,k,turn,a,b,depth,z,s) in enumerate(HOUSES):
        obj=bpy.data.objects['Woodland steps / '+str(i)+' / '+str(j)]
        tree=BVHTree.FromObject(obj,deps)
        base=pavement(c,s);rise=z-base-.018
        n=max(2,ceil(rise/.176))
        start=6.681
        run=min(depth-start-.866,.348*n)
        L=run/n
        X,Y,_=c.world((s,-start));u=cos(c.yaw(s));v=sin(c.yaw(s))
        for ix in range(n):
            height=z-.018-rise*(n-ix-1)/n
            nstep+=1
            for x in (-.759,-.583,-.41,-.14,.02,.294,.411,.583,.759):
                # Measure the visible tread immediately before the next
                # nosing, including its 31 mm projection and return.
                for y in (ix*L+.014,ix*L+.5*L,(ix+1)*L-.045):
                    a=X+x*u-y*v;b=Y+y*u+x*v
                    point=Vector((a,b,height+.7))-obj.location
                    h=tree.ray_cast(point,(0.,0.,-1.),1.04)[0]
                    npoint+=1
                    if h is None or not -.006<=(h.z+obj.location.z-height)<=.003:
                        missing.append([j,ix,round(x,3),round(y,3),None if h is None else round(h.z+obj.location.z-height,3)])
                    dz=floor_z(a,b)-height
                    peak=max(peak,dz)
                    if dz>-.012:covered.append((j,ix,round(x,3),round(y,3),round(dz,3)))
    print('Woodland test',len(HOUSES),'flights',nstep,'treads',npoint,'samples',flush=True)
    print('Top missing',len(missing),missing[:7],flush=True)
    print('Terrain high',len(covered),'peak',round(peak,4),covered[:6],flush=True)
    assert not missing and not covered
if __name__=='__main__':test()
