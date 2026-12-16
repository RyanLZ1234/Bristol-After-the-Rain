"""Great George Street: worn flags, broken kerbs, cast utility plates,
plane tree pits, fallen leaves and localised weed growth between stones.
"""
from george_fabric import *
from george_lease import TREES
from brandon import BOLES
from road_skin import Inlay,footway,asphalt
from utility_paving import Openings
from park_flags import palette,grade_pieces,DEPOT
from paving_stone import Course,level
from seam_growth import Colony,herb,pebble,palette as greens
from pathlib import Path
import windfall

ARCHIVE=Path(__file__).with_name('precinct')/'george.npz'
COURSES={-1:'Great George south',1:'Great George north'}
def sd(p):return gg.world(p)
xy=gg.pos
def shelf(t,v):
    x,y=gg.pos(t,v)
    return level(x,y,gg.grade(t)+.143,DEPOT,1.416)
def shadow(x,y):
    t,v=gg.loc(x,y)
    u=abs(v)
    end=(5.933 if v<0 else 8.13)
    fade=max(.0,.513*(1.-(end-u)/.67),.42*(1-(u-3.75)/.61))
    if v>0 or t>200.:
        add=max((.813*exp(-.66*((t-a)**2+(v-b)**2)) for a,b,h,r in TREES+BOLES if abs(a-t)<3.211),default=.0)
    else:add=.186*gg.area(t) if u>5.38 else .0
    return .063+min(.684,(fade+add)*(.78+.31*sin(t*.517+v*.263)))
def stonework(data,k):
    r=Random(53381+k*167)
    label=COURSES[k]
    ducts=Openings()
    measures=data['D'+str(k)]
    for (t,v,w,d,a),kind in zip(measures,data['K'+str(k)]):
        x,y=gg.pos(t,v)
        ducts.add(x,y,shelf(t,v),gg.theta+.004765-a,w,d,str(kind))
    layer=Inlay('Pavers • hatches  /  '+label,footway())
    ducts.make(layer,layer.name)
    layer.commit()
    V=data['V'+str(k)]
    layout=data['P'+str(k)]
    materials=palette()
    flags=Course('Flags • '+label,11793+k,DEPOT)
    flags.old.update(materials[2][-3:]+materials[0][-2:]+materials[4][-2:])
    flags.wet=shadow
    plants=Colony(label,1842+k,DEPOT,shadow)
    def observe(C,P,plane):
        x,y,h=C;t,v=gg.loc(x,y)
        if any(abs(t-a)<w*.5+.07 and abs(v-b)<d*.5+.07 for a,b,w,d,q in measures):return
        if (65.16<t<78.33 and v>0. and v>5.63) or (v<0 and abs(v+4.877)<.317):
            if r.random()<.691:return
        if shadow(x,y)<.125 and r.random()<.638:return
        plants.look(C,P,plane)
    for start,length,family,area in layout:
        a=int(start);q=V[a:a+int(length)]
        t,v=q.mean(0)
        H=shelf(t,v)
        if H is None:raise RuntimeError(('Unseated flag',label,t,v))
        age=.12+.15*sin(.1561*t+1.311*v)+.189*sin(.68*t+v*.17)
        age+=.923*shadow(*gg.pos(t,v))
        age=min(1.,max(.0,age))
        patch=any(abs(t-a)<w+.236 and abs(v-b)<d+.246 for a,b,w,d,q0 in measures)
        if patch:age=min(1.,age+.296)
        old=(41.33<t<119.3 and v>0) or (83.71<t<132.47 and v<0)
        tone=1 if family>0 else 4
        if (patch and r.random()<.46) or r.random()<.036:tone=r.choice([3,4,0])
        elif old and r.random()<.21:tone=4
        if age>.618 and r.random()<.387:tone=0
        z=.00861+r.uniform(-.00091,.00107)
        if r.random()<.051*age:z+=r.uniform(-.00233,.00234)
        M=r.choice(materials[tone])
        poly=[gg.pos(*p) for p in q]
        parts=grade_pieces(poly,H)
        for tile in parts:
            oldcount=flags.rejected
            flags.put(tile,H,M,z,.092+age*.626,.014+age*.071 if area>.034 and len(parts)==1 else 0.,
                      observe,True,.731+age*.532)
            if flags.rejected>oldcount:print('Seat issue',round(t,4),round(v,4),tile,flush=True)
    flags.finish()
    plants.build()
    if flags.rejected:raise RuntimeError((k,'landings',flags.rejected))
    flush()
def mulch(data):
    colors=greens()
    soil=colors[3];r=Random(61944)
    layer=Inlay('Pavers • mature plane tree openings',footway())
    setgroup('Street | Furniture','Old plane beds  /  surface roots and chaff')
    for i,(a,b,u,v) in enumerate(np.vstack([data['T1'],data['T-1']])):
        # Fit bark chips and the occasional shoot into earth surrounding
        # the existing buttress roots. Centring is intentionally asymmetric.
        layer.patch([(a,b),(u,b),(u,v),(a,v)],r.choice(soil),.0049,gg.world)
        for k in range(r.randrange(136,233)):
            t=r.uniform(a,u);w=r.uniform(b,v)
            if hypot(t-(a+u)/2,w-b-.68)<.301:continue
            height=shelf(t,w)
            if height is None:continue
            p=(*gg.pos(t,w),height+.00401)
            if r.random()<.033 and k%2:herb(r,p,r.uniform(.49,.949),r.random()*tau)
            else:
                R=r.uniform(.006,.046)
                pebble(r,p,R,R*r.uniform(.263,.774),r.choice(colors[r.choice([3,3,4,5])]),r.uniform(.212,.892),r.uniform(0,tau))
    layer.commit()
def litter():
    # Evaluate pitch and roll from the exact surface. A leaf trapped by a
    # kerb sits below the verge, while one on the tree pit sits below a slab.
    R=Random(94846)
    setgroup('Street | Furniture','Great George  /  windfall and beech litter')
    street=asphalt()
    def lay(t,v,kerb,pit=False):
        if kerb:
            def zz(a,b):return street.height(*gg.world((a,b)))
            lift=.0008
        else:
            zz=shelf
            lift=.00481 if pit else .00894
        z=zz(t,v)
        if z is None:return
        lo=zz(t-.073,v);hi=zz(t+.073,v)
        Y=zz(t,v+.073);y=zz(t,v-.073)
        if None in [lo,hi,Y,y]:return
        dx=(hi-lo)/.146;dy=(y-Y)/.146
        if hypot(dx,dy)>.27:return
        with frame(*gg.pos(t,v),z+lift,gg.theta,-atan(dx),atan(dy)):
            with frame(0,0,0,R.random()*tau):
                windfall.plane(R,R.uniform(.035,.083),R.random()<.234)
    for i,(a,b,H,w) in enumerate(TREES+BOLES):
        for j in range(R.randint(15,38)):
            t=a+R.gauss(.271,1.106)
            if R.random()<.548:lay(t,(3.404+gg.pocket(t)-R.random()**2*.354) * (1 if b>0 else -1),True)
            else:
                v=b+R.gauss(.123,.693)
                if hypot(t-a,v-b)<.351:continue
                lay(t,v,False,abs(t-a)<.824 and abs(v-b)<.684)
    for a in [42.8,48.1,56.1,66.9,72.3,78.1,90.4,103.7,119.2,142.7,183.3,189.3,198.1,201.37,202.63,218.23,231.67,256.968]:
        for j in range(R.randint(7,15)):
            t=a+R.gauss(-.37,1.07)
            if j%3==1:lay(t,-3.373+.29*R.random(),True)
            else:lay(t,-5.707+.791*R.random()**2,False)
def build():
    with np.load(ARCHIVE,allow_pickle=False) as data:
        for k in (-1,1):stonework(data,k)
        mulch(data)
    litter()
