"""Assemble the two polycentric extensions, with editable per-parcel batches."""
from north_fabric import *
from north_domain import inventory
from north_elevations import elevation
import north_landmarks,north_cap
import kit
def covers(q,c,r):
    typ,e,t,kind,datum=q['profile']
    fabric=c.slate if kind in ('x','y','hip','mansard') else c.flat
    if kind=='glass':fabric=glass
    if kind=='deck':fabric=grass
    if kind=='barrel':fabric=strap
    if typ in ('cloister','link','canopy'):fabric=lead
    if typ=='balcony':fabric=clay
    f=q['roof']
    if typ in ('tower','frytower'):
        # Upper sections have a reduced perimeter, unrelated to the steps
        # and projecting entrance at ground level. Cap only this lower band.
        f=[[(x,y,98.832 if typ=='tower' else 75.491) for x,y,_ in t]for t in f]
    mesh([v for tri in f for v in tri],[(3*j,3*j+1,3*j+2) for j in range(len(f))],fabric)
    for a,b,h,x,y,z in q['gables']:
        pts=[(a,b,e),(x,y,e)]
        if z>e+.0001:pts.append((x,y,z))
        if h>e+.0001:pts.append((a,b,h))
        if len(pts)>=3:face(pts,c.wall)
    if kind in ('flat','glass','deck'):
        if typ in ('link','canopy'):
            low=datum if typ=='link' else e-.073
            mesh([(x,y,low)for tri in f for x,y,_ in tri],[(3*j+2,3*j+1,3*j)for j in range(len(f))],lead)
        return
    if not q['spine'] or kind=='barrel':return
    for a,b in q.get('ridges',[q['spine']]):ridge(a,b,typ,r)
def ridge(a,b,typ,r):
    w=dist(a,b)
    if w<.42:return
    yaw=atan2(b[1]-a[1],b[0]-a[0])
    with frame(*a,yaw):
        box(w/2,0,.027,w+.079,.199,.133,clay if typ in ('brick','villa','balcony') else lead)
        if typ not in GOTHIC and typ not in ('browns','service','tower','physics','gym','fort') and w>3.946:
            for x in ((.982,w-1.218) if w>8.89 else (w*.27,)):
                chimney(x,r.uniform(-.556,.556),-.133,.986,.601,r.uniform(.83,1.439),r.choice(bricks),r.choice([2,2,3]),pi/2)
        if typ in ('fry','gothic','geog','grammar','hall') and w>8.291:
            for xx in np.arange(2.,w-1.56,7.87):
                box(xx,0,.251,.927,.824,.821,strap)
                for zz in [0,.081,.162,.243]:box(xx,0,.391+zz,1.013,.918,.047,lead)
                box(xx,0,.714,1.109,.968,.101,lead)
def make_lot(p):
    i=p['i'];r=Random(i+14085)
    title=str(i)+' · '+(p['title'] or p['shop'] or p['st'] or 'Return')[:35]
    group='10  /  '+p['district']
    import triangle_heights,triangle_berkeley
    if i in (265348914,265348915):
        import oat_city
        oat_city.build(i,group)
        return
    if i in (103009763,103009755):
        import lodge_fabric
        lodge_fabric.build(p,group,title,r)
        return
    if i==1160692342:
        # The real canopy uses the same wall plane as the three recessed
        # entrance portals. Do not insert the old glazed service roof.
        return
    if i==729752004:
        import tank_store
        tank_store.crescent(p,group,title,r)
        return
    if i==1160632795:
        import tyndall_physics
        setgroup(group,title+' · Physics portico')
        tyndall_physics.entry_roof(p['parts'][0])
        return
    if i==1177096465:
        import tyndall_west
        setgroup(group,title+' · Senate House corner canopy')
        tyndall_west.corner_hood(p['parts'][0])
        return
    if i==293911161:
        import cloakroom
        setgroup(group,title+' · 1904')
        cloakroom.build(p,r)
        return
    if i==97655810:
        import panoramic
        setgroup(group,title+' · Princes')
        panoramic.princes(p,r)
        return
    if i==105564923:
        import panoramic
        setgroup(group,title+' · Park Row')
        panoramic.build(p,r)
        return
    if i==triangle_berkeley.COURT:
        setgroup(group,title+'  · spandrels')
        triangle_berkeley.court(p,r)
        triangle_berkeley.garage()
        triangle_berkeley.bridge()
        return
    if i in triangle_heights.IDS:
        triangle_heights.make(p,group)
        return
    if 1156113836<=i<=1156113844:
        setgroup(group,title+'  · cycle shelter')
        from north_street import cycle_store
        cycle_store(p)
        return
    for j,q in enumerate(p['parts']):
        if i==784449668 and j==3 and q['area']<1.5:
            # This sliver sits on the eastern return, detached by the cut
            # of the L-wing. It is a flashing, not a continuation of the
            # distant main ridge. Leave the wall base against the upstand.
            q=dict(q,profile=('gothic',75.65,75.742,'flat',62.4),
                   roof=[[(x,y,75.742)for x,y,t in tri]for tri in q['roof']],
                   gables=[],ridges=[],spine=[])
        if i==-2343323 and j in (14,17):
            q=dict(q,profile=('engineering',82.33,82.367,'flat',69.98),
                   roof=[[(x,y,82.367)for x,y,t in tri]for tri in q['roof']])
        if i==-2343323 and j==19:
            import tank_return
            q=tank_return.roof(q)
        if i==-2343323 and j==6:
            # EA roof transects show roof light peaks above the lower
            # flat deck of the north range. The lobby has its own parapet.
            q=dict(q,profile=('queens',81.829,81.898,'flat',69.98),
                   roof=[[(x,y,81.898)for x,y,t in tri]for tri in q['roof']])
        if i==-3923859 and j in (5,6):
            # Split footprint 6 is a ground-level triangle at the east
            # service court (DSM 59.45-59.52), not a 34 m spire.
            if j==6:
                q=dict(q,profile=('service',59.457,59.521,'flat',54.24),
                       roof=[[(x,y,59.521)for x,y,t in tri]for tri in q['roof']])
            else:
                q=dict(q,profile=('biomed',92.316,92.407,'flat',69.86),
                       roof=[[(x,y,92.407)for x,y,t in tri]for tri in q['roof']])
        if i==97655812 and j<2:
            if j==0:
                import brown_city
                brown_city.build(p)
            continue
        if i==97655812 and j==2:
            import lecture_portrait
            import brown_roof
            q=brown_roof.recess(lecture_portrait.trim_workshop(q))
        typ=q['profile'][0]
        colour=Palette(typ,i)
        if i==-2343323:
            import walk_queens as queens
            colour.wall=queens.common[2]
        if i in (-3923859,41180601):
            import tank_labs
            if i==41180601:colour.wall=tank_labs.pressed[3]
            elif j==5:colour.wall=tank_labs.commons[2]
        if i==36991100:
            import tyndall_fabric
            colour.wall=tyndall_fabric.precast[0]
        if i in (256619337,256619338,1177096422):
            import tyndall_fabric
            colour.wall=tyndall_fabric.red[2]
            q=dict(q,spine=[],ridges=[])
        setgroup(group,title+'  · %02d'%j)
        import wood_villas
        if j==0 and i in wood_villas.IDS:
            q=wood_villas.roof(p,q)
            covers(q,colour,r)
        elif i==414723534 and j==1:
            # The long three-window range has an asymmetric slope. The
            # generic ridge extrapolated the furthest point of its canted
            # corner and buried the entire row of merlons in a brick wall.
            from campus_geography import entrance_cap
            covers(entrance_cap(p,q),colour,r)
        elif i==36990934 and j in (0,1):
            # Mapped flues are added at full height by north_royal.
            covers(dict(q,spine=[]),colour,r)
        else:covers(q,colour,r)
        if i==-2343323 and j in (14,17):
            import walk_wings as wings
            wings.pitched_wing(wings.LEFT_FRONT if j==17 else wings.RIGHT_FRONT,j==17)
        elif i==-2343323 and j==19:tank_return.head(q)
        elif i==-3923859 and j==5:
            tank_labs.cap(q)
        elif i==41180601 and j in (0,2,3):
            import tank_west
            tank_west.cap(q,j)
        else:north_cap.parapets(p,q,colour)
        if i==177206393 and j==3:
            import tyndall_life
            tyndall_life.shell_build(q)
        for k,f in enumerate(q['walls']):elevation(p,q,j,f,k,colour,r)
    if p['passages']:
        setgroup(group,title+'  · undercroft')
        for sill,walls,roof in p['passages']:
            for a,b,x,y in walls:
                z=min(ground(a,b),ground(x,y))-1.26
                face([(a,b,z),(a,b,sill),(x,y,sill),(x,y,z)],basecourse)
            for tri in roof:face([(x,y,sill)for x,y in tri[::-1]],void)
    if p['i']!=97655812 and (p['i'] in north_cap.rows() or p['i']==48570557):
        setgroup(group,title+'  · roofscape')
        with frame(*p['ctr'],0,p['angle']):north_cap.build(p)
    if p['landmark'] or p['blue']:
        setgroup(group,title+'  · details')
        with frame(*p['ctr'],0,p['angle']):north_landmarks.ornaments(p)
def buildings(include=None):
    count=0
    for p in inventory()['plots']:
        if include and not include(p):continue
        try:make_lot(p)
        except Exception:
            print('Parcel error',p['i'],p['title'],flush=True)
            raise
        count+=1
        if count%26==0:flush()
    flush()
    print('Occupied and auxiliary footprints',count,flush=True)
def build():
    buildings()
    import north_street
    north_street.build()
    import north_gothic
    setgroup(north_street.TOWN,'University Road / western gates')
    north_gothic.gate()
    import north_gardens
    north_gardens.build()
    import north_mark
    north_mark.build()
    import north_furniture
    north_furniture.build()
