"""Top-entry gully castings and circular access covers on the grade.

Bristol council inventory stationing is retained. Out-of-carriageway
coordinates are projected to the wet channel beside the modelled kerb.
"""
from kit import *
from road_skin import footway,asphalt,edge
from road_section import world,cross

# Station, side (+1 right facing Wills), optional explicit pavement offset.
# Two records on the centreline over Frogmore have uncertain deck levels.
from road_sump import MAIN as GULLIES,locations
def plate(s,d,foot=False,theta=0):
    # Crossfall and grade at the casting itself instead of at the road centre.
    surf=footway() if foot else asphalt()
    x,y,h,u,v=cross(s);x+=d*u;y+=d*v
    z=surf.height(x,y,h)
    if z is None:raise ValueError(('casting not founded',s,d,h))
    a=atan2(u,-v)+theta
    def slope(angle):
        k=cos(angle);j=sin(angle)
        heights=[surf.height(x+k*t,y+j*t,h) for t in (-.177,.177)]
        if None in heights:return 0.
        return (heights[1]-heights[0])/.354
    rise=slope(a);fall=slope(a+pi/2)
    return frame(x,y,z,a,-atan(rise),atan(fall/sqrt(1+rise*rise)))
def palette():
    return (mat('Cast gully  /  rim','42413E','gully.iron'),mat('Cast gully  /  web','565551','gully.iron'),
        mat('Cast gully  /  patina','5F4735','rust'),mat('Cast gully  /  undercut','15171A','rubber'),
        mat('Cast gully  /  wet silt','423D35','asphalt'),mat('Cast gully  /  glass','7B817D','metal'))
def grate(i,side,bars=None):
    iron,bare,rust,low,silt,zinc=palette()
    from harris import turn
    R=random.Random(543100+101*i+side)
    edge=mat('Cast gully  /  raised kerb','34302C','gully.iron')
    def web(x,y,w,l,t,z,m,angle=0.):
        # A fillet on both sides of each slot with local wear.
        V=[];F=[];M=[];rows=max(3,round(l/.0167))
        half=w*.5
        seed=R.uniform(.0021,.00447)
        for j in range(rows+1):
            d=l*(j/rows-.5)
            k=seed*(1.+.183*sin(d*36+i)+R.uniform(-.21,.19))
            h=z+R.uniform(-.00044,.00038)
            P=[(-half,z-t),(half,z-t),(half,h-k),
               (half-k*.32,h-k*.279),(half-k,h),(-half+k,h+.00036),
               (-half+k*.238,h-k*.41),(-half,h-k*1.07)]
            a=len(V);n=len(P)
            V.extend([(u,d,H) for u,H in P])
            if j:
                for p in range(n):
                    b=a+p;c=a+(p+1)%n
                    F.append((b,c,c-n,b-n))
                    M.append(bare if p in (3,5) and R.random()<(.169 if m==edge else .494) else m)
        F.extend([tuple(range(n)),tuple(reversed(range(a,a+n)))]);M.extend([m,m])
        with frame(x,y,0,angle):mesh(V,F,M)
    # A void under the actual slots. The dark base is 76 mm down.
    box(0,0,-.075,.466,.281,.006,low)
    for j in (-1,1):
        box(j*.264,0,-.028,.061,.419,.082,rust)
        box(0,j*.177,-.028,.471,.059,.082,rust)
        box(.244*j,0,-.014,.024,.322,.042,low)
        box(0,.154*j,-.016,.47,.021,.046,low)
        web(.295*j,0,.0176,.438,.022,.0172,edge)
        web(0,.211*j,.0167,.574,.022,.0168,edge,pi*.5)
    for b in (-1,1):
        box(b*.276,0,.007,.028,.396,.014,iron)
        box(0,b*.191,.007,.545,.027,.014,iron)
        web(b*.247,0,.021,.347,.015,.0192,iron)
        web(0,b*.166,.021,.479,.014,.0184,iron,pi*.5)
        for k in (-1,1):
            x=b*.246;y=k*.155
            turn(x,y,[(.012,.0159),(.018,.0159),(.0195,.0142),(.020,.0129)],rust,17)
            with frame(x,y,0,R.uniform(-pi,pi)):
                turn(0,0,[(.019,.0109),(.0227,.0108),(.024,.009)],R.choice([iron,rust,iron]),6)
                if R.random()<.78:box(0,0,.024,.0103,.00152,.00058,low,.79)
        for x in (-.171,.171):
            beam((x-.034,b*.181,.015),(x+.034,b*.181,.015),.0083,iron,14)
    if bars is None:web(0,0,.023,.481,.024,.02384,iron,pi*.5)
    else:
        # These older castings have no centre bar. Cut each broad diagonal
        # rib at the perimeter, even where it only spans a short corner.
        shift=.616 if bars=='diagonal' else -.025
        for k in range(-4,5):
            x=k*(.0706 if bars=='diagonal' else .081)
            lo,hi=sorted([(-.227-x)/shift,(.227-x)/shift])
            a=max(-.156,lo);b=min(.156,hi)
            if b-a<.004:continue
            u=x+shift*(a+b)*.5;v=(a+b)*.5
            l=(b-a)*sqrt(1+shift*shift)+.009
            angle=-atan(shift)
            web(u,v,.028,l,.033,.0199,iron,angle)
        for x in (-.11,.009):
            box(x,.164*side,.018,.037,.021,.006,rust)
    for k in (range(-5,6) if bars is None else ()):
        for sg in (-1,1):
            x=k*.043+.005*(-1)**k
            y=.081*sg
            m=rust if (13*k+17*sg+i)%17==2 else iron
            web(x,y,.025,.1508,.033,.02273+R.uniform(-.00081,.00032),m,.072*sg)
    # Dark grit in one corner, and small polished edges where wheels pass.
    R=random.Random(9881+i)
    for i in range(14):
        sphere(R.uniform(-.226,.228),R.uniform(.114,.169)*side,.015,
               R.uniform(.006,.024),R.uniform(.004,.014),R.uniform(.002,.008),R.choice([silt,low,rust]),6,3)
    # Corrosion flakes and compressed grit lodged against the rim.
    from seam_growth import palette as colours,pebble
    import windfall
    *_,soil,grit,moss=colours()
    stations=[R.uniform(-.233,.233) for _ in range(R.randint(2,6))]
    for x0 in stations:
        for k in range(R.randint(9,26)):
            x=min(.248,max(-.248,x0+R.gauss(0,.043)))
            y=R.uniform(.153,.211)*side
            H=.01837 if abs(y)<.178 else .0141 if abs(y)<.204 else .0168
            pebble(R,(x,y,H-.001),R.uniform(.001,.007),R.uniform(.001,.0049),
                   R.choice(soil if R.random()<.69 else grit[2:]),R.uniform(.24,1.),R.uniform(-.6,.6))
    for k in range(R.choice((0,1,1,2,4)) if not bars else R.randint(3,9)):
        a=R.uniform(-.191,.191)
        b=side*R.uniform(.103,.171)
        with frame(a,b,.0192 if bars else .0229,R.uniform(-pi,pi)):
            windfall.plane(R,R.uniform(.012,.037),True)

def circle(a,d):
    iron,bare,rust,low,silt,zinc=palette()
    with plate(a,d,False,.28*cos(a)):
        cyl(0,0,-.007,.36,.026,low,48)
        cyl(0,0,.008,.341,.01,rust,48)
        cyl(0,0,.012,.316,.008,low,48)
        cyl(0,0,.016,.303,.007,iron,48)
        for x in (-.222,.222):
            box(x,0,.02,.044,.124,.005,low)
            for y in (-.052,.052):cyl(x,y,.024,.014,.006,bare,8)
        for k in range(-6,7):
            for j in range(-6,7):
                x=k*.041;y=j*.041
                if x*x+y*y>.282**2 or (abs(y)<.074 and abs(x)>.18):continue
                box(x,y,.021,.029,.011,.004,bare if (k+j)%4 else rust,.603*((-1)**(k+j)))
        for k in range(6):
            a=k*tau/6
            cyl(.326*cos(a),.326*sin(a),.014,.009,.005,bare,6)
def build():
    for i,(s,j,d) in enumerate(GULLIES):
        setgroup('01  /  Terrain & streets','Gully  /  %+.2f'%s)
        with locations()['main'+str(i)].placement():grate(i,j)
