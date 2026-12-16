"""No. 10 Unity Street. Old college area railings, stepped cappings,
worn stair, double gate, brick ramp entrance. Front faces are at -Y."""
from kit import *
from harris import block,turn,cut
from terrace import M
from college_masonry import (dressed,brickwork,coping,PITCH,ASHLAR,ASHLAR2,SOFT,CAPS,
                             TREAD,LIP,TRAP,PLASTER,DARK,drip_level)
import school_forge as forge
from random import Random
import unity_grade as grade
import merchant_arch as base

def panel(a,b,z,h,r,side=False,last=False,*,first_end=False,far_end=False):
    start=z-PITCH*7
    depth=.113
    dz=.134
    y=-depth
    block(a,b,y,depth+.016,13.341,start+.0025,DARK)
    brickwork(a,b,y,depth+.016,start,z,r,True,True,True)
    # The front projects a drip beyond the return. Its last plug
    # is at the junction of the two rail centre lines, in solid stone.
    A,B=(0. if first_end else a+(.088 if side else .079)),(b-.113 if far_end else b-.081)
    coping(a-.027 if first_end else a+.025 if side else a,
           b+.024 if far_end else b,y-.024,depth+.043,z,z+dz,r,
           bars=(A,B),end=(first_end,far_end))
    u=z+dz
    forge.grille(0,0,A,B,u,u+1.155,lower=side,board=h,lock=last)
    if side:
        for H,t in [(.052,.016),(.978,.013),(1.099,.013)]:
            box(A/2,0,u+H,A+.013,.023,t,forge.EDGE if H<.1 else forge.COLD)
            box(.026,.001,u+H,.058,.026,t+.004,forge.EDGE)
    if not side and b-a>1.472:
        # A bent rail stay is set into the inside of the retaining wall.
        x=a+(b-a)*r.uniform(.313,.814)
        for j in (-1,1):
            beam((x+j*.133,.084,u+.008),(x,.007,u+.853),.0073,base.BAND)
        box(x,.024,u+.834,.043,.032,.028,base.LEAD)

def areas():
    # Split lines read from the garage and entrance views. The longer
    # areas have steps of one to three courses. Returns butt to the long
    # stone. They are never two overlapping runs meeting at the corner.
    r=Random(36047)
    x=grade.WALL
    for i,(a,b) in enumerate(grade.WELLS):
        parts=[[a,28.157,30.75,32.719,34.973,b],
               [a,41.637,44.831,49.761,51.183,b],
               [a,58.558,60.643,61.584,b]][i]
        levels=[]
        for j,(s,t) in enumerate(zip(parts,parts[1:])):
            v=grade.foot((s+t)*.5,-x)+.162
            levels.append(14.446+round((v-14.446)/PITCH)*PITCH)
        for j,(s,t,z) in enumerate(zip(parts,parts[1:],levels)):
            h={(0,3):.501,(1,1):.79,(1,3):.463,(2,3):.384}.get((i,j))
            base.group('Area '+str(i+1)+'   /   coping and low wall')
            with frame(-x,-t,0,pi/2):
                panel(-.129 if j==len(levels)-1 else .0002,
                      t-s+(.113 if not j else -.0002),z,h,r,last=(i,j)==(1,3),
                      first_end=j==len(levels)-1,far_end=not j)
        for at,j,z in [(a,-1,levels[0]),(b,1,levels[-1])]:
            if i==2 and j>0:continue
            length=(7.822 if a<30 else 8.237)-x
            with frame(-x,-at,0,pi):
                panel(.132,length,z+(.0 if (i,j)!=(2,-1) else .0107),None,r,side=True)
                # Rear face of the short returns. Contact with the
                # window jamb is in the masonry, not in empty space.
                for H in (z+.328,z+1.097):
                    box(length-.06,0,H,.138,.067,.091,base.IRON)
        block(-8.262,-x,-b,-a,13.503,13.612,base.ASH)

def roll(u,y,profile,m):
    """Keep the cut fillets but round the bell, astragal and torus."""
    points=[profile[0]]
    for a,p,c in zip(profile,profile[1:],profile[2:]):
        def near(q):
            f=min(.394,.0093/max(.00001,dist(q,p)))
            return tuple(x+(w-x)*f for x,w in zip(p,q))
        l=near(a);r=near(c)
        for i in range(6):
            t=i/5
            points.append(tuple(x*(1-t)**2+2*v*t*(1-t)+w*t*t for x,v,w in zip(l,p,r)))
    points.append(profile[-1])
    # Isolated losses in the exposed mouldings. Sample each flute in
    # arc length. Keep the bed level where it rests on the plinth.
    rng=Random(round(139083*u+31307*y+2571*points[0][0]))
    n=137;v=[];f=[tuple(reversed(range(n)))];co=[m]
    small=points[-1][0]-points[0][0]<.34
    scars=[]
    for k in range(rng.randrange(4,10) if small else 3):
        z0,R=rng.choice(points[1:-1])
        # Spall along the bed. Only the outer stone shows a deep loss.
        depth=rng.uniform(.0011,.008) if small and abs(u)>1 else rng.uniform(.00077,.0037)
        scars.append((rng.uniform(-pi,.21),z0,R,rng.uniform(.011,.053),
                      rng.uniform(.005,.019),depth))
    if small and points[0][0]<15.:
        # Angular loss from a different moulding on each shaft. The bed
        # is less worn at the back, where the shaft meets the reveal.
        for i in range(rng.randint(2,5)):
            ang=rng.uniform(-2.81,-.524)
            z0,R=rng.choice(points[7:-5])
            scars.append((ang,z0,R,rng.uniform(.016,.052),rng.uniform(.008,.021),
                          rng.uniform(.003,.0128) if abs(u)>.86 else rng.uniform(.002,.0083)))
    phase=rng.random()*tau
    for j,(z,R) in enumerate(points):
        for i in range(n):
            theta=tau*i/n
            wear=0.
            for ang,z0,f0,w,h,depth in scars:
                chord=2*R*sin((theta-ang)/2.)
                u0=(chord/w)**2+((z-z0)/h)**2+((R-f0)/.029)**2
                if u0<1.:
                    wear=max(wear,depth*(1.-u0)**.471*rng.uniform(.74,1.118))
            R0=R-wear+.00047*sin(11*theta+96*z+phase)+.00032*sin(5*theta-31*z)
            v.append((u+R0*cos(theta),y+R0*sin(theta),z))
            if j:
                a=(j-1)*n+i;b=(j-1)*n+(i+1)%n
                f.append((a,b,b+n,a+n))
                co.append(SOFT if wear>.0047 else m)
    f.append(tuple(range(len(v)-n,len(v))));co.append(m)
    mesh(v,f,co)

def post(u,y,b,r,shaft,opening=False):
    # Triplet of small rolls, with separate ashlar, turned collars
    # and cast-shaded coves. Mixed tones are visible on the old gate.
    from merchant_arch import fleuron
    k=(.0747 if opening else .0689)*(1.+.0172*cos(73.1*u+y*28.95))
    roll(u,y,[(b-.072,k*1.54),(b+.027,k*1.57),(b+.043,k*1.362),
         (b+.049,k*1.123),(b+.061,k*1.131),(b+.071,k*1.383),(b+.087,k*1.403),
         (b+.107,k*1.307),(b+.124,k*.998)],SOFT if opening or u<.77 else shaft)
    roll(u,y,[(b+.119,k*1.026),(b+.147,k),(16.659,k*.983),(16.667,k*1.279),
         (16.679,k*1.218),(16.691,k*1.097)],shaft)
    roll(u,y,[(16.684,k*1.019),(16.702,k*1.298),(16.752,k*1.49),(16.78,k*1.579),
              (16.801,k*1.656),(16.816,k*1.622),(16.832,k*1.734),(16.877,k*1.783)],SOFT)
    for k in range(4):
        a=.112+k*.942
        fleuron(u+.098*cos(a),y-.098*sin(a),16.747,.047,base.SAND,5)

def step(a,y,Y,lo,hi,number):
    # A single continuous slab, with an irregular quadrant at its front.
    # Settlement and two main paths of footfall run into the tread and
    # die out before the next riser. Carry the toe down through that joint.
    r=Random(46127+number*197)
    n=ceil(a*2./.0052)
    spalls=[(r.uniform(-a,a),r.uniform(.012,.082),r.uniform(.001,.006),
             r.uniform(.474,1.844),r.uniform(.018,.348)) for _ in range((5,9,3)[number])]
    V=[];F=[]
    spalls.extend([(r.uniform(-a*.79,a*.94),r.uniform(.022,.069),
                    r.uniform(.006,.013),r.uniform(.253,1.639),r.uniform(.049,.291))
                   for _ in range((3,2,1)[number])])
    shift=r.uniform(-.124,.156)
    def worn(x,d):
        hollow=.0098*exp(-((x-.222-shift)/.332)**2)+.0084*exp(-((x+.343-shift)/.287)**2)
        return hi-hollow*exp(-(d/.242)**2)+.00091*sin(9.39*x+36*d+hi)
    for i in range(n+1):
        x=-a+2*a*i/n
        Q=sum(k*exp(-((x-t)/(u if x<t else u*w))**2)*(1.+rough*sin(95.*x+57*t))
              for t,u,k,w,rough in spalls)
        chip=Q*(.948+.076*r.random())
        R=max(.0034,min(.028,.0109+chip*1.45+.0056*cos(6.38*x+number)+.0028*sin(22.9*x+number*4.171)+r.uniform(.0,.00047)))
        e=chip*.697+r.uniform(-.00021,.00023)+.00217*sin(9.563*x+hi)
        Z=worn(x,0.)-.357*chip
        v=.00113*cos(x*81+lo)+.00144*sin(x*29-6.*hi)+r.uniform(-.00052,.00067)
        P=[(y+.0016,lo),(y+.002+v,lo+.023+v*1.758),
           (y+.0007+.37*v,lo+.052+v*3.6),(y+e*.16+.28*v,Z-.061),
           (y+e*.676+.15*v,Z-R-.017)]
        for j in range(8):
            angle=pi*j/14
            P.append((y+e+R*(1.-cos(angle)),Z-R*(1.-sin(angle))-.018*chip*cos(angle)))
        for d in (.059,.088,.131,.185,.229,.29,.322,Y-y):
            P.append((y+d,worn(x,d)))
        P.append((Y,lo))
        N=len(P)
        if i:
            for j in range(N):
                k=len(V)-N+j;l=len(V)-N+(j+1)%N
                F.append((k,k+N,l+N,l))
        V.extend((x,u,v) for u,v in P)
    F.extend([tuple(range(N)),tuple(range(len(V)-1,len(V)-N-1,-1))])
    mesh(V,F,LIP if not number else TREAD)
    from seam_growth import palette,pebble
    *_,soil,grit,moss=palette()
    # A few swept deposits rest on the tread at the next riser and
    # curl around the first projecting ashlar of each jamb.
    for j in [-1,1]:
        U=(-1.052,-.897,-.746)[number]
        front=(-1.841,-1.664,-1.478)[number]
        for k in range(r.randint(62,146)):
            if k%3 and number<2:
                w=abs(r.gauss(.016,.028))
                x=j*(-U-.125-w);v=y+.312-abs(r.gauss(.0007,.0083))
                if number==1 and v>-1.473 and abs(x)>.616:x-=j*.159
            else:
                v=front-abs(r.gauss(.0021,.0145));x=j*(-U+r.uniform(-.142,.134))
                if abs(x)>a-.018 or v<y+.033:continue
            size=r.uniform(.00121,.00551)*(1.689 if k%39==0 else 1.)
            h=worn(x,v-y)
            pebble(r,(x,v,h-.00089),size,size*r.uniform(.411,.847),
                   r.choice(grit if r.random()<.37 else soil if k%9 else moss),
                   r.uniform(.379,.967),r.random()*pi)

def porch(sill):
    r=Random(261445)
    # In the street photograph the brick foot is above pavement. The
    # worn limestone plinth sits between two unequal red brick sections.
    for j in (-1,1):
        l=1.133;h=1.855
        a,b=sorted([j*l,j*h])
        y=-1.932
        z=14.446
        brickwork(a,b,y,.061,z-PITCH*10,z,r,False,True,True)
        block(a+.022,b-.018,y+.023,.017,z-.003,14.834,PLASTER)
        for A,B,q,Q,d,k,m in [(z+.003,14.641,.023,.021,.017,.033,SOFT),
                (14.647,14.868,.007,.008,.009,.028,ASHLAR2),
                (16.431,16.696,.002,.009,.007,.0,ASHLAR),
                (17.128,17.247,.019,.054,.009,.027,SOFT)]:
            dressed(a-q,b+q,y-Q,.056,A,B,m,r,d,k,.756)
        brickwork(a+.011,b-.011,y+.026,.068,14.868,16.43,r,False,True,True,True,False)
        brickwork(a+.009,b-.012,y+.023,.054,16.697,17.129,r,False,True,True)
        box(j*1.543,-1.121,17.363,.569,1.555,.235,base.RED)
        cut([(1.203*j,17.226),(1.877*j,17.226),(1.649*j,17.876)],-1.955,-.364,base.SAND)
        # Recessed, stepped reveals and the square block carrying each shaft.
        for k,(u,v,m) in enumerate([(1.052,-1.689,ASHLAR2),(.897,-1.512,SOFT),(.746,-1.326,ASHLAR)]):
            x=j*u
            block(*sorted([j*(u-.038),j*1.195]),v+.038,.131,sill-.331,16.922,SOFT)
            for H,Z,w,d in [(14.08,14.575,.128,.152),(14.58,14.743,.119,.121)]:
                dressed(x-w,x+w,v-d,v+.45,H,Z,SOFT,r,.007,.011,.716)
            block(x-.116,x+.116,v-.116,v+.417,14.566,14.593,PLASTER)
            post(x,v,14.741,r,m,k==0)
        if j==1:forge.plate(j*1.493,y+.011,15.909)
    # Surround the left jamb with a short, rounded projecting brick post.
    x=-1.502
    brickwork(x-.292,x+.292,-2.562,-1.932,13.878,14.474,r,False,True,True)
    coping(x-.308,x+.308,-2.581,-1.934,14.472,14.611,r)
    forge.grille(x,-2.448,-.198,.21,14.61,15.676,lower=True)
    for u in (x-.198,x+.21):
        with frame(u,-2.441,0,pi/2):
            forge.grille(0,0,.038,.556,14.611,15.674,lower=True)
    # Worn steps. The long slabs are hollowed towards the centre.
    front=-1.943
    for i in range(3):
        hi=sill-(2-i)*.141
        lo=hi-(.326 if i==0 else .154)
        d=front+i*.312
        a=(1.184,1.166,1.127)[i]
        block(-a+.013,a-.013,d+.019,.215,13.41,lo+.034,TRAP)
        step(a,d,(-.92 if i<2 else .193),lo,hi,i)
    block(-.847,.847,.103,.219,sill,16.989,base.BLACK)
    forge.entrance(.708,-1.138,sill,16.747)

def drive(x):
    # Galvanised shutter below a weathered reveal and drip lip. The real
    # dark hood at the top is a fifth of the door's visible height.
    r=Random(142111)
    with frame(x,0,0):
        rail=M('202121','iron')
        link=M('333533','iron')
        soot=M('2F302E','iron')
        h=17.113
        block(-1.387,1.387,.293,.444,14.303,17.721,rail)
        for j in (-1,1):
            u=j*1.474
            for i in range(5):
                z=14.28+i*.677
                d=.111+(.042 if i%2 else .0)
                dressed(u-d,u+d,-.091,.522,z+.002,z+.674,ASHLAR2 if i%3 else ASHLAR,
                        r,.0069,.0,.52)
            box(j*1.352,.284,16.073,.087,.132,3.28,rail)
            box(j*1.316,.227,16.012,.047,.032,3.091,soot)
            base.vent(j*.693,18.053,1.114,1)
        for i in range(47):
            u=h-.0516*i
            m=r.choice([link,link,soot,link])
            box(0,.286,u,2.638,.043,.048,m)
            box(0,.26,u-.017,2.654,.0124,.0089,rail)
            box(0,.263,u+.013,2.647,.004,.0066,soot)
        box(0,.245,14.764,2.636,.061,.071,rail)
        box(0,.179,17.399,2.758,.234,.571,rail)
        box(0,.045,17.151,2.754,.051,.056,soot)
        # Yellow width bar and black diagonals. No inferred numeric
        # safety clearance printed from this low resolution observation.
        gold=M('CFB24F','paint')
        with frame(.05,.047,17.302):
            box(0,0,0,1.046,.024,.136,gold)
            for i in (-1,1):
                for j in range(3):
                    u=i*(.283+.077*j)
                    cut([(u,-.066),(u+i*.078,.066),(u+i*.111,.066),(u+i*.035,-.066)],-.0135,-.012,rail)
            label('MAXIMUM HEIGHT',0,-.0138,.025,.046,rail,0,.551,'Narrow')
            label('KEEP CLEAR',0,-.0138,-.031,.038,rail,0,.406,'Narrow')
        dressed(-1.618,1.619,-.168,.137,17.684,17.962,ASHLAR,r,.006,.01,.469)
        box(1.351,.178,15.691,.061,.04,.117,M('B6AB8E','metal'))
        for i in (-1,1):
            beam((1.351,.154,15.69+i*.031),(1.351,.146,15.69+i*.031),.009,rail,10)

def cabinet(u,v):
    red=M('A42B26','paint')
    deep=M('662A25','iron')
    silver=M('A8A699','metal')
    for i in range(2):
        with frame(u,-.129,v+.457*i):
            box(0,0,0,.459,.251,.436,deep)
            box(0,-.131,0,.441,.026,.416,red)
            box(.018,-.149,.031,.274,.009,.136,base.BAND if i==1 else deep)
            for j in (-1,1):
                cyl(.215,-.137,j*.129,.009,.051,deep,9)
                beam((-.183,-.139,j*.014),(-.183,-.161,j*.014),.009,silver,8)
            box(-.181,-.161,-.017,.016,.013,.094,silver)
            if i==1:
                for j in range(9):box(-.093+.027*j,-.154,.029,.006,.003,.128,deep)
                label('FIRE',-.102,-.145,.155,.041,base.JOIN,0,.147,'Narrow')


def front_stairs(sill):
    r=Random(402611)
    # Open flight flanked by short red cheek walls and raking copes.
    for j in (-1,1):
        x=1.381*j
        brickwork(x-.181,x+.181,-1.813,.092,15.583,16.733,r,False,True,True)
        # The copes pitch back to the door. Cast in three lengths.
        with frame(x,-1.823,16.724,pi/2,-.119):
            for i in range(3):
                dressed(i*.645,(i+1)*.645-.004,-.216,.216,-.021,.128,
                        ASHLAR2,r,.021,.053,.651)
            for j0 in range(2):
                turn_x=.098+.804*j0
                a,b=(turn_x,turn_x+.823)
                beam((a,0,.119),(b,0,.119),.132,SOFT,22)
        with frame(x,-.918,0,pi/2):
            forge.grille(0,0,.06,.952,17.008,17.79,lower=True)
    for i in range(6):
        z=sill-(5-i)*.152
        u=-1.748+i*.285
        block(-1.208,1.208,u+.012,.379,15.424,z-.081,TRAP)
        dressed(-1.207,1.207,u,u+(.475 if i<5 else .731),z-(.345 if i==0 else .146),z,
                TREAD if i!=4 else SOFT,r,.0086,.012,.774,dish=.0091)

def low_lights(holes,x,w,n,z,Z,which):
    # Real blind bays are boarded to the rear of the mullions. A dark
    # opening under each sill is visible under the curb railing.
    from merchant_arch import vent
    shade=M('242528','iron')
    blind=M('D6D0BD','paint')
    r=Random(24561+which)
    holes.append((x-w/2,x+w/2,z-.481,Z+.117))
    with frame(x,0,0):
        block(-w/2,w/2,.251,.398,z-.483,Z+.118,shade)
        for j in (-1,1):
            u=j*(w/2+.086)
            n0=round((Z-z+.815)/.374)
            pitch=(Z-z+.815)/n0
            block(u-.104,u+.104,-.071,.362,z-.487,Z+.366,SOFT)
            for k in range(n0):
                t=.096 if k%3==0 else .0
                a,b=sorted((j*(w/2-.052),j*(w/2+.227+t)))
                q=z-.469+k*pitch
                dressed(a,b,-.111,.193,q,q+pitch-.0031,
                        ASHLAR if k%3 else ASHLAR2,r,.005,.003,.498)
        for i in range(n):
            u=(i+.5)*w/n-w/2
            l=u-.5*w/n+.041
            h=u+.5*w/n-.041
            block(l,h,.126,.296,z+.004,Z,blind)
            for v in (l,h):
                box(v,.031,(z+Z)/2,.09,.28,Z-z,ASHLAR)
            box(u,-.011,Z-.567,w/n,.148,.093,SOFT)
            box(u,-.073,Z-.561,w/n,.075,.066,ASHLAR)
            dressed(u-w/n*.5,u+w/n*.5,-.271,.246,z-.157,z,SOFT,r,.008,.018,.674)
            for j in (-1,1):
                box(u+j*(w/n*.5-.061),-.019,z-.319,.066,.194,.345,SOFT)
        if n>1:
            dressed(-.063,.063,-.119,.194,z-.417,Z,ASHLAR,r,.006,.0,.448)
        dressed(-w/2-.136,w/2+.136,-.166,.214,Z-.017,Z+.136,ASHLAR,r,.009,.0,.441)
        vent(0,Z+.24,w,n)

def left_return():
    # Capped cheek to the left of the pointed gate, behind the small
    # forward pier. It continues beneath the shop shutter jamb.
    r=Random(85033)
    z=14.239
    t=-3.352
    brickwork(t,-1.817,-1.805,.094,13.573,z,r,False,True,True)
    coping(t-.019,-1.814,-1.832,.077,z,14.389,r,.781)
    with frame(t+.147,-1.721,0,pi/2):
        forge.grille(0,0,.0,1.73,14.39,15.565,lower=True)
    forge.grille(0,-1.717,t+.159,-1.832,14.387,15.562,lower=True,board=.456)
