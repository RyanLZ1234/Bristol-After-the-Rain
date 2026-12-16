"""Park Street from the railings at St George's Rd to the signal island.
EPSG:27700 station and offset chart in park_grade. Paint is clipped into
the loaded asphalt and apertures for castings are removed from each layer.
"""
from collections import defaultdict
from math import sin,cos,hypot,dist,pi,tau,ceil,atan2
from random import Random
import numpy as np
import park_grade as grid
from park_grade import xy,sd,chart
from road_skin import Joined,asphalt,footway,profile,at,FILM,COURSE,STUD
from road_paint import Finish,pins
from street_curve import sweep
from north_mark import Plan
import parkbed
from kit import mat,setgroup,mesh,frame,box,beam,cyl,sphere,Vector

# Centreline is independent of the current survey-camera path.
axis=profile((84.45,.053),(93.,-.093),(112.,-.184),(134.,-.168),
    (162.,-.265),(183.,-.31),(213.,-.251),(251.,-.217),(272.,-.137),
    (291.,-.095),(307.,-.077),(328.,-.015),(340.,.024),
    (348.,.11),(355.,.267),(360.,.338))
def compact(route,tol=.00245):
    if len(route)<=2:return list(route)
    a,b=route[0],route[-1];x=b[0]-a[0];y=b[1]-a[1]
    best=max(range(1,len(route)-1),key=lambda i:abs((route[i][0]-a[0])*y-(route[i][1]-a[1])*x))
    if abs((route[best][0]-a[0])*y-(route[best][1]-a[1])*x)<tol*max(.0001,hypot(x,y)):
        return [a,b]
    return compact(route[:best+1],tol)[:-1]+compact(route[best:],tol)
def section(k,bounds):
    # Obtain tangent-continuous parallels from the *actual* kerbstone,
    # including the closing seam in the western block (157).
    seg=parkbed.kerbs()[k]
    Q=list(zip(map(tuple,chart(seg)),seg))
    if k==157:
        i=next(i for i,(p,v) in enumerate(Q) if p[1]<-32)
        Q=Q[i:-1]+Q[:i+1]
    s0,s1,d0,d1=bounds
    run=[]
    for (p,u),(q,v) in zip(Q,Q[1:]):
        lo,hi=0.,1.
        for l,r,a,b in ((s0,s1,p[0],q[0]),(d0,d1,p[1],q[1])):
            if abs(a-b)<1.e-10:
                if a<l or a>r:hi=-1.
            else:
                t,h=sorted(((l-a)/(b-a),(r-a)/(b-a)))
                lo=max(lo,t);hi=min(hi,h)
        if lo>=hi-1.e-7:continue
        a,b=np.asarray(u),np.asarray(v)
        if run and dist(run[-1][:2],(a+(b-a)*lo)[:2])>.005:
            if len(run)>1:yield compact(run)
            run=[]
        if not run:run.append(tuple(a+(b-a)*lo))
        run.append(tuple(a+(b-a)*hi))
    if len(run)>1:yield compact(run)
def tape(layer,k,bounds,m,split=True,stop=(),width=.061):
    for q in section(k,bounds):
        pts=sweep(q,step=.518,limit=.031,turn=.051)
        if len(pts)<2:continue
        for r in ((.181,.181+width*2)if split else (.188,)):
            trace=[(x+r*v,y-r*u,z) for x,y,z,u,v in pts]
            layer.stroke(trace,width,m,transform=at)
        for i in stop:
            x,y,z,u,v=pts[i]
            k0=.16;k1=.19+2.22*width
            layer.stroke([(x+k0*v,y-k0*u,z),(x+k1*v,y-k1*u,z)],width,m,transform=at)

class Park(Plan):
    def __init__(self,name,c,joins):
        self.c=c;self.map=sd
        self.mark=Joined('Inlay • Park Street  /  '+name,joins=joins)
    def edge(self,k,bounds,split=True,stop=(),ink=None,w=.061):
        tape(self.mark,k,bounds,ink or self.c.ochre,split,stop,w*.89)
    def bays(self,start,end,yellow=False):
        # Terminal crossbars in two short lengths, observed at no. 46.
        ink=self.c.straw if yellow else self.c.white
        outer=lambda s:grid.interpolate(grid.EAST,s)-(.317 if yellow else .117)
        inner=lambda s:grid.interpolate(grid.EAST,s)-(2.193 if yellow else 2.031)
        pins(self.mark,start,end,inner,outer,ink,.055 if yellow else .064,
             .724 if yellow else .593,.61 if yellow else .566,True,self.map)
    def broken(self,p,q,w=.172,n=4,on=.568,ink=None):
        a,b=p;x,y=q
        L=hypot(x-a,y-b)
        step=(L-on)/max(1,n-1)
        for j in range(n):
            r=j*step/L;t=r+on/L
            self.draw([(a+r*(x-a),b+r*(y-b)),(a+t*(x-a),b+t*(y-b))],w,ink)
    def junctions(self):
        # Great George St. Exit half has the second row of give-way
        # marks. The eastern side opposite is the night taxi bay (16).
        c=self.c
        self.broken((176.062,-4.955),(179.287,-4.933),.108,4,.485)
        for d in (-4.919,-5.207):
            self.broken((179.648,d),(182.896,d+.012),.183,4,.478)
        self.draw([(179.477,-4.769),(179.468,-9.373)],.098)
        self.draw([(179.461,-10.993),(179.451,-13.774)],.092)
        self.draw([(179.435,-15.417),(179.428,-18.277)],.087)
        # Both Charlotte Street and Park Street Avenue are one-way out.
        for j in (0.,.297):
            self.broken((282.124,-4.682-j),(287.057,-4.726-j),.175,5,.597)
            self.broken((287.241,5.371+j),(292.121,5.407+j),.181,5,.603)
        self.speed(296.41,1.984,-1)
        self.broken((364.44,-4.552),(369.802,-5.292),.099,6,.486)
    def bike(self,s,d,e=1):
        # From the cyclist's approach the wheels are left and right.
        # Foreshortening is relieved by elongating the symbol along s.
        def pt(x,h):return s+e*1.978*h,d+e*.888*x
        def draw(points,width=.067):
            self.draw([pt(x,h)for x,h in points],width,self.c.white)
        for x in (-.334,.334):
            draw([(x+.186*cos(t),-.146+.183*sin(t))for t in np.linspace(0,tau,25)],.069)
        draw([(-.334,-.146),(-.156,.171),(-.027,-.115),(-.334,-.146)])
        draw([(-.15,.16),(.209,.16),(-.024,-.116)])
        draw([(.33,-.146),(.154,.295),(.296,.315)])
        draw([(-.185,.165),(-.219,.246)])
        draw([(-.302,.242),(-.109,.242)],.072)
    def approach(self):
        c=self.c
        # Bike lane from the last parking spaces to the narrow box.
        paint=profile((337.,-2.926),(354.,-2.906),(361.,-2.772),(365.,-2.894),
                      (370.,-3.523),(373.2,-3.778))
        self.line(337.82,371.718,paint,.094,c.white,2.181,1.133)
        self.line(371.742,373.316,paint,.098,c.white)
        self.draw([(373.312,-3.749),(373.018,-5.147)],.137)
        self.bike(345.128,-3.515,1);self.bike(371.658,-4.276,1)
        # Long taper with just two strokes before the cobbled toe.
        self.draw([(357.142,.005),(360.427,-.056),(363.787,-.118)],.096)
        self.draw([(357.109,.489),(360.46,.73),(363.916,1.004)],.097)
        self.draw([(357.309,.101),(357.06,.4)],.164,c.renewed)
        self.draw([(362.65,.013),(362.27,.752)],.159,c.renewed)
        # Studded crossings are staggered about the island.
        for p,q,n in [((375.423,-5.556),(373.081,-.778),8),
                      ((373.024,1.279),(369.302,5.42),9)]:
            v=np.subtract(q,p);v/=np.linalg.norm(v)
            N=(v[1],-v[0])
            for s,d in zip(np.linspace(p[0],q[0],n),np.linspace(p[1],q[1],n)):
                for side in (-1,1):
                    x=s+side*N[0]*1.313;y=d+side*N[1]*1.313
                    from park_cross import lo,hi
                    if lo(x)-.08<y<hi(x)+.08 or y>5.365 or y< -5.22-.198*(x-373.31):continue
                    if any(asphalt().height(*sd((x+h,y+v))) is None for h in (-.086,.086)for v in (-.086,.086)):continue
                    self.mark.patch([(x+a*.067*N[0]+b*.046*v[0],y+a*.067*N[1]+b*.046*v[1])
                                    for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))],c.pale,lift=STUD,transform=sd)
        # Stop at Park Row. White across both directions is inaccurate.
        self.draw([(377.137,1.055),(374.794,4.785)],.169,c.white)
    def finish(self):
        return self.mark.commit()

def build():
    c=Finish();joins=defaultdict(list)
    import park_repairs
    park_repairs.place(joins)
    w=Park('Western return kerbs',c,joins)
    w.edge(144,(84.5243,177.,-14.678,-3.17))
    w.edge(157,(182.02,282.54,-17.114,-3.17))
    w.edge(151,(285.47,364.92,-28.07,-2.66))
    w.edge(189,(362.,389.02,-26.98,-3.2))
    w.finish()
    import george_mark
    george_mark.build(joins)
    e=Park('East ranks and parking',c,joins)
    e.edge(104,(122.831,140.811,4.,6.91),False,ink=c.straw,w=.05)
    e.edge(104,(166.237,193.898,4.,6.91),stop=(0,-1),ink=c.ochre,w=.057)
    e.edge(104,(277.131,288.,4.,32.741),stop=(-1,),w=.059)
    e.edge(163,(291.391,301.345,3.,32.741),stop=(0,),w=.059)
    e.edge(163,(344.528,367.611,4.,7.),stop=(0,-1))
    tip=(371.68,375.,4.,19.38)
    e.edge(163,tip);e.edge(164,tip)
    for a,b in [(84.616,122.678),(140.924,166.036),(194.022,276.976),(301.567,344.194)]:
        e.bays(a,b)
    e.bays(168.469,192.624,True);e.finish()
    m=Park('Line of travel and junctions',c,joins)
    # Match the last dash phase leaving the bridge, varying the pitch
    # with the replacement lengths through junctions.
    for a,b,p,q in [(85.659,146.57,3.917,1.92),(149.74,175.591,3.972,1.974),
                    (181.568,235.922,3.934,1.938),(239.941,281.77,3.975,1.991),
                    (293.136,353.029,3.972,1.95)]:
        m.line(a,b,axis,.098,c.white,p,q)
    m.junctions();m.approach();m.finish()
