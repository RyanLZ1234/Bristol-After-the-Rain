"""Query the *triangulated* footway, including individual junction slopes.
This uses the same adjusted terrain as realm.py, from parkbed.land(). Shared
coordinate convention and the one local court correction. No XY proxies."""
from functools import lru_cache
import numpy as np
import os
import kit
from mathutils import Vector
from mathutils.bvhtree import BVHTree

@lru_cache(None)
def tiles():
    import folk
    import parkbed
    p=parkbed.land()
    source=[]
    for name in ('paving','college','concrete','deckside','asphalt','deck','grass'):
        v=p[name+'V']
        f=p[name+'F']
        if name in ('paving','concrete','grass'):v=folk.apron(v)
        source.append((name,BVHTree.FromPolygons(v.tolist(),f.tolist(),all_triangles=True)))
    return source
def world(x,y,z=0):
    top=Vector((x,y,max(130,z+30)))
    down=Vector((0,0,-1))
    for name,s in tiles():
        pt=s.ray_cast(top,down,300)[0]
        if pt is not None:return pt.z
    return kit.ground(x,y)
def here(x,y):
    T=kit._stack[-1]
    p=T@Vector((x,y,0))
    return world(*p)-p.z
def test():
    from terrace_plan import TERRACE
    from kit import frame,roadheight,atan2
    for idx in [277783063,186312035,190054096,190054101,190054107]:
        p=TERRACE[idx][-1]
        x,y=p[0];a,b=p[1]
        z=roadheight((x+a)/2,(y+b)/2)+.132
        with frame(x,y,z,atan2(b-y,a-x)):
            print(idx,round(z,3),[round(here(i,-.73),3) for i in range(9)])
            if idx==277783063:
                print('rail levels',[round(here(8.73,i),3) for i in range(29)])
            if idx==186312035:
                print('cove levels',[round(here(-.42,i),3) for i in range(22)])
if __name__=='__main__':test()
