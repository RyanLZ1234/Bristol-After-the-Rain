"""Woodland Road steps, battered bank, stone coping, planters and refuge."""
from north_street import *
from north_course import route
from wood_profile import HOUSES,bank
from triangle_joinery import here,strand
from campus_masonry import courses,stonework,darkstone,jointer,crust,split,soot,tagRed,signWhite
from north_gardens import instance,plant,hedge_piece
from functools import lru_cache

joint=m('Woodland / wet mortar','574A40','stone.rubble')
lime=colours('Woodland / relaid coping','A2856F 8D7766 867163 947A66 78675B A08E78','stone.coping')
pans=colours('Woodland / bullnose brick','794335 835041 875042 693C33 74483C 925744','tile.clay')
vintage=colours('Woodland / wrought gates','282928 243134 373A34 46473E 989994 B7B3A9 D6D3C7','metal')
def section(c,s,d=6.67,z=0):
    x,y,_=c.world((s,-d))
    return frame(x,y,z,c.yaw(s))
def at(c,s,d):
    x,y,_=c.world((s,-d))
    return x,y,floor_z(x,y)
def pavement(c,s):return at(c,s,6.348)[2]

def slope(a,b,y,Y,z,Z,t,T,material):
    # Solid trapezoid between two levels. Local X goes downhill.
    mesh([(q,r,k)for q,l,h in ((a,z,t),(b,Z,T))for r,k in ((y,l),(Y,l),(Y,h),(y,h))],
         [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],material)

def wall(c,start,end,r):
    # Keep the masonry courses nearly level as the pavement falls. Depth
    # compresses into the terraced ground below the rounded coping.
    spans=np.linspace(start,end,max(2,ceil((end-start)/2.78)+1))
    for a,b in zip(spans,spans[1:]):
        p,q=[at(c,s,6.465) for s in (a,b)]
        w=dist(p[:2],q[:2])
        z,Z=[pavement(c,s) for s in (a,b)]
        t,T=z+bank(a),Z+bank(b)
        if a>178.1 and b<184.:
            t=max(t,z+1.468);T=max(T,Z+1.468)
        with frame(*p[:2],0,atan2(q[1]-p[1],q[0]-p[0])):
            import wood_masonry as stone
            slope(-.025,w+.022,0,.478,z-.513,Z-.504,t-.109,T-.109,r.choice(stone.lime))
            stone.run(.002,w-.002,z-.092,Z-.092,t-.126,T-.126,0.,r)
            slope(-.022,w+.022,-.013,.501,t-.137,T-.137,t-.088,T-.088,r.choice(stone.lime))
            if a>241.:
                stone.ridge(w,t,T,r,pans)
            else:
                # The higher return and the garden at 77 keep broad,
                # finished stone slabs with visible mitre joints.
                n=max(1,round(w/.653))
                for j in range(n):
                    x=j*w/n+.004;X=(j+1)*w/n-.004
                    A=t+(T-t)*j/n;B=t+(T-t)*(j+1)/n
                    slope(x,X,-.065,.511,A-.117,B-.117,A+.012,B+.012,r.choice(lime))
            for d in np.arange(r.uniform(.41,3.437),w,2.914):
                base=z+(Z-z)*d/w+.287
                beam((d,.015,base),(d,-.057,base),.043,strap,8)
                beam((d,-.056,base),(d,-.079,base),.033,dark,8)
            if a>243. and r.random()<.43:
                for x in (w-.018,):
                    bar(x,-.013,(Z+T)*.5,.128,.104,T-Z-.192,r.choice(bricks))

def gateleg(x,g,h,shade,r):
    box(x,0,g+h*.5-.068,.448,.499,h+.142,r.choice(bricks))
    n=max(2,round(h/.081))
    for j in range(n):
        t=g+(j+.5)*h/n; d=.448
        for k in range(2):
            bar(x+(k-.5)*d*.5,-.251,t,d*.5-.008,.031,h/n-.008,r.choice(pans))
        if j in (n-3,1):box(x,0,t,.474,.525,h/n-.005,r.choice(pans))
    box(x,0,g+h+.046,.512,.568,.091,r.choice(lime))
    box(x,0,g+h+.122,.458,.517,.073,r.choice(lime))
    box(x,0,g+h+.172,.389,.456,.038,coping)

def panel(length,h,metal):
    for z in (.11,h-.152,h-.073):box(length/2,0,z,length+.016,.035,.032,metal)
    n=max(3,round(length/.119))
    for j in range(n+1):
        x=j*length/n
        box(x,0,h*.5,.03 if j%6==0 else .017,.023,h-.031,metal)
        if j%2==0:cyl(x,0,h+.03,.039,.103,metal,6,.003)
        else:sphere(x,0,h+.005,.019,.021,.029,metal,7,4)
    beam((.011,0,.13),(length-.014,0,h-.177),.012,metal,6)
    for z in (.24,h-.264):cyl(.003,0,z,.033,.088,strap,9)

def flight(c,j,data,r):
    i,k,turn,a,b,depth,z,s=data
    g=pavement(c,s)
    u=bank(s)
    rise=z-g-.018
    n=max(2,ceil(rise/.176))
    start=6.681
    run=min(depth-start-.866,.348*n)
    step=run/n;w=1.716
    shade=vintage[(j+2)%7] if j not in (0,3,4,5,9,10) else iron
    setgroup(TOWN,'Woodland steps / '+str(i)+' / '+str(j))
    with section(c,s,start):
        for ix in range(n):
            H=z-.018-rise*(n-ix-1)/n
            y=(ix+.5)*step
            low=min(g-.112+ix*.096,H-.37)
            box(0,y,(H+low)*.5-.052,w,step+.005,H-low-.092,jointer)
            # Recessed bedding underneath narrow open tread joints.
            box(0,y-.013,H-.055,w-.014,step+.011,.099,joint)
            seam=r.uniform(-.376,.376)
            parts=[(-w/2,seam),(seam,w/2)]if ix%3!=1 else [(-w/2,w/2)]
            for x,X in parts:
                box((x+X)*.5,y-.014,H-.05,X-x-.005,step+.014,.099,r.choice(courses))
                box((x+X)*.5,y-.5*step-.023,H-.028,X-x-.01,.016,.027,r.choice(lime))
        tail=depth-start-run+.129
        box(0,run+tail*.5,z-.617,w+.24,tail,1.021,crust)
        cols=ceil(tail/.562)
        for k in range(cols):
            for t in (-.5,.5):
                box(t*(w+.23)*.5,run+(k+.5)*tail/cols,z-.066,w*.5+.111,tail/cols-.006,.091,r.choice(courses))
        for h in (-1,1):
            x=h*(w*.5+.107)
            gateleg(x,g,max(1.267,u+.056),shade,r)
            # Solid cheeks follow each stair. Sections are high enough to
            # hide the vertical transitions in the terrain mesh.
            with frame(x,-.075,0,pi/2):
                H=max(.643,u+.041)
                slope(0,run+.074,-.126,.126,g-.228,g-.128,g+H,z+.256,r.choice(rubble))
                slope(run+.044,run+tail+.097,-.126,.126,g-.109,g-.083,z+.256,z+.256,r.choice(rubble))
                for k in range(n):
                    L=run/n
                    A=g+H+(z+.256-g-H)*k/n;B=g+H+(z+.256-g-H)*(k+1)/n
                    slope(.075+k*L,.07+(k+1)*L,-.158,.158,A-.02,B-.02,A+.083,B+.083,r.choice(lime))
            if u<1.34 or j%3==0:
                hh=max(1.093,u+.155)
                for y in np.linspace(.342,run+.014,4):
                    top=g+hh+(z+.877-g-hh)*y/run
                    cyl(x,y,top-.417,.023,.864,shade,8)
                beam((x,.133,g+hh),(x,run+.061,z+.902),.031,shade,8)
                beam((x,run+.061,z+.902),(x,run+tail,z+.902),.031,shade,8)
            # Gates left open against the cheek walls, on the garden side.
            if j not in (1,8,13):
                with frame(.692*h,.169,g+.442,pi*.5+h*r.uniform(.019,.084)):
                    panel(.635,.843,shade)
    return n


def planting(c,r):
    pool={}
    for j,(i,k,turn,a,b,depth,floor,s) in enumerate(HOUSES):
        lo,hi=(s+1.414,b-.407) if turn else (a+.424,s-1.381)
        if hi-lo<.51:continue
        if j in (0,2,3,4,9,10,13):
            setgroup(TOWN,'Woodland / clipped hedging')
            ya=r.uniform(7.106,7.693)
            hedge_piece(at(c,lo,ya),at(c,hi,ya),.694,r.uniform(.56,.92),r)
        for k in range(r.randrange(2,7)):
            x=r.uniform(lo,hi);y=r.uniform(7.421,depth-1.54)
            w=r.uniform(.437,1.257)
            z=r.uniform(.609,1.371) if j!=2 or k else 1.914
            point=at(c,x,y);key=r.randrange(7)
            instance(pool,key,'Woodland Road / box, privet and dog rose',
                     point,(w,w*.937,z),r.uniform(0,tau),lambda:plant(key,r))

def traffic_refuge(c):
    setgroup(TOWN,'Woodland / keep left & bollards')
    a=315.248;b=320.587
    t=(a+b)/2
    # Road pitches down and turns under the footway. Each precast unit
    # is seated independently and the centre is dropped for crossing.
    def patch(s,d):
        x,y,h=c.world((s,d))
        return x,y,support(x,y)
    def arc(s,k):return [(s+k*.63*cos(phi),.627*sin(phi))for phi in np.linspace(-pi*.5,pi*.5,12)]
    path=arc(b,1)+[(s,.627)for s in np.linspace(b,a,19)[1:-1]]+arc(a,-1)[::-1]+[(s,-.627) for s in np.linspace(a,b,19)[1:-1]]
    pts=[]
    for s,d in path:
        x,y,z=patch(s,d)
        H=z+(.023 if abs(s-t)<.73 else .123)
        pts.append((x,y,H))
    for l,((s,d),(u,v)) in enumerate(zip(path,path[1:]+path[:1])):
        P,Q=pts[l],pts[(l+1)%len(path)]
        x,y,z=patch(min(b,max(a,s)),0);X,Y,Z=patch(min(b,max(a,u)),0)
        A=(x,y,z+(.023 if abs(s-t)<.73 else .124));B=(X,Y,Z+(.023 if abs(u-t)<.73 else .124))
        face([P,Q,B] if dist(A,B)<.001 else [P,Q,B,A],tread)
        face([P,(*P[:2],P[2]-.194),(*Q[:2],Q[2]-.194),Q],coping)
        along((P[0],P[1],P[2]-.049),(Q[0],Q[1],Q[2]-.049),.132,.119,rubble[l%4])
    for d0,sgn in ((a,1),(b,-1)):
        x,y,z=patch(d0,0)
        with frame(x,y,z+.12,c.yaw(d0)+(-pi*.5 if sgn==1 else pi*.5)):
            box(0,0,.066,.416,.356,.139,iron)
            box(0,0,.426,.287,.246,.759,white)
            box(0,-.129,.437,.264,.014,.413,brass)
            blueplate=m('Woodland / mandatory','174D85','paint')
            beam((0,-.157,.824),(0,.181,.824),.249,white,24)
            beam((0,-.174,.824),(0,-.156,.824),.219,blueplate,24)
            strand([(.091,-.189,.919),(-.106,-.189,.725),(.016,-.189,.731)],.026,paper)
            beam((-.098,-.189,.726),(-.103,-.189,.846),.024,paper,7)
        if sgn<0:
            x,y,z=patch(b-.643,.142)
            cyl(x,y,z+1.864,.052,3.717,zinc,14)
            angle=c.yaw(b)-pi*.5
            with frame(x,y,z,angle):
                box(0,0,1.992,.594,.086,.451,blue)
                box(0,-.049,1.992,.583,.026,.42,white)
                box(0,-.069,1.991,.557,.015,.398,blue)
                label('City Centre',0,-.082,2.071,.085,paper,0,.511,'Sans')
                beam((-.125,-.086,1.908),(.125,-.086,1.908),.015,paper,7)
                strand([(-.049,-.086,1.967),(-.123,-.086,1.908),(-.049,-.086,1.849)],.015,paper)
                box(0,0,2.521,.611,.094,.536,zinc)
                box(0,0,1.544,.676,.096,.673,white)
                beam((0,-.057,1.482),(0,-.081,1.482),.295,blue,28)
                strand([(.134,-.089,1.62),(-.142,-.089,1.352),(-.141,-.089,1.506)],.027,paper)
                beam((-.141,-.089,1.352),(.007,-.089,1.354),.027,paper,8)
            cyl(x,y,z+3.69,.123,.137,zincdark,16,.159)
            sphere(x,y,z+3.899,.194,.194,.194,white,32,21)

def waste_bin(x,y,z,yaw,r):
    with frame(x,y,z,yaw):
        binblack=m('Woodland Road / wheelie bins','2F3437','paint')
        binlid=r.choice([binblack,greens,blue])
        mesh([(x*w,y*d,h)for w,d,h in [(.238,.272,.077),(.288,.337,1.027)]
              for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]],
              [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],binblack)
        for side in (-1,1):
            a=.232*side
            beam((a,.221,.094),(a+.058*side,.221,.094),.098,iron,13)
            beam((a+.036*side,.221,.094),(a+.069*side,.221,.094),.043,binblack,10)
            box(a,.331,1.056,.102,.184,.081,binblack)
            beam((a*.69,-.344,1.109),(a,-.344,1.109),.019,binlid,6)
        box(0,0,1.012,.599,.701,.062,binblack)
        box(0,-.021,1.073,.588,.674,.069,binlid)
        box(0,0,1.119,.44,.485,.047,binlid)
        box(0,-.339,.763,.148,.012,.163,signWhite)
        bar(0,-.347,.802,.117,.013,.058,tagRed)

def build():
    from north_furniture import bus_stop,streetlife
    c=route('Woodland Road');r=Random(92160)
    setgroup(TOWN,'Woodland Road / wet rubble garden walls')
    for a,b in [(161.72,182.6),(215.29,241.156),(241.153,313.281)]:
        start=a
        for s in [row[-1]for row in HOUSES if a<row[-1]<b]:
            if s-1.027>start+.11:wall(c,start,s-1.027,r)
            start=s+1.027
        if b-start>.11:wall(c,start,b,r)
    steps=sum(flight(c,j,row,r) for j,row in enumerate(HOUSES))
    planting(c,r)
    setgroup(TOWN,'Woodland Road / Cantocks Close stop & boards')
    streetlife._init()
    with section(c,236.92,4.937,at(c,236.92,4.937)[2]):bus_stop('','Cantocks Close')
    violet=m('Woodland / engineering wayfinding','54275E','paint')
    for j,s in enumerate((245.393,282.43)):
        with section(c,s,7.212,pavement(c,s)):
            cyl(0,0,3.219,.049,3.19,zinc,8)
            box(0,-.089,3.979,1.02,.061,1.796,signWhite)
            bar(0,-.127,4.746,1.009,.028,.249,violet)
            label('University of Bristol',0,-.143,4.745,.092,paper,0,.918,'Sans')
            label('81-83' if j==0 else '93-95',-.041,-.13,4.391,.322,iron,0,.932,'Sans')
            label('Woodland Road',0,-.132,4.083,.101,iron,0,.947,'Sans')
            label('Faculty of Engineering',0,-.133,3.941,.071,iron,0,.922,'Sans')
            bar(-.328,-.127,3.304,.144,.022,.149,tagRed)
            label('BRISTOL',-.107,-.137,3.306,.079,iron,0,.249,'Sans')
    for s in (264.58,266.18,266.912,267.763,278.185,281.529,283.121,289.169,289.913,291.037,293.613):
        waste_bin(*at(c,s,5.969),c.yaw(s)+r.uniform(-.243,.235),r)
    traffic_refuge(c)
    import cantocks
    cantocks.build()
    print('Woodland entrance steps',steps,'stairs',len(HOUSES),flush=True)
