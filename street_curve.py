"""Street plan fairing, metres. No smoothing of the regulatory zig-zags.
The measured road and footway triangles meet under the width of the kerb.
Cubic arcs are limited to that covered interval. Angles inside fillets use
the short chord, with a continuous unit tangent at the original station.
"""
from math import atan2,sin,cos,hypot,ceil,pi
from functools import lru_cache
import numpy as np

def unit(u,v):
    length=hypot(u,v)
    if length<1e-9:return (1.,0.)
    return u/length,v/length
def join(u,v):
    return atan2(u[0]*v[1]-v[0]*u[1],u[0]*v[0]+u[1]*v[1])
def bearing(a):return cos(a),sin(a)
def cubic(a,b,p,q,step=.27,max_angle=.045,limit=.048):
    """Return start and interior stations, excluding the endpoint."""
    u,v,z=a;dx,dy,dz=(b[0]-u,b[1]-v,b[2]-z)
    w=hypot(dx,dy)
    if w<.0005:return []
    d=(dx/w,dy/w)
    p0=join(d,p);q0=join(d,q)
    # The tangent magnitude is exact for endpoints of a circular arc.
    # Limit a short corner's influence on the adjacent straight.
    def handle(theta):
        return min(w*2/(1+cos(min(abs(theta),.56))),limit*4./max(.0001,abs(sin(theta))))
    k,h=handle(p0),handle(q0)
    count=max(1,ceil(w/step),ceil((abs(p0)+abs(q0))/max_angle))
    out=[]
    for i in range(count):
        t=i/count;s=1-t;f=t*t*(3-2*t)
        f1=t*s*s*k;f2=-t*t*s*h
        x=dx*f+p[0]*f1+q[0]*f2
        y=dy*f+p[1]*f1+q[1]*f2
        m=6*t*s
        n=s*(1-3*t)*k;o=t*(3*t-2)*h
        tx,ty=unit(m*dx+p[0]*n+q[0]*o,m*dy+p[1]*n+q[1]*o)
        fz=(dx*x+dy*y)/(w*w)
        out.append((u+x,v+y,z+dz*fz,tx,ty))
    return out

def sweep(p,step=.27,limit=.048,turn=.051):
    pts=[]
    for v in p:
        if not pts or hypot(v[0]-pts[-1][0],v[1]-pts[-1][1])>.004:pts.append(tuple(v))
    if len(pts)<2:return []
    u=np.diff(np.asarray(pts)[:,:2],axis=0)
    sizes=np.hypot(u[:,0],u[:,1]);dirs=u/sizes[:,None]
    d=[atan2(b,a) for a,b in dirs];n=len(d)
    tangent=[]
    # When adjacent chords both belong to the same circular fillet,
    # use the bisector. At a tangent point preserve the long straight.
    for i in range(n+1):
        a=max(0,i-1);b=min(n-1,i)
        angle=join(dirs[a],dirs[b])
        left=0 if a==0 else join(dirs[a-1],dirs[a])
        right=0 if b==n-1 else join(dirs[b],dirs[b+1])
        if abs(angle)>.821:
            tangent.append(None);continue
        w=sizes[a]/(sizes[a]+sizes[b])
        if abs(angle)>.071:
            # Detect the start / end of a radius by adjacent deflection.
            r1=left/angle;r2=right/angle
            if abs(r1)<.21 and 1.36<r2<2.85:w=0
            elif abs(r2)<.21 and 1.36<r1<2.85:w=1
        tangent.append(bearing(d[a]+w*angle))
    V=[]
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        ta=tangent[i] or tuple(dirs[i]);tb=tangent[i+1] or tuple(dirs[i])
        V.extend(cubic(a,b,ta,tb,step,turn,limit))
    return V+[(*pts[-1],*dirs[-1])]

def returned(coords,width):
    """A paint centreline through survey points with known inward normals.
    Interpolate once, then use the local normal for both parallel lines.
    The polygonal end pin on the through street is held fixed.
    """
    from road_section import world
    pts=[];norms=[]
    for s,d,u,v in coords:
        x,y,z=world(s,d)
        X,Y,_=world(s+u*width,d+v*width)
        pts.append((X,Y,z))
        norms.append(unit(X-x,Y-y))
    x,y=norms[0]
    sign=1 if x*(pts[1][1]-pts[0][1])-y*(pts[1][0]-pts[0][0])>0 else -1
    tangent=[(-v*sign,u*sign) for u,v in norms]
    out=[]
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        out.extend(v[:3] for v in cubic(a,b,tangent[i],tangent[i+1],.306,.047,.072))
    return out+[pts[-1]]

def bias(a,b,f):
    x=a[0]+(b[0]-a[0])*f;y=a[1]+(b[1]-a[1])*f;z=a[2]+(b[2]-a[2])*f
    return x,y,z,*unit(a[3]+(b[3]-a[3])*f,a[4]+(b[4]-a[4])*f)

def fair_tail(p,dev=.69):
    """Filter fluctuations in tightly resampled road offsets, holding ends.
    Designed for irregularly clustered road pins and small channel offsets.
    Uses distance, not vertex number, for the width of the filter.
    """
    p=np.asarray(p,float)
    if len(p)<4:return p
    along=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(p[:,:2],axis=0),axis=1))]
    out=p.copy()
    for i,t in enumerate(along[1:-1],1):
        r=min(2.5*dev,t,along[-1]-t)
        s=t+np.linspace(-r,r,17)
        w=np.exp(-.5*((s-t)/dev)**2);w/=w.sum()
        q=np.array([w@np.interp(s,along,u) for u in p.T[:2]])
        delta=q-p[i,:2]
        out[i,:2]+=delta*min(1.,.04/max(np.linalg.norm(delta),.00001))
    return out
