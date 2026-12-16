"""Match a heightfield across nonconforming plan cuts.

A T vertex can sit exactly on an undivided boundary in XY. Grading only
the coarse endpoints reopens the cut. Match repeated elevations before
splitting the coarse triangle at *existing* vertices on its perimeter.
Never bridge between different materials, carriageway levels or decks.
No raster resampling or rounding of final positions.
"""
from collections import defaultdict
from math import floor
import numpy as np

def join(V,F,box):
    include=np.flatnonzero(box[F].any(axis=1))
    f=F[include]
    if not len(f):return V,F
    e=np.stack((f,f[:,[1,2,0]]),axis=-1).reshape(-1,2)
    both,inds,cnt=np.unique(np.sort(e,axis=1),axis=0,return_index=True,return_counts=True)
    ids=inds[cnt==1]
    loose=e[ids]
    if not len(loose):return V,F
    pts=np.unique(loose)
    xy=V[:,:2].astype(float)
    bins=defaultdict(list)
    root={}
    # Repeated endpoints can enter from different clips. Group only
    # vertices already within survey (float32) tolerance.
    near=1.6e-5
    def index(p):return floor(p[0]/near),floor(p[1]/near)
    grid={}
    for i0 in pts:
        i=int(i0);p=xy[i];a,b=index(p)
        pair=None
        for x in (a-1,a,a+1):
            for y in (b-1,b,b+1):
                j=grid.get((x,y))
                if j is not None and abs(xy[j,0]-p[0])+abs(xy[j,1]-p[1])<=near:
                    pair=j
                    break
            if pair is not None:break
        if pair is None:
            bins[floor(p[0]),floor(p[1])].append(i)
            grid[a,b]=i;root[i]=[i]
        else:root[pair].append(i)
    V=V.copy()
    for group in root.values():
        if len(group)>1:
            s=V[group,2]
            if np.ptp(s)<.49:V[group,2]=s.mean()
    # Candidate edge ends and intermediate vertices are plan locations
    # from this same land layer. Test strict collinearity before inserting.
    splits=defaultdict(dict)
    for j,(a,b) in enumerate(loose):
        ax,ay=xy[a];bx,by=xy[b]
        dx=bx-ax;dy=by-ay;length2=dx*dx+dy*dy
        if length2<4.e-8:continue
        length=length2**.5
        middle=[]
        for x in range(floor(min(ax,bx)-near),floor(max(ax,bx)+near)+1):
            for y in range(floor(min(ay,by)-near),floor(max(ay,by)+near)+1):
                for i in bins.get((x,y),()):
                    if i==a or i==b:continue
                    u,v=xy[i,0]-ax,xy[i,1]-ay
                    if abs(u*dy-v*dx)>length*1.e-7:continue
                    t=(u*dx+v*dy)/length2
                    if not near<t*length<length-near:continue
                    if abs((1.-t)*V[a,2]+t*V[b,2]-V[i,2])>.65:continue
                    middle.append((t,i))
        if middle:
            row,side=divmod(int(ids[j]),3)
            splits[int(include[row])][side]=[i for u,i in sorted(middle)]
    if not splits:return V,F
    add=[];tri=[];keep=np.ones(len(F),bool)
    for j,part in splits.items():
        face=F[j]
        keep[j]=False
        if len(part)==1:
            k=next(iter(part))
            a,b,c=[int(face[(k+r)%3])for r in range(3)]
            ring=[a]+part[k]+[b]
            tri.extend((i,l,c)for i,l in zip(ring,ring[1:]))
        else:
            ring=[]
            for side,i in enumerate(face):ring.extend([int(i)]+part.get(side,[]))
            v=len(V)+len(add)
            add.append(V[face].mean(axis=0))
            tri.extend((i,l,v)for i,l in zip(ring,ring[1:]+ring[:1]))
    if add:V=np.vstack((V,np.array(add,dtype=V.dtype)))
    faces=np.array(tri,dtype=F.dtype)
    a,b,c=V[faces,:2].transpose(1,0,2)
    check=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(b[:,1]-a[:,1])*(c[:,0]-a[:,0])
    if min(check)<-1e-8:raise AssertionError(('Unstable perimeter',min(check)))
    return V,np.vstack((F[keep],faces[check>1e-10]))
def bed(D):
    import george_grade as gg,park_grade as pg
    out=D.copy()
    for field in ('asphalt','paving','concrete','grass'):
        v,f=field+'V',field+'F'
        V=D[v];A=gg.chart(V);P=pg.chart(V)
        k=((A[:,0]>3.)&(A[:,0]<308.)&(abs(A[:,1])<24.))
        k|=(A[:,0]>157.)&(A[:,0]<181.)&(A[:,1]>4.)&(A[:,1]<83.)
        k|=(P[:,0]>63.)&(P[:,0]<372.)&(abs(P[:,1])<18.)
        out[v],out[f]=join(V,D[f],k)
    return out


def boundary(D,name):
    V=D[name+'V'];F=D[name+'F']
    e=np.stack((F,F[:,[1,2,0]]),axis=-1).reshape(-1,2)
    u,idx,cnt=np.unique(np.sort(e,axis=1),axis=0,return_index=True,return_counts=True)
    pairs=e[idx[cnt==1]]
    return V[pairs]
def tiles(a,b):
    return [(x,y) for x in range(floor(min(a[0],b[0])-.0001),floor(max(a[0],b[0])+.0001)+1)
                  for y in range(floor(min(a[1],b[1])-.0001),floor(max(a[1],b[1])+.0001)+1)]
def lips(low,high):
    # Linear traces on the two sides can have different sampling intervals.
    # Project the overlap of each pair in plan, evaluating BOTH heights at
    # BOTH endpoints. Do not cap holes in plan or bridge different storeys.
    buckets=defaultdict(list)
    for i,(a,b) in enumerate(high):
        for key in tiles(a,b):buckets[key].append(i)
    for a,b in low:
        d=b-a;x,y=d[:2];ll=(x*x+y*y)**.5
        if ll<.0001:continue
        x/=ll;y/=ll
        ids=set()
        for k in tiles(a,b):ids.update(buckets.get(k,()))
        for i in ids:
            c,e=high[i]
            u,v=c-a,e-a
            if max(abs(u[0]*y-u[1]*x),abs(v[0]*y-v[1]*x))>.000086:continue
            left=x*u[0]+y*u[1];right=x*v[0]+y*v[1]
            h=min(ll,left);l=max(0.,right)
            if h-l<.000071:continue
            r=a+l/ll*d;s=a+h/ll*d
            R=r.copy();S=s.copy()
            R[2]=c[2]+(e[2]-c[2])*(l-left)/(right-left)
            S[2]=c[2]+(e[2]-c[2])*(h-left)/(right-left)
            e0=R[2]-r[2];e1=S[2]-s[2]
            if max(abs(e0),abs(e1))<.00033:continue
            if e0*e1<0:
                mid=r+(s-r)*e0/(e0-e1)
                yield [r,mid,R]
                yield [mid,s,S]
            elif abs(e0)<.00001:yield [r,s,S]
            elif abs(e1)<.00001:yield [r,s,R]
            else:yield [r,s,S,R]
def mixed(D):
    A=boundary(D,'grass');B=boundary(D,'concrete');C=boundary(D,'paving')
    for i,a,b in [(0,A,B),(1,A,C),(2,B,C)]:
        yield i,list(lips(a,b))
def build():
    import parkbed,kit
    D=parkbed.land()
    for k,panels in mixed(D):
        verts=[];faces=[]
        for ring in panels:
            count=len(verts)
            faces.append(tuple(range(count,count+len(ring))))
            verts.extend(ring)
        if not faces:continue
        kit.setgroup('01  /  Terrain & streets','Grass and flag edging  /  '+str(k))
        mat=kit.mat('Raised pavement  /  exposed side','695E51','stone.tread')
        kit.mesh(np.asarray(verts).tolist(),faces,mat)
        print('Exposed pavement edges',k,len(faces),flush=True)
