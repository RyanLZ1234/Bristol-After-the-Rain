"""Two dropped crossings at the Unity St mouth, in bridge survey metres.
Storeys and walks retain the original National Grid coordinates. Only the
footway is retessellated. Queried by the scene, kerbs and navigation data.
"""
import numpy as np
from functools import lru_cache
import bridge_grade as g

def local(p):
    return g.local(p)*[1.,-1.]

@lru_cache(None)
def strings():
    from parkbed import kerbs
    q=kerbs()
    # Short original chords are the actual footway/road boundary. The
    # fair curve of the kerb lies within 41 mm of the same line.
    return (local(q[76][73:91]),local(q[104][363:381]))

def step(a,b,x):
    t=np.clip((x-a)/(b-a),0.,1.)
    return t*t*(3.-2.*t)

def ramp(s,d):
    # A narrow bituminous lip, followed by the taper into the high kerb.
    # Coordinates/lengths were inferred from the two facing panoramas.
    side=np.where(s<0.,step(-5.456,-3.986,s),step(7.134,5.611,s))
    end=step(8.287,6.762,d)
    return .1163*np.minimum(side,end)

def lip(x,y):
    if abs(x-g.O[0])>14. or abs(y-g.O[1])>14.:return 0.
    s,d=local([x,y])
    if -5.48<s<7.18 and 4.01<d<8.34:
        return float(ramp(s,d))
    return 0.

def eased(p):
    """Vertical deflection over the pavement, in metres."""
    value=np.zeros(len(p))
    for sign,pts in zip((-1.,1.),strings()):
        q=(p[:,0]*sign>0.)&(p[:,1]>4.315)&(p[:,1]<8.3)&(p[:,0]>-5.46)&(p[:,0]<7.14)
        if not q.any():continue
        b=p[q]
        closest=np.full(len(b),np.inf)
        for a,u in zip(pts[:-1],np.diff(pts,axis=0)):
            t=np.clip(((b-a)*u).sum(axis=1)/np.dot(u,u),0.,1.)
            delta=b-(a+t[:,None]*u)
            closest=np.minimum(closest,np.hypot(*delta.T))
        # Ramp run and flares meet along two ruled folds. Keep a narrow
        # flat landing adjacent to the stones and ease the crest inboard.
        c=np.clip((closest-.102)/1.419,0.,1.)
        factor=1.-(.589*c+.411*c*c*(3.-2.*c))
        value[q]=np.minimum(ramp(*b.T),.1163*factor)
    return value

def reshape(data):
    from parkbed import split
    v=data['collegeV'];f=data['collegeF']
    xy=local(v)
    bounds=xy[f]
    a,b=bounds.min(axis=1).T;c,d=bounds.max(axis=1).T
    i=((a<7.36)&(c>3.49)|(a<-1.465)&(c>-5.65))&(b<8.53)&(d>4.24)
    detail=[];indexes=[]
    xs=np.r_[np.arange(-5.65,-1.395,.175),np.arange(3.49,7.52,.175)]
    ys=np.arange(4.24,8.644,.175)
    elev=eased(np.stack(np.meshgrid(xs,ys),axis=-1).reshape(-1,2)).reshape(len(ys),len(xs))
    def fragments(ring):
        # Use the same planar half-cell for all the original triangles.
        # Otherwise skinny triangles at an oblique clip can become spikes.
        x,y,z=np.mean(ring,axis=0)
        col=np.searchsorted(xs,x)-1;row=np.searchsorted(ys,y)-1
        if not (0<=col<len(xs)-1 and 0<=row<len(ys)-1):
            yield ring
            return
        a,b=xs[col:col+2];c,d=ys[row:row+2]
        def offset(p):return (p[0]-a)/(b-a)-(p[1]-c)/(d-c)
        n,m=elev[row,col:col+2];r,t=elev[row+1,col:col+2]
        for part in split(ring,[offset(p) for p in ring]):
            move=[]
            for x,y,z in part:
                u=(x-a)/(b-a);w=(y-c)/(d-c)
                h=n*(1-max(u,w))+t*min(u,w)+m*max(0,u-w)+r*max(0,w-u)
                move.append((x,y,z-h))
            yield move
    for source in f[i]:
        poly=np.column_stack((xy[source],v[source,2])).tolist()
        parts=[poly]
        for axis,knots in [(0,xs),(1,ys)]:
            low=min(a[axis] for a in poly);high=max(a[axis] for a in poly)
            for k in knots[(low<knots)&(knots<high)]:
                parts=[sub for face in parts for sub in split(face,[p[axis]-k for p in face])]
        for part in (vtx for ring in parts for vtx in fragments(ring)):
            j=len(detail)
            detail.extend(part)
            indexes.extend((j,j+l,j+l+1) for l in range(1,len(part)-1))
    p,idx=np.unique(np.round(detail,8),return_inverse=True,axis=0)
    p[:,:2]=(p[:,:2]*[1.,-1.])@g.A+g.O
    p=p.astype(v.dtype)
    tris=idx.ravel()[np.asarray(indexes)]
    A,B,C=p[tris,:2].astype('f8').transpose(1,0,2)
    ab=B-A;ac=C-A
    area=ab[:,0]*ac[:,1]-ac[:,0]*ab[:,1]
    tris=tris[area>1.e-9]
    data['collegeV']=np.concatenate((v,p))
    data['collegeF']=np.vstack((f[~i],len(v)+tris.astype(f.dtype)))
    return data
