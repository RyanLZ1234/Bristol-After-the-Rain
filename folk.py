"""40A Park Street • an open path under no.40, stair and small rear court.
Local origin and bearing are those of Jacobs (190054096). Vertical units AOD.
The six rises, directional handrails and door widths have published support.
Position along the corridor and finishes are inferred. No private interiors.
"""
from kit import *
import terrace as t, shopcraft as sc
from random import Random
FOLK=105564925
PASSAGE=296347561
MAIN=190054096
paint=t.M('9F3C34','render');chalk=t.M('DDD3BD','render')
dark=t.M('282E30');framegrey=t.M('424A4F','metal')
gl=t.M('768C93','clear')
def basis():
    o,v=t.TERRACE[MAIN][-1][:2]
    return *o,atan2(v[1]-o[1],v[0]-o[0])
def place(x,y,z):
    u,v,a=basis()
    return u+x*cos(a)-y*sin(a),v+x*sin(a)+y*cos(a),z
def axis(v):
    return 6.317+.004*v+.022*max(0,v-13)
STAIR=20.558
def level(y):
    return 24.781+max(0,min(y,STAIR))*.0332+.191*max(0,min(6,math.floor((y-STAIR)/.304)+1))
def apron(v):
    # Lower the smoothed ground where the brick retaining wall meets the court.
    # Only the in-memory copy is changed. Keep the source DTM untouched.
    x,y,a=basis()
    X=(v[:,0]-x)*cos(a)+(v[:,1]-y)*sin(a)
    Y=(v[:,1]-y)*cos(a)-(v[:,0]-x)*sin(a)
    test=(X>-.83)&(X<9.858)&(Y>25.07)&(Y<36.584)
    v[test,2]=np.minimum(v[test,2],level(24)-.206)
    return v
def walk(y,dx=0,w=1.69):
    return place(axis(y)+dx,y,level(y)+w)
def step_profile():
    # Segmented tile floor with continuous visible joints laid over a ramp.
    k=42;g=t.M('5E5553','trim')
    for j in range(k):
        a=STAIR*j/k;b=STAIR*(j+1)/k;z1=level(a);z2=level(min(STAIR-.001,b))
        c1=axis(a);c2=axis(b)
        face([(c1-.726,a,z1-.012),(c1+.726,a,z1-.012),(c2+.726,b,z2-.012),(c2-.726,b,z2-.012)],g)
        for n in range(3):
            u=(n-1)*.476
            m=t.M(['C5B9A2','BAAE9A','D4CAB9','C2B8AB','B8AC9D'][(j*j+2*n)%5],'paving')
            face([(c1+u-.233,a+.005,z1),(c1+u+.233,a+.005,z1),(c2+u+.233,b-.005,z2),(c2+u-.233,b-.005,z2)],m)
    for j in range(6):
        y=STAIR+j*.304+.152; z=level(y)
        box(axis(y),y,(z+23)/2,1.456,.306,z-23,t.M('6F5C52','concrete'))
        box(axis(y),y-.128,z-.012,1.452,.043,.032,t.IVORY)
    high=level(23.)
    for a,b,d in [(-.543,20.43,0),(.575,22.68,20.44)]:
        low=level(d)+.931;top=level(b)+.928
        # Follow the change in bearing of the corridor. The unbroken chord
        # used to miss its wall brackets by up to 10 cm in the middle.
        stations=[d]+([13.] if d<13.<b else [])+[b]
        def rail(p):return (axis(p)+a,p,low+(top-low)*(p-d)/(b-d))
        for start,end in zip(stations,stations[1:]):beam(rail(start),rail(end),.028,dark,10)
        for q in range(round(b-d)+1):
            y=d+(b-d)*q/round(b-d)
            z=low+(top-low)*(y-d)/(b-d)
            beam((axis(y)+a,y,z),(axis(y)+copysign(.706,a),y,z-.168),.015,dark,7)
    box(axis(23),23.365,high-.113,1.56,1.986,.221,t.KERB)
    box(6.947,25.597,high-.214,2.323,2.817,.418,t.KERB)

def corridor():
    r=Random(296347561)
    setgroup('04 • Park Street | East','PS 40a   /   Bristol Folk House  ·  passage 296347561')
    step_profile()
    # Connect the high front block to the low studio over a walkable void.
    for a,b,roof in [(0,11.69,37.11),(11.69,19.854,33.244),(19.854,23.29,29.417)]:
        L=b-a;u=axis((a+b)/2)
        soff=28.284 if a<19 else 29.07
        box(u,(a+b)/2,soff,1.564,L,.157,t.IVORY)
        if a>0:
            box(u,(a+b)/2,(soff+.065+roof)/2,1.542,L,roof-soff-.065,t.M('A6866C','brick'))
            box(u,(a+b)/2,roof+.025,1.564,L,.072,t.LEAD)
        for sign in [-1,1]:
            v=sign*.704
            quad=[(axis(a)+v,a),(axis(b)+v,b),(axis(b)+v+.124*sign,b),(axis(a)+v+.124*sign,a)]
            prism(quad,22.68,soff-.071,chalk if sign<0 else paint)
            for h in (24.532,27.583):
                beam((axis(a)+v,a,h),(axis(b)+v,b,h),.073,sc.INK,6)
    for j in range(11):
        y=j*1.643+1.17;X=axis(y);z=level(y)+1.663
        with frame(X+.665,y,z,-pi/2):
            box(0,0,0,1.1,.086,1.025,dark)
            sc.trim(0,-.076,0,1.106,1.026,sc.SILVER,.035)
            for q in range(3):
                pos=(q-1)*.334
                t.panel(pos,-.052,.012,.303,.82,r.choice(t.STOCK))
                t.panel(pos,-.054,.144,.275,.285,r.choice(t.STOCK))
                for line in range(4):t.panel(pos,-.057,-.104-line*.05,.193+line%2*.044,.013,t.IVORY)
                tag=('JAZZ','CLAY','LIFE DRAWING','PRINT','DANCE','WATERCOLOUR','FOLK','CHOIR','MAKE','SPANISH')[(j*7+q*3)%10]
                label(tag,pos,-.062,.197,.067,t.WHITE,font='Narrow',max_width=.241)
                label('BRISTOL   /   ARTS',pos,-.062,-.051,.025,sc.CREAM,font='Sans',max_width=.238)
        if j<9:
            with frame(X-.664,y,z,pi/2):
                box(0,0,0,1.35,.093,1.53,sc.INK)
                t.panel(0,-.055,0,1.264,1.399,r.choice(t.GLAZES))
                for d in [-.561,-.039,.553]:t.panel(d,-.062,0,.038,1.392,t.IVORY)
                for d in [-.543,.286]:t.panel(0,-.062,d,1.262,.043,t.IVORY)
    for j in range(6):
        y=1.3+j*3.764
        box(axis(y),y,28.116,.491,.324,.098,dark)
        box(axis(y),y,28.053,.405,.224,.042,t.FIRE)
        shoplight(axis(y),y,28.008,.417,32,(1,.865,.635))
    for y in [.136,4.031,19.51]:
        box(axis(y),y,27.982,1.464,.103,.391,dark)
        label('BRISTOL FOLK HOUSE',axis(y),y-.057,28.011,.153,sc.CREAM,font='Narrow',max_width=1.328)
        label('ARTS    •    MUSIC    •    CAFÉ',axis(y),y-.057,27.859,.072,t.IVORY,font='Sans',max_width=1.32)
        shoplight(axis(y),y-.214,28.176,.953,12,(1,.811,.55))

def yard(r):
    H=level(23)
    setgroup('04 • Park Street | East','PS 40a   /   Open court · tables and entrance')
    box(4.649,31.159,H-.323,8.987,8.953,.617,t.SOOT)
    wall=t.M('927863','stone')
    box(.164,31.383,H+.721,.419,9.577,3.697,wall)
    box(.164,31.383,H+2.597,.531,9.627,.107,t.SILL)
    box(1.626,35.987,H+.394,2.963,1.384,2.925,wall)
    # Return wall to the upper landing, running behind the low open court.
    box(1.701,36.153,H+1.964,3.285,.572,5.494,t.M('937A63','stone'))
    box(1.702,36.091,H+4.755,3.342,.719,.136,t.SILL)
    box(.121,34.051,H+2.773,.374,4.64,2.927,wall)
    box(.116,34.069,H+4.249,.519,4.611,.126,t.SILL)
    # Small-leaf ivy with individual pointed blades, climbing around a gate.
    green=[t.M(c,'leaf') for c in ('253F21','465A2E','4E6433','617647','374C28')]
    for j in range(23):
        x=.101+j*.137
        height=r.uniform(1.19,2.817)
        base=H+4.817+r.uniform(-.173,.228)
        q=Vector((x,35.787,base))
        for l in range(15):
            p=q+Vector((r.uniform(-.071,.066),r.uniform(-.04,.036),-height/15))
            beam(q,p,.011,t.M('534531','bark'),5)
            for k in range(4):
                u=p+Vector((r.uniform(-.124,.137),r.uniform(-.235,.049),r.uniform(-.109,.147)))
                a=Vector((r.uniform(-.068,.075),r.uniform(-.082,.02),-.138))
                h=Vector((.074,.033,r.uniform(-.054,.031)))
                face([u,u+a*.33-h,u+a,u+a*.421+h],r.choice(green))
            q=p
    for k in range(12):
        a=27.108+k*.744
        box(.176,a,H+3.02,.043,.082,.812,t.IRON)
        for l in range(19):
            p=Vector((.31,a,H+2.628))+Vector((r.uniform(-.132,.304),r.uniform(-.465,.429),r.uniform(-.318,.481)))
            e=Vector((r.uniform(-.186,.136),r.uniform(-.235,.218),-.174))
            v=Vector((.061,.056,.037))
            face([p-v,p+e,p+v,p-e*.303],t.M(r.choice(['405327','5F6936','546531']),'leaf'))
    for h in [2.726,3.381]:box(.176,31.267,H+h,.052,8.917,.052,t.IRON)
    for i in range(9):
        for j in range(9):
            cx=.793+i*.968;cy=27.254+j*.967
            z=H+.010
            box(cx,cy,z-.277,.957,.954,.553,r.choice([t.KERB,t.M('AB9A81','paving'),t.M('958B7E','paving')]))
    for x,y in [(2.234,29.12),(2.393,32.641),(4.562,29.61)]:
        wood=t.M('796149')
        cyl(x,y,H+.739,.703,.088,wood,22)
        for j in range(4):
            with frame(x,y,H,j*pi/2):
                box(.269,0,.361,.103,.162,.689,framegrey)
                box(.641,0,.166,.963,.155,.128,wood)
                box(1.007,0,.452,.338,.776,.063,wood)
                for d in (-.226,.226):box(1.01,d,.247,.082,.109,.47,wood)
                for d in (-.18,0,.18):box(1.01,d,.487,.297,.009,.008,t.SOOT)
    for j in range(4):
        x=8.613;y=27.826+1.877*j
        cyl(x,y,H+.308,.426,.615,t.BRICK,14,.54)
        cyl(x,y,H+.623,.551,.093,t.SILL,14)
        for m in range(87):
            a=r.uniform(0,tau);b=r.uniform(.26,.575)
            q=(x+b*cos(a),y+b*sin(a),H+r.uniform(.951,1.976))
            beam((x,y,H+.636),q,.021,wood,5)
            for k in range(12):
                p=Vector(q)+Vector((r.uniform(-.122,.123),r.uniform(-.145,.144),r.uniform(-.139,.133)))
                e=Vector((cos(2.4*k),sin(2.4*k),r.uniform(-1.271,1.318)))*r.uniform(.097,.176)
                w=Vector((-e.y,e.x,r.uniform(-.036,.052)))*.357
                face([p,p+e*.388-w,p+e,p+e*.605+w],r.choice(green))
    # Main double doors and a central triangular fanlight, seen from the court.
    with frame(5.363,35.013,H,-.018):
        box(0,.118,1.491,3.726,.389,2.949,t.M('BDAC94','stone'))
        box(0,-.122,1.376,3.56,.113,2.681,t.M('3B4A47'))
        for side in [-1,1]:
            for x,w in [(.42,.822),(1.283,.752)]:
                t.panel(x*side,-.19,1.495,w-.048,1.643,t.GLAZES[3])
                sc.trim(x*side,-.208,1.259,w,2.394,t.M('6A7776'))
                box(x*side,-.227,.635,w,.037,.062,framegrey)
            beam((side*.123,-.271,.959),(side*.123,-.271,1.377),.025,t.LEAD,7)
            t.panel(1.306*side,-.221,1.646,.403,.576,sc.CREAM)
            label('OPEN' if side==1 else 'CAFÉ',1.306*side,-.235,1.763,.138,paint,font='Narrow')
            for k in range(5):t.panel(1.306*side,-.228,1.651-k*.041,.237+.048*(k%2),.012,t.INK)
            box(1.99*side,-.202,2.354,.153,.162,.337,framegrey)
            box(1.99*side,-.276,2.362,.112,.119,.222,t.FIRE)
        shoplight(0,-.631,2.792,3.283,42)
        label('BRISTOL FOLK HOUSE',0,-.211,2.547,.212,t.IVORY,font='Sans',max_width=3.221)
        t.vpoly([(-1.877,2.881),(1.877,2.881),(0,3.58)],-.13,.146,t.GLAZES[1])
        for s in [-1,1]:
            beam((s*1.924,-.216,2.831),(0,-.216,3.62),.076,framegrey,6)
            box(s*1.795,-.225,1.497,.104,.144,2.923,framegrey)
        box(0,-.228,2.821,3.883,.176,.093,framegrey)
        box(0,-.222,3.216,.062,.123,.704,dark)
    for k in range(10):
        z=H+.186*(k+1)
        box(.761,31.897+.286*k,(z+H)/2,1.184,.293,z-H,t.SOOT)
        box(1.361,31.897+.286*k,z+.435,.038,.062,.852,t.IRON)
    beam((1.361,31.832,H+1.018),(1.361,34.546,H+2.764),.039,t.IRON)
    box(.79,35.24,H+.853,1.294,1.38,2.048,t.SOOT)
    box(1.51,34.616,H+1.033,.207,1.453,2.301,wall)
    box(1.51,34.616,H+2.212,.289,1.454,.092,t.SILL)

def replace(i,p,z,mini,h,r,occupied):
    if i!=FOLK:return False
    import chambers as ch
    x,y,a=basis()
    c=[((u-x)*cos(a)+(v-y)*sin(a),(v-y)*cos(a)-(u-x)*sin(a)) for u,v in p]
    main=ch.cut(c,39.34);front=ch.cut(c,39.34,True)
    with frame(x,y,0,a):
        prism(front,23.147,29.844,t.BRICK)
        prism(main,21.163,32.016,t.BRICK)
        for plan,h in [(front,29.844),(main,32.016)]:
            prism(plan,h,h+.078,t.LEAD)
        for j in range(10):
            y0=42.2+j*2.944
            for v in (6.12,9.966):
                box(v,y0,32.203,2.335,1.272,.239,t.KERB)
                box(v,y0,32.352,2.204,1.174,.062,t.GLAZES[j%5])
                for k in range(4):box(v-.819+k*.546,y0,32.395,.022,1.18,.033,t.IVORY)
        with frame(13.64,72.722,25.573,pi-.012):
            t.sidewall(8.88,6.362,r,t.BRICK,1)
        with frame(14.61,45.21,25.663,1.606):
            t.sidewall(27.44,6.394,r,t.BRICK,1)
        with frame(4.63,72.67,25.712,-1.639):
            t.sidewall(31.3,6.32,r,t.BRICK,1)
        yard(r)
    return True
