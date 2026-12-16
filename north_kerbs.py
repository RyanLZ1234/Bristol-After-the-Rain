"""A dropped curb is a feature of a joined surface, not an overlay.

Tactile paving and signal supports use the same positions but query heights
from the final triangles. Dimensions are estimates from the five controlled
crossings on the Triangle. Retain the previous hill sections elsewhere.
"""
from math import hypot
import numpy as np

# Survey IDs in city.json have both highway=traffic_signals and
# crossing=traffic_signals. The two special attributes (centre and controlled
# crossing) are often combined in one node at these junctions.
SITES=((-509.89,178.344),(-645.455,190.112),(-642.764,284.117),
       (-630.709,294.127),(-505.008,199.792))

def centre(x,y):
    return any(hypot(x-a,y-b)<.51 for a,b in SITES)

def controlled(row):
    x,y,_,_,_,kind=row
    return kind=='traffic_signals' and min(hypot(x-a,y-b) for a,b in SITES)<6.75

def survey(rows):
    return [row for row in rows if controlled(row)]

def refine(v,ramps):
    """Bisect the longest edge requiring a split. The rule depends only
    on that edge, and so recurses identically in the neighbouring face.
    Avoid a fine grid over the whole campus, and preserve coarse raster
    diagonals and all literal road/footway boundaries away from ramps.
    """
    if not ramps:return v
    xy=np.array([a[:2] for a in ramps])
    m=np.zeros(len(v),bool)
    t=v.mean(axis=1)
    for x,y in xy:
        m|=(np.abs(t[:,0]-x)<5.3)&(np.abs(t[:,1]-y)<5.3)
    if not m.any():return v
    out=[v[~m]]
    q=v[m]
    for _ in range(27):
        b=np.roll(q,-1,axis=1)
        mid=(b+q)*.5
        span2=((b-q)**2).sum(2)
        d2=np.full(span2.shape,1e6)
        for anchor in xy:
            d2=np.minimum(d2,((mid-anchor)**2).sum(2))
        # The flat central 2.7 m and two returning wings require smaller faces.
        targets=np.where(d2<2.68**2,.31,np.where(d2<3.41**2,.63,8.))
        span2[span2<=targets**2]=0.
        split=span2.max(1)>0.
        if not split.any():
            out.append(q)
            return np.concatenate(out)
        out.append(q[~split])
        ix=np.where(split)[0]
        j=span2[ix].argmax(1)
        a,b,c=q[ix,j],q[ix,(j+1)%3],q[ix,(j+2)%3]
        h=mid[ix,j]
        q=np.concatenate((np.stack([a,h,c],axis=1),np.stack([h,b,c],axis=1)))
    raise AssertionError('non-terminating kerb split')

def cutback(xy,ramps,drops):
    """A short flush lip and transverse wings. Aisle width and depth
    are independent. A circular depression made the curb rise under the
    last tactile slab. Treat small splitter islands from either side.
    """
    for x,y,u,v,side,kind in ramps:
        sel=(np.abs(xy[:,0]-x)<3.33)&(np.abs(xy[:,1]-y)<3.33)
        dx,dy=(xy[sel]-[x,y]).T
        length=np.abs(u*dx+v*dy)
        across=np.abs(u*dy-v*dx)
        if kind=='tankard':
            from tank_axis import DROPS
            half,flare,depth=DROPS[2 if side<0 else 0 if y<341. else 1][2:]
            taper=np.maximum(0.,(length-half)/flare)
            height=np.maximum(0.,(across-.157)/(depth+.457))
            drops[sel]=np.maximum(drops[sel],.119*np.clip(1.-np.maximum(taper,height),0.,1.))
            continue
        wings=np.maximum(0,(length-1.223)/1.038)
        rise=np.maximum(0,(across-.18)/1.635)
        q=np.clip(np.hypot(wings,rise),0,1)
        drops[sel]=np.maximum(drops[sel],.121*(1-q))
    return drops
