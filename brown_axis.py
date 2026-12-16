"""OSM 97655812, metres from the southwest corner of Brown's west wall.
u east along Queen's Road, v uphill. z is always ODN, never terrace height.
"""
from math import sin,cos,pi
A=-.572468
C,S=cos(A),sin(A)
X=-481.-14.417*C+21.47*S
Y=225.-14.417*S-21.47*C
W=25.194
D=31.818
def xy(u,v):
    return X+u*C-v*S,Y+u*S+v*C
def back(x,y):
    return (x-X)*C+(y-Y)*S,(y-Y)*C-(x-X)*S
def view(p):
    return (*xy(*p[:2]),p[2])
def pose(name,eye,target,lens,shift=.0):
    return name,view(eye),view(target),lens,shift

def bed(verts):
    """Seat the terrace on the former terrain. LiDAR picks the dais up
    as a high spot. Only lower its covered core. Preserve the street,
    signals, kerbs and the rising University Road pavement at the corner.
    """
    import numpy as np
    x,y=verts[:,:2].T
    mask=(x>X-2.)&(x<X+27.)&(y>Y-20.)&(y<Y+7.)
    if not mask.any():return verts
    idx=np.flatnonzero(mask)
    u,v=back(x[idx].astype(float),y[idx].astype(float))
    target=(u>.716)&(u<W-.392)&(v>-3.885)&(v<2.33)
    verts[idx[target],2]=np.minimum(verts[idx[target],2],50.773)
    return verts
