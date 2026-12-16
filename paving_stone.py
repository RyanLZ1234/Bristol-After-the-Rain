"""Individual seated paviours. National Grid metres.
An old paving stone is a small rigid body, even when a taper or road camber
crosses it. Fit that local plane from the walkable surface at its corners.
Cut-outs, bed, splintered arris and clean breaks have distinct geometry.
"""
from functools import lru_cache
from math import hypot,sqrt,atan2,sin,cos,pi,dist
from random import Random
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from road_skin import clip
import parkbed
from kit import mat,setgroup,mesh,commit
import numpy as np

DOWN=Vector((0.,0.,-1.))
@lru_cache(None)
def ground_bvh(keys=('college','underfoot','deckside','paving','concrete')):
    D=parkbed.land()
    verts=[];faces=[]
    for k in keys:
        f=D[k+'F'].astype(int)+len(verts)
        faces.extend(f.tolist())
        xyz=D[k+'V']
        if k in ('paving','concrete','grass'):
            import folk
            xyz=folk.apron(xyz)
        verts.extend(xyz.tolist())
    return BVHTree.FromPolygons(verts,faces,all_triangles=True)

def level(x,y,h,keys=None,dz=.62):
    p=(ground_bvh(keys) if keys else ground_bvh()).ray_cast(Vector((x,y,h+dz)),DOWN,dz*2.)[0]
    if p is not None:return float(p.z)
    return None
def metric(ring):
    if len(ring)<3:return 0.
    x,y=ring[0]
    return sum((ax-x)*(by-y)-(ay-y)*(bx-x) for (ax,ay),(bx,by) in zip(ring[1:],ring[2:]))*.5
def clean(ring,minimum=.003):
    r=[]
    for p in ring:
        if not r or dist(p,r[-1])>minimum:r.append(p)
    if len(r)>1 and dist(r[0],r[-1])<minimum:r.pop()
    if len(r)<3:return []
    if metric(r)<0:r.reverse()
    return r
def cuts(ring):
    # Interior is the left half plane. Unit normals keep offsets in metres.
    for (x,y),(a,b) in zip(ring,ring[1:]+ring[:1]):
        w=hypot(a-x,b-y)
        if w>1e-6:yield ((y-b)/w,(a-x)/w,(x*b-a*y)/w)
def subtract(ring,tool):
    if not ring:return []
    if any(max(a*x+b*y+c for x,y in ring)<0. for a,b,c in tool):return [ring]
    out=[]
    for a,b,c in tool:
        q=clip(ring,(-a,-b,-c))
        if len(q)>2:out.append(q)
        ring=clip(ring,(a,b,c))
        if len(ring)<3:break
    return out

def stone(c):
    return mat('Exposed paviour  /  '+c,c,'foot.slab')
def sand(c):
    return mat('Bedding sand  /  '+c,c,'foot.sand')
def fracture(c):
    return mat('Broken arris  /  '+c,c,'foot.slab')

def split_stone(p,a,b,c,w,r):
    """Two matching fracture faces. Both sides use the same broken trace
    through the stone. Constrain the displacement at narrow closures."""
    rings=[clean(clip(p,(a,b,c-w))),clean(clip(p,(-a,-b,-c-w)))]
    if min(metric(q) for q in rings)<.00076:return rings
    sides=[]
    for q,j in zip(rings,(1.,-1.)):
        x0=[i for i,(x,y) in enumerate(q) if abs(x*a+y*b+c-j*w)<.00015]
        if len(x0)!=2:return rings
        i,k=x0
        if (i+1)%len(q)!=k:i,k=k,i
        t1=-q[i][0]*b+q[i][1]*a;t2=-q[k][0]*b+q[k][1]*a
        sides.append((i,t1,t2))
    start=max(min(k[1:]) for k in sides);end=min(max(k[1:]) for k in sides)
    length=end-start
    if length<.043:return rings
    # The fracture tends to jog around hard aggregate before following
    # the principal direction again. No two opposing fragments overlap.
    breaks=max(3,round(length/r.uniform(.0137,.0281)))
    walls=list(cuts(p))
    offsets=[];trend=0.
    for i in range(1,breaks):
        f=(i+r.uniform(-.31,.31))/breaks
        t=start+f*length
        x=-b*t-a*c;y=a*t-b*c
        room=min(A*x+B*y+C for A,B,C in walls)
        bound=max(0,min(room*.37,.023,length*.077,length*min(f,1-f)*.38))
        trend=trend*.78+r.uniform(-.729,.73)
        d=bound*max(-1.,min(1.,trend*.773+r.uniform(-.265,.265)))
        gap=min(max(.00038,room*.21),r.uniform(.46,1.472)*w)
        offsets.append((x+a*d,y+b*d,gap))
    for q,(idx,t1,t2),j in zip(rings,sides,(1.,-1.)):
        pivots=[(x+j*a*w,y+j*b*w) for x,y,w in offsets]
        q[idx+1:idx+1]=pivots if t2>t1 else pivots[::-1]
    return rings

class Course:
    """Input is a convex site polygon. Vertices are ordinary XY pairs.
    Walk heights can be obtained separately from the original survey datum.
    """
    def __init__(self,name,seed,keys=None):
        self.name=name
        self.key=('01  /  Terrain & streets',name)
        self.rand=Random(seed)
        self.keys=keys
        self.breaks=0;self.pieces=0;self.worn=0;self.rejected=0
        self.v=[];self.f=[];self.m=[];self.col=[];self.items=[]
        self.ledge=[fracture(h) for h in ['7A6B5B','615951','7D786E','897D69','60584A']]
        self.sides=sand('756D5B')
        self.pin=[]
        self.wet=None
        self.shelter=[]
        self.joints=[]
        self.old=set()
    def flush(self):
        if not self.f:return
        setgroup(*self.key)
        mesh(self.v,self.f,self.m)
        obj=commit(self.key)
        attr=obj.data.attributes.new('Paving / fresh face','FLOAT','POINT')
        attr.data.foreach_set('value',np.asarray(self.col,dtype='f'))
        attr=obj.data.attributes.new('Paving / shelter','FLOAT','POINT')
        attr.data.foreach_set('value',np.asarray(self.shelter,dtype='f'))
        self.shelter.clear()
        if self.old:
            attr=obj.data.attributes.new('Paving / weathered edge','FLOAT','POINT')
            attr.data.foreach_set('value',np.asarray(self.joints,dtype='f'))
            self.joints.clear()
        obj['Sett count']=len(self.items)
        obj['Paving method']='Fitted solids with a chipped leading arris'
        self.v.clear();self.m.clear();self.f.clear();self.col.clear();self.items.clear()
        return obj
    def finish(self):
        self.flush()
        print('Stone course',self.name,self.pieces,'fragments,',self.breaks,'cracked,',
              self.worn,'spalled,',self.rejected,'rejected',flush=True)
    def put(self,ring,h,m,z=.0085,weather=.16,split=.024,mark=None,flag=False,lean=1.):
        p=clean(ring)
        if len(p)<3 or metric(p)<.00027:return
        r=self.rand
        if split>0. and metric(p)>.0031 and r.random()<split:
            # Break into two real stones. The narrow opening varies in
            # width. One side may have settled since the original fracture.
            cx=sum(x for x,y in p)/len(p);cy=sum(y for x,y in p)/len(p)
            ang=r.random()*pi
            a=sin(ang);b=cos(ang);c=-a*cx-b*cy+r.uniform(-.022,.022)
            w=r.uniform(.00047,.00159)
            ring1,ring2=split_stone(p,a,b,c,w,r)
            if min(metric(ring1),metric(ring2))>.00082:
                self.breaks+=1
                self.put(ring1,h,m,z,.73,0.,mark,flag,lean)
                self.put(ring2,h,m,z+r.uniform(-.0031,.0014),.72,0.,mark,flag,lean)
                return
        if len(self.f)>45600:self.flush()
        n=len(p);cx=sum(x for x,y in p)/n;cy=sum(y for x,y in p)/n
        base=level(cx,cy,h,self.keys)
        if base is None:
            print('Missing slab substrate',self.name,round(cx,4),round(cy,4),flush=True)
            self.rejected+=1
            return
        # Fit an affine plane in local centimetres, making no assumption
        # that the room floor and both ends of a long flag are at one AOD.
        XX=XY=YY=XZ=YZ=0.
        samples=[]
        for x,y in p:
            u,v=x-cx,y-cy;xz=level(x,y,h,self.keys)
            if xz is None:xz=level(x-u*.093,y-v*.093,h,self.keys)
            if xz is None or abs(xz-base)>.17:xz=base
            samples.append(xz)
            XX+=u*u;XY+=u*v;YY+=v*v;XZ+=u*(xz-base);YZ+=v*(xz-base)
        det=XX*YY-XY*XY
        ax=(XZ*YY-XY*YZ)/det if det>1e-12 else 0.
        ay=(YZ*XX-XY*XZ)/det if det>1e-12 else 0.
        # The small setts in the splayed gate return climb both the road
        # grade and the dropped crossing. Its short wing reaches 28%.
        if hypot(ax,ay)>.307:
            print('Slab slope',self.name,round(cx,4),round(cy,4),round(hypot(ax,ay),3),round(metric(p),5),flush=True)
            self.rejected+=1
            return
        sector=1. if not flag else .515
        tilt=(.0042 if r.random()<.949 else .0131)*sector*lean
        ax+=r.uniform(-tilt,tilt);ay+=r.uniform(-tilt,tilt)
        # A rigid stone may sink millimetres in sand. Never hang above
        # the pavement or let the packing plane poke through the centre.
        def surface(x,y):return base+ax*(x-cx)+ay*(y-cy)
        errors=[u-surface(*v) for u,v in zip(samples,p)]
        residual=max(errors)
        # Restrict exceptional transitions at dropped crossings and
        # access covers. A steep ramp meeting a flat land can otherwise
        # leave the board above its neighbours or expose a paper edge
        # where the underlying sand rises through a thin closure.
        follow=max(errors)> .0061 or min(errors)<-.0065
        z+=r.uniform(-.00119,.00127)*lean
        z=max(z,.0032+residual)
        z=min(.01461,z)
        def place(x,y,off=0.):
            H=surface(x,y)+z
            if follow:
                support=level(x,y,h,self.keys)
                if support is not None and abs(support-H)<.122:
                    H=max(support+.00469,min(H,support+.01067))
            return (x,y,H+off)
        perimeter=[]
        def add(x,y,chip=0.):
            if not perimeter or hypot(x-perimeter[-1][0],y-perimeter[-1][1])>.00155:
                perimeter.append((x,y,chip))
        # Abrasion at corners interrupts sharp outlines. A few exposed
        # edges lose a larger and often asymmetrical flake.
        damaged=r.random()<weather*(.617 if flag else .653)
        corner=r.randrange(n) if damaged else -1
        if damaged:self.worn+=1
        for i,(x,y) in enumerate(p):
            u,v=p[i-1];a,b=p[(i+1)%n]
            u-=x;v-=y;a-=x;b-=y
            w=hypot(u,v);t=hypot(a,b)
            if min(w,t)<.003:continue
            u/=w;v/=w;a/=t;b/=t
            if min(w,t)<.041:
                add(x,y,.251 if corner==i else 0.)
            elif i==corner:
                # Several generations of local spall. Alternate a shallow
                # grazing scar, a rounded nick and a larger torn corner.
                span=r.uniform(.009,.029 if not flag else .058)
                left=min(w*.29,span*r.uniform(.48,1.23))
                right=min(t*.29,span*r.uniform(.47,1.076))
                exponent=r.uniform(.72,1.57);L=r.randint(4,8)
                for k in range(L+1):
                    f=k/L
                    H=(sin(f*pi)**.64)
                    l=left*(1-f)**exponent*(1.+H*r.uniform(-.26,.27))
                    e=right*f**exponent*(1.+H*r.uniform(-.26,.27))
                    add(x+u*l+a*e,y+v*l+b*e,.086+H*r.uniform(.37,.977))
            elif (flag and t>.2) or r.random()<.29:
                width=min(w*.21,t*.21,r.uniform(.0018,.0067))
                add(x+u*width,y+v*width)
                add(x+a*width,y+b*width)
            else:add(x,y)
            if t>.091 and (r.random()<weather*.185 or (flag and r.random()<.032)):
                s=t*r.uniform(.253,.747)
                pitch=min(t*.128,r.uniform(.008,.043),t-s-.029)
                if pitch<.006:continue
                depth=pitch*r.uniform(.086,.49);nicks=r.randint(5,10)
                shift=r.uniform(-.31,.31)
                for k in range(nicks+1):
                    f=k/nicks;u=2*f-1.
                    f+=shift*f*(1.-f)
                    fade=sin(pi*f)**.62
                    v=fade*r.uniform(.39,1.167)
                    add(x+a*(s+u*pitch)-b*v*depth,y+b*(s+u*pitch)+a*v*depth,fade*r.uniform(.15,1.156))
        if len(perimeter)<3:return
        if dist(perimeter[0][:2],perimeter[-1][:2])<.00112:perimeter.pop()
        if len(perimeter)<3:return
        self._body(perimeter,m,place,cx,cy,mark,flag)
        self.pieces+=1

    def _body(self,ring,m,place,cx,cy,mark,flag):
        i0=len(self.v);n=len(ring);r=self.rand
        rim=r.uniform(.00239,.00571 if flag else .00329)
        fresh=r.choice(self.ledge)
        for x,y,h in ring:
            self.shelter.extend([self.wet(x,y) if self.wet else .12]*3)
            w=dist((x,y),(cx,cy))
            scale=min(.221,rim*(r.uniform(.752,1.119)+.815*h)/max(.001,w))
            z=-r.uniform(.00001,.00047)-.00263*h
            self.v.extend([place(x,y,-.029 if not flag else -.051),
                           place(x,y,z-rim*(.81+.691*h)),
                           place(x+(cx-x)*scale,y+(cy-y)*scale,z)])
            self.col.extend([0.,.19*r.random(),.8+h*.16+r.uniform(.009,.126)])
        self.f.append(tuple(i0+i*3 for i in reversed(range(n))))
        self.m.append(self.sides)
        for i in range(n):
            j=(i+1)%n
            a=i0+i*3;b=i0+j*3
            self.f.extend([(a,b,b+1,a+1),(a+1,b+1,b+2,a+2)])
            self.m.extend([self.sides,fresh if ring[i][2]+ring[j][2]>.62 else m])
        edge=[i0+3*i+2 for i in range(n)]
        if self.old:
            # Moss belongs at the lifted edge of particular stones. Keep
            # the field in metres, with a separate shoulder around every
            # fitted polygon. Do not bridge a re-entrant broken corner.
            band=m in self.old
            for i in range(n):
                if not band:break
                p=self.v[edge[i]];q=self.v[edge[(i+1)%n]]
                if (q[0]-p[0])*(cy-p[1])<(q[1]-p[1])*(cx-p[0]):
                    band=False
            self.joints.extend(([.226,.911,1.] if band else [0.]*3)*n)
            if band:
                L=len(self.v)
                for i,a in enumerate(edge):
                    x,y,Z=self.v[a]
                    d=min(.206,.0199/max(.001,dist((x,y),(cx,cy))))
                    self.v.append(place(x+(cx-x)*d,y+(cy-y)*d))
                    self.joints.append(.0)
                    self.shelter.append(self.shelter[a])
                    self.col.append(.961)
                    j=(i+1)%n
                    self.f.append((a,edge[j],L+j,L+i))
                    self.m.append(m)
                edge=list(range(L,L+n))
        self.f.append(tuple(edge))
        self.m.append(m)
        self.items.append(i0)
        if mark is not None:mark(place(cx,cy),ring,place)
