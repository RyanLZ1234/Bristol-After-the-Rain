"""Great George Street. Quantised 1 m EA ground ticks constrain the rise.
All longitudinal stations measure from the Park Street centre at the
junction. Left and right refer to the uphill direction, right positive.
The surface, kerbstones, plate and wheel contacts use the same map.
"""
import math
import numpy as np
from functools import lru_cache
import park_grade as pg

C=np.array(pg.xy(179.45,0.))
X=np.array([-pg.b,pg.a])
Y=pg.E
M=np.array([X,Y])
theta=math.atan2(X[1],X[0])
def zero(t):return .078-.004765*t
def xy(t,w):return (float(C[0]+X[0]*t+Y[0]*w),float(C[1]+X[1]*t+Y[1]*w))
def pos(t,v):return xy(t,v+zero(t))
def frame_pts(V):return (np.asarray(V)[...,:2]-C)@M.T
def loc(x,y):
    t,w=(x-C[0])*X[0]+(y-C[1])*X[1],(x-C[0])*Y[0]+(y-C[1])*Y[1]
    return float(t),float(w-zero(t))
# The street rises about 9 percent, easing near Brandon Hill.
H=(27.91,28.42,29.10,29.67,30.30,30.93,31.65,32.31,32.95,33.64,34.44,35.11,35.84,36.53,
   37.33,38.01,38.68,39.39,40.21,40.88,41.65,42.37,43.20,43.90,44.53,45.13,45.64,45.95,46.13,46.23,46.28,46.34)
def grade(t):
    p=max(0.,min(len(H)-1.00001,(t-10)/8))
    j=int(p);u=p-j
    return H[j]+u*(H[j+1]-H[j])
def world(p):
    t,v=p[:2]
    return *pos(t,v),grade(t)
def ramp(x,a,b):
    return min(1.,max(.0,(x-a)/(b-a)))
def pulse(x,a,b,c,d):
    return min(ramp(x,a,b),ramp(x,d,c))
def ease(x):return x*x*(3.-2.*x)
# Tree trunks flanking the carriage entrance occupy uncut bays. Kerb
# pockets are reconstructed, not inferred from the height of parked cars.
BAYS=[(45.13,54.674,2.19),(58.17,64.211,2.08),(80.31,89.816,2.17),
      (93.371,101.911,2.03),(136.68,145.633,2.17),(149.046,157.881,2.041)]
import brandon
PARKING=BAYS+brandon.DEEP
def pocket(t):
    for a,b,w in PARKING:
        if a<t<b:return ease(pulse(t,a,a+.855,b-.855,b))*w
    return 0.
# Service areas sit between a masonry upstand and the lower storey.
AREAS=[(42.21,54.59),(54.59,62.18),(62.18,66.12),(66.12,79.),
       (86.11,129.67),(131.,143.39),(147.54,162.53),(168.54,217.102)]
def area(t):
    return max((ease(pulse(t,a,a+.18,b-.18,b))for a,b in AREAS if a<t<b),default=0.)
WAL=8.264
T=71.58
FLOOR=39.728
START=33.022
RISE=(FLOOR-START)/36.
# Bottom and top of each flight, common across the complete stair.
FLIGHTS=((8.326,9.932,0,4),(11.68,18.022,4,15),(18.96,27.33,19,17))
def run(t,v):
    # Below the undercroft of the actual solid steps.
    return START-.228+sum(n*RISE*ramp(v,a,b)for a,b,j,n in FLIGHTS)
def entry(t):return max(0.,min(1.,(6.79-abs(t-T))/1.43))
def landing(t,v):
    z=grade(t)-min(1.,abs(v)/3.615)*.0442+.011*max(0.,abs(v)-3.61)
    # Levelling starts on the actual, widened pavement. A diagonal
    # transition behind the last parking place avoids a steep twist when
    # the kerb returns. The gutter and parked wheels keep the road grade.
    u=ramp(v,3.823,8.09)
    lead=ramp((t-63.795)*.806+(v-5.79)*.592,0.,3.746)
    tail=ramp((80.717-t)*.806+(v-5.91)*.592,0.,3.75)
    z+=min(u,lead,tail)*ease(ramp(abs(t-T),12.457,4.619))*(START-.132-(grade(t)-.0442+.05))
    return z
def garden(t,v):
    # There are distinct landings at the hall and an apron before its
    # modern extension. The trees in the lower edge of the garden sit on
    # the original bank behind the retaining wall, not on the road.
    f=entry(t)
    g=grade(t)+1.474+max(0.,v-WAL)*.17
    bench=min(1.,max(0.,(v-WAL)/18.9))
    g+=bench*(38.231+min(.37,.067*(t-69.))-g)
    if v>28.:g+=min(2.,(v-28.)*.052)
    return (1.-f)*g+f*run(t,v)
def bank(t):return pulse(t,40.202,41.68,95.11,97.91)
def gate_lip(t,v):
    # Level passage out of the former turning head onto Brandon Hill.
    # Keep a raised kerb behind the ironwork and ramp both ends out.
    return .113*pulse(t,275.48,276.235,277.102,279.13)*pulse(v,-2.192,-1.386,1.796,2.522)
def point(t,v,z,foot=False):
    change=pulse(t,12.89,36.53,207.,239.)*pulse(v,-17.8,-9.738,8.86,14.982)
    change=max(change,bank(t)*pulse(v,7.833,8.404,28.361,38.531))
    if v>8.022 and t>95.7:
        change*=1.-.92*ease(ramp(v,8.04,14.3))
    # Widen the asphalt only between trunk pits. Beyond the back of
    # the walk the cadastral coordinates remain unchanged.
    delta=pocket(t)*pulse(v,1.197,3.604,3.624,8.13)
    if t>207.:change=max(change,pulse(t,207.,213.,270.,282.)*pulse(v,-10.01,-4.555,7.36,11.495))
    if change>0.:
        goal=landing(t,v+delta)
        if foot:goal+=.1272
        if v< -5.987:
            goal-=2.394*area(t)*ramp(-v,5.987,6.278)
        elif v>8.19:
            b=bank(t)*ramp(v,8.19,8.425)
            if b>0:
                goal=(1-b)*goal+b*garden(t,v)
        z+=change*(goal-z)
    if foot and t>275.48:z-=gate_lip(t,v)
    return t,v+zero(t)+delta,z
def knots():
    A=set([12.89,17.04,23.,31.01,36.53,40.202,41.68,95.11,97.91,175.103,258.193,207.,215.,226.,239.,244.,250.,254.,263.,274.,282.])
    A.update(range(18,283,8))
    A.update((275.48,276.235,277.102,279.13))
    A.update(T+i*.934 for i in range(-14,15))
    A.update([T+d for d in (-6.79,-5.36,0.,5.36,6.79)])
    for a,b,w in PARKING:
        A.update(a+u for u in (0.,.12,.281,.428,.573,.734,.855))
        A.update(b-u for u in (0.,.12,.281,.428,.573,.734,.855))
    for a,b in AREAS:A.update((a,a+.18,b-.18,b))
    B=[-17.8,-14.,-11.51,-9.738,-8.1,-6.278,-5.987,-4.107,-3.61,-1.32,0.,1.197,
       3.614,3.823,5.492,6.768,7.833,8.09,8.13,8.19,8.425,8.86,9.932,11.68,
       14.982,18.022,18.96,27.33,28.361,31.24,38.531]
    B.extend((-2.192,-1.386,1.796,2.522))
    return np.array(sorted(A)),np.array(sorted(B))
A,B=knots()

def chart(V):
    u=frame_pts(V)
    u[:,1]-=zero(u[:,0])
    return np.column_stack((u,V[:,2]))
def hit(q):
    return ((q[...,0].min(-1)<A[-1])&(q[...,0].max(-1)>A[0])&
            (q[...,1].min(-1)<B[-1])&(q[...,1].max(-1)>B[0]))

# The same two affine triangles per cell drive all horizontal changes.
# A skew cut across a triangular road polygon must not bend or invert.
@lru_cache(None)
def offsets():
    return np.array([[pocket(t)*pulse(v,1.197,3.604,3.624,8.13)
                      for v in B] for t in A])
def move(p,foot=False):
    t,v,z=p
    if t<=A[0] or t>=A[-1] or v<=B[0] or v>=B[-1]:return (t,v+zero(t),z)
    _,_,z=point(t,v,z,foot)
    i=A.searchsorted(t)-1;j=B.searchsorted(v)-1
    a=(t-A[i])/(A[i+1]-A[i]);b=(v-B[j])/(B[j+1]-B[j])
    G=offsets()
    d=(1.-max(a,b))*G[i,j]+min(a,b)*G[i+1,j+1]
    if a>b:d+=(a-b)*G[i+1,j]
    else:d+=(b-a)*G[i,j+1]
    return (t,v+zero(t)+d,z)

def pieces(poly):
    from parkbed import split
    for idx,level,sign in [(0,A[0],1),(0,A[-1],-1),(1,B[0],1),(1,B[-1],-1)]:
        v=[sign*(p[idx]-level) for p in poly]
        if max(v)<=0:yield poly;return
        if min(v)<0:
            poly,outside=split(poly,v)
            yield outside
    def bands(P,cuts,idx):
        vs=[q[idx] for q in P]
        for cut in cuts[cuts.searchsorted(min(vs),'right'):cuts.searchsorted(max(vs))]:
            parts=split(P,[q[idx]-cut for q in P])
            if len(parts)==2:
                P,L=parts
                yield L
        yield P
    for P in bands(poly,A,0):
        for f in bands(P,B,1):
            t=sum(p[0] for p in f)/len(f)
            v=sum(p[1] for p in f)/len(f)
            if 1.197<v<8.13:
                i=A.searchsorted(t)-1;j=B.searchsorted(v)-1
                if pocket(t)>0. and 0<=i<len(A)-1 and 0<=j<len(B)-1:
                    h,r=A[i+1]-A[i],B[j+1]-B[j]
                    yield from split(f,[(p[0]-A[i])*r-(p[1]-B[j])*h for p in f])
                    continue
            yield f
def revise(V,F,foot):
    u=chart(V)
    ok=hit(u[F])
    if not ok.any():return V,F
    verts=[];faces=[]
    for src in u[F[ok]].tolist():
        for ring in pieces(src):
            n=len(verts)
            verts.extend(move(p,foot) for p in ring)
            faces.extend((n,n+j,n+j+1) for j in range(1,len(ring)-1))
    p=np.asarray(verts)
    p[:,:2]=p[:,:2]@M+C
    return pg.merge(V,F,ok,p,faces)
def ground(data):
    data=data.copy()
    for name in ('asphalt','paving','concrete','grass'):
        v,f=name+'V',name+'F'
        data[v],data[f]=revise(data[v],data[f],name in ('paving','concrete'))
    # The surveyed garden verge fell across the footway where bays were
    # carved. Continue the paving up to the outside face of the wall.
    g=data['grassV'];f=data['grassF']
    u=chart(g)[f].mean(1)
    ok=(((u[:,0]>40.202)&(u[:,0]<95.11))|((u[:,0]>175.103)&(u[:,0]<258.193)))&(u[:,1]>3.62)&(u[:,1]<8.19)
    if ok.any():
        take=np.unique(f[ok]);pts=g[take].copy()
        pts[:,2]+=.1272
        data['concreteF']=np.vstack((data['concreteF'],np.searchsorted(take,f[ok]).astype(f.dtype)+len(data['concreteV'])))
        data['concreteV']=np.vstack((data['concreteV'],pts))
        data['grassF']=f[~ok]
    import brandon_climb
    return brandon_climb.land(data)

def kerbs(K):
    out=K.copy()
    for k in (144,150,153,157,168,169,180,188):
        p=chart(np.asarray(K[k],dtype=float))
        track=[]
        for org,q in zip(p,p[1:]):
            if not hit(np.array([org,q])):
                track.append((*xy(org[0],org[1]+zero(org[0])),org[2]))
                continue
            d=q-org;cuts={0.,1.}
            for i,S in enumerate((A,B)):
                if abs(d[i])>.00001:
                    cuts.update((z-org[i])/d[i] for z in S if .000001<(z-org[i])/d[i]<.999999)
            U=sorted(cuts)
            for a,b in zip(U,U[1:]):
                t,v,z=org+d*((a+b)/2)
                i=A.searchsorted(t)-1;j=B.searchsorted(v)-1
                if not (0<=i<len(A)-1 and 0<=j<len(B)-1 and 1.197<v<8.13 and pocket(t)>0.):continue
                h,r=A[i+1]-A[i],B[j+1]-B[j]
                W=d[0]*r-d[1]*h
                if abs(W)>1.e-10:
                    u=((org[1]-B[j])*h-(org[0]-A[i])*r)/W
                    if a+.00001<u<b-.00001:cuts.add(u)
            for u in sorted(cuts)[:-1]:
                t,w,z=move(org+d*u)
                track.append((*xy(t,w),z))
        t,w,z=move(p[-1])
        track.append((*xy(t,w),z))
        out[k]=track
    import brandon_climb
    return brandon_climb.kerbs(out)
