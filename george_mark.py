"""Great George Street. The inherited Park Street return lines terminate
at the first white bay. Restricted kerbs sweep continuously round Hill St.
Parking plans are indicative. No claim that present restrictions are identical.
"""
from collections import defaultdict
from math import pi,sin,cos
import george_grade as gg
from road_paint import Finish,pins
from road_skin import Joined,COURSE,FILM
from road_type import along
from park_repairs import zig
from random import Random
from kit import mat

def build(joins=None):
    from park_mark import tape
    c=Finish();ink=c.white
    if joins is None:joins=defaultdict(list)
    m=Joined('Inlay • Great George  /  emergency works and asphalt joints',joins=joins)
    r=Random(37802)
    crack=mat('Park  /  opened fissure','262329','road.split')
    seal=mat('Park  /  hot applied sealant','353238','road.seal')
    grey=mat('Park  /  sunken trench','393637','asphalt.refill')
    asphalt=mat('Park  /  paler stone','4F4C4C','asphalt.refill')
    dark=mat('Park  /  asphalt resurfaced','424349','asphalt.refill')
    # Short cuts connect lateral runs to service openings. The narrow
    # loop at the gate is an older, partially surfaced trench.
    def seam(q,width=.024,damage=.87,sealed=False):
        trace=list(zig(q,r,damage,.123 if not sealed else .21))
        m.stroke(trace,width,seal if sealed else crack,FILM,gg.world)
    def repair(a,b,y,v,tone=grey):
        m.course(a,b,y,v,tone,COURSE,gg.world)
        for s in (y,v):
            seam([(a,s),(b,s)],r.uniform(.016,.031),.23,True)
    repair(19.68,22.673,-1.738,1.372,dark)
    repair(30.04,30.917,-3.58,2.064)
    repair(42.92,58.24,-1.407,-.769,dark)
    repair(52.838,53.482,-.792,5.383,asphalt)
    repair(72.31,92.73,.94,1.372,grey)
    repair(85.238,85.892,1.348,5.745,dark)
    repair(113.013,114.397,-3.61,3.609,dark)
    repair(144.787,155.413,-2.93,-1.24,asphalt)
    repair(185.381,193.64,.304,2.417,grey)
    seam([(42.951,-.78),(40.036,-.341),(38.173,-.693),(36.913,.287),(35.883,.237)],.019)
    seam([(62.631,-1.79),(71.132,-1.275),(73.714,-1.3),(78.402,-1.062),(81.08,-1.078)],.023,.72,True)
    for i in range(32):
        x=r.uniform(19.1,198.31);v=r.uniform(-2.957,2.741)
        n=r.randint(2,6)
        q=[(x,v)]
        for u in range(n):
            x+=r.uniform(.173,1.351)
            v=min(3.57,max(-3.57,v+r.uniform(-.529,.428)))
            q.append((x,v))
        seam(q,r.uniform(.009,.028))
    m.commit()
    m=Joined('Inlay • Great George  /  parking and access',joins=joins)
    def restrict(k,side,a,b,lo=2.994,hi=6.407,stops=(0,-1)):
        s,u=sorted([179.45+side*lo,179.45+side*hi])
        tape(m,k,(s,u,-b,-a),c.ochre,True,stops,.0528)
    restrict(144,-1,31.602,36.18,hi=12.681,stops=(0,))
    restrict(157,1,32.494,36.51,hi=13.149,stops=(-1,))
    restrict(150,-1,39.108,44.293,hi=13.161,stops=(-1,))
    restrict(168,1,39.161,45.146,hi=13.774,stops=(0,))
    for a,b in [(54.674,58.17),(64.211,80.31),(89.816,93.371)]:restrict(169,1,a,b,lo=2.609)
    restrict(169,1,101.911,104.82,lo=2.628,hi=7.213,stops=(-1,))
    restrict(169,1,131.179,136.68,lo=2.396,hi=7.422,stops=(0,))
    restrict(169,1,145.633,149.046)
    restrict(169,1,157.881,165.37,hi=8.52,stops=())
    restrict(180,1,107.981,127.914,lo=2.447,hi=5.177,stops=())
    restrict(153,-1,55.462,90.617,lo=2.662)
    restrict(153,-1,105.192,109.286,lo=2.43)
    restrict(153,-1,132.847,147.974,lo=2.15)
    restrict(153,-1,161.435,164.386,lo=2.18,hi=11.19,stops=(0,))
    restrict(188,-1,168.901,174.544,lo=2.288,hi=10.948,stops=(-1,))
    restrict(153,1,169.278,178.069,lo=2.284,hi=11.234,stops=(0,))
    for a,b in [(14.822,31.509),(44.421,55.351),(90.749,105.103),
                (109.411,122.41),(122.52,132.732),(148.098,161.337),(174.688,201.91)]:
        pins(m,a,b,-1.623,-3.487,ink,.0557,.596,.58,True,gg.world)
    for a,b in [(17.211,32.397)]:
        pins(m,a,b,1.644,3.489,ink,.058,.594,.58,True,gg.world)
    for a,b,depth in gg.BAYS:
        # White lines across the setback, faded transverse pins at the returns.
        m.dashes(a+.388,b-.388,3.543,.056,.581,.57,ink,gg.world)
        for x in (a+.661,b-.661):
            m.stroke([(x,3.543),(x,4.119)],.055,ink,transform=gg.world)
        if b-a>8.54:
            x=(a+b)*.5
            for u in (3.546,5.021):
                m.stroke([(x,u),(x,u+.501)],.051,ink,transform=gg.world)
    # Perpendicular bays on the approach to the park.
    for a,b,w in gg.brandon.DEEP:
        n=max(1,round((b-a-.863)/2.743))
        for j in range(n+1):
            x=a+.631+(b-a-1.262)*j/n
            m.stroke([(x,1.791),(x,2.299)],.052,ink,transform=gg.world)
            m.stroke([(x,5.488),(x,5.787)],.054,ink,transform=gg.world)
    restrict(188,-1,202.021,205.894,lo=3.)
    restrict(188,-1,222.81,229.68,lo=2.4,hi=10.046)
    restrict(153,-1,232.38,238.314,lo=2.333,hi=11.01)
    # Shift both yellow lines with the tapered setts, seen from the
    # carriageway and from the inner face of the Brandon Hill gates.
    for side in (-1,1):
        start=266.991 if side<0 else 250.028
        def point(t,w):
            slope=(gg.brandon.throat(t+.025,side)-gg.brandon.throat(t-.025,side))/.05
            u=side*w/(1+slope*slope)**.5
            return (t+slope*u,gg.brandon.throat(t,side)-u)
        for d in (.215,.322):
            m.stroke([point(start+(275.331-start)*j/99,d) for j in range(100)],.053,c.ochre,transform=gg.world)
        for t in (start,275.331):
            m.stroke([point(t,.195),point(t,.34)],.053,c.ochre,transform=gg.world)
    pins(m,239.18,266.864,-1.651,-3.501,ink,.0554,.587,.593,True,gg.world)
    # Charlotte Street South alongside Brandon Villas. The paired
    # kerb lines continue on past the telecom post to the brow.
    import brandon_climb as cc
    # The colours are applied to the bitumen, clear of the higher
    # pitched setts. Ease the offset out from the radius of the turn.
    for j in range(2):
        w=.181+.1056*j
        a=[(8.48+.073*n,w+.18*gg.ease(n/14.)) for n in range(15)]
        a.extend((9.509+.5*n,w+.18) for n in range(1,128))
        m.stroke(a,.051,c.ochre,transform=cc.project)
    pins(m,18.75,68.39,3.215,5.104,ink,.051,.546,.623,True,cc.project)
    # The left-side legend reads uphill from the carriageway.
    along(m,'CAR',124.713,-1.231,-1,1.348,.347,ink,.163,gg.world)
    along(m,'CLUB',126.592,-1.231,-1,1.746,.347,ink,.163,gg.world)
    for side in [-1,1]:
        for x in (36.014,36.939,37.828,38.758):
            m.stroke([(x,side*3.537),(x+.477,side*3.537)],.09,ink,transform=gg.world)
        for x in ([35.968,36.931] if side<0 else [37.924,38.875]):
            m.stroke([(x,side*3.858),(x+.539,side*3.858)],.174,ink,transform=gg.world)
    m.commit()
