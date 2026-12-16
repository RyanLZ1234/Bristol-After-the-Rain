"""Road works, stone loss and open longitudinal joints. Climb, T41.
Reference stations define sites, dates and general direction only. Individual
crack walks, kerf widths and the length of trench reinstatements are inferred.
Splits are small meshes taking the top paint layer at crossings, while
replacement aggregate is set below it. Neither blankets any gully seat.
"""
from math import sin,cos,ceil,hypot,pi
from random import Random
from road_skin import Joined,COURSE,FILM
from park_grade import sd
from kit import mat

def zig(seq,rng,rough=1.,span=.136):
    """Station-adjusted Brownian bridges, continuous across survey points."""
    yield seq[0]
    for (a,b),(c,d) in zip(seq,seq[1:]):
        x,y=c-a,d-b
        L=hypot(x,y)
        if L<.0001:continue
        n=max(1,ceil(L/span))
        # Keep bends below the self-folding angle of the two bank polygons.
        offset=0.
        for i in range(1,n):
            t=i/n
            v=rng.uniform(-.321,.321)*L/n*rough
            offset=(offset+v)*(1-1/(n+1-i))
            yield (a+x*t-offset*y/L,b+y*t+offset*x/L)
        yield (c,d)
class Works:
    def __init__(self,joins):
        self.b=Joined('Inlay • Park Street  /  excavated channels',joins=joins)
        self.top=Joined('Inlay • Park Street  /  failing joints and seals',joins=joins)
        self.r=Random(32708)
        self.cut=mat('Park  /  opened fissure','262329','road.split')
        self.seal=mat('Park  /  hot applied sealant','353238','road.seal')
        self.old=mat('Park  /  sunken trench','393637','asphalt.refill')
        self.new=mat('Park  /  asphalt resurfaced','424349','asphalt.refill')
        self.light=mat('Park  /  paler stone','4F4C4C','asphalt.refill')
    def fracture(self,seq,w,rough=1.,branch=0,seal=False):
        path=list(zig(seq,self.r,rough,.154 if seal else .091))
        self.top.stroke(path,w,self.seal if seal else self.cut,FILM,sd)
        # Subordinate cracks get progressively narrower as they fork.
        for j in range(branch):
            if len(path)<6:break
            i=self.r.randrange(2,len(path)-2)
            a,b=path[i];u,v=path[i+1]
            t=self.r.choice((-1,1))*self.r.uniform(.411,1.673)
            L=hypot(u-a,v-b)
            q=(u-a)/L;r=(v-b)/L
            dx,dy=(q*cos(t)-r*sin(t),q*sin(t)+r*cos(t))
            D=self.r.uniform(.16,.862)
            stem=[(a,b)]
            for f in (.47,.86,1.):
                stem.append((a+dx*f*D+self.r.uniform(-.029,.029),b+dy*f*D+self.r.uniform(-.034,.034)))
            twig=list(zig(stem,self.r,1.32,.066))
            narrow=w*self.r.uniform(.279,.612)
            # A short terminal spur can turn back over the previous face.
            while len(twig)>2:
                (a,b),(u,v),(x,y)=twig[-3:]
                if (u-a)*(x-u)+(v-b)*(y-v)>0 and hypot(x-u,y-v)>narrow*.76:break
                twig.pop()
            self.top.stroke(twig,narrow,self.cut,FILM,sd)
    def repair(self,a,b,width,m,joint=True):
        c,d=b;x,y=a
        L=hypot(c-x,d-y)
        u,v=(c-x)/L,(d-y)/L
        # Small irregularities at a sawcut edge are perpendicular, keeping
        # edges of adjacent bed polygons aligned with no longitudinal overlap.
        n=max(4,ceil(L/.301));sides=[[],[]]
        for i in range(n+1):
            for j,e in enumerate((-1,1)):
                w=e*(width*.5+self.r.uniform(-.012,.015))
                t=i/n*L
                sides[j].append((x+t*u-w*v,y+t*v+w*u))
            if i:
                self.b.patch([sides[0][i-1],sides[1][i-1],sides[1][i],sides[0][i]],m,COURSE,sd,[-1,1,1,-1])
        if joint:
            for k,edge in enumerate(sides):
                if k:self.fracture(edge[n//5:n*4//5+1],.018,.433,2)
                else:self.fracture(edge,.031,.153,0,True)
    def build(self):
        # Around Park St Baptist chapel and the east side loading areas.
        self.repair((95.624,1.84),(96.093,5.831),.621,self.new)
        self.repair((112.798,-4.46),(112.573,5.706),.492,self.old)
        self.repair((111.73,-2.186),(112.446,-2.172),.72,self.new,False)
        self.repair((149.935,4.887),(155.664,4.813),.532,self.light,False)
        self.fracture([(98.05,-3.603),(101.8,-3.712),(105.03,-3.432),(108.35,-3.866)],.025,.89,6)
        self.fracture([(108.362,-3.77),(108.48,-3.23),(108.139,-3.026),(108.066,-2.447)],.023,.923,1)
        self.fracture([(117.57,.095),(121.2,-.225),(121.937,-.19),(123.99,-.222),(128.13,-.124)],.032,.764,4)
        self.fracture([(130.543,-4.124),(130.358,-3.644),(130.35,-1.832),(130.067,-1.56),(130.125,-.403)],.014,1.,3)
        self.fracture([(156.05,3.847),(158.611,3.559),(161.148,3.699),(161.678,3.51)],.019,.771,3)
        # South and north ends of Great George Street and a ragged old seam
        # beside the photographic viewpoint at 63.
        self.repair((171.583,5.72),(171.712,-4.529),.726,self.old)
        self.repair((181.866,-3.926),(180.782,1.749),.411,self.new)
        self.repair((185.194,-2.763),(188.258,-2.779),.857,self.old)
        self.repair((201.82,-4.536),(201.64,2.883),.402,self.new,False)
        self.repair((225.341,1.793),(225.312,5.765),.558,self.old,False)
        self.fracture([(167.4,.039),(169.69,-.352),(170.69,-.415),(174.12,-.338)],.027,.957,4)
        self.fracture([(179.108,-6.677),(179.18,-5.29),(179.547,-4.718),(179.398,-3.834),(180.262,-3.214)],.029,1.113,4)
        self.fracture([(192.1,-3.849),(196.6,-3.973),(202.818,-3.934),(205.735,-3.78)],.026,.517,6)
        self.fracture([(218.343,.107),(220.24,.16),(221.52,.071),(225.325,.119),(230.137,.044)],.034,.834,7)
        self.fracture([(233.97,-.526),(234.781,-.433),(237.167,-.679),(239.727,-.328),(240.112,.117),(241.327,.493),(242.51,.641)],.026,.652,4)
        self.fracture([(243.779,-2.513),(245.128,-2.238),(245.541,-2.537),(246.724,-2.625)],.013,1.2,4)
        self.repair((246.352,-4.452),(246.795,-1.297),.582,self.light)
        self.repair((262.811,-3.851),(267.634,-3.862),.635,self.new,False)
        # Charlotte to the island. Fitted from both the downhill exposure
        # and 2024 observation. Conduit crossing near the fork at s=360.
        self.fracture([(254.128,.328),(263.812,.411),(274.36,.527),(283.912,.282),(291.53,.556)],.027,.614,10)
        self.fracture([(276.649,-4.076),(282.88,-3.952),(285.473,-3.924),(287.582,-3.995),(290.12,-3.839)],.029,.533,4)
        self.repair((283.181,-5.667),(284.061,2.014),.466,self.new)
        self.repair((285.591,1.595),(285.443,5.018),.766,self.old)
        self.repair((308.728,-4.09),(309.256,-.24),.317,self.old,False)
        self.fracture([(309.007,-3.82),(309.441,-.597),(309.739,.704),(309.992,1.064)],.019,1.15,3)
        self.fracture([(312.114,.116),(317.469,.365),(320.338,.285),(323.199,.337)],.025,.564,3)
        self.fracture([(326.196,.518),(337.97,.536),(344.873,.528),(350.167,.599),
                       (352.317,.563),(354.231,.285),(355.213,.274),(356.87,-.071),
                       (357.153,-.326),(357.536,-.266),(358.29,-.157),(359.157,-.499)],.043,.481,12)
        self.fracture([(356.91,-.071),(357.355,.122),(357.806,.027),(358.032,-.051),(358.149,-.281)],.026,1.1,3)
        self.fracture([(350.22,4.453),(350.217,3.547),(350.07,1.397),(350.192,.61),(350.29,-.228)],.018,.531,1)
        self.fracture([(350.144,-1.138),(350.267,-2.228),(350.119,-4.368)],.021,.673,1)
        self.repair((358.983,-4.298),(359.962,4.996),.926,self.light,False)
        self.fracture([(358.491,-4.237),(358.783,-1.766),(358.965,.322),(359.491,4.924)],.026,.212,1,True)
        self.b.commit();self.top.commit()
def place(joins):
    Works(joins).build()
