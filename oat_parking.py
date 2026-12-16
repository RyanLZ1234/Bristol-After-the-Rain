"""A small, weathered private parking court outside the tower."""
from oat_court import *
import numpy as np
from north_street import road_z
paint=colours('43 / old car bays','B1A896 BEB9A6 8F8777 968B7B B0A78F ACA396','paint')
slots43=[(-21.179,3.253,-.024,926),(-21.216,8.444,pi+.017,938),
       (-23.178,14.459,-pi*.5+.027,947),(-14.682,11.764,pi-.008,952)]
class Yard:
    def world(self,p):return *pt(*p),0.
    def yaw(self,s):return course()[-1]
def stripe(s,d,S,D,r):
    w=hypot(S-s,D-d)
    q=(D-d)*.036/w;v=(s-S)*.036/w
    def corner(t,side):
        u=side*r.uniform(.755,1.147)
        a=pt(s+t*(S-s)+u*q,d+t*(D-d)+u*v)
        z=road_z(*a)
        if z is None:return
        return *a,z+.0046
    n=ceil(w/.109)
    a=corner(0,-1);b=corner(0,1)
    for i in range(n):
        c=corner((i+1)/n,-1)
        e=corner((i+1)/n,1)
        if a and b and c and e:
            if r.random()<.919:
                face([a,c,e,b],r.choice(paint))
            elif r.random()<.577:face([a,c,e],r.choice(paint[2:4]))
        a=c;b=e
def build():
    from tank_passage import flyparking
    r=Random(81491)
    setgroup(GARDEN,'43 Woodland Road / forecourt paint and drift')
    for x in [1.943,4.541,7.152,9.75]:
        stripe(-23.755,x,-18.99,x,r)
    stripe(-23.746,1.953,-23.746,9.737,r)
    for s in (-24.464,-21.882,-19.304):
        stripe(s,12.278,s,16.722,r)
    for d in (10.517,12.993):
        stripe(-17.061,d,-12.436,d,r)
    for i in range(880):
        if i<380:
            a=r.uniform(-26.981,-19.43)
            d=r.uniform(-.799,13.)
        elif i<623:
            a=r.uniform(-34.49,-16.9)
            from oat_axis import GARDEN as route
            d=np.interp(a,*np.array(route[-1:4:-1]).T)-.51-abs(r.gauss(0,.525))
        else:
            a=r.uniform(-35.931,-30.)
            d=r.uniform(4.,9.98)
        litter(a,d,r,r.uniform(.728,1.325))
    flyparking(slots43,'Woodland 43',Yard())
