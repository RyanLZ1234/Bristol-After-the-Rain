"""Independent walking floors at the two lab entrances and in the three
light wells. Grade changes sit *inside* the supports. In local coordinates
x is along the wall, d out, so y is -d. See tank_axis and tank_grade.
"""
from tank_labs import *
from north_street import floor_z,guard,wall_run,mortar,split
from tyndall_ground import plate,KERB,treads,wet,runoff,damp
from walk_access import rect,deck,tube,line,warn,pecks,slip,silt
from walk_objects import leaf
from north_course import route
from functools import lru_cache

old_brass=m('Tankard / patinated brass','533C28','metal')
warm=colours('Tankard / mellow stair','AD9D82 A8997D A2927A A89880 A69980 A9987F AF9C81','stone.tank')
greenstone=colours('Tankard / yellow limestone','B39A71 BD9A71 BB9F7E B79F7A CBA981 B39C72 BFA986','stone.tank')
granite=colours('Tankard / granite nosings','9A948B 989087 9C9486 A0988E 918B81 97908A A29C93','stone.tread')
abrasive=colours('Tankard / abrasive inserts','434142 494745 514C47 44403E 4B4843','concrete')
marine=m('Ada / blue enamel','1D304B','paint')
steel=m('Tankard / dull handrail','8F9696','metal')
pitch=m('Tankard / channels','363634','iron')
tar=m('Tankard / bitumen joint','534E44','concrete')
lightstone=colours('Tankard / returned risers','A6A096 979288 989284 96958F 938E87 9A948C','concrete')
deck_red=colours('Tankard / red aggregate','8B3D36 954740 93423B 8A413D 94403A','road.grit')
buttress=colours('Tankard / stained walls','807666 736E65 75695C 796F61 7C7364','stone.tank')
capstone=colours('Tankard / weathered parapet','91867A 8F857A 958877 938C7E 8C8477 8B8275','stone.tread')
rust=colours('Tankard / washed iron','6F5038 735543 805A40 764D32 795C44','stone.soiled')
cast=m('Tankard / black rails','252726','iron')
flashing=m('Tankard / galvanized edges','979896','metal')
prism=m('Tankard / clear ramp panels','7A8183','shelter.glass')
neck=m('Tankard / brass washers','86775F','metal')
arc=Edge(RAILS[1160692288][-1],RAILS[224639281][-1])
END_TURN=71.884

def step(x,X,d,D,z,r,thick=.176,grip=True,aged=True,stone=granite):
    # Leading edge faces +d. Cut individual stone lengths with narrow wet
    # open head joints on the nose. The main return remains watertight.
    mat=r.choice(stone)
    rect(x,X,d-.012,D-.015,z-.013,thick,r.choice(abrasive),mat)
    n=max(1,round((X-x)/1.127))
    for i in range(n):
        u=x+i*(X-x)/n+.002;v=x+(i+1)*(X-x)/n-.002
        col=r.choice(stone)
        rect(u,v,d+.002,D-.006,z,.058,col)
        rect(u,v,D-.023,D+.008,z-.006,.023,col)
        if grip:
            for a,b in ((.019,.036),(.044,.062)):
                rect(u+.019,v-.017,D-b,D-a,z+.0018,.005,r.choice(abrasive))
        if aged:
            for _ in range(r.choice((0,1,1,2))):
                q=r.uniform(u+.021,v-.047);w=r.uniform(.009,.043)
                rect(q,q+w,D-.026,D+.009,z-.004,.019,r.choice(silt))
            if r.random()<.36:
                runnels(r,v-.016,-D+.012,z-.057,.077,.089,washed)


def gooseneck(x,d0,d1,z,Z,n,col=chrome,mid=False):
    """Inclined circular handrail with returned ends, bolted to individual steps."""
    run=(d0-d1)/n;rise=(Z-z)/n
    top=.891
    for k in range(n):
        if k not in (0,n-1) and k%4!=0:continue
        u=d0-run*(k+.47);h=z+rise*(k+1);H=z+rise*(k+.47)+top
        tube((x,u,h-.045),(x,u,H+.008),.024,col)
        cyl(x,-u,h+.012,.071,.03,col,10)
        cyl(x,-u,h+.034,.044,.038,neck,10)
        for side in [-1,1]:cyl(x+.053*side,-u,h+.028,.009,.012,lead,6)
    tube((x,d0,z+top),(x,d1,Z+top),.029,col)
    if mid:tube((x,d0-.47*run,z+.47*rise+.483),(x,d1+.53*run,Z-.53*rise+.483),.021,col)
    if not mid:
        for t,h,side in ((d0,z,-1),(d1,Z,1)):
            tube((x,t,h+top),(x,t,h+top-.271),.026,col)
            tube((x,t,h+top-.271),(x,t+side*.116,h+top-.271),.024,col)
        return
    for D,h,k in ((d0,z,1.),(d1,Z,-1.)):
        u=D+k*.152
        tube((x,D,h+top),(x,u,h+top),.029,col)
        prev=(x,u,h+top)
        for a in np.linspace(0,pi*.5,7)[1:]:
            new=(x,u+.116*k*sin(a),h+top-.116*(1-cos(a)))
            tube(prev,new,.029,col);prev=new
        tube(prev,(x,prev[1],h+top-.344),.029,col)
        tube((x,prev[1],h+top-.344),(x,D-k*.07,h+top-.344),.024,col)
        tube((x,D-k*.07,h+top-.344),(x,D-k*.07,h+top),.021,col)

def front_steps(r):
    setgroup(KERB,'Tankard / Biomedical Sciences  ·  seven risers')
    with frame(*FACE.place()):
        x=23.513;X=32.133;run=1.544/7
        rect(23.153,34.475,-.898,.05,DOOR,.966,granite[2],buttress[2])
        for j in range(7):
            t=DOOR-.136*j
            step(x,X,j*run,(j+1)*run,t,r,t-ENTRANCE+.032,stone=warm)
        # Short level apron at the head of the switchback. Its height, not
        # the street, controls the threshold and the first ramp joint.
        rect(X,34.481,-.721,1.776,DOOR-.003,.997,granite[2],buttress[2])
        for j in range(4):
            for k in range(3):
                a=X+j*(34.481-X)/4;d=k*.592
                rect(a+.002,a+(34.481-X)/4-.002,d+.003,d+.589,DOOR,.046,r.choice(granite))
        for s in [26.471,29.523]:
            gooseneck(s,1.544,0.,ENTRANCE,DOOR,7,old_brass)
        # A low stone cheek with dark splash line and projecting purple sign.
        rect(23.064,x,-.138,1.754,72.966,1.462,washed[0],biscuit[2])
        for j in range(4):
            d=j*.462
            rect(23.035,x+.026,d-.083,d+.373,73.022,.072,biscuit[j])
        bar(23.287,-1.786,72.245,.449,.097,1.152,buttress[2])
        bar(23.286,-1.837,72.703,.398,.027,.381,white)
        for j in range(3):bar(23.285,-1.855,72.762-j*.061,.247-j*.036,.01,.019,opal)
        # Two feet on the stone cheek, angled slightly towards walkers.
        with frame(23.337,-.902,73.017,1.429):
            for j in (-.556,.556):
                box(j,0,.216,.057,.113,.478,steel)
                box(j,0,.014,.121,.183,.039,flashing)
            box(0.,0,.615,1.472,.101,.691,white)
            bar(0.,-.068,.891,1.47,.074,.127,plum)
            label('University of Bristol',-.109,-.112,.901,.07,paper,0,1.181,'Sans')
            label('Biomedical Sciences',0.,-.064,.702,.123,opal,0,1.351,'Sans')
            label('Building',-.379,-.064,.553,.122,opal,0,.613,'Sans')
            bar(-.519,-.063,.371,.263,.024,.087,wine)
        tube((23.609,1.552,72.404),(23.609,.063,73.297),.033,old_brass)
        for u in (.225,1.398):tube((23.484,u,73.334-.61*u),(23.617,u,73.334-.61*u),.019,old_brass)
        # Bevelled stone plinth turning back to the southwest parapet.
        bevel=[(32.135,1.742),(32.812,2.29),(34.408,2.043),(34.443,1.756)]
        deck(bevel,DOOR-.012,.994,biscuit[3],washed[4])
        for a,b in zip(bevel,bevel[1:]):
            L=dist(a,b)
            with frame(*[a[0],-a[1],0],atan2(a[1]-b[1],b[0]-a[0])):
                dressed(0,L,71.591,DOOR,r,greenstone,.222,.462,-.057)
                box(L*.5,.012,DOOR+.009,L+.014,.216,.077,biscuit[5])
        with frame(32.142,-.042,0,-pi/2):
            dressed(0,1.748,71.615,DOOR,r,greenstone,.249,.493,-.034)
        # Guard the raised landing but leave the full door and ramp open.
        safety(bevel[0],bevel[1],DOOR+.011,DOOR+.011)
        safety(bevel[1],bevel[2],DOOR+.011,DOOR+.011)
        tube((34.408,2.043,DOOR+.93),(34.455,1.775,DOOR+.919),.026,steel)
        safety((32.157,1.731),(32.157,.19),DOOR+.011,DOOR+.011)
        rect(32.141,32.199,.054,1.759,DOOR+.051,.127,washed[1])
        for j in (26.162,27.312,30.651):rect(j,j+.436,-.183,.014,DOOR+.004,.009,tar)
        # A narrow drain catches water just outside the first nose.
        for j in range(7):
            a=x+.013+1.227*j
            rect(a,a+1.214,1.719,1.79,ENTRANCE+.003,.011,lead)
            for u in np.arange(.012,1.195,.053):
                rect(a+u,a+u+.031,1.727,1.78,ENTRANCE+.005,.01,pitch)

def safety(a,b,z,Z,glass=True):
    """A real span, not a panel decal. The metal feet carry vertical glazing."""
    w=dist(a,b)
    if w<.086:return
    n=ceil(w/1.341)
    for j in range(n+1):
        p=j/n;x=a[0]+(b[0]-a[0])*p;d=a[1]+(b[1]-a[1])*p;t=z+(Z-z)*p
        cyl(x,-d,t+.419,.023,.982,steel,10)
        cyl(x,-d,t+.009,.056,.047,flashing,8)
        for dz in (.196,.72):cyl(x,-d,t+dz,.031,.056,lead,8)
        if j<n and glass:
            def vertex(p,h):
                return (a[0]+(b[0]-a[0])*p,-a[1]-(b[1]-a[1])*p,z+(Z-z)*p+h)
            u=p+.037/w;v=(j+1)/n-.037/w
            face([vertex(u,.111),vertex(v,.111),vertex(v,.763),vertex(u,.763)],prism)
            beam(vertex(u,.763),vertex(v,.763),.007,steel,6)
    for h,rad in ((.919,.027),(.078,.023),(.589,.017)):
        tube((*a,z+h),(*b,Z+h),rad,stainless)
    tube((*a,z-.103),(*b,Z-.103),.083,pitch)

def bridge(r):
    setgroup(KERB,'Tankard / red switchback and landing')
    with frame(*FACE.place()):
        b0,b1,b2=[FACE.local(*p)for p in RAILS[1160692282]]
        a0,a1,a2,a3,a4=[FACE.local(*p)for p in RAILS[1160692283]]
        b3=(a3[0],-.014)
        def shift(p):return (p[0]-.153,p[1]+.238)
        # The ramp toe overlaps the retaining wall and rests on the HIGH
        # pavement by 0.28 m. A toe placed on the centreline of the wall
        # would disappear halfway into the 3.4 m grade change.
        A=shift(a0);B=shift(b0)
        deck([A,B,b0,a0],RAMP_BASE+.003,.208,steel,pitch)
        def incline(v,V,w,W,z,Z,surface,n):
            def point(a,b,k):return (a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)
            p=[(*v,z),(*V,z),(*W,Z),(*w,Z)]
            plate([(x,-d,h-.017)for x,d,h in p],.192,pitch,cast)
            for j in range(n):
                t=j/n+.00032;u=(j+1)/n-.00032
                q=[(*point(a,b,k),z+(Z-z)*k)for a,b,k in ((v,w,t),(V,W,t),(V,W,u),(v,w,u))]
                plate([(x,-d,h)for x,d,h in q],.042,r.choice(surface),steel)
                if j%3==0:
                    tube((*q[0][:2],q[0][2]-.22),(*q[1][:2],q[1][2]-.22),.065,cast)
            safety(v,w,z,Z)
            if abs(v[1]-V[1])<1.3:safety(V,W,z,Z)
            else:
                tube((*V,z+.929),(*W,Z+.929),.026,steel)
                for j in range(9):
                    x,d=point(V,W,j/8)
                    tube((x,d,z+(Z-z)*j/8+.929),(x,-.023,z+(Z-z)*j/8+.929),.023,iron)
        incline(a0,b0,a1,b1,RAMP_BASE,END_TURN,deck_red,9)
        deck([a1,b1,b2,b3,a3,a2],END_TURN,.233,granite[2],pitch)
        for a,b in ((b1,b2),(a1,a2),(a2,a3)):safety(a,b,END_TURN,END_TURN)
        incline(a3,(a3[0],.11),a4,(a4[0],.11),END_TURN,DOOR,deck_red,17)
        # Handrail on the laboratory side stands clear of the brick.
        for x in [35.186,38.254,41.376,44.332,47.648]:
            z=DOOR+(END_TURN-DOOR)*min(1.,(x-a4[0])/(a3[0]-a4[0]))
            box(x,-.871,z-.246,.191,1.846,.137,cast)
            box(x,-.077,z-.635,.185,.174,1.12,lead)
            beam((x,-.084,z-1.08),(x,-1.422,z-.279),.083,cast,6)
        for x,d in ((48.28,1.951),(47.46,3.39),(45.97,5.692)):
            z=END_TURN if x>47.43 else (RAMP_BASE+END_TURN)*.5
            cyl(x,-d,(z+68.03)*.5,.086,z-68.03-.318,pitch,10)
            box(x,-d,68.179,.322,.323,.144,washed[3])
            box(x,-d,z-.243,.272,.337,.152,lead)


def retaining(pts,which,r):
    setgroup(KERB,'Tankard / '+('south court','slot','north plant court')[which]+'  ·  parapet and rails')
    sign=-1 if which==1 else 1
    # Only the outer, visible side. The long inner side is closed by
    # the building and follows the OSM wall line into its footings.
    end=(12,9,18)[which]
    for k,(a,b) in enumerate(zip(pts[:end],pts[1:])):
        edge=Edge(a,b);size=edge.w
        lo=0.;hi=size
        def at(x):
            # Use the top of the pavement. The wall centre can be three
            # metres lower inside the crossed terrain triangles.
            q=edge.point(x,sign*.32);f=floor_z(*q)
            h=68.11 if which==0 else 68.26
            if which==0:
                if k==6:return RAMP_BASE
                if k>=10:return YARD if k==10 else YARD+.141*x/size
                return max(f,71.383)
            if which==1:return max(f,71.554)
            return max(68.791,f)
        intervals=[(0,size,True)]
        if which==0:
            if k in (0,6):intervals=[(0,size,False)]
            elif k==10:intervals=[(0,size-1.09,True),(size-1.09,size,False)]
            elif k==11:intervals=[(0,.868,False),(.868,size,True)]
        if which==1:
            if k==0:intervals=[(0,size,False)]
            if k==3:
                def dist_on(x):
                    x0,x1=FACE.local(*a)[0],FACE.local(*b)[0]
                    return (x-x0)*size/(x1-x0)
                p=dist_on(10.651);q=dist_on(8.59)
                intervals=[(0,p,True),(p,q,False),(q,size,True)]
        for l,u,high in intervals:
            n=max(1,ceil((u-l)/2.16))
            for j in range(n):
                a0=l+(u-l)*j/n;a1=l+(u-l)*(j+1)/n
                start=edge.point(a0,0.);stop=edge.point(a1,0.)
                m0=at(a0);m1=at(a1)
                z=67.862 if which==0 else 68.028
                collar=.063 if high else -.096
                if k in (10,11) and which==0 and not high:collar=-.129
                if not high and which==1:collar=-.126
                wall_run((*start,z,m0+collar),(*stop,z,m1+collar),.312,r.choice(buttress),r.choice(capstone),.087)
                w=a1-a0
                with frame(*start,0,edge.a):
                    # Slim round rails with two intermediate horizontals
                    # sit behind a separate concrete cap and a black reveal.
                    if high:
                        line((0,0),(w,0),m0+collar+.087,m1+collar+.087,.976,cast,False)
                        if w>.157:
                            h=(m0+m1)*.5
                            for x in [.055,w-.055]:
                                H=m0+(m1-m0)*x/w
                                box(x,0,H+.064,.064,.39,.027,washed[1])
                                if r.random()<.336:
                                    runnels(r,x,-.1571,H+.027,.173,.61,rust,4)
                            for face_sign in (-1,1):
                                with frame(0,0,0,0 if face_sign<0 else pi):
                                    xx=-face_sign*w*r.uniform(.19,.68)
                                    runnels(r,xx,-.157,h+.049,.302,1.378,r.choice((washed,silt)),4)
                    # Expansion joint and slim drain spout seen from below.
                    if high and w>1.01 and r.random()<.42:
                        beam((w*.4,0,m0-.448),(w*.4,.239*sign,m0-.463),.044,lead)
                        beam((w*.4,.239*sign,m0-.463),(w*.4,.264*sign,m0-.477),.032,iron)

def side_entry(r):
    setgroup(KERB,'Tankard / slotted exit bridge')
    with frame(*FACE.place()):
        x=LABSTART*2.5/6.
        rect(x-.953,x+.953,-.247,.781,72.578,.142,steel,cast)
        for j in range(6):
            D=2.515-j*.289
            h=72.578-(6-j-1)*.169
            rect(x-.859,x+.859,D-.293,D,h,.044,tarnished,pitch)
            for v in np.arange(D-.245,D,.038):box(x,-v,h+.004,1.701,.019,.011,steel)
            bar(x,-D+.034,h-.074,1.748,.075,.131,lead)
        for side in (-1,1):
            i=x+side*.868
            line((i,.021),(i,.781),72.578,72.578,.922,cast)
            line((i,.781),(i,2.515),72.578,71.564,.922,cast)
            tube((i,0.,72.484),(i,.778,72.484),.079,pitch)
            for h in (-.063,-.171):
                tube((i,.777,72.578+h),(i,2.516,71.564+h),.08,cast)
        for v in np.arange(.069,.772,.041):box(x,-v,72.581,1.801,.017,.009,tarnished)
        for x0 in (4.871,7.245,13.25,16.611):
            cyl(x0,-.311,68.338,.27,.209,zinc,12)
            cyl(x0,-.311,68.447,.19,.031,iron,12)
    setgroup(KERB,'Tankard / lower entrance and small forecourt')
    with frame(*SHIELD.place()):
        for j in range(2):
            D=1.373-.331*j
            step(.213,SHIELD.w-.213,D-.331,D,APRON+(j+1)*.143,r,.169+.143*j)
        rect(.21,SHIELD.w-.21,-.31,.737,APRON+.286,.389,granite[2],buttress[3])
        for i in [.251,3.927]:
            bar(i,-.079,73.736,.167,.181,.197,lead)
            bar(i,-.182,73.736,.133,.034,.161,opal)
            bar(i,-.201,73.736,.083,.011,.042,steel)

def nosing(x,X,h,r,w=1.891):
    rect(x,X,-w*.5,w*.5,h,.107,r.choice(lightstone),lead)
    for i in np.arange(x+.026,X-.028,.041):
        box(i,0,h+.002,.011,w-.094,.006,tarnished)
    for side in (-1,1):
        box((x+X)*.5,side*(w*.5-.032),h-.096,X-x,.047,.146,steel)
        box((x+X)*.5,side*(w*.5-.032),h-.031,X-x,.069,.026,flashing)
def descent(r):
    setgroup(KERB,'Tankard / court escape  ·  galvanised steel')
    # Two separately mapped flights linked by a slightly skew landing.
    # Maintain level risers and continuous stringers, not a single slope.
    end=COURT+.02
    mid=YARD-(YARD-end)*9/21.
    for axis,n,top,low,u0,u1 in ((FLIGHT_A,9,YARD,mid,.173,3.132),(FLIGHT_B,12,mid,end,.281,4.776)):
        with frame(*axis.place()):
            h=(top-low)/n;l=(u1-u0)/n
            for j in range(n):
                x=u0+j*l;t=top-(j+1)*h
                nosing(x-.005,x+l+.009,t,r)
                box(x,0,t+.495*h,.047,1.81,h+.002,flashing)
                box(x,0,t-.025,.057,1.865,.069,lead)
                box(x+.046,0,t+.006,.073,1.849,.007,granite[j%4])
            for d in (-.93,.93):
                line((u0,d),(u1,d),top-.053,low-.053,1.04,steel,True,True)
                for lift in (-.107,-.266):tube((u0,d,top+lift),(u1,d,low+lift),.058,lead)
                for x in np.linspace(u0,u1,n+1):
                    dz=top-(top-low)*(x-u0)/(u1-u0)
                    box(x,-d,dz-.156,.091,.047,.359,tarnished)
    with frame(*FLIGHT_A.place()):
        nosing(-.41,.181,YARD+.002,r)
        p,q=FLIGHT_A.local(*FLIGHT_B.point(.289,0))
        nosing(3.114,p+.018,mid,r)
        for d in (-.93,.93):
            line((-.413,d),(.173,d),YARD,YARD,1.016,steel,True)
            line((3.132,d),(p,d+q),mid-.053,mid-.053,1.04,steel,True,True)
            for x in (3.344,p-.13):
                box(x,-d,(mid+68.015)*.5,.093,.09,mid-68.076,lead)
                box(x,-d,68.145,.252,.239,.141,washed[1])
                box(x,-d,mid-.153,.166,.184,.063,steel)
        for d in (-.841,.841):
            tube((3.351,d,68.341),(p-.14,d,mid-.316),.034,lead)
    # Exit at the bottom of flight B onto the level court.
    with frame(*FLIGHT_B.place()):
        for d in (-.93,.93):line((4.776,d),(5.041,d),end-.053,end-.053,1.04,steel,True,True)


def condenser(x,d,z,r,tall=False):
    h=1.163 if tall else .827
    w=1.101 if tall else .91
    for side in (-1,1):
        box(x+.312*side,-d,z+.024,.147,.692,.101,lead)
        box(x+.312*side,-d,z+.121,.094,.552,.099,iron)
    base=z+.159
    with frame(x,-d,base):
        box(0,0,h*.5,w,.51,h,r.choice(pvc))
        box(0,0,h-.016,w+.023,.552,.067,flashing)
        for k in range(15):bar(-.001,-.273,.106+k*(h-.154)/15,w-.083,.037,.013,lead)
        f=.284 if tall else .251
        for y in ([.328,.846] if tall else [h*.5]):
            beam((-.066,-.271,y),(-.066,-.293,y),f,cast,20)
            for v in np.arange(0,tau,pi/5):
                beam((-.066,-.301,y),(-.066+f*.976*sin(v),-.301,y+f*.976*cos(v)),.009,chrome,5)
            for radius in (.081,.149,.191,.223,f):
                for a in np.arange(0,tau,pi/12):
                    beam((-.066+radius*sin(a),-.31,y+radius*cos(a)),
                         (-.066+radius*sin(a+pi/12),-.31,y+radius*cos(a+pi/12)),.0046,steel,5)
            beam((-.066,-.301,y),(-.066,-.334,y),.061,lead,10)
        bar(w*.367,-.294,h-.195,.164,.031,.071,blue)
        cyl(w*.545,.091,.244,.036,.437,steel)
        beam((w*.545,.091,.073),(w*.545,d,.073),.027,steel)
        for i in (-1,1):bar(w*.375*i,-.304,h-.094,.016,.031,.089,lead)
def courts(r):
    setgroup(KERB,'Tankard / lower yard cooling and ducts')
    # Patio service equipment. Avoid both bridge columns and the doors.
    with frame(*FACE.place()):
        for j,x in enumerate((49.94,55.056)):
            z=floor_z(*FACE.point(x,.691))
            condenser(x,.691,z,r,j in (0,1,6,8))
        for dz in (68.343,68.511):
            beam((34.479,-.222,dz),(50.192,-.222,dz),.066,steel)
        for x in (36.39,38.182,41.451,44.428,47.412):
            box(x,-.113,68.424,.034,.326,.438,iron)
        for x in (39.,44.19,51.369,54.009):
            z=floor_z(*FACE.point(x,2.36))
            for k in range(9):box(x+(k-4)*.04,-2.36,z+.006,.026,.351,.023,lead)
    for i,edge in enumerate((Edge((-116.843,319.283),(-124.184,312.081)),Edge((-124.184,312.081),(-129.263,317.227)))):
        with frame(*edge.place()):
            for j in range(6 if i==0 else 4):
                x=(1.637 if i==0 else 1.039)+j*1.243
                z=floor_z(*edge.point(x,.598))
                condenser(x,.611,z,r,j in (3,4))
            for zz in (68.247,68.356):
                beam((.3,-.194,zz),(edge.w-.26,-.194,zz),.041,steel)
    setgroup(KERB,'Tankard / north well  ·  corrugated housing')
    with frame(*LAB.place()):
        # The low white covering can be seen from between the street rails.
        # It has its own modest pitch and does not close the side passage.
        for z0,a,b,D in ((69.672,2.672,15.314,4.927),(69.552,15.671,26.293,3.391)):
            def top(x,d):return z0-.061*d-.0036*(x-a)
            rect(a,b,-.034,D,top,.118,pvc[3],lead)
            for x in np.arange(a+.027,b,.136):
                tube((x,.062,top(x,.062)),(x,D,top(x,D)),.021,pvc[1])
            for x in np.linspace(a+.076,b-.076,7):
                z=top(x,D)
                box(x,-D,z-.729,.08,.087,1.452,steel)
                tube((x,D,z-.702),(x,D-.783,top(x,D-.783)-.171),.031,lead)
            tube((a,D,top(a,D)),(b,D,top(b,D)),.054,lead)
            for x in [a+.016,b-.016]:
                cyl(x,-D,68.846,.043,1.417,alum)
        for j,x in enumerate([27.32,28.721,30.049]):condenser(x,.698,floor_z(*LAB.point(x,.698)),r)
def east():
    r=Random(35293447)
    front_steps(r)
    bridge(r)
    for i,q in enumerate((WELL_A,WELL_B,WELL_C)):retaining(q,i,r)
    side_entry(r)
    descent(r)
    courts(r)

timbers=colours('Ada / rain faded cedar','776552 81705F 716356 7C6C55 8A7561 736150 816B52 725D4A','paint')
greenbin=m('Ada / recycling notice','28584C','paint')
def paling(a,b,r):
    L=dist(a,b)
    with frame(a[0],-a[1],ALANDING,atan2(a[1]-b[1],b[0]-a[0])):
        n=round(L/.121)
        for j in range(n):
            h=r.uniform(2.017,2.059);x=(j+.5)*L/n
            box(x,0,h/2+.057,L/n-r.uniform(.011,.024),.034,h,r.choice(timbers))
            for z in (.293,1.807):
                beam((x,-.017,z),(x,-.022,z),.005,iron,6)
            if j%6==0:runnels(r,x-.027,-.021,h+.049,.087,r.uniform(.16,.711),silt)
        for h in (.293,1.807):box(L/2,.054,h,L,.086,.11,strap)
        for x in np.linspace(.06,L-.06,1+int(ceil(L/1.741))):
            box(x,.132,1.041,.094,.094,2.131,r.choice(timbers))
            box(x,.129,.118,.114,.122,.26,zinc)
def charge(x,d,z):
    # Only one side of the post has the payment panel. Both outlets face
    # their bays. Short, cast foot and dark joint on the paving.
    with frame(x,-d,z):
        box(0,0,.013,.472,.388,.074,cast)
        box(0,0,.126,.391,.339,.204,lead)
        box(0,0,.76,.38,.278,1.197,pvc[1])
        box(0,-.129,.837,.247,.068,1.021,white)
        box(0,-.169,1.134,.162,.047,.231,iron)
        bar(0,-.195,1.177,.128,.011,.103,cool[3])
        bar(0,-.198,1.071,.078,.016,.022,paper)
        box(0,.009,1.345,.377,.287,.073,white)
        bar(0,-.17,.694,.091,.017,.079,greenbin)
        for i in (-1,1):
            bar(i*.187,-.013,1.166,.046,.29,.324,greenbin)
            beam((i*.168,-.005,1.072),(i*.241,-.005,1.072),.081,iron,16)
            beam((i*.238,-.005,1.072),(i*.253,-.005,1.072),.065,lead,16)
            box(i*.199,-.124,1.246,.024,.073,.052,bulb)
            for j in (-1,1):cyl(i*.206,j*.16,.056,.014,.021,zinc,6)
def ada_entry(r):
    from tank_west import warmred,brindle
    setgroup(KERB,'Ada Lovelace / Engineering Mathematics  ·  west apron')
    with frame(*AD.place()):
        for j in range(15):
            h=ALANDING+(j+1)*.136
            step(-6.72,-.103,-(j+1)*.296,-j*.296,h,r,h-ALANDING+.06,stone=lightstone)
        rect(-6.747,-.043,-6.423,-4.427,ADOOR-.006,2.163,tar,brindle[4])
        for j in range(9):
            a=-6.706+j*.741
            for k in range(3):
                d=-4.438-(k+1)*.578
                rect(a,a+.737,d,d+.575,ADOOR,.074,r.choice(granite))
        warn(-6.616,-.202,.034,.835,ALANDING+.009,r)
        warn(-6.614,-.201,-5.486,-4.686,ADOOR+.006,r)
        for x in (-6.545,-3.389,-.266):
            gooseneck(x,0.,-4.44,ALANDING,ADOOR,15,marine,True)
        for a,b in [(-6.972,-6.713),(-.127,.061)]:
            h=lambda x,d:ALANDING+.314-d*(2.04/4.44)
            rect(a,b,-4.44,.036,h,2.526,tar,warmred[4])
            rect(a,b,-6.132,-4.44,ADOOR+.314,2.547,tar,warmred[2])
            for j in range(11):
                D=.023-j*.412
                rect(a-.024,b+.027,D-.407,D,lambda x,d:h(x,d)+.072,.091,r.choice(capstone))
            for j in range(4):
                D=-4.49-j*.414
                rect(a-.019,b+.027,D-.409,D,ADOOR+.391,.094,r.choice(capstone))
        line((-6.851,-4.437),(-6.851,-6.016),ADOOR+.391,ADOOR+.391,.651,marine,True)
        # Gap between utility yard and public stair. The waste enclosure
        # sits below the raised entrance and turns into its left cheek.
        for a,b in [((-14.45,-.504),(-13.733,-.504)),((-13.733,-.504),(-13.733,-.196)),
                    ((-13.733,-.196),(-11.121,-.196)),((-11.107,-.177),(-8.374,-.177)),
                    ((-8.351,-.218),(-7.,-.218)),((-7.,-.218),(-7.,-4.421))]:paling(a,b,r)
        for x in (-12.407,-9.912):
            bar(x,.149,ALANDING+1.331,.514,.027,.411,greenbin)
            bar(x,.133,ALANDING+1.438,.476,.014,.046,white)
            for j in range(4):
                bar(x,.139,ALANDING+1.342-.04*j,.212 if j==3 else .417,.011,.012,paper)
        for x in (-11.398,-10.812):
            bar(x,.134,ALANDING+.978,.083,.067,.23,iron)
            cyl(x,-.014,ALANDING+.978,.015,.198,chrome)
            for t in (.894,1.06):beam((x,.126,ALANDING+t),(x,-.014,ALANDING+t),.013,chrome)
        charge(-9.329,.277,ALANDING)
        for x in (-12.339,-8.854):
            box(x,3.541,ALANDING+.628,1.678,1.465,1.232,greenbin)
            box(x,3.534,ALANDING+1.282,1.743,1.528,.186,lead)
        for x in (-6.93,-.121):
            for j in range(7):
                u=x+r.uniform(-.143,.086);d=r.uniform(.029,.462)
                rect(u,u+r.uniform(.013,.056),d,d+r.uniform(.014,.113),ALANDING+.004,r.uniform(.02,.055),r.choice(silt))

def ada_north(r):
    setgroup(KERB,'Ada Lovelace / stepped passage  ·  north')
    with frame(*NORTH.place()):
        for a,z,n in [(N1,NBASE,6),(N2,NBASE+.888,5)]:
            with frame(a,0,0,-pi/2):
                for j in range(n):
                    step(-1.176,1.176,-NSTEP*(j+1),-NSTEP*j,z+.148*(j+1),r,.276,True,True,pecks)
                for x in (-1.079,1.079,0.):
                    gooseneck(x,0.,-NSTEP*n,z,z+.148*n,n,cast,x==0.)
                for i in (-1,1):
                    l,u=(1.141,1.281) if i>0 else (-1.281,-1.141)
                    rect(l,u,-n*NSTEP,.021,lambda x,d:z+.229-.148*d/NSTEP,.469,granite[3],buttress[0])
        for low,high,z in ((-.824,N1,NBASE),(N1+6*NSTEP,N2,NBASE+.888),(N2+5*NSTEP,15.06,NTOP)):
            n=ceil((high-low)/.749)
            for j in range(n):
                s=low+j*(high-low)/n
                for k in range(4):
                    d=-1.176+.588*k
                    rect(s+.002,s+(high-low)/n-.002,d+.003,d+.586,z+.006,.133,r.choice(pecks))
            for i in (-1,1):
                if low>0.:
                    line((low,i*1.084),(high,i*1.084),z,z,.894,cast,True)
        for d in (-1.227,1.227):
            for a,b in ((N1+6*NSTEP,N2),(N2+5*NSTEP,15.065)):
                rect(a,b,d-.081,d+.081,northern(a)+.125,.347,pecks[1],buttress[0])

def west():
    r=Random(435334)
    ada_entry(r)
    ada_north(r)


def build():
    east()
    west()
