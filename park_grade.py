"""Continuous transverse register for Park Street, National Grid metres.

The legacy mesh has invented parking build-outs in the middle of long
continuous kerbs. Remove these by mapping both sides of the shared bed,
with a shallow camber dropping to the watercourses. Every affected triangle
is split along the same piecewise affine map. Axes are fixed in plan *past*
the bend at the top so stations never jump at a side street or island.
"""
import math
import numpy as np
from functools import lru_cache
from road_section import route,world
from road_skin import interpolate

O=np.array(world(0)[:2])
E=np.array(world(110)[:2])-O
E/=np.linalg.norm(E)
M=np.array([E,(E[1],-E[0])])
a,b=map(float,E)
ox,oy=map(float,O)
def loc(x,y):
    return (x-ox)*a+(y-oy)*b,(x-ox)*b-(y-oy)*a
def chart(P):return (np.asarray(P)[...,:2]-O)@M.T
def xy(s,d):return (ox+a*s+b*d,oy+b*s-a*d)
def sd(p):
    s,d=p[:2]
    return (*xy(s,d),world(min(384.,s))[2])
# plan observations and closure at old junctions, not an engineering survey
EAST=((78.,6.207),(84.409,6.214),(94.,5.90),(106.,5.813),(122.,5.79),
      (139.,5.698),(154.,5.731),(173.,5.729),(190.,5.706),(203.,5.69),
      (223.,5.685),(239.,5.759),(264.,5.772),(274.,5.714),(280.,5.25),
      (285.,5.151),(295.,5.207),(302.,5.69),(312.,5.777),(340.,5.86),
      (344.,5.80),(346.7,5.61),(349.7,4.937),(352.,4.88),(357.,4.84),
      (361.,5.09),(365.,5.56),(367.,5.56))
WEST=((185.,-4.588),(197.,-4.473),(203.,-4.438),(213.,-4.434),
      (234.,-4.484),(255.,-4.498),(273.,-4.405),(280.,-4.417))
# Lateral shift of both the kerb and attached asphalt. The older source
# stations run anticlockwise around the property. End points taper to 0.
def reductions(K,k,start,end,curve,field):
    q=chart(K[k])
    if np.linalg.norm(q[0]-q[-1])<.0005:q=q[:-1]
    q=q[(q[:,0]>=start)&(q[:,0]<=end)&(abs(q[:,1])<6.72)]
    q=q[np.argsort(q[:,0])]
    assert len(q)>2 and np.all(np.diff(q[:,0])>.001)
    for x,y in q:
        field[x]=interpolate(curve,x)-y
def trimmed(D):
    # Remove only genuinely collinear knots, retaining all taper changes.
    stack=[]
    for s in sorted(D):
        p=(float(s),float(D[s]))
        while len(stack)>1:
            u,v=stack[-2:]
            f=(v[0]-u[0])/(s-u[0])
            if abs((1-f)*u[1]+f*p[1]-v[1])>.00037:break
            stack.pop()
        stack.append(p)
    return np.array(stack)
# Ordered from west to east. Bed drop is continuous into the pavement.
D=np.array([-9.24,-6.67,-5.05,-4.42,-3.02,-2.01,-.76,-.37,.02,1.61,
            3.05,4.41,5.66,6.71,9.26])
DROP=np.array([0.,-.024,-.039,-.043,-.027,-.014,-.002,0.,-.001,-.012,
               -.026,-.038,-.046,-.032,0.])
def register(K):
    e={82.:0.,84.45:0.,286.:.518,287.25:.518,292.04:.513,293.34:.512,367.8:0.,382.:0.}
    w={82.:0.,184.:0.,280.85:0.,354.:0.,356.24:0.,364.45:-.815,366.22:-.428,368.74:0.,382.:0.}
    reductions(K,104,84.56,285.04,EAST,e)
    reductions(K,163,293.87,366.3,EAST,e)
    reductions(K,157,185.,280.0,WEST,w)
    W=((356.,-4.209),(359.,-4.219),(361.,-4.197),(363.3,-4.505))
    reductions(K,151,356.67,363.39,W,w)
    e,w=trimmed(e),trimmed(w)
    S=np.unique(np.r_[e[:,0],w[:,0],84.45,92.,166.,175.,182.,195.,278.,299.,353.,361.,373.,379.])
    east=np.interp(S,*e.T)
    west=np.interp(S,*w.T)
    U=np.interp(D,[-9.24,-6.67,-3.02,-.76],[0.,1.,1.,0.])
    V=np.interp(D,[.02,3.05,6.71,9.26],[0.,1.,1.,0.])
    F=west[:,None]*U+east[:,None]*V
    assert np.min(np.diff(D+F,axis=1)/np.diff(D))>.38
    C=np.interp(S,[82.,84.45,92.,353.,361.,373.,379.,382.],[0.,0.,1.,1.,.31,.12,0.,0.])
    return S,F,C[:,None]*DROP
def map_core(K):
    S,F,H=register(K)
    def move(p):
        s,d,z=p
        if s<=S[0] or s>=S[-1] or d<=D[0] or d>=D[-1]:return p
        i=S.searchsorted(s)-1;j=D.searchsorted(d)-1
        u=(s-S[i])/(S[i+1]-S[i])
        v=(d-D[j])/(D[j+1]-D[j])
        def get(G):
            return G[i,j]*(1-max(u,v))+G[i+1,j+1]*min(u,v)+G[i+1,j]*(u-v) if u>v else G[i,j]*(1-v)+G[i+1,j+1]*u+G[i,j+1]*(v-u)
        return s,d+get(F),z+get(H)
    return S,move
def kerbs(K):
    S,move=map_core(K)
    K=K.copy()
    for k in (104,144,151,157,163,164,189):
        P=np.array(K[k])
        P[:,:2]=chart(P)
        out=[]
        for p,q in zip(P,P[1:]):
            linear=q-p
            ts=[0.]
            if (min(p[0],q[0])<382. and max(p[0],q[0])>82. and
                min(p[1],q[1])<9.26 and max(p[1],q[1])>-9.24):
                for index,values in enumerate((S,D)):
                    if abs(linear[index])>.000001:
                        ts.extend(f for f in (values-p[index])/linear[index] if .0001<f<.9999)
                t=sorted(ts)+[1.]
                for left,right in zip(t,t[1:]):
                    s,d,_=p+linear*((left+right)*.5)
                    i=S.searchsorted(s)-1;j=D.searchsorted(d)-1
                    if not (0<=i<len(S)-1 and 0<=j<len(D)-1):continue
                    h,r=S[i+1]-S[i],D[j+1]-D[j]
                    y=linear[0]*r-linear[1]*h
                    if abs(y)>1.e-10:
                        f=((p[1]-D[j])*h-(p[0]-S[i])*r)/y
                        if left+.0001<f<right-.0001:ts.append(f)
            for scale in sorted(ts):
                x,d,h=move(p+scale*linear)
                out.append((*xy(x,d),h))
        x,d,h=move(P[-1])
        out.append((*xy(x,d),h))
        K[k]=out
    return K

def tessellate(V,F,S,move):
    from parkbed import split
    u=chart(V.astype('f8'))
    t=u[F]
    ok=((t[:,:,0].min(1)<S[-1])&(t[:,:,0].max(1)>S[0])&
        (t[:,:,1].min(1)<D[-1])&(t[:,:,1].max(1)>D[0]))
    if not np.any(ok):return V,F
    region=np.column_stack((u,V[:,2]))
    verts=[];tri=[]
    def emit(P):
        if len(P)<3:return
        start=len(verts)
        verts.extend(move(x) for x in P)
        tri.extend((start,start+k,start+k+1) for k in range(1,len(P)-1))
    for p in region[F[ok]].tolist():
        polys=[p]
        for axis,cuts in enumerate((S,D)):
            v=[q[axis] for q in p]
            for cut in cuts[cuts.searchsorted(min(v),'right'):cuts.searchsorted(max(v))]:
                polys=[i for f in polys for i in split(f,[q[axis]-cut for q in f])]
        for f in polys:
            i=S.searchsorted(sum(p[0]for p in f)/len(f))-1
            j=D.searchsorted(sum(p[1]for p in f)/len(f))-1
            if not (0<=i<len(S)-1 and 0<=j<len(D)-1):
                emit(f);continue
            h,r=S[i+1]-S[i],D[j+1]-D[j]
            for sub in split(f,[(p[0]-S[i])*r-(p[1]-D[j])*h for p in f]):emit(sub)
    p=np.array(verts);p[:,:2]=p[:,:2]@M+O
    return merge(V,F,ok,p,tri)
def merge(V,F,ok,p,tri):
    # The source is float32. Keep the new widths and narrow relief cuts
    # in float64 until the last conversion to Blender's vertex precision.
    v,ix=np.unique(p.round(9),axis=0,return_inverse=True)
    links=ix.ravel()[np.array(tri)]
    A,B,C=v[links,:2].transpose(1,0,2)
    net=(B[:,0]-A[:,0])*(C[:,1]-A[:,1])-(B[:,1]-A[:,1])*(C[:,0]-A[:,0])
    assert net.min()>-1.e-7,net.min()
    return np.vstack((V,v)),np.vstack((F[~ok],len(V)+links[net>1.e-9].astype(F.dtype)))

# centre of dropped kerb, local long axis angle, depth into footway to the
# left of the tangent (the carriageway is to the right of each stone).
# Measured in the (station,offset) chart with its reflected second axis.
# (number, s,d, tangent s,tangent d, half width, rear, slab colour)
RAMPS=(
    ('Great George • south',175.868,-7.325,-.002,-1.,1.06,1.72,'buff'),
    ('Great George • north',183.113,-7.253,.002,1.,1.07,1.71,'buff'),
    ('Charlotte • south',282.012,-6.895,-.047,-.999,.907,1.55,'buff'),
    ('Charlotte • north',287.23,-6.892,.049,.999,.914,1.53,'buff'),
    ('Avenue • south',287.028,7.49,.025,-1.,.816,1.434,'buff'),
    ('Avenue • north',292.270,7.512,-.024,1.,.852,1.473,'buff'),
    ('Berkeley • south',364.291,-7.278,-.287,-.958,.88,1.56,'buff'),
    ('Berkeley • north',369.407,-7.455,.24,.97,.947,1.58,'buff'),
    ('Queen’s • west',375.401,-5.761,.98,-.201,1.427,1.916,'rose'),
    ('Queen’s • east',369.439,5.571,-1.,-.008,1.45,1.848,'rose'),
    ('Cyclists • west',343.648,-4.254,1.,.0026,.846,1.531,'buff'),
    ('Cyclists • east',343.739,5.799,-.999,.046,.856,1.491,'buff'))
class Drop:
    def __init__(self,name,s,d,j,k,w,y,col):
        self.name=name;self.org=xy(s,d);self.s=s;self.d=d
        self.W=w;self.Y=y;self.col=col
        m=math.hypot(j,k)
        self.X=(a*j+b*k)/m;self.B=(b*j-a*k)/m
        self.axes=np.array([[self.X,self.B],[-self.B,self.X]])
    def local(self,x,y):
        x-=self.org[0];y-=self.org[1]
        return x*self.X+y*self.B,y*self.X-x*self.B
    def pos(self,x,y):
        return self.org[0]+self.X*x-self.B*y,self.org[1]+self.B*x+self.X*y
    def fall(self,x,y):
        # 11 mm residual lip and a smooth blend into adjoining flags.
        u=min(1.,max(0.,(self.W+.737-abs(x))/.806))
        v=min(1.,max(0.,(self.Y-y)/(self.Y-.158)))
        return (.1257 if self.col=="rose" else .1204)*(u*u*(3.-2*u))*(v*v*(3.-2*v)) if y>-.371 else 0.
    def grade(self,V,F):
        from parkbed import split
        x,y=((V[:,:2]-self.org)@self.axes.T).T
        ok=((x[F].min(axis=1)<self.W+.75)&(x[F].max(axis=1)>-self.W-.75)&
            (y[F].min(axis=1)<self.Y)&(y[F].max(axis=1)>-.32))
        if not ok.any():raise ValueError(self.name)
        verts=[];tri=[]
        source=np.column_stack([x,y,V])
        cuts=[sorted([j*(self.W+t) for j in (1,-1) for t in (-.069,.082,.259,.421,.579,.737)]),
              [-.37,.158,*np.linspace(.158,self.Y,8)[1:]]]
        for p in source[F[ok]].tolist():
            polys=[p]
            for n,values in enumerate(cuts):
                v=[a[n] for a in p];lo,hi=min(v),max(v)
                for cut in values:
                    if lo<cut<hi:polys=[q for f in polys for q in split(f,[u[n]-cut for u in f])]
            for f in polys:
                k=len(verts)
                verts.extend((X,Y,Z-self.fall(h,r))for h,r,X,Y,Z in f)
                tri.extend((k,k+i,k+i+1)for i in range(1,len(f)-1))
        return merge(V,F,ok,np.asarray(verts),tri)
drops=[Drop(*p) for p in RAMPS]
def lip(x,y):
    for drop in drops:
        if abs(x-drop.org[0])<3.4 and abs(y-drop.org[1])<3.4:
            t,h=drop.local(x,y)
            if abs(t)<drop.W+.81 and abs(h)<.574:return drop.fall(t,h)
    return 0.
def adjust(data,K):
    S,move=map_core(K)
    for name in ('asphalt','paving','concrete','grass'):
        v=name+'V';f=name+'F'
        data[v],data[f]=tessellate(data[v],data[f],S,move)
    for drop in drops:
        data['pavingV'],data['pavingF']=drop.grade(data['pavingV'],data['pavingF'])
    return data

# Council restrictions and the short bars on the kerb faces.
LOADING=[(144,[88.42,92.18,97.14,102.65,107.29,112.58,117.43,122.72,126.86,131.53,
                   136.48,141.74,146.16,151.96,156.21,161.76,166.57,171.46]),
            (157,[186.891,191.19,196.23,201.31,206.32,211.19,216.621,221.55,226.497,
                  231.447,236.983,241.156,245.032,249.35,253.26,257.47,261.58,265.617,270.48,275.8,279.43]),
            (151,[289.895,294.71,300.178,304.51,309.728,314.46,319.475,324.36,329.71,334.19,339.26,
                  345.61,350.406,355.022,359.63]),
            (104,[278.65,282.91]),(163,[295.272,299.82,345.785,351.263,355.86,360.574,364.928])]

def paint_attribute(obj,n,v):
    # The signed register interpolates across the full rounded face.
    spots=dict(LOADING).get(n)
    if not spots:return
    s,d=chart(v).T
    a=np.zeros_like(s)
    b=np.zeros_like(s)
    for pos in spots:
        width=.043+.008*math.sin(pos*4.91)
        dual=121<pos<149 or 312<pos<340
        region=(abs(s-pos)<.78)&(abs(d)<6.22)
        a[region]=s[region]-pos
        b[region]=width*(-1 if dual else 1)
    for name,field in [('Pennant / tab',a),('Pennant / bar',b)]:
        att=obj.data.attributes.new(name,'FLOAT','POINT')
        att.data.foreach_set('value',np.asarray(field,dtype='f'))
