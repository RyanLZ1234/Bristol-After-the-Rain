"""Street fixtures anchored on the supplementary land survey.
Keep moving traffic and footpath poses separate from the earlier Park Street set.
"""
from north_mark import *
from north_domain import gardens,inventory
from bisect import bisect_left
import streetlife
import kit
FURN='11  /  Hill · furniture'
green=m('Dark railings','27342E','iron')
grit=m('Grit bin','AB8741','paint')
red=m('Pillar box','A72A25','paint')
lightbody=m('Opal lantern','DCD4BF','paint')
board=m('Direction sign','39494B','paint')
matblack=m('Lamp cap','2C3436','paint')
slot=m('Granite gutter','625E55','concrete')
gridiron=m('Channel repairs','4B483F','iron')
cover=m('Manhole plate','534D46','iron')
joint=m('Iron seat','2B2A28','rubber')
@lru_cache(None)
def overhead():
    from mathutils.bvhtree import BVHTree
    v=[]
    for p in inventory()['plots']:
        for part in p['parts']:
            if part['profile'][0] in ('link','canopy'):continue
            v.extend(t for q in part['roof'] for t in q)
    return BVHTree.FromPolygons(v,[(i,i+1,i+2)for i in range(0,len(v),3)],all_triangles=True)
def indoors(x,y):
    return overhead().ray_cast((x,y,201.),(0,0,-1),214.)[0]!=None
def nearest(x,y):
    best=1e6;angle=0;offset=0
    for key in ROUTES:
        path=route(key)
        for a,b in zip(path.rows,path.rows[1:]):
            u=b[0]-a[0];v=b[1]-a[1]
            if max(abs(a[0]-x),abs(a[1]-y))>best+hypot(u,v)+7:continue
            t=min(1,max(0,((x-a[0])*u+(y-a[1])*v)/max(.001,u*u+v*v)))
            dx=x-a[0]-t*u;dy=y-a[1]-t*v
            d=hypot(dx,dy)
            if d<best:
                best=d
                angle=atan2(v,u)+(pi if dx*v-dy*u>0 else 0)
                offset=a[-1]-d
    return angle,offset

def grit_bin():
    for yy in (-.24,.24):
        bar(0,yy,.372,.953,.062,.593,grit)
    box(0,0,.396,.973,.475,.537,grit)
    box(0,0,.611,1.016,.585,.104,grit)
    with frame(0,0,.695,0,0,.115):box(0,0,0,1.01,.588,.096,grit)
    for xx in (-.34,.34):box(xx,0,.119,.123,.463,.229,grit)
    bar(0,-.279,.407,.381,.016,.164,brass)
    label('GRIT',0,-.293,.409,.083,black,0,.312,'Sans')
def letterbox():
    for z,r,t,col in [(.142,.286,.389,black),(.357,.266,.092,black),(.871,.248,1.053,red),
                        (1.423,.283,.113,red),(1.479,.314,.041,red)]:
        cyl(0,0,z,r,t,col,18)
    cyl(0,0,1.524,.288,.06,red,18,.112)
    box(0,-.243,1.18,.291,.043,.065,iron)
    box(0,-.26,1.236,.304,.082,.052,red)
    bar(0,-.247,.945,.188,.023,.237,white)
    for j in range(7):bar(0,-.262,1.016-.024*j,.123,.004,.007,iron)
    label('E II R',0,-.254,.605,.099,brass,0,.228,'Roman')
def campus_lamp(old=False):
    for z,r,h in ((.581,.074,1.357),(2.858,.052,3.68),(4.516,.112,.073),(.941,.079,.069)):
        cyl(0,0,z,r,h,green if old else zinc,9)
    for t in (0.,pi*.5,pi,pi*1.5):
        beam((.022*cos(t),.022*sin(t),4.548),(.239*cos(t),.239*sin(t),4.981),.023,matblack,7)
    cyl(0,0,4.813,.141,.315,lightbody,8,.184)
    cyl(0,0,5.022,.354,.113,matblack,10)
    cyl(0,0,5.209,.342,.296,green if old else zinc,8,.043)
    sphere(0,0,5.391,.051,.051,.086,matblack,8,4)
def board_sign(title):
    box(0,0,1.124,.555,.143,2.371,iron)
    box(0,-.029,1.286,.481,.14,1.871,board)
    for j in [1.433,1.736,2.15]:box(0,-.104,j,.453,.014,.011,gold)
    label('University of',0,-.118,2.051,.069,white,0,.437,'Roman')
    label('BRISTOL',0,-.117,1.953,.091,white,0,.417,'Roman')
    label(title or 'Campus map',0,-.119,1.618,.063,gold,0,.454,'Sans')
    box(0,-.115,1.07,.429,.023,.543,stain)
    for i in range(4):
        for j in range(5):
            if (i+j)%7==0:continue
            box((i-1.5)*.094,-.133,1.061+(j-2)*.089,.071,.016,.076,basecourse if j!=2 else green,.1)
    for j in range(4):bar(0,-.114,.683-.065*j,.324,.009,.022,white)
def bus_stop(code,title):
    cyl(0,0,1.674,.044,3.547,iron,9)
    cyl(0,0,.314,.066,.758,iron,9)
    for h in (.867,1.174,1.982,2.457,2.912,3.291):cyl(0,0,h,.051,.034,zinc,9)
    with frame(0,-.037,1.454):streetlife._timetable(.431,.713)
    with frame(0,0,2.988,pi/2):
        box(-.297,0,0,.627,.079,.742,matblack)
        for sign in (-1,1):
            with frame(-.301,-sign*.045,0,0 if sign==1 else pi):
                box(0,0,0,.582,.014,.709,white)
                box(0,-.014,.205,.567,.016,.241,blue)
                box(-.126,-.025,.207,.184,.016,.139,white)
                box(-.126,-.039,.226,.15,.013,.073,blue)
                for x in (-.183,-.077):sphere(x,-.036,.144,.016,.016,.015,black,6,3)
                label(code,.113,-.048,.204,.154,white,0,.269,'Sans')
                label('Bus stop',0,-.017,.009,.069,black,0,.469,'Sans')
                label(title or 'Bristol',0,-.018,-.102,.063,black,0,.539,'Sans')
                box(0,-.014,-.201,.543,.013,.075,blue)
                label('BRISTOL',0,-.026,-.204,.05,white,0,.391,'Sans')
def stand(r,x,y,z,yaw,n):
    n=max(1,min(5,n))
    for j in range(n):
        dx=(j-(n-1)*.5)*.886
        X=x+cos(yaw)*dx;Y=y+sin(yaw)*dx
        if road(X,Y) or indoors(X,Y):continue
        h=floor_z(X,Y)
        if r.random()<.36:streetlife.prop(X,Y,h,yaw+pi/2,'bike',780+r.randrange(3000))
        else:
            with frame(X,Y,h,yaw):
                for u in (-1,1):
                    cyl(0,u*.404,.28,.025,.838,zinc,8)
                    cyl(0,u*.405,.02,.052,.046,iron,8)
                    beam((0,u*.405,.684),(0,u*.301,.79),.026,zinc,8)
                beam((0,-.304,.79),(0,.304,.79),.026,zinc,8)
def fixtures():
    streetlife._init()
    r=Random(417734)
    previous=json.load(open(os.path.join(base,'sl_positions.json'),encoding='utf8'))
    occupied=[(x,y)for x,y,*_ in previous]
    import north_kerbs as nk
    import triangle_fittings as fittings
    # Leave tactile landings clear of old lamp bases, sandwich boards and bins.
    for x,y,u,v,side,_ in nk.survey(street()['ramps']):
        for k in (-1.38,-.61,0,.61,1.38):
            occupied.append((x+u*k-v*side*.622,y+v*k+u*side*.622))
    def taken(x,y,d=.724):
        return any(hypot(x-a,y-b)<d for a,b in occupied)
    def point(angle,x,y,buffer):
        for s in np.arange(0.,3.85,.227):
            a=x-s*sin(angle);b=y+s*cos(angle)
            if road(a,b) or indoors(a,b) or taken(a,b):continue
            if buffer and (road(a+sin(angle)*buffer,b-cos(angle)*buffer) or indoors(a-sin(angle)*buffer,b+cos(angle)*buffer)):continue
            return a,b
    total=0
    for j,(x,y,kind,t) in enumerate(gardens()['things']):
        if kind=='information' and hypot(x+146.053,y-313.484)<.02:continue
        if kind=='information' and (hypot(x+338.542,y-430.86)<.16 or hypot(x+309.107,y-448.791)<.16):continue
        if kind=='street_lamp' and hypot(x+339.838,y-437.099)<.22:continue
        if kind=='bicycle_parking' and hypot(x+455.2,y-295.7)<.51:
            # OSM parking reference sits on the raised strip out in the road.
            # The hand-built six-stand island owns its supports and cycles.
            continue
        # Map points straddle the entrance. The actual benches must
        # clear the full width of the Ionic porch and its pair of rails.
        beside=False
        if kind=='bench' and -232<x<-220 and 376<y<382:
            import north_royal
            a,b=north_royal.local(x,y)
            if 10.1<b<11.23:
                a=-13.635 if a<-10 else -6.45 if a<-4 else -1.61
                x,y=north_royal.site(a,9.71)
                beside=True
        if taken(x,y) or indoors(x,y):continue
        yaw,offset=nearest(x,y)
        if kind=='bench' and -350<x<-109 and 264<y<537:yaw=atan2(-226.1-x,y-322.9)
        if beside:yaw=.4660029+pi
        q=point(yaw,x,y,.602 if kind=='bicycle_parking' else .146)
        if not q:continue
        x,y=q;z=floor_z(x,y)
        occupied.append((x,y));total+=1
        setgroup(FURN,'%03d · '%j+kind)
        with frame(x,y,z,yaw):
            if kind=='bus_stop':bus_stop(t.get('local_ref',''),t.get('name',''))
            if kind=='information':board_sign(t.get('name',''))
            if kind=='grit_bin':grit_bin()
            if kind=='post_box':letterbox()
            if kind=='street_lamp':campus_lamp(True)
        if kind=='bicycle_parking':
            try:n=int(t.get('capacity',4))//2
            except:n=2
            if hypot(x+340.023,y-432.407)<1.51 or hypot(x+219.466,y-520.159)<.37 or hypot(x+242.198,y-269.451)<.37 or any(hypot(x-a,y-b)<4.37 for a,b in ((-139.459,312.629),(-130.592,340.728),(-131.771,339.292))):
                # Preserve the district seed. Tyndall uses two-tier racks,
                # the Engineering stands are angled to clear the well.
                for _ in range(max(1,min(5,n))):
                    if r.random()<.36:r.randrange(3000)
            else:stand(r,x,y,z,yaw,n)
        if kind in ('waste_basket','bench','bollard'):
            streetlife.prop(x,y,z,yaw,'bin' if kind=='waste_basket' else kind,j+781)
        if kind=='bus_stop' and t.get('local_ref')=='U3':
            # U2 shares the shop canopy but has no standalone shelter.
            # U3 is a long open blue seat with a clear walk behind.
            xx=x-3.616*cos(yaw)-1.147*sin(yaw);yy=y-3.616*sin(yaw)+1.147*cos(yaw)
            if not indoors(xx,yy) and not road(xx,yy):
                with frame(xx,yy,floor_z(xx,yy),yaw):fittings.u3()
                for k in range(-4,4):occupied.append((xx+k*cos(yaw),yy+k*sin(yaw)))
    # Traditional swan necks on the ring. Modern conical lanterns in the precinct.
    for key,a,b,pitch,side,classic in [
            ('Triangle S',112.,244.,26.62,1,True),('Triangle W',8.,126.,27.5,-1,True),
            ('Queens',33.,294.,31.,-1,True),('University Road',14.,237.,29.,1,True),
            ('Woodland Road',6.,317.,32.5,1,True),('Tyndall',21.,203.,29.13,-1,False),
            ('Perry and Park Row',21.,320.,31.24,-1,True),('Lower Park Row',21.,129.,31.,1,True),
            ('Walk',44.,399.,23.91,-1,False),('St Michaels Hill',62.,429.,31.,1,True),
            ('Colston',14.,225.,27.42,1,True)]:
        chain=route(key)
        for s in np.arange(a,b,pitch):
            k=side if key=='Walk' else r.choice([side,side,-side])
            if key=='University Road' and 94.<s<147.:continue
            if key=='Woodland Road' and 63.<s<110.:continue
            if key=='Walk' and (s<130 or s>=250):continue
            if key=='Walk' and 130<s<250:
                # Cycle shelters and the gate have their own roof clearance.
                if 168.<s<191. or 204.<s<245.:continue
                if 133.<s<145.:s=135.68
            if key=='Triangle W' and s<10:s=.694
            if key=='Triangle S' and s>211:continue
            yaw=chain.yaw(s)+(pi if k>0 else 0)
            x,y,_=chain.world((s,k*(chain.at(s)[5]+.55)))
            q=point(yaw,x,y,.22)
            if not q or taken(*q,2.16) or road(x,y):continue
            x,y=q
            z=floor_z(x,y)
            occupied.append((x,y));total+=1
            if classic:streetlife.prop(x,y,z,yaw,'lamp',total+661)
            else:
                setgroup(FURN,key+' / lamps')
                with frame(x,y,z,yaw):
                    if key=='Tyndall':
                        import tyndall_court
                        tyndall_court.lighting()
                    elif key=='Walk' and 130<s<250:
                        import walk_objects
                        walk_objects.streetlamp()
                    else:campus_lamp(True)
    for key,s,side in [('Queens',101.,1),('Queens',184.6,1),('Woodland Road',138.7,-1),
        ('University Road',157.7,-1),('Triangle S',174.85,1),('Triangle S',142.98,-1)]:
        chain=route(key)
        yaw=chain.yaw(s)+(pi if side>0 else 0)
        d=chain.at(s)[5]
        x,y,z=chain.here(s,side*(d+.573))
        if not taken(x,y,.791) and not road(x,y):streetlife.prop(x,y,z,yaw,'parking',total+423)
    setgroup(FURN,'Berkeley Place / splitter')
    fittings.island()
    print('Mapped and interpreted street objects',total,flush=True)

def carriageway():
    # The two bays on Woodland Rd sit on the downhill side. A clear strip
    # around mapped crossings, bend entries and the painted cycle lane.
    from vehicles import wheel_layout,vehicle
    r=Random(79213)
    placed=[]
    from inspection import GROUPS
    eyes=[q[1] for g in ('camp41','ring41','tyn41','routes41','grade41','gate41','wood41','avenue41','paving41','returns41','rack41','uniWalk41','gates41','front41')for q in GROUPS[g]]
    for key,seq in {
        'Triangle S':[(126.8,3.579,'car'),(135.3,3.64,'suv'),(151.28,3.443,'car'),(180.59,3.519,'van')],
        'Triangle W':[(12.,1.641,'car'),(106.5,-1.785,'suv')],
        'Queens':[(109.3,4.183,'car'),(116.7,4.19,'car'),(126.44,4.24,'suv'),(152.86,4.22,'car'),(166.51,4.18,'car'),(184.68,4.212,'car'),(253.4,1.47,'car')],
        'University Road':[(42.2,2.99,'suv'),(51.5,3.02,'car'),(118.351,-2.916,'van'),(180.77,-2.821,'car'),(200.88,2.87,'car'),(208.1,2.89,'car'),(223.82,-2.721,'suv')],
        'Woodland Road':[(22.45,-3.231,'car'),(43.8,-3.217,'car'),(72.84,-3.24,'van'),(89.33,-3.272,'car'),(103.92,-3.26,'car'),(115.71,-3.223,'suv'),(146.412,-3.21,'car'),(153.,-3.183,'car'),(171.211,-3.321,'car'),(218.17,3.163,'car'),(240.162,3.152,'car'),(271.841,3.182,'suv')],
        'Perry and Park Row':[(57.36,-1.406,'car'),(123.4,1.62,'van'),(218.,1.52,'car'),(302.819,-1.486,'car')],
        'Lower Park Row':[(43.54,.723,'car'),(109.77,.613,'van')],
        'Walk':[(64.29,-.296,'car'),(111.039,-.319,'van'),(199.72,1.536,'car')],
        'St Michaels Hill':[(126.2,1.67,'car'),(201.468,-1.67,'van'),(323.3,1.79,'car'),(361.4,-1.809,'suv')],
        'Tyndall':[(25.862,3.067,'suv'),(32.17,3.105,'car'),(41.2,3.14,'car'),(95.061,3.084,'car'),(113.269,3.021,'car'),(178.362,3.164,'car'),(187.91,3.172,'car'),(201.465,3.012,'suv')],
        'Colston':[(41,.5,'van'),(123,-1.31,'car'),(194,1.53,'car')]}.items():
        chain=route(key)
        for s,d,kind in seq:
            x,y,_=chain.world((s,d))
            if any(hypot(x-a,y-b)<4.62 for a,b,_ in eyes):continue
            if any(hypot(x-a,y-b)<5.51 for a,b in placed):continue
            angle=chain.yaw(s)+r.uniform(-.016,.014)
            if (key in ('Woodland Road','Perry and Park Row','Lower Park Row','St Michaels Hill','Tyndall','Colston') and d>0):angle+=pi
            ix=701+len(placed)
            rear,fore,radius,tyre=wheel_layout(kind,ix)
            track=radius-.046-.295*tyre
            contact=[(t,dy*track) for t in (rear,fore)for dy in (1,-1)]
            pitch=roll=0;ok=True
            for _ in range(3):
                mat=Euler((roll,-atan(pitch),angle),'XYZ').to_matrix()
                spots=[mat@Vector((u,v,0))for u,v in contact]
                h=[road_z(x+pt.x,y+pt.y)for pt in spots]
                if any(v is None for v in h):ok=False;break
                design=np.array([[1,q.x,q.y]for q in spots])
                z,gx,gy=np.linalg.lstsq(design,np.array(h),rcond=None)[0]
                pitch=gx*cos(angle)+gy*sin(angle)
                roll=atan((-gx*sin(angle)+gy*cos(angle))/sqrt(1+pitch*pitch))
            if not ok or abs(pitch)>.184 or abs(roll)>.137:continue
            travel={(int(u>0),int(copysign(1,v))):float(level-z-pt.z)for (u,v),pt,level in zip(contact,spots,h)}
            if max(map(abs,travel.values()))>.068:continue
            vehicle(x,y,float(z)+.009,angle,kind,ix,float(pitch),roll,travel)
            placed.append((x,y))
    print('Hill vehicles on four contacts',len(placed),flush=True)

def drains():
    seats=[]
    setgroup(FURN,'Ironwork / gullies, stopcocks and channel patches')
    r=Random(273631)
    for key in ('University Road','Queens','Triangle S','Triangle W','Perry and Park Row','Walk','Tyndall','Lower Park Row','Woodland Road','St Michaels Hill','Colston'):
        course=route(key)
        for s in np.arange(11.5,course.size-4,22.467):
            s+=r.uniform(-2.85,3.02);side=r.choice([-1,1])
            yaw=course.yaw(s)
            d=side*(course.at(s)[5]-.389)
            if key=='Walk' and side>0:
                from walk_axis import setback
                d-=setback(s)
            if key=='Walk' and 5.7<s<129.4:
                from lodge_axis import lane
                d=lane(s,side)-side*.396
            if key=='Walk' and 265.<s<403.6:
                from tank_axis import offset as curb_offset
                d=side*(curb_offset(s,side)-.389)
            for obj,offset in [('gully',d),('lid',r.uniform(-1.89,1.849))]:
                if obj=='lid' and r.random()<.415:continue
                s0=s if obj=='gully' else s+2.38
                x,y,h=course.here(s0,offset)
                if not road(x,y):continue
                t=course.at(s)[5]
                if obj=='gully' and road(*course.world((s,d+side*.481))[:2]):continue
                dx=.34*cos(yaw);dy=.34*sin(yaw)
                probes=[road_z(x+a,y+b)for a,b in [(dx,dy),(-dx,-dy),(dy,-dx),(-dy,dx)]]
                if any(v is None for v in probes):continue
                u,v,m,n=probes;err=max(abs((u+v)*.5-h),abs((m+n)*.5-h))
                if err>.028:continue
                with frame(x,y,h,yaw,-atan2(u-v,.68),atan2(n-m,.68)):
                    if obj=='gully':
                        if key in ('Triangle S','Woodland Road','Walk','University Road','Tyndall','Perry and Park Row'):seats.append((x,y,yaw))
                        box(0,0,-.052,.667,.41,.118,joint)
                        for a in [-1,1]:
                            box(a*.29,0,.009,.057,.398,.013,gridiron)
                            box(0,a*.169,.009,.558,.051,.013,cover)
                        for j in range(10):
                            box((j-4.5)*.053,0,.012,.029,.314,.019,gridiron if j%3 else cover)
                    else:
                        cyl(0,0,-.03,.329,.075,joint,21)
                        cyl(0,0,.006,.311,.015,cover,24)
                        cyl(0,0,.009,.281,.014,gridiron,24)
                        for j in range(-6,7):
                            box(.04*j,0,.016,.012,2*sqrt(.276**2-(j*.04)**2),.007,cover)
                        for j in (-1,1):box(.178*j,0,.022,.034,.071,.009,joint)
    return seats

def build():
    import triangle_paving
    fixtures()
    seats=drains()
    carriageway()
    triangle_paving.build(seats)
    import hill_paving
    hill_paving.build(seats)
    import campus_edges
    campus_edges.build()
    import wood_side
    wood_side.build()
    import tyndall_ground
    tyndall_ground.aprons()
    import tyndall_walls
    tyndall_walls.build()
    import tyndall_court
    tyndall_court.build()
    import walk_access
    walk_access.build()
    import walk_objects
    walk_objects.build()
    import tank_landing,tank_passage
    tank_landing.build()
    tank_passage.build()
    import lodge_props,lodge_bays
    lodge_props.build()
    lodge_bays.build()
