"""Charlotte Street South from Great George to the houses on the bend.
t, w are absolute stations in the Great George frame. Increasing w runs
uphill. No change in plan area. The road boundaries come from kerbs 169/153.
"""
import numpy as np
from math import pi,atan
from functools import lru_cache

@lru_cache(None)
def margins():
    import george_grade as gg,parkbed
    out=[]
    for k in (169,153):
        u=gg.frame_pts(np.array(parkbed.old_kerbs()[k]))
        p=u[(u[:,0]>162)&(u[:,0]<174)&(u[:,1]>6.51)&(u[:,1]<82.43)]
        p=p[p[:,1].argsort()]
        out.append((p[:,1],p[:,0]))
    return out
def east(w):return np.interp(w,*margins()[0])
def west(w):return np.interp(w,*margins()[1])
def grade(w):
    return np.interp(w,[5.89,7.,10.95,17.31,24.12,29.04,37.79,48.74,63.24,77.74,83.],
                        [41.43,41.584,42.241,43.361,44.416,45.105,46.358,47.891,49.879,51.681,52.066])
def lift(v,side):
    import george_grade as gg
    u=gg.frame_pts(v)
    sel=(u[:,0]>159.24)&(u[:,0]<178.)&(u[:,1]>7.54)&(u[:,1]<79.46)
    if not sel.any():return v
    t,w=u[sel].T
    r=east(w);l=west(w)
    def ramp(x):return np.clip(x,0.,1.)
    strength=np.minimum.reduce([ramp((t-159.24)/(r-161.634)),ramp((177.657-t)/(175.813-l)),
                               ramp((w-7.54)/.338),ramp((79.46-w)/9.3)])
    strength=strength**2*(3.-2.*strength)
    h=grade(w)-.0164*np.minimum((l-r)*.5,abs(t-(l+r)*.5))+.019*np.maximum(0,np.maximum(t-l,r-t))
    # Hold the cross-street walk and start climbing beyond the final
    # through flag. A single sloping saddle carries both corner returns.
    frac=ramp((w-7.54)/8.37)
    low=np.interp(t,10.+np.arange(len(gg.H))*8.,gg.H)+.002
    h=(1-frac)*low+frac*(h+np.maximum(0,grade(15.91)-grade(w)))
    if side:h+=.127
    v[sel,2]+=strength*(h-v[sel,2])
    return v
# Some of the GIS paving triangles span both sides of a tree bay. Cut
# both axes before assigning the grade so the walk keeps its crossfall.
W=np.unique(np.r_[16.729,16.868,23.44,23.583,5.843,6.64,7.54,7.878,8.6,9.41,10.95,15.91,17.31,24.12,29.04,37.79,48.74,63.24,70.16,77.74,79.46,np.arange(11.,78.,3.73)])
T=np.unique(np.r_[159.01,159.11,160.512,160.688,159.24,177.657,np.arange(160.,177.5,.762)])
def splitfield(V,F):
    import george_grade as gg,park_grade as pg
    from parkbed import split
    u=np.c_[gg.frame_pts(V),V[:,2]]
    a=u[F,:2].min(axis=1);b=u[F,:2].max(axis=1)
    ok=(a[:,0]<T[-1])&(b[:,0]>T[0])&(a[:,1]<W[-1])&(b[:,1]>W[0])
    if not ok.any():return V,F
    def bands(P,cuts,idx):
        vs=[q[idx] for q in P]
        for cut in cuts[cuts.searchsorted(min(vs)+1.e-7,'right'):cuts.searchsorted(max(vs)-1.e-7)]:
            parts=split(P,[q[idx]-cut for q in P])
            if len(parts)==2:
                P,L=parts
                yield L
        yield P
    verts=[];faces=[]
    for src in u[F[ok]].tolist():
        for p in bands(src,T,0):
            for poly in bands(p,W,1):
                v=len(verts)
                verts.extend(poly)
                faces.extend((v,v+j,v+j+1) for j in range(1,len(poly)-1))
    pts=np.asarray(verts);pts[:,:2]=pts[:,:2]@gg.M+gg.C
    return pg.merge(V,F,ok,pts,faces)

def kerbs(k):
    for n in (153,169):
        import george_grade as gg
        seq=np.array(k[n]);u=gg.frame_pts(seq)
        out=[]
        for j,(l,r) in enumerate(zip(u,u[1:])):
            out.append(seq[j])
            if max(l[1],r[1])<5.843 or min(l[1],r[1])>79.46 or max(l[0],r[0])<159.24 or min(l[0],r[0])>177.657:continue
            div=set()
            for a,b,S in [(l[0],r[0],T),(l[1],r[1],W)]:
                if abs(a-b)>.000001:
                    div.update(q for q in (S-a)/(b-a) if .00001<q<.99999)
            out.extend(seq[j]+(seq[j+1]-seq[j])*q for q in sorted(div))
        out.append(seq[-1])
        k[n]=lift(np.array(out),False).tolist()
    return k
def land(D):
    import george_grade as gg
    for term in ('asphalt','concrete','paving','grass'):
        v=term+'V';f=term+'F'
        D[v],D[f]=splitfield(D[v],D[f])
        D[term+'V']=lift(D[term+'V'],term in ('concrete','paving'))
    # The lower storey at the turn has two basement windows. Cut
    # their area behind the retaining wall before building the rail.
    v=D['concreteV'];t,w=gg.frame_pts(v).T
    f=np.minimum.reduce(((t-159.01)/.1,(160.688-t)/.176,(w-16.729)/.139,(23.583-w)/.143))
    v[:,2]+=np.clip(f,0.,1.)*(41.927-v[:,2])
    # Raised turf finishes just below the paving edge at the post box.
    # Shift the actual field, without adding a second coplanar patch.
    v=D['grassV'];t,y=gg.chart(v)[:,:2].T
    a=np.clip((t-172.18)/.808,0,1)*np.clip((198.72-t)/4.2,0,1)
    v[:,2]+=.117*a*np.clip((9.942-y)/1.613,0,1)*np.clip((y-6.217)/.412,0,1)
    return D
def pos(w,s):
    import george_grade as gg
    return gg.xy(east(w)+s,w)
def project(p):return (*pos(*p[:2]),float(grade(p[0])))
def residents(park):
    import george_grade as gg
    for j,w in enumerate((22.697,31.124,36.259,42.639,48.174,57.931,63.315)):
        dt=west(w+.5)-west(w-.5)
        yaw=gg.theta-pi/2+atan(dt)+(pi if j in (0,3,4) else 0.)
        park(*gg.xy(west(w)-1.136,w),yaw,'car' if j not in (1,5) else 'suv',3813+j)
