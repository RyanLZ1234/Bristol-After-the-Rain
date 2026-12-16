"""Weathered work at the former college. Unit dimensions from the visible
bond, cap and post widths. Mortar, brick and stone remain separate solids.
The visible drip levels travel with the wall and don't assume a level street.
"""
from math import pi,cos,sin,hypot,ceil,exp,sqrt
from random import Random
import kit
from kit import box,mesh,frame,mat,Vector
from terrace import M
from harris import block

FACING=[M(c,'brick.facing') for c in ('99513A','9D513D','A1533B','98503E','944B39','A55339',
                                   '8B483A','964938','8F4B39','A14E37','974937','994938')]
HEADER=[M(c,'brick.facing') for c in ('833F34','844438','894637','894532','7B4439','6F3E34')]
MORTAR=M('81614C','stone.bed')
DARK=M('635144','stone.bed')
PLASTER=M('91826B','stone.bed')
CAPS=[M(c,'stone.coping') for c in ('A49A83','918972','978F7D','9A9281','A79F8E','A59B85')]
ASHLAR=M('C5AF88','stone.bath')
ASHLAR2=M('CAB896','stone.bath')
SOFT=M('A49980','stone.bath')
TREAD=M('736E61','stone.tread')
LIP=M('928878','stone.tread')
TRAP=M('4B4844','stone.tread')
PITCH=.0746
# Head, foot and bounding box of each built panel. Used to retain the
# vertical distance beneath a projecting cap across individual joints.
PANS=[]
BREAKS=[]
def drip_level(x,X,y,Y,V):
    xf=kit._stack[-1]
    a,b,_=xf@Vector((x,y,0))
    c,d,_=xf@Vector((X,Y,0))
    key=xf.to_3x3()
    u,v,_=key@Vector((1,0,0))
    PANS.append((a,b,u,v,X-x,Y-y,float(V)))

def attributes(data,v):
    import numpy as np
    if not PANS:return
    x,y=v[:,:2].T
    level=np.full(len(x),-100.,dtype='f')
    near=np.full(len(x),.086,dtype='f')
    for X,Y,u,w,L,D,h in PANS:
        p=(x-X)*u+(y-Y)*w
        q=(y-Y)*u-(x-X)*w
        # Prefer the panel containing the sample, including the skirt
        # under its overhang. Vertices inside an abutment are hidden.
        score=np.maximum(abs(p-L*.5)-L*.5,abs(q-D*.5)-D*.5)
        mask=score<near
        level[mask]=h
        near[mask]=score[mask]
    attr=data.attributes.new('Bristol overhang','FLOAT','POINT')
    attr.data.foreach_set('value',level)
    if not BREAKS:return
    # Interpolate a continuous coordinate, not a distance measured at
    # each corner. A narrow drip can fall in the middle of a stretcher.
    # Integer stations are the actual joints or missing pieces of stone.
    course=np.full(len(x),.5,dtype='f')
    flow=np.zeros(len(x),dtype='f')
    width=np.ones(len(x),dtype='f')
    best=np.full(len(x),.093,dtype='f')
    for X,Y,u,w,L,D,h,stations,strength in BREAKS:
        along=(x-X)*u+(y-Y)*w
        across=(y-Y)*u-(x-X)*w
        score=np.maximum(abs(along-L*.5)-L*.5,abs(across-D*.5)-D*.5)
        score=np.maximum(score,abs(level-h)-.061)
        mask=score<best
        if not mask.any():continue
        best[mask]=score[mask]
        p=along[mask]
        knots=np.asarray(stations)
        j=np.clip(np.searchsorted(knots,p),1,len(knots)-1)
        span=knots[j]-knots[j-1]
        course[mask]=j-1+(p-knots[j-1])/span
        width[mask]=span
        flow[mask]=np.interp(p,knots,strength)
    for name,d in [('Coping / joint',course),('Coping / width',width),('Coping / flow',flow)]:
        attr=data.attributes.new(name,'FLOAT','POINT')
        attr.data.foreach_set('value',d)

def dressed(a,b,y,Y,z,Z,m,r,wear=.012,cap=.0,chip=.47,brick=False,dish=0,*,square=(False,False)):
    """Convex arrises and local breakout on all faces of a dressed stone.
    Chamfer, damage and variation in face depth are actual section changes.
    The lower inset is smaller than the rolled lip at the exposed face.
    """
    W=b-a;D=Y-y;H=Z-z
    if min(W,D,H)<.002:return
    r0=min(wear*1.12,.131*min(W,D),H*.207)
    cut=min(cap,.183*min(W,D),.38*H)
    n=1 if brick else (6 if cap else 4)
    unit=.045 if brick else .017 if cap else .052
    # Fillet centres followed by intermediate samples on the long runs.
    # Apply erosion to the ledge at a given station around the profile.
    C=[(b,y,-pi/2,D),(b,Y,0,W),(a,Y,pi/2,D),(a,y,pi,W)]
    tape=[]
    for x,t,theta,length in C:
        for k in range(n+1):
            u=theta+pi*.5*k/n
            tape.append((x,t,cos(u),sin(u),True))
        N=max(1,ceil((length-2*r0)/unit))
        xx,tt=C[(C.index((x,t,theta,length))+1)%4][:2]
        u=theta+pi/2
        for i in range(1,N):
            f=i/N
            tape.append((x+(xx-x)*f,t+(tt-t)*f,cos(u),sin(u),False))
    n=len(tape)
    broken=[0.]*n
    if r.random()<chip:
        for j in range(r.randint(1,2 if brick else 4)):
            i=r.randrange(n);s=r.choice((1,1,2) if brick else (1,2,2,3,4))
            k0=r.uniform(.32,2.377)*r0
            for k in range(-s,s+1):
                R=(i+k)%n
                broken[R]=max(broken[R],k0*r.uniform(.61,1.)*(1-abs(k)/(s+.164)))
    V=[];F=[];stops=[]
    for i,(x,t,u,v,corner) in enumerate(tape):
        if corner:
            dx=1 if x==a else -1
            dy=1 if t==y else -1
        else:
            dx=1.-2*(x-a)/W;dy=1.-2*(t-y)/D
        k=r.uniform(-.321,.279)*r0 if brick else r.uniform(-.141,.176)*r0
        # Do not widen the gap at every course. Score the upper edge
        # and break out only a few short lengths of the dressed arris.
        crack=min(.121*min(W,D),.203*H,broken[i])
        skew=r.uniform(-.104,.143)*r0
        hollow=dish*exp(-((x-(a+b)*.5)/(W*.305))**2)*max(0,(Y-t)/D)
        lo=z+skew*.39
        hi=Z-hollow+skew*.317
        lift=hi-lo
        rust=1.+.026*sin(12.37*x+34.2*t+Z*2.147)+.015*sin(6.21*t-46.18*x)
        lip=min((cut+.951*r0)*rust+crack,lift*.416)
        low=min(.664*r0+max(0,-skew),lift*.224)
        bands=[(lo,low*.882),(lo+low,k)]
        if not brick:bands.append((lo+.357*lift,k*.839))
        if cap:
            # A weathered 45-degree chamfer has a radius at both ends.
            # Local arris loss changes the vertical face, not the bed.
            bands.extend([(hi-lip*1.119,k+.041*crack),(hi-lip*.972,k*.79+.042*lip),
                       (hi-.784*lip,lip*.172+k*.71),(hi-.325*lip,lip*.638+k*.438),
                       (hi-.103*lip,lip*.854+k*.322),(hi-.021*lip,lip*1.001+k*.214),
                       (hi,lip*1.133+k*.141)])
        else:
            bands.extend([(hi-lip,k+.031*crack),(hi-.356*lip,lip*.426+k*.49),
                         (hi,lip*1.072+k*.181)])
        # A capping course has a continuous weathering along the
        # pavement and square beds between adjacent stones. A thin
        # residual chamfer is hand-tooled at the top of the bed.
        square_end=square[0] if dx>0 else square[1]
        stops.append([(x+dx*(r0+(min(e,.0032)+max(0.,e-.0032)*.042 if square_end else e))+u*r0,
                       t+dy*(r0+e)+v*r0,h) for h,e in bands])
    layers=len(stops[0])
    for k in range(layers):
        for i in range(n):
            V.append(stops[i][k])
            if k:
                j=(k-1)*n+i;l=(k-1)*n+(i+1)%n
                F.append((j,l,l+n,j+n))
    F.append(tuple(range(n-1,-1,-1)))
    F.append(tuple(range(n*(layers-1),n*layers)))
    mesh(V,F,m)
    if cap:
        # Return the actual damaged arris on the street side.
        return [(x,loss) for (x,t,u,v,c),loss in zip(tape,broken)
                if v<-.68 and t<=y+.002 and a+.092<x<b-.092 and loss>.0068]

def brickwork(a,b,y,Y,z,Z,r,rear=False,left=False,right=False,head=True,aged=True):
    """Flushed old lime bed behind staggered clay stretchers. Header
    closures alternate at exposed corners. Leave no hollows on returns."""
    if head:drip_level(a,b,y,Y,Z)
    h=(Z-z)/max(1,round((Z-z)/PITCH))
    core=r.uniform(.00212,.00312)
    block(a+core if left else a,b-core if right else b,y+core,Y-core if rear else Y,z,Z,
          r.choice([MORTAR,DARK,MORTAR]) if aged else MORTAR)
    def run(x,X,y,s,k,edge=0):
        w=X-x
        if w<.031:return
        # English cross bond with an occasional replaced stretcher.
        module=.2214
        shift=(.5 if (k+edge)%2 else 0.)*module
        n=round(w/module)
        if n<1:return
        phase=k%10 in (2,6,9) and w>.49
        if phase:
            n=2*n
            shift=0.
        module=w/n
        breaks=[x]+[x+j*module+shift+r.uniform(-.0033,.0033)
                        for j in range(n) if .038<j*module+shift<w-.038]+[X]
        for j,(u,U) in enumerate(zip(breaks,breaks[1:])):
            dark=r.random() < (.352 if U-u<.166 else .079)
            paint=r.choice(HEADER if dark else FACING)
            gap=r.uniform(.0028,.0053)
            offset=r.uniform(-.00291,.00049)
            p=u+gap if u!=x else u+.00076
            q=U-gap if U!=X else U-.00074
            dressed(p,q,y+offset,y+.0292,s+r.uniform(.0027,.0052),s+h-r.uniform(.0022,.005),
                    paint,r,wear=r.uniform(.0012,.00331),chip=.384 if aged else .222,brick=True)
    for k in range(round((Z-z)/h)):
        s=z+h*k
        # Turn one brick right round the exposed corner. Cutting four
        # independent skins leaves a vertical black slash and two sets
        # of mortar lines at the arris. Alternate long and short returns.
        D=Y-y;W=b-a
        rw=min(W*.421,.2214 if k%2 else .1107)
        depth=min(D*(.5 if rear else .864),.1107 if k%2 else .2214)
        for active,x,t,sign in ((left,a,1.,0),(right,b,-1.,1)):
            if not active:continue
            p,q=sorted([x-t*r.uniform(.00063,.00294),x+t*(rw-r.uniform(.003,.0047))])
            for back in range(1+int(rear)):
                low,Y0=(Y-depth+.004,Y+r.uniform(-.00043,.003)) if back else (y+r.uniform(-.003,.00038),y+depth-.004)
                paint=r.choice(HEADER if r.random()<.18 else FACING)
                dressed(p,q,low,Y0,s+.0037,s+h-.0038,paint,r,wear=r.uniform(.00181,.00338),
                        chip=.477 if aged else .229,brick=True)
            if D-depth*(1+int(rear))>.036:
                with frame(x,Y if left and not sign else y,0,pi*1.5 if not sign else pi*.5):
                    u,v=(depth if rear else 0.,D-depth) if not sign else (depth,D-depth if rear else D)
                    run(u,v,0,s,k,1)
        run(a+rw*left,b-rw*right,y,s,k)
        if rear:
            with frame(b,Y,0,pi):run(rw*right,W-rw*left,0,s,k+1)

def coping(a,b,y,Y,z,Z,r,step=.938,*,bars=None,end=(True,True)):
    W=b-a
    n=max(1,round(W/step))
    q=[a]+[a+W*j/n+r.uniform(-.132,.135) for j in range(1,n)]+[b]
    if bars:
        t,T=bars
        pitch=(T-t)/max(1,round((T-t)/.1392))
        for i in range(1,n):
            # Cut the joint in the clear strip between two lead plugs.
            f=(q[i]-t)/pitch
            q[i]=t+(round(f-.5)+.5)*pitch
    xf=kit._stack[-1]
    X,T,_=xf@Vector((a,y,0))
    water=Random(round((X*71+T*377+z)*5839))
    feed=[(x-a,water.choice([.179,.257,.424,.642,.874,.965])) for x in q]
    if bars:
        feed[0]=(0.,.157);feed[-1]=(b-a,.161)
    block(a+.016,b-.016,y+.026,Y-.026,z-.004,Z-.072,DARK)
    for t in q[1:-1]:
        # Recess the face of the pointing below BOTH rounded arrises.
        # The top bed narrows towards the upper fillet.
        shape=[(y+.011,z+.009),(Y-.011,z+.009),(Y-.011,Z-.056),
               (Y-.026,Z-.028),(Y-.054,Z-.008),(y+.055,Z-.008),
               (y+.027,Z-.029),(y+.011,Z-.055)]
        N=len(shape)
        mesh([(x,v,h) for x in (t-.008,t+.008) for v,h in shape],
             [tuple(range(N-1,-1,-1)),tuple(range(N,2*N))]+
             [(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)],PLASTER)
    for i,(l,u) in enumerate(zip(q,q[1:])):
        broken=dressed(l+.002,u-.002,y+r.uniform(-.003,.003),Y,z+.0028,Z+r.uniform(-.0023,.002),
                r.choice(CAPS),r,.0094,.032,.907,square=(i>0 or not end[0],i+1<n or not end[1]))
        if broken:
            x,loss=max(broken,key=lambda p:p[1])
            feed.append((x-a,min(.945,loss*61.)))
    stations,strength=zip(*sorted(feed))
    U,V,_=xf.to_3x3()@Vector((1,0,0))
    BREAKS.append((X,T,U,V,W,Y-y,z,stations,strength))
