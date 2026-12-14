"""A finer vehicle screen test. The coarse full-view test in verify.py
still runs on the whole project including names, plates and obstructions.
This test queries the real body/wheels/mirrors/driver triangles in isolation
to avoid small front occluders hiding a car in the heatmap.
"""
import bpy,os,sys,time,collections
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
sys.path.insert(0,os.getcwd())
def test(sc,views=(32,33,34),subdivision=7,visible=True):
    tree=[]
    for ob in bpy.data.collections['Transport  |  Bristol'].all_objects:
        if ob.type!='MESH':continue
        dg=bpy.context.evaluated_depsgraph_get()
        tree.append((ob.name,BVHTree.FromObject(ob,dg),ob.matrix_world.inverted(),np.array([ob.matrix_world@Vector(p) for p in ob.bound_box])))
    print('Vehicle shells',len(tree))
    for i in views:
        ob=next(m.camera for m in sc.timeline_markers if m.frame==i)
        rays=ob.data.view_frame(scene=sc)
        c=ob.matrix_world.translation;R=ob.matrix_world.to_3x3()
        spans=np.array([[r.x/-r.z,r.y/-r.z] for r in rays])
        left,low=spans.min(0);w,h=np.ptp(spans,axis=0)
        W,H=45*subdivision,25*subdivision
        a=np.full((H,W),80.)
        ids=np.zeros((H,W),'i')
        for j,(name,bvh,T,bb) in enumerate(tree,1):
            v=(bb-np.array(c))@np.array(R)
            z=-v[:,2]
            if max(z)<0 or min(z)>80:continue
            p=(v[:,:2]/np.maximum(.005,z[:,None])-np.array([left,low]))*np.array([W/w,H/h])
            u,b=np.floor(p.min(0)).astype(int)
            x,t=np.ceil(p.max(0)).astype(int)
            m=T.to_3x3()@R;loc=T@c
            for r in range(max(0,b),min(t,H)):
                for k in range(max(0,u),min(x,W)):
                    ray=m@Vector((left+(k+.5)/W*w,low+(r+.5)/H*h,-1))
                    hit,_,idx,d=bvh.ray_cast(loc,ray.normalized(),float(a[r,k]))
                    if hit is not None:
                        ids[r,k]=j;a[r,k]=d
        if visible:
            # Resolve only positive hits in the full scene. The deck, for
            # example, occludes samples on the street below the bridge.
            allcars=set(ob.name for ob in bpy.data.collections['Transport  |  Bristol'].all_objects)
            for r,k in zip(*np.where(ids)):
                ray=R@Vector((left+(k+.5)/W*w,low+(r+.5)/H*h,-1))
                hit,p,n,idx,obj,t=sc.ray_cast(dg,c,ray.normalized(),distance=80)
                if not hit or obj.original.name not in allcars:a[r,k]=80.;ids[r,k]=0
        live=np.unique(ids[ids>0])
        count=np.count_nonzero(ids);middle=np.count_nonzero(ids[H//5:4*H//5,W//5:4*W//5])
        print('Frame',i,'occupied',count,'of',W*H,'centre',middle,'of',W*H*9//25,'nearest',round(float(a.min()),2))
        for index in live:
            v,u=np.where(ids==index)
            print('  ',tree[index-1][0],len(v),np.array([u.min()/W,u.max()/W,1-v.max()/H,1-v.min()/H]).round(3).tolist())
if __name__=='__main__':test(bpy.context.scene)
