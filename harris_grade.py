"""Survey frames at City Hall, in metres AOD. The wings are close to,
but not quite, mirror images. End walls follow OSM 4309554. The tall roof
and the lower colonnade are split where the EA DSM drops, not at a map edge.
Works in a plain Python session as well as in Blender.
"""
from math import cos,sin,radians
import numpy as np
ORIGIN=np.array([-219.47,-212.21])
ANGLE=radians(69.65)
SPAN=6.344
BACK=27.254
PORCH=31.012
GATE=4.479
LAND=17.817
def axes(a):return np.array([[cos(a),sin(a)],[-sin(a),cos(a)]])
def pose(side):
    a=ANGLE-side*radians(32.4)
    q=ORIGIN+np.array([58.48*side,-18.33])@axes(ANGLE)
    x,y,u=(.064,-.049,.949) if side==1 else (.62,-.421,1.089)
    return q+np.array([x,y])@axes(a),a+radians(u)
def local(v,side=1):
    q,a=pose(side)
    return (np.asarray(v)[...,:2]-q)@axes(a).T
def world(x,y,z,side=1):
    q,a=pose(side)
    X,Y=q+np.array([x,y])@axes(a)
    return float(X),float(Y),float(z)
def waterline(v,f):
    # The old broad DTM triangles climbing out of the pool crossed the
    # surface in a saw-tooth line. Crop only the part buried by the water,
    # retaining wall or forecourt. Never raise the ground above the flags.
    from campus_grade import clip_grade
    M=axes(ANGLE)
    xy=(v[:,:2]-ORIGIN)@M.T
    w=xy[f];x,y=w.min(1).T;X,Y=w.max(1).T
    sel=(x<63.)&(X>-66.)&(y<9.14)&(Y>-37.)
    if not sel.any():return v,f
    def level(x,y):
        r=np.hypot(x,y+101.)-111.89
        wt=np.minimum.reduce([(62.7-np.abs(x+.92))/2.,(r+26.81)/2.,(-r-2.)/3.])
        return np.full(len(r),17.594),np.clip(wt,0.,1.)
    lines=[np.arange(-65.,63.,1.02),np.arange(-36.,9.,1.1)]
    return clip_grade(v,f,np.column_stack((xy,v[:,2])),sel,lines,level,M,ORIGIN)

def ground(D):
    # Gently cut away only ground buried under the gate and loggia.
    # Old triangles climb to the viaduct under the recessed door.
    from campus_grade import clip_grade
    for k in ('concrete','paving','college','grass','asphalt'):
        v=D[k+'V'];f=D[k+'F']
        if k in ('concrete','asphalt','college'):v,f=waterline(v,f)
        for side in (1,-1):
            q,a=pose(side)
            xy=local(v,side);w=xy[f]
            x,y=w.min(1).T;X,Y=w.max(1).T
            for rear in (True,False):
                lo,hi=(26.26,31.67) if rear else (-.24,9.81)
                select=(x<10.9)&(X>-10.9)&(y<hi)&(Y>lo)
                if not select.any():continue
                def adjust(x,y):
                    if rear:
                        # Hide excess height *inside* the raised foot. Road
                        # and kerb outside the end piers remain untouched.
                        limit=np.where(x*side<0.,9.89,6.757)
                        width=np.where(x*side<0.,2.85,.60)
                        alpha=np.minimum.reduce([(limit-abs(x))/width,(y-26.267)/.64,(31.22-y)/.75])
                        return np.full(len(x),13.109),np.clip(alpha,0.,1.)
                    alpha=np.minimum.reduce([(10.75-abs(x))/3.481,(y+.23)/1.88,(9.8-y)/1.767])
                    return np.full(len(x),LAND-.037),np.clip(alpha,0.,1.)
                lines=[np.array([-10.75,-9.88,-8.51,-7.27,-6.76,-6.11,-5.18,-2.,0,2.,5.18,6.11,6.76,7.27,8.51,9.88,10.75]),
                       np.array([26.27,26.944,27.32,28.71,29.89,30.466,30.99,31.22,31.63])
                       if rear else np.array([-.23,.76,2.13,4.48,6.8,8.634,9.798])]
                v,f=clip_grade(v,f,np.column_stack((xy,v[:,2])),select,lines,adjust,axes(a),q,not rear)
                xy=local(v,side);w=xy[f]
                x,y=w.min(1).T;X,Y=w.max(1).T
        D[k+'V']=v;D[k+'F']=f
    return D
