"""Two very different returns. Stone City Hall stair and east iron stair.
The tread objects are kept separate for collision checking and the walker.
"""
from kit import *
import kit,viaduct as v,streetlife as st,bridge_grade as g
from random import Random
def profile(points,y,width,m):
    n=len(points)
    p=list(points)
    if sum(a*d-b*c for (a,b),(c,d) in zip(p,p[1:]+p[:1]))<0:p.reverse()
    vs=[(x,y+side*width*.5,z) for side in (-1,1) for x,z in p]
    mesh(vs,[tuple(range(n)),tuple(reversed(range(n,n+n)))]+[
         (i,i+n,(i+1)%n+n,(i+1)%n)for i in range(n)],m)
def treads():
    for name,(x0,y0,x1,y1,z0,z1,n,w) in g.FLIGHTS.items():
        L=hypot(x1-x0,y1-y0); going=L/n;step=(z0-z1)/n
        m=v.ash if y0>0 else v.rubble
        with frame(x0,y0,0,atan2(y1-y0,x1-x0)):
            v.group(name+' • carriage')
            profile([(-.03,11.842),(L,11.842),(L,z1-step-.037),(0,z0-step-.037)],0,w-.034,m)
            setgroup(v.WALK,name+' • steps')
            finish=v.M('scuffed treads '+('warm' if y0>0 else 'grey'),'AA9F89' if y0>0 else '938875','concrete')
            lip=v.M('rounded nosing','877C6C' if y0>0 else '736F66','trim')
            for i in range(n):
                a=i*going; b=a+going
                z=z0-(i+1)*step
                # Risers face down the flight. The final tread blends into
                # the foot of the adjacent pavement with a millimetre seam.
                box((a+b)/2,0,z-step*.5-.029,going-.0016,w,step+.058,m)
                box((a+b-.015)/2,0,z-.021,going-.012,w+.014,.043,finish)
                box(b-.009,0,z-.017,.031,w+.012,.032,lip)
                beam((b+.005,-w/2,z-.008),(b+.005,w/2,z-.008),.009,lip,7)
                if i==0:box(-.043,0,z+.5*step-.011,.089,w+.01,step+.016,m)
    for name,(x0,x1,y0,y1,z) in g.PADS.items():
        setgroup(v.WALK,name+' • landing')
        m=v.slab if y0>0 else v.coping
        x=(x0+x1)/2;y=(y0+y1)/2
        box(x,y,z-2.05,x1-x0,y1-y0,4.079,m)
        n=6 if x1-x0>2.6 else 3
        for i in range(n):
            for j in range(3):
                box(x0+(i+.5)*(x1-x0)/n,y0+(j+.5)*(y1-y0)/3,z-.025,(x1-x0)/n-.003,
                    (y1-y0)/3-.003,.048,m)
def sloping_wall(x,y0,y1,z0,z1,w,m,cover,rise):
    # High end at y0. Run parallel to the step noses and cap both faces.
    A=z0+rise;B=z1+rise
    with frame(x,y0,0,pi/2 if y1>y0 else -pi/2):
        L=abs(y1-y0)
        profile([(0,11.49),(L,11.49),(L,B),(0,A)],0,w,m)
        n=max(1,round(L/.718))
        for j in range(n):
            a,b=j/n,(j+1)/n
            p=(L*a,0,A+.041+(B-A)*a);q=(L*b,0,A+.041+(B-A)*b)
            v.line(p,q,w+.074,.116,cover)
        v.line((0,0,A-.027),(L,0,B-.027),w+.039,.042,cover)
def city():
    v.group('Frog Lane  •  limestone copings')
    top=g.WEST_TOP
    A=g.WEST_MID
    B=g.WEST_LOW
    H=g.WEST
    # Side towards the small flower garden. Outer wall continues up to
    # the lawn, inner one doubles back between the two flights.
    box(18.218,12.64,14.983,1.862,7.31,6.482,v.ash)
    box(18.967,12.513,15.09,.429,7.203,6.361,v.ash)
    box(18.831,12.53,18.315,.651,7.24,.173,v.slab)
    sloping_wall(21.36,8.948,16.064,top,A,.46,v.ash,v.coping,.799)
    sloping_wall(23.781,11.921,16.309,B,A,.527,v.ash,v.coping,.686)
    # The two lower walls return into a four-step apron opening onto Frog Lane.
    box(23.785,17.2,(A+12.31)/2,.523,1.971,A-12.31+1.518,v.ash)
    box(23.785,17.193,A+.766,.618,2.004,.133,v.coping)
    box(21.428,18.189,(A+12.334)/2,5.417,.354,A-12.334+.283,v.ash)
    box(21.419,18.165,A+.166,5.489,.428,.11,v.slab)
    # Tapered cutting wall at the base of the Green.
    box(24.014,14.711,13.414,.332,5.728,2.467,v.ash)
    for h,w,t in [(H+.018,.477,.254),(H+.191,.456,.123)]:
        box(24.009,14.968,h,w,5.941,t,v.coping)
    # Parapet to the right of the stair head, and deep ashlar retaining wall.
    box(23.552,9.329,15.672,4.674,.737,6.129,v.ash)
    box(23.552,9.612,15.749,4.674,.371,6.416,v.ash)
    box(23.554,9.814,13.489,4.677,.109,.565,v.coping)
    z=g.street(23.438)
    box(23.554,8.795,z+.291,4.439,.427,.734,v.slab)
    box(23.554,8.792,z+.709,4.432,.538,.133,v.coping)
    for x in [18.782,21.532]:
        box(x,8.668,top+.361,.716,.748,.819,v.slab)
        box(x,8.666,top+.814,.764,.804,.115,v.coping)
        box(x,8.663,top+.876,.628,.701,.029,v.ash)
    # Coursed stone surrounds and damp cellar drainpipe at the lower entry.
    for y in (9.608,16.712):
        x=25.30 if y<11 else 24.308
        yy=9.943 if y<11 else y
        h=18.519 if y<11 else 14.297
        cyl(x,yy,(H+h)/2,.059,h-H,v.iron,12)
        for u in np.arange(H+.138,h,.923):
            cyl(x,yy,u,.079,.096,v.rib,10)
            cyl(x,yy,u+.047,.082,.017,v.rust,10)
            box(x,yy-.069,u,.226,.109,.036,v.iron)
    # The garden rail is a low wrought-metal scroll, distinct from the
    # heavy ironwork along the deck.
    for i in range(5):
        y=9.+i*1.721
        cyl(18.933,y,18.616,.021,.599,v.iron)
        sphere(18.933,y,18.92,.037,.037,.039,v.rib,8,5)
        if i<4:
            for side in (-1,1):
                p=[(18.93,y+1.721*j/14,18.297+.578*(side>0)-side*.253*sin(pi*j/14)) for j in range(15)]
                st._chain(p,.012,v.iron)
    beam((18.931,8.955,18.89),(18.931,15.91,18.89),.021,v.iron)
    # Continuous handrails anchored to the stone wall with short return bends.
    for a,b,c,d,z,t,n,w in list(g.FLIGHTS.values())[:2]:
        for side in (-1,1):
            if side>0 and a>22:continue
            x=a+side*(w/2-.085)
            def rail(u):return (x,b+u*(d-b),z+.873+u*(t-z))
            st._chain([rail(.014),rail(.984)],.029,v.iron,10)
            for u in np.linspace(.018,.978,7):
                X,Y,Z=rail(u)
                beam((X,Y,Z),(X,Y,Z-.112),.014,v.rib,7)
                beam((X,Y,Z-.112),(X+.139*side,Y,Z-.112),.016,v.iron,7)
                beam((X+.071*side,Y,Z-.112),(X+.107*side,Y,Z-.112),.046,v.iron,10)
def ornate_post(x,y,h,H):
    st._lathe(x,y,[(h-.084,.052),(h+.033,.056),(h+.045,.039),(h+.136,.034),
               (h+.151,.047),(h+.172,.045),(h+.181,.033),(H-.149,.029),
               (H-.137,.045),(H-.12,.044),(H-.095,.031),(H+.029,.029),
               (H+.041,.048),(H+.051,.047),(H+.067,.034)],v.iron,10)
    sphere(x,y,H+.09,.04,.04,.046,v.rib,9,5)
    for j in range(7):
        z=h+.212+j*(H-h-.427)/7
        cyl(x,y,z,.037,.019,v.rib,9)
def rail_run(x,a,b,h,t,n,outer):
    bottom=.13 if outer else -.12
    top=.962 if outer else .895
    for i in range(n+1):
        f=i/n;z=h+(t-h)*f
        ornate_post(x,a+f*(b-a),z+bottom,z+top)
    for dz in (.479,top):beam((x,a,h+dz),(x,b,t+dz),.025 if dz==top else .017,v.iron,9)
def east():
    v.group('Northeast stair  •  Pennant walls and railings')
    H=g.EAST_TOP;A=g.EAST_MID;B=g.EAST
    # A broad canted pier at the end of the cast portion. A stone nib turns
    # into a wall between the two flights. Sergio’s lower door opens below.
    box(37.881,-9.001,15.207,1.025,.398,6.881,v.rubble)
    box(37.879,-8.767,H+.178,1.032,.471,.584,v.rubble)
    box(37.883,-8.771,H+.519,1.082,.514,.149,v.coping)
    sloping_wall(38.143,-8.991,-14.869,H,A,.361,v.rubble,v.coping,.218)
    sloping_wall(36.117,-10.459,-14.818,B,A,.313,v.rubble,v.coping,.199)
    box(36.102,-15.794,(A+11.38)/2,.357,2.052,A-11.38+.503,v.rubble)
    box(36.102,-15.831,A+.26,.454,2.112,.113,v.coping)
    box(38.197,-16.96,13.829,4.433,.357,4.373,v.rubble)
    box(40.268,-11.87,14.622,.47,5.84,4.848,v.rubble)
    # Handrails are on the parapets. Keep both return corners continuous.
    rail_run(38.156,-8.986,-14.832,H,A,5,True)
    rail_run(36.119,-10.454,-14.818,B,A,4,True)
    rail_run(36.114,-14.818,-16.714,A,A,1,True)
    rail_run(40.02,-9.134,-14.947,H-.09,A,5,False)
    for z in [.472,.962]:
        beam((36.114,-16.714,A+z),(39.947,-16.714,A+z),.022,v.iron,8)
        beam((40.021,-14.947,A+z-.062),(39.947,-16.714,A+z),.021,v.iron,8)
    for x in (38.139,39.947):ornate_post(x,-16.714,A,A+.962)
    # Lower service entrance below the blind end of the street.
    box(38.801,-9.344,15.015,1.227,.826,5.777,v.rubble)
    box(38.129,-9.661,15.233,.308,1.426,6.365,v.rubble)
    with frame(37.963,-9.823,B,-pi/2):
        m=v.M('kitchen door','285543','paint')
        box(0,.012,1.204,1.096,.123,2.409,v.joint)
        v.stone(0,-.044,2.111,1.103,.138,.158,v.coping)
        box(0,-.063,1.014,.876,.121,2.016,m)
        for z,h in [(.452,.556),(1.362,1.008)]:
            box(.044,-.129,z,.546,.021,h,v.ink)
            box(.045,-.149,z,.518,.008,h-.026,v.glass)
        box(-.326,-.124,1.08,.051,.092,.233,v.rib)
        box(0,-.076,2.324,1.09,.074,.152,v.iron)
        label('Sergio’s Kitchen',0,-.121,2.324,.094,v.white,0,1.027,'Roman')
    # Stone leaves at the corner meet the lower flight. The short wall
    # below the outer stair carries another stepped cap.
    x=36.118;y=-10.478
    box(x,y,B+.134,.359,.383,.363,v.rubble)
    box(x,y,B+.322,.431,.427,.082,v.coping)
    cyl(37.643,-9.23,15.409,.069,5.874,v.iron,10)
    for h in np.arange(13.157,18.309,.984):
        cyl(37.643,-9.232,h,.095,.107,v.rib,12)
        box(37.643,-9.143,h,.252,.181,.051,v.iron)
def build():
    treads();city();east()
