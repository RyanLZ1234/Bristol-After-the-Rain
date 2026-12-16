"""Fry, Woodland Road, University Road. Transverse walls and garden edges."""
from campus_masonry import *
from north_street import through,TOWN,road_z
from north_course import route
from north_gardens import plant,instance,branch,leaves,bark,GARDEN,hedge_piece
import kit
from mathutils import Vector
from north_domain import gardens
from north_furniture import indoors
slats=colours('Garden / wet slats','675444 867459 807154 74634F 564C34','trim')
walling=m('Fry / weathered retaining wall','88725D','stone.pennant')
blackplate=m('Fry / slate direction panel','252829','iron')
drip=m('Fry / wall line','4B4133','stone.soiled')

def at(c,s,d,lift=0):
    x,y,z=c.here(s,d)
    return (x,y,z+lift)

def return_wall(c,s0,s1,d0,d1,height,r,rail=0,step=.67):
    # Top of flags is nominally 8 mm above the survey skin. Keep pickets
    # on the cap, not on the lower garden terrain.
    n=max(1,ceil(hypot(s0-s1,d0-d1)/step))
    path=[]
    for t in np.linspace(0,1,n+1):
        s=s0+t*(s1-s0);d=d0+t*(d1-d0)
        x,y,z=at(c,s,d)
        h=c.at(s)[2]-.054+.152+height
        path.append((x,y,min(z,h-height)-.747,h))
    for i,(a,b) in enumerate(zip(path,path[1:])):
        wall_run(a,b,.343,walling,sill,.119)
        z=a[3];h=b[3]
        w=dist(a[:2],b[:2])
        with frame(*a[:2],0,atan2(b[1]-a[1],b[0]-a[0])):
            # Softened individual coping joints and moss below the drip.
            width=.205
            seam_width=.007
            for side in (-1,1):
                along0=side*.201
                beam((.004,along0,z+.041),(w-.005,along0,h+.041),.012,drip,5)
                if r.random()<.53:
                    for j in range(r.randrange(1,6)):
                        u=r.uniform(0,w)
                        branch(u,side*r.uniform(.162,.191),z+(h-z)*u/w-height+.021,
                               r,leaves[1:6],r.uniform(.135,.347))
            box(.001,0,z+.12,seam_width,.411,.0023,crust)
        if rail:
            guard((*a[:2],z+.103),(*b[:2],h+.103),rail,.0128,.121)
            if i%2==0:
                cyl(*a[:2],z+rail*.5+.155,.033,rail+.117,edge,9)
                sphere(*a[:2],z+rail+.22,.049,.05,.058,edge,8,4)

def wood_fence(c,L,R,D,H,r,railed=False):
    n=max(1,round((R-L)/(1.63 if railed else 1.728)))
    pts=[at(c,s,D,-.066)for s in np.linspace(L,R,n+1)]
    for p in pts:
        with frame(*p):box(0,0,H*.39,.104,.104,H*1.32,r.choice(slats))
    for a,b in zip(pts,pts[1:]):
        for h in ([.85] if railed else [.25,.794]):
            beam((*a[:2],a[2]+H*h),(*b[:2],b[2]+H*h),.058,r.choice(slats),4)
        if railed:continue
        for t in np.linspace(.062,.942,11):
            x,y,z=np.array(a)*(1-t)+np.array(b)*t
            h=H*r.uniform(.971,1.046)
            with frame(x,y,z,atan2(b[1]-a[1],b[0]-a[0])):
                box(0,0,.494*h,.117,.059,h,r.choice(slats))
                for j in [.248,.791]:sphere(0,.034,H*j,.009,.009,.009,iron,6,4)

def fringes(r):
    pool={}
    u=route('University Road');w=route('Woodland Road')
    for c,s0,s1,d0,d1,l,h,n in [(u,164,182,7.698,8.57,.51,.98,29),
                               (u,189.7,193.,7.05,7.844,.61,.997,11),
                               (u,199.8,209,7.253,8.335,.71,1.027,17),
                               (w,101,105,7.72,8.66,.44,.75,8),
                               (w,121.94,128.7,7.56,8.277,.519,1.,17),
                               (w,141,146.22,7.42,8.51,.417,.91,12),
                               (w,72.1,123,-9.881,-8.135,.581,1.166,83)]:
        for j in range(n):
            s=r.uniform(s0,s1);d=r.uniform(d0,d1)
            x,y,z=c.here(s,d)
            if road_z(x,y)!=None or indoors(x,y):continue
            k=r.choice([0,1,2,2,4,5,6]);w0=r.uniform(l,h)
            instance(pool,k,'West campus / verge %02d'%k,(x,y,z-.021),
                (w0,w0*r.uniform(.83,1.08),w0*r.uniform(.736,1.039)),r.random()*tau,
                lambda:plant(k,Random(5113+k)))
    setgroup(GARDEN,'Fry / wood path rails')
    wood_fence(u,164.388,182.413,6.269,.644,r,True)
    wood_fence(u,189.391,193.213,6.467,.65,r,True)
    wood_fence(w,130.125,143.783,7.953,1.57,r)
    with frame(*w.here(134.519,7.901),w.yaw(134.519)):
        box(0,.047,1.163,1.174,.053,.563,greenboard)
        with frame(0,.078,1.161,pi):label('UNIVERSITY OF BRISTOL',0,-.011,0,.061,paper,0,.999,'Sans')

greenboard=m('Fry / works entrance','446741','paint')
def steps_and_rails(r):
    c=route('Woodland Road')
    setgroup(TOWN,'Woodland / return walls and lower court')
    for a,b,d,l,h,rail in [
            (73.32,75.972,7.01,6.959,.429,0),
            (75.972,76.162,6.959,7.29,.429,0),
            (80.473,83.337,7.201,6.96,.507,0),
            (83.337,83.429,6.96,7.441,.507,0),
            (84.071,88.089,6.979,6.879,.381,0),
            (88.089,91.681,6.879,6.993,.517,0),
            (91.681,92.327,6.993,7.19,.517,0),
            (92.327,101.146,7.041,6.89,.483,.799),
            (101.146,102.12,6.89,9.64,.483,.799),
            (58.88,56.422,7.096,7.124,.56,0),
            (52.233,43.089,7.034,7.039,.868,0)]:
        return_wall(c,a,b,d,l,h,r,rail)
    # Downhill sign and rail along the original stone retaining wall, kept
    # in two pieces where the actual entrance opens into the side court.
    for a,b in ((60.219,64.36),(64.36,68.732),(68.732,73.243)):
        p=at(c,a,7.198,.517);q=at(c,b,7.108,.517)
        guard(p,q,.76,.013,.127)
    for s,d in ((58.383,7.043),(73.021,7.027)):
        with frame(*c.here(s,d),c.yaw(s)+pi):
            box(0,0,.966,1.033,.051,.519,blackplate)
            label('Fry Building',0,-.033,1.038,.126,paper,0,.908,'Sans')
            label('School of Mathematics',0,-.038,.865,.069,paper,0,.91,'Sans')
            for x in (-.413,.413):box(x,.046,.673,.053,.051,.206,strap)
    for j in range(5):
        s=54.892-.752*j;d=8.867+j*1.199
        x,y,z=c.here(s,d)
        if indoors(x,y):continue
        cyl(x,y,z+.42,.049,.986,zinc,10)
        cyl(x,y,z+.737,.049,.071,strap,10)
        cyl(x,y,z+.916,.051,.033,chrome,10)
    for a,b in [((76.141,7.803),(77.071,6.928)),((78.793,7.983),(79.67,7.026))]:
        h=c.at(a[0])[2]+.151
        A=at(c,*a);B=at(c,*b)
        if dist(A,B)<.04:continue
        for p in [A,B]:
            cyl(*p[:2],p[2]+.484,.022,1.116,edge,10)
            cyl(*p[:2],p[2]+.038,.06,.084,iron,10)
        guard(A,B,.953,.012,.131,edge)
        beam((*A[:2],A[2]+.962),(*B[:2],B[2]+.962),.031,edge,9)

def drift():
    # The large majority of fallen leaves get caught by the kerb face.
    # Support each contour and rib on the *built* sett or flag.
    from channel_stone import fallen as deposit
    from hill_paving import FIELDS
    r=Random(553691);c=route('Woodland Road')
    for tag,n,band0 in [(0,327,(.067,.239)),(1,108,(.236,1.729)),(2,47,(.29,1.721))]:
        keep=[]
        for j in range(n):
            s=r.choice((r.gauss(125.17,9.087),r.gauss(96.1,7.98),r.uniform(24,155)))
            if s>157.7:continue
            d=r.uniform(*band0)
            if tag==0 and not any(a<s<b for a,b in [(11,51),(59,116),(125,138),(148,159)]):continue
            sign=-1 if tag==2 else 1
            x,y,z=c.here(s,(4.43+(-d if tag==0 else d))*sign)
            if tag==0 and (road_z(x,y)==None or road_z(*c.world((s,4.612))[:2])!=None):continue
            if tag and road_z(x,y)!=None:continue
            keep.append((x,y,z,r.random()*tau,r.uniform(.031,.072),r.random()<.519))
        deposit('University hill paving / '+FIELDS[tag][0],('asphalt',) if not tag else ('concrete','paving'),keep,903+tag)
        kit.flush()

def build():
    r=Random(787013)
    steps_and_rails(r)
    fringes(r)
    drift()
