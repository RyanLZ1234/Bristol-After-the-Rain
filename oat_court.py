"""Yard details. Only elements seen from outside a building. In the small
court, heights are constrained at the gate and opposite doorstep. The
planting, number of steps and stacks of loose items are interpretations.
"""
from oat_boundary import *
from oat_service import green,indigo,nut
from north_street import through
from math import sqrt
estate=colours('43 / leaf litter','8A723D 865D36 9A7537 6E542E 735733 65492A 6A513A 977451 765233 B18040','leaf')
earth=colours('43 / compacted soil','392E24 392E21 4A3F33 4B3F2E 3E352A','concrete')
sack=colours('43 / folded canvas','9F9682 ACA58E B0A389 7C725B BFB8A1','fabric')
pvc=colours('43 / wheeled bins','344440 44493F 313A3B 2B3937 2F3336','rubber')
mark=m('43 / refuse lids','9E3435','paint')
cast=colours('43 / dished grates','514639 47382D 4D4338 3C352E','iron')
flake=colours('43 / spalls','6D5546 57473B 564636 504F38 793F2F 6F4935 514A3F','stone.rubble')
cap=m('43 / timber support','504632','wood')
def here(s,d):
    return floor_z(*pt(s,d))
def litter(s,d,r,ratio=1.):
    # Low vane follows the local fall at both ends.
    z=here(s,d)
    x,y=pt(s,d)
    a=r.uniform(0,tau)
    A=cos(a);B=sin(a)
    l=r.uniform(.052,.125)*ratio;w=r.uniform(.18,.44)*l
    p=[]
    for f,k,b in [(0.,0.,.0),(.217,-.72,.001),(.577,-1.,.002),
           (1.,.0,.003),(.642,1.,.0),(.246,.682,.002),(.446,.0,.006)]:
        X=x+A*l*f-B*w*k;Y=y+B*l*f+A*w*k
        H=floor_z(X,Y)
        if abs(z-H)>.035:return
        p.append((X,Y,H+.00138+b))
    mesh(p,[(0,1,2,6),(6,2,3),(6,3,4),(4,5,0,6)],r.choice(estate))
def trap(s,d,r,w=.277,l=.292,z=None,a=0.):
    if z is None:z=here(s,d)+.0066
    with frame(*pt(s,d),0.,course()[-1]+a):
        box(0.,0.,z-.009,w+.034,l+.036,.029,r.choice(cast))
        box(0.,0.,z+.002,w-.013,l-.017,.012,dark)
        k=round(w/.032)
        for i in range(k+1):
            x=w*(i/k-.5)
            box(x,0,z+.0046,.011,l,.018,r.choice(cast))
        for y in (-l*.5,.0,l*.5):
            box(.0,y,z+.0056,w,.016,.019,strap)
        for x in (-w*.419,w*.419):
            cyl(x,.012,z+.017,.008,.006,zincdark,6)
def bin_at(E,s,r,tone=mark):
    h=floor_z(*E.point(s,0.))
    with frame(*E.point(s,0.),h,E.a):
        box(0,0,.543,.535,.568,.914,r.choice(pvc))
        for i in (-1,1):
            box(.226*i,-.28,.551,.029,.037,.854,r.choice(pvc))
            with frame(.265*i,.194,.095,0,pi/2):
                cyl(0.,0.,0.,.101,.051,dark,12)
                cyl(0.,0.,0.,.052,.059,r.choice(pvc),9)
            box(i*.217,.313,.952,.052,.151,.047,r.choice(pvc))
        beam((-.241,.364,.995),(.241,.364,.995),.019,strap)
        box(0,0,.974,.617,.657,.057,tone)
        box(0,.002,1.018,.545,.564,.049,tone)
        for i in (-1,1):box(.235*i,-.283,.993,.051,.156,.042,tone)
        bar(-.037,-.289,.767,.321,.017,.136,pearl[2])
        for i in range(7):
            bar(r.uniform(-.125,.052),-.299,.804-.013*i,r.uniform(.099,.169),.008,.005,iron)
def rear_steps(r):
    # Five 155 mm drops. The outermost edge of the first riser is
    # at d = -1.95. The open iron leaf ends well ahead of the nosing.
    setgroup(GARDEN,'1 University Walk / descending stair and channel')
    with frame(*course()):
        for i in range(5):
            a=36.188;b=38.367
            y=1.957-i*.315
            h=70.274-.155*i
            piece(a,b,y+.015,y+.349,h-.266,h-.044,r.choice(ash),r)
            for x,X in ((a,37.006 if i%2 else 37.436),(37.006 if i%2 else 37.436,b)):
                piece(x+.002,X-.002,y-.017,y+.308,h-.073,h,r.choice(stock),r,.011)
            for j in range(r.randint(4,12)):
                x=r.uniform(a+.035,b-.035)
                face([(x-.014,y-.019,h-.035),(x,y-.019,h-.009),(x+.018,y-.019,h-.037)],r.choice(flake))
        # Finish on a half flag and leave the gully grate exposed.
        for u,v in ((36.177,36.876),(36.881,37.611),(37.616,38.345)):
            piece(u,v,.196,.716,69.316,69.499,r.choice(stock),r,.008)
        for x in (36.126,38.439):
            for i in range(6):
                h=70.38-.154*i
                y=1.953-i*.315
                piece(x-.084,x+.082,y-.052,y+.291,h-.477,h-.016,r.choice(ash),r)
                piece(x-.097,x+.096,y-.061,y+.282,h-.05,h+.022,r.choice(honey),r)
            for y in (.341,2.241):
                h=70.279+(y-2.233)*.486
                cyl(x,y,h+.452,.021,1.042,iron,10)
                cyl(x,y,h+.185,.036,.031,r.choice(cast),9)
            for v,k in [(.955,.024),(.516,.016)]:
                beam((x,2.27,70.279+v),(x,.278,69.311+v),k,iron,9)
                beam((x,.278,69.311+v),(x,.097,69.308+v),k,iron,9)
        # Side planting retaining wall, bonded returns and coping.
        with frame(29.52,.469,0.):
            wall(6.61,69.182,70.149,[],r,phys=70.149,pal=brown,weather=True,deep=.234)
            box(3.295,.171,69.792,6.582,.235,.71,r.choice(bond))
            course_stone(0,6.618,-.031,70.147,.088,r,stock,.817,.318)
        for x in (32.21,35.82):
            bar(x,.426,69.744,.121,.073,.056,void)
        # Bark and mulch directly under the deciduous tree. The gravel
        # court around it is kept lower than the Pennant edging.
        a=32.081;b=35.211
        c=-2.813;d=.422
        box((a+b)/2,(c+d)/2,69.487,b-a,d-c,.106,earth[0])
        for x in (a,b):
            for i in range(4):
                v=c+(d-c)*i/4.
                piece(x-.042,x+.042,v,v+(d-c)/4.-.002,69.303,69.591,r.choice(ash),r)
        course_stone(a,b,c-.052,69.489,.105,r,ash,.521,c+.047)
        for i in range(176):
            x=r.uniform(a+.024,b-.028);y=r.uniform(c+.024,d-.028)
            sphere(x,y,69.537,r.uniform(.037,.136),r.uniform(.014,.064),r.uniform(.005,.031),r.choice(earth),6,3)
    trap(37.26,-.101,r,.791,.139)
    trap(37.603,4.828,r,.34,.248)
    for s in (30.213,30.938,31.718):
        bin_at(west(0.,50.,.046),s,r)
    for i in range(161):
        s=r.uniform(30.,37.99)
        d=r.choice((.132,.917,2.958,3.11))+r.uniform(-.11,.32)
        if 31.926<s<35.371 and d<2.951:continue
        litter(s,d,r)
def store(r):
    setgroup(GARDEN,'43 Woodland Road / pressed metal store')
    x=4.997;d=6.972
    E=east(x-1.795,x+1.795,d)
    Z=here(x,d)
    with frame(*E.place()):
        w=E.w;u=w/2
        box(u,1.,Z+.786,w,2.124,1.836,r.choice(green))
        for i in range(4):
            a=i*pi*.5
            width=w if not i%2 else 2.129
            depth=2.129 if not i%2 else w
            with frame(u,1.,0,a):
                n=round(width/.108)
                for j in range(n):
                    t=width*((j+.5)/n-.5)
                    box(t,-depth/2-.018,Z+.844,.048,.049,1.683,r.choice(green))
                box(0,-depth/2-.019,Z+1.715,width+.06,.087,.113,r.choice(green))
                box(0,-depth/2-.023,Z+.061,width+.027,.08,.096,r.choice(green))
        for t in (0,u,w):
            box(t,-.113,Z+.846,.061,.091,1.733,r.choice(green))
        for t in (.152,w-.152):
            for h in (.182,.884,1.569):
                bar(t,-.156,Z+h,.269,.044,.048,strap)
        for t in (u-.141,u+.134):
            bar(t,-.142,Z+.886,.157,.052,.186,lead)
            bar(t,-.179,Z+.896,.107,.043,.023,zinc)
        box(u,1.,Z+1.777,w+.083,2.281,.074,r.choice(green))
        for i in range(34):box(.049+i*.106,1.,Z+1.827,.049,2.289,.037,r.choice(green))
        for i in range(6):
            with frame(-.49+i*.079,-.32,Z,r.uniform(-.23,.13),0,r.uniform(-.321,-.183)):
                h=r.uniform(1.033,1.918)
                box(.0,.0,h/2,.148,.041,h,r.choice(nut))
        for x0 in (1.86,1.971,2.06,2.221,2.518,2.891,3.211,3.404):
            y=-r.uniform(.61,.951)
            h=r.uniform(.264,.385)
            sphere(x0,y,Z+h*.633,.198,.162,h*.876,r.choice(sack),7,4)
            cyl(x0,y,Z+1.491*h,.066,.112,r.choice(sack),7,.114)
            cyl(x0,y,Z+1.421*h,.059,.041,r.choice(nut),6)
    R=north(8.777,0,9.34)
    for u in (4.706,5.466):bin_at(R,u,r,indigo)
    bin_at(west(1.484,8.917,3.969),1.093,r,indigo)
    for i in range(229):
        s,d=r.choice(((2.39,.04),(8.85,3.905),(3.891,5.281),(1.671,5.826),(7.961,1.528)))
        litter(s+r.uniform(-.373,.345),d+r.uniform(-.63,.739),r)
    trap(8.971,-3.337,r)
    trap(8.951,4.323,r)
    trap(2.047,2.481,r)
def build():
    r=Random(5419)
    rear_steps(r);store(r)
