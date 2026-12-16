"""Fitted duct plates, repairs at thresholds and blister paving.
Offsets below are signed distances from the underlying surface in metres.
The same opening clips the top courses and seats the lid or patch."""
import math
from random import Random
from kit import mesh,mat,setgroup
from paving_stone import clean,metric,cuts,subtract,level
import bridge_grade as g

class Openings:
    def __init__(self):
        self.items=[]
    def add(self,x,y,h,angle,w,d,kind):
        c=math.cos(angle);s=math.sin(angle)
        def loc(a,b):
            return x+c*a-s*b,y+s*a+c*b
        shape=[loc(a,b) for a,b in [(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]]
        self.items.append((loc,w,d,h,kind,list(cuts(shape))))
    def pieces(self,R):
        u,v=R[0]
        opts=[R]
        for loc,W,D,h,k,tool in self.items:
            if abs(u-loc(0,0)[0])+abs(v-loc(0,0)[1])>W+D+1.93:continue
            # Do not introduce through joints at the projected edge of
            # an opening when there is no overlap with this paviour.
            if any(max(a*x+b*y+c for x,y in R)<0 for a,b,c in tool):continue
            opts=[p for r in opts for p in subtract(r,tool)]
        return opts
    def make(self,layer,label='Unity • recessed duct covers and studs'):
        iron=mat('Duct plate / rim','473D35','iron')
        aged=mat('Duct plate / old scale','744E34','rust')
        dark=mat('Duct plate / slot','2E2724','rubber')
        tread=mat('Duct plate / proud diamond','786755','metal')
        plate=mat('Duct plate / casting','594D40','metal')
        resin=mat('Duct plate / resin patch','605647','foot.block')
        black=mat('Duct plate / old threshold','544F47','foot.block')
        grey=mat('Duct plate / resurfaced cut','8D8276','foot.block')
        concrete=mat('Duct plate / renewed apron','AEA595','foot.block')
        blind=[mat('Crossing • blister '+c,c,'foot.block') for c in ('988366','A39070','A88964','99805F')]
        R=Random(637601)
        setgroup('Street | Furniture',label)
        for loc,W,D,h,k,tool in self.items:
            def ll(p):
                x,y=loc(*p)
                return x,y,h
            def box(a,b,y,Y,z,m):
                if b<a or Y<y:return
                layer.patch([(a,y),(b,y),(b,Y),(a,Y)],m,z,ll)
            a=W/2;b=D/2
            if k in ('dark','repair','meter'):
                box(-a,a,-b,b,.00347,dark)
                m={'dark':black,'repair':concrete,'meter':resin}[k]
                box(-a+.004,a-.004,-b+.004,b-.004,.00622,m)
                if k=='dark':
                    box(-a+.007,a-.007,-b+.021,-b+.033,.00689,resin)
                continue
            if k=='blister':
                box(-a,a,-b,b,.00345,dark)
                L=round(W/.399);N=round(D/.399)
                for j in range(L):
                    for i in range(N):
                        m=R.choice(blind)
                        u=-a+j*W/L;v=-b+i*D/N
                        box(u+.0021,u+W/L-.0021,v+.0021,v+D/N-.0021,.0082,m)
                        for t in range(6):
                            for f in range(6):
                                x,y=loc(u+W/L*(t+.5)/6,v+D/N*(f+.5)/6)
                                z=level(x,y,h)
                                if z is None:continue
                                # UK blister pavers. Tilt the entire dome
                                # to the same slope as the surrounding tile.
                                P=[];F=[]
                                for idx in range(10):
                                    q=math.tau*idx/10
                                    X=x+.0132*math.cos(q);Y=y+.0132*math.sin(q)
                                    H=level(X,Y,h)
                                    if H is None:H=z
                                    P.extend([(X,Y,H+.006),
                                        (x+.0098*math.cos(q),y+.0098*math.sin(q),.75*H+.25*z+.013)])
                                    r=idx*2;s=(r+2)%20
                                    F.append((r,s,s+1,r+1))
                                P.append((x,y,z+.01329))
                                F.extend((i,(i+2)%20,20) for i in range(1,20,2))
                                mesh(P,F,m)
                continue
            box(-a,a,-b,b,.0044,dark)
            box(-a+.003,a-.003,-b+.003,b-.003,.00724,iron)
            box(-a+.014,a-.014,-b+.014,b-.014,.00811,aged)
            box(-a+.019,a-.019,-b+.019,b-.019,.00867,dark)
            box(-a+.024,a-.024,-b+.024,b-.024,.0092,plate if k=='cast' else grey)
            for j in (-1,1):
                v=(b-.056)*j
                for f in (-1,1):
                    u=(a-.055)*f
                    box(u-.019,u+.019,v-.014,v+.014,.00974,iron)
                    box(u-.012,u+.012,v-.006,v+.006,.0101,dark)
            if k=='cast':
                for i in range(1,int((W-.049)/.036)):
                    for j in range(1,int((D-.049)/.036)):
                        u=-a+.024+i*.036;v=-b+.027+j*.036
                        if abs(u)+.08>a and abs(v)+.084>b:continue
                        L=.015;d=1 if (i+j)%2 else -1
                        q=[(u-x*d+y,v+x*d+y) for x,y in ((-L,0),(-L*.37,-.003),(L,0),(L*.37,.003))]
                        layer.patch(q,tread if R.random()<.411 else iron,.0114,ll)
            else:
                if k=='split':box(-a+.024,a-.024,-.014,.014,.0098,aged)
                for j in (-1,1):
                    v=(b-.057)*j
                    box(-.043,.043,v-.013,v+.013,.00967,iron)
                    box(-.029,.029,v-.008,v+.008,.0102,dark)

def unity():
    from unity_grade import grade,crossings
    plates=Openings()
    for d,q,w,h,alpha,kind in [
            (72.339,5.933,.769,.366,-.024,'split'),
            (76.743,6.155,.519,.384,-.03,'cast'),(76.455,4.535,.362,.334,.041,'meter'),
            (77.825,6.827,.337,.392,.14,'split'),
            (46.961,3.836,.572,.501,.005,'meter'),(48.176,3.743,.398,.377,.0,'meter'),
            (45.199,4.721,.934,.587,.011,'repair')]:
        x,y,z=g.world(-q,-d,grade(d)+.158)
        plates.add(x,y,z,g.THETA+math.pi/2+alpha,w,h,kind)
    end=crossings()[1]
    x,y=end.O+end.T[1]*(.082+.822/2)
    theta=math.atan2(end.T[0,1],end.T[0,0])
    plates.add(x,y,end.height+.152,theta,2*end.w,.822,'blister')
    return plates


def slope_node(end,i,j):
    """Grid in the plane of the Unity Street crossing. Use the same
    last edge in the Denmark Street course and the Unity Street course."""
    v=[.082,.493,.904,1.292,end.end][min(j,4)]
    key=[-2.11,-end.b,-end.w-.5*end.fan,-end.w,-.482,0.,.482,end.w,
         end.w+.5*end.fan,end.b,2.109,2.512,2.915,3.318,3.721,4.124][i]
    q,d=-g.local(end.O+end.T[1]*v+end.T[0]*key)
    if i==7 and j>=2:d=81.264
    if i>9:
        f=(i-9)/6.
        d=d+(84.389-80.261-(4.124+.056*v)/math.hypot(.056,1.))*f
        if not j:q-=.25*min(1.,2.5*f)
    if j>4:
        f=(j-4)/6.
        D=81.264+(i-7)*(84.389-81.264)/8 if i>=7 else 81.264+(i-7)*((81.264-64.933)/37.)
        d=d+(D-d)*f
        q=q+(8.066-q)*f
    return d,q

def slope_pieces(p,end):
    # Continue the fold from its nose to the top. It cuts only
    # the wing, never the horizontal landing or adjacent pavings.
    return splays(p,end)

def splays(ring,ramp):
    """Cut pavers at the actual folds of a dropped crossing. Only introduce
    a joint where the slope differs across it, keeping the flat landing
    intact. A corner of a rigid flag cannot span the whole fan."""
    from road_skin import clip
    from crossing_grade import FAN
    x,y=ramp.O
    (u,v),(U,V)=ramp.T
    a,b=ring[0]
    if abs(x-a)+abs(y-b)>2*(ramp.b+ramp.end+1.):return [ring]
    parts=[ring]
    # First cut the ends of the landing. Then split the two wings on
    # the diagonal ramp line. The central ramp is uninterrupted.
    for i,(A,B,C) in enumerate(ramp.cuts):
        if i in (4,6):continue
        a=A*u+B*U;b=A*v+B*V
        w=math.hypot(a,b)
        a/=w;b/=w;c=-C/w-a*x-b*y
        out=[]
        for p in parts:
            d=[a*s+b*t+c for s,t in p]
            if min(d)>-.024 or max(d)<.024:
                out.append(p);continue
            s=sum(P[0] for P in p)/len(p)-x
            t=sum(P[1] for P in p)/len(p)-y
            l=s*u+t*v;r=s*U+t*V
            if ((i<4 and r>ramp.end+.018) or
                (i>=4 and abs(l)>ramp.b) or (i>=7 and (l*A<=0 or abs(l)<ramp.w))):
                out.append(p);continue
            wings=[clean(clip(p,(j*a,j*b,j*c-.0011)),.0015) for j in (-1,1)]
            # Lay across a shallow fold if the cut would leave a sliver.
            # 2A/P measures the width of a narrow kerf.
            def works(q):
                area=abs(metric(q))
                if area<min(.0058,abs(metric(p))*.222):return False
                return 2*area>.028*sum(math.dist(v,w) for v,w in zip(q[-1:]+q[:-1],q))
            out.extend(wings if all(map(works,wings)) else [p])
        parts=out
    return parts
