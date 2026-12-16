"""Woodland Road to Park Row. Survey geometry in parkbed's local axes.
Keep EA data immutable. Cap the interpolated terrain UNDER the new structural
treads. Rebuild and navigation use the same triangulation. No Blender imports.
"""
import numpy as np
UPPER=52.812
# The two 23 tags along the next pair describe similar runs to the upper
# 11+12 flight. ~3.45 m between surveyed landings. Treat as 23 in total,
# retaining the two intermediate 1 m DSM plateaux. This is an interpretation.
# Each row is (horizontal start, end, first level, last level, count, width limits)
X_FLIGHTS=[
 (-7.416,-4.268,UPPER,51.162,11,-61.344,-56.404),
 (-2.664,1.113,51.162,49.362,12,-60.722,-56.409),
 (5.728,9.116,49.362,47.708,11,-57.671,-51.694),
 (12.741,16.762,47.708,45.904,12,-54.565,-49.487)]
Y_FLIGHT=(-47.613,-42.765,45.904,43.511,16,16.354,20.306)
# A ground-level check line. It avoids railings, doors and landing edges.
# The route goes UP, starting on the Park Row pavement.
ROUTE=[(20.412,-14.618),(20.428,-17.592),(19.185,-20.21),(18.416,-24.731),
       (18.304,-32.293),(18.304,-39.452),(18.329,-41.84),(18.329,-49.054),
       (18.362,-51.996),(17.094,-52.009),(11.736,-52.009),(10.184,-54.671),
       (4.102,-54.671),(3.824,-57.908),(2.386,-58.839),(-8.545,-58.839),
       (-11.996,-59.163),(-12.684,-62.152),(-12.613,-67.613),(-12.143,-71.768),(-11.847,-75.26),(-12.22,-76.9),(-13.98,-79.46)]
def stair_surface(x,y):
    """Lower the covered substrate, feathering to the old grade outside."""
    def mask(a,b,l,r,k):
        return np.clip(1-np.maximum.reduce([a-x,x-b,l-y,y-r])/k,0,1)
    h=np.interp(x,[-7.416,-4.268,-2.664,1.113,5.728,9.116,12.741,16.762],
                  [UPPER,51.162,51.162,49.362,49.362,47.708,47.708,45.904])
    limit=h-.236;limit=np.where(x< -7.61,UPPER-.146,limit)
    weight=np.maximum.reduce([mask(-16.42,-3.19,-61.391,-54.599,.285),mask(-3.419,1.46,-60.756,-56.282,.43),
      mask(1.294,4.081,-59.639,-55.573,.323),mask(3.01,5.831,-57.353,-48.3,.286),
      mask(5.661,12.863,-57.637,-51.68,.36),mask(9.014,16.874,-54.634,-49.339,.371)])
    y_level=np.interp(y,[-47.613,-42.765],[45.904,43.511])
    extra=mask(16.274,20.407,-54.812,-41.907,.214)
    limit=np.where(extra>0,np.minimum(limit,y_level-.204),limit)
    return limit,np.maximum(weight,extra)

def lower(v,f):
    from parkbed import local,T,origin
    xy=local(v);bb=xy[f]
    l,b=bb.min(1).T;r,t=bb.max(1).T
    choose=(r>-17.1)&(l<21.3)&(b<-41.0)&(t>-62.42)
    if not choose.any():return v,f
    pts=np.column_stack([xy,v[:,2]])
    lines=[np.unique(np.r_[np.arange(-17.,21.3,.56),[-17.15,-16.42,-7.416,-4.268,-2.664,1.113,3.0,5.728,9.116,12.741,16.36,16.762,20.306,21.31]]),
           np.unique(np.r_[np.arange(-62.36,-41.11,.56),[-62.461,-61.344,-60.722,-57.671,-56.409,-54.565,-51.694,-49.487,-47.613,-42.765,-41.85,-40.937]])]
    return clip_grade(v,f,pts,choose,lines,stair_surface,T,origin)

def clip_grade(v,f,pts,choose,lines,level,T,origin,raise_floor=False):
    """Refine only intersecting triangles. AOD and blend are evaluated at
    the new cut lines so an original long face cannot cross the new floor.
    """
    from parkbed import split
    vertices=[];tri=[]
    for points in pts[f[choose]]:
        pieces=[points.tolist()]
        for axis,values in enumerate(lines):
            mn,mx=points[:,axis].min(),points[:,axis].max()
            for u in values[(values>mn)&(values<mx)]:
                pieces=[half for poly in pieces for half in split(poly,[p[axis]-u for p in poly])]
        for poly in pieces:
            k=len(vertices)
            vertices.extend(poly)
            for i in range(1,len(poly)-1):tri.append((k,k+i,k+i+1))
    a,ix=np.unique(np.asarray(vertices).round(8),return_inverse=True,axis=0)
    cap,weight=level(*a[:,:2].T)
    difference=a[:,2]-cap
    a[:,2]-=weight*(difference if raise_floor else np.maximum(0,difference))
    a[:,:2]=a[:,:2]@T+origin
    a=a.astype(v.dtype)
    idx=np.ravel(ix)[np.asarray(tri)]
    u,q,r=a[idx,:2].astype('f8').transpose(1,0,2)
    d=q-u;e=r-u
    det=d[:,0]*e[:,1]-d[:,1]*e[:,0]
    assert det.min()>-.00012,det.min()
    return np.vstack((v,a)),np.vstack((f[~choose],idx[det>1e-9].astype(f.dtype)+len(v)))
