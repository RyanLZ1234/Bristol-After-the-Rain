"""Royal Fort Gardens. The service gap, gate 257126827, retaining wall
103009757 and the blocked arch seen from the motorcycle bays. Heights
at the coping and the positions of the notices are estimates from photos.
"""
from tank_landing import *
from walk_wall import length,stain as caps
from walk_leaves import sprig,frost
from walk_objects import slateblue,grit
from north_gardens import bark
from tank_court import field
from road_skin import COURSE,FILM
from math import ceil,asin,sqrt
import kit

points=colours('Tankard / ironstone','875041 904732 774339 985540 83483A 7B4337 874537','stone.split')
wallsoil=colours('Tankard / damp stone','4D4A3A 4B443E 675B44 575846 433F34 585240 544D37','stone.soiled')
salt=colours('Tankard / mortar weep','887E67 8A755F 998771 A29179 A28B74 9A9079','stone.soiled')
siltpath=m('Tankard / self-binding gravel','917E63','road.grit')
heal=m('Tankard / loam','796A51','road.grit')
sandy=colours('Tankard / spilt grit','857461 867259 9D8A6D 766652 836C52 776955','stone.tread')
turned=m('Tankard / hydrant','C7AB44','paint')
aqua=m('Tankard / tag','477275','paint')
muster=m('Tankard / assembly','29734D','paint')
cable=m('Tankard / rubber','2A2A26','iron')
path=Edge(GARDEN[4],GARDEN[5])
arch=Edge(GARDEN[5],GARDEN[6])
side=Edge(GARDEN[6],GARDEN[7])
back=Edge((-136.455,341.722),SCREEN[0])
tail=Edge(GARDEN[7],GARDEN[8])
FIRST=74.273
def rock(a,b,top,end,r):
    w=dist(a,b)
    n=max(1,ceil(w/2.14))
    def vertex(k):
        t=k/n
        x=a[0]+t*(b[0]-a[0]);y=a[1]+t*(b[1]-a[1])
        return x,y,floor_z(x,y)-.831,top+t*(end-top)
    for i in range(n):length(vertex(i),vertex(i+1),r,False)
    from tank_masonry import bed
    bed(Edge(a,b),top,end,Random(round(a[0]*3909+343*a[1])))

def opening(r):
    # Centre the two treads on the OSM path; the flanking walls follow
    # their own survey directions. Projecting jambs absorb the difference.
    setgroup(KERB,'Tankard / two gate steps')
    with frame(*BRICK_DOOR.place()):
        with frame(0,0,0,-pi/2):
            step(-.827,.827,-.417,0.,72.064,r,.262,False,True,warm)
            step(-.827,.827,-.83,-.417,72.228,r,.237,False,True,warm)
            for k in range(3):
                rect(-.83+k*.555,-.279+k*.555,-1.243,-.821,72.238,.152,r.choice(warm))
            for i in (-1,1):
                box(i*.977,0,72.99,.319,.704,2.214,washed[0])
                for j in range(8):
                    z=71.864+j*.276
                    w=.327+(.058 if (j+int(i>0))%2==1 else .0)
                    box(i*(.815+w/2),.019,z+.137,w,.739,.267,r.choice(warm))
                box(i*.96,0,74.071,.362,.793,.092,r.choice(greenstone))
                for z in [72.328,73.115,73.72]:
                    beam((i*.916,-.366,z),(i*.916,-.378,z),.019,iron,8)
            box(.0,.019,74.181,2.352,.74,.191,warm[2])
            box(.0,-.347,74.248,2.349,.045,.052,washed[2])
            for j in range(5):box((j-2)*.472,0.,74.333,.466,.823,.127,r.choice(caps))
            beam((-1.203,-.302,74.073),(-1.203,-.318,72.672),.011,cable,7)
            box(-1.226,-.281,73.858,.166,.29,.134,iron)
            box(-1.226,-.379,73.858,.272,.113,.235,lead)
            box(-1.226,-.427,73.858,.242,.159,.21,bulb)
            for u in [-.112,.112]:bar(-1.226+u,-.504,73.858,.011,.023,.225,iron)
            box(.992,-.373,73.243,.246,.031,.326,marine)
            label('ROYAL FORT',.992,-.395,73.295,.036,paper,0,.212,'Sans')
            label('GARDENS',.992,-.395,73.234,.033,paper,0,.191,'Sans')
            for x in (-.534,.768):
                for t in range(29):
                    j=r.uniform(-.108,.099)
                    y=r.uniform(-.087,.715)
                    leaf(x+j,y,GATE+.004+(.163 if y>.01 else 0.)+(.164 if y>.419 else 0.),r)
    # The disc belongs on the wall before the pedestrian entrance.
    before=Edge(*GARDEN[:2])
    with frame(*before.place()):
        x=4.082;h=73.42
        beam((x,-.179,h),(x,-.331,h),.251,lead,36)
        beam((x,-.322,h),(x,-.348,h),.244,paper,36)
        beam((x,-.34,h),(x,-.351,h),.231,slateblue,36)
        bar(x-.053,-.355,h,.241,.008,.052,paper)
        face([(x+.027,-.361,h-.119),(x+.185,-.361,h),(x+.027,-.361,h+.119)],paper)
        box(5.76,-.251,73.296,.232,.052,.314,paper)
        box(5.76,-.287,73.37,.208,.024,.139,muster)

def placard(height=2.147):
    # Split enamel and screws stand away from the backing. Avoid
    # made-up legal wording on the unreadable lines of the notice.
    with frame(0.,0.,height):
        box(0.,0.,0.,.478,.039,.684,lead)
        box(0.,-.021,0.,.461,.013,.663,paper)
        bar(0.,-.029,.254,.46,.011,.147,marine)
        label('P',-.164,-.041,.253,.118,paper,0,.103,'Sans')
        label('PARKING',.055,-.041,.252,.051,paper,0,.294,'Sans')
        label('University of Bristol',0.,-.037,.117,.031,iron,0,.413,'Sans')
        label('Tankard’s Close',0.,-.037,.065,.041,marine,0,.396,'Sans')
        for z in (.014,-.199):
            bar(0.,-.031,z,.372,.003,.005,marine)
        # At this distance the small print only resolves as broken lines.
        # Do not infer fees, hours or authorisation rules from blurred text.
        r=Random(8747)
        for j in range(6):
            t=-.178;right=.144 if j%3==2 else .179;z=-.026-.025*j
            while t<right-.003:
                h=r.uniform(.013,.022)
                k=min(t+r.uniform(.004,.013),right)
                bar((k+t)*.5,-.03,z,k-t,.002,h,lead)
                t=k+r.choice([.0015,.0016,.0013,.0013,.002,.012])
        label('BRISTOL',0.,-.038,-.247,.041,marine,0,.33,'Sans')
        for z in (-.279,.163):
            for x in (-.197,.197):beam((x,-.04,z),(x,.017,z),.009,steel,7)
def notices(r):
    with frame(*path.place()):
        q=8.447
        with frame(q,-q*.68/10.39-.352,72.171,-.065):
            box(0.,.127,1.846,.069,.161,1.096,lead)
            placard(2.046)
            x=1.013
            box(x,.059,1.674,.436,.138,.572,muster)
            label('Assembly',x,-.017,1.554,.068,paper,0,.373,'Sans')
            label('point',x,-.017,1.484,.061,paper,0,.264,'Sans')
            for dx in [-.059,0,.059]:
                beam((x+dx,.02,1.842),(x+dx,-.027,1.842),.022,paper,11)
                bar(x+dx,-.02,1.76,.04,.02,.093,paper)
            for i in (-1,1):
                for j in (-1,1):
                    a=x+i*.11;z=1.793+j*.067
                    beam((a,-.021,z),(a+i*.073,-.021,z+j*.072),.009,paper,5)
                    beam((a,-.021,z),(a+i*.044,-.021,z),.008,paper,5)
                    beam((a,-.021,z),(a,-.021,z+j*.044),.008,paper,5)
        for a,h in [(2.214,1.083),(2.444,1.076),(2.663,1.085),(2.267,.783)]:
            with frame(a,-.309-a*.065,72.04+h,-.065):
                box(0,.0,0,.188,.091,.231,paper if h>1 else turned)
                if h<1:label('H',0,-.053,0.,.216,iron,0,.161,'Sans')
                else:
                    bar(0.,-.048,0.,.174,.023,.219,aqua)
                    for z in (.036,-.026,-.079):bar(0.,-.062,z,.114,.009,.014,paper)


def blocked(r):
    # A slightly segmental outer brick arch. Build the voussoirs about
    # the centre of curvature, not the midpoint of a semicircle.
    setgroup(KERB,'Tankard / blocked opening and ivy')
    with frame(*arch.place()):
        with frame(1.082,0.,floor_z(*arch.point(1.082,.426))):
            half=.503;spring=1.919;rise=.158
            radius=.5*(half*half/rise+rise);sweep=asin(half/radius)
            def at(a,dr):return (radius+dr)*sin(a),spring+rise-radius+(radius+dr)*cos(a)
            # Narrow limestone plugs where the gate fixings used to be.
            box(0.,-.243,.945,1.407,.044,2.212,salt[1])
            box(0.,-.244,1.993,.97,.044,.323,salt[0])
            for s in [-1,1]:
                for k in range(26):
                    h=(k+.5)*spring/26.
                    dx=.181 if k%2 else .218
                    bar(s*(.501+dx*.5),-.257,h,dx,r.uniform(.074,.087),spring/26.-.009,r.choice(points))
                    if k in (4,16):bar(s*.569,-.297,h,.082,.024,.054,iron)
            for j in range(17):
                a=-sweep+2*sweep*j/17+.003;b=-sweep+2*sweep*(j+1)/17-.003
                pts=[at(a,0),at(b,0),at(b,.208),at(a,.208)]
                d=r.uniform(.296,.312)
                paint=r.choice(points)
                vs=[(x,-z,h) for z in (.219,d)for x,h in pts]
                mesh(vs,[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],paint)
            # Duller infill with runs of pale bloom low down, no black decal.
            base=[*points,*points[2:],wallsoil[3]]
            for j in range(28):
                z=-.074+j*.076
                x=-.499
                while x<.492:
                    widths=(.107 if j%2 and x<-.497 else .219)
                    x1=min(.499,x+widths)
                    maxh=min(sqrt(radius**2-max(x**2,x1**2))+spring+rise-radius-z,.076)
                    if maxh>.018:
                        bar((x+x1)/2,-.25,z+maxh*.5,x1-x-.009,r.uniform(.047,.062),maxh-.011,r.choice(wallsoil if z<.364 else base))
                    x=x1
            bar(.013,-.277,.032,1.475,.127,.127,caps[3])
        # Trails stain a one to two metre fan below an overhanging crown.
        for x in [1.692,2.011,2.356,2.533,3.612,4.393,4.677,7.166,9.841,10.494,10.563]:
            h=75.816+r.uniform(-.039,.034)
            for j in range(r.randint(4,9)):
                t=x+r.gauss(0.,.168);l=r.uniform(.427,2.587)
                n=max(7,ceil(l/.103));stem=(t,.223,h+.156)
                for k in range(n):
                    u=k/n
                    p=(t+.039*cos(9*u+j)+.18*sin(2*u+.7*j),-.267-.047*sin(k*.232+j),h+.164-u*l)
                    beam(stem,p,.0078-.004*u,bark,6)
                    if k%2<1 or r.random()<.366:sprig(*p,r,frost,.989-.339*u)
                    stem=p
                if j%2==1:runnels(r,t,-.237,h-.052,.178,l*.788,wallsoil,7)

def grille(r):
    # Shallow service passage from the dropped kerb to the hinged grey gate.
    setgroup(KERB,'Tankard / alley threshold')
    with frame(*back.place()):
        rect(1.271,3.037,-.168,.415,CROWN-.012,.337,granite[3],buttress[1])
        for i in range(5):
            u=1.267+i*.355
            def grade(x,d):
                v=min(1.,max(0.,(d-.414)/1.142))
                return (CROWN-.039)*(1-v)+v*(floor_z(*back.point(x,d))+.012)
            for j in range(5):
                t=.412+j*.229
                rect(u,u+.353,t,t+.226,grade,.209,r.choice(lightstone),granite[4])
        # Even top, individually cut feet. Leave a clear route to the door.
        x=.428;end=(side.local(*back.point(x,0))[1]-.222)/.992
        top=73.974
        for d in (.063,end*.44,end):
            a=floor_z(*back.point(x,d))
            box(x,-d,(a+top)/2,.082,.094,top-a+.234,lead)
            box(x,-d,a+.04,.169,.183,.157,washed[3])
        for f,g in [(.105,end*.44-.049),(end*.44+.047,end-.042)]:
            for d in np.linspace(f+.017,g-.017,1+round((g-f)/.094)):
                a=floor_z(*back.point(x,d))+.056
                box(x,-d,(a+top)/2,.027,.027,top-a,tarnished)
                cyl(x,-d,top+.039,.023,.087,lead,7,.002)
            for h in [72.158,72.973,73.787]:box(x+.016,-.5*(f+g),h,.053,g-f+.041,.041,tarnished)
        box(x+.066,-end*.498,72.971,.099,.139,.213,steel)
        box(x+.122,-end*.498,72.971,.022,.021,.047,cable)
        for d in (.078,end-.031):
            for h in (72.374,73.598):cyl(x+.051,-d,h,.026,.148,zincdark,9)

def surface(r):
    c=route('Walk')
    p=field('gate terrace')
    # Clip the gravel to triangles of the footway. Thin compacted band
    # against the kerb, looser aggregate at the wall and over the returns.
    def point(s,u):return s,-offset(s,-1)-u
    for a,b in [(264.628,267.608),(267.608,269.131),(269.131,287.11)]:
        for i in range(ceil((b-a)/.499)):
            t=a+(b-a)*i/ceil((b-a)/.499)
            T=a+(b-a)*(i+1)/ceil((b-a)/.499)
            # Keep the red/buff drop strip clear, and do not extend up the
            # path on the garden side of the two limestone steps.
            inner=1.054 if 266.538<t<268.816 else .167
            def end(s):return 6.467 if s<269. else min(8.117,6.467+.101*(s-269.))
            p.patch([point(t,inner),point(T,inner),(T,-end(T)),(t,-end(t))],siltpath,COURSE,c.world)
    for j in range(1624):
        s=r.uniform(263.89,287.046);d=offset(s,-1)
        if abs(s-CROSS)<1.093:continue
        u=r.random()**2*.381
        x,y,h=c.world((s,-d-.191-u));z=floor_z(x,y)
        if j%3==0:leaf(x,y,z+.004,r)
        elif j%4:
            sphere(x,y,z,r.uniform(.004,.026),r.uniform(.009,.027),r.uniform(.003,.013),r.choice(sandy),5,3)
        elif 268.922<s<284.91:
            a=r.uniform(.019,.228)
            p.patch([point(s,.18),point(s-.134,.192+a),point(s+.236,.193+a*.46),point(s+.282,.187)],heal,FILM,c.world)
    p.commit()
    with frame(*BRICK_DOOR.place()):
        for j in range(832):
            d=r.uniform(-6.79,7.587)
            if abs(d)<1.105:continue
            depth=.143*d-.222-r.random()**2*.397
            z=floor_z(*BRICK_DOOR.point(depth,d))
            if j%3==0:leaf(depth,-d,z+.006,r)
            elif j%16==0:sprig(depth,-d,z+.004,r,frost,.392)
            else:sphere(depth,-d,z+.002,r.uniform(.006,.033),r.uniform(.004,.024),.009,r.choice(sandy),6,3)
    for ed in (path,arch,side):
        with frame(*ed.place()):
            for j in range(ceil(ed.w*42)):
                x=r.random()*ed.w
                depth=max(0.,.06545*x) if ed==path and x<10.39 else 0.
                d=depth+r.uniform(.24,.311)+.624*r.random()**2
                z=floor_z(*ed.point(x,d))
                if ed!=side and j%3:leaf(x,-d,z+.011,r)
                elif j%11==0:
                    for k in range(6):
                        a=r.uniform(-.087,.049)
                        face([(x-.005,-d,z-.031),(x+.005,-d,z-.031),(x+a,-d+.381*a,z+r.uniform(.043,.146))],r.choice(frost))
                else:
                    sphere(x,-d,z+.003,r.uniform(.005,.021),r.uniform(.007,.031),r.uniform(.006,.018),r.choice(grit),6,3)
            for j in range(ceil(ed.w*3)):
                x=r.uniform(.013,ed.w)
                if ed==arch and .327<x<1.816:continue
                d=.226+(.06545*x if ed==path and x<10.39 else 0.)
                z=floor_z(*ed.point(x,d+.224))
                # Pale mortar blooms over the damp base, in short broken fans.
                runnels(r,x,-d,z+r.uniform(.086,.55),r.uniform(.121,.382),r.uniform(.143,.436),salt if j%4==0 else wallsoil,5)
def build():
    r=Random(107876)
    setgroup(KERB,'Tankard / Royal Fort retaining wall')
    from walk_wall import sound
    q=(-187.331,294.259)
    high=sound(*q,.524,-.852)
    rock(q,GARDEN[0],high,73.739,r)
    rock(GARDEN[0],GARDEN[1],73.739,FIRST,r)
    rock(GARDEN[3],GARDEN[4],FIRST,74.234,r)
    rock(GARDEN[4],path.point(3.774,.247),74.234,74.224,r)
    rock(path.point(3.774,.247),path.point(8.012,.524),74.224,75.202,r)
    rock(path.point(8.012,.524),path.point(10.396,.68),75.202,75.231,r)
    rock(path.point(10.396,.68),path.point(10.396,-.039),75.231,75.231,r)
    rock(path.point(10.396,-.039),GARDEN[5],75.231,75.811,r)
    rock(GARDEN[5],GARDEN[6],75.811,75.778,r)
    rock(GARDEN[6],GARDEN[7],75.778,75.404,r)
    rock(GARDEN[7],GARDEN[8],75.404,75.489,r)
    opening(r);notices(r);blocked(r);grille(r);surface(r)
