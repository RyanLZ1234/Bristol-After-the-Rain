"""Unity Street from College Green to St Stephen's. d increases downhill,
x is positive on the tattoo studio side. Furniture and parking are seated
on the actual triangles in the corrected street. See field_notes_t40.txt.
"""
from math import pi,atan,atan2,sqrt,cos,sin,tau,hypot
from functools import lru_cache
import bridge_grade as g, unity_grade as ug
from road_skin import Joined,asphalt,footway,broken,line,world

def coord(p):return g.world(p[1],-p[0],ug.grade(p[0]))
@lru_cache(32768)
def edge(d,j):
    surface=asphalt()
    a,b=1.,8.
    for _ in range(19):
        c=(a+b)/2
        if surface.height(*coord((d,c*j))) is None:b=c
        else:a=c
    return j*(a+b)/2

def paint(m):
    from road_type import stencil
    lane=Joined('Inlay • Unity Street  /  parking and lowered kerb')
    # Keep the returns of the main road exact, down to their actual pin
    # positions. The different road frames are not precisely perpendicular.
    def pair(a,b,j,ink,start=True,end=True,outer=None):
        from street_curve import fair_tail
        for off in (.185,.309):
            def fn(d):
                # Faded edges run immediately outside the stone channel.
                t=max(0.,min(1.,(d-19.448)/3.87))
                linewalk=.0058*sin(1.803*d+12.9*off)+.0036*sin(.451*d+33.782*off)
                return edge(d,j)-j*(off+.161*t*t*(3-2*t)+linewalk)
            pts=line(a,b,fn,.273)
            if not start:
                s,d=(-1.59,19.142) if j<0 else (4.81,20.1)
                x,y=g.local(world(s-j*off,d))
                pts=[(-y+.005,x)]+pts
            outside=off>.3 and outer
            lane.stroke(fair_tail(pts,.39),.049 if ink==m.straw else .058 if outside else .062,
                        outer if outside else ink,transform=coord)
        for d in ([a+.031] if start else [])+([b-.031] if end else []):
            lane.stroke([(d,edge(d,j)-j*(o+.161)) for o in (.219,.275)],.062,ink,transform=coord)
    def bay(a,b,j,span=1.91,start=True,end=True):
        # 600 mm dashed outside edge with a two-stroke terminal.
        lane.dashes(a+.021,b-.021,lambda d:edge(d,j)-j*span,.053,.58,.625,m.white,transform=coord)
        for d in ([a+.031] if start else [])+([b-.031] if end else []):
            for lo,hi in [(.09,.711),(span-.662,span-.051)]:
                lane.stroke([(d,edge(d,j)-j*v) for v in (lo,hi)],.054,m.white,transform=coord)
    pair(19.475,25.322,-1,m.straw,False)
    pair(20.367,24.577,1,m.ochre,False)
    bay(25.559,43.982,-1,1.933)
    from kit import mat
    pale=mat('Thermoplastic  /  worn primrose','E6D39C','marking.primrose')
    thin=mat('Thermoplastic  /  worn traffic side','DCC28A','marking.drive')
    pair(44.141,81.901,-1,pale,True,False,outer=thin)
    bay(24.692,31.988,1,1.891)
    # Viewed from the street the first word is nearest the Golden Crane.
    for word,d,w in [('SOLO',25.383,1.16),('MOTORCYCLES',27.949,3.486),('ONLY',30.56,1.206)]:
        stencil(lane,word,lambda x,y:(d+x,edge(d+x,1)-2.206+y),w,.409,
                m.white,.176,coord)
    bay(32.054,56.041,1,1.912,False)
    pair(56.155,61.966,1,m.straw)
    bay(62.093,74.228,1,1.864)
    pair(74.316,81.378,1,m.straw,True,False)
    lane.commit()
    import junction
    junction.paint(m,lane.joins)

# White van, compact and estate mix. Preserve all non-Unity IDs, and the
# turning space in front of the black garage door. +1 heading goes east.
PARKING=[(1,34.742,1,'car',161),(1,40.003,1,'car',182),(1,45.125,1,'car',172),
         (1,52.258,-1,'van',163),(1,64.89,1,'car',178),(1,70.297,1,'car',170),
         (-1,29.864,-1,'car',162),(-1,35.258,-1,'suv',164),(-1,40.723,-1,'car',171)]
def tangent(d,j,base=.741):
    return g.THETA-pi/2+atan((edge(d+base,j)-edge(d-base,j))/(2*base))
def actors(parked):
    for j,d,f,kind,i in PARKING:
        o={'van':1.171,'suv':1.096,'car':1.041}[kind]
        x,y,_=coord((d,edge(d,j)-j*o))
        parked(x,y,tangent(d,j,1.562)+(pi if f<0 else 0),kind,i)
    # Cars on the single yellow carry on in the Denmark Street
    # photograph. Leave the return and no. 30's doorway clear.
    for a,d,k,i in ((-2.532,88.658,'van',284),(-7.723,89.126,'car',285),
                    (-12.778,89.348,'suv',286)):
        X,Y,Z=g.world(a,-d,0.)
        parked(X,Y,g.THETA+pi+.0591+.0062*cos(3*a),k,i)
    # The two parking strips in front of College House alternate between
    # empty bays and small groups. Keep the junction and the gate free.
    for side,d,k,i,f in ((1,145.14,'car',260,1),(1,151.24,'car',263,1),
               (1,157.558,'car',264,1),(1,169.444,'suv',270,1),
               (-1,144.32,'car',274,1),(-1,150.827,'suv',267,-1),
               (-1,157.261,'car',262,-1),(-1,162.755,'car',279,1),(-1,168.71,'van',277,1)):
        q=(8.753+.0201*(d-140.)) if side>0 else (-1.495+.0122*(d-140.))
        q-=side*({'car':1.118,'suv':1.156,'van':1.246}[k]+.049*cos(1.99*d))
        x,y,z=g.world(q,-d,0.)
        parked(x,y,g.THETA-pi/2+.017+.013*sin(d*3.569)+(pi if f<0 else 0),k,i)


def lamp(h,number):
    from kit import box,beam,label,cyl,sphere,frame
    import streetlife as st
    mast=st._m('292A2B','iron')
    st._lathe(0,0,[(-.11,.114),(.041,.119),(.061,.116),(.082,.111),(.117,.107),
        (.149,.106),(1.406,.103),(1.424,.102),(1.457,.089),(1.514,.076),
        (2.19,.076),(h-.044,.047),(h,.055)],mast,108)
    st._lathe(0,0,[(-.031,.144),(.013,.144),(.018,.143),(.021,.14),(.023,.133),
                  (.028,.125),(.032,.121),(.037,.119)],st.edge,96)
    for i in range(4):
        t=pi*(.25+.5*i)
        x=.127*cos(t);y=.127*sin(t)
        cyl(x,y,.022,.015,.006,st.bare,12)
        cyl(x,y,.031,.011,.016,st.rust,6)
    for z in [1.405,1.459,1.997,2.359]:
        cyl(0,0,z,.107 if z<1.454 else .087,.023,st.bare,18)
    st._plate(0,-.1,.737,.104,.02,.481,.014,st.edge)
    for z in [.53,.938]:beam((0,-.115,z),(0,-.099,z),.009,st.bare,6)
    with frame(0,0,0,-.13):
        for i,c in enumerate(str(number)+'T'+str(number)):
            label(c,0,-.078,1.846-.074*i,.088,st._m('ADA999','paint'),0,.048,'Narrow')
    # Short lantern spigot and an asymmetric, sealed flat glass LED head.
    beam((0,0,h-.036),(0,-1.241,h+.048),.041,st.edge,12)
    beam((0,0,h-.045),(0,-.301,h-.028),.062,st.bare,12)
    sphere(0,-1.442,h+.068,.178,.366,.068,st.edge,18,6)
    box(0,-1.459,h+.028,.273,.615,.065,st.bare)
    box(0,-1.492,h-.008,.239,.481,.012,st.glass)
    for i in (-1,1):
        for j in range(4):box(.051*i,-1.328-j*.113,h-.016,.073,.098,.007,st.cream)
    cyl(0,-1.214,h+.136,.046,.08,st.roadblue,12)
def speed(low=False):
    from kit import beam,box,label,face
    import streetlife as st
    for dz in [-.076,.076]:box(0,-.089,2.488+dz,.324,.104,.033,st.bare)
    for d,r,m in [(-.151,.249,st.bare),(-.178,.241,st.signred),(-.194,.187,st.cream)]:
        beam((0,d+.016,2.488),(0,d-.007,2.488),r,m,40)
    label('20',0,-.204,2.49,.242,st.black,0,.267,'Sans')
    if not low:return
    for dz in [-.152,.15]:box(0,-.112,3.153+dz,.367,.142,.036,st.bare)
    for y,w,m in [(-.179,.541,st.bare),(-.186,.526,st.signred),(-.193,.419,st.cream)]:
        face([(-w,y,3.15-w*.661),(w,y,3.15-w*.661),(0,y,3.15+w*.985)],m)
        if m==st.bare:face([(w,y+.008,3.15-w*.661),(-w,y+.008,3.15-w*.661),(0,y+.008,3.15+w*.985)],m)
    label('4.1 m',0,-.196,3.139,.138,st.black,0,.344,'Sans')
    label('13′ 6″',0,-.196,3.017,.149,st.black,0,.398,'Sans')
    for j in (-1,1):
        z=3.079+.176*j
        a=[(-.044,-.196,z+.029*j),(.044,-.196,z+.029*j),(0,-.196,z-.036*j)]
        face(a if j>0 else a[::-1],st.black)
def meter():
    from kit import box,cyl,label,beam,frame,face
    from college_masonry import dressed
    from college import stroke
    from harris import cut
    from random import Random
    import streetlife as st
    r=Random(25583)
    m=st._m('25282A','iron')
    grey=st._m('51524E','iron')
    worn=st._m('847F73','paint')
    gold=st._m('B59143','paint')
    cream=st._m('C1BDAE','paint')
    wine=st._m('68404E','paint')
    dressed(-.187,.187,-.157,.157,-.03,1.652,m,r,.012,0.,0.)
    dressed(-.202,.202,-.17,.17,-.071,.072,st.edge,r,.0071,.006,0.)
    cut([(-.187,1.637),(.187,1.637),(.186,1.661),(.157,1.712),
         (.143,1.719),(-.142,1.719),(-.158,1.71),(-.186,1.661)],-.156,.156,m)
    box(0,-.004,1.718,.278,.269,.008,grey)
    for j in (-1,1):
        beam((j*.172,-.17,.043),(j*.172,-.181,.043),.009,st.bare,6)
        box(j*.161,-.157,.587,.004,.006,.971,st.black)
        box(j*.184,.007,1.611,.008,.286,.006,st.edge)
    for h in [.192,.652,1.331]:
        cyl(-.177,-.159,h,.0093,.066,st.edge,10)
        for y in (-.105,.117):beam((.182,y,h),(.191,y,h),.0041,st.zinc,8)
    st._plate(0,-.164,1.297,.314,.023,.613,.023,st.bare)
    box(0,-.181,1.313,.282,.024,.539,st.dark)
    for z in (1.594,1.02):
        for x in (-.13,.13):box(x,-.179,z,.016,.027,.013,st.zinc)
    box(0,-.195,1.483,.234,.017,.14,st.black)
    box(0,-.204,1.486,.213,.011,.105,st.glass)
    box(0,-.197,1.347,.213,.032,.031,st.edge)
    box(0,-.215,1.337,.183,.009,.012,st.black)
    for x,m in [(-.092,st.signred),(.092,st._m('58995C','paint'))]:
        beam((x,-.192,1.249),(x,-.209,1.249),.027,m,12)
    for j in range(3):
        for i in range(4):box(-.09+i*.055,-.199,1.169-j*.042,.041,.017,.03,st.bare)
    st._plate(0,-.162,.861,.264,.034,.104,.013,st.black)
    box(0,-.182,.84,.241,.029,.012,st.edge)
    # Tariff panel and ID label on the approach face.
    with frame(.189,0,0,pi/2):
        st._plate(0,0,1.487,.178,.004,.186,.007,cream)
        box(0,-.003,1.487,.169,.003,.178,st.roadblue)
        label('P',0,-.006,1.489,.178,cream,0,.134,'Sans')
        box(.008,0,1.183,.182,.004,.333,wine)
        label('Pay here',.004,-.004,1.313,.035,cream,0,.153,'Narrow')
        for j in range(20):
            for i in (-1,1):
                if j%5==0 and i==1:continue
                w=r.uniform(.033,.076)
                box(.006+i*.04,-.0023,1.29-j*.013,w,.0017,.0032 if j%5 else .006,cream)
        box(-.024,0,.854,.143,.004,.075,cream)
        for j in range(3):box(-.041,-.003,.871-.015*j,.083,.002,.006,grey)
    with frame(0,.157,0,pi):
        # Chalk, scuffed lacquer, the torn edge left by an old sticker.
        for j in (-1,1):
            box(j*.157,-.0008,.917,.002,.003,1.317,st.black)
            for z in (.322,1.537):beam((j*.153,0,z),(j*.153,-.006,z),.0056,grey,6)
        box(-.018,-.001,1.501,.132,.003,.071,cream)
        label('Parking',-.018,-.003,1.513,.029,grey,0,.099,'Narrow')
        for j in range(2):box(-.03,-.003,1.491-.009*j,.091,.002,.004,grey)
        for i in range(65):
            x=r.uniform(-.122,.118);z=r.gauss(1.168,.096)
            size=r.uniform(.001,.013)
            stroke([(x,z),(x+.007,z+.004),(x+r.uniform(.011,.046),z+r.uniform(.001,.025))],
                   -.00094,.0012,size,r.choice((grey,st.iron,grey,st.edge,st.bare)))
        for j in range(42):
            i=j%2
            x=(1 if i else -1)*r.uniform(.121,.179);z=r.uniform(.094,1.618)
            box(x,-.00079,z,r.uniform(.001,.004),.0018,r.uniform(.007,.068),r.choice([grey,worn,st.rust]))
        paths=[
            [(-.132,.374),(-.084,.538),(-.058,.634),(-.084,.414),(-.143,.487),(.064,.603),(.079,.577),(.043,.542)],
            [(-.056,.367),(.119,.589),(.022,.364),(.133,.426),(.154,.473),(.05,.463),(-.023,.402)],
            [(-.127,.481),(-.019,.583),(.038,.621),(.009,.485),(-.012,.422),(-.066,.41)],
            [(-.115,.751),(.124,.903),(.056,.725),(-.081,.883),(.147,.74)],
            [(.134,.721),(-.11,.791),(-.023,.91),(-.016,.777),(.076,.842)]]
        for i,p in enumerate(paths):
            stroke(p,-.0022-i*.00051,.001,.011 if i<3 else .005,gold if i<3 else worn)
def solo(mast=True):
    from kit import box,beam,sphere
    import streetlife as st,street_assets as sa
    if mast:sa.column(2.481)
    sa.ties(2.37)
    for y,w,h,m in [(-.061,.456,.352,st.edge),(-.081,.432,.328,st.black),(-.093,.414,.31,st.cream)]:
        st._plate(0,y,2.379,w,.018,h,.025,m)
    for x in (-.121,.12):st._ring(x,-.109,2.319,.049,.012,st.black,16,5)
    sphere(-.015,-.114,2.384,.067,.007,.031,st.black)
    sphere(-.031,-.114,2.463,.025,.007,.025,st.black)
    for p in [[(-.12,2.32),(-.008,2.321),(.069,2.418),(.12,2.319)],
              [(-.143,2.394),(-.046,2.37),(-.011,2.316)],
              [(-.099,2.387),(-.048,2.44),(.012,2.406),(.077,2.426)]]:
        st._chain([(x,-.112,z) for x,z in p],.012,st.black,6)
    if not mast:return
    box(0,-.052,2.064,.199,.026,.213,st._m('35805C','paint'))
    for z in (2.021,2.051,2.132):box(0,-.07,z,.154,.009,.012,st.cream)
def finger():
    from kit import box,label,face
    import streetlife as st
    box(0,0,1.614,.137,.132,3.383,st.fix)
    for z in [2.356,2.957,3.305]:box(0,0,z,.15,.141,.029,st.bare)
    for k,word in enumerate(['College Green','Council House','Lord Mayor’s Chapel','Bristol Cathedral']):
        h=2.903-k*.151
        for side in (-1,1):
            box(.479,.054*side,h,.907,.018,.143,st.dark)
            y=.066*side
            face([(.926,y,h-.071),(1.019,y,h),(.926,y,h+.071)],st.dark)
            label(word,.413,y*1.05,h,.077,st.cream,0 if side<0 else pi,.695,'Narrow')
            box(.867,.068*side,h,.043,.012,.047,st.gold)
def plane(x,d,a,dl=.21):
    from kit import frame
    u,v,z=coord((d,x))
    surface=asphalt()
    z=surface.height(u,v,z)
    if z is None:raise ValueError(('Off Unity Street',x,d))
    def slope(t):
        lo,hi=(surface.height(u+r*cos(t),v+r*sin(t),z) for r in (-dl,dl))
        if None in (lo,hi):raise ValueError(('Outside channel',x,d,t))
        return (hi-lo)/(2*dl)
    p=slope(a);q=slope(a+pi/2)
    return frame(u,v,z,a,-atan(p),atan(q/sqrt(1+p*p)))
def street(occ):
    import streetlife as st,street_assets as sa,street_drains as dr
    from kit import setgroup,frame
    st._init()
    def fix(x,d,turn,name,r=.265,frog=False):
        u,v,z=g.world(x,-d,13. if frog else ug.grade(d))
        level=footway().height(u,v,z)
        if level is None:raise ValueError(('off footway',x,d,z))
        setgroup('Street | Transport',('Frogmore' if frog else 'Unity Street')+'  /  '+name)
        occ.append((u,v,r))
        return frame(u,v,level,g.THETA+turn)
    with fix(-3.821,19.604,pi/2,'lamp 1 and no right turn'):
        lamp(9.681,1)
        with frame(0,0,0,-pi/2+.149):
            for z in (2.296,2.498):st._lathe(0,0,[(z-.013,.081),(z+.013,.081)],st.zinc,12)
            with frame(0,-.044,0):sa.turn_panel(True)
    with fix(edge(48.185,-1)-.317,48.185,pi/2,'lamp 2 and repeater'):
        lamp(9.721,2)
        with frame(0,0,0,-pi/2+.091):speed()
    with fix(edge(46.952,-1)-.361,46.952,-pi/2,'pay and display',.354):meter()
    with fix(edge(30.012,1)+.289,30.012,-pi/2,'solo motorcycles'):solo()
    with fix(edge(67.881,1)+.319,67.881,-pi/2,'parking plate'):st._parking(5)
    with fix(edge(76.467,-1)-.451,76.467,pi/2,'cathedral fingerpost'):finger()
    with fix(7.742,78.922,-pi/2,'lamp 3'):
        lamp(9.457,3)
        with frame(0,-.03,.074):solo(False)
    with fix(38.704,41.114,-pi/2+.209,'lamp and low bridge',.317,True):
        lamp(9.808,4)
        with frame(0,0,0,pi/2-.34):speed(True)
    from road_sump import UNITY,ORCHARD
    for i,(d,j) in enumerate(UNITY):
        setgroup('Street | Furniture','Unity Street  /  gully '+str(i+1))
        with dr.locations()['unity'+str(i)].placement():dr.grate(i,j)
    for i,(d,j) in enumerate(ORCHARD):
        setgroup('Street | Furniture','Orchard Street  /  gully '+str(i+1))
        with dr.locations()['orchard'+str(i)].placement():
            dr.grate(14+i,j,'diagonal' if j>0 else 'straight')
    # Bases taken from the Unity Street oblique. Seat both wheels
    # across the actual crossfall. The frames face opposite directions.
    for i,(x,d,a) in enumerate([(5.327,80.378,pi+.286),(5.203,81.071,.392)]):
        F=footway()
        h0,h1=[F.height(*coord((d-k*sin(a),x+k*cos(a)))) for k in (-.521,.521)]
        height=F.height(*coord((d,x)))
        with fix(x,d,a,'cycle '+str(i+1),.786):
            with frame(0,0,(h0+h1)*.5-height+.016,0,-atan((h1-h0)/1.042),(-.046,.057)[i]):
                st._bike([5,8][i])


    # The motorcycle belongs to the vehicle collection so it participates
    # in camera masks, even though the four-track suspension test is N/A.
    setgroup('Transport  |  Bristol','Solo  /  roadster  180')
    with plane(3.495,30.796,g.THETA-3.973,.509):
        from roadster import make
        make()
