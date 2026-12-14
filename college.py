"""College Green. BNG origin E358500 N173000. Angles east through north.
Independent photoreferenced exterior reconstructions. See college_refs.txt."""
from kit import *

def palette():
    global bath, ash, dun, patina, trim, carving, deep, grit, pane, glass2, bronze, old, gold, pitch, lead, leadseam, brick, wing, chalk, fin, glow, wet, iron, grey, oak, red, mortar, letter, light
    def tone(s,c,m='trim'):
        return mat('Green / '+s,c,m)
    bath=tone('Bath limestone','C2B499','stone')
    ash=tone('Dundry ashlar','A1967E','stone')
    dun=tone('Ferruginous rubble','857863','stone')
    patina=tone('Smoked moulding','766B56')
    trim=tone('Bath dressings','C8B99B')
    carving=tone('Weathered tracery','AA9D82')
    deep=tone('Darkened reveals','463F36')
    grit=tone('Blue Pennant','686562','stone')
    pane=tone('Oxidised leaded glass','263238','glass')
    glass2=tone('Transept glass','394344','glass')
    bronze=tone('Verdigris','42635A','metal')
    old=tone('Bell louvres','41392E','paint')
    gold=tone('Gilded unicorns','E3AA44','metal')
    pitch=tone('Clock dial','141F2D','paint')
    lead=tone('Sheet lead','686D6E','metal')
    leadseam=tone('Rolled lead','4B5153','metal')
    brick=tone('Harris brick','925646','brick')
    wing=tone('West country sandstone','8A5848','stone')
    chalk=tone('Portland coping','D7CEB9')
    fin=tone('Painted joinery','C4C1AA','paint')
    glow=tone('Sash glazing','475359','window')
    wet=tone('Reflecting pool','3B4F4C','water')
    iron=tone('Railings','313638','iron')
    grey=tone('Pennant flags','8F8980','paving')
    oak=tone('Dark oak','492E23','paint')
    red=tone('North porch oxblood','7F302C','paint')
    mortar=tone('University mortar','695F4D')
    letter=tone('Enamel white','F3F2E7','paint')
    light=tone('Bulb','FFD090','glow')

def bulk(x0,x1,y0,y1,z0,z1,m):
    box((x0+x1)/2,(y0+y1)/2,(z0+z1)/2,abs(x1-x0),abs(y1-y0),abs(z1-z0),m)
def slab(x,y,z,w,d,h,m):
    box(x,y,z+h/2,w,d,h,m)
def panel(a,y,m):
    face([(x,y,z) for x,z in a],m)
def arch(x,z,w,h,n=7):
    r=w*.5
    c=(h*h-r*r)/w
    radius=r+c
    a=atan2(h,c)
    half=[(x+c-radius*cos(a*i/n),z+radius*sin(a*i/n)) for i in range(n+1)]
    return half+[(2*x-X,Z) for X,Z in half[-2::-1]]
def disk(x,z,r,n=24):
    return [(x+r*cos(a*tau/n),z+r*sin(a*tau/n)) for a in range(n)]
def stroke(points,y,t,w,m,loop=False):
    '''Rectangular profile, custom mitres. Face z on vertical xz plane.'''
    L=len(points); V=[]; F=[]
    for i,(x,z) in enumerate(points):
        a,b=points[(i-1)%L if loop else max(i-1,0)]
        c,d=points[(i+1)%L if loop else min(i+1,L-1)]
        l=max(0.00001,hypot(d-b,c-a))
        j=(b-d)*w/2/l; k=(c-a)*w/2/l
        V.extend([(x+j,y-t*.5,z+k),(x-j,y-t*.5,z-k),(x-j,y+t*.5,z-k),(x+j,y+t*.5,z+k)])
        if i<L-1 or loop:
            q=i*4;p=(i+1)%L*4
            F.extend([(q+j,q+(j+1)%4,p+(j+1)%4,p+j) for j in range(4)])
    if not loop:
        F.extend([(3,2,1,0),(4*L-4,4*L-3,4*L-2,4*L-1)])
    mesh(V,F,m)
def ring(x,y,z,r,w,m,n=16):
    stroke(disk(x,z,r,n),y,w,w,m,True)
def arcfill(x,y,z,w,h,s,m):
    panel([(x-w*.5,z),(x+w*.5,z)]+list(reversed(arch(x,s,w,h))),y,m)
def mould(x,y,z,w,h,s,r,t,m,n=7):
    stroke([(x-w*.5,z)]+arch(x,s,w,h,n)+[(x+w*.5,z)],y,t,r,m)
def roof(x0,x1,y0,y1,z,rise,hip=0,lines=.72):
    xc=(x0+x1)*.5; yc=(y0+y1)*.5
    h=z+rise; l=x0+hip; r=x1-hip
    a=(x0,y0,z); b=(x1,y0,z); c=(x1,y1,z); d=(x0,y1,z)
    e=(l,yc,h);f=(r,yc,h)
    for pts in [(a,b,f,e),(b,c,f),(c,d,e,f),(d,a,e)]:
        face(pts, lead if hip or len(pts)>3 else ash)
    beam(e,f,.085,leadseam,6)
    if hip:
        for p,q in [(a,e),(d,e),(b,f),(c,f)]:beam(p,q,.075,leadseam,6)
    if lines:
        count=max(1,round((x1-x0)/lines))
        for i in range(1,count):
            x=x0+(x1-x0)*i/count
            t=1 if not hip else min(1,(x-x0)/hip,(x1-x)/hip)
            for y in [y0,y1]:
                beam((x,y,z),(x,y+t*(yc-y),z+t*rise),.028,leadseam,4)
def rose(x,y,z,r,n=8,tier=1):
    # alternating cusped spokes and radial roundels
    panel(disk(x,z,r,32),y,pane)
    ring(x,y-.032,z,r,.10*r,trim,32)
    ring(x,y-.047,z,.90*r,.05*r,carving,24)
    ring(x,y-.05,z,.26*r,.06*r,trim,16)
    for j in range(n):
        a=(j+.5)*tau/n
        dx=cos(a);dz=sin(a)
        stroke([(x+.24*r*dx,z+.24*r*dz),(x+.89*r*dx,z+.89*r*dz)],y-.05,.042*r,.042*r,trim)
        if tier:
            a=j*tau/n
            l=r*.68
            ring(x+l*cos(a),y-.058,z+l*sin(a),min(.185,.66*sin(pi/n))*r,.045*r,carving,10)

def gothic(x,z,w,h,n=4,kind=0,orn=1):
    # kind 0 nave, 1 belfry, 2 blind, 3 doors, 4 Tudor, 5 plain
    a=min(w*(.46 if kind==4 else .76),h*.49)
    spring=z+h-a
    k=min(.16,w*.085)
    arcfill(x,-.024,z,w,a,spring,deep)
    if kind!=2:
        g=[pane,old,deep,oak,glass2,glass2][kind]
        arcfill(x,-.043,z+.075,w-k*1.5,a-k*.8,spring,g)
    mould(x,-.066,z,w,a,spring,k*.74,.13,patina)
    mould(x,-.143,z,w+k*1.2,a+k*.55,spring,k*.63,.16,trim)
    if orn:
        stroke(arch(x,spring,w+2.45*k,a+1.22*k),-.19,.14,k*.60,carving)
        for sign in (-1,1):
            slab(x+sign*(w*.5+1.25*k),-.136,spring-k,1.6*k,.3,1.5*k,carving)
        box(x,-.165,z,w+.5,.40,k*1.5,carving)
    if kind==3:
        # fan lights and painted archivolts above the planked oak doors
        panel([(x+w*.437,spring)]+list(reversed(arch(x,spring,w*.875,a*.886,9)))+[(x-w*.437,spring-.026)],-.077,pane)
        box(x,-.136,spring-.04,w*.96,.10,.126,patina)
        for i,(X,Z) in enumerate(arch(x,spring,w*.881,a*.88,7)[1:-1]):
            if not i%2:
                stroke([(x,spring),(X,Z)],-.119,.058,.051,carving)
        for i in range(1,15):
            xx=(i/15-.5)*w+x
            box(xx,-.063,(z+spring)/2,.016,.03,spring-z,deep)
        for s in [-1,1]:
            for t in [.19,.83]:
                box(x+s*.305*w,-.09,z+(spring-z)*t,.33*w,.03,.075,iron)
            ring(x+.125*w*s,-.105,z+1,.085,.024,iron,12)
        box(x,-.083,(z+spring)/2,.072,.11,spring-z,carving)
        return
    if kind==1:
        for i in range(max(0,int((spring-z)/.16)-1)):
            box(x,-.065,z+.17+i*.16,w-k*1.8,.06,.043,deep)
    if kind==2:return
    if n>1:
        for i in range(1,n):
            xx=x+(i/n-.5)*w
            box(xx,-.108,(z+spring)/2,k*.64,.14,spring-z,carving)
        if kind in (0,4) and h>=5:
            a1=z+(spring-z)*.47
            for zz in [a1]:
                box(x,-.132,zz,w,.16,.115,trim)
            for i in range(1,round((spring-z)/.66)):
                box(x,-.061,z+.66*i,w-.22,.023,.024,iron)
        if orn and a>k*3:
            for i in range(n):
                q=x+(i/n+.5/n-.5)*w; b=w/n; d=.12*a*(1-abs(n-1-i*2)/n)
                stroke(arch(q,spring,b*.96,min(a*.7,b*.60)+d,4),-.113,.11,k*.61,carving)
            if n>=4:
                for s in [-1,1]:
                    stroke(arch(x+s*w*.245,spring,w*.48,.585*a,5),-.138,.10,k*.59,trim)
                    ring(x+s*w*.245,-.123,spring+.375*a,.07*w,.048,trim,10)
                ro=.135*w if a>.57*w else .091*w
                rose(x,-.115,spring+a*.62,ro,6,0)
            elif n==2 and a>.42*w:
                ring(x,-.13,spring+.58*a,.10*w,k*.5,trim,12)
def pinnacle(x,y,z,h,d=1):
    u=h/5
    cyl(x,y,z+.27*h,.41*u,.54*h,ash,8,.33*u)
    for t,r in [(0,.53),(.13,.39),(.47,.43),(.53,.49),(.92,.11)]:
        cyl(x,y,z+t*h,.0+r*u,u*.115,carving,8)
    cyl(x,y,z+.735*h,.405*u,.425*h,patina,8,.047*u)
    if d:
        for a in range(4):
            dx=cos(a*pi/2);dy=sin(a*pi/2)
            slab(x+.365*u*dx,y+.365*u*dy,z+.16*h,.098*u,.098*u,.29*h,trim)
            for pct in (.61,.73,.84):
                r=u*(1-pct)
                cyl(x+r*dx,y+r*dy,z+h*pct,.14*u,.27*u,carving,5,.018*u)
    cyl(x,y,z+.98*h,.095*u,.145*h,carving,6,.034*u)
def castellate(w,z,n,m,high=.55):
    box(0,0,z+.11,w,.46,.31,m)
    for i in range(n+1):
        q=w*(i/n-.5);d=w/n*.51
        slab(q,0,z+.23,d,.42,high,m)
        box(q,0,z+.23+high,d+.085,.46,.11,carving)
def faceset(cx,cy,l,w):
    return [(cx,cy-w/2,0,l),(cx+l/2,cy,pi/2,w),(cx,cy+w/2,pi,l),(cx-l/2,cy,-pi/2,w)]
def cross(x,y,z,h=1.3):
    slab(x,y,z,.105,.105,h,carving)
    box(x,y,z+.73*h,.58*h,.12,.095,carving)
def butt(x,h,w=.96,d=1.4,big=True):
    # high angle buttress with oversailing offsets and lead weathering
    for j,(e,f) in enumerate(zip((-.15,.17,.47,.78),(.17,.47,.78,1))):
        dep=d*(1-j*.148); wid=w*(1-j*.07)
        slab(x,-dep*.49,e*h,wid,dep,f*h-e*h,ash if j<2 else bath)
        box(x,-dep*.50,f*h-.12,wid+.14,dep+.16,.20,carving)
        box(x,-dep*.5,f*h-.235,wid+.069,dep+.067,.083,patina)
        with frame(x,-dep+.06,f*h+.049,0,0,.41):
            box(0,0,0,wid+.085,.5,.14,trim)
    pinnacle(x,-d*.27,h,3.6 if big else 2.1,int(big))
def clock(x,z,r=1):
    panel(disk(x,z,r,48),-.28,pitch)
    for rr in (1,.68):
        ring(x,-.32,z,r*rr,.043,gold,32)
    for i in range(12):
        dx=sin(i*pi/6);dz=cos(i*pi/6)
        stroke([(x+dx*r*.735,z+dz*r*.735),(x+dx*r*.925,z+dz*r*.925)],-.344,.05,.065,gold)
    for a,f in [(1.4,.6),(5.67,.81)]:
        beam((x,-.362,z),(x+r*f*sin(a),-.362,z+r*f*cos(a)),.052,gold,6,.014)
CATH='College Green | Cathedral Close'
MARK='College Green | St Mark & Abbey Gate'
HALL='College Green | Council House'
def west_tower(cy):
    with frame(4.82,cy,0):
        slab(0,0,-3.0,8.49,8.48,34.6,bath)
        slab(0,0,31.61,8.40,8.40,.19,lead)
        for z,w,h,m in [(.34,8.97,.58,dun),(2.50,8.73,.25,carving),(15.14,8.72,.28,patina),(15.4,8.86,.26,trim),(21.4,8.95,.47,carving),(21.78,8.73,.15,trim),(22.83,8.8,.36,trim),(30.45,8.77,.13,patina),(30.68,8.89,.29,trim),(31.39,8.87,.26,carving)]:
            box(0,0,z,w,w,h,m)
        for x,y,a,w in faceset(0,0,8.49,8.48):
            with frame(x,y,0,a):
                if (cy>-10 and a==pi) or (cy<-10 and a==0) or a==-pi/2:
                    gothic(0,3.1,4.5,10.3,4)
                    for xx in [-2.25,-.75,.75,2.25]:
                        gothic(xx,15.65,1.07,5.17,1,2,0)
                        with frame(xx,-.055,0):
                            gothic(0,15.78,.64,4.6,1,2,0)
                for xx in [-3.42,3.42]:
                    slab(xx,-.26,-.48,.84,.65,22,ash)
                    slab(xx,-.205,21.3,.60,.54,9.53,trim)
                    for z in [2.5,6.2,11.6,15.4,21.65]:
                        box(xx,-.26,z,.97,.79,.265,carving)
                    slab(xx,-.49,25.4,.53,.40,.29,carving)
                    cyl(xx,-.476,26.2,.19,1.46,carving,6,.10)
                    sphere(xx,-.476,27.13,.14,.16,.19,trim)
                    pinnacle(xx,-.50,27.48,2.45,0)
                for j in range(10):
                    ring(-2.94+j*.654,-.044,22.23,.229,.071,carving,10)
                for xx in [-2.55,-.91,.91,2.55]:
                    W=1.52 if abs(xx)<1 else 1.09
                    gothic(xx,23.1,W,6.25 if W>1.1 else 5.65,2,1 if W>1.1 else 2,1)
                    stroke([(xx-W*.6,28.45),(xx,30.13),(xx+W*.6,28.45)],-.236,.2,.135,carving)
                    cyl(xx,-.21,30.16,.12,.57,carving,6,.033)
                castellate(8.19,31.4,7,bath,.42)
        for i in [-1,1]:
            for j in [-1,1]:
                x=3.58*i;y=3.64*j
                if i==1 and j*cy>-6:
                    cyl(x,y,26.5,1.11,11.2,ash,8)
                    for zz in [21,23,30.5,31.9]:
                        cyl(x,y,zz,1.23,.22,trim,8)
                    cyl(x,y,32.68,1.0,1.21,carving,8,.29)
                pinnacle(x,y,30.61,6.0)
def cathedral():
    with frame(-190.30,-300.22,17.21,radians(4.06)):
        setgroup(CATH,'Abbey church | nave, choir and Lady Chapel')
        bulk(.9,82.25,-24.89,-.95,-3,16.91,ash)
        bulk(9.22,38.7,-27.13,-24.89,-3,3.97,dun)
        for y0,y1,z,r in [(-24.95,-18.46,16.9,1.3),(-18.46,-7.45,17.4,2.13),(-7.45,-.91,16.9,1.3)]:
            roof(.75,82.32,y0,y1,z,r)
        bulk(.9,82.25,-18.46,-7.45,16.8,17.45,ash)
        bulk(82.1,94.19,-18.91,-6.9,-3,17.42,bath)
        roof(82.1,94.19,-18.93,-6.89,17.4,1.44)
        for y,a,x0,x1 in [(-.95,pi,9.05,38.95),(-24.89,0,9.05,38.95),(-.95,pi,49.9,82.15),(-24.89,0,49.9,82.15),(-6.9,pi,82.3,94.19),(-18.92,0,82.3,94.19)]:
            W=x1-x0; n=5 if W>16 else 2; w=W/n
            with frame((x1+x0)*.5,y,0,a):
                for z,d,h,m in [(.37,.52,.82,dun),(1.2,.42,.20,carving),(3.56,.40,.25,carving),(15.82,.33,.16,patina),(16.12,.56,.27,trim),(16.92,.52,.32,carving)]:
                    box(0,-.08,z,W,d,h,m)
                for j in range(n):
                    xx=(j+.5)*w-W*.5
                    if not (a==pi and x0<10 and j==4):
                        gothic(xx,3.87,w*.711,11.11,4)
                    for t in range(6):
                        tx=xx+(-.5+(t+.5)/6)*w
                        panel(disk(tx,16.56,.249,9),-.114,deep)
                        ring(tx,-.139,16.56,.213,.067,trim,9)
                for j in range(n+1):
                    xx=w*j-W*.5
                    butt(xx,16.78,1.12,1.87,True)
                    if j>0 and j<n:
                        with frame(xx,-2.0,0):
                            butt(0,13.5,.83,.84,True)
                        beam((xx,-2.62,12.95),(xx,-.81,15.7),.31,carving,5)
                        beam((xx,-2.51,13.6),(xx,-.64,16.37),.21,trim,5)
                        slab(xx,-1.7,-1,.63,1.77,12.4,dun)
        with frame(94.19,-12.905,0,pi/2):
            gothic(0,3.4,8.87,12.36,8)
            for xx in [-5.32,5.32]:butt(xx,17.5,1.08,1.75,True)
            castellate(11.82,17.52,10,bath)
            cross(0,0,18.35,1.5)
        for y,side in [(-18.7,-1),(-7.15,1)]:
            with frame(82.25,y+side*2.91,0,pi/2):
                gothic(0,4.07,3.76,10.44,3)
        # North porch centred in first bay
        setgroup(CATH,'North porch | lancets and carved entrance')
        with frame(12.60,5,0,pi):
            slab(0,2.98,-2,5.79,5.96,12.09,bath)
            panel([(-2.91,9.9),(2.91,9.9),(0,13.45)],-.070,ash)
            with frame(0,2.91,0,pi/2):roof(-3.08,3.07,-2.97,2.97,10.07,3.40)
            gothic(0,.06,3.25,6.88,2,3)
            for j in range(3):mould(0,-.24-j*.101,.055,3.65+j*.31,2.62+j*.16,4.57,.145,.162,trim if j%2 else carving)
            for x in (-2.63,2.63):
                butt(x,9.37,.61,.78,False)
            for x in [-1.4,0,1.4]:
                gothic(x,7.91,.87,2.04,1,2,0)
            rose(0,-.132,11.07,.79,7)
            stroke([(-2.96,10.07),(0,13.58),(2.96,10.07)],-.24,.25,.27,trim)
            cross(0,0,13.65)
            for s in [-1,1]:
                with frame(2.9*s,2.95,0,s*pi/2):
                    for i in [-1.33,1.33]:gothic(i,2.21,2.09,6.54,2)
            for i in range(4):
                box(0,-.43-i*.33,-.012-i*.074,5.38,.36,.14,grey)
        # Deep transept spanning north to Deanery, with clock and tower
        setgroup(CATH,'Crossing | north and south transepts')
        bulk(38.83,49.78,-31.42,5.94,-3,17.20,ash)
        with frame(44.305,-12.74,0,pi/2):roof(-18.77,18.77,-5.47,5.47,17.16,2.61)
        for y,a in [(5.95,pi),(-31.42,0)]:
            with frame(44.31,y,0,a):
                gothic(0,3.64,7.16,10.96,6)
                for s in [-1,1]:
                    x=s*4.82
                    slab(x,-.013,-2.9,1.45,1.38,21.96,ash)
                    for z in [1,3.21,8.39,13.3,17.46,18.76]:
                        box(x,-.013,z,1.64,1.56,.22,carving)
                    for j in [-.55,.55]:
                        for t in [-.55,.55]:
                            box(x+j,-.013+t,19.31,.36,.36,.64,trim)
                stroke([(-4.71,17.43),(0,19.93),(4.71,17.43)],-.12,.45,.32,trim)
                for j in range(-4,5):
                    box(j,0,20.13-abs(j)*.521,.56,.46,.6,carving)
                box(0,-.13,3.20,10.1,.43,.25,trim)
                if a:clock(0,16.59,1.3)
                cross(0,0,20.52,1.13)
        for x,a in [(38.83,-pi/2),(49.78,pi/2)]:
            with frame(x,2.34,0,a):gothic(0,4.6,4.43,9.84,4)
        bulk(49.49,58.36,-31.42,-24.94,-3,15.78,dun)
        bulk(39.12,58.31,-41.07,-31.42,-3,9.5,dun)
        roof(39.1,58.26,-41.09,-31.38,9.51,2.1)
        with frame(48.74,-41.08,0):
            for j in range(-2,3):gothic(j*3.66,2.32,2.26,5.91,2,5)
        for x0,x1,y0,y1,z in [(68,74.42,-29.39,-24.81,5.3),(74.42,82.49,-34.16,-24.85,9.18)]:
            bulk(x0,x1,y0,y1,-3.7,z,ash)
            with frame((x0+x1)*.5,y0,0):
                gothic(0,.95,(x1-x0)*.63,z*.75,4)
                castellate(x1-x0,z,7,carving)
                for s in [-1,1]:butt(s*(x1-x0)*.45,z,.69,.73,False)
        setgroup(CATH,'Crossing | tower, belfry and corner pinnacles')
        bulk(38.84,49.72,-18.53,-7.4,17.15,35.45,ash)
        for x,y,a,w in faceset(44.28,-12.965,10.88,11.13):
            with frame(x,y,0,a):
                for z,d,h in [(19.33,.53,.27),(25.85,.5,.24),(32.98,.76,.31),(34.41,.7,.12),(35.20,.6,.3)]:
                    box(0,-.056,z,w+.29,d,h,carving)
                for j in range(-2,3):
                    gothic(j*1.95,19.76,1.54,5.65,2,5,1)
                    gothic(j*1.95,26.24,1.49,6.12,2,1,1)
                for j in range(6):
                    xx=(j-2.5)*1.95
                    box(xx,-.326,26.43,.265,.49,14.24,trim)
                    pinnacle(xx,-.32,32.8,2.59,0)
                for i in range(15):
                    gothic((i-7)*.68,33.43,.41,1.05,1,2,0)
                castellate(w,35.31,9,bath,.68)
        for i in [-1,1]:
            for j in [-1,1]:
                x=44.28+5.1*i;y=-12.96+5.2*j
                cyl(x,y,26.53,.84,18.14,carving,8,.61)
                for z in [22.73,26,32.96,35.21]:
                    cyl(x,y,z,.91,.238,trim,8)
                pinnacle(x,y,35.25,4.04)
        # Elder Lady Chapel along the Green
        setgroup(CATH,'Elder Lady Chapel | triplets')
        bulk(49.84,66.17,-1,5.79,-2.6,9.41,dun)
        with frame(58.005,5.79,0,pi):
            for i in range(4):
                for j in [-1,0,1]:
                    gothic((i-1.5)*4.09+j*.93,2.53,.716,5.51-abs(j)*.77,1,5,0)
            for i in range(5):butt((i-2)*4.09,9.09,.54,.73,False)
            for z in [.72,2.18,8.81,9.51]:
                box(0,-.017,z,16.47,.47,.31,carving)
            castellate(16.38,9.48,19,ash,.40)
        with frame(66.17,2.27,0,pi/2):
            gothic(0,2.35,4.8,6.44,5)
            castellate(6.89,9.44,8,ash,.47)
        # Great west rose and double towers
        for y in [-4.22,-21.68]:
            setgroup(CATH,'West front | '+('north' if y>-10 else 'south')+' tower')
            west_tower(y)
        setgroup(CATH,'Great west rose & gateway')
        with frame(.76,-12.98,0,-pi/2):
            slab(0,.44,-2.9,9.08,1.05,26.53,bath)
            box(0,0,13.17,8.89,.61,.53,trim)
            box(0,0,23.48,9.1,.86,.52,trim)
            for i in range(-4,5):
                gothic(i*.92,22.04,.60,1.06,1,2,0)
            for s in [-1,1]:
                with frame(s*4.17,-.13,0):
                    butt(0,23.59,.75,1.16,True)
            with frame(0,-.134,0):
                rose(0,-.092,17.36,3.74,12)
                ring(0,-.14,17.36,3.99,.19,carving,38)
                for i in range(6):
                    a=tau*i/6
                    ring(.62*cos(a),-.298,17.36+.62*sin(a),.27,.078,carving,10)
                gothic(0,.12,4.4,8.57,2,3)
                for i in range(5):
                    mould(0,-.25-i*.13,.0,4.78+i*.39,3.52+i*.18,5.43,.203,.20,carving if i%2 else trim)
                for z in (5.12,.1):
                    box(0,-.175,z,4.4,.32,.31,trim)
                slab(0,-.143,.02,.41,.40,5.14,trim)
                for z,h in [(6.54,6.81),(19.1,5.77)]:
                    stroke([(-4.14,z),(0,z+h),(4.14,z)],-.928 if z<15 else -.56,.32,.27,trim)
                    for s in [-1,1]:
                        for i in range(1,10):
                            cyl(s*(4.14-.41*i),-.965 if z<15 else -.59,z+.10*i*h+.18,.16,.42,carving,6,.05)
                cross(0,-.52,25.04)
                for i in range(5):
                    slab(0,-1.1-i*.405,-.09-i*.09,8.16,.46,.17,grey)

def portal(w,s,h,j,t,m):
    """True through-arch with coved intrados. Front y=0."""
    a=arch(0,s,w,h,11)
    base=18 if s>20 else -2
    for side in [-1,1]:
        slab(side*(w+j)*.5,t*.5,base,j,t,s+h-base,m)
    for (x,z),(X,Z) in zip(a,a[1:]):
        face([(x,0,z),(X,0,Z),(X,0,s+h+.03),(x,0,s+h+.03)],m)
        face([(X,t,Z),(x,t,z),(x,t,s+h+.03),(X,t,s+h+.03)],m)
        face([(X,0,Z),(x,0,z),(x,t,z),(X,t,Z)],carving)
    mould(0,-.11,base,w+.15,h+.065,s,.18,.19,trim,11)
    mould(0,-.14,base,w+.53,h+.24,s,.15,.21,carving,11)
    mould(0,t+.039,base,w+.21,h+.086,s,.19,.13,carving,11)
    for i in [-1,1]:
        box(i*(w+j)/2,-.03,s,j+.12,.41,.21,trim)

def chapel():
    setgroup(MARK,'Lord Mayor’s Chapel | west front and nave')
    with frame(-127.28,-171.16,18.31,radians(37.25)):
        # Slant west wall, shallow south aisle
        prism([(0,0),(1.7,-9.42),(26,-9.36),(26,0)],-4,11.24,ash)
        prism([(1.7,-9.42),(2.29,-13.59),(13.19,-13.41),(25.89,-13.31),(25.9,-9.26)],-3,8.27,dun)
        bulk(25.78,34.17,-8.21,4.57,-4,11.73,ash)
        bulk(30.82,38.71,-10.4,.35,-4,11.02,bath)
        bulk(13.14,25.78,-13.3,-9.12,-4,5.62,ash)
        for a,b,c in [(2.35,13.11,8.34),(13.16,25.75,5.74)]:
            roof(a,b,-13.55,-9.18,c,1.46)
            with frame((a+b)*.5,-13.52,0):
                for j in range(3):
                    gothic((j-1)*(b-a)/3,1.11,(b-a)*.236,c*.74,3,4)
                for j in range(4):
                    butt((j-1.5)*(b-a)/3,c,.45,.52,False)
        # Long roof and ashlar-coped west gable
        roof(1.66,38.75,-8.17,.17,11.29,3.85)
        with frame(.853,-4.71,0,radians(-79.77)):
            panel([(-4.8,11.21),(4.8,11.21),(0,15.92)],.01,bath)
            stroke([(-4.82,11.39),(0,16.04),(4.83,11.39)],-.074,.54,.24,trim)
            for z in [.51,4.255,11.35]:
                box(0,-.053,z,9.46,.27,.16,carving)
            cross(0,-.12,16.07)
            for s in [-1,1]:
                butt(s*4.12,11.74,.82,1.16,False)
                gothic(s*2.32,.46,1.66,3.39,2,2)
                for x in [-.44,.44]:
                    gothic(s*2.32+x,.45,.64,2.84,1,2,0)
            gothic(0,.025,2.08,3.62,2,3)
            mould(0,-.221,.031,2.54,1.82,2.03,.165,.17,carving)
            for s in [-1,1]:
                cyl(1.25*s,-.287,1.01,.10,2.03,ash,12)
                cyl(1.25*s,-.285,1.87,.15,.21,trim,12)
            # eight-light traceried window, paired subarches and high rose
            gothic(0,4.71,6.79,9.20,8,5,0)
            for s in [-1,1]:
                x=s*1.635
                mould(x,-.158,4.75,3.17,2.31,8.43,.145,.139,trim)
                for j in [-1,1]:
                    mould(x+j*.784,-.148,4.78,1.56,1.19,8.5,.091,.091,carving)
                rose(x,-.18,9.87,.56,5,0)
            rose(0,-.174,11.56,1.43,8,1)
            for s in [-1,1]:
                ring(2.34*s,-.148,10.03,.38,.076,trim)
            for i in range(1,6):
                box(0,-.10,4.96+.693*i,6.38,.036,.036,iron)
            box(4.156,-1.02,6.22,.63,.084,.81,patina)
            beam((4.16,-1.07,6.44),(4.24,-1.26,5.94),.031,iron)
            # Interpretive plaque and iron lamps against the wall
            for s in [-1,1]:
                xx=2.294*s
                box(xx,-.268,1.91,1.19,.145,.826,iron)
                box(xx,-.353,1.91,1.115,.03,.733,pitch)
                label('ST MARK',xx,-.378,2.08,.134,letter,0,.96,'Roman')
                label('LORD MAYOR’S CHAPEL',xx,-.378,1.90,.080,letter,0,1.017,'Roman')
                beam((s*3.47,0,3.58),(s*3.47,-.68,3.58),.043,iron)
                cyl(s*3.47,-.68,3.34,.146,.41,glow,6,.207)
                cyl(s*3.47,-.68,3.61,.238,.171,iron,6,.048)
                cyl(s*3.47,-.68,3.09,.085,.125,iron,6,.167)
            for i in range(2):
                box(0,-1.06+i*.52,-.063,.0+7.33,.7,.174,grey)
        with frame(2.0,-11.506,0,radians(-81.98)):
            panel([(-2.08,8.18),(2.08,8.18),(0,10.52)],.01,bath)
            stroke([(-2.13,8.2),(0,10.54),(2.13,8.2)],-.063,.45,.18,trim)
            gothic(-.03,3.19,3.03,5.82,3)
            butt(1.73,8.12,.59,.83,False)
            box(0,-.038,2.78,4.1,.33,.16,trim)
            cross(0,-.03,10.52,.95)
        with frame(13,.02,0,pi):
            for i in range(4):
                xx=(i-1.5)*6.31
                for j in [-1,0,1]:
                    gothic(xx+j*1.14,2.03,.85,6.52-abs(j)*.58,1,5,0)
                mould(xx,-.118,1.80,4.64,3.17,7.14,.16,.16,trim)
            # The uphill end is a party wall against College Green 26–29.
            # A full fifth buttress here projects through the baker's fascia.
            for i in range(4):
                butt((i-2)*6.26,10.9,.68,1.18,False)
            castellate(25.71,11.12,19,ash,.35)
        with frame(38.74,-4.34,0,pi/2):
            gothic(0,1.7,7.17,8.83,6,4)
            castellate(10,11.24,9,bath,.54)
            for i in [-1,1]:butt(4.51*i,11.61,.75,1.1,True)
        with frame(29.98,4.57,0,pi):
            gothic(0,1.78,6.45,9.08,6,0)
            castellate(8.38,11.49,7,ash,.47)
            for i in [-1,1]:butt(3.61*i,11.71,.71,1.11,True)
        setgroup(MARK,'St Mark | banded crossing and belfry')
        with frame(29.24,-10.74,0):
            slab(0,0,-4,6.31,6.08,26.76,wing)
            for j in range(15):
                box(0,0,j*.51,6.357,6.102,.51,ash if j%2 else grit)
            for j in [7.51,10.36,15.16,21.6,22.48]:
                box(0,0,j,6.74,6.51,.22,carving)
            for x,y,a,w in faceset(0,0,6.39,6.13):
                with frame(x,y,0,a):
                    gothic(0,16.14,1.95,4.44,2,1)
                    gothic(0,11.19,.67,2.07,1,2,0)
                    if not a:
                        gothic(0,.09,1.78,3.48,2,3)
                        gothic(0,4.26,1.75,2.68,2)
                    castellate(w,22.44,5,bath,.97)
                    for s in [-1,1]:
                        box(s*2.57,-.21,10,.47,.51,23.71,trim)
                        beam((s*1.23,-.14,21.71),(s*1.23,-.85,21.9),.134,carving,6)
                pinnacle(x+cos(a)*(w/2-.24),y+sin(a)*(w/2-.24),22.55,3.29)

def gatehouse():
    setgroup(MARK,'Abbot’s Gatehouse | through-arches')
    with frame(-228.76,-310.70,17.11,radians(4.6)):
        # principal Norman gateway, wide and narrow passage
        with frame(4.36,0,0,pi):
            portal(3.89,2.75,1.945,1.04,8.05,dun)
            for j in range(31):
                a=j*pi/30
                stroke([(2.13*cos(a),2.75+2.13*sin(a)),(2.31*cos(a),2.75+2.31*sin(a))],-.22,.089,.125,trim)
            for side in (-1,1):
                for j in range(3):
                    xx=side*(1.986+.125*j)
                    cyl(xx,-.225,1.359,.078,2.74,carving,9)
                    cyl(xx,-.22,.256,.112,.48,patina,9,.091)
                    cyl(xx,-.22,2.613,.086,.192,trim,9,.119)
                slab(2.56*side,-.045,.0,.66,.158,.75,patina)
            for depth in (-.329,1.86,4.01,6.12,8.26):
                stroke(arch(0,2.75,3.84,1.924,16),depth,.117,.124,carving)
            for j in range(26):
                pts=[((2.297+.092*(k%2))*cos(pi*(j+k*.5)/26),2.75+(2.297+.092*(k%2))*sin(pi*(j+k*.5)/26)) for k in range(3)]
                stroke(pts,-.286,.093,.067,trim)
        with frame(8.38,0,0,pi):portal(1.54,2.23,.778,.25,8.1,dun)
        bulk(0,1.52,-8.08,0,-3,7.69,dun)
        bulk(1.3,7.77,-8.06,.012,4.7,7.69,dun)
        bulk(7.26,9.28,-8.08,.005,3,7.69,dun)
        for j in range(4):
            box(.25+1.02*j,-.13,7.98,.537,.492,.625,ash)
        box(1.71,-.028,7.59,3.58,.45,.204,carving)
        with frame(.61,-.063,0,pi):
            gothic(0,4.16,.713,2.01,1,5)
        with frame(1.97,-.063,0,pi):
            gothic(0,4.16,.713,2.01,1,5)
        bulk(3.21,9.24,-8.05,0,7.66,14.55,ash)
        bulk(9.13,14.46,-5.67,-.1,-3,5.07,dun)
        bulk(9.13,14.46,-10.8,-5.67,-3,15.72,dun)
        for yy,aa in [(0,pi),(-8.06,0)]:
            with frame(6.21,yy,0,aa):
                for z in [6.53,7.53,8.287,13.41,14.32]:
                    box(0,-.038,z,6.44,.49,.201,carving)
                gothic(0,8.63,2.36,4.02,3,4)
                for dx in [-2.11,2.11]:
                    gothic(dx,8.71,1.11,3.67,1,2)
                    cyl(dx,-.31,10.13,.27,1.81,carving,7,.143)
                    sphere(dx,-.31,11.25,.203,.181,.231,trim)
                    pinnacle(dx,-.31,11.69,1.23,0)
                for j in range(11):
                    box((j-5)*.492,-.13,7.94,.325,.09,.47,patina)
                castellate(6.03,14.36,5,ash,.534)
                for s in [-1,1]:
                    cyl(s*2.86,-.17,10.99,.416,7.15,dun,8)
                    pinnacle(s*2.86,-.17,14.69,1.97,0)
        with frame(11.85,-.075,0,pi):
            gothic(0,.015,2.39,3.96,2,3)
            castellate(5.11,4.99,5,dun,.56)
        with frame(11.85,-5.67,0,pi):
            gothic(0,6.71,2.29,4.84,2)
            castellate(5.31,15.69,4,dun,.52)
        for x,a in [(3.21,-pi/2),(9.26,pi/2)]:
            with frame(x,-4,0,a):
                for j in [-1.8,1.8]:
                    gothic(j,8.81,1.14,2.42,2,4)
                castellate(8,14.36,7,ash)

POOL=[(-190.83, -171.88), (-194.91, -175.9), (-199.19, -180.22), (-204.59, -186.75), (-207.91, -191.53), (-212.62, -198.87), (-216.49, -206.27), (-215.79, -206.54), (-216.25, -207.78), (-216.0, -207.9), (-216.3, -208.66), (-215.03, -209.16), (-216.11, -212.04), (-215.88, -212.47), (-215.83, -213.05), (-215.92, -213.52), (-216.2, -214.06), (-216.55, -214.39), (-217.04, -214.67), (-218.05, -217.43), (-219.08, -217.1), (-219.43, -218.01), (-219.79, -217.94), (-220.23, -219.04), (-221.27, -218.72), (-223.42, -227.79), (-225.11, -238.67), (-225.08, -249.93), (-224.41, -260.57), (-223.35, -266.29), (-220.56, -277.85), (-209.9, -275.09), (-210.19, -274.22), (-209.17, -273.44), (-208.55, -272.7), (-208.08, -271.53), (-208.07, -270.33), (-208.15, -269.4), (-208.61, -268.42), (-209.12, -267.62), (-209.65, -267.11), (-210.46, -266.45), (-211.55, -266.02), (-212.71, -265.97), (-214.63, -266.25), (-216.24, -255.85), (-216.52, -248.73), (-216.16, -239.75), (-215.19, -232.6), (-213.76, -225.89), (-211.89, -219.37), (-209.74, -213.69), (-206.3, -206.14), (-202.91, -199.91), (-199.24, -194.27), (-194.69, -188.55), (-189.04, -182.48), (-183.83, -177.54), (-180.07, -174.45), (-179.61, -175.06), (-178.86, -175.71), (-177.94, -176.28), (-177.06, -176.66), (-176.08, -176.95), (-174.96, -176.91), (-173.86, -176.54), (-172.86, -176.0), (-172.2, -175.3), (-171.58, -174.34), (-171.37, -173.13), (-171.43, -171.93), (-171.72, -170.99), (-172.08, -170.2), (-171.58, -169.82), (-177.67, -161.53), (-186.53, -168.58), (-186.92, -168.21)]
def basin():
    setgroup(HALL,'Reflecting pool | shaped Portland coping')
    prism(POOL,16.5,17.775,wet)
    for p,q in zip(POOL,POOL[1:]+POOL[:1]):
        d=dist(p,q); N=max(1,round(d/1.27))
        with frame((p[0]+q[0])*.5,(p[1]+q[1])*.5,0,atan2(q[1]-p[1],q[0]-p[0])):
            box(0,0,17.41,d+.061,.411,.801,patina)
            for j in range(N):
                box(((j+.5)/N-.5)*d,0,17.87,d/N-.014,.476,.144,grey)
    # concentric low stone islands in shallow pool
    for x,y in [(-213.29,-270.55),(-176.5,-172.46)]:
        cyl(x,y,17.832,2.36,.115,grey,36)
        cyl(x,y,17.901,2.253,.08,wet,36)

def sash(x,z,w,h,case=0,n=3,t=4):
    # Deep dark opening, separate sash leaves. Hidden glazing bars are not subdivided.
    if case:
        slab(x,-.036,z-.18,w+.53,.158,h+.41,chalk)
        slab(x,-.127,z-.018,w+.18,.085,h+.061,patina)
        y=-.176
    else:y=-.04
    box(x,y,z+h*.5,w+.072,.075,h+.075,deep)
    box(x,y-.041,z+h*.5,w-.112,.036,h-.134,glow)
    box(x,y-.065,z-.044,w+.31,.261,.138,carving)
    for i in range(n+1):
        xx=x+(i/n-.5)*(w-.084)
        box(xx,y-.093,z+h*.5,.033 if i and i<n else .082,.085,h,fin)
    for i in range(t+1):
        box(x,y-.092,z+.04+i*(h-.08)/t,w,.084,.031 if i not in (0,t,t/2) else .085,fin)
def rail(w,h=1.07):
    n=max(3,round(w/.165))
    for z in (.145,h-.13,h):
        box(0,0,z,w+.036,.035,.038,iron)
    for j in range(n+1):
        x=(j/n-.5)*w
        box(x,0,h*.495,.017,.017,h,iron)
        if j%7==0:
            cyl(x,0,h*.5,.038,h+.054,iron,6)
            sphere(x,0,h+.04,.048,.048,.07,iron,6,3)
def horse(s):
    # Small rearing unicorn weathervane, silhouetted at 25 m above the Green
    with frame(0,0,.0,s*pi/2):
        cyl(0,0,.26,.12,.61,bronze,8)
        sphere(0,0,1.01,.65,.231,.335,gold,11,6)
        sphere(.401,0,1.16,.347,.26,.34,gold)
        beam((.43,0,1.212),(.69,0,1.758),.233,gold,9,.112)
        sphere(.721,0,1.782,.225,.135,.147,gold)
        beam((.788,0,1.781),(.964,0,1.618),.112,gold,7,.092)
        beam((.796,0,1.858),(1.45,0,2.194),.058,gold,8,.003)
        for sign in (-1,1):
            beam((.644,.079*sign,1.862),(.595,.121*sign,2.031),.048,gold,6,.013)
            for p,q,r in [((-.44,.116*sign,.91),(-.671,.144*sign,.542),(-.46+.21*sign,.156*sign,.19)),((.45,.128*sign,1.002),(.871,.14*sign,1.073+.075*sign),(.921+.113*sign,.177*sign,.751))]:
                beam(p,q,.097,gold,7,.056)
                beam(q,r,.056,gold,7,.041)
        beam((-.57,0,1.011),(-.908,0,1.33),.141,gold,7,.088)
        beam((-.908,0,1.33),(-1.26,0,1.371),.088,gold,7,.017)
def civic_end(side):
    # symmetrical wings angled to the termination of Harris's crescent
    with frame(side*58.48,-18.33,0,-side*radians(32.4)):
        bulk(-6.35,6.35,.0,31.95,9.67,32.36,brick)
        for z,e,h,m in [(17.47,.22,.44,carving),(19.18,.13,.24,chalk),(24.73,.087,.214,carving),(29.84,.21,.25,chalk),(32.16,.31,.32,chalk),(32.456,.27,.144,carving)]:
            box(0,15.97,z,12.73+e*2,31.97+e*2,h,m)
        with frame(0,15.985,0,pi/2):
            roof(-15.99,15.99,-6.37,6.37,32.52,9.98,6.11,.57)
        with frame(0,6.116,42.55):horse(side)
        # Trompe recess behind stone arch, high double doors and pedimented balcony
        arcfill(0,-.23,17.38,8.37,4.14,24.86,deep)
        for j in range(3):
            mould(0,-.267-j*.098,17.4,8.58+j*.49,4.29+j*.245,24.86,.27,.245,chalk if j!=1 else carving,17)
        for sign in [-1,1]:
            xx=sign*4.54
            slab(xx,-.338,17.52,1.16,.5,7.46,chalk)
            box(xx,-.385,24.92,1.34,.711,.427,trim)
            box(xx,-.36,18.32,1.43,.57,1.46,carving)
        with frame(0,-.255,0):
            box(0,-.02,19.91,5.21,.126,4.62,oak)
            for j in range(14):
                box((j-6.5)*.351,-.112,19.89,.316,.032,4.48,old)
            for s in [-1,1]:
                box(s*.23,-.177,19.37,.04,.08,.80,gold)
            box(0,-.137,22.314,6.57,1.16,.38,chalk)
            for j in range(23):
                cyl((j-11)*.252,-.637,22.94,.061,.82,carving,8,.086)
            box(0,-.637,23.39,6.04,.18,.19,trim)
            sash(0,22.89,2.41,3.27,1,4,5)
            for s in [-1,1]:
                xx=s*1.88
                cyl(xx,-.37,24.44,.19,3.71,carving,10,.151)
                box(xx,-.37,26.31,.57,.55,.26,chalk)
            box(0,-.4,26.55,4.82,.58,.24,chalk)
            panel([(-2.29,26.61),(2.29,26.61),(0,27.96)],-.41,carving)
            stroke([(-2.45,26.55),(0,28.02),(2.45,26.55)],-.52,.38,.19,chalk)
        box(0,-.57,29.32,.76,.214,1.14,chalk)
        for s in [-1,1]:
            with frame(s*6.35,15.96,0,s*pi/2):
                if s==side:
                    for j in range(7):
                        x=(j-3)*3.84
                        sash(x,20.11,1.49,2.95,j%3==0)
                        sash(x,25.46,1.49,2.91)
                        sash(x,30.61,1.24,1.11,0,3,2)
                        sash(x,15.94,1.35,2.12)
                else:
                    with frame(-10*side,0,0):
                        gothic(0,17.48,4.71,6.92,2,3)
        with frame(0,31.962,0,pi):
            for j in range(-1,2):
                for z in [15.41,20.21,25.52]:
                    sash(j*3.17,z,1.74,2.83)
            for j in [-1.5,-.5,.5,1.5]:
                cyl(j*3.17,-.26,22.26,.421,14.02,carving,12,.34)
                box(j*3.17,-.29,29.36,1.07,.92,.31,chalk)
def civic():
    # city hall local z remains AOD, front looks towards negative y
    setgroup(HALL,'Vincent Harris | north & south returns')
    with frame(-219.47,-212.21,0,radians(69.65)):
        for i in [-1,1]:civic_end(i)
        setgroup(HALL,'Concave elevation | hipped roof and sashes')
        R=111.89;H=10.89;A=asin(59.1/R);N=19
        def xy(a,d=0):return (sin(a)*(R+d),H-R+(R+d)*cos(a))
        def v(a,d,z):return (*xy(a,d),z)
        # roof bands and folded joints, wall is made from surveyed arc
        for i in range(2*N):
            a=-A+A*i/N; b=a+A/N; theta=(a+b)*.5; W=2*R*sin((b-a)*.5)
            p,q=xy(a),xy(b)
            prism([p,q,xy(b,16.6),xy(a,16.6)],10.5,32.45,brick)
            for d,z,D,Z in [(0,32.45,.76,32.63),(.76,32.63,1.14,35.85),(1.14,35.85,5.85,42.23),(5.85,42.23,10.82,35.36),(10.82,35.36,11.76,32.54),(11.76,32.54,16.6,32.54)]:
                face([v(a,d,z),v(b,d,z),v(b,D,Z),v(a,D,Z)],lead)
                for j in range(5):
                    u=a+(b-a)*j/5
                    beam(v(u,d,z),v(u,D,Z),.026,leadseam,4)
            beam(v(a,5.85,42.24),v(b,5.85,42.24),.118,leadseam,7)
            x,y=(p[0]+q[0])*.5,(p[1]+q[1])*.5
            with frame(x,y,0,-theta):
                for z,h,d,m in [(16.65,3.75,.25,carving),(19.58,.45,.31,chalk),(24.32,.28,.18,chalk),(29.67,.34,.20,chalk),(32.22,.31,.45,chalk),(32.49,.23,.56,trim)]:
                    box(0,-.035,z,W+.08,d,h,m)
                if abs(x)>13.16:
                    sash(0,20.33,1.65,3.19,i%3==0)
                    sash(0,25.27,1.63,3.21)
                    sash(0,30.31,1.49,1.42,0,3,2)
                    if i%3==1:
                        cyl(-1.377,-.176,25.53,.055,12.22,leadseam,8)
                        for z in [20.28,23.33,26.21,29.52]:
                            box(-1.377,-.13,z,.166,.226,.075,iron)
                else:sash(0,30.33,1.5,1.41,0,3,2)
                if i%2==1 and abs(x)>4:
                    # dormers in steep lead slope
                    slab(0,1.64,33.94,1.56,1.74,2.23,lead)
                    with frame(0,.765,0):
                        sash(0,34.29,1.08,1.47,0,3,3)
                    box(0,1.61,36.24,1.78,1.94,.14,leadseam)
                if abs(x)>26:
                    with frame(0,16.636,0,pi):
                        for z in [14.33,19.43,24.96,29.82]:
                            sash(0,z,1.68,2.11,0,3,3)
            # Sloped forecourt and true iron guard along the basin
            def ztop(t):return max(17.77,20.29-abs(sin(t))*R*.044)
            aa=ztop(a);bb=ztop(b)
            face([v(a,-10.91,aa),v(b,-10.91,bb),v(b,0,bb),v(a,0,aa)],grey)
            face([v(a,-10.91,16.1),v(b,-10.91,16.1),v(b,-10.91,bb),v(a,-10.91,aa)],ash)
            p,q=xy(a,-10.93),xy(b,-10.93)
            if abs(x)>4.5:
                with frame((p[0]+q[0])/2,(p[1]+q[1])/2,(aa+bb)/2,-theta,-atan2(bb-aa,dist(p,q))):
                    box(0,.02,.081,dist(p,q)+.072,.42,.20,chalk)
                    with frame(0,0,.17):rail(dist(p,q)+.044)
                if i%3==0:
                    cyl(*p,aa+.693,.28,1.4,carving,8)
                    cyl(*p,aa+1.378,.33,.19,chalk,8)
                    sphere(*p,aa+1.62,.203,.203,.208,trim)
        setgroup(HALL,'Council chamber | Deanery Road elevation')
        bulk(-31.14,31.2,21.57,30.11,10.6,30.39,brick)
        bulk(-25.93,26.21,28.82,37.55,10.25,29.41,brick)
        with frame(0,37.55,0,pi):
            for x in range(-22,23,4):
                sash(x,18.42,2.28,8.69,1,5,10)
                sash(x,13.58,2.25,2.48)
            for x in range(-24,25,4):
                slab(x,-.172,12.47,.716,.68,16.6,carving)
                box(x,-.17,28.84,1,.87,.61,trim)
            box(0,-.03,29.61,52.73,.84,.41,chalk)
        for s in [-1,1]:
            slab(s*28.56,22.75,10.48,5.2,14.42,28.54,brick)
            box(s*28.56,22.75,39.09,5.57,14.72,.46,carving)
            with frame(s*31.20,24.74,0,s*pi/2):
                for j in [-1,0,1]:
                    for z in (14.11,19.45,23.91,28.46,33.02):
                        sash(j*2.38,z,1.17,2.49)
        setgroup(HALL,'Council House | entrance rotunda')
        # projecting blind block and full-width forecourt
        bulk(-13.71,13.86,7.62,11.03,16.2,25.45,brick)
        box(0,9.42,25.52,27.75,3.94,.28,chalk)
        box(0,7.77,20.64,27.86,.61,.44,chalk)
        for s in [-1,1]:
            for j in range(4):
                slab((5.26+j*2.25)*s,7.55,20.93,1.48,.18,3.17,wing)
                box((5.26+j*2.25)*s,7.43,24.22,1.58,.35,.225,trim)
        with frame(0,7.57,0):
            for j in range(3):
                slab((j-1)*1.16,-.1,20.22,1.16,.18,3.64,bronze)
                slab((j-1)*1.16,-.21,20.69,.94,.063,2.67,pane)
            label('CITY HALL',0,-.27,24.42,.41,chalk,0,4.07,'Roman')
        box(0,4.02,19.02,9.11,8.15,2.6,grey)
        for x,y,a,w in faceset(0,4.05,8.62,8.1)[:2]+[(-4.31,4.05,-pi/2,8.1)]:
            with frame(x,y,0,a):
                portal(4.79,24.04,2.395,(w-4.79)/2,.87,brick)
                box(0,.41,26.99,w,.84,1.18,brick)
                box(0,.42,27.69,w+.37,1.17,.324,chalk)
                box(0,.42,27.94,w+.28,1.01,.19,carving)
                for s in [-1,1]:
                    slab((w*.5-.8)*s,-.037,20.29,.52,.235,4.01,carving)
                if not a:
                    label('CITY HALL',0,-.112,27.14,.36,trim,0,4.2,'Carved')
        box(0,4.08,28.12,8.67,8.23,.34,chalk)
        with frame(0,4.02,0,pi/8):
            cyl(0,0,28.77,4.305,1.23,brick,8)
            cyl(0,0,29.52,4.43,.31,trim,8)
            cyl(0,0,29.74,4.55,.15,chalk,8)
            for j in range(9):
                p=j*pi/18;q=(j+1)*pi/18
                cyl(0,0,29.815+1.31*(sin(p)+sin(q)),4.27*cos(p),2.62*(sin(q)-sin(p)),carving,32,4.27*cos(q))
            cyl(0,0,32.62,.42,.41,chalk,8)
            sphere(0,0,33.03,.27,.27,.31,bronze,8)
        for s in [-1,1]:
            for j in range(4):
                x=s*(6.56+10.21*j);y=xy(asin(x/R),-10.17)[1];z=20.27-.044*abs(x)
                cyl(x,y,z+4.67,.068,9.37,fin,8,.042)
                sphere(x,y,z+9.37,.089,.089,.096,gold)
                if j<2:flag(x,y,z+9.06,s+j)
def flag(x,y,z,i):
    # folds and crossed heraldic stripes carried by discrete fabric panels
    white=mat('Green / Bleached flag','DBD9CB','fabric')
    scarlet=mat('Green / Vermilion flag','982F33','fabric')
    blue=mat('Green / Union flag blue','20354E','fabric')
    def p(a,b):
        return (x+2.27*a,y+.26*a+.19*sin(9*a+i*.92+2*b)*min(1,a*6),z-1.29*b-.22*a+.108*sin(14*a+i+b*2)*a)
    for k in range(22):
        for j in range(12):
            a=(k+.5)/22;b=(j+.5)/12
            dg=min(abs(a-b),abs(1-b-a))
            m=scarlet if abs(a-.5)<.053 or abs(b-.5)<.091 else white
            if not i%2 and abs(a-.5)>.089 and abs(b-.5)>.143:
                m=scarlet if dg<.036 else white if dg<.105 else blue
            face([p(k/22,j/12),p(k/22,(j+1)/12),p((k+1)/22,(j+1)/12),p((k+1)/22,j/12)],m)

def build():
    palette()
    cathedral()
    chapel()
    gatehouse()
    basin()
    civic()
    monuments()

def biography(m,order=0):
    # Carved or cast figures as massed drapery, seen from the paths
    # order 0 Elizabethan merchant, 1 Victoria, 2 Roy.
    def pleat(knots,n=32,fold=.06):
        vv=[];ff=[]
        for k,(z,r,d,x,y) in enumerate(knots):
            for j in range(n):
                a=tau*j/n
                p=1+fold*(sin(12*a+z*1.43)+.46*cos(7*a-.71*z))
                vv.append((x+r*cos(a)*p,y+d*sin(a)*p,z))
                if k:
                    s=(k-1)*n
                    ff.append((s+j,s+(j+1)%n,s+(j+1)%n+n,s+j+n))
        ff.append(tuple(reversed(range(n))))
        ff.append(tuple(range(len(vv)-n,len(vv))))
        mesh(vv,ff,m)
    if order==2:
        pleat([(.05,.40,.35,.0,.01),(.32,.34,.28,.03,.02),(1.24,.294,.24,.03,.01),(1.39,.26,.21,.01,.0),(1.94,.41,.27,0,0),(2.11,.33,.17,0,.0),(2.21,.15,.16,.0,.0)],48,.073)
        for i in range(3):beam((-.26,.02,1.43+i*.04),(.23,-.24,1.31+i*.04),.04,m)
        pleat([(.06,.412,.14,.016,.302),(.54,.365,.18,-.014,.232),(1.81,.416,.205,0,.198),(2.13,.243,.115,0,.083)])
        sphere(-.014,-.045,2.514,.246,.208,.174,m,16)
        for i in range(4):sphere(-.029,-.05,2.438+i*.04,.251,.221,.074,m,16)
        for i in range(3):
            box(-.155,-.36,1.59+i*.052,.26,.26,.045,m,.21)
    if order==1:
        pleat([(.0,.79,.71,0,.151),(.27,.694,.582,.0,.126),(.86,.53,.49,.01,.06),(1.31,.43,.41,.0,.0),(1.62,.306,.267,.0,.0),(1.89,.366,.341,.0,.0),(2.08,.43,.271,.0,.0),(2.21,.18,.16,0,-.021)],64,.087)
        pleat([(.041,.782,.36,.14,.513),(.58,.671,.27,0,.422),(1.12,.551,.276,.041,.294),(2.015,.508,.208,.0,.106),(2.178,.29,.23,.0,.0)])
        for j in range(13):
            a=j*pi/12
            sphere(.367*cos(a),-.294*sin(a)-.04,2.137-.199*sin(a),.046,.045,.064,m,6,4)
        for s in [-1,1]:
            beam((.174*s,.027,2.413),(.488*s,.302,1.72),.083,m,7,.117)
        cyl(0,-.062,2.548,.162,.142,m,12,.184)
        for j in range(9):
            a=tau*j/9
            cyl(.15*sin(a),-.055+.15*cos(a),2.653,.042,.154,m,5,.017)
        sphere(.358,-.464,1.63,.139,.139,.139,m)
        beam((.358,-.464,1.76),(.358,-.464,1.913),.021,m)
        beam((.282,-.464,1.85),(.434,-.464,1.85),.019,m)
        beam((-.31,-.381,1.03),(-.61,-.425,2.12),.032,m)
        sphere(-.61,-.425,2.16,.086,.091,.095,m)
    if order==0:
        for i in [-1,1]:
            hip=(i*.148,.0,1.169);knee=(i*.189,-.097+i*.073,.57);boot=(i*.263,.002+i*.04,.053)
            beam(hip,knee,.136,m,10,.078)
            beam(knee,boot,.10,m,10,.066)
            sphere(i*.263,-.103+i*.04,.062,.101,.216,.077,m)
            sphere(i*.14,.0,1.118,.209,.231,.256,m)
        pleat([(.99,.303,.24,0,0),(1.34,.24,.21,0,0),(1.93,.406,.26,0,.0),(2.05,.345,.204,0,.0),(2.171,.148,.175,.0,.0)])
        pleat([(.446,.379,.17,-.137,.27),(.751,.381,.145,-.116,.262),(1.45,.319,.117,-.108,.164),(2.05,.417,.159,-.064,.134),(2.168,.151,.142,.0,.02)])
        cyl(0,0,2.155,.216,.12,m,13,.24)
        cyl(0,0,2.523,.302,.061,m,24)
        cyl(.023,0,2.616,.208,.174,m,17,.153)
        cyl(-.08,-.154,2.24,.042,.194,m,9,.124)
        beam((.313,-.41,1.59),(.281,-.36,1.917),.065,m)
    for i in [-1,1]:
        a=(i*.36,.00,1.97); b=(i*.46,-.129,1.568); c=(i*.297,-.40,1.5+.12*i)
        sphere(*a,.116,.136,.129,m)
        beam(a,b,.147,m,11,.126)
        sphere(*b,.13,.13,.128,m)
        beam(b,c,.124,m,10,.087)
        sphere(*c,.098,.09,.095,m,10,6)
    cyl(.0,.0,2.175,.119,.246,m,10)
    sphere(.0,-.054,2.351,.174,.171,.216,m,15,9)
    sphere(.0,-.123,2.284,.131,.10,.126,m,12,7)
    beam((0,-.222,2.401),(0,-.255,2.318),.015,m,8,.033)
    for j in [-1,1]:
        sphere(.168*j,-.031,2.337,.024,.034,.055,m,8,4)
        beam((.015*j,-.214,2.384),(.115*j,-.188,2.369),.021,m,6,.011)
        sphere(.066*j,-.207,2.35,.024,.018,.015,m,7,4)

def monuments():
    setgroup(HALL,'The merchant | lantern and balustrades')
    with frame(-219.47,-212.21,0,radians(69.65)):
        box(0,-.466,19.21,6.12,1.13,2.22,chalk)
        box(0,-.733,20.29,6.37,1.41,.267,carving)
        box(0,-1.13,19.08,5.77,.29,.93,patina)
        box(0,-1.169,18.54,5.97,.349,.171,carving)
        for i in [-1,1]:
            for j in range(7):
                cyl((.72+.31*j)*i,-1.12,20.87,.081,.93,carving,9,.066)
            box(i*1.72,-1.122,21.38,2.47,.32,.165,trim)
            slab(i*2.826,-1.084,20.31,.38,.49,1.08,trim)
            sphere(i*2.83,-1.116,21.61,.141,.14,.17,chalk)
        with frame(0,-1.162,20.42):
            slab(0,0,.0,1.10,1.02,.661,carving)
            slab(0,0,.653,1.19,1.06,.112,trim)
            with frame(0,0,.77):biography(chalk,0)
        beam((0,3.87,28.106),(0,3.87,25.95),.031,bronze)
        cyl(0,3.87,25.71,.466,.39,bronze,12,.066)
        cyl(0,3.87,24.921,.32,1.211,light,8,.44)
        for j in range(8):
            a=tau*j/8
            beam((.32*sin(a),3.87+.32*cos(a),24.32),(.44*sin(a),3.87+.44*cos(a),25.53),.024,iron,6)
        cyl(0,3.87,24.232,.113,.176,bronze,8,.34)
    setgroup(HALL,'Victoria | eastern point of College Green')
    with frame(-54.21,-250.90,ground(-54.21,-250.90),radians(54)):
        for i in range(5):
            with frame(0,0,0,pi/8):
                cyl(0,0,-.036+i*.162,2.96-i*.354,.247,patina if i==4 else grey,8)
        box(0,0,.979,1.84,1.82,.522,carving)
        box(0,0,1.217,1.976,1.948,.120,trim)
        slab(0,0,1.267,1.57,1.57,2.08,carving)
        for x in [-.737,.737]:
            for y in [-.737,.737]:cyl(x,y,2.29,.142,2.09,trim,8)
        for j in range(3):
            box(0,0,3.409+j*.125,1.757+j*.138,1.757+j*.138,.143,trim if j!=1 else carving)
        label('VICTORIA',0,-.8,2.481,.153,patina,0,1.16,'Carved')
        label('R E G I N A',0,-.8,2.269,.093,patina,0,1.14,'Carved')
        label('1888',0,-.8,1.89,.096,patina,0,1.06,'Carved')
        with frame(0,0,3.736):biography(chalk,1)
    setgroup(HALL,'Raja Rammohun Roy | southern plaza')
    with frame(-222.80,-294.09,ground(-222.8,-294.09),radians(144)):
        for i in range(3):
            box(0,0,.055+.16*i,1.96-.261*i,1.96-.261*i,.166,grey)
        slab(0,0,.45,1.21,1.21,.779,carving)
        slab(0,0,1.22,1.32,1.32,.15,trim)
        box(0,-.654,.86,.878,.117,.428,bronze)
        label('RAJA RAMMOHUN ROY',0,-.721,.917,.068,trim,0,.786,'Carved')
        label('1772 – 1833',0,-.721,.79,.057,trim,0,.77,'Carved')
        with frame(0,0,1.328):biography(bronze,2)
