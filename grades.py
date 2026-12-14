"""Street-relative, metre-scale attributes on the original polygon meshes.
Never displace the road triangles. The bridge deck replaces the DTM close
to the route. Negative/positive offsets follow the left/right of the walk.
"""
import numpy as np
import functools

@functools.lru_cache(None)
def fields():
    from kit import city
    from mathutils.kdtree import KDTree
    curve=np.asarray(city['college'][:0:-1]+city['park'],dtype='f')[:,:3]
    d=np.gradient(curve,axis=0)
    d/=np.maximum(np.linalg.norm(d[:,:2],axis=1)[:,None],.0001)
    tree=KDTree(len(curve))
    for i,a in enumerate(curve):
        tree.insert((a[0],a[1],0),i)
    tree.balance()
    # A 1 m lookup accelerates the millions of coplanar box vertices.
    west,south=np.floor(curve[:,:2].min(axis=0)-31).astype(int)
    east,north=np.ceil(curve[:,:2].max(axis=0)+31).astype(int)
    lut=np.fromiter((tree.find((x,y,0))[1] for y in range(south,north+1)
        for x in range(west,east+1)),dtype=np.int32).reshape(north-south+1,east-west+1)
    return curve,d,lut,west,south

def add(data,v):
    m={k.get('surface_family') for k in data.materials}
    street=any(str(k).split('.')[0] in ('asphalt','marking','paving') for k in m)
    masonry=any(str(k).startswith('stone') for k in m) or bool(m.intersection(('render','brick','trim','flaking')))
    if not (street or masonry):return
    from kit import _G
    x,y=v[:,0],v[:,1]
    curve,d,lut,x0,y0=fields()
    ix=np.rint(x-x0).astype('i').clip(0,lut.shape[1]-1)
    iy=np.rint(y-y0).astype('i').clip(0,lut.shape[0]-1)
    pt=lut[iy,ix]
    a=curve[pt];u=d[pt];dx=x-a[:,0];dy=y-a[:,1]
    if street:
        lateral=dx*u[:,1]-dy*u[:,0]
        attr=data.attributes.new('Signed offset / m','FLOAT','POINT')
        attr.data.foreach_set('value',lateral.astype('f'))
    if masonry:
        if 'stone.soiled' in m or 'stone.leached' in m:
            # Each vertical wall has its own local drip-line elevation. Put
            # the maximum on the polygon, independent of unwelded neighbours.
            idx=np.empty(len(data.loops),dtype='i')
            starts=np.empty(len(data.polygons),dtype='i')
            data.loops.foreach_get('vertex_index',idx)
            data.polygons.foreach_get('loop_start',starts)
            z=np.maximum.reduceat(v[idx,2],starts)
            attr=data.attributes.new('Bristol drip datum','FLOAT','FACE')
            attr.data.foreach_set('value',z.astype('f'))
        if 'stone.parade' in m:
            attr=data.attributes.new('Bristol cornice','FLOAT','POINT')
            cornice=v[:,2].max()
            if data.name.startswith('PS 43–45'):cornice=37.19
            if data.name.startswith('PS 47 '):cornice=40.683
            if data.name.startswith('PS 49 '):cornice=41.256
            attr.data.foreach_set('value',np.full(len(v),cornice,dtype='f'))
        ix=np.rint(x+979.5).astype('i').clip(0,_G.shape[1]-1)
        iy=np.rint(819.5-y).astype('i').clip(0,_G.shape[0]-1)
        natural=_G[iy,ix]
        road=a[:,2]+(dx*u[:,0]+dy*u[:,1])*u[:,2]+.13
        # Fall back to terrain in the yards and beyond Queen's Road.
        q=np.clip((19.5-np.hypot(dx,dy))/7.1,0,1)
        grade=natural+(road-natural)*q
        attr=data.attributes.new('Bristol street level','FLOAT','POINT')
        attr.data.foreach_set('value',grade.astype('f'))
