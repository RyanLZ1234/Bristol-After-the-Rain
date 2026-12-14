"""Road survey in metres along College Green (negative) and Park Street.
Positive offsets are on the right looking uphill. Source is the same
triangulation as realm.py, including the raised level of Frogmore Bridge.
Run under Blender to record the road widths every quarter metre.
"""
from pathlib import Path
import math,json,csv
import numpy as np
from functools import lru_cache

ROOT=Path(__file__).resolve().parent
@lru_cache(None)
def route():
    c=json.loads((ROOT/'city.json').read_text(encoding='utf8'))
    a=np.array(c['college']);b=np.array(c['park'])
    assert np.linalg.norm(a[0,:2]-b[0,:2])<.03
    xyz=np.vstack((a[:0:-1],b))
    v=np.gradient(xyz[:,:2],axis=0)
    v=v/np.linalg.norm(v,axis=1)[:,None]
    return np.column_stack((xyz,v[:,1],-v[:,0])),len(a)-1

def cross(s):
    g,z=route()
    key=s+z
    if key<0 or key>len(g)-1:raise ValueError(s)
    i=min(math.floor(key),len(g)-2)
    t=key-i
    return tuple(a+(b-a)*t for a,b in zip(g[i],g[i+1]))

def world(s,d=0):
    x,y,z,dx,dy=cross(s)
    return float(x+d*dx),float(y+d*dy),float(z)
def local(x,y):
    g,z=route()
    u=x-g[:,0];v=y-g[:,1]
    i=np.argmin(u*u+v*v)
    s=i-z-u[i]*g[i,4]+v[i]*g[i,3]
    a,b,h,dx,dy=cross(max(-z,min(len(g)-z-1,s)))
    return float(s),float((x-a)*dx+(y-b)*dy)
def bounds():
    import parkbed
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    src=parkbed.land()
    trees={k:BVHTree.FromPolygons(src[k+'V'].tolist(),src[k+'F'].tolist(),all_triangles=True)
           for k in ['asphalt','deck']}
    down=Vector((0,0,-1))
    def edge(s,j):
        x,y,z,X,Y=cross(s)
        def on(d):
            p=Vector((x+d*j*X,y+d*j*Y,z+1.5))
            return any(tree.ray_cast(p,down,3.)[0] is not None for tree in trees.values())
        if not on(0):return 0.
        a=0
        for k in range(1,65):
            b=k*.25
            if not on(b):break
            a=b
        for i in range(8):
            d=(a+b)/2
            if on(d):a=d
            else:b=d
        return round(a,3)
    for s in np.arange(-205.,384.001,.25):
        yield s,*[round(float(k),4) for k in cross(s)],edge(s,-1),edge(s,1)

if __name__=='__main__':
    with (ROOT/'checks/road-sections.csv').open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f);w.writerow(['s','x','y','z','dx','dy','left','right'])
        w.writerows(bounds())
