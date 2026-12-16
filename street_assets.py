"""Bristol public realm fixtures. See road_markings.txt for provenance.
The mast post is the set-out point. Ends, fixings and sign offsets are modelled
in the local frame of the post. +X points uphill, -Y to the road's right.
"""
from kit import *
import streetlife as st
from road_section import world,cross
from road_skin import edge,footway

def mount(s,d):
    x,y,z,dx,dy=cross(s)
    x+=d*dx;y+=d*dy
    h=footway().height(x,y,z)
    if h is None:raise ValueError(('fixture off paving',s,d))
    return float(x),float(y),float(h),atan2(dx,-dy)
def fix(s,d,name,occ,r,turn=0,group='Street | Transport'):
    x,y,z,t=mount(s,d)
    occ.append((x,y,r))
    setgroup(group,name)
    return frame(x,y,z,t+turn)

def light(s,d,occ):
    st._init()
    with fix(s,d,'Blenheim  /  %.2f'%s,occ,.535,0 if d<0 else pi,'Street | Furniture'):
        st._council_pendant(False)
        for h in [1.16,1.388]:
            cyl(0,0,h,.115,.014,st.bare,18)
        # Inspection hatch, number tile and small joint box at the base.
        box(0,-.109,.758,.103,.026,.395,st.edge)
        box(0,-.129,.758,.075,.013,.342,st.iron)
        for h in (.621,.89):beam((0,-.132,h),(0,-.14,h),.009,st.bare,6)
        st._plate(0,-.117,1.274,.137,.019,.084,.016,st.cream)
        box(0,-.129,1.274,.092,.009,.043,st.iron)
        for j in range(4):box((j-1.5)*.022,-.136,1.275,.01,.004,.026 if j!=2 else .016,st.cream)

def column(h):
    st._lathe(0,0,[(-.131,.049),(.11,.049),(.151,.037),(h-.014,.037),
                   (h,.041),(h+.029,.04),(h+.034,.008)],st.bare,12)
    cyl(0,0,.037,.052,.094,st.edge,12)

def ties(h,w=.334):
    for z in [h-.101,h+.101]:
        box(0,-.041,z,w,.029,.026,st.edge)
        cyl(0,0,z,.046,.022,st.zinc,12)
        for i in (-.051,.051):
            beam((i,.006,z),(i,-.047,z),.009,st.bare,6)

def stop_panel():
    """Chamfered returns on the aluminium face of the octagonal sign."""
    column(2.873)
    ties(2.418,.478)
    box(0,-.082,2.861,.083,.291,.046,st.bare)
    box(0,-.207,2.849,.321,.117,.077,st.edge)
    box(0,-.207,2.809,.299,.103,.013,st.cream)
    box(0,.061,2.343,.131,.11,.311,st.edge)
    for y,r,d,m in [(-.074,.366,.038,st.bare),(-.096,.361,.011,st.cream),
                     (-.105,.338,.012,st.signred)]:
        p=[(r*cos((i+.5)*pi/4),r*sin((i+.5)*pi/4)+2.417) for i in range(8)]
        v=[(x,y+b*d/2,z) for b in (-1,1) for x,z in p]
        mesh(v,[tuple(range(8)),tuple(reversed(range(8,16)))]+[
             ((i+1)%8,i,8+i,8+(i+1)%8) for i in range(8)],m)
    label('STOP',0,-.114,2.417,.313,st.cream,0,.532,'Sans')

def turn_panel(mounted=False):
    if not mounted:column(2.676)
    ties(2.397)
    for y,r,m in [(-.079,.307,st.bare),(-.099,.301,st.signred),(-.121,.241,st.cream)]:
        beam((0,y+.015,2.396),(0,y-.009,2.396),r,m,48)
    with frame(0,-.139,2.396):
        st._chain([(-.071,0,-.174),(-.071,0,.046),(-.041,0,.073),(.109,0,.073)],.032,st.black,8)
        face([(.059,-.004,-.012),(.172,-.004,.073),(.059,-.004,.159)],st.black)
        with frame(0,-.036,0,pitch=pi/4):
            box(0,0,0,.061,.009,.546,st.signred)

def weight_panel():
    """The back of the illuminated STOP sign carries the bridge limit."""
    with frame(0,-.169,2.262):
        for dz in (-.32,.32):
            box(-.031,.061,dz,.442,.025,.035,st.edge)
            box(-.031,.109,dz,.048,.111,.032,st.bare)
        st._plate(0,.027,0,.647,.041,1.157,.028,st.bare)
        st._plate(0,.002,0,.631,.014,1.142,.022,st.black)
        st._plate(0,-.008,.353,.601,.01,.404,.019,st.cream)
        st._plate(0,-.009,-.214,.601,.011,.698,.015,st._m('A6A8A1','paint'))
        for k,word in enumerate(('WEAK','BRIDGE')):
            label(word,0,-.019,.427-.158*k,.166,st.black,0,.542,'Narrow')
        for y,r,m in [(-.015,.298,st.signred),(-.028,.234,st.cream)]:
            beam((0,y,-.196),(0,y-.013,-.196),r,m,48)
        label('7.5t',0,-.046,-.133,.224,st.black,0,.402,'Sans')
        label('m g w',0,-.046,-.299,.094,st.black,0,.305,'Sans')

def parking():
    with frame(0,-.236,2.336):
        for y,h,w,m in [(.049,.344,.843,st.bare),(.018,.339,.835,st.cream),(-.001,.311,.815,st.black),(-.02,.286,.79,st.cream)]:
            st._plate(0,y,0,w,.023,h,.02,m)
            face([(w*.5-.06,y-.012,-h*.5),(w*.5+.113,y-.012,0),(w*.5-.06,y-.012,h*.5)],m)
        box(-.255,-.034,0,.217,.015,.214,st.roadblue)
        label('P',-.255,-.045,0,.208,st.cream,0,.179,'Sans')
        for i,t in enumerate(('College','Street')):
            label(t,.077,-.044,.063-.124*i,.118,st.black,0,.371,'Sans')
        st._chain([(.283,-.052,-.109),(.355,-.052,.0),(.283,-.052,.109)],.025,st.black)
        for h in (-.091,.091):
            box(0,.092,h,.623,.039,.035,st.edge)
            box(0,.168,h,.041,.144,.038,st.bare)
            cyl(0,.236,h,.044,.026,st.zinc,12)

def taxi_plate(every=False,mounted=False):
    if not mounted:column(2.59)
    h=2.372
    if mounted:
        for z in (h-.102,h+.101):cyl(0,0,z,.103,.025,st.bare,16)
    else:ties(h)
    with frame(0,-.059 if not mounted else -.126,h):
        st._plate(0,-.018,0,.523,.033,.293,.024,st.bare)
        st._plate(0,-.041,0,.514,.018,.284,.024,st.traffic)
        st._plate(0,-.053,0,.492,.009,.266,.018,st.black)
        st._plate(0,-.062,0,.477,.011,.251,.014,st.traffic)
        for y,r,m in [(-.069,.063,st.signred),(-.078,.05,st.roadblue)]:
            beam((-.157,y,.032),(-.157,y-.008,.032),r,m,24)
        beam((-.196,-.091,.071),(-.118,-.091,-.007),.007,st.signred,8)
        if every:beam((-.196,-.091,-.007),(-.118,-.091,.071),.007,st.signred,8)
        label('No stopping' if every else 'No waiting',.059,-.073,.058,.058,st.black,0,.292,'Sans')
        label('except taxis',.059,-.073,-.002,.06,st.black,0,.312,'Sans')
        if every:label('at any time',.011,-.074,-.078,.051,st.black,0,.307,'Sans')
        else:
            # Hours vary. A clock glyph is indicative; no invented times.
            beam((-.149,-.07,-.076),(-.149,-.077,-.076),.028,st.iron,18)
            beam((-.149,-.077,-.076),(-.149,-.083,-.076),.021,st.traffic,18)
            st._chain([(-.149,-.088,-.061),(-.149,-.088,-.076),(-.138,-.088,-.076)],.0024,st.iron)
            for j in range(2):
                for i,w in enumerate([.049,.018,.048,.028,.067]):
                    box([-.072,-.025,.018,.059,.118][i],-.072,-.067-j*.021,w,.004,.012,st.dark)

def rank_head():
    column(2.938)
    for ori in (0,pi):
        with frame(0,0,2.709,ori):
            ties(0,.38)
            st._plate(0,-.076,0,.524,.041,.403,.033,st.bare)
            st._plate(0,-.1,0,.512,.017,.391,.027,st.cream)
            st._plate(0,-.114,0,.493,.014,.371,.023,st.roadblue)
            label('TAXIS',0,-.126,.079,.147,st.cream,0,.421,'Sans')
            box(0,-.126,-.065,.441,.01,.134,st.cream)
            label('3 spaces',0,-.135,-.06,.094,st.black,0,.383,'Sans')

def face_head(side,second):
    # Forward and return signal faces are on the same mast. Both approaches
    # use the same vehicular indication at this mid-block pedestrian crossing.
    with frame(side*.288,-.144,2.435):
        for z in [-.438,.438]:
            box(-side*.136,.094,z,.381,.076,.055,st.iron)
            box(-side*.279,.121,z,.058,.161,.046,st.iron)
            for i in (-1,1):box(.154*i,.091,z,.02,.024,.043,st.zinc)
        st._plate(0,.046,0,.397,.15,1.035,.061,st.black)
        st._plate(0,-.04,0,.465,.03,1.111,.058,st.cream)
        st._plate(0,-.062,0,.423,.021,1.055,.044,st.black)
        for j in range(3):
            h=.328*(1-j)
            beam((0,-.074,h),(0,-.113,h),.139,st.edge,24)
            beam((0,-.114,h),(0,-.133,h),.121,st.black,24)
            lens=st.green if j==2 else st.off
            beam((0,-.129,h),(0,-.137,h),.103,lens,24)
            sphere(0,-.133,h,.101,.014,.101,lens,16,7)
            arc=[pi*(-.125+k/16) for k in range(21)]
            front=[(.136*cos(a),-.14-(.135 if second else .17)-.052*sin(a),h+.136*sin(a)) for a in arc]
            vs=[(x,-.104,z) for x,y,z in front]+front
            n=len(arc)
            mesh(vs,[(k,k+1,k+1+n,k+n) for k in range(n-1)],st.black)
            st._chain(front,.0037,st.iron,5)
            for i in (-1,1):box(.14*i,-.101,h,.021,.051,.015,st.fix)

def near_signal():
    """Nearside red figure facing pedestrians at the kerb, with push button."""
    st._button()
    st._plate(0,-.134,1.496,.191,.154,.257,.03,st.traffic)
    st._plate(0,-.215,1.496,.173,.036,.238,.026,st.black)
    for j in (0,1):
        h=1.548-.108*j
        m=st.off if j else st.red
        sphere(0,-.236,h+.029,.011,.004,.011,m,7,5)
        box(0,-.236,h,.019,.004,.035,m)
        for i in (-1,1):
            beam((0,-.236,h-.012),(i*(.012+j*.015),-.236,h-.043),.007,m,6)
            beam((0,-.236,h+.012),(i*(.016+j*.013),-.236,h-.012),.006,m,6)
    box(0,-.233,1.61,.194,.114,.018,st.black)
    cyl(0,-.129,.928,.012,.048,st.zinc,10)
    cyl(0,-.129,.902,.023,.031,st.iron,12,.012)

def half_cross(s,d,side):
    h=3.105
    st._lathe(0,0,[(-.113,.084),(.036,.083),(.091,.059),(.221,.054),(h-.04,.05),
             (h-.036,.061),(h,.062),(h+.008,.043)],st.iron,16)
    for u in [.116,.32,1.044,1.448,1.583,h-.079]:
        cyl(0,0,u,.058,.027,st.edge,12)
    for u in [1.994,2.874]:cyl(0,0,u,.068,.099,st.edge,16)
    for fac in (-1,1):
        with frame(0,0,0,fac*pi/2):
            face_head(1,fac!=side)
    if side==1:
        control('Bridge mast',0,0,3.113)
        control('Bridge green',-.28,-.288,2.107)
    # Head and push-button face someone waiting beside the tactile stem.
    with frame(0,0,0,-side*pi/2-.331):
        near_signal()
    # Small detector head and cantilever.
    with frame(0,0,2.989,side*pi/2):
        box(0,-.048,0,.046,.184,.061,st.edge)
        with frame(0,-.135,.022,roll=.14):
            box(0,0,.0,.101,.132,.068,st.iron)
            beam((0,-.068,0),(0,-.076,0),.027,st.black,12)
    cyl(.0,.0,.027,.108,.073,st.edge,12)
    box(0,0,.004,.275,.283,.016,st._m('655C50','concrete'))

def controls(occ,station=16.58,span=4.137):
    st._init()
    for j in (-1,1):
        s=station+j*(span*.5+.134)
        d=edge(s,j)+j*.396
        with fix(s,d,'Mast  /  %+.2f %+.2f'%(s,d),occ,.47):
            half_cross(s,d,j)

def garden(occ):
    """Loose black chains behind the projecting row of pavement bollards."""
    import parkbed
    from road_skin import Street
    grass=Street(('grass',))
    # Follow the lawn and turn inwards before the existing Frog Lane steps.
    pts=next(v['pts'] for v in city['surfaces'] if v['id']==186739192)
    from road_section import local
    def adjusted(p):
        s,d=local(*p[:2]);s=max(6.681,min(17.276,s))
        return world(s,max(-18.706,min(d,-9.227)))[:2]
    pts=[adjusted(p) for p in pts]
    chain=[];st._init()
    setgroup('Street | Furniture','College Green  /  boundary of corner lawn')
    for a,b in zip(pts,pts[1:]+pts[:1]):
        L=dist(a,b)
        n=max(1,round(L/2.07))
        for i in range(n):
            x,y=[p+(q-p)*i/n for p,q in zip(a,b)][:2]

            s,d=local(x,y);h=world(s)[2]
            z=grass.height(x,y,h) or footway().height(x,y,h)
            if z is None:raise ValueError(('floating chain post',s,d))
            occ.append((x,y,.241));chain.append((x,y,z+.782))
            st._lathe(x,y,[(z-.141,.057),(z+.025,.056),(z+.041,.043),(z+.711,.034),
                    (z+.727,.046),(z+.763,.042),(z+.79,.035),(z+.824,.014)],st.iron)
            sphere(x,y,z+.825,.047,.047,.052,st.iron,10,6)
            cyl(x,y,z+.764,.048,.016,st.edge,12)
    for a,b in zip(chain,chain[1:]+chain[:1]):
        p=Vector(a);q=Vector(b);L=(q-p).length
        u=(q-p).normalized()
        v=Vector((u.y,-u.x,0))
        n=max(10,int(L/.061))
        def curve(t):return p+(q-p)*t-Vector((0,0,.489*t*(1-t)*L))
        for k in range(n):
            A=curve(k/n);B=curve((k+1)/n)
            r=.0149*(v if k%2 else u.cross(v))
            a=A-u*.008;b=B+u*.008
            # Small open oval links, alternating planes.
            for start,end in [(a+r,b+r),(a-r,b-r),(a+r,a-r),(b+r,b-r)]:
                beam(start,end,.0051,st.iron,4)
    setgroup('Street | Furniture','College Green  /  cast-iron posts')
    for i,(a,d) in enumerate([(-10.32,-5.31),(-8.254,-5.394),(-6.114,-5.425),
                      (-4.037,-5.451),(-1.94,-5.429),(.242,-5.415),(2.425,-5.414),
                      (4.53,-5.436),(6.619,-5.474),(1.865,-6.43)]):
        x,y,z,t=mount(a,d)
        occ.append((x,y,.265))
        with frame(x,y,z,t):
            st._bollard(1)
            cyl(0,0,.853,.076,.021,st.edge,12)
def information():
    # The text identifies local destinations. The little diagram is drawn in
    # the model, with distances simplified; it contains no municipal map image.
    ink=st._m('164250','paint');ochre=st.traffic
    box(0,0,1.092,.682,.139,2.391,st.iron)
    for k in (-.354,.354):
        box(k,0,1.109,.042,.164,2.374,st.edge)
        box(k,0,.032,.117,.248,.118,st.iron)
        for t in (-.098,.098):cyl(k,t,.094,.017,.021,st.zinc,6)
    for side in (0,pi):
        with frame(0,0,0,side):
            box(0,-.074,1.332,.657,.034,1.824,ink)
            box(0,-.094,2.194,.649,.012,.098,ochre)
            label('Bristol',0,-.106,2.196,.086,st.black,0,.517,'Sans')
            label('College Green',0,-.104,2.063,.083,st.cream,0,.565,'Sans')
            box(0,-.097,1.26,.598,.012,.878,st.cream)
            for i,t in enumerate(['City centre','Cathedral','Park Street']):
                label(t,-.042,-.103,1.946-i*.082,.054,st.cream,0,.412,'Sans')
                z=1.941-i*.082
                j=(1 if i!=1 else -1)*(1 if not side else -1)
                st._chain([(.183,-.104,z),(.232,-.104,z)],.005,st.cream)
                x=.209+.029*j
                st._chain([(x-.017*j,-.104,z-.014),(x,-.104,z),(x-.017*j,-.104,z+.014)],.004,st.cream)
            for i in range(-3,4):
                for j in range(4):
                    box(i*.08,-.106,1.131+j*.161-i*.021,.064,.005,.121,st.bare,0)
            box(-.113,-.11,1.171,.162,.006,.29,st._m('76A885','paint'))
            st._chain([(-.21,-.118,.884),(.081,-.118,1.321),(.105,-.118,1.653)],.014,ochre)
            beam((.062,-.118,1.306),(.062,-.125,1.306),.021,st.signred,16)
            for i in range(3):box(0,-.11,.709-.043*i,.515-i*.04,.008,.016,st.bare)

def bridge(occ):
    st._init()
    controls(occ);garden(occ)
    with fix(-3.553,8.642,'Unity Street  /  601.1',occ,.369,.156):
        stop_panel()
    import unity_lane
    unity_lane.street(occ)
    with fix(71.068,-8.742,'St George’s Road  /  stop and bridge plates',occ,.407,pi-.041):
        stop_panel()
        with frame(0,0,0,pi):weight_panel()
    with fix(71.936,-11.85,'St George’s Road  /  temporary cone',occ,.354):
        st._cone()
    with fix(-13.324,-9.698,'College Green  /  C10',occ,.61,pi/2-.14):
        information()
    for a,d in [(40.33,6.80),(71.55,6.60)]:light(a,d,occ)
    for a,d in [(-77.21,-8.57),(-57.27,-8.12),(39.013,-5.06),(51.89,-5.20),(71.55,6.6)]:
        with fix(a,d,'Taxi plates  /  %+.2f'%a,occ,.31,0 if d<0 else pi):
            taxi_plate(a>0 and d<0,a==71.55)
    with fix(55.55,-5.367,'Park Street  /  taxi head',occ,.42,pi/2):
        rank_head()
    with fix(59.25,-5.091,'St George’s Road  /  College Street car park',occ,.41,pi/2-.095):
        column(2.525)
        parking()
    import pizzarova
    pizzarova.street(occ)
