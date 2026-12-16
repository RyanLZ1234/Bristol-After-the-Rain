"""Brandon Villas, 5–10 Charlotte Street South.
Interpretation in the Great George frame. Keep w in absolute units.
The flanking stone walls step from one house to the next.
"""
from george_fabric import *
from george_steps import blackened,ironwork,lane,lamp
from george_paty import archstone
from paving_stone import level,Course
from park_flags import DEPOT,palette,grade_pieces
from seam_growth import Colony
import brandon_climb as cc
from mathutils import Vector

COL='05L  /  Charlotte Street South'
HEIGHTS=[(159.27,23.554),(159.366,30.561),(159.458,37.481),(159.54,44.646),
         (159.629,51.572),(159.71,57.735),(159.798,64.653)]
PARAPETS=[(53.513,54.888),(54.478,55.871),(55.312,56.881),
          (56.511,57.897),(57.728,58.963),(58.317,59.522)]
fronts=colours('Villas / blue Pennant','796B5E 7F6F60 8C7665 776D62 857063 7C7467','stone.pennant')
dressings=colours('Villas / limestone','B29C77 BDA687 B39D79 C3A884 B59F7E D0BD99','stone.ashlar')
rustic=colours('Villas / fractured courses','8B7565 867062 6F6757 7E6859 927360 6B6560 81675A 837367 786B58 8B6758 82705E 917964','stone.rubble')
leaded=m('Villas / flashing','615F5A','metal')
crown=m('Villas / quirk','87735C','stone.soiled')
gutter=m('Villas / cast-iron spool','2E2F30','iron')
colours_door=colours('Villas / enamel','A8BFB6 29496B 363C38 354640 31373A 3C4955','paint')
shade2=colours('Villas / blind linings','9E9986 D9D6C7 B4AB9B 7A746C 655D52','fabric')
telegraph=m('Villas / old creosote','47372B','wood')
lightgray=m('Villas / metal lantern','757972','metal')

def bed(t,w):
    x,y=gg.xy(t,w)
    z=level(x,y,cc.grade(w),DEPOT,3.78)
    if z is None:z=level(x,y,cc.grade(w),('grass','asphalt'),3.78)
    if z is None:raise ValueError(('No Villa footing',t,w))
    return z
def arc(x,y,z,u,r,M):
    # Paired leaves return on themselves under the drip of the string.
    for s in (-1,1):
        def at(t):
            return x+s*u*(.23-.218*cos(t)),y,z+r*sin(t)
        p=at(-.457)
        for a in np.linspace(0,pi*1.37,10):
            q=at(a);beam(p,q,.021,M,6);p=q
        sphere(x+s*u*.354,y,z-.064,.036,.034,.053,M,7,5)
    sphere(x,y,z-.021,.044,.041,.058,M,8,6)

def string(w,z,M,y=-.123):
    box(w/2,y+.051,z,w,.199,.486,M)
    for t,h,d,a in [(.241,.083,.247,M),(-.239,.052,.236,archstone),(-.328,.128,.318,crown),(-.425,.047,.25,washed)]:
        bar(w*.5,y+.016,z+t,w+.031,d,h,a)
    n=max(1,round(w/.511))
    for j in range(n):arc(w*(j+.5)/n,y-.061,z,w/n,.153,M)

def window(W,x,w,b,Z,r,colour,lining=0,mode=1):
    W.open(x,w,b,Z,r.choice(pane),.227,trim=archstone)
    if lining>0:
        h=(Z-b)*lining
        box(x,.208,Z-h/2,w-.068,.013,h,r.choice(shade2))
        box(x,.194,Z-h,w-.067,.019,.031,creamy)
    bar(x,-.067,b-.073,w+.328,.269,.133,colour)
    for s in (-1,1):
        X=x+s*(w/2-.044)
        bar(X,.124,(b+Z)*.5,.092,.135,Z-b,sashes[0])
        bar(x+s*(w/2+.102),-.066,(b+Z)*.5,.206,.259,Z-b+.266,colour)
        if mode:bar(x+s*(w/2+.024),-.163,(b+Z)*.5,.047,.092,Z-b+.088,washed)
    for t in (b+.043,b+(Z-b)*r.uniform(.473,.531),Z-.044):
        bar(x,.139,t,w,.131,.082,creamy)
    bar(x,-.092,Z+.101,w+.42,.243,.246,colour)
    if mode:
        bar(x,-.168,Z+.017,w+.088,.103,.043,washed)
        bar(x,-.088,b-.188,w+.502,.257,.088,archstone)

def bay(x,b,H,stone,r):
    # A deep central light and narrower splayed ones on either side.
    line=[(x-1.737,.012),(x-.815,-1.253),(x+.815,-1.253),(x+1.737,.012)]
    prism(line,b-5.557,b+.072,fronts[0])
    prism(line,H+.248,H+.361,leaded)
    for j,(a,c) in enumerate(zip(line,line[1:])):
        w=dist(a,c)
        with frame(a[0],a[1],0,atan2(c[1]-a[1],c[0]-a[0])):
            A=Ashlar(w,b-1.076,H+.239,stone)
            window(A,w/2,w-.409 if j==1 else w-.571,b+.809,H-.754,r,stone,r.choice([.0,.273,.0,.537,.357,.093]))
            A.finish()
            string(w,H+.162,stone)
            for h,M in [(b+.623,stone),(b+.497,crown),(b-.673,archstone)]:
                bar(w*.5,-.049,h,w+.038,.284,.108,M)
    for a,c in line[1:-1]:
        with frame(a,c,0,(-1 if a<x else 1)*.449):
            box(0,0,(H+b)*.5-.023,.209,.337,H-b+.246,stone)
            for h,M in [(b+.49,crown),(H-.201,stone),(H+.399,archstone)]:box(0,0,h,.33,.471,.114,M)

def broken(wall,holes,r,z,Z):
    # Thin-coursed local stone. Carry each bed up to the real reveal.
    W=wall.w
    y=z-.13
    while y<Z-.043:
        h=min(Z-y,r.uniform(.069,.166));lo=r.uniform(-.576,-.221)
        while lo<W:
            hi=lo+r.uniform(.197,.729)
            u=max(0.,lo);v=min(W,hi)
            if u+.034<v:
                for l,R,b,t in holes:
                    if v<=l or u>=R or y>=t or y+h<=b:continue
                    if u<l:v=l
                    else:u=R
                if v-u>.077:
                    box((u+v)/2,-.018,y+h/2,v-u-.009,r.uniform(.041,.074),max(.041,h-.009),r.choice(rustic))
            lo=hi
        y+=h
def building(i):
    no=10-i
    x0,a=HEIGHTS[i];x1,b=HEIGHTS[i+1];w=hypot(x1-x0,b-a)
    e,R=PARAPETS[i];d=11.314
    r=Random(640177+i)
    z=e-[7.823,7.891,7.867,7.932,8.179,7.978][i]
    # Highest address = lowest number. Door is always on the uphill side.
    x=1.45 if w>6.812 else 1.254;X=w-2.231
    H=z+3.728;M=dressings[(i+1)%6];Y=gg.theta+pi/2+atan2(x1-x0,b-a)
    setgroup(COL,'Brandon Villas  /  No '+str(no))
    with frame(*gg.xy(x1,b),0,Y):
        control('Charlotte Street South '+str(no),x,.16,z)
        A=Ashlar(w,z-4.813,e,fronts[i])
        A.open(x,1.195,z,z+2.82,shade,.319,trim=M)
        panel(x,.122,z,1.123,2.269,colours_door[i])
        bar(x,.183,z+2.505,1.089,.056,.494,glassdoor)
        for s in (-1,1):
            bar(x+s*.576,.078,z+1.413,.082,.161,2.826,creamy)
            bar(x+s*.746,-.111,z+1.423,.293,.261,3.136,M)
        bar(x,.071,z+2.241,1.143,.142,.085,creamy)
        label(str(no),x,.036,z+2.517,.198,goldfoil,0,.394,'Roman')
        bar(x,-.129,z+3.141,1.844,.376,.596,M)
        arc(x,-.341,z+3.093,.634,.141,washed)
        window(A,x,1.04,H+.661,e-.622,r,M,r.choice([.0,.23,.29,.0,.533]),0)
        for s in (-1,1):
            window(A,X+.704*s,1.033,H+.657,e-.612,r,M,r.choice([.0,.33,.0,.611,.178]),0)
        A.finish()
        gaps=[(a-.187,b+.187,z-.182,t+.193) for a,b,z,t in A.gaps]+[(X-1.796,X+1.796,z-.183,H+.253)]
        broken(A,gaps,r,z-.619,e-.139)
        for xx in (.139,w-.146):
            n=round((e-z+.614)/.459)
            h=(e-z+.614)/n
            for k in range(n):
                bar(xx,-.129,z-.614+h*(k+.5),.327 if k%2 else .382,.217,h-.012,r.choice(dressings))
        bay(X,z,H,M,r)
        string(X-1.691,H+.156,M)
        if w-X>1.8:
            with frame(X+1.684,0,0):string(w-X-1.684,H+.156,M)
        dentils(w,-.17,e-.317,archstone,.427,.272,.186)
        for h,m0,D in [(e-.186,M,.317),(e-.047,leaded,.431),(e+.043,iron if i not in (0,5) else creamy,.491)]:
            bar(w/2,-.054,h,w+.025,D,.092,m0)
        outlet(.176,-.304,z-1.988,e+.041,.09,tar if i in (1,3,4) else zinc)
        # Party walls close the gables between stepped ridges.
        for j in [0,1]:
            with frame(w if j else 0,0 if j else d,0,pi/2 if j else -pi/2):
                B=Ashlar(d,z-5.713,e,fronts[i])
                if (i==5 and not j) or (i==0 and j):
                    for xx in (3.311,7.782):
                        for h in (z+.942,z+4.486):
                            window(B,xx,1.041,h,h+1.841,r,M,.273,0)
                B.finish()
                face([(0,0,e),(d,0,e),(d/2,0,R)],renders[1])
                if j or i==5:
                    for sy in (0.,d):
                        slope((sy,.021,e+.139),(d/2,.021,R+.154),.347,.259,r.choice(rubble))
                        slope((sy,.021,e+.292),(d/2,.021,R+.308),.41,.091,coping)
        for y in (0.,d):
            mat0=roofing[(i+2)%6] if i!=2 else m('Villa / tile','70433B','slate')
            face([(0,y,e),(w,y,e),(w,d/2,R),(0,d/2,R)],mat0)
        beam((0,d/2,R),(w,d/2,R),.082,lead,8)
        chimney(.286,5.41,R-.67,1.019,.684,1.881,bricks[(i+3)%6],3,pi/2)
        if i in (0,3,5):
            chimney(w-.337,d-2.576,e+.123,.821,.623,1.781,fronts[2],2,pi/2)
        with frame(w,d,0,pi):
            B=Ashlar(w,z-5.713,e,fronts[(i+2)%6])
            for u in (.251,.707):
                for lo in (-2.298,1.136,4.871):
                    georgian(B,u*w,1.217,z+lo,z+lo+1.641,3,r,cols=2)
            B.finish()
            bar(w*.5,-.041,e-.138,w+.041,.232,.233,coping)
            outlet(w-.421,-.217,z-2.683,e-.223)
    return x0,a,x1,b,w,z,x


def yard(i,row,plants,beds):
    t0,a,t1,b,w,z,x=row
    theta=atan2(t1-t0,b-a)
    def at(u,v):
        return (t1-u*sin(theta)+v*cos(theta), b-u*cos(theta)-v*sin(theta))
    def depth(u):
        return float(cc.east(b-u)-1.871-t1+u*sin(theta))
    D=depth(x)
    h=bed(*at(x,D))+.0083
    r=Random(35772+i)
    setgroup(COL,'Brandon Villas  /  front areas and steps '+str(10-i))
    with frame(*gg.xy(t1,b),0,gg.theta+pi/2+theta):
        # Each top stone is level. Lengthen the approach instead of
        # stretching out the last tread at the foot of a terraced flight.
        n=max(1,round((z-h)/.155));rise=(z-h)/n
        length=n*.327+.217;lo=min(length,D-.435)
        for j in range(n):
            Z=h+rise*(j+1)
            y0=-lo+j*.327;y1=.241 if j+1==n else min(.0,y0+.327)
            if y0>=y1:break
            box(x,(y0+y1)*.5,Z-1.291,1.503,y1-y0+.006,2.521,lane[2])
            bar(x,(y0+y1)*.5-.018,Z-.052,1.517,y1-y0+.014,.105,r.choice(cut))
        m0=max(1,round((D-lo+.131)/.493))
        for j in range(m0):
            Y=-(D+.123)+(j+.5)*(D-lo+.123)/m0
            box(x,Y,h-1.196,1.449,(D-lo+.123)/m0+.003,2.274,lane[1])
            for s in (-1,1):
                box(x+s*.362,Y,h-.044,.716,(D-lo+.123)/m0-.005,.085,r.choice(cut))
        for s in (-1,1):
            X=x+s*.741
            box(X,-(lo+.054)*.5,h-.981,.142,lo+.062,2.038,lane[1])
            if n>3:
                fence((X,-lo,h+.038),(X,-.224,z+.097),.869,.147,blackened,0)
            else:
                slope((X,-lo,h+.017),(X,-.216,z+.076),.177,.176,washed)
            u=depth(X);Z=bed(*at(X,u))
            box(X,-u,Z-.31,.302,.307,3.056,dressings[(i+1)%6])
            box(X,-u,Z+1.193,.39,.398,.126,coping)
            with frame(X,-u,Z+1.311,pi/4):
                cyl(0,0,.0,.257,.163,dressings[i],4,.117)
            if i<4:
                for m0 in (.283,.837):
                    box(X-s*.103,-u,Z+m0,.207,.063,.077,gutter)
                    cyl(X-s*.117,-u,Z+m0,.041,.126,ironwork,10)
        if i<4:
            fence((x-.687,-D,h+.089),(x+.676,-D,h+.089),.981,.123,blackened,1,1)
            slope((x-.612,-D+.021,h+.175),(x+.65,-D+.021,h+.971),.024,.029,ironwork)
        # Changes in lot level are expressed by dwarf walls, a small
        # coping return around each gate and a shadowed bed beneath the hedge.
        for u0,u1 in ((0.,x-.813),(x+.816,w)):
            if i in (4,5) and u0>1.:continue
            n=max(1,round((u1-u0)/.971))
            for j in range(n):
                u=u0+(u1-u0)*j/n;v=u0+(u1-u0)*(j+1)/n
                p=depth(u);q=depth(v)
                U=bed(*at(u,p));V=bed(*at(v,q));rise=.416 if i!=3 else .689
                slope((u,-p,U+rise-.721),(v,-q,V+rise-.721),.273,1.435,r.choice(lane))
                slope((u,-p,U+rise),(v,-q,V+rise),.31,.071,r.choice(cut),.005)
                if i in (0,2,3):
                    fence((u,-p,U+rise+.027),(v,-q,V+rise+.027),.581,.122,blackened,0,1)
                for l in range(4):
                    a0=u+(v-u)*l/4;b0=u+(v-u)*(l+1)/4
                    p0=depth(a0);q0=depth(b0)
                    for k in range(5):
                        L=U+(V-U)*l/4;R=U+(V-U)*(l+1)/4
                        slope((a0,-p0-.134,L+rise-.093-k*.12),(b0,-q0-.134,R+rise-.093-k*.12),r.uniform(.045,.077),.108,r.choice(rustic),.006)
            if u0<.01:continue
            for j in range(34 if i in (1,2) else 21):
                u=r.uniform(u0+.29,u1-.18);p=depth(u)
                v=p-r.uniform(.317,1.317)
                t,y=at(u,v);z0=bed(t,y)
                k=r.randrange(16)
                plants.append((k,t,y,z0,r.uniform(.831,1.851) if i==1 else r.uniform(.669,1.456)))
        x0=x+.831
        d0,d1=(1.268,2.251 if i==5 else 1.891) if i>=4 else (1.273,depth(x0)-.171)
        beds.append([at(x0,d0),at(w-.047,d0),at(w-.047,d1 if i>=4 else depth(w)-.171),at(x0,d1)])
        if i in (4,5):
            for j in range(29):
                u=r.uniform(2.38,w-.427);v=r.uniform(1.386,1.962 if i==5 else 1.576)
                t,y=at(u,v)
                plants.append((r.randrange(16),t,y,bed(t,y),r.uniform(.962,1.697) if i==5 else r.uniform(.647,1.079)))
        # Return wall between the raised gardens. Its upper edge starts
        # immediately behind the pavement and dies into the side of the bay.
        a0=depth(.037)
        q0=bed(*at(.037,a0))
        slope((.033,-a0,q0-.744),(.033,-.056,z-.821),.215,2.501,lane[3])
        slope((.033,-a0,q0+.515),(.033,-.056,z+.43),.262,.086,coping)

def paving():
    r=Random(880513);P=palette()
    from road_skin import asphalt
    # Keep the project kerbs. Light and dark granite in the two gutter
    # courses sits below the plane of the flags. The paint covers it
    # only at the end caps which cross the drain.
    path=Course('Flags • Brandon Villas',7851,DEPOT)
    lane0=Course('Sets • Charlotte gutter',8904,('asphalt',))
    def shade(x,y):
        t,w=gg.frame_pts((x,y))
        d=cc.east(w)-t
        return .57 if d>1.519 or d<.399 else .171
    path.wet=shade
    colony=Colony('Brandon Villas',1574,DEPOT,shade)
    def look(c,q,p):
        if r.random()<.557:colony.look(c,q,p)
    for row,(p,q) in enumerate([(0.107,.424),(.424,.879),(.879,1.333),(1.333,1.789)]):
        s=9.63
        while s<71.37:
            e=min(71.371,s+r.choice([.453,.61,.613,.612,.766,.915])*(.728 if row==0 else 1.))
            if e-s<.055:break
            ring=[cc.pos(a,-v) for a,v in ((s+.003,p+.003),(e-.003,p+.003),(e-.003,q-.003),(s+.003,q-.003))]
            z=cc.grade((s+e)*.5)+.147
            M=r.choice(P[4 if row==0 or r.random()<.091 else 1])
            for poly in grade_pieces(ring,z):
                path.put(poly,z,M,.009+r.uniform(-.0014,.0017),.447,.068,look,True,.965)
            s=e
    path.finish()
    colony.build()
    if path.rejected:raise ValueError(('Charlotte stones',path.rejected))
    for idx,(p,q) in enumerate([(.093,.199),(.199,.319)]):
        s=10.218
        while s<71.23:
            e=s+r.uniform(.17,.294);g=r.uniform(.0023,.0061)
            ring=[cc.pos(a,v) for a,v in ((s+g,p+g),(e-g,p+g),(e-g,q-g),(s+g,q-g))]
            z=cc.grade((s+e)*.5)-.057
            lane0.put(ring,z,r.choice(cut+lane),.0042+r.uniform(-.0007,.0011),.504,.024,None,False,.737)
            s=e
    lane0.finish()
    if lane0.rejected:raise ValueError(('Charlotte setts',lane0.rejected))

def services():
    setgroup(COL,'Brandon Villas  /  swan neck lamp, wayleaves and service drops')
    t=cc.east(32.395)-.513
    with frame(*gg.xy(t,32.395),bed(t,32.395)+.006,gg.theta):
        box(0,0,.537,.312,.306,1.246,gutter)
        for z,R,r,h in ((1.175,.169,.097,.222),(1.43,.092,.068,.347),(3.041,.071,.059,3.086),
                       (4.539,.091,.091,.114),(4.631,.093,.059,.122)):
            cyl(0,0,z,R,h,gutter,11,r)
        for z in (.992,1.56,2.116,4.418,4.632):cyl(0,0,z,.101,.041,blackened,10)
        p=(0,0,4.671)
        for a in np.linspace(0,1.438,13)[1:]:
            q=(.784*(1.-cos(a)),0,4.661+.83*sin(a))
            beam(p,q,.037,blackened,9);p=q
        with frame(*p,0,-.097):
            box(.224,0,.031,.577,.229,.115,lightgray)
            box(.286,0,-.037,.396,.216,.044,creamy)
    t=cc.east(39.669)-1.491;w=39.669;h=bed(t,w)
    with frame(*gg.xy(t,w),h,gg.theta):
        cyl(0,0,4.438,.138,9.41,telegraph,17,.096)
        cyl(0,0,.037,.185,.069,lane[3],12)
        cyl(0,0,.368,.142,.571,strap,17,.139)
        bar(.136,-.036,1.193,.031,.124,.083,creamy)
        for y in (.053,.091):
            beam((.112,y,-.041),(.112,y,2.539),.017,iron,7)
            beam((.112,y,2.539),(.099,y,8.199),.011,film,7)
        for h0 in (2.817,4.379,7.816,8.197,8.321,8.633):
            cyl(0,0,h0,.151,.061,strap,11)
        for j in range(8):
            box((1 if j%2 else -1)*.173,0,3.192+j*.412,.159,.026,.039,strap)
        box(.137,.037,7.878,.221,.291,.414,blackened)
    r=Random(9202)
    for i,((t0,y0),(t1,y1)) in enumerate(zip(HEIGHTS,HEIGHTS[1:])):
        p=(*gg.xy(t,w),h+8.418+r.uniform(-.326,.374))
        z=PARAPETS[i][0]-.481
        q=(*gg.xy(t1+.267,y1-.194),z)
        u=p
        drop=min(.945,.054*dist(p,q))
        for k in range(1,19):
            a=k/18;s=tuple(x+(y-x)*a for x,y in zip(p,q))
            v=(*s[:2],s[2]-4.*a*(1-a)*drop)
            beam(u,v,.0073,film,5);u=v
        beam(q,(*gg.xy(t1-.102,y1-.19),z),.019,blackened,7)
        sphere(*q,.047,.053,.047,iron,7,5)
def build():
    import north_gardens as green
    plants=[];beds=[]
    for i in range(6):
        row=building(i)
        yard(i,row,plants,beds)
    returnwall()
    soil(beds)
    services();flush()
    displaced();flush()
    paving();flush()
    r=Random(6090);pool={}
    for k,t,y,z,h in plants:
        green.instance(pool,k,'Villas / privet %02d'%k,(*gg.xy(t,y),z-.024),(h*.682,h*.84,h*1.093),
                       r.random()*tau,lambda:privet(k,r))


def privet(k,r):
    import north_gardens as green
    palette0=green.leaves[k%4:5+k%4]
    # Thin branching sprays with light tips. Long shoots point up or
    # outwards, not at the observer. One small linked mesh per phenotype.
    V=[];F=[];M=[]
    for j in range(23):
        a=j*2.399963+r.uniform(-.37,.37)
        u=r.uniform(.076,.539)
        h=1.06-.984*u*u+r.uniform(-.183,.033)
        x=u*cos(a);y=u*sin(a)
        p=(x*.417,y*.417,h*.457)
        beam((.013,-.012,-.107),p,.0093,green.bark,5,.0061)
        beam(p,(x,y,h),.0062,green.bark,5,.0021)
        for i in range(4):
            A=a+i*1.697+r.uniform(-.17,.17)
            L=r.uniform(.097,.22)
            t=.47+i*.14
            dx=L*cos(A);dy=L*sin(A);dz=L*r.uniform(.264,1.116)
            b=(x*t,y*t,h*t);c=(b[0]+dx,b[1]+dy,b[2]+dz)
            beam(b,c,.0039,green.bark,4,.001)
            for j0 in range(7):
                l=(j0+.39)/7.;ang=A+j0*2.381;ux=cos(ang);uy=sin(ang)
                X=b[0]+l*dx;Y=b[1]+l*dy;Z=b[2]+l*dz
                length=r.uniform(.046,.089);w=length*r.uniform(.193,.317)
                pitch=r.uniform(-.527,.814)
                d=len(V)
                for s,c0,dh in [(0,0,0),(.412,-1,.029),(.781,-.744,.073),(1,0,.028),(.781,.744,.014),(.412,1,.066),(.591,0,-.054)]:
                    V.append((X+length*s*ux-c0*w*uy,Y+length*s*uy+c0*w*ux,Z+length*(pitch*s+dh)))
                F.extend([(d,d+1,d+2,d+3,d+6),(d,d+6,d+3,d+4,d+5)])
                colour=r.choice(palette0 if j0<6 else green.leaves[3:9])
                M.extend([colour,colour])
    mesh(V,F,M)
def displaced():
    import windfall
    from road_skin import asphalt
    r=Random(957430)
    setgroup(COL,'Brandon Villas  /  broken leaves and dirt at the gutter')
    for centre in (12.95,17.4,26.9,28.128,34.567,36.872,43.215,56.4,62.17,67.33):
        for j in range(r.randint(11,27)):
            w=centre+r.gauss(.13,1.15)
            v=r.choice([.138,.229,.238,.257,.657,-.163,-1.61,-1.473])+r.uniform(-.042,.059)
            k=('asphalt',) if v>0 else DEPOT
            x,y=cc.pos(w,v);z=level(x,y,cc.grade(w),k,.875)
            if z is None:continue
            a=level(*cc.pos(w-.073,v),z,k);b=level(*cc.pos(w+.073,v),z,k)
            if a is None or b is None:continue
            extra=.0057 if 0<v<.317 else .0102 if v<0 else .0013
            with frame(x,y,z+extra,gg.theta-pi/2+.031,-atan((b-a)/.146)):
                with frame(0,0,0,r.random()*tau):windfall.plane(r,r.uniform(.019,.061),r.random()<.49)


def soil(beds):
    from road_skin import Inlay,footway
    from seam_growth import palette as surface,pebble,herb
    r=Random(407761)
    layer=Inlay('Beds • Brandon Villas',footway())
    palette0=surface()
    setgroup(COL,'Brandon Villas  /  old soil, border stones and bark mulch')
    for i,ring in enumerate(beds):
        def transform(p):return *gg.xy(*p),bed(*p)
        layer.patch(ring,r.choice(palette0[3]),.009,transform)
        arr=np.array(ring)
        for j in range(196):
            s,t=r.uniform(.014,.986),r.uniform(.017,.983)
            x,y=(1-s)*((1-t)*arr[0]+t*arr[1])+s*((1-t)*arr[3]+t*arr[2])
            p=(*gg.xy(x,y),bed(x,y)+.009)
            if j%23==0:herb(r,p,r.uniform(.8,1.272),r.random()*tau)
            else:
                R=r.uniform(.011,.076)
                pebble(r,p,R,R*r.uniform(.265,.981),r.choice(palette0[r.choice([3,3,4,5])]),r.uniform(.313,.968),r.random()*tau)
        for j in ([0,1,2] if i>=4 else [0,1]):
            a=arr[j];b=arr[(j+1)%4]
            n=max(1,round(dist(a,b)/.349))
            for k in range(n):
                x=a+(b-a)*k/n;y=a+(b-a)*(k+1)/n
                slope((*gg.xy(*x),bed(*x)+.029),(*gg.xy(*y),bed(*y)+.029),.102,.136,r.choice(lane),.004)
    layer.commit()
def returnwall():
    setgroup(COL,'No 11  /  window area and the garden returns')
    r=Random(99719)
    for path in [[(159.22,16.797),(160.614,16.797),(160.614,23.51),(159.22,23.51)],
                 [(163.991,23.486),(159.312,23.486)]]:
        for i,((a,w),(b,u)) in enumerate(zip(path,path[1:])):
            n=ceil(hypot(a-b,w-u)/1.123)
            def p(f,offset):
                t=a+f*(b-a);v=w+f*(u-w)
                if len(path)==4:
                    z=bed(160.808,v)
                else:
                    z=bed(t,23.709)+.386
                return *gg.xy(t,v),z+offset
            for j in range(n):
                l=j/n;h=(j+1)/n
                slope(p(l,-1.46),p(h,-1.46),.258,3.089,lane[1])
                slope(p(l,.136),p(h,.136),.334,.124,r.choice(cut),.006)
                if len(path)==4:
                    fence(p(l,.177),p(h,.177),.961,.152,blackened,0,1)
