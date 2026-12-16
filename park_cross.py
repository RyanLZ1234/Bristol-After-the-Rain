"""Walkable splitter at the head of Park Street and its twelve dropped lips.
The seats and kerbs follow the same surface as the paint. No camera-facing
plates or imposters. Coordinates and dates: field_notes_t41.txt.
"""
from kit import *
import streetlife as st
from park_grade import sd,xy,loc,chart,drops,E
from road_skin import asphalt,footway,profile,at,Inlay
from road_sump import locations,PARK
import street_drains
from math import atan2,pi,sin,cos
from random import Random
from functools import lru_cache
ROAD='01  /  Terrain & streets'
T=atan2(E[1],E[0])
def body(V,m,under=.018,side=None):
    # top vertices have counterclockwise orientation, bottom pressed in
    N=len(V)
    if N<3:return
    F=[tuple(range(N)),tuple(reversed(range(N,2*N)))]
    F.extend((j,j+N,(j+1)%N+N,(j+1)%N)for j in range(N))
    mesh(V+[(x,y,z-under)for x,y,z in V],F,[m]+[side or m]*(N+1))
def palette():
    return {kind:[mat('Crossing stud / '+c,c,'foot.block') for c in tones]for kind,tones in
             [('buff',['C1A676','BA9D6F','A9906B','C1A373','B19A72']),
              ('rose',['A46F64','B27668','B67969','B37D70','AC776E'])]}
def extent(r):
    n=int(round(r.W*2/.4))
    return n,3 if r.col=='rose' else 2,.4
def tactile():
    C=palette()
    F=footway()
    for i,r in enumerate(drops):
        rand=Random(31000+i)
        setgroup(ROAD,'Tactile ramp  /  '+r.name)
        H=sd((r.s,0))[2]
        def h(x,y):
            a,b=r.pos(x,y)
            z=F.height(a,b,H)
            if z is None:raise ValueError(('tactile over kerb',r.name,x,y))
            return a,b,z
        n,q,w=extent(r)
        for col in range(n):
            for row in range(q):
                x=(col+.5-n*.5)*w;y=.109+(row+.5)*w
                colour=rand.choice(C[r.col])
                c=w*.5-rand.uniform(.00149,.00221)
                rise=.00867+rand.uniform(-.00064,.00058)
                # Use the actual support triangles, even through an eased
                # corner of the ramp. Sink edges into the parent surface.
                v=[(*r.pos(x+u*c,y+t*c),0.)for u,t in ((-1,-1),(1,-1),(1,1),(-1,1))]
                for part in F.shapes(v,H,rise):
                    a=part[0]
                    for b,d in zip(part[1:],part[2:]):
                        if (b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0])>2.e-8:
                            body([p[:3]for p in (a,b,d)],colour,.0111)
                for j in range(-2,3):
                    for k in range(-2,3):
                        a,b,z=h(x+j*.075,y+k*.075)
                        cyl(a,b,z+rise+.0011,.0138,.0072,colour,9,.0119)
                        cyl(a,b,z+rise+.0048,.0118,.00162,colour,9,.0099)

# Station, west arris, east arris of the median, including the curved
# noses. Moving the outer arrises moves both the stone and the surfacing.
BOTH=[(363.461,.384,.49),(363.553,.194,.674),(363.734,.035,.799),
      (364.441,-.074,.88),(365.328,-.167,.949),(367.612,-.249,1.071),
      (369.94,-.388,1.138),(371.874,-.711,1.076),(373.11,-.96,.812),
      (375.536,-1.355,.423),(378.,-1.675,.015),(379.472,-1.741,-.593),
      (381.062,-1.751,-1.145),(381.451,-1.734,-1.324),(381.703,-1.684,-1.464),
      (381.757,-1.633,-1.551)]
lo=profile(*[(s,d)for s,d,v in BOTH])
hi=profile(*[(s,v)for s,d,v in BOTH])
def falls(s,d):
    k=s+.484*d-373.137
    f=min(1.,max(0.,(abs(k)-1.472)/.615))
    return .0165+.112*f*f*(3-2*f)
@lru_cache(None)
def surface(s,d):
    x,y,z=sd((s,d))
    t=asphalt().height(x,y,z)
    if t is None:raise ValueError(('missing splitter deck',s,d))
    return x,y,t
def seat(s,d):
    x,y,t=surface(s,d)
    return x,y,t+(falls(s,d) if s>=365.206 else .022)
def pavement(s,d,u=.0):
    x,y,t=seat(s,d);return (x,y,t+u)
def splitter():
    r=Random(54511)
    top=mat('Refuge / sandstone dust','897F6A','concrete')
    sand=mat('Refuge / gritty bedding','5E594F','foot.sand')
    tones=[mat('Refuge granite / '+a,a,'stone.kerb')for a in ['A19B91','928F88','8D887E','8F897F','898478','999589']]
    toe=[mat('Refuge setts / '+a,a,'foot.block')for a in ['948475','877969','796D62','917F6A','7B7263','8B816F']]
    mist=mat('Refuge / wet joints','6A5F4F','rubber')
    setgroup(ROAD,'Paving  /  Queen’s Road refuge')
    # Section transitions are continuous apart from the step at the toe.
    # Grit bedding remains visible between adjacent nosings.
    for a,b in zip([v[0]for v in BOTH],[v[0]for v in BOTH][1:]):
        marks=sorted([*np.linspace(a,b,ceil((b-a)/.084)+1),*([365.206] if a<365.206<b else [])])
        def bit(k,u):
            t=k-.00001 if k==365.206 and a<365.206 and (l+h)*.5<365.206 else k
            return pavement(t,lo(t)+(hi(t)-lo(t))*u,-.0047 if t>=365.206 else -.0021)
        for l,h in zip(marks,marks[1:]):
            for u in np.arange(0,1,.2):
                body([bit(l,u),bit(l,u+.2),bit(h,u+.2),bit(h,u)],top if l>=365.206 else sand,.172,sand)
    y0=363.46
    for i in range(12):
        a=y0+.142*i;b=a+.137
        for j in range(-5,6):
            v=.417+j*.125+.0625*(i%2)
            L=max(v-.061,lo(a)+.046,lo(b)+.046);R=min(v+.06,hi(a)-.046,hi(b)-.046)
            if R-L<.026:continue
            pull=r.uniform(.001,.006)
            body([pavement(s,d,pull)for s,d in ((a,L),(a,R),(b,R),(b,L))],r.choice(toe),.036)
    # A rolled stone profile is extruded in short lengths rather than one
    # continuous plastic-looking rim. The little exposed toe has lower edging.
    def block(a,b,j):
        vs=[];fs=[];ms=[]
        m=r.choice(tones)
        marks=np.linspace(a+.00192,b-.00192,max(3,ceil((b-a)/.079)+1))
        rad=.011+r.uniform(0,.005);delta=r.uniform(.002,.0049)
        P=[(.0,-.171),(.001,-rad),(.003,-.005),(.012,.0),(.135,-.0009),(.146,-.004),(.149,-.17)]
        for i,s in enumerate(marks):
            d=(hi if j>0 else lo)(s)
            w=min(1.,(hi(s)-lo(s))/.32)
            k=len(vs)
            for step,dz in P:
                x,y,z=pavement(s,d-j*step*w,dz+delta)
                vs.append((x,y,z))
            if not i:continue
            n=len(P)
            for u in range(n):
                v=(u+1)%n
                face=(k-n+u,k-n+v,k+v,k+u)
                fs.append(face if j<0 else face[::-1]);ms.append(m)
        k=len(vs)-len(P)
        fs.extend([tuple(range(len(P))),tuple(range(k,k+len(P)))])
        ms.extend([sand,sand]);mesh(vs,fs,ms)
    for j in (-1,1):
        s=365.206
        while s<381.757-.005:
            b=min(381.757,s+r.uniform(.462,.867))
            if b>381.54:b=381.757
            block(s,b,j);s=b
    body([pavement(s,d,.0038)for s,d in ((365.206,-.028),(365.206,.811),(365.359,.818),(365.359,-.042))],tones[0],.17)
    # Red blister field follows the two offset pedestrian crossings. Form
    # trapezoidal cuts against both kerbs first and seat each individual dome.
    C=palette()['rose']
    for i in range(8):
        t=371.576+i*.394
        for j in range(4):
            def tile(t,u):
                s=t
                for _ in range(5):
                    d=(lo(s)+.152)*(1-u)+(hi(s)-.152)*u
                    s=t-.484*d
                return s,d
            q=r.choice(C)
            def p(a,b):return pavement(*tile(a,b),.00225)
            ax=t+.0019;bx=t+.3921;ay=j*.25+.005;by=j*.25+.245
            for l in range(4):
                for m in range(3):
                    m0=ay+.08*m;m1=m0+.08;x0=ax+l*.09755;x1=x0+.09755
                    body([p(x0,m0),p(x0,m1),p(x1,m1),p(x1,m0)],q,.015)
            for u in range(5):
                for v in range(5):
                    X,Y,Z=p(t+.048+u*.074,j*.25+.028+v*.0485)
                    cyl(X,Y,Z+.00164,.0138,.007,q,9,.0097)

def controls():
    from street_assets import face_head,near_signal,turn_panel
    st._init()
    setgroup('Street | Transport','Park Street  /  paired refuge heads')
    # Keep-left bollards with rounded shells. Faces look along the lanes.
    def casing(s,d,yaw,on=True):
        if on:X,Y,Z=seat(s,d)
        else:
            X,Y,H=sd((s,d));Z=footway().height(X,Y,H)
            if Z is None:raise ValueError(('bollard off kerb',s,d))
        with frame(X,Y,Z,yaw):
            box(0,0,.016,.327,.342,.069,st.iron)
            box(0,0,.054,.291,.282,.036,st.edge)
            st._plate(0,0,.461,.306,.212,.826,.124,st.cream)
            st._plate(0,0,.344,.33,.218,.62,.061,st.edge)
            for j in (-1,1):
                with frame(0,0,0,(j+1)*pi/2):
                    st._plate(0,-.109,.354,.288,.012,.546,.037,st.traffic)
                    st._plate(0,-.119,.372,.232,.011,.483,.043,st.gold)
                    box(0,-.12,.103,.238,.017,.032,st.bare)
                    for u in (-.121,.121):cyl(u,-.134,.052,.014,.027,st.zinc,7)
            # A blue disc with a light down-left arrow on one face.
            for y,w,k in [(-.101,.166,st.iron),(-.126,.161,st.cream),(-.135,.152,st.roadblue)]:
                beam((0,y,.805),(0,y-.021,.805),w,k,32)
            beam((.071,-.159,.876),(-.066,-.159,.74),.017,st.chalk,8)
            for end in ((-.058,-.159,.823),(.013,-.159,.744)):
                beam((-.073,-.159,.732),end,.014,st.chalk,8)
    casing(366.397,.442,T-pi*.5)
    casing(380.281,-1.236,T+pi*.56)
    casing(372.852,6.637,T+pi*.51,False)
    def pole(s,d,theta,dir,high=True,on=False):
        if on:X,Y,Z=seat(s,d)
        else:
            X,Y,H=sd((s,d));Z=footway().height(X,Y,H)
            if Z is None:raise ValueError(('mast off kerb',s,d))
        with frame(X,Y,Z,T+theta):
            h=3.44 if high else 1.388
            st._lathe(0,0,[(-.13,.079),(.042,.082),(.079,.057),(h-.06,.052),(h-.036,.063),(h,.064),(h+.014,.047)],st.iron,18)
            for z in (.135,.185,1.012,h-.067):cyl(0,0,z,.061,.023,st.bare,18)
            box(0,-.069,.415,.068,.03,.319,st.edge)
            if high:
                with frame(0,0,.368):face_head(dir,True)
                for z in (2.354,3.247):cyl(0,0,z,.074,.063,st.black,16)
                if on:
                    with frame(0,0,.368,pi):face_head(-1,True)
                    with frame(.198,0,-.452,pi):turn_panel(True)
                elif s<374 and d<0:
                    with frame(.19,0,-.447):turn_panel(True)
            with frame(0,0,0,-dir*1.241):
                if high:near_signal()
                else:st._button(1.11)
            if on:box(.194,.124,-.006,.286,.214,.028,st.edge)
    pole(373.497,-5.994,-1.647,1)
    pole(376.964,-6.82,-1.46,-1,False)
    pole(368.048,6.042,1.703,1)
    pole(371.243,6.247,1.49,-1)
    pole(371.013,.468,-1.422,-1,False,True)
    pole(375.477,-.628,1.718,1,True,True)
def bars():
    # Carved-in service covers. Exposed void below the cast webs.
    for index,(ref,s,d,k,j) in enumerate(PARK):
        v=locations()['park'+ref]
        setgroup(ROAD,'Top entry gullies  /  Park Street '+ref)
        with v.placement():street_drains.grate(42+index,j,('diagonal' if index%3==1 or ref in ('P1','P4','P5','P6') else 'flat' if index%2 else None))
    setgroup(ROAD,'Covers  /  rising main')
    for s,d in [(90.83,1.832),(118.43,1.048),(134.035,-.893),(170.742,.74),(194.28,-1.441),
               (211.586,-.973),(234.61,.895),(253.769,.953),(284.338,.16),(291.282,-1.87),
               (313.165,.653),(352.493,-.965),(366.443,-2.117)]:
        street_drains.circle(s,d)
def build():
    bars()
    splitter()
    tactile()
    controls()
