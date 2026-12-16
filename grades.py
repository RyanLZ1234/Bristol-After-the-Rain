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
    masonry=any(str(k).startswith(('stone','brick','render')) for k in m) or bool(m.intersection(('trim','flaking')))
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
        # The same drainage field must continue under crossing stripes,
        # resurfaced areas and the turn off the upper deck. A datum based
        # on Park St alone would send reflected lights across the kerbs.
        import bridge_grade as bg
        s,t=bg.local(v).T
        frog=(s>20.)&(s<49.)&(v[:,2]<15.37)&(abs(t)<54)
        unity=(s>-11.)&(s<11.)&(t<-5.08)&(t>-88.64)
        turn=np.clip((-t-5.08)/2.1,0.,1.)
        side=np.interp(-t,[4.62,6.3,12,19,23,28,37,44,54,64,73,79,84],
                      [.64,.77,1.534,1.847,1.589,.704,.218,.163,.192,.12,-.258,-.341,-.353])
        lateral=np.where(unity,lateral*(1.-turn)+(s-side)*turn,lateral)
        lane_centre=np.interp(-t,[-52.,-25.,-9.,0.,9.,21.,32.,36.,41.,46.,49.,55.],
                                [29.45,30.64,31.27,31.844,32.258,32.95,34.48,34.984,35.876,36.923,38.51,39.28])
        lateral=np.where(frog,s-lane_centre,lateral)
        narrow=np.where(frog,1.,0.)
        shift=np.where(unity,turn,0.)
        # A single carriageway between the railings and the small shop.
        # Ease into the transverse crown at both junctions.
        orchard=(s>-.38)&(s<11.46)&(t<-88.64)&(t>-133.28)
        blend=np.where(orchard,np.clip((-t-88.64)*.383,0.,1.)*
                       np.clip((133.28+t)*.353,0.,1.),0.)
        lateral=np.where(orchard,s-3.156+.02415*t,lateral)
        shift=np.where(orchard,blend,shift)
        landed=(s>-3.46)&(s<11.313)&(t<-137.11)&(t>-177.231)
        lateral=np.where(landed,s-1.378+.01588*t,lateral)
        shift=np.where(landed,1.,shift)
        # True local longitudinal distance, independent of triangle ID.
        station=(pt-(len(__import__('kit').city['college'])-1))+dx*u[:,0]+dy*u[:,1]
        for code,field in [('Longitudinal / m',np.where(frog|unity|orchard|landed,-t,station)),
                           ('Drain / Orchard',blend),
                           ('Drain / lower',narrow),('Drain / Unity',shift)]:
            attr=data.attributes.new(code,'FLOAT','POINT')
            attr.data.foreach_set('value',np.ascontiguousarray(field,dtype='f'))
        attr=data.attributes.new('Signed offset / m','FLOAT','POINT')
        attr.data.foreach_set('value',lateral.astype('f'))
    if masonry:
        coats=m.intersection(('render.wash','brick.lime'))
        if coats:
            # A gable may share an object with a stack, projecting signs
            # and shutters. Use only vertices with the wash finish.
            high=max(v[i,2] for p in data.polygons
                     if data.materials[p.material_index].get('surface_family') in coats
                     for i in p.vertices)
            attr=data.attributes.new('Bristol head of render','FLOAT','POINT')
            attr.data.foreach_set('value',np.full(len(v),high,dtype='f'))
        if m.intersection(('brick.facing','stone.bed','stone.coping','stone.bath','stone.tread')):
            from college_masonry import attributes
            attributes(data,v)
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
        if m.intersection({'stone.parade','stone.shop','stone.renewal','render.park'}):
            attr=data.attributes.new('Bristol cornice','FLOAT','POINT')
            cornice=v[:,2].max()
            if m.intersection({'stone.shop','stone.renewal','render.park'}):
                from park_sash import HEADS
                cornice=HEADS.get(data.name,HEADS.get(data.name.split('.00')[0],cornice))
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
        if data.name.startswith(('Viaduct  /  ','Sergio','Frogmore  /  ')):
            import bridge_grade as bg
            s,t=bg.local(v).T
            # Underpass and street occupy the same XY area. The local
            # wetting datum for the blind arcade belongs to the lower road.
            if 'seven cast panels' not in data.name and 'terminal pier' not in data.name:
                grade=bg.lane(s,t)+.125
        if data.name.startswith('Harris  /  Lane'):
            grade=np.full(len(x),13.099)
        if data.name.startswith('Harris  /  Portico'):
            grade=np.full(len(x),17.748)
        if data.name.startswith(('Orchard ','Court  /  ')):
            import bridge_grade as bg
            s,t=bg.local(v).T
            grade=np.interp(-t,[89.,94.,106.,117.,133.,147.,161.,173.,178.,190.],
                [12.613,12.535,12.368,12.164,11.981,12.142,12.265,12.426,12.746,15.85])
        if data.name.startswith(('MV College  /  ','Unity 0')):
            import bridge_grade as bg, unity_grade as ug
            s,t=bg.local(v).T
            grade=ug.grade(-t)+.13
            if data.name.startswith('MV College  /  '):
                grade=ug.foot(-t,s)+.007
                grade=np.where((t<-75.)&(s<-9.),ug.denmark(s,-t),grade)
        if m.intersection(('brick.oat','brick.oat.face','brick.oat.mortar','stone.oat')):
            # The east road, recessed service yard and west garden are
            # separate levels. Use the actual apron under the individual
            # masonry cells, not a shared 1 m DTM at the street edge.
            from north_street import floor_z
            xx=np.rint(x*8.).astype('i')
            yy=np.rint(y*8.).astype('i')
            ids,inv=np.unique((xx+16384)*32768+yy+16384,return_inverse=True)
            ground43=np.fromiter((floor_z((int(k)//32768-16384)/8.,(int(k)%32768-16384)/8.)
                                  for k in ids),dtype='f',count=len(ids))
            grade=ground43[inv]
            import oat_material
            oat_material.paths(data,v,grade)
        attr=data.attributes.new('Bristol street level','FLOAT','POINT')
        attr.data.foreach_set('value',grade.astype('f'))
