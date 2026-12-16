"""St George's public forecourt. Modelled off the same rise and landings
as george_grade. The stone steps stay solid behind individually cut noses.
"""
from george_fabric import *
from george_grade import T,RISE,START,FLOOR,WAL,FLIGHTS
from paving_stone import level
import george_lease as lease

ironwork=m('Pennant / forged rail','242B2A','iron.forged')
gleam=m('Lamp / cloudy light','AAABA0','shelter.glass')
raspberry=m('Music / raspberry','952A53','fabric')
cyan=m('Music / jade','31867D','fabric')
gilt=m('Music / decal','D6C37D','paint')
blackened=m('Railings / old enamel','232523','iron')
lane=colours('Gate / rubble','7B756A 726C64 756C65 786E5B 847971 70675E','stone.rubble')

def local(v):return frame(*gg.pos(T,v),0,gg.theta+pi)
def lamp(h=4.324):
    for r,q,b,a in ((.166,.162,-.19,.333),(.169,.188,.136,.082),(.188,.161,.218,.094),
                    (.161,.122,.312,.072),(.122,.096,.384,.714),(.118,.098,1.098,.095),
                    (.102,.069,1.193,.055),(.065,.046,1.248,h-1.408),(.098,.062,h-.16,.16)):
        cyl(0,0,b+a/2,r,a,ironwork,14,q)
    for z in (.122,.307,1.03,1.067,1.156,1.273,h-.261,h-.136):
        cyl(0,0,z,.171 if z<.412 else .125 if z<1.17 else .081,.025,blackened,14)
    with frame(0,0,h):
        for s in (-1,1):
            for t in (-1,1):
                beam((s*.122,t*.122,.039),(s*.24,t*.24,.533),.017,ironwork,6)
        box(0,0,.022,.277,.277,.057,ironwork)
        with frame(0,0,0,pi/4):
            cyl(0,0,.29,.155,.484,gleam,4,.316)
            cyl(0,0,.64,.406,.173,blackened,4,.116)
        box(0,0,.544,.574,.574,.067,ironwork)
        cyl(0,0,.733,.134,.044,ironwork)
        cyl(0,0,.784,.091,.056,ironwork,10,.066)
        sphere(0,0,.869,.051,.056,.081,ironwork,9,5)

def tread_ring(x,X,y,Y,z,stone,r):
    h=r.uniform(.006,.013);w=X-x
    p=[x,x+w*.24,x+w*.54,x+w*.83,X]
    if r.random()<.19:
        u=x+r.uniform(.1,.88)*w
        p=sorted(p+[u-.043,u,u+.028])
    outline=[];faces=[]
    for j,q in enumerate(p):
        g=r.uniform(-.002,.002)
        if len(p)>5 and (q==u):g+=r.uniform(.014,.061)
        # Worn area is concentrated near the central through-route.
        wear=.0009+.0073*exp(-((abs(q)-.934)/.791)**2)
        k=len(outline)
        outline.extend([(q,y+.067,z-.203),(q,y+.042+g,z-.083),(q,y+.004+g,z-.068),
                        (q,y+g,z-wear-h),(q,y+.014+g,z-wear),(q,Y+.016,z),(q,Y+.016,z-.203)])
        if j:
            faces.extend((k+i-7,k+i,k+(i+1)%7,k+(i+1)%7-7) for i in range(7))
    faces.append(tuple(range(7)))
    faces.append(tuple(reversed(range(k,k+7))))
    mesh(outline,faces,stone)
def flights():
    r=Random(141375)
    setgroup(VENUE,'Grand stair  /  Pennant treads and landings')
    with local(0.):
        end=7.923
        for i,(a,b,j,n) in enumerate(FLIGHTS):
            h=START+j*RISE
            width=(8.914,8.627,10.309)[i]
            for k in range(n):
                v=a+(b-a)*k/n
                y=a+(b-a)*(k+1)/n
                H=h+(1+k)*RISE
                box(0,(v+y)*.5+.033,H-.341,width-.014,y-v+.013,.659,scoria)
                stones=r.randint(6,8);dz=r.uniform(.132,.726)
                seams=[-width/2]+[-width/2+width*(s+dz)/stones for s in range(stones)]+[width/2]
                for x,X in zip(seams,seams[1:]):tread_ring(x+.003,X-.003,v,y,H,r.choice(cut),r)
            for x,X in zip(np.linspace(-width/2,width/2,10),np.linspace(-width/2,width/2,10)[1:]):
                mid=(a+end)*.5
                box((x+X)*.5,mid,h-.162,X-x-.006,a-end+.019,.322,r.choice(cut))
            for sign in [-1,1]:
                x=sign*(width/2+.251)
                for j0 in range(max(2,round((b-a)/.792))):
                    m0=max(2,round((b-a)/.792))
                    A=a+(b-a)*j0/m0;B=a+(b-a)*(j0+1)/m0
                    z=h+n*RISE*j0/m0;Z=h+n*RISE*(j0+1)/m0
                    slope((x,A,z+.265),(x,B,Z+.265),.592,.189,r.choice(cut),.006)
                    box(x,(A+B)/2,z-1.417,.458,(B-A)+.011,3.434,r.choice(lane))
                for v,H in [(a,h),(b,h+n*RISE)]:
                    box(x,v,H-.427,.608,.574,1.569,r.choice(lane))
                    box(x,v,H+.393,.706,.679,.136,cut[1])
                if i==1:
                    with frame(x,b,h+n*RISE+.423):lamp(2.465)
            if i==1:
                # Slim central handrail. Curled, seated end terminals.
                for m0 in range(5):
                    t=m0/4;z=h+n*RISE*t
                    y=a+t*(b-a)
                    beam((0,y,z-.032),(0,y,z+1.084),.021,ironwork)
                    cyl(0,y,z+.165,.04,.069,oldiron,7)
                beam((0,a,h+1.07),(0,b,h+1.07+n*RISE),.031,ironwork)
                for y,H,s in ((a,h+1.07,-1),(b,h+1.07+n*RISE,1)):
                    p=(0,y,H)
                    for u in np.linspace(0.,pi*.85,8)[1:]:
                        q=(0,y+s*.113*sin(u),H-.112*(1-cos(u)))
                        beam(p,q,.031,ironwork);p=q
            end=b
        # The first tread of the porch is in the road frame, with the
        # base of each column bearing on top of it.
        box(0,27.366,FLOOR-.094,11.218,.131,.182,cut[3])


def gateway():
    setgroup(VENUE,'Gates  /  black iron, notices and lanterns')
    with local(0):
        y=10.209;H=START+4*RISE
        for s in (-1,1):
            x=s*4.645
            box(x,9.161,H-.486,.723,2.341,1.749,lane[2])
            box(x,9.123,H+.386,.879,2.453,.147,coping)
            box(x,y,H+.882,.656,.721,2.537,greygold2)
            for h,w,d,m0 in [(.123,.833,.308,scoria),(.347,.75,.128,coping),
                (2.157,.728,.113,archstone2),(2.277,.811,.126,coping),(2.393,.91,.102,scoria)]:
                box(x,y,H+h,w,w,d,m0)
            with frame(x,y,H+2.443):
                cyl(0,0,.17,.142,.309,ironwork,10,.076)
                with frame(0,0,-1.743):
                    # The main post lives inside the square gate pier.
                    lamp(2.121)
            box(x,y-.39,H+.991,.598,.027,1.643,raspberry)
            with frame(x,y-.41,H+.945):
                face([(-.299,0,.297),(.296,0,-.144),(.296,0,.856),(-.299,0,.856)],cyan)
                label('St George’s',0,-.018,.628,.082,paper,0,.526,'Roman')
                label('BRISTOL',0,-.018,.493,.058,paper,0,.462)
                label('M U S I C',0,-.018,-.429,.06,paper,0,.424)
            # Three clear passages through the closed and open leaves.
            for x1,x2 in ((3.21,4.37),(1.072,2.208)):
                a,b=sorted([s*x1,s*x2])
                fence((a,y,H+.073),(b,y,H+.073),1.717,.091,ironwork,head=0)
                for x0 in [a,b]:
                    box(x0,y,H+.895,.094,.105,1.774,ironwork)
                    sphere(x0,y,H+1.812,.063,.063,.083,ironwork,8,5)
                for m0 in [.115,.404,1.492,1.711]:
                    box((a+b)*.5,y,H+m0,b-a,.062,.043,ironwork)
                if x1<2:
                    box((a+b)*.5,y-.087,H+1.243,.418,.017,.536,cream)
                    box((a+b)*.5,y-.103,H+1.25,.353,.014,.447,raspberry)
                    for j in range(5):
                        box((a+b)*.5,y-.116,H+1.35-j*.041,.248-.021*(j%2),.007,.009,cream)
                    fence((s*x1,y,H+.078),(s*(x1+.044),y+1.106,H+.078),1.68,.108,ironwork,0)
            box(x,y+.076,H-1.379,.693,.622,1.563,lane[0])
greygold2=m('Concert / pier','8A7E6E','stone.soiled')
archstone2=m('Concert / water table','91887B','stone.coping')
cream=m('Concert / cream','CFC5AD','paint')

def wall(r):
    import north_gardens as green
    setgroup(VENUE,'Boundary  /  retaining wall and ivy')
    with local(0):
        for s,end in [(-1,24.62),(1,31.144)]:
            q=round((end-4.656)/2.987)
            for j in range(q):
                a=4.656+(end-4.656)*j/q;b=4.656+(end-4.656)*(j+1)/q
                x=s*(a+b)*.5;l=b-a
                z=gg.grade(T-x)
                Z=z+1.879
                if j==0:Z=max(START+1.457,Z)
                box(x,8.43,z-.64,l+.011,.677,2*(Z-z+.64),r.choice(lane))
                n=max(2,round(l/1.023))
                for k in range(n):
                    u=s*(a+(k+.5)*l/n)
                    box(u,8.36,Z+.06,l/n-.006,.807,.13,r.choice(cut))
                fence((s*a,8.342,Z+.114),(s*b,8.342,Z+.114),1.408,.155,wet=1)
                # A few tendrils spill over the sheltered side.
                for k in range(r.randint(2,7)):
                    u=x+l*r.uniform(-.5,.5)
                    e=r.uniform(.137,.724)
                    for t in np.arange(.0,1.,.183):
                        q0=sin(5.88*t+u)
                        green.branch(u+.078*q0,7.965+.123*(1-t),Z+.293-e*t,r,green.leaves[:6],.78+.58*r.random())
                if j in (0,1,3,q-1):
                    X=s*b
                    box(X,8.37,Z+.22,.42,.674,2.213,r.choice(lane))
                    box(X,8.352,Z+1.362,.518,.779,.119,coping)
        for s in (-1,1):
            box(s*4.723,9.524,START-.197,.69,2.759,1.117,lane[2])
        # Break the outer retaining walls at the height transitions.
        for s in (-1,1):
            for j in range(18):
                x=5.29*s;a=9.074+1.098*j
                t=T-x
                z=gg.run(t,a)+.088;Z=gg.run(t,a+1.098)+.088
                if j>=9:x=5.708*s
                box(x,a+.549,(z+Z)*.5-1.129,.675,1.099,2.47,r.choice(lane))
                slope((x,a,z+.197),(x,a+1.098,Z+.197),.706,.137,r.choice(cut),.005)
def planting():
    import north_gardens as green
    from paving_stone import ground_bvh
    surface=ground_bvh(('grass','concrete','paving'))
    pool={};r=Random(71774)
    # Locate the roots in the actual triangulated ground after the flight.
    coords=[]
    for s in (-1,1):
        for i in range(132):
            t=T+s*r.uniform(6.12,24.109 if s>0 else 29.822)
            u=r.random()
            if u<.517:v=r.uniform(8.751,11.825)
            elif u<.841:v=r.uniform(10.362,28.253);t=T+s*r.uniform(6.421,9.714)
            else:v=r.uniform(14.701,25.784)
            if s<0 and t<65.5 and v>16.027 and abs(v-(t*.526-12.))<1.613:continue
            coords.append((t,v))
    for i,(t,v) in enumerate(coords):
        x,y=gg.pos(t,v)
        p=surface.ray_cast(Vector((x,y,75.)),Vector((0,0,-1)),70.)[0]
        if p is None:continue
        k=r.randrange(12)
        size=r.uniform(.711,1.53)
        green.instance(pool,k,'Concert / azalea %02d'%k,(x,y,p.z),(size,size*r.uniform(.72,1.21),size*r.uniform(.786,1.221)),r.random()*tau,lambda:green.plant(k%7,r))

def build():
    r=Random(44173)
    flights()
    gateway()
    wall(r)
    planting()
