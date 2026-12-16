"""Royal Fort Lodge. Dried leaves and root growth depend on the true
toe of a wall, low points, gutter lines and the hinge returns."""
from math import sin,cos,hypot,pi,tau
from random import Random
from kit import beam,face,setgroup,sphere
from north_fabric import colours
from lodge_axis import GATE,BOUNDARY,OUTLINE,west,lane
from north_course import route
from north_street import through,floor_z,road_z
from walk_objects import leaf
from lodge_plant import sleeve,sedge,stems
from tyndall_ground import KERB
peat=colours('West Drive / leaf mould','433925 52432A 503F2B 392D27 5B472D 574834','bark')
pale=colours('West Drive / winter leaves','6A4829 95703E 925D24 A6752A 906627 764528 816436 927642 5E3927','leaf')
seed=colours('West Drive / herb','384429 495433 525835 64753D 4C6232 425629','leaf')
def herb(X,Y,z,r,t):
    # Multiple short stems growing out of one crack. Some carry
    # paired broad leaves, others end in thin seed heads.
    for j in range(r.randint(7,15)):
        a=t+j*2.399
        l=r.uniform(.025,.092)
        x,y=l*cos(a),l*sin(a)
        h=r.uniform(.024,.148)
        A=(X,Y,z-.016);B=(X+.315*x,Y+.315*y,z+.781*h)
        C=(X+x,Y+y,z+h)
        m=r.choice(sleeve if j%7==2 else sedge)
        face([A,(X+y*.118,Y-x*.118,z-.022),B,C],m)
        if j%3:continue
        beam(A,B,.0019,stems,4,.0007)
        for sign in (-1,1):
            u=x*.5-y*.752*sign;v=y*.5+x*.752*sign
            face([B,(B[0]+v*.246+u*.402,B[1]-u*.246+v*.402,B[2]+.017),
                  (B[0]+u,B[1]+v,B[2]+.036),
                  (B[0]-v*.187+u*.469,B[1]+u*.187+v*.469,B[2]+.013)],r.choice(seed))

def drift(c,s,d,span,side,r,n):
    for j in range(n):
        a=r.gauss(s,span)
        k=r.random()**2.74
        b=d(a)+side*(.047+.47*k)
        x,y,_=c.world((a,b));z=road_z(x,y)
        if z is None:continue
        z+=.009 if k<.445 else .0021
        if j%5<3:
            leaf(x,y,z,r,pale,r.uniform(.024,.118))
        else:
            sphere(x,y,z-.002,r.uniform(.004,.018),r.uniform(.009,.026),r.uniform(.004,.011),r.choice(peat),5,3)
        if j%17==3 and k<.511:
            X,Y,_=c.world((a+.069*side,b+side*.038))
            beam((x,y,z),(X,Y,z+.006),.0027,stems,5,.0018)
def abut(path,r,inner=False):
    for a,b in zip(path,path[1:]):
        x,y=a;u,v=b[0]-x,b[1]-y
        l=hypot(u,v)
        # The outward normal in lodge_axis is the right hand side.
        w=1/l
        for j in range(round(l*1.694)):
            k=r.uniform(.02,.98)
            for i in range(r.randrange(4,22)):
                s=min(.998,max(.001,k+r.gauss(.0,.251)/l))
                d=(.154 if inner else .227)+r.random()**3*.139
                X=x+u*s+v*w*d;Y=y+v*s-u*w*d
                z=floor_z(X,Y)
                if abs(z-floor_z(X+v*w*.093,Y-u*w*.093))>.106:continue
                if i==0 and r.random()<.748:herb(X,Y,z,r,j)
                elif i%3==0:leaf(X,Y,z+.009,r,pale,r.uniform(.025,.096))
                else:sphere(X,Y,z+.004,r.uniform(.008,.039),r.uniform(.008,.034),
                            r.uniform(.006,.016),r.choice(peat),6,3)

def build():
    r=Random(457536)
    t=route('Walk');g=route('Fort Lodge')
    lawn()
    setgroup(KERB,'University Walk / gutter drifts')
    for sign in (-1,1):
        for i in range(106):
            s=r.uniform(5.,128.48)
            if 8.21<s<11.22 or 50.27<s<52.28:continue
            drift(t,s,lambda k:lane(k,sign),.542,-sign,r,r.randrange(6,26))
        for i in range(43):
            s=r.uniform(65.24,104.48)
            drift(g,s,lambda k:-west(k) if sign<0 else 1.82,.413,-sign,r,r.randrange(4,22))
    setgroup(KERB,'Fort Lodge / sheltered corners and plinths')
    abut(BOUNDARY[9:20],r)
    abut(OUTLINE[5:]+(OUTLINE[0],),r,True)
    for a in [1.927,11.034]:
        for sign in (-1.,1.):
            for j in range(84):
                q=r.uniform(-.693,.672);h=sign*(.619+r.random()**2*.411)
                x,y=GATE.point(a+q,h);z=floor_z(x,y)
                if j%13==0:herb(x,y,z,r,h)
                else:leaf(x,y,z+.007,r,pale)


turf=colours('Fort Lodge / lawn ends','465836 4A5D37 56663F 516440 616A3B 706E48 626E46 47582F 495A3A','leaf')
dull=colours('Fort Lodge / bank shoots','393B25 3C4926 4D522E 686035 6C6640 696740','leaf')

def lawn():
    """Blade ends, dandelions and exposed soil concentrated on mower
    turn lines, alongside the paving and below overhanging branches."""
    from kit import mesh
    from lodge_axis import Edge
    r=Random(41864)
    t=route('Walk');g=route('Fort Lodge')
    def grass(X,Y,w=.063,coarse=False):
        z=through(X,Y,'grass')
        if z is None or road_z(X,Y)!=None:return
        if abs(floor_z(X,Y)-z)>.031:return
        patch=sin(X*2.494+Y*.727)+.541*cos(7.134*Y)+.233*sin(X*12.42-Y*6.322)
        h=w*r.uniform(.713,1.274)*(1.+.207*patch)
        verts=[];fs=[];m=[]
        color=dull if coarse else turf
        for j in range(r.randint(9,19)):
            a=r.random()*tau
            u=cos(a);v=sin(a)
            reach=r.uniform(.129,1.089)*h
            l=r.uniform(.496,1.24)*h
            seed=r.uniform(.003,.036)
            x=X+u*seed;y=Y+v*seed
            k=r.uniform(.0022,.0068)
            A=len(verts)
            verts.extend([(x-v*k,y+u*k,z-.018),(x+v*k,y-u*k,z-.018),
                          (x+u*reach*.374+v*k*.621,y+v*reach*.374-u*k*.621,z+l*.729),
                          (x+u*reach*.374-v*k*.621,y+v*reach*.374+u*k*.621,z+l*.729),
                          (x+u*reach+.009,y+v*reach,z+l)])
            fs.extend([(A,A+1,A+2,A+3),(A+3,A+2,A+4)])
            m.extend([r.choice(sleeve if j==1 and patch>.53 else color)]*2)
        mesh(verts,fs,m)
        if r.random()<.029:leaf(X,Y,z+.012,r,pale,r.uniform(.045,.112))
    def scatter(a,b,m,n,range0=.071):
        for _ in range(n):
            x=a+r.gauss(.0,range0);y=b+r.gauss(.0,range0)
            grass(x,y,m,True)
    setgroup(KERB,'Fort Lodge / gate lawn and paving edge')
    for j in range(5796):
        s=r.uniform(65.74,102.28);side=r.choice([-1,1])
        edge=-west(s) if side<0 else 1.821
        d=.194+r.random()**2.18*3.681
        x,y,z=g.world((s,edge+side*d))
        # Low mown height with connected patches of longer growth in
        # protected arcs. Leave the strip beside the kerb ragged.
        band=sin(s*.572+d*1.397)+.613*cos(s*1.623-d*3.142)+.219*sin(d*11.79)
        h=.016+r.random()*.012
        if d<.331:h+=.031
        if band>.396:
            h+=.017*(band-.38)
            if j%3==1:scatter(x,y,h,4,.097)
        grass(x,y,h)
    for j in range(2144):
        x,y=GATE.point(r.uniform(8.691,13.502),r.uniform(-9.482,6.23))
        if j%11==0 and through(x,y,'grass')!=None:
            scatter(x,y,.027,4,.041)
        grass(x,y,.029,j%3==1)
    for j in range(121):
        x,y=GATE.point(r.uniform(9.356,12.357),r.uniform(-8.71,-4.731))
        if 9.71<GATE.local(x,y)[0]<11.964:
            scatter(x,y,r.uniform(.026,.123),9,.104)
    # The garden abuts the top surface, even when the sidewalk is over
    # a metre below. Put debris on the lower side and windblown tufts
    # on the high side. Use the true wall tangent at the sharp corner.
    setgroup(KERB,'University Walk / garden wall tufts')
    for j,(a,b) in enumerate(zip(BOUNDARY[9:18],BOUNDARY[10:19])):
        e=Edge(a,b)
        for k in range(round(e.w*117)):
            u=r.random()*e.w;d=.241+r.random()**2.31*2.491
            x,y=e.point(u,-d)
            grass(x,y,.043+r.random()**2.572*.177,d<.578)
    for j in range(206):
        x,y=GATE.point(r.uniform(10.,29.),r.uniform(5.179,7.262))
        scatter(x,y,r.uniform(.049,.121),4)
    # Strip beside the original iron fence.
    for j in range(819):
        s=r.uniform(12.814,31.024)
        x,y,z=t.world((s,3.982+r.uniform(.0,2.531)))
        grass(x,y,.027+.029*max(0.,cos(s*1.451)))
