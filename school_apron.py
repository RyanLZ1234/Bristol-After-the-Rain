"""University Road between the gallery and the Geography stand.
Service covers, gutter weathering and older bitumen marks follow the varying
road surface and stop at the kerb. All lengths in m, station positive uphill.
"""
from north_fabric import *
from north_course import route
from north_street import TOWN,along,road_z,floor_z
from road_skin import Joined
from tank_verge import tuft

road='University Road'
smoke=m('Campus service / coal tar','383637','asphalt')
shades=colours('Campus service / patching','504B4A 454143 585454 4F4D4C 514B48 444342','asphalt')
tar=m('Campus service / seam','353231','rubber')
gully=m('Campus service / oxide','52473D','rust')
rim=m('Campus service / cast iron','423F3B','iron')
alloy=m('Campus service / abraded iron','786F61','metal')
zplate=m('Campus service / zinc hatch','797E7A','metal')
holes=m('Campus service / recess','262421','rubber')
wetgrit=colours('Campus service / grit','453B30 5F5442 594B3D 6F6552 6F6044 4B453D 685745','stone.soiled')
elm=colours('Campus service / leaves','51592F 495C33 3D592C 707739 899549 566333 495B30','leaf')
leaf=colours('Campus service / spent leaf','806840 776038 674E2F 665029 977440 7E7332','leaf')
def path(s,d,z=.0):
    x,y,_=route(road).world((s,d))
    h=road_z(x,y)
    return x,y,(h if h!=None else floor_z(x,y))+z
def course_piece(pts,ma,h):
    # The right-hand vector in plan has negative orientation.
    v=[path(s,d,h) for s,d in pts]
    face(v[::-1],ma)
def walkplate(u,v,w,t,offset,ma):
    # Small faces follow the transverse fall of the street. Add the
    # inner layer one mm above the operator's seating groove.
    n=max(1,round(w/.137));k=max(1,round(t/.123))
    for i in range(n):
        for j in range(k):
            s=u+w*(i/n-.5);d=v+t*(j/k-.5)
            course_piece([(s,d),(s+w/n,d),(s+w/n,d+t/k),(s,d+t/k)],ma,offset)
def lid(s,d,w,t,r,style):
    walkplate(s,d,w+.137,t+.113,.00197,r.choice(shades[:2]))
    walkplate(s,d,w+.061,t+.063,.0033,gully)
    walkplate(s,d,w+.022,t+.024,.0042,rim)
    walkplate(s,d,w-.001,t-.001,.0052,holes)
    def rib(x,y,x1,y1,h=.0091,a=.014,mt=rim):
        along(path(s+x,d+y,h),path(s+x1,d+y1,h),a,.0047,mt)
    def fastener(x,y):
        with frame(*path(s+x,d+y,.009)):
            cyl(0,0,0,.018,.0049,holes,9)
            cyl(0,0,.002,.009,.005,alloy,6)
    if style=='storm':
        n=round(w/.056)
        for x in np.linspace(-w*.5+.026,w*.5-.026,n):
            rib(x,-t*.5,x,t*.5,.0074,.028,r.choice([rim,gully,rim]))
        for y in [-.5,0,.5]:rib(-w*.5,t*y,w*.5,t*y,.0076,.023,rim)
    else:
        n=2 if style=='pair' else 1
        for i in range(n):
            dx=w*((i+.5)/n-.5);b=w/n-.022
            walkplate(s+dx,d,b,t-.023,.0065,rim if style=='pair' else zplate)
            for side in (-1,1):
                x=dx+side*(b/2-.052)
                walkplate(s+x,d,.039,.073,.0079,holes)
                for sign in (-1,1):
                    fastener(dx+side*(b*.5-.026),sign*(t*.5-.038))
            for j,x in enumerate(np.arange(dx-b*.5+.054,dx+b*.5-.027,.049)):
                for y in np.arange(-t*.5+.056,t*.5-.034,.051):
                    if abs(y)<.064 and abs(dx-x)>b*.5-.096:continue
                    a=.008 if i%2==j%2 else -.008
                    rib(x-a,y-.011,x+a,y+.011,.0085,.006,alloy)
def renewal(a,b,X,Y,r,patch,colour):
    rows=max(3,round((b-a)*6.3))
    def wobble(d):return d+r.uniform(-.009,.013)
    pair=[(a+.033,X+.019),(a,Y-.022)]
    tail=[pair];tr=route(road).world
    for i in range(rows):
        s=a+(b-a)*(i+1)/rows
        new=[(s,wobble(X)),(s,wobble(Y))]
        if i==rows-1:new[0]=(s-.038,X+.029)
        patch.patch(pair+new[::-1],colour,.00068,tr)
        tail.append(new)
        pair=new
    for edge in (0,1):
        pts=[p[edge] for p in tail];start=r.randrange(3)
        patch.stroke(pts[start:],r.uniform(.005,.026),tar,.00103,tr)
        if b-a>1.6:
            p=pts[int(.5*rows)];trace=[p]
            for k in range(13):
                p=(p[0]+r.uniform(.013,.094),p[1]+r.uniform(-.02,.033)*(1 if edge else -1))
                trace.append(p)
            patch.stroke(trace,.0067,tar,.00104,tr)
def repair(r):
    c=route(road)
    patch=Joined('South Block / bitumen repairs')
    patch.group=TOWN
    for i,(a,b,X,Y) in enumerate(((72.08,73.345,-.956,.018),(76.274,77.986,1.471,2.72),
            (84.653,85.893,2.447,3.995),(90.622,93.001,3.254,3.935),
            (95.75,99.684,2.879,3.414),(99.671,100.395,2.918,3.799),
            (100.204,105.923,.221,.601),(99.468,106.17,.818,1.411),(104.67,115.073,1.586,1.821))):
        renewal(a,b,X,Y,r,patch,shades[[3,2,3,4,1,1,0,3,2][i]])
    # Fine interrupted water line below the raised granite. Stop ahead
    # of the road-width junction and break it at the forecourt.
    for a,b in ((59.536,65.497),(65.514,69.403),(69.531,76.284),(80.184,83.32),
                (83.41,89.137),(89.201,95.14),(95.23,102.705),(104.991,109.517),(110.271,113.486)):
        p=None
        for s in np.arange(a,b,.119):
            d=c.at(s)[5]
            step=.132+sin(s*7.136)*.016+.057*sin(s*2.46)
            q=[(s,d-step-r.random()*.04),(s,d-.018)]
            if p:patch.patch(p+q[::-1],smoke,.00094,c.world)
            p=q
    patch.commit()

# Metal plates and the coloured seams share the same setting-out points.
PLATES=((77.061,2.239,1.19,.713,'pair'),(97.241,5.032,.481,.372,'zinc'),
        (86.249,3.806,.573,.314,'storm'))
def fallen(x,y,z,r,scale):
    a=r.random()*tau; L=r.uniform(.036,.084)*scale
    f=r.uniform(.21,.37); h=r.uniform(.004,.016)*scale
    with frame(x,y,z+.0024,a):
        v=[(-.52*L,0.,.001),(-.24*L,-L*f,.003),(.12*L,-.86*L*f,h*.53),
           (.51*L,.01,h),(.163*L,.82*f*L,.003),(-.231*L,L*f,.004),(0.,0.,.0012)]
        mesh(v,[(0,1,6),(1,2,6),(2,3,6),(3,4,6),(4,5,6),(5,0,6)],r.choice(leaf))
        beam((-.71*L,0,.002),(-.38*L,0,.0022),.0009,wetgrit[4],4)
def sprout(x,y,z,r,w):
    # Fold both sides of a rosette about the blade. Small blades between
    # stems retain a different silhouette from the taller grass in a seam.
    n=r.randint(5,10)
    for j in range(n):
        a=j*tau/n+r.uniform(-.34,.35)
        size=r.uniform(.04,.098)*w
        run=size*r.uniform(.57,1.)
        top=r.uniform(.22,.95)*size
        with frame(x,y,z-.004,a):
            m0=r.choice(elm)
            e=run*r.uniform(.1,.24)
            pts=[(.0,.0,-.003),(.34*run,0,.65*top),(.71*run,0,top),
                 (run,r.uniform(-.12,.12)*run,top*.785),(.23*run,e,.674*top),
                 (.65*run,.797*e,top+e*.273),(.287*run,-e,.722*top),(.71*run,-e,top+.23*e)]
            mesh(pts,[(0,1,4),(0,6,1),(1,2,5,4),(6,7,2,1),(2,3,5),(2,7,3)],m0)
def seam(s,d,w,twist,r,amount=1.):
    x,y,z=path(s,d)
    for _ in range(round(15*w*amount)+1):
        a=r.uniform(-.5,.5)*w
        b=d+r.uniform(-.012,.012)
        u,v,h=path(s+a,b+twist*a)
        if abs(z-h)>.11:continue
        sz=.004+r.random()**2*.012
        sphere(u,v,h+.002,sz,sz*.64,sz*.391,r.choice(wetgrit),6,4)
        if r.random()<.18:fallen(u,v,h,r,r.uniform(.64,1.07))
def gutter(r):
    c=route(road)
    setgroup(TOWN,'South Block / granite toe')
    # Use the measured edge, not the route width, by the sector change.
    for a,b in ((59.58,76.075),(80.75,85.823),(86.741,99.978),(100.212,113.49)):
        for _ in range(round(14*(b-a))):
            s=r.uniform(a,b);w=c.at(s)[5]
            d=w-.038-.213*r.random()**3
            x,y,z=path(s,d)
            if road_z(x,y)==None:continue
            q=.6*cos(3.89*s)+.27*sin(12.*s+.7)+.44*sin(9.4*s)
            if q>.47 or r.random()<.095:
                rad=r.uniform(.002,.013)
                sphere(x,y,z+.0011,rad*1.72,rad,rad*.51,r.choice(wetgrit),6,4)
            if q>.714 and r.random()<.27:fallen(x,y,z,r,.94)
    for centre,span,size in [(62.086,.267,.7),(66.856,.153,.88),(72.413,.684,.963),
                             (73.28,.147,.7),(80.204,.372,.52),(85.941,.103,.55),
                             (87.658,.621,.89),(91.927,1.197,1.32),(92.722,.323,.92),
                             (95.933,.199,.62),(98.788,.33,.77),(99.103,.518,.92),
                             (104.147,.39,.64),(108.548,.316,.73),(111.032,.5,1.219)]:
        for i in range(ceil(span*12)):
            s=centre+r.uniform(-.5,.5)*span
            d=c.at(s)[5]-r.uniform(.021,.052)
            x,y,z=path(s,d)
            scale=size*r.uniform(.55,1.23)
            tuft(x,-y,z,r,scale)
            if r.random()<.55:sprout(x,y,z,r,scale)
    # Slightly trapped soil at the junction of the kerb and the footway.
    for s,w in [(61.155,.656),(72.529,.776),(76.988,1.113),(85.954,.988),
                (92.258,.587),(93.761,.431),(97.852,.528),(98.804,1.131),(102.317,.593),
                (110.44,1.076)]:
        d=c.at(s)[5]+.181
        seam(s,d,w,0,r,1.31)
        for j in range(r.randint(1,4)):
            x,y,z=path(s+r.uniform(-.4,.4)*w,d+.012)
            tuft(x,-y,z,r,.41)
def reinstatement(r):
    from road_skin import footway
    # These seals only sit on existing pavement triangles. Stop the cut
    # before the masonry and the well excavation, even at a grade change.
    q=Joined('South Block / footway seams')
    q.surface=footway()
    q.group=TOWN
    c=route(road)
    patch=m('Campus service / cold trench','4D4846','asphalt')
    dust=m('Campus service / edge tar','494343','asphalt')
    for i,(a,b,d,e) in enumerate([(69.368,69.838,4.383,5.415),(74.158,76.548,4.741,5.02),
                      (82.368,83.69,4.21,5.382),(96.526,98.571,4.63,5.344),
                      (98.479,98.818,4.642,5.505),(108.674,109.018,4.227,5.924)]):
        renewal(a,b,d,e,r,q,patch if i%3 else dust)
    for s,d,e,skew in [(60.86,4.411,5.214,.057),(64.935,4.39,5.512,.026),
                      (76.414,4.4,5.201,.108),(81.426,4.213,5.293,-.118),
                      (87.691,4.224,5.391,.028),(91.373,4.239,5.037,.103),
                      (94.485,4.249,4.87,.086),(98.406,4.222,5.241,-.016),
                      (104.363,4.213,5.541,-.109),(110.129,4.21,5.169,-.023)]:
        pts=[(s+skew*(u-d)+r.uniform(-.006,.006),u) for u in np.linspace(d,e,12)]
        q.stroke(pts,.011,dust,.00082,c.world)
        q.stroke(pts,.0047,tar,.00119,c.world)
        if s in (60.86,94.485,98.406,110.129):
            a,b=pts[4];trace=[(a,b)]
            for i in range(13):
                a+=r.uniform(.011,.061);b+=r.uniform(-.018,.033)
                trace.append((a,b))
            q.stroke(trace,.0049,tar,.00116,c.world)
    q.commit()
def build():
    r=Random(1202652)
    repair(r)
    reinstatement(r)
    setgroup(TOWN,'South Block / inspection plates')
    for s,d,w,h,kind in PLATES:lid(s,d,w,h,r,kind)
    gutter(r)

bedpatch=colours('Campus service / drips','453C38 3B3735 3C3936 504643 463F3B','asphalt')
nettles=colours('Campus service / nettle','556534 637643 727D3D 3C532E 47572A 676E31 6D7838 395336','leaf')
def heel(x,y,w,r,scale):
    # In the local stone frame. Only a few small patches below outlets and
    # re-entrant joints. Leave stretches of sound asphalt between them.
    from triangle_joinery import here
    centre=here(x,y)
    n=round(w/.043)+2
    p=None
    for i in range(n+1):
        a=x+w*(i/n-.5)
        width=scale*(.035+.037*sin(i*.673)+.081*sin(pi*i/n)+r.uniform(-.017,.031))*max(0.,sin(pi*i/n))**.43
        d=y-max(.001,width)
        h=here(a,d)
        q=[(a,d,h+.00118),(a,y+.018,here(a,y+.018)+.00118)]
        if p and abs(h-centre)<.084 and width>.006:
            face([p[0],q[0],q[1]],bedpatch[3])
            face([p[0],q[1],p[1]],bedpatch[3])
        p=q
        if abs(h-centre)>.087:continue
        for j in range(r.randrange(5)):
            u=a+r.uniform(-.014,.014)
            v=y+r.uniform(-.061,.016)
            z=here(u,v)
            s=r.uniform(.003,.013)
            sphere(u,v,z+.00194,s,s*r.uniform(.48,1.2),s*.526,r.choice(wetgrit),6,4)
        if r.random()<.111:fallen(a,d,h,r,.83)
        if r.random()<.136:sprout(a,y-.023,here(a,y-.023),r,r.uniform(.57,1.03)*scale)
def yard():
    # The heads are just visible above the retaining wall, and thin out
    # ahead of the return of the blind lancet. No vegetation in the road.
    r=Random(8311)
    box(11.563,.646,55.361,5.582,.69,1.785,wetgrit[0])
    for x,spread,hi in ((9.11,.261,.682),(9.687,.405,.694),(10.78,.392,.63),
                        (11.266,.251,.684),(12.691,.706,.773),(13.359,.409,.562)):
        for j in range(round(spread*26)):
            a=r.uniform(-.521,.521)*spread
            y=r.uniform(.449,.736)
            z=56.223
            path=[(x+a,y,z)]
            h=r.uniform(.64,1.113)*hi
            bend=r.uniform(-.17,.146)
            for i in range(1,7):
                t=i/6
                p=(x+a+t*bend+t*t*.114,y-.123*t*t,z+h*(1.24*t-.242*t*t))
                beam(path[-1],p,.0043-.00043*i,r.choice(nettles),5)
                path.append(p)
                if i<2:continue
                az=r.uniform(0,tau)
                for k in (-1,1):
                    with frame(*p,az+pi/2*k,r.uniform(-.91,.061)):
                        L=r.uniform(.054,.137);s=L*r.uniform(.176,.34)
                        mesh([(0,0,0),(.45*L,0,.018),(.84*L,0,.012),(L,0,-.009),
                              (.327*L,s,.013),(.721*L,s*.68,.008),(.337*L,-s,.009),(.68*L,-s*.59,.003)],
                             [(0,1,4),(1,2,5,4),(2,3,5),(0,6,1),(6,7,2,1),(2,7,3)],r.choice(nettles))
