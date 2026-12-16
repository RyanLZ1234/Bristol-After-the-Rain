"""Local section for the stacked carriageways on the 1871 Park St viaduct.
The upper deck and its kerb lines stay exactly where they were. The underpass
is a second independent set of triangles. Only adjacent lower entries and
stair wells are levelled. The old viaduct frame is retained for continuity.
"""
import math
import numpy as np
from functools import lru_cache
O=np.array([-163.92,-145.616])
A=np.array([[-.6226,.78253],[-.78253,-.6226]])
A/=np.linalg.norm(A[0])
THETA=math.atan2(A[0,1],A[0,0])
def local(v):return (np.asarray(v)[...,:2]-O)@A.T
def world(x,y,z):
    p=O+np.array([x,y])@A
    return (float(p[0]),float(p[1]),float(z))
def street(x):return 17.69949+.027516*x
def lane(x,y):return 12.17+.022*x+.047*y
def upper(y):return 36.31-.112*y
def lower(y):return 26.509-.078*y
def centre(y):return 32.015-.044*y
# Each flight is a rectangle. End elevation is the level of the bottom
# landing. The first nosing starts at the recorded top edge, not under it.
WEST=13.348
EAST=12.713
WEST_X=20.165
EAST_X=39.195
WEST_TOP=street(WEST_X)
EAST_TOP=street(EAST_X)
WEST_MID=WEST+(WEST_TOP-WEST)*19/38
WEST_LOW=WEST+(WEST_TOP-WEST)*4/38
EAST_MID=EAST+(EAST_TOP-EAST)*15/33
FLIGHTS={
 'City Hall upper':(WEST_X,8.977,WEST_X,16.068,WEST_TOP,WEST_MID,19,1.877),
 'City Hall return':(22.565,16.068,22.565,11.917,WEST_MID,WEST_LOW,15,1.88),
 'Frog Lane apron':(23.586,10.947,24.864,10.947,WEST_LOW,WEST,4,1.936),
 'Park Street east':(EAST_X,-8.977,EAST_X,-14.822,EAST_TOP,EAST_MID,18,1.726),
 'Frogmore Street':(37.137,-14.822,37.137,-10.368,EAST_MID,EAST,15,1.731)}
PADS={
 'City Hall turn':(19.207,23.533,16.056,18.036,WEST_MID),
 'City Hall corner':(21.615,23.59,9.959,11.938,WEST_LOW),
 'Frogmore turn':(36.265,40.066,-16.785,-14.81,EAST_MID)}
def clamp(x):return np.clip(x,0.,1.)
def weight(x,a,b,d):return clamp(np.minimum(x-a+d,b+d-x)/d)
def restaurant(X,y,Z,road):
    """Remove the steep ramp across the restaurant pavement caused by
    mixing the wall with the one-metre terrain sample. The anchor is the
    eastern channel of the unadjusted road. Fade across its centre and at
    the next corner. The physical kerbs use this transformation too.
    """
    a=-y
    old=np.interp(a,[13.,18.,22.,27.,34.,42.],[35.09,36.08,36.82,37.51,38.41,39.48])
    dz=np.interp(a,[13.,14.5,16.,17.5,19.,22.,24.25,28.,31.,35.,42.],
                   [12.37,12.38,12.435,12.554,12.66,12.776,12.821,12.844,12.877,12.939,13.02])
    # Leave the island and both landings undisturbed.
    f=clamp((a-13.34)/4.18)*clamp((41.7-a)/7.33)
    u=X-old
    offset=f*np.interp(u,[-4.,-.27,.3,5.],[0.,1.,1.,0.])*np.interp(a,[17.,25.,29.,34.],[1.025,.904,.958,1.20])
    # The east mouth flares slightly beside the priority island. The
    # constrained kerb follows the short wall outside the lowest step.
    x=X-offset+.353*weight(a,10.91,13.21,1.88)*weight(u,-.98,.16,1.791)
    Z=Z+weight(a,12.164,15.236,2.72)*weight(u,-2.13,.24,1.67)*(.117 if road else .025)
    if not road:
        high=dz+.128+.025*np.clip(x-old+f,0.,3.74)
        Z=Z+(high-Z)*f*weight(u,-.08,3.86,1.15)
    # A shallow flare lets the priority island sit in the wider mouth.
    # Keep the kerb tangent continuous as the nearer retaining wall turns.
    fair=np.interp(a,[9.25,10.715,11.62,12.52,13.39,14.32,15.25,16.13,17.21,17.93,18.83,19.74,20.64],
                    [0.,.028,.026,-.048,-.139,.038,.157,.192,.231,.185,.083,.024,0.])
    x+=fair*weight(x,34.22,35.45,1.88)
    # The old DTM picks up the building just east of the road and raises
    # one edge by 22% over a single triangle. Tie both channels to a
    # measured section with a low camber, matching the adjoining stairs.
    key=[9.,10.,11.,12.,13.,14.,15.,16.,17.,18.,19.,20.,21.,22.,24.,26.,28.]
    west=np.interp(a,key,[12.41,12.366,12.323,12.293,12.277,12.275,12.287,12.318,
                        12.361,12.42,12.476,12.544,12.623,12.712,12.858,13.016,13.16])
    east=np.interp(a,key,[12.503,12.481,12.47,12.463,12.459,12.466,12.485,12.512,
                        12.545,12.591,12.651,12.703,12.741,12.782,12.817,12.844,12.865])
    A=np.interp(a,key,[30.09,30.17,30.22,30.25,30.296,30.34,30.39,30.45,
                     30.50,30.57,30.64,30.73,30.82,30.93,31.15,31.35,31.55])
    B=np.interp(a,key,[34.40,34.70,35.03,35.24,35.33,35.326,35.267,35.23,
                     35.209,35.257,35.34,35.48,35.67,35.873,36.2,36.46,36.69])
    t=clamp((x-A)/(B-A))
    if road:
        section=west+(east-west)*t+.065*t*(1.-t)
        Z+=weight(a,11.3,22.42,2.299)*weight(x-A,-.1,B-A+.1,.87)*(section-Z)
    else:
        lip=west+(east-west)*t+.125
        Z+=weight(a,11.3,22.42,2.299)*weight(np.minimum(abs(x-A),abs(x-B)),0.,.094,.793)*(lip-Z)
    return x,Z
def shop_floor(v,f):
    # Surveyed endpoints 6 and 5 on OSM way 380874334. Refine this short
    # rectangle separately: some original paving triangles run into the
    # building for several metres. Keep the exposed pavement intact.
    from campus_grade import clip_grade
    P=np.array([-173.289,-106.144])
    U=np.array([-166.815,-98.835])-P;U/=np.linalg.norm(U)
    T=np.array([U,[-U[1],U[0]]])
    xy=(v[:,:2]-P)@T.T
    rect=xy[f]
    a,b=rect.min(1).T;c,d=rect.max(1).T
    sel=(a<10.35)&(c>-.423)&(b<3.616)&(d>-.341)
    if not sel.any():return v,f
    lines=[np.array([-.42,-.017,9.771,10.346]),np.array([-.34,-.149,.015,.405,2.978,3.122,3.614])]
    def level(x,y):
        return np.full(len(x),12.983),weight(x,-.017,9.771,.399)*weight(y,-.015,3.122,.322)
    return clip_grade(v,f,np.column_stack((xy,v[:,2])),sel,lines,level,T,P)
def upper_apron(v,f):
    # Behind the eastern deck cut, the old exposed ground fell 2.8 m
    # between the pedestrian crossing and the door at no. 2. Carry the
    # deck to the threshold, with the drop hidden behind the building.
    from campus_grade import clip_grade
    xy=local(v);rect=xy[f]
    a,b=rect.min(1).T;c,d=rect.max(1).T
    sel=(a<21.52)&(c>10.76)&(b<-8.911)&(d>-11.373)
    if not sel.any():return v,f
    lines=[np.array([10.79,12.54,15.1,18.,20.85,21.12,21.49]),
           np.array([-11.37,-10.56,-10.36,-10.,-9.001,-8.915])]
    def level(x,y):
        t=clamp((x-10.82)/2.54)*clamp((21.478-x)/.37)*clamp((y+11.35)/.822)*clamp((-8.918-y)/.076)
        return street(x)-clamp((-9.-y)*.59)*.006,t
    return clip_grade(v,f,np.column_stack((xy,v[:,2])),sel,lines,level,A,O,True)
def revised(v,road,inside):
    """Retain the two level mouths of the existing cut and narrowing.
    Keep a flat area at the bottom of each return flight. Taper the
    adjustment to zero at the existing road before the next building.
    """
    w=local(v)
    x,y=w.T
    z=v[:,2].astype(float)
    rel=x-centre(y)
    taper=clamp((23.6-abs(y))/13.1)
    shift=np.interp(rel,[-6.59,-3.05,3.05,6.59],[0.,.69,-1.146,.0])*taper
    X=x+shift
    cover=weight(rel,-3.29,3.29,2.76)*taper
    ref=lane(X,y)+(0 if road else .125)
    if inside:Z=ref
    else:Z=z+cover*(ref-z)
    if not road and not inside:
        f=weight(X,18.934,26.31,.93)*weight(y,8.987,18.213,.62)
        g=weight(X,36.04,40.922,.86)*weight(y,-16.833,-8.97,.552)
        Z=Z+(WEST-Z)*f+(EAST-Z)*g
    if not inside:X,Z=restaurant(X,y,Z,road)
    return np.column_stack((np.column_stack((X,y))@A+O,Z))
def stitch(v,f):
    """Resolve T junctions in the source triangulation before deformation.

    Only pair exposed edges with a common index at *both* ends. A middle
    vertex exactly on their chord in plan may have a different elevation
    from that chord in space. Reuse the existing vertex on both faces.
    Never weld separate floors, move a point or close a footprint hole.
    """
    from collections import defaultdict
    x,y=local(v).T
    inside=(x>13)&(x<48)&(y>-45)&(y<26)
    for iteration in range(6):
        sel=inside[f].any(axis=1)
        t=f[sel]
        pairs=np.sort(t[:,[(0,1),(1,2),(2,0)]].reshape(-1,2),axis=1)
        e,n=np.unique(pairs,axis=0,return_counts=True)
        links=defaultdict(set)
        exposed=e[(n==1)&inside[e].all(axis=1)]
        for i,j in exposed:links[i].add(j);links[j].add(i)
        # A quadtree edge can abut 2, 3 or 4 smaller triangles. Walk
        # every collinear sub-edge, requiring a path to the same final
        # index. A nearby edge in a different layer must never qualify.
        middle={}
        for i,j in exposed:
            a=v[j,:2].astype(float)-v[i,:2]
            L=a@a
            if L<1.e-8:continue
            todo=[(i,0.,None)]
            while todo:
                m,t0,via=todo.pop()
                if via is not None and j in links[m]:
                    middle[i,j]=middle[j,i]=via
                    break
                for k in links[m]:
                    if k==j:continue
                    b=v[k,:2].astype(float)-v[i,:2]
                    u=(a@b)/L
                    if u>t0+1.e-6 and u<1.-1.e-6 and abs(a[0]*b[1]-a[1]*b[0])<1.e-6*math.sqrt(L):
                        todo.append((k,u,k if via is None else via))
        if not middle:break
        out=[]
        for a,b,c in t:
            for p,q,s in [(a,b,c),(b,c,a),(c,a,b)]:
                k=middle.get((p,q))
                if k is None:continue
                out.extend([(p,k,s),(k,q,s)])
                break
            else:out.append((a,b,c))
        f=np.vstack((f[~sel],np.asarray(out,dtype=f.dtype)))
    return f
def ground(D):
    for name in ('underpass','underfoot','asphalt','paving','concrete','college','grass'):
        road=name in ('underpass','asphalt');inside=name.startswith('under')
        v=D[name+'V'];f=D[name+'F']
        q=local(v)
        if inside:ix=np.full(len(v),True)
        else:ix=(q[:,0]>17.351)&(q[:,0]<45.01)&(q[:,1]>-41.724)&(q[:,1]<23.621)&(abs(q[:,1])>=8.995)
        if not ix.any():continue
        if not inside and name!='college':
            f=D[name+'F']=stitch(v,f)
        m=v.copy();m[ix]=revised(v[ix],road,inside)
        # Long thin triangles may straddle the narrowing. Never leave a
        # folded surface for a Blender collision ray or walking map.
        changed=ix[f].any(1)
        def areas(pts):
            a,b,c=pts[f[changed],:2].astype(float).transpose(1,0,2)
            return (b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(b[:,1]-a[:,1])*(c[:,0]-a[:,0])
        before=areas(v)
        after=areas(m)
        bad=(after*before<0)&(abs(before)>1.e-9)
        if bad.any():
            raise RuntimeError(('viaduct narrowing folds a face',name,bad.sum(),after[bad].min()))
        D[name+'V']=m
        if not inside and not road:
            D[name+'V'],D[name+'F']=upper_apron(*shop_floor(m,f))
    return D
def kerbs(seg):
    for i,nodes in enumerate(seg):
        if len(nodes)<2:continue
        v=np.array(nodes);x,y=local(v).T
        change=((abs(x-centre(y))<5.761)&(abs(y)>=8.997)&(abs(y)<23.606)|(x>30.)&(x<45.)&(y<-13.9)&(y>-41.72))&(v[:,2]<15.34)
        if not change.any():continue
        v[change]=revised(v[change],True,False)
        seg[i]=v.tolist()
    return seg
