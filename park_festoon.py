"""Wall-fixed festoon spans in Park Street. The drape is a catenary
between actual attachments. The common September appearance is used.
Station, lateral, AOD and outward normals in the straight Park survey.
The first wall is Masonic Hall, the others are window piers. Dimensions
of the fittings are illustrative and not for structural design.
"""
from math import cos,sin,pi,atan2,cosh,sinh,asinh
from mathutils import Vector
import kit,streetlife as sl,park_grade as pg
from kit import setgroup,frame,beam,cyl,box,sphere
from random import Random

INDEX={
 0:(96.505,-9.045,28.236,-.0144,.9999),
 30:(112.10725, 9.10839, 29.58639, 0.00311, -0.99999),
 35:(132.99105, -8.67234, 30.09393, -0.00754, 0.99996),
 42:(152.25215, 9.71835, 33.191, -0.02709, -0.99964),
 47:(167.64195, -8.39624, 36.979, 0.00256, 1.0),
 49:(191.5321, -8.34615, 37.552, -0.00107, 0.99999),
 58:(212.1689, 9.3869, 38.433, -0.00221, -1.0),
 59:(230.2691, -8.31113, 40.23611, -0.00216, 0.99998),
 68:(249.77385, 9.74415, 42.70762, 0.01432, -0.99988),
 69:(268.16465, -8.21034, 44.62163, -0.01603, 0.99988),
 75:(301.55355, -8.21264, 47.7953, -0.0079, 0.99997),
 80:(317.56875, 9.61051, 48.46105, -0.01296, -0.99994),
 85:(338.83935, -8.63331, 50.479, 0.00488, 0.99998),
 90:(353.99465, 9.76098, 51.798, 0.01759, -0.99985),
}

DEPTH={0:-.0006,30:.142,35:.154,42:.1515,58:.1515,59:.1515}
RUNS=((0,30,35,42,47),(49,58,59,68,69),(75,80,85,90))
def wall(key):
    s,d,z,a,b=INDEX[key]
    N=Vector((pg.a*a+pg.b*b,pg.b*a-pg.a*b,0)).normalized()
    return Vector((*pg.xy(s,d),z))+N*DEPTH.get(key,.154),N

def mount(key):
    P,N=wall(key)
    setgroup('Street | Park Street','Lighting mount / '+('Hall' if not key else str(key)))
    # The back of the steel lands 2 mm inside the flush wall.
    with frame(*P,atan2(N.x,-N.y)):
        box(0,-.008,0,.144,.02,.25,sl.edge)
        for dx in (-.053,.053):
            for dz in (-.093,.093):
                beam((dx,-.01,dz),(dx,-.031,dz),.014,sl.bare,6)
        beam((0,-.016,0),(0,-.095,0),.021,sl.iron,8)
        for i in range(12):
            def q(k):return (.044*cos(k*pi/6),-.117+.044*sin(k*pi/6),0)
            beam(q(i),q(i+1),.009,sl.iron,6)
        cyl(.01,-.09,-.164,.018,.11,sl.rubber)
        box(0,-.062,-.254,.137,.127,.181,sl.fix)
        box(0,-.131,-.254,.125,.02,.164,sl.edge)
        sl._chain([(.013,-.109,-.205),(-.013,-.19,-.16),(0,-.169,-.05),(0,-.155,0)],.01,sl.rubber)
    return P+N*.152

def suspend(left,right,index):
    a,b=left,right
    h=b.z-a.z
    width=(b-a).xy.length
    # For a given horizontal span and elevation difference solve the
    # vertex analytically, then distribute the lampholders by arc length.
    tension=width**2/(8*min(1.03,width*(.037+.003*cos(2.1*index))))
    x0=width*.5-tension*asinh(h/(2*tension*sinh(width/(2*tension))))
    start=sinh(-x0/tension)
    span=tension*(sinh((width-x0)/tension)-start)
    n=max(5,round((span-.961)/.548))
    def loc(length):
        s=asinh(length/tension+start)
        X=x0+tension*s
        v=a.lerp(b,X/width)
        v.z=a.z+tension*(cosh(s)-cosh(x0/tension))
        return v
    setgroup('Street | Park Street','Festoon line %02d'%index)
    # Join right at the lamp instead of leaving the curved wire a
    # millimetre above it. A black gas-tight sleeve covers the joint.
    lamps=[.44+(j+.5)*(span-.88)/n for j in range(n)]
    sl._chain([loc(x) for x in [0]+lamps+[span]],.0083,sl.iron,6)
    for startside in (True,False):
        def pt(l):return loc(l if startside else span-l)
        beam(pt(.045),pt(.114),.017,sl.bare,7)
        for d in (-.021,.021):
            v=Vector((0,0,d))
            sl._chain([pt(.102),pt(.147)+v,pt(.295)+v,pt(.337)],.0061,sl.edge)
        beam(pt(.328),pt(.391),.015,sl.bare,7)
    r=Random(930+index)
    for u in lamps:
        p=loc(u)
        beam(loc(u-.031),loc(u+.031),.017,sl.rubber,7)
        # Slightly unequal drops. Keep the cover attached even on the
        # five steeper pitches. No seasonal hanging globes in this set.
        with frame(*p,0,r.uniform(-.082,.078),r.uniform(-.087,.075)):
            cyl(0,0,-.027,.014,.056,sl.rubber,7)
            cyl(0,0,-.059,.019,.041,sl.rubber,8,.016)
            sphere(0,0,-.101,.023,.023,.034,sl.glass if r.random()<.086 else sl.lamp,8,5)
    return [loc(span*j/128) for j in range(129)]
def build():
    sl._init()
    ends={key:mount(key) for key in INDEX}
    lo=100
    j=0
    for run in RUNS:
        for a,b in zip(run,run[1:]):
            points=suspend(ends[a],ends[b],j)
            for v in points:
                s,d=pg.loc(*v[:2])
                if abs(d)<5.7:lo=min(lo,v.z-pg.world(s)[2]-.14)
            j+=1
    print('Park light spans',j,'wall mounts',len(ends),'minimum visible road clearance',round(lo,3),flush=True)
