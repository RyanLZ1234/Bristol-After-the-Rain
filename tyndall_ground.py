"""Pedestrian work on Tyndall Avenue. Cross-slope levels are independent
of the road crown. A different heading at every station allows a continuous
kerb even at the two bends. Positive d is the Sports Centre side.
"""
from tyndall_fabric import *
from tyndall_steps import FLIGHTS,route
from north_street import floor_z,wall_run,mortar,flags
import wood_masonry
from functools import lru_cache
import kit

KERB='11  /  Hill · streets'
QUAD='12  /  Royal Fort & planting'
treads=colours('Tyndall / limestone nosing','99948B A09A8C 9A948B 9A9388 A29689 A59D8E','stone.tread')
edge=colours('Tyndall / Albion tile','844F3E 8E503D 925746 814434 965443 8E4E43','brick')
damp=colours('Tyndall / wet ends','635D51 6E5D51 705F52 655749 5D564B','concrete')
tact=m('Tyndall / buff corduroy','A99570','concrete')
brickjoint=m('Tyndall / pavement joints','5F4E41','concrete')
stripe=m('Tyndall / worn paint','CECCB4','paint')
@lru_cache(maxsize=150000)
def pos(s,d):
    return route('Tyndall').world((s,d))[:2]
def level(s,d):return floor_z(*pos(s,d))
def U(s,d,h):return (*pos(s,d),h)
def raise_at(s,d,delta=0):return U(s,d,level(s,d)+delta)
def planter_frame(s,d,side=1,base=None):
    return frame(*pos(s,d),level(s,d) if base is None else base,route('Tyndall').yaw(s)+(pi if side==1 else 0))
def peg(s,d,z,Z,col=stainless,rad=.026):
    x,y=pos(s,d)
    cyl(x,y,(z+Z)*.5,rad,Z-z,col,10)
def plate(p,depth,colour,fascia=None):
    # Top vertices in perimeter order. Be explicit about the return to
    # avoid coplanar overdraw across the back of the nosing.
    if sum(u[0]*v[1]-u[1]*v[0] for u,v in zip(p,p[1:]+p[:1]))<0:p=p[::-1]
    v=p+[(x,y,z-depth) for x,y,z in p]
    n=len(p)
    f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]
    f+=[(j,n+j,n+(j+1)%n,(j+1)%n)for j in range(n)]
    mesh(v,f,[colour]+[fascia or colour]*(n+1))
def bed(a,b,y,Y,h,depth,material,fascia=None):
    def at(s,d):
        z=h(s,d) if callable(h) else h
        return U(s,d,z)
    plate([at(a,y),at(b,y),at(b,Y),at(a,Y)],depth,material,fascia)
def post_rail(a,b,start,end,h=.914,gap=1.24,col=stainless,mid=False):
    s,d=a;S,D=b
    n=max(1,ceil(hypot(S-s,D-d)/gap));prev=None
    for j in range(n+1):
        t=j/n;x=s+(S-s)*t;y=d+(D-d)*t;z=start+(end-start)*t
        peg(x,y,z-.108,z+h,col,.025)
        p=U(x,y,z+h)
        if prev:
            beam(prev,p,.034,col,10)
            if mid:beam((prev[0],prev[1],prev[2]-.326),(p[0],p[1],p[2]-.326),.022,col,8)
        prev=p
def flight(g,r):
    setgroup(KERB,'Tyndall steps / '+g.name)
    a=-.5*g.width;b=-a
    def patch(x,X,d,D,z,depth,col,facecol=None):
        plate([g.pos(t,u,z)for t,u in ((d,x),(d,X),(D,X),(D,x))],depth,col,facecol)
    brass_mark=g.name in ('Physics','Physics return','Senate','ASSL')
    stone=treads if g.name!='No 5' else damp
    for j in range(g.number):
        z=g.level(j+1);lo=g.step*j;hi=g.step*(j+1)
        # A continuous supporting bed with individually dressed stones.
        # No open joints to the terrain below on the elevated returns.
        patch(a,b,lo,hi+.002,z-.006,z-g.bottom+.289,mortar,r.choice(damp))
        n=max(2,round(g.width/1.263));pitch=g.width/n
        for k in range(n):
            x=a+k*pitch;X=x+pitch
            colour=r.choice(stone)
            patch(x+.0017,X-.0017,lo-.024,hi+.001,z,.064,colour)
            patch(x+.003,X-.003,lo-.029,lo+.012,z-.009,.034,colour)
            if brass_mark:
                patch(x+.011,X-.011,lo+.018,lo+.059,z+.001,.003,stripe if g.name!='Senate' else zinc)
                if r.random()<.48:
                    k0=x+r.uniform(.08,.78)*pitch
                    patch(k0,k0+r.uniform(.014,.075),lo+.024,lo+.056,z+.0015,.001,colour)
    setgroup(KERB,"Tyndall balustrade / "+g.name)
    for u in g.rails:
        inside=g.name in ('Physics','Physics return','NSQI','NSQI door')
        col=stainless if g.name!='No 5' else zinc
        a0=.084;a1=g.length-.061
        h=.912
        for x in np.linspace(a0,a1,max(2,ceil(g.length/1.26)+1)):
            dz=g.bottom+(g.top-g.bottom)*x/g.length
            beam(g.pos(x,u,dz-.05),g.pos(x,u,dz+h),.028,col,9)
        for delta in ([0.,-.321] if inside else [0.]):
            z=g.bottom+h+delta;Z=g.top+h+delta
            beam(g.pos(a0,u,z),g.pos(a1,u,Z),.032,col,11)
            if g.name!='Senate':
                beam(g.pos(a0-.258,u,z),g.pos(a0,u,z),.032,col,11)
                beam(g.pos(a1,u,Z),g.pos(a1+.254,u,Z),.032,col,11)
        for x in (a0,a1):
            t=g.level(1 if x==a0 else g.number)
            cyl(*g.pos(x,u,t+.017),.071,.037,col,12)
    if g.name=='ASSL':
        for z,offset in ((g.bottom,-.374),(g.top,g.length+.096)):
            for x in np.arange(a+.027,b-.134,.402):
                patch(x,x+.396,offset,offset+.373,z+.006,.034,tact)
                for D in np.arange(offset+.037,offset+.354,.049):
                    patch(x+.013,x+.381,D,D+.026,z+.011,.008,tact)

def landing(a,b,y,Y,z,depth,r,palette=treads,pitch=.698,fascia=None):
    bed(a,b,y,Y,z-.008,depth+.044,mortar,fascia)
    n=max(1,round(abs(a-b)/pitch));nx=max(1,round(abs(y-Y)/.601))
    for i in range(n):
        x=a+i*(b-a)/n
        for j in range(nx):
            d=y+j*(Y-y)/nx
            bed(x+.003,x+(b-a)/n-.003,d+.003,d+(Y-y)/nx-.003,
                z+r.uniform(-.001,.0011),.078,r.choice(palette))
def ramp(a,b,d,D,z,Z,r,rail=False):
    n=max(2,ceil(abs(b-a)/.716))
    def gate(s,y):return z+(Z-z)*(s-a)/(b-a)
    for j in range(n):
        x=a+(b-a)*j/n;X=a+(b-a)*(j+1)/n
        bed(x,X,d,D,gate,.862,r.choice(treads),red[2])
        if j<n-1:bed(X-.006,X+.006,d,D,lambda s,y:gate(s,y)+.002,.011,mortar)
    if rail:post_rail((a,d),(b,d),z,Z,.937,1.63,stainless,True)
def aprons():
    r=Random(140547)
    for g in FLIGHTS:flight(g,r)
    setgroup(KERB,'Tyndall / landings and flanking ramps')
    # The two landings behind the NSQI stairs are at distinct datums.
    # The side approaches join the intermediate deck, not the upper door.
    landing(59.439,71.898,-12.923,-9.355,78.101,1.212,r)
    landing(62.979,67.898,-9.366,-8.434,78.101,1.146,r)
    landing(63.643,67.278,-11.628,-10.702,78.811,1.817,r)
    landing(107.202,113.827,-18.694,-14.291,78.425,1.667,r)
    post_rail((107.258,-17.688),(107.258,-18.663),78.428,78.428)
    post_rail((107.258,-15.363),(107.258,-14.369),78.428,78.428)
    # A rectangular platform turns around one corner at Senate House.
    landing(166.819,173.01,9.315,12.451,75.704,1.443,r)
    landing(166.819,168.371,12.445,17.294,75.704,1.667,r)
    ramp(166.834,158.64,9.43,11.372,75.704,level(158.64,10.39)+.032,r)
    landing(76.282,100.334,13.748,15.622,77.913,.877,r,damp,.495,red[1])
    ramp(76.301,71.23,13.762,15.139,77.913,level(71.23,14.39)+.028,r)
    ramp(100.315,105.411,13.762,15.139,77.913,level(105.411,14.39)+.023,r)
    landing(42.684,49.536,10.406,12.536,77.198,1.11,r)
    ramp(49.514,59.856,10.427,12.238,77.198,level(59.856,11.162)+.013,r,True)
