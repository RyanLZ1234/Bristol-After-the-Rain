"""Lowered footway returns at controlled pedestrian crossings.

The public-realm mesh continues to be used for collision and vehicle support.
Split only the nearby triangles at the slope changes. Neither the bridge
profile nor the original land.npz or kerbs.json files are modified.
"""
from math import hypot,ceil,sqrt,atan2,atan
from functools import lru_cache
from road_section import cross
import numpy as np

# centre along the route, offsets of both kerbs, half clear width, back of ramp
RAMPS=[(16.58,-4.67,4.413,1.612,1.76)]
DROP=.124
KERB=.132
FAN=.581
NOSING=.109

class Ramp:
    def __init__(self,s,d,j,w,depth,*,fan=FAN,rounding=0.):
        x,y,z,u,v=cross(s)
        L=hypot(u,v);u/=L;v/=L
        self.O=np.array([x+d*u,y+d*v])
        self.T=np.array([[-v,u],[u*j,v*j]])
        self.fan=fan
        self.rounding=rounding
        self.j=j;self.height=z;self.d=d;self.s=s;self.w=w;self.b=w+fan;self.end=depth
        self.cuts=[(1.,0.,self.b),(1.,0.,self.w),(1.,0.,-self.w),(1.,0.,-self.b),
                   (0.,1.,.151),(0.,1.,self.end),(0.,1.,-.281)]
        self.cuts.extend([(i/fan,-1/(depth-.151),self.b/fan-depth/(depth-.151)) for i in [-1,1]])
        # Additional grade knots round the nose and shoulders without
        # introducing artificial joints between individual tactile units.
        self.grade_cuts=list(self.cuts)
        self.keys=[-self.b,-self.w,self.w,self.b]
        if rounding:
            for f in (.118,.254,.478,.721,.884):
                x=w+fan*f
                self.keys.extend((-x,x))
                self.grade_cuts.extend(((1.,0.,-x),(1.,0.,x),(0.,1.,.151+f*(depth-.151))))
    def local(self,V):return (V[...,:2]-self.O)@self.T.T
    def scalar(self,a,b):
        # Two splayed flanks and a constant crossfall on the main landing.
        if b<-.28:return 0.
        u=max(0.,min(1.,(self.b-abs(a))/self.fan,(self.end-b)/(self.end-.151)))
        return u+self.rounding*u*(1.-u)*(2.*u-1.)
    def amend(self,points,faces):
        from parkbed import split
        xy=self.local(points)
        q=xy[faces]
        x,y=q.min(axis=1).T;X,Y=q.max(axis=1).T
        choose=(x<self.b)&(X>-self.b)&(y<self.end)&(Y>-.279)
        choose&=np.min(abs(points[faces,2]-self.height),axis=1)<1.
        if not choose.any():return points,faces
        verts=[];new=[]
        for f in faces[choose]:
            parts=[np.column_stack((xy[f],points[f])).tolist()]
            for A,B,C in self.grade_cuts:
                parts=[p for poly in parts for p in split(poly,[A*v[0]+B*v[1]-C for v in poly])]
            for part in parts:
                start=len(verts)
                for a,b,X,Y,Z in part:verts.append((X,Y,Z-DROP*self.scalar(a,b)))
                for k in range(1,len(part)-1):new.append((start,start+k,start+k+1))
        # Keep original coordinates unmodified beyond the neighbourhood.
        v=np.asarray(verts,dtype=points.dtype)
        v,ix=np.unique(v,return_inverse=True,axis=0)
        ff=ix.reshape(-1)[np.asarray(new)]
        a,b,c=v[ff,:2].astype('f8').transpose(1,0,2)
        A=b-a;B=c-a
        det=A[:,0]*B[:,1]-A[:,1]*B[:,0]
        if np.min(det)<-1.5e-5:raise RuntimeError(('inverted paving',self.s,det.min()))
        keep=det>2.e-9
        return np.vstack((points,v)),np.vstack((faces[~choose],ff[keep].astype(faces.dtype)+len(points)))
    def segments(self,seg):
        for idx,nodes in enumerate(seg):
            if len(nodes)<2:continue
            pts=np.asarray(nodes)
            local=self.local(pts)
            if (np.min(np.sum(local*local,axis=1))>(self.b+1.1)**2):continue
            out=[]
            for i,(a,b) in enumerate(zip(pts[:-1],pts[1:])):
                u,v=local[i];X,Y=local[i+1]
                if min(u,X)>=self.b or max(u,X)<=-self.b or min(abs(Y),abs(v))>.225:
                    out.append(a.tolist())
                    continue
                ts=[0.]
                if abs(X-u)>.0001:
                    ts+=[t for t in ((p-u)/(X-u) for p in self.keys) if .016<t<.984]
                for t in sorted(ts):
                    r=a+t*(b-a)
                    r[2]-=KERB*self.scalar(u+t*(X-u),v+t*(Y-v))
                    out.append(r.tolist())
            last=pts[-1].copy()
            if abs(local[-1,1])<.21:last[2]-=KERB*self.scalar(*local[-1])
            out.append(last.tolist())
            seg[idx]=out

@lru_cache(None)
def ramps():
    return [Ramp(s,d,j,w,back) for s,a,b,w,back in RAMPS for j,d in ((-1,a),(1,b))]
def ground(data):
    for model in ramps():
        for k in ('college','paving','deckside','concrete'):
            V=k+'V';F=k+'F'
            data[V],data[F]=model.amend(data[V],data[F])
    return data
def kerbs(seg):
    for model in ramps():model.segments(seg)
    return seg
def build():
    from kit import setgroup,mat,frame,box,cyl,mesh
    from road_skin import footway
    S=footway()
    tints=[mat('Blister paving  /  '+str(j),colour,'foot.block') for j,colour in enumerate(['A76C5C','B17668','AC7364','B46D63','B47769'])]
    for r in ramps():
        setgroup('01  /  Terrain & streets','Crossing • tactile surfaces %+.2f / %d'%(r.s,r.j))
        count=int(round(2*r.w/.40));width=.4
        def level(a,b):
            x,y=r.O+np.array([a,b])@r.T
            h=S.height(x,y,r.height)
            if h is None:raise RuntimeError(('paving outside path',a,b,x,y))
            return [x,y,h]
        for i in range(count):
            x=(i-(count-1)*.5)*width
            # The stems return to the back of the pavement on the pole
            # side. The two arms point in opposite directions in plan.
            length=(13 if r.j==1 else 10) if x*r.j>.4 else 3
            for k in range(length):
                y=NOSING+(.5+k)*width
                m=tints[(i*2+k+3*(i%3))%len(tints)]
                vs=[level(x+h*.1977,y+j*.1977) for h,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
                if r.j==1:vs.reverse()
                # Cut the cap at each fold in the ramp, including the
                # triangular flanks. The paving underneath remains intact.
                corners=[(a,b,0.) for a,b,z in vs]
                for patch in S.shapes(corners,r.height,.0054):
                    v=[p[:3] for p in patch]
                    if len(v)<3:continue
                    for n in range(1,len(v)-1):
                        a,b,c=(v[t] for t in (0,n,n+1))
                        A=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
                        if A>1.e-8:mesh([a,b,c],[(0,1,2)],m)
                for u in range(-2,3):
                    for v in range(-2,3):
                        dx,dy,h=level(x+.0745*u,y+.0745*v)
                        cyl(dx,dy,h+.0071,.014,.0064,m,9,.0116)
