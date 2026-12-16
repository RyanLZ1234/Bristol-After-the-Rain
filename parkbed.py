"""Piecewise-affine fitting of the surveyed Park Row cross-section.

T04 land.npz and kerbs.json are kept intact. The same continuous map is
applied to the enlarged carriageway, paving, verge and their kerbs before
building BVHs or generating an object. No Proj, SciPy or GEOS is needed to
rebuild from the original triangulation. Positive Y is into 70 Park Row.
"""
from pathlib import Path
from functools import lru_cache
import math,json
import numpy as np
from terrace_plan import TERRACE
ROOT=Path(__file__).parent
BASE=np.array(TERRACE[186310092][-1][:2],dtype=float)
ex=BASE[1]-BASE[0];ex/=np.linalg.norm(ex)
T=np.array([ex,[-ex[1],ex[0]]])
origin=BASE[0]
angle=math.atan2(*ex[::-1])
def local(p):return (np.asarray(p)[...,:2]-origin)@T.T
def world(x,y):return np.array([x,y])@T+origin

# Change in y at the Wills side kerb (southbound cyclists) and shop kerb
# (westbound cyclists). The platforms at the loading bay absorb a cycle track.
# Widths are inferred from the dated council layout and OSM centreline.
profile=np.array([[-54.12,.0,.0],[-40.08,-1.22,.0],[-38.63,-1.39,1.112],
                  [-34.94,-1.44,2.764],[-21.66,-1.56,2.561],[-11.37,-1.72,2.421],
                  [-8.378,-1.818,2.307],[-5.23,-1.866,1.509],[-3.341,-1.908,.132],
                  [-2.561,-1.922,-.031],[4.72,-2.001,-.04],[10.713,-1.941,-.037],
                  [12.112,-1.909,-.018],[14.991,-1.774,1.318],[17.62,-1.549,1.977],
                  [23.611,-.806,2.221],[26.362,-.071,2.456],[28.34,0.,2.462],
                  [31.064,0.,2.244],[34.82,0.,1.604],[37.816,0.,.842],[40.118,0.,0.]])
xs=profile[:,0];ys=np.array([-17.115,-12.599,-11.116,-8.114,-5.211,-3.839,-.21])
change=np.array([[0.,f,f,.5*(f+n),n,n,0.] for _,f,n in profile])
assert (np.diff(ys+change,axis=1)>.18).all()
def warp(p):
    x,y=p[:2]
    if x<=xs[0] or x>=xs[-1] or y<=ys[0] or y>=ys[-1]:return tuple(p)
    i=np.searchsorted(xs,x,side='right')-1
    j=np.searchsorted(ys,y,side='right')-1
    a=(x-xs[i])/(xs[i+1]-xs[i]);b=(y-ys[j])/(ys[j+1]-ys[j])
    k=change[i,j]*(1-max(a,b))+change[i+1,j+1]*min(a,b)
    k+=change[i+1,j]*(a-b) if a>b else change[i,j+1]*(b-a)
    return (x,y+k,*p[2:])
def in_view(x,y,X,Y):
    return (X>xs[0])&(x<xs[-1])&(Y>ys[0])&(y<ys[-1])
def split(poly,v):
    """Split a convex ring at scalar zero, without inserting duplicate points."""
    if min(v)>=0 or max(v)<=0:return [poly]
    A=[];B=[]
    for i,(p,t0) in enumerate(zip(poly,v)):
        if t0>=0:A.append(p)
        if t0<=0:B.append(p)
        j=(i+1)%len(poly)
        if t0*v[j]<0:
            a=t0/(t0-v[j]);q=poly[j]
            x=tuple(u+(w-u)*a for u,w in zip(p,q))
            A.append(x);B.append(x)
    return [A,B]
def tri(poly):
    # First split at every crossed grid line. One diagonal per resulting
    # rectangle makes the deformation exactly affine in each subtriangle.
    faces=[poly]
    for axis,levels in enumerate((xs,ys)):
        m=min(p[axis] for p in poly);n=max(p[axis] for p in poly)
        for v in levels[(m<levels)&(levels<n)]:
            faces=[part for f in faces for part in split(f,[p[axis]-v for p in f])]
    for f in faces:
        x=sum(p[0] for p in f)/len(f);y=sum(p[1] for p in f)/len(f)
        if not in_view(x,y,x,y):
            yield f
            continue
        i=np.searchsorted(xs,x)-1;j=np.searchsorted(ys,y)-1
        a,b=xs[i:i+2];c,d=ys[j:j+2]
        for piece in split(f,[(u-a)*(d-c)-(v-c)*(b-a) for u,v,z in f]):
            yield [warp(p) for p in piece]

def amend(points,faces):
    xy=local(points)
    q=xy[faces]
    use=in_view(*q.min(axis=1).T,*q.max(axis=1).T)
    if not use.any():return points,faces
    region=np.column_stack((xy,points[:,2]))
    verts=[];new=[]
    for src in region[faces[use]]:
        for poly in tri(src.tolist()):
            start=len(verts);verts.extend(poly)
            for k in range(1,len(poly)-1):new.append((start,start+k,start+k+1))
    v=np.asarray(verts)
    v[:,:2]=v[:,:2]@T+origin
    v,ix=np.unique(v.round(8),return_inverse=True,axis=0)
    ix=np.ravel(ix)[np.array(new)]
    a,b,c=v[ix,:2].transpose(1,0,2)
    D=b-a;E=c-a
    det=D[:,0]*E[:,1]-D[:,1]*E[:,0]
    if det.min() < -1e-8:raise ValueError('Inverted surface',det.min())
    # Preserve all untouched vertices bit for bit. Remove float32 slivers at
    # clip boundaries before creating triangles for the rendering BVH.
    v=v.astype(points.dtype)
    a,b,c=v[ix,:2].astype('f8').transpose(1,0,2)
    D=b-a;E=c-a
    keep=(D[:,0]*E[:,1]-D[:,1]*E[:,0])>2.e-9
    return (np.vstack((points,v)),
            np.vstack((faces[~use],ix[keep].astype(faces.dtype)+len(points))))
@lru_cache(None)
def land():
    with np.load(ROOT/'land.npz') as original:data=dict(original)
    # Four triangles have a repeated index in the original OSM tessellation.
    # Filter them before either the physical BVH or the render sees them.
    # No coordinate rounding, point welding or area tolerance on valid faces.
    for key in ('pavingF','underfootF'):
        i,j,k=data[key].T
        data[key]=data[key][(i!=j)&(j!=k)&(k!=i)]
    for name in ('asphalt','paving','concrete','grass'):
        a=name+'V';b=name+'F'
        data[a],data[b]=amend(data[a],data[b])
        from campus_grade import lower
        data[a],data[b]=lower(data[a],data[b])
    import bridge_grade,crossing_grade
    import harris_grade,unity_grade
    import road_sump,crossing_ramps,park_grade
    data=unity_grade.ground(harris_grade.ground(crossing_grade.ground(bridge_grade.ground(data))))
    import george_grade
    data=george_grade.ground(park_grade.adjust(data,base_kerbs()))
    # Attach northern ground after the bridge/steps have been graded.
    import north_domain
    import street_weld
    data=street_weld.bed(data)
    return north_domain.insert(crossing_ramps.reshape(road_sump.seated(data)))

@lru_cache(None)
def old_kerbs():
    import park_grade
    return park_grade.kerbs(base_kerbs())

@lru_cache(None)
def kerbs():
    import george_grade
    return george_grade.kerbs(old_kerbs())

@lru_cache(None)
def base_kerbs():
    seg=json.loads((ROOT/'kerbs.json').read_text('utf-8'))
    for k,points in enumerate(seg):
        if len(points)<2:continue
        V=np.asarray(points)
        q=local(V)
        if not in_view(*q.min(axis=0),*q.max(axis=0)):continue
        S=np.column_stack((q,V[:,2]))
        rebuilt=[]
        for a,b in zip(S,S[1:]):
            if not in_view(*np.minimum(a,b)[:2],*np.maximum(a,b)[:2]):
                rebuilt.append(a);continue
            levels={0.,1.}
            for axis,cuts in enumerate([xs,ys]):
                d=b[axis]-a[axis]
                if abs(d)>1.e-8:
                    levels.update(float(t0) for t0 in (cuts-a[axis])/d if .000001<t0<.999999)
            # Every kerb segment in this view follows the re-shaped edges.
            for u,v in zip(sorted(levels),sorted(levels)[1:]):
                p=a+(b-a)*u;s=a+(b-a)*v
                n=math.ceil(math.dist(warp(p),warp(s))/.929)
                for j in range(max(1,n)):rebuilt.append(warp(p+(s-p)*(j/n)))
        rebuilt.append(warp(S[-1]))
        verts=np.array(rebuilt);verts[:,:2]=verts[:,:2]@T+origin
        seg[k]=verts.tolist()
    from crossing_grade import kerbs as lower_kerbs
    import bridge_grade
    import unity_grade
    return unity_grade.kerbs(lower_kerbs(bridge_grade.kerbs(seg)))

if __name__=='__main__':
    data=land()
    with np.load(ROOT/'land.npz') as original:
        def area(d,k):
            a,b,c=d[k+'V'][d[k+'F'],:2].astype('f8').transpose(1,0,2)
            return ((b-a)[:,0]*(c-a)[:,1]-(b-a)[:,1]*(c-a)[:,0]).sum()/2.
        import north_domain as nd
        total=0.
        # T41 replaces the whole hill and adds a northern strip. Use the
        # independently specified plan boundary. The removed surfaces include
        # overlapping lawn and water under Royal Fort's original pond.
        target=sum((b-a)*(nd.Y_LIMIT-y) for a,b,y in nd.BANDS)
        removed=0.
        for k in ('asphalt','paving','concrete','grass','water'):
            v=original[k+'V'];f=original[k+'F']
            t=v[f,:2].astype('f8')
            m=t.mean(axis=1)
            sel=nd.mask(*m.T)
            for p in t.transpose(1,0,2):
                assert np.all(nd.mask(*(p*.999+m*.001).T)==sel),('Crossing triangle',k)
            removed+=area({k+'V':v,k+'F':f[sel]},k)
        # A regraded channel may trade area with the College Green apron.
        # Count every surface on both bridge levels, including that apron.
        for k in ('asphalt','paving','concrete','grass','water','college','underpass','underfoot','deck','deckside'):
            diff=area(data,k)-area(original,k);total+=diff
            print(k,len(data[k+'F']),round(diff,5))
        print('Net plan area change',total)
        error=total+removed-target
        print('Northern plan',target,'removed',round(removed,4),'residual',round(error,5))
        assert abs(error)<.021
        print('Kerb parts',len(kerbs()))
