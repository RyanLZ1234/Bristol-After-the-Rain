"""Cantocks Steps. Gardens on the fall, physical cycle parking behind
the parapet and the little wayfinding group at the crown of the hill.
Distances along CANT start at the uppermost riser, downhill is +x.
"""
from tank_stairs import *
from north_gardens import instance,GARDEN as GREEN
from walk_leaves import fine_plant,bud
from walk_axis import HALL
from walk_objects import stand
from math import sqrt
import kit
reed=colours('Cantocks / golden dogwood','706839 7C762D 8F8135 776728 92813B 9B8B41','leaf')
laurel=colours('Cantocks / waxy green','36452E 3C492D 506339 53623C 586C43 525937','leaf')
sage=colours('Cantocks / frosted sage','61734A 6F7455 647456 899264 697457 64765B','leaf')
copperleaf=colours('Cantocks / copper foliage','885839 87562F 774639 6C5432 846239 86602B','leaf')
litter=m('Cantocks / leaf compost','4A412D','soil')
cold=m('Cantocks / black green','2F3130','iron')
flute=m('Cantocks / directional','333635','paint')
milk=m('Cantocks / painted letters','DBDCCF','paint')
banner=m('Cantocks / blue slate','524367','paint')
wire=m('Cantocks / iron scabs','694934','iron')
sorrel=m('Cantocks / weathering steel','77503A','metal')
lightgold=m('Cantocks / inscription','A69775','metal')
def crowns():
    return [(*CANT.point(x,d),h,k,w) for x,d,h,k,w in (
        (3.18,-8.959,4.014,3,.701),
        (2.173,17.627,6.918,1,.791),(18.447,-7.237,6.163,3,.712))]
def roadside(s,d=4.855):
    return CANT.local(*route('Walk').world((s,d))[:2])
def palings(pts,fmt,r):
    # The small retaining wall is deep on the side away from the street,
    # especially where it turns at right angles around the cycle court.
    for j,(a,b) in enumerate(zip(pts,pts[1:])):
        x,d=a;X,D=b
        u,v=CANT.point(x,d);U,V=CANT.point(X,D)
        L=dist(a,b)
        z=fmt(x,d)+.145;Z=fmt(X,D)+.145
        dz=(Z-z)/L
        with frame(u,v,0,atan2(V-v,U-u)):
            n=max(1,round(L/.883))
            wall_run((0,0,min(z,Z)-1.793,z-.08),(L,0,min(z,Z)-1.861,Z-.08),.293,r.choice(buttress),pecks[3],0)
            for k in range(n):
                x0=k*L/n;x1=(k+1)*L/n
                rect(x0+.003,x1-.003,-.188,.188,lambda t,d:z+t*dz,.139,r.choice(capstone))
                if r.random()<.76:
                    pos=.318*x0+.682*x1
                    rect(pos,pos+r.uniform(.033,.131),-.191,-.069,z+pos*dz+.002,.014,r.choice(silt))
                for side in [-1,1]:
                    with frame(0,0,0,pi if side<0 else 0):
                        runnels(r,side*(x0+.018),-.1477,z+x0*dz-.122,.128,r.uniform(.14,.476),r.choice([silt,washed]),4)
            # Traditional square railings, mortised into individual copes.
            count=max(1,int(round(L/1.714)))
            for k in range(count+1):
                q=k*L/count;h=z+q*dz
                if j and k==0:continue
                box(q,0,h+.459,.058,.058,1.022,cold)
                box(q,0,h+.019,.106,.108,.046,cold)
                box(q,0,h+.972,.073,.073,.046,cold)
                cyl(q,0,h+1.014,.024,.066,cold,10)
                sphere(q,0,h+1.056,.041,.041,.049,cold,10,5)
                if r.random()>.38:
                    box(q,.031,h+.066,.026,.005,.034,wire)
                for side in [-1,1]:
                    cyl(q+.033*side,.033*side,h+.042,.008,.016,steel,6)
            for k in range(count):
                pitch=L/count;slots=round(pitch/.126)
                for t in range(1,slots):
                    xx=pitch*(k+t/slots)
                    box(xx,.001,z+xx*dz+.503,.015,.022,.859,cast)
            for h,w in ((.086,.02),(.812,.017),(.942,.022)):
                beam((0,0,z+h),(L,0,Z+h),w,cold,6)
            for k in range(int(L*9)):
                # Leaf caught on the cap by the heel of a post.
                t=r.uniform(0,L);d=r.choice([-1,1])*r.uniform(.017,.132)
                leaf(t,d,z+t*dz+.002,r,length=r.uniform(.026,.067))

def fences(r):
    setgroup(KERB,'Cantocks / garden parapets and cycle court')
    for a,b in ((267.521,286.55),(291.341,303.137),(306.221,307.413)):
        pts=[roadside(s)for s in np.linspace(a,b,max(2,1+round((b-a)/3.181)))]
        palings(pts,level,r)
    p=roadside(298.67)
    # Keep the bed at its surveyed fall and the platform horizontal.
    palings([p,(1.465,-10.105),(3.241,-10.123),(5.236,-10.138)],
             lambda x,d:72.012-.021*(x+1.2)+.004*(d+13.),r)
    # Both runs stop at the street. The flared stone treads meet the beds.
def marker(x,d,a,detail):
    # Small metal work at each end. The top has the approximate mass and
    # silhouette of the original finial. It is not a tracing of the sculpture.
    p=CANT.point(x,d)
    z=level(x,d)
    with frame(*p,z,CANT.a+a):
        box(0,0,.024,.442,.425,.316,seat[2])
        box(0,0,.198,.249,.231,.084,side)
        box(0,0,1.073,.202,.166,1.758,brown)
        for t in [-.089,.089]:
            bar(t,-.088,1.067,.009,.017,1.721,side)
        for D in (.27,1.908):
            box(0,0,D,.211,.177,.03,sorrel)
        with frame(0,-.088,1.072,0,-pi/2):
            label('C A N T O C K S   S T E P S',0,0,0,.074,etched,0,1.438,'Sans')
        box(0,0,1.993,.292,.25,.082,sorrel)
        with frame(0,.021,2.03,.187 if detail else -1.19):
            sphere(.03,0,.146,.148,.096,.159,side,10,5)
            sphere(-.08,-.013,.289,.096,.091,.095,side,9,5)
            for k in (-1,1):
                for p,q,t in [((-.022,.064*k,.189),(-.116,.112*k,.091),.034),
                              ((-.116,.112*k,.091),(-.118,.094*k,.007),.022),
                              ((.097,.063*k,.123),(-.014,.119*k,.055),.041),
                              ((-.014,.119*k,.055),(.074,.106*k,.017),.032)]:
                    beam(p,q,t,side,7)
            pts=[(.123,0,.101),(.194,.018,.09),(.212,.053,.004),(.186,.139,-.062),(.086,.136,-.097)]
            for p,q in zip(pts,pts[1:]):beam(p,q,.014,side,6)
def signs(r):
    setgroup(KERB,'Cantocks / route fingers and street signs')
    # Signposts clear of both the crossing and the open exit of the steps.
    x,d=-.472,-3.217
    with frame(*CANT.point(x,d),level(x,d),CANT.a):
        cyl(0,0,1.56,.06,3.354,steel,14)
        cyl(0,0,.121,.081,.291,lead,10)
        cyl(0,0,3.247,.071,.047,tarnished,14)
        for j,(a,txt,l) in enumerate(((1.626,'Biological Sciences',1.137),(-1.448,'Queen’s Building',1.1),
                (.144,'Chemistry',.809),(-1.476,'Geography',.849),(1.649,'Royal Fort',.859))):
            with frame(0,0,3.111-j*.184,a):
                cyl(0,0,0,.069,.126,zinc,10)
                box(.526*l,0,0,l,.043,.164,paper)
                beam((l+.024,0,-.077),(l+.024,0,.072),.014,tarnished)
                for sign in (1,-1):
                    with frame(0,0,0,pi if sign<0 else 0):
                        label(txt,.515*l*sign,-.027,0,.068,flute,0,l-.192,'Sans')
                        for dz in (-.041,.041):beam(((l-.053)*sign,-.032,dz),(l*sign,-.032,0.),.006,flute,5)
    c=route('Walk')
    x,y,z=c.here(284.076,5.419)
    with frame(x,y,z,c.yaw(284.076)+2.78):
        for s in (-1,1):
            cyl(s*.26,0,.673,.027,1.819,steel,12)
            box(s*.26,0,.029,.103,.102,.112,capstone[2])
        box(0,0,1.313,.847,.054,.578,matt)
        bar(0,-.039,1.509,.842,.032,.164,paper)
        bar(0,-.039,1.231,.842,.034,.403,banner)
        for text,z,w,h,col in [('UNIVERSITY OF BRISTOL',1.517,.735,.046,flute),
                                  ('Research Laboratories',1.334,.747,.054,milk),
                                  ('Chemistry',1.202,.439,.069,milk),
                                  ('Queen’s Building',1.114,.601,.047,milk)]:
            label(text,0,-.061,z,h,col,0,w,'Sans')
        for dx in (-.372,.372):
            for q in (1.563,1.058):beam((dx,-.064,q),(dx,-.016,q),.008,steel,8)
    marker(4.41,3.417,-pi/2,True)
    marker(29.468,3.791,pi/2,False)
    for s,d in ((278.331,4.464),(313.016,3.637)):
        x,y,z=c.here(s,d)
        with frame(x,y,z,c.yaw(s)):streetlamp()
    for u,d in [(6.417,-3.768),(15.031,-3.408),(23.781,3.664)]:
        with frame(*CANT.point(u,d),level(u,d),CANT.a):streetlamp()
def cycles():
    streetlife._init()
    setgroup(KERB,'Tankard / bicycle court  ·  13 stands')
    r=Random(364711)
    # Two opposing banks and three end stands leave the path on x=1.77.
    for i,(x,d,col) in enumerate([(4.12,-10.723,2),(4.137,-11.534,None),(4.208,-12.337,5),
            (4.115,-13.119,1),(4.196,-13.969,4),(-.237,-10.754,0),(-.277,-11.564,1),
            (-.258,-12.415,None),(-.206,-13.247,5),(-.201,-14.117,None),
            (1.02,-10.866,None),(1.806,-10.805,None),(2.582,-10.771,None)]):
        turn=0 if i<5 else pi if i<10 else -pi/2
        stand(*HALL.local(*CANT.point(x,d)),CANT.a+turn-HALL.a+r.uniform(-.047,.056),col)


def shrub(k,r):
    """Broad, irregular thrusts from a woody base. Leave gaps around
    trunks. Fewer, longer upright shoots in front of the lab windows."""
    if k==6:return fine_plant(6,r)
    tone=[sage,reed,laurel,frost,copperleaf,frost][k]
    for j in range(22):
        a=j*2.401+r.uniform(-.234,.283)
        arm=.478*r.uniform(.24,1.11)
        h=(1.224-arm)*r.uniform(.71,1.126)
        x=cos(a)*arm;y=sin(a)*arm
        knee=(x*.278,y*.278,h*.47)
        beam((x*.13,y*.13,-.143),knee,.013,bud,6,.008)
        beam(knee,(x,y,h),.0081,bud,5,.003)
        for v in range(6):
            t=.292+.139*v
            m=(1-t)*.348*r.choice([-1.,1.])
            u=x*t-m*sin(a);v=y*t+m*cos(a);z=h*(t+r.uniform(-.082,.097))
            beam((x*t,y*t,h*t),(u,v,z),.0044,bud,4,.001)
            sprig(u,v,z,r,tone,r.uniform(.73,1.144),k in (0,1,4))
        sprig(x,y,h,r,tone,r.uniform(.841,1.222),k in (0,1,4))
def planting():
    pool={};r=Random(712325)
    def mass(x,d,kind,h,w):
        X,Y=CANT.point(x,d)
        instance(pool,kind,'Cantocks / shrub '+str(kind),(X,Y,level(x,d)-.047),
                 (w*r.uniform(.762,1.127),w*r.uniform(.769,1.137),h),r.random()*tau,
                 lambda:shrub(kind,Random(655256+kind)))
    # Taller silver foliage and yellow-green crown at each side of the
    # staircase. Avoid a continuous wall of cloned hedge along the route.
    for x,d,k,H,count,size in [
         (-.341,-4.891,0,2.208,39,1.312),(.315,-7.831,2,1.869,21,1.371),
         (3.231,-8.027,3,1.218,17,1.247),(.081,4.468,1,2.003,33,1.206),
         (1.048,6.894,3,1.657,23,1.747),(2.118,8.214,2,1.162,8,.94),
         (-1.213,11.444,2,1.963,32,1.571),(-1.443,15.663,4,1.754,26,2.491),
         (-1.438,19.127,0,1.298,13,1.614),(5.713,-5.345,3,.96,9,1.116),
         (11.171,-7.838,5,.936,21,1.622),(13.78,6.631,2,1.178,12,1.036),
         (18.55,-7.431,2,1.557,19,1.603),(21.161,5.55,5,1.297,13,1.112),
         (23.827,-5.761,3,.951,18,1.41),(25.41,5.748,4,1.478,19,1.485)]:
        for j in range(count):
            a=j*2.414;l=(j/count)**.68
            i=x+l*size*cos(a);v=d+l*size*1.081*sin(a)
            if i<-1.076 and v<0:continue
            if v>0 and i<-1.451-(v-2)*.13:continue
            if abs(v)<3.592 or abs(v)>9.373 and v<0:continue
            if v>0 and (8.744<i<12.793 or i>3 and v>7.712):continue
            mass(i,v,k if j%6 else 3,r.uniform(.923,1.331)*H*(1-.542*l),r.uniform(.946,1.464))
    # Low yew on the inside edge of the exit. Keep the site plaque legible.
    for j in range(64):
        a=r.uniform(272.24,285.49);d=r.uniform(5.38,6.437)
        x,v=roadside(a,d)
        if v>3.681 and (a<282.12 or abs(a-284.076)>.65 or d>6.03):
            mass(x,v,3 if j%3 else 2,r.uniform(.421,1.064)*(.78+.21*sin(a*1.21)),r.uniform(.58,.984))
    # Scrubby groundcover, break into distinct drifts with short bare gaps.
    for j in range(510):
        x=r.uniform(.033,26.145);side=r.choice([-1,1])
        if side>0 and (9.041<x<12.763 or 3.931<x<4.82):continue
        d=side*(3.677+r.random()**1.82*2.046)
        s=sin(x*.917+side*2.61)+.6*sin(x*2.893-side)
        if s<r.uniform(-1.57,.814):continue
        k=r.choice([2,2,3,3,5,6])
        mass(x,d,k,r.uniform(.24,.632)*(1+.231*s),r.uniform(.412,.863))
    # Additional slope-following roots and fallen foliage keep the
    # undersides grounded in all directions.
    setgroup(GREEN,'Cantocks / bank debris')
    with frame(*CANT.place()):
        for X,Y,h,k,w in crowns():
            x,d=CANT.local(X,Y)
            for j in range(8):
                a=j*.783+r.uniform(-.253,.183)
                length=r.uniform(.298,.819)
                f=x+cos(a)*length;g=d+sin(a)*length
                beam((x,-d,level(x,d)+r.uniform(.024,.147)),(f,-g,level(f,g)-.023),.063*w,bark,6,.021)
        for j in range(2561):
            x=r.uniform(-.751,26.652);d=r.choice([-1,1])*(3.531+r.random()**2*4.29)
            if d>0 and 9.053<x<12.893:continue
            if j%15==0:
                z=level(x,d)
                for k in range(14):
                    y=r.uniform(-.123,.128);a=r.uniform(-.147,.182)
                    h=r.uniform(.051,.237)
                    face([(x,-d,z-.042),(x+.007,-d-.004,z-.045),
                          (x+.4*y,-d+.5*a,z+.7*h),(x+y,-d+a,z+h)],r.choice(frost))
            else:leaf(x,-d,level(x,d)+.011,r)
def toe():
    # Bound mineral strip in front of the garden rail. Close the green
    # seam between the flag edge, the short stone return and the soil.
    r=Random(756202)
    c=route('Walk')
    setgroup(KERB,'Cantocks / mineral verge')
    def pos(s,d):
        x,y=c.world((s,d))[:2]
        return x,y,floor_z(x,y)+.003
    for lo,hi in [(267.671,286.484),(291.624,298.21)]:
        n=ceil((hi-lo)/.209)
        for k in range(n):
            a=lo+(hi-lo)*k/n;b=lo+(hi-lo)*(k+1)/n
            L=4.561;R=4.881
            plate([pos(s,d)for s,d in [(a,L),(a,R),(b,R),(b,L)]],.044,r.choice(silt))
            for j in range(r.randrange(5,13)):
                x,y,z=pos(r.uniform(a,b),4.7-r.random()**2*.162)
                if j%4:
                    leaf(x,y,z+.006,r,length=r.uniform(.017,.064))
                else:
                    sphere(x,y,z+.002,.011,.013,.009,r.choice(silt),5,3)
        for j in range(round((hi-lo)*53)):
            s=r.uniform(lo,hi);d=r.uniform(5.044,5.822)
            x,y,z=pos(s,d)
            if j%4:leaf(x,y,z,r)
            else:
                for k in range(7):
                    a=r.uniform(-.073,.07);u=r.uniform(-.049,.067)
                    face([(x,y,z-.012),(x+.009,y,z-.012),(x+.56*a,y+.61*u,z+.065),(x+a,y+u,z+r.uniform(.076,.184))],r.choice(frost))
def build():
    r=Random(6879)
    toe()
    fences(r)
    signs(r)
    cycles()
    planting()
    import tank_crown
    tank_crown.build()
