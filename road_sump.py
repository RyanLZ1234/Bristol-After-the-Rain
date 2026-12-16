"""Surface recesses for the actual gully frames.
Pure numerical operations, shared by the support meshes, paint, walking
surface and castings. Keep the original survey and NPZ immutable. Curb
polylines turn clockwise relative to vehicular space (road on the right).
"""
import math
from functools import lru_cache
from dataclasses import dataclass
import numpy as np
# Reference station, side, exceptional pavement offset.
MAIN=((-28.815,-1,None),(-6.317,-1,None),(-1.921,-1,-9.012),(6.565,-1,None),
      (68.942,1,None),(76.468,-1,None),(79.094,-1,None))
UNITY=((66.367,-1),(73.424,1),(77.72,-1))
# The two grates at no. 25 are on opposite sides of the road, one
# slightly in advance of the other. Stations from the photographs.
ORCHARD=((128.492,1),(128.047,-1))
# 24 = Bristol council top-entry gullies, projected onto the relevant
# watercourse, not a straight line down Park Street. Hinge side follows
# increasing station even on the reversed kerb. P references are visual.
PARK=(
    ('9197',94.1,5.62,104,1),('9206',94.3,-4.2,144,-1),
    ('236',175.31,-10.63,144,-1),('232',175.34,-9.19,144,-1),
    ('238',184.32,-9.97,157,1),('9204',186.,-4.6,157,-1),
    ('9198',187.38,5.61,104,1),('9211',229.7,5.49,104,1),
    ('9199',231.9,5.47,104,1),('9203',236.4,-4.32,157,-1),
    ('9210',242.8,4.23,104,1),('34023',280.,-8.,157,-1),
    ('19000',284.82,10.4,104,1),('34018',287.7,-10.8,151,1),
    ('9202',293.17,-3.87,151,-1),('9200',303.7,5.17,163,1),
    ('25895',373.461,-5.311,189,-1),('P1',108.36,-4.04,144,-1),
    ('P2',146.72,-4.1,144,-1),('P3',268.33,-4.12,157,-1),
    ('P4',307.197,-4.11,151,-1),('P5',307.845,-4.16,151,-1),
    ('P6',308.493,-4.17,151,-1),('P7',347.03,-4.11,151,-1),
    ('P8',369.69,-4.96,189,-1))
@dataclass
class Receiver:
    name:str
    x:float
    y:float
    hint:float
    angle:float
    side:int
    foot:bool=False
    z:float=None
    sx:float=0.
    sy:float=0.
    def __post_init__(self):
        c,s=math.cos(self.angle),math.sin(self.angle)
        self.axes=np.array([[c,s],[-s,c]])
        self.origin=np.array([self.x,self.y])
    def point(self,a,b):
        P=self.origin+np.array([a,b])@self.axes
        return (float(P[0]),float(P[1]),self.z+a*self.sx+b*self.sy)
    def local(self,xy):return (np.asarray(xy)[...,:2]-self.origin)@self.axes.T
    def amend(self,V,F):
        from parkbed import split
        a,b=(V[F,:2].min(axis=1)-self.origin),(V[F,:2].max(axis=1)-self.origin)
        active=(a<.71).all(1)&(b>-.71).all(1)&(abs(V[F[:,0],2]-self.hint)<1.)
        if not np.any(active):return V,F
        triangles=V[F[active]].astype('f8')
        chart=np.concatenate([self.local(triangles),triangles],axis=2)
        # Fit a plane to the existing channel on a footprint just outside
        # the cast frame. We retain the transverse fall through the grate.
        heights=[]
        for u,v in [(0.,0.),(-.285,-.192),(.285,-.192),(-.285,.192),(.285,.192),
                    (.305,0.),(-.305,0.),(0.,.211),(0.,-.211)]:
            for f in chart:
                a,b,c=f[:,:2]
                mat=np.stack([b-a,c-a],axis=1)
                if abs(np.linalg.det(mat))<1e-10:continue
                p,q=np.linalg.solve(mat,np.array([u,v])-a)
                if p>=-1.e-6 and q>=-1.e-6 and p+q<=1.000001:
                    h=f[0,4]*(1-p-q)+f[1,4]*p+f[2,4]*q
                    heights.append((u,v,1.,h));break
        if len(heights)<4:return V,F
        pts=np.asarray(heights)
        self.sx,self.sy,self.z=map(float,np.linalg.lstsq(pts[:,:3],pts[:,3],rcond=None)[0])
        # Three rings. The last falls into the shadow under the slots.
        # Split on the corner diagonals so all four flanks drain inward.
        support=(.481,.338);seat=(.305,.217);lip=(.255,.166);throat=(.231,.139)
        cuts=[]
        for a,b in [support,seat,lip,throat]:
            cuts.extend([(1,0,a),(1,0,-a),(0,1,b),(0,1,-b)])
        verts=[];faces=[]
        for tri in chart:
            parts=[tri.tolist()]
            for du,dv,w in cuts:
                parts=[p for c in parts for p in split(c,[du*v[0]+dv*v[1]-w for v in c])]
            for poly in parts:
                start=len(verts)
                for u,v,x,y,z in poly:
                    outer=min((support[0]-abs(u))/(support[0]-seat[0]),(support[1]-abs(v))/(support[1]-seat[1]))
                    h=min(1.,max(0.,outer))
                    throat_gain=max(0.,min(1.,(lip[0]-abs(u))/(lip[0]-throat[0]),(lip[1]-abs(v))/(lip[1]-throat[1])))
                    z0=self.z+u*self.sx+v*self.sy-.015
                    verts.append((x,y,z+(z0-z)*h-.092*throat_gain))
                for q in range(1,len(poly)-1):faces.append((start,start+q,start+q+1))
        xyz,indices=np.unique(np.array(verts,dtype=V.dtype),axis=0,return_inverse=True)
        links=indices.ravel()[np.array(faces)]
        a,b,c=xyz[links,:2].astype('f8').transpose(1,0,2)
        area=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(c[:,0]-a[:,0])*(b[:,1]-a[:,1])
        if area.min()<-1.e-5:raise ValueError(('Drain triangles fold',self.name,area.min()))
        return np.vstack((V,xyz)),np.vstack((F[~active],len(V)+links[area>2.e-9].astype(F.dtype)))
    def placement(self):
        from kit import frame
        return frame(self.x,self.y,self.z-.0284,self.angle,-math.atan(self.sx),
                     math.atan(self.sy/math.sqrt(1+self.sx**2)))
    def nearby(self,x,y,r=.6):
        return abs(self.x-x)<r and abs(self.y-y)<r
    def omit(self,poly,width=.303,length=.216):
        # Clip an XY polygon with interpolated attributes against the
        # complement of the seating. Return a list of convex fragments.
        from parkbed import split
        out=[]
        for j,t in ((0,width),(1,length)):
            for sign in (-1,1):
                q,r=self.axes[j]*sign
                c=q*self.x+r*self.y+t
                values=[q*p[0]+r*p[1]-c for p in poly]
                if min(values)>=0:return out+[poly]
                if max(values)>0:
                    outer,poly=split(poly,values);out.append(outer)
        return out

@lru_cache(None)
def locations():
    import parkbed,bridge_grade as g,unity_grade
    from road_section import cross,world
    K=parkbed.kerbs()
    out={}
    def along(key,origin,orientation,indices,side,offset=.368):
        xy=np.asarray(origin[:2])
        best=None
        for j in indices:
            p=np.array(K[j]);q=p[:-1,:2]
            v=np.diff(p[:,:2],axis=0);s=np.linalg.norm(v,axis=1).clip(.0001)
            v/=s[:,None]
            dist=np.sum(v*(xy-q),axis=1).clip(.0,s)
            c=q+dist[:,None]*v;dif=np.linalg.norm(xy-c,axis=1)
            i=np.argmin(dif)
            if best is None or dif[i]<best[0]:
                a,b=v[i];point=c[i]+np.array([b,-a])*offset
                if np.dot(orientation,v[i])<0:a,b=-a,-b
                best=dif[i],point,math.atan2(b,a)
        err,(x,y),angle=best
        assert err<2.75,(key,err)
        out[key]=Receiver(key,float(x),float(y),origin[2],angle,side)
    for i,(s,j,d) in enumerate(MAIN):
        key='main'+str(i)
        x,y,z,r,t=cross(s)
        if d is not None:out[key]=Receiver(key,*world(s,d),math.atan2(r,-t),j,True)
        else:along(key,world(s,j*4.49),(-t,r),[86,144] if j<0 else [76,104],j)
    for i,(d,j) in enumerate(UNITY):
        along('unity'+str(i),g.world(j*4.625,-d,unity_grade.grade(d)),-g.A[1],[79] if j<0 else [109],j)
    for i,(d,j) in enumerate(ORCHARD):
        along('orchard'+str(i),g.world(6.14+j*2.21,-d,11.88),-g.A[1],
              [122] if j>0 else [120],j,.304)
    from park_grade import sd,E
    for ref,s,d,k,j in PARK:
        # increasing chainage along the kerb in the source. A connected
        # grate set has the same hinge line across neighboring frames.
        along('park'+ref,sd((s,d)),E,[k],j,.354 if ref not in ('P4','P5','P6') else .332)
    return out

def seated(data):
    for inlet in locations().values():
        for k in (('college','paving','concrete') if inlet.foot else ('asphalt','deck')):
            v=k+'V';f=k+'F'
            data[v],data[f]=inlet.amend(data[v],data[f])
            if inlet.z is not None:break
        if inlet.z is None:raise RuntimeError(('No channel at gully',inlet.name))
    return data

def clear_seats(pts):
    out=[pts]
    for rec in locations().values():
        if rec.nearby(pts[0][0],pts[0][1],1.92):
            out=[p for part in out for p in rec.omit(part)]
    return out
