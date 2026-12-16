"""Continuous grade and kerb adjustments for two parallel side streets.

The low-resolution surface at Unity Street blends the basement light wells
with several metres of footway. The original fixed six metre channel also
runs between the parked cars. Use the BCC gullies and lighting positions,
observed parking layout and EA returns along the crown. Inferred edges, not
a cadastral highway survey. Units in metres, AOD. See road_markings.txt.
"""
import numpy as np
from math import ceil
import bridge_grade as g
from parkbed import split

# distance downhill from Park Street, bias of the south and north kerbs.
# The source edge slopes by 0.0388 m per metre beyond the short taper.
U=np.array([(20.46,0.,0.),(22.,-.169,-.014),(24.24,-.785,-.022),
    (27.636,-1.692,.024),(31.,-1.761,.091),(37.,-1.595,.151),
    (44.211,-1.383,.32),(52.,-1.034,.718),(60.547,-.712,1.037),
    (66.367,-.512,1.25),(73.424,-.461,1.621),(77.492,-.512,1.706),
    (80.24,-.271,1.211),(82.426,-.04,.569),(84.573,0.,0.)])
# Along the lower bend a short narrowing was squeezing the footway against
# the first shutter. The east walk follows the post beside Queenshilling.
F=np.array([(22.976,0.,0.),(24.216,.092,0.),(26.733,.334,0.),
    (29.183,.413,0.),(31.216,.373,0.),(33.985,.172,-.163),
    (36.321,0.,-.431),(39.82,0.,-.797),(41.149,0.,-.859),
    (43.581,0.,-.625),(46.118,0.,-.178),(47.633,0.,0.)])
def basis(stations,control,skew):
    # Exact piecewise-affine displacement, including the diagonal of
    # each control cell. Clip the kerbs and all terrain faces alike.
    left,right=stations[:,1:].T
    delta=np.stack([np.zeros(len(left)),left,left,right,right,np.zeros(len(left))],axis=1)
    knots=np.asarray(control)
    assert np.min(np.diff(knots+delta,axis=1))>.038
    return stations[:,0],knots,delta,skew
ORCHARD=np.array([(89.12,0.,0.),(90.261,.069,0.),(91.066,.422,-.468),
    (91.602,.736,-.781),(92.474,.851,-.941),(96.7,.886,-.949),
    (107.21,.823,-.892),(117.62,.761,-.909),(128.44,.743,-.917),
    (130.047,.671,-.814),(131.47,.061,-.13),(132.19,0.,0.)])
# Denmark Avenue runs across Unity. At the return of no. 9 the source
# polygon left only 96 mm between the painted wall and the kerb centre.
# The lower passage and its two frontages are visible from Orchard.
def avenue():
    # Fit the return of the actual kerb rather than smoothing the offset.
    # The surveyed polyline changes tangent near 7.115 m. Interpolating
    # offsets alone leaves that corner in both the stone and the paint.
    start=5.857
    stop=9.873
    length=stop-start
    X=np.unique(np.r_[np.linspace(start,stop,22),7.115])
    u=(X-start)/length
    y0=85.801
    original=np.interp(X,[start,7.115,stop],[y0,86.124,86.118])
    fair=y0+(87.254-y0)*(3.-2.*u)*u*u
    fair+=length*u*(1.-u)*((1.-u)*.2577+u*.0438)
    d=fair-original
    return np.vstack((np.column_stack((X,d,d)),
        [(14.34,.941,.941),(19.142,.771,.771),(21.17,.712,.712),
         (23.317,.357,.357),(27.88,0.,0.)]))
AVENUE=avenue()
# The open square beyond the cross street has parking on both sides.
# Allow the radius to run tangent into the two kerbs at its closed end.
COURT=np.array([(133.69,.0,.0),(136.215,-2.08,2.118),(138.171,-2.082,2.13),
    (144.376,-2.117,2.146),(160.693,-2.181,2.216),(173.68,-2.22,2.229),
    (175.255,-2.167,2.152),(176.221,-2.029,1.903),(176.9,-1.536,1.531),(181.,0.,0.)])
GRIDS=[basis(U,[-10.26,-1.295,-.967,4.684,5.04,9.631],.0388),
       basis(F,[23.89,30.518,33.931,35.785,39.51,44.218],0.),
       basis(ORCHARD,[-2.18,.114,1.254,6.227,7.343,9.142],-.02472),
       basis(COURT,[-6.176,-2.109,-1.224,4.718,5.463,9.884],-.01587),
       basis(AVENUE,[83.619,85.801,86.193,86.278,86.474,89.961],None)]
def remap(d,u,x,y,V):
    i=min(len(x)-2,max(0,np.searchsorted(x,d,side='right')-1))
    j=min(len(y)-2,max(0,np.searchsorted(y,u,side='right')-1))
    t=(d-x[i])/(x[i+1]-x[i]);s=(u-y[j])/(y[j+1]-y[j])
    val=V[i,j]*(1-max(t,s))+V[i+1,j+1]*min(t,s)
    return val+(V[i+1,j]*(t-s) if t>s else V[i,j+1]*(s-t))
def local(p,skew):
    a,b=g.local(p).T
    if skew is None:return np.column_stack((a,-b,p[:,2]))
    return np.column_stack((-b,a-skew*(b+20.1),p[:,2]))
def undo(t,skew):
    a,b,z=t
    if skew is None:return g.world(a,-b,z)
    return g.world(b-skew*(a-20.1),-a,z)
def inside(x,y,d,u,D,A):
    return (d<x[-1])&(D>x[0])&(u<y[-1])&(A>y[0])
def deform(tri,x,y,V,skew):
    rings=[tri]
    for ax,lim in enumerate((x,y)):
        l=min(p[ax] for p in tri);r=max(p[ax] for p in tri)
        for v in lim[(lim>l)&(lim<r)]:
            rings=[q for f in rings for q in split(f,[p[ax]-v for p in f])]
    for ring in rings:
        d=sum(t[0] for t in ring)/len(ring);u=sum(t[1] for t in ring)/len(ring)
        if not inside(x,y,d,u,d,u):
            yield [undo(p,skew) for p in ring]
            continue
        i=np.clip(np.searchsorted(x,d)-1,0,len(x)-2);j=np.clip(np.searchsorted(y,u)-1,0,len(y)-2)
        diag=[(p-x[i])*(y[j+1]-y[j])-(q-y[j])*(x[i+1]-x[i]) for p,q,z in ring]
        for poly in split(ring,diag):
            yield [undo((a,b+remap(a,b,x,y,V),z),skew) for a,b,z in poly]
def amend(v,f,grid):
    x,y,V,skew=grid
    p=local(v,skew);a=p[f,:2]
    use=inside(x,y,*a.min(1).T,*a.max(1).T)
    if not use.any():return v,f
    verts=[];faces=[]
    for tri in p[f[use]]:
        for part in deform(tri.tolist(),*grid):
            k=len(verts);verts.extend(part)
            faces.extend((k,k+j,k+j+1) for j in range(1,len(part)-1))
    pts,idx=np.unique(np.asarray(verts,dtype=v.dtype),axis=0,return_inverse=True)
    links=idx.ravel()[np.asarray(faces)]
    a,b,c=pts[links,:2].astype(float).transpose(1,0,2)
    det=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(b[:,1]-a[:,1])*(c[:,0]-a[:,0])
    if det.min() < -6.e-5:raise ValueError(('Invalid side street triangulation',det.min()))
    return np.vstack((v,pts)),np.vstack((f[~use],len(v)+links[det>2.e-9].astype(f.dtype)))
def grade(d):
    return np.interp(d,[16.,19.,21.,24.,28.,32.,36.,40.,44.,48.,52.,56.,60.,64.,68.,72.,76.,80.,84.],
        [17.108,16.911,16.783,16.589,16.312,16.065,15.801,15.546,15.265,15.006,14.744,14.498,14.253,13.995,13.736,13.488,13.207,12.96,12.745])
def foot(d,x):
    return grade(d)+.125+.015*np.clip(-x-3.64,0.,3.013)
def lightwell(v,f):
    from campus_grade import clip_grade
    xy=g.local(v);P=xy[f]
    a,b=P.min(1).T;c,d=P.max(1).T
    sel=(a<-1.43)&(c>-11.43)&(b<-18.21)&(d>-81.88)
    if not sel.any():return v,f
    lines=[np.array([-11.41,-9.337,-8.15,-6.373,-WALL-.113,-WALL+.065,-5.932,-4.29,-3.11,-2.54,-1.44]),
           -np.unique(np.r_[[v+j*off for a,b in WELLS for v,j in ((a,1),(b,-1))
                        for off in (-.043,.077)],18.22,21.266,25.938,26.187,26.306,35.852,36.16,39.933,
            40.111,47.538,47.775,50.525,50.581,56.06,56.334,61.381,61.51,65.,79.72,81.87,np.arange(23.,80.,2.)])[::-1]]
    def level(x,y):
        d=-y
        wt=g.clamp(np.minimum.reduce([(x+11.41)/2.061,(-1.44-x)/1.682,(d-18.22)/3.046,(81.87-d)/2.15]))
        # A real open well under each run of spear-point bars. The steps
        # and two entrances span the gaps between the three sections.
        # Both turnbacks sit on the public walking surface. Keep the
        # sharp transition into the well entirely within the brickwork.
        well=np.maximum.reduce([g.weight(d,a+.077,b-.077,.12) for a,b in WELLS])
        drop=g.clamp((.065-WALL-x)/.178)*well
        base=foot(d,x)
        return base+drop*(13.607-base),wt
    return clip_grade(v,f,np.column_stack((xy,v[:,2])),sel,lines,level,g.A,g.O,True)
WALL=6.094
WELLS=((26.306,36.455),(39.706,52.588),(56.031,64.874))
def driveway():
    from crossing_grade import Ramp
    # Vehicle entrance in the third Gothic bay. Follow the new channel
    # tangent with a broad apron, retaining a level strip inside the gate.
    r=Ramp(0,0,-1,1.516,2.31)
    r.O=np.asarray(g.world(-3.401,-54.203,0.)[:2])
    T=np.array([[-.00112,-1.],[-1.,.00112]])
    r.T=(T/np.linalg.norm(T[0]))@g.A
    r.height=grade(54.203)
    return r
DENMARK=np.array([(7.,84.247,12.64),(15.,84.739,12.44),(17.,84.862,12.29),
    (21.,85.108,11.91),(23.,85.231,11.78),(25.,85.354,11.74),(27.,85.516,11.74),
    (29.,85.755,11.84),(33.,86.235,11.97),(35.,86.474,12.),(37.,86.714,11.97),
    (41.,87.193,11.85),(47.,87.912,11.67)])
def denmark(x,d):
    q,h,z=DENMARK.T
    edge=np.interp(-x,q,h)
    # Model the sub-pavement cellars behind their ironwork, not as a
    # metre-and-a-half depression in the public footway.
    return np.interp(-x,q,z)+.127+.019*np.clip(edge-d,0.,4.6)
def return_walk(v,f):
    from campus_grade import clip_grade
    xy=g.local(v)
    a,b=xy[f].min(1).T;c,d=xy[f].max(1).T
    sel=(a<-7.89)&(c>-47.12)&(b<-76.58)&(d>-88.21)
    if not sel.any():return v,f
    lines=[-np.unique(np.r_[7.91,10.,12.2,14.,DENMARK[1:-1,0],38.,40.,42.11,45.,47.1])[::-1],
           -np.array([76.6,78.043,79.225,79.821,80.643,81.76,82.611,83.535,84.4,85.,86.,87.,88.19])[::-1]]
    def level(x,y):
        w=g.clamp(np.minimum.reduce([(-x-7.91)/4.29,(x+47.1)/4.99,(-y-76.6)/2.625,(y+88.19)/.449]))
        return denmark(x,-y),w
    return clip_grade(v,f,np.column_stack((xy,v[:,2])),sel,lines,level,g.A,g.O,True)
def court_walk(v,f):
    # The terrain interpolation at the end of Orchard Street blends
    # through the house into the higher back court. Keep that rise on
    # the far side of the wall. Hold the street-side flags at the kerb.
    from campus_grade import clip_grade
    xy=g.local(v)
    a,b=xy[f].min(1).T;c,d=xy[f].max(1).T
    choose=(a<15.9)&(c>-6.88)&(b<-169.86)&(d>-182.8)
    if not choose.any():return v,f
    lines=[np.array([-6.88,-3.136,-1.01,.12,2.,4.34,6.,8.6,10.87,11.974,15.9]),
           -np.array([169.86,171.25,173.211,174.479,175.53,176.411,177.182,177.74,
                     178.11,178.82,179.426,180.55,181.641,182.8])[::-1]]
    def level(x,y):
        w=g.clamp(np.minimum.reduce([(x+6.88)/3.41,(15.9-x)/3.69,
                       (-y-169.86)/3.56,(y+182.8)/3.074]))
        return (12.397+.0186*(-y-173.)+.0041*abs(x-4.11)),w
    return clip_grade(v,f,np.column_stack((xy,v[:,2])),choose,lines,level,g.A,g.O,True)
def ground(data):
    for k in ('asphalt','paving','concrete','grass','college'):
        v,f=data[k+'V'],data[k+'F']
        for grid in GRIDS:v,f=amend(v,f,grid)
        if k in ('paving','concrete'):
            v,f=lightwell(v,f)
            for ramp in crossings():v,f=ramp.amend(v,f)
            v,f=return_walk(v,f)
            v,f=court_walk(v,f)
        data[k+'V'],data[k+'F']=v,f
    return data
def kerbs(seg):
    for grid in GRIDS:
        x,y,V,skew=grid
        def move(point):
            d,u,z=point
            if inside(x,y,d,u,d,u):u+=remap(d,u,x,y,V)
            return undo((d,u,z),skew)
        for i,nodes in enumerate(seg):
            if len(nodes)<2:continue
            p=local(np.asarray(nodes),skew)
            if not inside(x,y,*p[:,:2].min(0),*p[:,:2].max(0)):continue
            new=[]
            for a,b in zip(p,p[1:]):
                if not inside(x,y,*np.minimum(a,b)[:2],*np.maximum(a,b)[:2]):
                    new.append(move(a));continue
                # Short segments bound the interpolation error where the
                # survey kerbs cross the diagonals at a shallow angle.
                cuts={0.,1.}
                for j,lim in enumerate((x,y)):
                    if abs(b[j]-a[j])<1.e-7:continue
                    cuts.update(float(v) for v in (lim-a[j])/(b[j]-a[j]) if 1.e-6<v<1-1.e-6)
                for s,t in zip(sorted(cuts),sorted(cuts)[1:]):
                    n=max(1,ceil((t-s)*np.linalg.norm(b-a)/.612))
                    for j in range(n):
                        new.append(move(a+(b-a)*(s+(t-s)*j/n)))
            # The last pin often belongs to a second kerb string as well.
            # Leaving just one half unwarped projects a blade into traffic.
            new.append(move(p[-1]));seg[i]=new
    for ramp in crossings():ramp.segments(seg)
    return seg

def crossings():
    from crossing_grade import Ramp
    end=Ramp(0,0,-1,.964,1.68,fan=.746,rounding=.57)
    end.O=np.asarray(g.world(-3.733,-80.261,0.)[:2])
    T=np.array([[.056,-1.],[-1.,-.056]])
    end.T=(T/np.linalg.norm(T[0]))@g.A
    end.height=grade(80.261)
    north=Ramp(0,0,1,.919,1.853,fan=.831,rounding=.72)
    north.O=np.asarray(g.world(5.212,-85.635,0.)[:2])
    T=np.array([[1.,-.2577],[.2577,1.]])
    north.T=(T/np.linalg.norm(T[0]))@g.A
    north.height=12.694
    return (driveway(),end,north)
