"""Kerbside channels in the reference photographs.
Stone bands and dirt are attached to the same triangles as the road paint.
Drainage falls are real cuts in the mesh. Thin joints vary in location and
tone, independent from the highlight on the rain film.
"""
from kit import *
import bridge_grade as g
from road_skin import Inlay,asphalt,Street,at
from road_sump import locations
from street_curve import sweep,fair_tail,bias

def aggregate(c):return mat('Channel stone  /  '+c,c,'foot.channel')
def pavers():
    return [aggregate(c) for c in ['898375','827F76','948978','85827A','968F7E','999384','9D9688','8E8377']]
def crumbs(c):return mat('Dust and grit  /  '+c,c,'matte')
def buildup(p,skin,R,on=True):
    """Asymmetric drifts centred on a gutter. Gaps allow for swept lengths."""
    x,y,z,tx,ty=p
    setgroup('Street | Furniture','Gutter • wash and chippings')
    from seam_growth import pebble
    def project(u,v):
        X=x+u*tx+v*ty;Y=y+u*ty-v*tx
        h=skin.height(X,Y,z)
        if h is None:return
        if any(t.nearby(X,Y,.364) for t in locations().values()):return
        return X,Y,h+(.0026 if on else .0013)
    palette=[crumbs(c) for c in ('665850','534835','B4A384','433C30','887661','6B6352','797063')]
    for i in range(R.randrange(7,27)):
        size=R.uniform(.0029,.0131)
        u=R.gauss(0,.163);v=.083+abs(R.gauss(.0,.034))
        if R.random()<.11:v+=R.uniform(.08,.269)
        pos=project(u,v)
        if pos is None:continue
        X,Y,Z=pos
        m=R.choice(palette)
        r=R.uniform(.49,1.41)*size
        b=R.uniform(.33,.92)*size
        pebble(R,(X,Y,Z-.00151),size,b*.779,m,r/size,R.uniform(0,pi),R.randrange(4,8))
    # A curling sycamore, a few detached lobes and occasional twigs.
    for i in range(R.choice([0,0,0,1,1,2,2,3])):
        u=R.gauss(.0,.192);v=.105+abs(R.gauss(0.,.088))
        pos=project(u,v)
        if pos is None:continue
        a=R.uniform(0,tau)
        with frame(*pos,a):
            s=R.uniform(.016,.062)
            if R.random()<.193:
                beam((-.061,0,.002),(.012,.002,.003),.0015,R.choice(palette),5)
                beam((.012,.002,.003),(.055,.009,.002),.0012,R.choice(palette),5)
                continue
            import windfall
            windfall.plane(R,s,R.random()<.392)

def channel(seq,j,skin,layer,R,narrow=False):
    # Local +d goes downhill and x increases towards the northern pavement.
    run=sweep(seq,step=.202,limit=.036,turn=.048)
    stone=pavers();joint=aggregate('423B30');dark=aggregate('4B463C')
    if len(run)<2:return
    S=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(np.asarray(run)[:,:2],axis=0),axis=1))]
    def locate(t):
        k=np.searchsorted(S,t)
        k=max(1,min(k,len(run)-1))
        return bias(run[k-1],run[k],(t-S[k-1])/(S[k]-S[k-1]))
    def slot(p,e):
        x,y,z,u,v=p
        return x+v*e*j,y-u*e*j,z
    stop=S[-1];s=0.
    if not narrow:
        from channel_stone import chip_run
        chip_run(run,j,skin,locate,stop,j)
        return
    width=.237 if not narrow else (.085 if -9.7<g.local(run[0][:2])[1]<9.7 else .166)
    while s<stop-.017:
        t=min(stop,s+R.choice([.751,.829,.915,.937,.913,.918,.906,1.006,.634]))
        if stop-t<.23:t=stop
        m=R.choice(stone)
        points=[s,s+.006,*[r for r in S[np.searchsorted(S,s):np.searchsorted(S,t)] if s+.016<r<t-.016],t]
        y1=(.074 if not narrow else (.018 if width<.12 else .067))
        y2=y1+width+R.uniform(-.005,.005)
        for i,(a,b) in enumerate(zip(points,points[1:])):
            A=locate(a);B=locate(b)
            for l,r,c in [(y1,y1+.033, dark if not i or R.random()<.39 else m),
                           (y1+.033,y2,joint if i==0 else m),(y2,y2+.009,joint)]:
                layer.patch([slot(A,l),slot(B,l),slot(B,r),slot(A,r)],c,.00093,at)
        if R.random()<( .22 if narrow else .477):
            x,y,z,u,v=locate(R.uniform(s,t))
            buildup((x,y,z,u*j,v*j),skin,R)
        s=t

def build(low):
    from unity_lane import edge,coord
    skin=asphalt()
    R=random.Random(204328)
    setgroup('Street | Furniture','Gutter • seed, silt and broken chippings')
    layer=None
    for j,start,end in [(-1,21.92,81.911),(1,22.846,81.02)]:
        p=[coord((d,edge(d,j))) for d in np.linspace(start,end,279)]
        # right of a downhill path points towards the southern pavement
        channel(fair_tail(p,.56),j,skin,layer,R)
    skin=Street(('underpass','asphalt'))
    layer=Inlay('Gutters • lane and underpass',skin)
    for j in [-1,1]:
        for a,b in [(-47.5,-10.31),(-9.31,9.31),(10.,16.)]:
            p=[g.world(*row) for row in low[j] if a<=row[1]<=b]
            channel(fair_tail(p,.53),-j,skin,layer,R,True)
    layer.commit()
    # Smaller deposits at the main road bend and the bus cages.
    import parkbed
    surface=asphalt()
    for key in (76,86,104,144,151,157,163):
        seq=parkbed.kerbs()[key]
        for a,b in zip(seq,seq[1:]):
            if R.random()>.263:continue
            x,y,z=a;dx=b[0]-x;dy=b[1]-y;d=hypot(dx,dy)
            if d<.191:continue
            buildup((x,y,z,dx/d,dy/d),surface,R,False)
    setgroup('Street | Furniture','Gutter • grit and windfall near ironwork')
    for inlet in locations().values():
        if inlet.foot:continue
        u=cos(inlet.angle)*inlet.side;v=sin(inlet.angle)*inlet.side
        around(inlet,R)
        for sign in (-1,1):
            x,y,z=inlet.point(sign*.439,.364*inlet.side)
            buildup((x,y,z,u,v),surface,R,inlet.name.startswith('unity'))

def around(inlet,r):
    """Broken joint sealing and leaf litter gathers on the uphill edge.
    Sample the four outer faces of a recessed inlet rather than bridging
    the water slots with a flat plane or a continuous opaque trim."""
    from seam_growth import pebble,palette
    import windfall
    skin=asphalt()
    green,lime,straw,soil,grit,moss=palette()
    setgroup('Street | Furniture','Gutters • sand in cast surrounds')
    tarmac=mat('Gully • fractured mastic','373536','gully.seal')
    iron=mat('Gully • oxidised cast surround','654330','rust')
    inletbed=mat('Gully • wet shale','47433E','gully.seal')
    for side in (-1,1):
        for edge in (0,1):
            span=.305 if not edge else .217
            w=.217 if not edge else .305
            def xy(a,b):
                u,v=(a,b*side) if not edge else (side*b,a)
                x,y,h=inlet.point(u,v)
                z=skin.height(x,y,h)
                return None if z is None else (x,y,z)
            last=None
            size=round(span*2/.00491)
            for i in range(size+1):
                a=span*(2*i/size-1)
                # A rolled, broken mastic edge. Run out underneath the
                # aggregate so a grazed edge never peels up as a thin sheet.
                ridge=.749+.368*sin(41*a)+.215*sin(92*a+.313*side)+.181*cos(179*a)
                thick=r.uniform(.009,.018)*max(.28,ridge)
                start=-.0024 if edge else .0014
                pts=[]
                peak=r.uniform(.00212,.00515)
                for d,h in ((start,.00433),(.28*thick,peak),(.69*thick,.312*peak),(thick,-.00157)):
                    p=xy(a,w+d)
                    if p is None:break
                    pts.append((*p[:2],p[2]+h+r.uniform(-.00061,.00057)))
                if len(pts)!=4:
                    last=None
                    continue
                if last and r.random()>.031:
                    for k in range(3):
                        poly=[last[k],pts[k],pts[k+1],last[k+1]]
                        if (side<0) != bool(edge):poly.reverse()
                        face(poly,inletbed if r.random()<.236 else tarmac)
                last=pts
                for k in range(r.choice([0,0,0,1,1,1,2])):
                    pos=xy(a+r.uniform(-.006,.006),w+.003+abs(r.gauss(.0,.019)))
                    if pos is None:continue
                    size0=r.uniform(.00182,.00714)
                    m=r.choice(r.choice([grit,soil,soil,(iron,)]))
                    pebble(r,(*pos[:2],pos[2]+.00083),size0,size0*r.uniform(.28,.73),m,r.uniform(.49,1.54),r.uniform(0,pi),r.randrange(4,8))
    for i in range(r.choice([0,1,2,2,3,4])):
        # Gravity and the sweep of a tyre carry things into one corner.
        a=r.uniform(.305,.44);b=-inlet.side*r.uniform(.079,.248)
        x,y,h=inlet.point(a,b)
        z=skin.height(x,y,h)
        if z is None:continue
        with frame(x,y,z+.00247,inlet.angle+r.uniform(-pi,pi),-atan(inlet.sx),atan(inlet.sy)):
            windfall.plane(r,r.uniform(.022,.053),r.random()<.61)
