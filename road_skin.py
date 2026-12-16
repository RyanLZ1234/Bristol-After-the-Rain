"""Editable road inlays, metres. The existing raised deck is authoritative.

Clip each strip, stencil or patch against the triangles of the actual street.
All generated vertices are evaluated on their supporting triangle, including
when a dash crosses the diagonal of a very coarse sloping patch. Nothing is
rasterised to a backdrop. Supports bridge decks above another road.
"""
from collections import defaultdict,Counter
from math import floor,ceil,hypot,dist
from functools import lru_cache
from bisect import bisect_right
import numpy as np
from road_section import world,local,route
import parkbed

# Distinct levels allow the base course to show through gaps in the paint.
COURSE=.00071
FILM=.00163
STUD=.00524
GRID=3.25
def signed(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def box2(p):
    x,y=zip(*[(a[0],a[1]) for a in p])
    return min(x),min(y),max(x),max(y)
def bins(b):
    x0,y0,x1,y1=b
    for j in range(floor(y0/GRID),floor(y1/GRID)+1):
        for i in range(floor(x0/GRID),floor(x1/GRID)+1):
            yield i,j
def clip(poly,line):
    a,b,c=line
    prev=poly[-1]
    v=a*prev[0]+b*prev[1]+c
    out=[]
    for p in poly:
        t=a*p[0]+b*p[1]+c
        if (v<0)!=(t<0):
            k=v/(v-t)
            out.append(tuple(x+k*(y-x) for x,y in zip(prev,p)))
        if t>=0:out.append(p)
        v=t;prev=p
    return out

class Street:
    def __init__(self,keys):
        surf=parkbed.land()
        self.grid=defaultdict(list)
        self.tris=[]
        for name in keys:
            v=surf[name+'V'];f=surf[name+'F']
            for a,b,c in v[f].tolist():
                det=signed(a,b,c)
                if abs(det)<1e-10:continue
                if det<0:b,c=c,b;det=-det
                rect=box2((a,b,c))
                # Plane and consistently oriented half planes.
                U=((b[2]-a[2])*(c[1]-a[1])-(c[2]-a[2])*(b[1]-a[1]))/det
                V=((c[2]-a[2])*(b[0]-a[0])-(b[2]-a[2])*(c[0]-a[0]))/det
                H=a[2]-U*a[0]-V*a[1]
                cuts=tuple((p[1]-q[1],q[0]-p[0],p[0]*q[1]-q[0]*p[1]) for p,q in ((a,b),(b,c),(c,a)))
                j=len(self.tris)
                self.tris.append((*rect,U,V,H,cuts))
                for key in bins(rect):self.grid[key].append(j)
    def shapes(self,xy,z,lift):
        x0,y0,x1,y1=box2(xy)
        visited=set()
        for cell in bins((x0,y0,x1,y1)):
            for index in self.grid.get(cell,()):
                if index in visited:continue
                visited.add(index)
                w,s,e,n,u,v,h,cuts=self.tris[index]
                if x0>e or x1<w or y0>n or y1<s:continue
                if abs(xy[0][0]*u+xy[0][1]*v+h-z)>1.55:continue
                poly=xy
                for cut in cuts:
                    poly=clip(poly,cut)
                    if len(poly)<3:break
                if len(poly)<3:continue
                yield [(x,y,x*u+y*v+h+lift,k) for x,y,k in poly]
    def height(self,x,y,z):
        for idx in self.grid.get((floor(x/GRID),floor(y/GRID)),()):
            w,s,e,n,u,v,h,cuts=self.tris[idx]
            if w<=x<=e and s<=y<=n and all(a*x+b*y+c>=-1.e-8 for a,b,c in cuts):
                value=u*x+v*y+h
                if abs(value-z)<1.55:return value
        return None

@lru_cache(None)
def asphalt():return Street(('asphalt','deck'))
@lru_cache(None)
def footway():return Street(('paving','college','deckside','concrete'))
@lru_cache(8192)
def edge(s,side):
    # First break in the main carriageway. Pass a profile instead across
    # side roads where the lanes turn away from the reference axis.
    surf=asphalt()
    x,y,z=world(s,0);u,v,_=world(s,side);u-=x;v-=y
    def exists(d):return surf.height(x+u*d,y+v*d,z) is not None
    a=0.
    for i in range(1,33):
        b=i*.5
        if not exists(b):break
        a=b
    for _ in range(10):
        m=(a+b)*.5
        if exists(m):a=m
        else:b=m
    return a*side

def interpolate(nodes,x,soft=True):
    i=bisect_right(nodes,(x,float('inf')))
    if not i:return nodes[0][1]
    if i==len(nodes):return nodes[-1][1]
    a,b=nodes[i-1];c,d=nodes[i]
    t=(x-a)/(c-a)
    if not soft:return b+(d-b)*t
    # Monotone Hermite. Avoid overshoot across a taper or parking return.
    def tangent(i):
        if not i:return (nodes[1][1]-nodes[0][1])/(nodes[1][0]-nodes[0][0])
        if i==len(nodes)-1:return (nodes[i][1]-nodes[i-1][1])/(nodes[i][0]-nodes[i-1][0])
        p,q=nodes[i-1];r,y=nodes[i];s,z=nodes[i+1]
        A=(y-q)/(r-p);B=(z-y)/(s-r)
        return 0. if A*B<=0 else 2*A*B/(A+B)
    return (b+(d-b)*t*t*(3-2*t)+t*(1-t)*(c-a)*((1-t)*tangent(i-1)-t*tangent(i)))
def profile(*rows,smooth=True):
    assert all(b[0]>a[0] for a,b in zip(rows,rows[1:]))
    return lambda x:interpolate(rows,x,smooth)
def scale(q,s):
    return q(s) if callable(q) else q
def plus(q,delta):
    return lambda s:scale(q,s)+scale(delta,s)
def line(a,b,offset,step=.53):
    n=max(1,ceil(abs(a-b)/step))
    return [(x,scale(offset,x)) for x in (a+(b-a)*i/n for i in range(n+1))]
def broken(a,b,on,gap,start=0.,last=.075):
    sign=1 if b>a else -1
    t=start
    while t<abs(b-a)-last:
        yield (a+sign*t,a+sign*min(t+on,abs(b-a)))
        t+=on+gap

def sd(p):return world(*p)
def at(p):return p
def rounded(s,d,radius=3.6):
    # Suppress the sharp survey vertices inside long free-flowing runs.
    pts=[world(s+radius*j/4,d) for j in range(-4,5)]
    return tuple(sum(u*v for u,v in zip(q,(1,2,3,4,5,4,3,2,1)))/25 for q in zip(*pts))
def smooth(p):return rounded(*p)
def normal(a,b):
    # Unit plan normal, left of the direction of travel.
    dx,dy=b[0]-a[0],b[1]-a[1];L=hypot(dx,dy)
    return (-dy/L,dx/L)

class Inlay:
    """One name in the Outliner. Cut across course boundaries before batching."""
    def __init__(self,name,surface=None,group='01  /  Terrain & streets'):
        self.name=name;self.group=group
        self.surface=surface or asphalt()
        self.v=[];self.f=[];self.m=[];self.edge=[]
        self.actual=Counter();self.planned=Counter()
    def print(self,xy,z,material,lift):
        # Remove the full grate seat from markings and coloured courses.
        from road_sump import clear_seats
        for piece in clear_seats(xy):self._print(piece,z,material,lift)
    def _print(self,xy,z,material,lift):
        # Convex source faces only. Signed edge coordinate survives clipping.
        area=abs(sum(signed(xy[0],a,b) for a,b in zip(xy[1:],xy[2:])))*.5
        if area<.00000008:return
        self.planned[material]+=area
        for poly in self.surface.shapes(xy,z,lift):
            # Work in float32 like kit.commit; discard slivers below 0.02 mm².
            clean=[]
            for p in poly:
                if clean and dist(p[:2],clean[-1][:2])<.00007:continue
                clean.append(p)
            if len(clean)>2 and dist(clean[0][:2],clean[-1][:2])<.00007:clean.pop()
            if len(clean)<3:continue
            # Use the most stable fan. Preserve shared vertices within a fragment.
            count=len(clean)
            k=max(range(count),key=lambda i:abs(signed(clean[i-1],clean[i],clean[(i+1)%count])))
            clean=clean[k:]+clean[:k]
            inds={}
            for j in range(1,count-1):
                area2=signed(clean[0],clean[j],clean[j+1])
                if abs(area2)<4e-8:continue
                tri=[0,j,j+1] if area2>0 else [0,j+1,j]
                for idx in tri:
                    if idx not in inds:
                        x,y,h,f=clean[idx]
                        inds[idx]=len(self.v);self.v.append((x,y,h));self.edge.append(f)
                self.f.append(tuple(inds[i] for i in tri))
                self.m.append(material);self.actual[material]+=abs(area2)*.5
    def patch(self,pts,material,lift=FILM,transform=sd,weights=None):
        p=[transform(a) for a in pts]
        w=weights if weights is not None else [0.]*len(p)
        self.print([(a[0],a[1],k) for a,k in zip(p,w)],p[0][2],material,lift)
    def stroke(self,pts,width,material,lift=FILM,transform=sd):
        p=[]
        for v in pts:
            a=transform(v)
            if not p or dist(p[-1][:2],a[:2])>.0001:p.append(a)
        if len(p)<2:return
        normals=[normal(a,b) for a,b in zip(p,p[1:])]
        last=None
        for i,(x,y,z) in enumerate(p):
            a,b=normals[max(i-1,0)],normals[min(i,len(normals)-1)]
            spread=width*.5/max(.338,1+a[0]*b[0]+a[1]*b[1])
            u=(a[0]+b[0])*spread;v=(a[1]+b[1])*spread
            here=[(x-u,y-v,-1.),(x+u,y+v,1.)]
            if last is not None:
                source=[*last,here[1],here[0]]
                self.print(source,z,material,lift)
            last=here
    def strip(self,a,b,d,width,material,lift=FILM,transform=sd,step=.53):
        if abs(a-b)<1e-4:return
        self.stroke(line(a,b,d,step),width,material,lift,transform)
    def dashes(self,a,b,d,width,on,gap,material,transform=sd,start=0.):
        for i,j in broken(a,b,on,gap,start):
            self.strip(i,j,d,width,material,transform=transform)
    def course(self,a,b,left,right,material,lift=COURSE,transform=sd):
        prev=None
        for t,_ in line(a,b,0,.455):
            pair=[(t,scale(q,t)) for q in (left,right)]
            if prev is not None:
                self.patch([*prev,*pair[::-1]],material,lift,transform,[-1.,1.,1.,-1.])
            prev=pair
    def commit(self):
        from kit import setgroup,mesh,commit
        if not self.m:raise ValueError('Empty inlay',self.name)
        setgroup(self.group,self.name)
        mesh(self.v,self.f,self.m)
        obj=commit((self.group,self.name))
        attr=obj.data.attributes.new('Paint margin','FLOAT','POINT')
        attr.data.foreach_set('value',np.array(self.edge,dtype='f'))
        obj['Paint area / m2']=round(sum(self.actual.values()),4)
        obj['Unclipped area / m2']=round(sum(self.planned.values()),4)
        obj['Surface method']='Per-triangle road clipping, positive indicates up'
        print('Inlay',self.name,len(self.f),[(name,round(self.actual[name],3),round(value-self.actual[name],3)) for name,value in self.planned.items()],flush=True)
        return obj


class Joined(Inlay):
    """Seat runs at one level. First stroke owns each lap, including T-joints.
    Share joins between adjacent names on the same road. Keep the source
    stencil's margin coordinate through every cut for chipped edge response.
    """
    def __init__(self,name,*,joins=None):
        super().__init__(name)
        self.joins=defaultdict(list) if joins is None else joins
    def print(self,xy,z,material,lift):
        if len(xy)<3:return
        area2=sum(signed(xy[0],a,b) for a,b in zip(xy[1:],xy[2:]))
        if abs(area2)<1.6e-7:return
        if area2<0:xy=xy[::-1]
        bounds=box2(xy)
        x,y,u,v=bounds
        grid=[self.joins[cell,lift] for cell in bins(bounds)]
        seen=set();parts=[xy]
        for bucket in grid:
            for (a,b,c,d),level,planes in bucket:
                if x>=c or y>=d or u<=a or v<=b or abs(z-level)>1.03:continue
                if id(planes) in seen:continue
                seen.add(id(planes));out=[]
                for piece in parts:
                    if any(all(A*p[0]+B*p[1]+C<=.000001 for p in piece) for A,B,C in planes):
                        out.append(piece);continue
                    for A,B,C in planes:
                        rest=clip(piece,(-A,-B,-C))
                        if len(rest)>2:out.append(rest)
                        piece=clip(piece,(A,B,C))
                        if len(piece)<3:break
                parts=out
                if not parts:return
        cuts=[]
        for p,q in zip(xy,xy[1:]+xy[:1]):
            L=dist(p[:2],q[:2])
            if L<1e-8:continue
            cuts.append(((p[1]-q[1])/L,(q[0]-p[0])/L,(p[0]*q[1]-q[0]*p[1])/L))
        for bucket in grid:bucket.append((bounds,z,cuts))
        for piece in parts:super().print(piece,z,material,lift)
