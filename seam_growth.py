"""Opportunistic growth and fines at real joints. All dimensions in m.
Per-course seeds are intentionally separate from masonry and from pedestrians.
Each tuft starts inside a joint. Detritus follows the edge of the same chipped
stone as the roots, without a second scatter across the flag centres.
"""
from math import hypot,sin,cos,tau,atan2,pi,dist
from random import Random
from kit import mat,mesh,frame,setgroup,beam
from functools import lru_cache

@lru_cache(None)
def palette():
    def colours(key,codes,kind='matte'):
        return tuple(mat(key+'  /  '+h,h,kind) for h in codes.split())
    return (colours('Groundsel','5F7131 52662E 628044 46562B 617531 708546 7F8B39 789042 526328','leaf'),
          colours('Winter bent','7B8D3E 839A40 97A446 92A459 B0AE62 8F9545','leaf'),
          colours('Chaff','B59858 AC9556 A1884C 857038 745C34 786342','leaf'),
          colours('Compressed dirt','5A503F 534536 483F31 635D4A 3D392B 756849 625844','soil'),
          colours('Coping grit','ABA493 918C79 71614B 544739 403A30 342D23 7D7260 655747 463C36'),
          colours('Pavement moss','4C522A 3F4628 625F31 59622E 4E5B2A 4C4726','soil'))
def pebble(r,p,a,h,m,aspect=1.,angle=0.,n=5):
    """Small truncated stone embedded in the bedding."""
    x,y,z=p;b=a*aspect
    v=[];f=[]
    for i in range(n):
        t=(i+r.random()*.42)*tau/n
        u=a*cos(t)*r.uniform(.69,1.16)
        w=b*sin(t)*r.uniform(.79,1.13)
        dx=u*cos(angle)-w*sin(angle);dy=u*sin(angle)+w*cos(angle)
        fac=r.uniform(.29,.94)
        v.extend([(x+dx,y+dy,z-h*.34),(x+dx*fac,y+dy*fac,z+h*r.uniform(.53,1.06))])
        j=i*2;k=(j+2)%(n*2)
        f.append((j,k,k+1,j+1))
    f.extend([tuple(range(1,n*2,2)),tuple(range(n*2-2,-1,-2))])
    mesh(v,f,m)
def herb(r,p,scale=1.,turn=0.,rich=False,lean=0.):
    """Narrow drooping blades or a low rosette with irregularly lobed leaves.
    With a wall present, local +Y is the outer face of the wall."""
    green,lime,straw,soil,grit,moss=palette()
    with frame(*p,turn):
        root=r.choice(green);fresh=r.choice(lime);old=r.choice(straw)
        variety=r.random()
        rosette=variety<(.58 if rich else .447)
        longleaf=variety<.211
        matted=variety>.763
        n=(r.randrange(4,11) if longleaf else r.randrange(6,16)) if rosette else r.randrange(6,26)
        start=r.random()*tau
        # Regional gusts and trampling lean whole tufts, with dense
        # grass running along the joint rather than a circular fan.
        wind=r.uniform(.047,.36) if not matted else r.uniform(.37,.798)
        bearing=turn-(.92+.63*sin(p[0]+p[1]))+r.uniform(-.4,.4)
        reach=r.uniform(.719,1.156)*(.61 if longleaf else 1.)
        broad=r.uniform(.679,1.411)
        spread=scale*r.uniform(.003,.019) if not rosette else .00154
        for i in range(n):
            # Spiral phyllotaxis, with the wide outer leaves bending down.
            f=i/n;theta=start+2.39996*i+r.uniform(-.214,.214)
            u=cos(theta);v=sin(theta)
            if lean:
                theta=atan2(v+lean,u);u=cos(theta);v=sin(theta)
            w=scale*r.uniform(.78,1.167)
            height=w*(.029+.054*f if not rosette else .013+.027*f)
            length=w*(.048-.039*f if not rosette else .054-.038*f)
            height*=reach*(.627 if matted else 1.)
            length*=1.+wind*.639
            curl=r.uniform(-.479,.442)*length
            width=w*r.uniform(.0034,.0062) if rosette else w*r.uniform(.00079,.00191)
            side=r.uniform(-.38,.52)
            width*=broad*(1.49 if longleaf else 1.)
            base=(r.uniform(-spread,spread),r.uniform(-.0022,.0022))
            m=r.choice(green) if r.random()<.41 else root
            brown=i<3 and r.random()<.36
            end=old if brown or r.random()<.13 else (fresh if not rosette or f>.62 else m)
            levels=([(0.,.12),(.22,.21),(.39,.86),(.42,.51),(.63,1.03),(.68,.71),(.85,.881),(1.,.053)]
                    if rosette else [(0,.34),(.27,1.01),(.53,.914),(.764,.696),(.91,.424),(1.,.043)])
            if longleaf:
                levels=[(.0,.148),(.16,.231),(.334,.773),(.56,1.),(.711,.922),(.834,.671),(.968,.369),(1.,.067)]
            vert=[];face=[];col=[]
            for j,(t,ww) in enumerate(levels):
                d=length*t**(1.27 if rosette else 1.49)
                bend=curl*t*t
                xx=base[0]+u*d-v*bend;yy=base[1]+v*d+u*bend
                sweep=wind*height*t**1.89
                xx+=sweep*cos(bearing);yy-=sweep*sin(bearing)
                zz=(height*t+length*(.326+wind*.204)*sin(pi*t)-.0024*(1.-t))
                if brown:zz*=.537
                ww*=width*(.97+.156*sin(41.1*t+start+i))
                twist=side+(.221 if rosette else .671)*sin(4.2*t+i+side)
                vert.append((xx+v*ww,yy-u*ww,zz+twist*ww))
                vert.append((xx,yy,zz+ww*(.22 if rosette else -.411)))
                vert.append((xx-v*ww,yy+u*ww,zz-twist*ww))
                if j:
                    n0=3
                    for k in range(n0-1):
                        q=(j-1)*n0+k
                        face.append((q,q+n0,q+n0+1,q+1))
                        col.append(end if t>.842 or brown else m)
            mesh(vert,face,col)
        if rich and r.random()<.3:
            # A bent flowering stem, with two loose spikelets, or spent buds.
            for i in range(r.randrange(1,4)):
                u=scale*r.uniform(-.032,.043);v=scale*r.uniform(-.017,.040)
                h=r.uniform(.071,.132)*scale
                head=(u,v,h)
                beam((0,0,-.001),(.262*u,.353*v,.589*h),.00064,root,4,.00051)
                beam((.262*u,.353*v,.589*h),head,.00049,fresh,4,.00033)
                for j in range(4):
                    a=j*.005
                    x,y=u+v*.061*j,v+u*.074*j
                    beam((x,y,h+a),(x+v*.055,y+u*.071,h+a+.0064),.00117,
                         old if j==3 else fresh,4,.00042)
def drift(r,p,turn=0.,scale=1.,mould=False):
    """Pockets of finer grit and algae, resting partly in an open joint."""
    green,lime,straw,soil,grit,moss=palette()
    x,y,z=p;c=cos(turn);s=sin(turn)
    for i in range(r.randrange(4,13)):
        u=r.gauss(.0,.025)*scale;v=r.gauss(.0,.0039)*scale
        a=r.uniform(.0015,.0086)*scale
        m=r.choice(moss if mould else (grit if r.random()<.45 else soil))
        pebble(r,(x+u*c-s*v,y+s*u+c*v,z-.00128),a,a*r.uniform(.46,.963),
               m,r.uniform(.426,.932),turn,r.randrange(4,7))

def root_line(x,y,z,a,size,dx=0.,dy=0.):
    """A split in the jointing sand, opened locally by a plant.
    The edge of each clump tapers into the gap between the chamfers.
    Use the actual walking surface of the individual flag here.
    """
    r=Random(round((x*71+y*379+z*179)*86239))
    *_,soil,grit,moss=palette()
    with frame(x,y,z,a,-atan2(dx,1.),atan2(dy,1.)):
        L=r.uniform(.037,.106)*size
        T=L*r.uniform(.47,1.26)
        w=r.uniform(.00419,.00796)*size+.00078
        V=[];F=[];tint=[]
        for k in range(-8,9):
            u=(T if k>0 else L)*k/8
            depth=1.-abs(k/8)**1.25
            width=w*(.171+.932*depth)*r.uniform(.49,1.42)
            d=r.uniform(-.0006,.00067)
            h=.00363*depth+r.uniform(-.00072,.00032)
            V.extend([(u,d-width,-.00281),(u,d-width*.52,h-.00043),
                      (u,d+width*.41,h),(u,d+width,-.00224)])
            if k>-8:
                for j in range(3):
                    n=len(V)-8+j
                    F.append((n,n+4,n+5,n+1))
                    tint.append(r.choice(soil if j!=1 or r.random()<.382 else moss))
        mesh(V,F,tint)
        # A small fan of washed-out fines caught at the root. Carry the
        # mound onto the adjacent face and turn it down into the flag,
        # following the actual gradient of that stone on both axes.
        for k in range(r.randrange(24,52)):
            u=r.uniform(-L,T)*r.uniform(.12,1.)
            v=r.gauss(.0001,.00831)*size
            q=r.uniform(.00098,.00547)*size+.00051
            pebble(r,(u,v,-.00052),q,q*r.uniform(.563,1.12),
                   r.choice(grit if r.random()<.326 else soil+moss),r.uniform(.382,.942),0.,6)

class Colony:
    def __init__(self,name,seed,keys=None,exposure=None):
        self.name=name;self.r=Random(seed)
        self.keys=keys;self.wet=exposure
        self.patches=[];self.fill=[];self.count=0
    def look(self,centre,ring,plane):
        from paving_stone import level
        r=self.r
        x,y,z=centre
        # Deposits are spatially correlated. Avoid salt-and-pepper sprouts.
        shelter=(self.wet(x,y) if self.wet else .29)
        wet=max(0.,min(1.,shelter*(.93+.55*cos(2.731*x-1.42*y)+.354*sin(.37*x+4.52*y))))
        for a,b in zip(ring,ring[1:]+ring[:1]):
            dx=b[0]-a[0];dy=b[1]-a[1];L=hypot(dx,dy)
            if L<.011:continue
            chip=max(a[2],b[2])
            growth=(.0017+wet*wet*.316+wet*chip*.381)
            herbChance=r.random()<L*growth
            driftChance=herbChance or r.random()<L*(.073+wet*.823+chip*.724)
            fillChance=r.random()<.854+wet*.11+chip*.286
            if not (driftChance or fillChance):continue
            u=dx/L;v=dy/L
            d=.00177
            x0=a[0]+v*d;y0=a[1]-u*d
            t=r.uniform(.071,.933)*L
            X=x0+t*u;Y=y0+t*v
            h=level(X,Y,z,self.keys,dz=.235)
            if h is None or abs(h-z)>.099:continue
            if driftChance:
                # Resolve slope once, in seam coordinates. A root fan
                # laid horizontally on this hill cuts cleanly into stone.
                cap=plane(X,Y)[2]
                ds=(plane(X+.012*u,Y+.012*v)[2]-cap)/.012
                dt=(plane(X-.012*v,Y+.012*u)[2]-cap)/.012
                self.patches.append((X,Y,h+.00384,atan2(v,u),herbChance,wet,chip,cap,ds,dt))
            if fillChance:
                m,n=sorted([r.uniform(.004,.093),r.uniform(.806,.999)])
                if chip>.38:m,n=.0,1.
                span=(n-m)*L
                if span<.012:continue
                stripe=[]
                # Bedding rises almost to the chamfer of the actual stone.
                # Its crest tracks the solid, not a constant global offset.
                recess=r.uniform(.00138,.00376)
                count=max(2,round(span/.048))
                for i in range(count+1):
                    f=i/count
                    xx=x0+L*u*(m+(n-m)*f);yy=y0+L*v*(m+(n-m)*f)
                    hh=level(xx,yy,z,self.keys,dz=.32)
                    if hh is None:break
                    rise=plane(xx,yy)[2]-hh
                    top=max(.00186,min(.0092,rise-recess+r.uniform(-.0007,.00053)))
                    stripe.append((xx,yy,hh,top,r.uniform(.0034,.00576)+.00731*chip))
                if len(stripe)>1:self.fill.append((stripe,u,v,wet))
    def build(self):
        r=self.r
        *_,soil,grit,moss=palette()
        setgroup('Street | Furniture','Jointing  /  '+self.name)
        for stripe,u,v,wet in self.fill:
            m=r.choice(moss if wet>.426 and r.random()<.43 else soil if r.random()<.73 else grit[2:])
            pts=[];faces=[]
            for i,(x,y,h,rise,w) in enumerate(stripe):
                pts.extend([(x-v*w,y+u*w,h+.0001),(x-v*w*.367,y+u*w*.367,h+rise-.00021),
                            (x+v*w*.438,y-u*w*.438,h+rise),(x+v*w,y-u*w,h+.0001)])
                if i:
                    j=4*i-4
                    faces.extend([(k,k+1,k+5,k+4) for k in range(j,j+3)])
            mesh(pts,faces,m)
        setgroup('Street | Furniture','Pavement flora and fines  /  '+self.name)
        for x,y,h,a,sprout,wet,chip,flag,ds,dt in self.patches:
            scale=r.uniform(.449,.924)*(.75+chip*.36+wet*.37)
            drift(r,(x,y,h),a,scale,wet>.418 or sprout)
            if sprout:
                root_line(x,y,flag,a,max(.83,scale),ds,dt)
                herb(r,(x,y,flag-.00127),scale*1.179,a,wet>.478)
                self.count+=1
        print('Pavement joints',self.name,len(self.fill),'deposits,',len(self.patches),'drifts,',self.count,'tufts',flush=True)
