"""5 Tyndall Avenue • brick apron, open cycle stands and street tree pits.

Work in chainage along the changing kerb. Saw cuts, the soldier edging and
the three square grilles share the same boundary. Much of the brick is
very desaturated, especially by the wheels and the outside of the steps.
"""
from tyndall_ground import *
from north_street import road_z
from math import tau

clay=colours('No 5 / wire cut pavers','845846 845F4D 795448 7A5341 7C5849 845743 795446 8C5D4B 805044','brick')
old=colours('No 5 / violet patches','71534C 68534C 74564B 6E5246 715950 7F6050','brick')
ash=colours('No 5 / dark lining','504139 54453C 604A41 544740 493F3B 5E483E','concrete')
bark=colours('No 5 / wet soil','53433A 45362F 48352D 392F29','earth')
rim=m('No 5 / edging angle','403D39','iron')
pit=(76.712,89.514,100.474)
d0=7.672
A,B=70.952,106.614
D=6.638
floor=lru_cache(85000)(level)
def top(a,d):
    return floor(a,d)+.005
def paving(r):
    setgroup(KERB,'No 5 / staggered brick pavers')
    # Split the bond into continuous bands only at the outside of the tree
    # frames and where the shallow front stair begins.
    for y,Y,n,spans in [
        (D,D+.209,1,[(A,B)]),
        (D+.212,d0-.663,2,[(A,B)]),
        (d0-.663,d0+.663,13,[(a,b)for a,b in zip([A]+[p+.663 for p in pit],[p-.663 for p in pit]+[B])]),
        (d0+.663,12.378,39,[(A,B)]),
        (12.378,13.718,13,[(A,76.246),(100.367,B)])]:
        step=(Y-y)/n
        pitch=.103 if n==1 else .21
        for j in range(n):
            v=y+j*step;V=v+step
            for a,b in spans:
                count=round((b-a)/pitch)
                x=a
                for i in range(count+(j%2)):
                    X=b if i==count else a+((i+1)-.5*(j%2))*(b-a)/count
                    L=x+r.uniform(.0016,.0035);R=X-r.uniform(.0016,.0033)
                    f=v+r.uniform(.0018,.0028);g=V-r.uniform(.002,.0032)
                    # Thin bevels catch grazing light even on the saw cuts.
                    off=r.uniform(.0054,.0087)
                    q=[(L,f),(R,f),(R,g),(L,g)]
                    if r.random()<.031:
                        q=q[:2]+[(R,g-r.uniform(.013,.026)),(R-r.uniform(.013,.029),g)]+q[3:]
                    low=[U(s,d,top(s,d)-.009)for s,d in q]
                    mid=[U(s,d,top(s,d)+off-.0026)for s,d in q]
                    high=[]
                    for s,d in q:
                        p=s+(.0024 if s<(L+R)/2 else -.0024)
                        t=d+(.0022 if d<(f+g)/2 else -.0022)
                        high.append(U(p,t,top(p,t)+off))
                    # s runs west and d north. Clockwise in world space.
                    N=len(q);faces=[tuple(range(3*N-1,2*N-1,-1))]
                    for k in (0,N):
                        for t in range(N):
                            u=(t+1)%N
                            faces.append((k+t,k+N+t,k+N+u,k+u))
                    weather=sin(x*.791+v*.31)+sin(x*.63-v*2.34)+r.uniform(-1.,1.)*.64
                    colour=r.choice(ash if n==1 else old if weather<-.54 or r.random()<.12 else clay)
                    mesh(low+mid+high,faces,[colour]+[brickjoint]*N+[colour]*N)
                    bed(x,X,v,V,top,.022,ash[4],brickjoint)
                    x=X
    for p in pit:
        # Iron edging and angle cleats with a grate in two halves. The dark
        # central square is exposed tree soil, rather than a cast shadow.
        bed(p-.662,p+.662,d0-.662,d0+.662,top,.041,r.choice(bark))
        H=lambda s,d:top(s,d)+.014
        for side in (-1,1):
            x=p+side*.623;d=d0+side*.621
            bed(x-.039,x+.039,d0-.663,d0+.663,H,.057,rim)
            bed(p-.58,p+.58,d-.039,d+.039,H,.057,rim)
            for k in range(11):
                t=d0-.553+.054*k
                t=d0+(d0-t)*side
                bed(p-.583,p+.583,t-.014,t+.014,H,.043,rim) if k<6 else None
                if k>=6:
                    for u in (p-.578,p+.279):bed(u,u+.298,t-.014,t+.014,H,.043,rim)
            x=p+side*.287
            bed(x-.018,x+.018,d0-.57,d0+.57,H,.049,rim)
        for j in range(33):
            u=p+r.uniform(-.266,.266);t=d0+r.uniform(-.273,.273)
            sphere(*U(u,t,top(u,t)+.002),r.uniform(.009,.043),r.uniform(.01,.032),r.uniform(.008,.023),r.choice(bark),6,3)


def lighting():
    # Recent outreach head. Feet extend below the finished stone.
    for z,r,h in ((.544,.105,1.433),(4.054,.079,5.84),(1.23,.099,.297),(6.914,.086,.182)):
        cyl(0,0,z,r,h,midnight,12)
    beam((0,0,6.938),(0,-.879,7.104),.056,midnight,10)
    with frame(0,-1.129,7.134,pitch=0):
        box(0,0,0,.347,.682,.091,midnight)
        box(0,-.049,-.051,.27,.483,.02,pale[1])
        for x in range(7):
            box(0,.151-.069*x,.053,.283,.014,.027,matt)
def stands(r):
    import north_furniture as nf
    for s,d,n in ((73.853,9.567,4),(79.365,9.35,4),(91.84,9.704,3),
                  (96.237,9.476,4),(103.64,9.406,4)):
        setgroup(KERB,'No 5 / Sheffield stands')
        nf.stand(r,*pos(s,d),level(s,d),route('Tyndall').yaw(s)+pi,n)
    setgroup(KERB,'No 5 / boundary posts')
    for s in (71.957,75.179,78.374,81.773,86.681,91.148,95.114,98.884,102.236,105.278):
        with planter_frame(s,7.086):
            cyl(0,0,.411,.065,1.097,midnight,14)
            cyl(0,0,.035,.087,.071,midnight,14)
            cyl(0,0,.827,.066,.079,stripe,14)
            sphere(0,0,.959,.065,.065,.038,midnight,12,5)
    # A single retained, two-sided zone plate stands just beyond the change
    # in paving next to St Michael's Hill.
    with planter_frame(9.041,5.441):
        with frame(0,0,0,pi/2):
            cyl(0,0,1.292,.039,2.902,pewter,10)
            box(0,-.059,2.453,.625,.027,.828,pewter)
            box(0,-.077,2.453,.596,.017,.789,stripe)
            label('Zone',0,-.091,2.604,.119,midnight,0,.499,'Sans')
            label('ENDS',0,-.092,2.35,.146,midnight,0,.475,'Sans')
def windrows(r):
    from channel_stone import fallen
    from hill_paving import FIELDS
    keep=[]
    for j in range(416):
        if j%4==0:
            s=r.uniform(A+.169,B-.166);d=r.uniform(D+.103,12.286)
        else:
            s=r.gauss(r.choice(pit),1.26);d=r.gauss(d0,.711)
        if s<=A+.15 or s>=B-.15 or d<D+.091 or d>12.28:continue
        if min(max(abs(s-p),abs(d-d0))for p in pit)<.734:continue
        keep.append((*U(s,d,level(s,d)+.01),r.uniform(-.793,2.909),r.uniform(.026,.061),r.random()<.61))
    fallen('No 5 / staggered brick',('paving','concrete'),keep,921)
    for tag,n in ((9,275),(10,163),(11,394)):
        keep=[]
        for j in range(n):
            s=r.gauss(r.choice((16.328,34.126,60.888,78.415,89.43,103.01,119.953,143.08,177.24,194.48)),4.907)
            if not 10.978<s<206:continue
            side=1 if tag==9 else -1 if tag==10 else r.choice((1,1,-1))
            if tag==11 and side<0 and (92.774<s<101.37 or 119.54<s<128.116):continue
            w=route('Tyndall').at(s)[5]
            d=(w-r.uniform(.086,.242) if tag==11 else w+r.uniform(.157,1.153 if s>151.1 and side<0 else 1.875))*side
            x,y=pos(s,d)
            z=road_z(x,y)
            if (z==None)==(tag==11):continue
            if z==None:z=level(s,d)
            keep.append((x,y,z,r.uniform(-2.147,1.464),r.uniform(.029,.059),r.random()<.68))
        fallen('University hill paving / '+FIELDS[tag][0],('asphalt',) if tag==11 else ('paving','concrete'),keep,921+tag)
def crowns():
    # Extra plane and lime trees described in the October street views.
    # Leave the NSQI stair, the stops and all three entrance ramps open.
    return [(*pos(s,d),h,k,b) for s,d,h,k,b in (
            (13.923,9.621,9.671,4,.919),(23.718,8.716,8.223,1,.967),(34.143,8.679,10.934,2,.941),
            (pit[0],d0,8.372,3,.937),(pit[1],d0,10.427,1,.911),(pit[2],d0,9.235,0,.944),
            (115.941,8.373,8.913,2,.914),(123.855,8.371,8.195,3,.851),(135.731,8.463,9.405,4,.932),
            (143.661,8.611,7.791,1,.857),(57.621,-5.263,5.783,3,.792),(73.484,-5.456,6.18,3,.924),
            (81.361,-5.236,6.421,3,.812),(116.714,-7.797,7.238,4,.783),
            (150.364,7.837,7.336,3,.92))]
def build():
    paving(Random(134986))
    floor.cache_clear()
    stands(Random(475635))
    kit.flush()
    windrows(Random(718963))
    import tyndall_cycles
    tyndall_cycles.build()
    sports_apron(Random(461991))


def sports_apron(r):
    """Block paving with a tree pit in the open waiting area. The slab
    surface inclines to the true glazed entrance behind the waiting area."""
    setgroup(KERB,'Sports Centre / paved forecourt')
    tones=colours('Indoor sports / brown grey paving','756D62 766B61 71665D 756E64 756A5E 736A62 776C61','paving')
    for y,Y,n,ranges in [
        (6.647,7.237,6,[(147.798,158.689)]),
        (7.237,8.437,12,[(147.798,149.771),(150.957,158.689)]),
        (8.437,10.694,22,[(147.798,158.689)])]:
        for a,b in ranges:
            count=round((b-a)/.204)
            for i in range(n):
                d=y+(Y-y)*i/n;D=d+(Y-y)/n
                x=a
                for j in range(count+i%2):
                    X=min(b,a+(b-a)*(j+1-.5*(i%2))/count)
                    bed(x,X,d,D,lambda s,u:level(s,u)+.003,.035,cavity)
                    h=r.uniform(.0083,.0131)
                    bed(x+.0025,X-.0025,d+.0024,D-.0024,lambda s,u:level(s,u)+h,.032,r.choice(tones),wet[0])
                    x=X
    for j in range(5):
        a=149.771+j*1.186/5
        for k in range(4):
            d=7.237+k*.3
            bed(a,a+1.186/5,d,d+.3,lambda s,u:level(s,u)+.004,.057,bark[2])
    for j in range(8):
        s=145.945+j*.741
        for k in range(4):
            d=10.718+k*.641
            def lip(s,v):
                u=max(0.,min(1.,(v-10.718)/1.946))
                return (1.-u)*(level(s,10.718)+.015)+u*76.126
            bed(s+.003,s+.738,d+.004,d+.638,lip,.247,r.choice(treads),wet[3])
    # Two bins and the edge of the low planter remain off the path from
    # the bus flag to the set of public doors.
    import streetlife
    streetlife.prop(*raise_at(149.457,7.996,.01),route('Tyndall').yaw(149.457)+pi,'bin',8309)
    kit.flush()
    deposit=[]
    from channel_stone import fallen
    for _ in range(97):
        s=150.348+r.gauss(0,.924);d=7.836+r.gauss(0,.558)
        if 147.83<s<155 and 6.73<d<10.64:
            deposit.append((*raise_at(s,d,.004),r.uniform(-.95,2.41),r.uniform(.027,.061),r.random()<.592))
    fallen('Sports Centre / paved forecourt',('paving','concrete'),deposit,929)
    floor.cache_clear()
