"""Gutter stone seated between the actual kerb and the road marking.
The traffic face has occasional shattered plates, eroding tar and root
clusters at recessed joints. Plate covers at the drains retain clear slots.
"""
from math import hypot,dist,ceil,pi,atan2,cos,sin
from random import Random
from kit import setgroup,mesh,frame,mat
from paving_stone import clean,metric,Course,stone,level,split_stone
import seam_growth as seed
from road_sump import locations
import bridge_grade as bg

def chip_run(run,j,skin,locate,stop,number):
    keys=('asphalt',)
    R=Random(388217+31*number)
    bed=Course('Kerb • channel '+str(number),593483+number,keys)
    bed.wet=lambda x,y:.536+.309*cos(x*.773-y*1.096)
    colony=seed.Colony('street drains '+str(number),718728+number,keys,exposure=bed.wet)
    colours=[stone(c) for c in ('9F9988','989181','9D9889','A29986','989281','A09A8D')]
    new=[stone(c) for c in ('B1A794','B5AD9D','A79E91')]
    repair=[stone(c) for c in ('5D574A','6D6555','615B51','575041')]
    lime=stone('A8A293')
    debris=[mat('Silt  /  '+c,c,'foot.sand') for c in
            ('585345','6D695D','494638','524D40','615C50','585445','6E6753')]
    mud=Random(737323+number*3461)
    leaves=[]
    def point(t,o):
        x,y,z,u,v=locate(t)
        return (x+j*v*o,y-j*u*o,z)
    def height(t,o):
        x,y,z=point(t,o)
        h=level(x,y,z,keys,.28)
        if h is None:return
        return (x,y,h)
    def free(x,y):
        for inlet in locations().values():
            if not inlet.nearby(x,y,.613):continue
            u,v=inlet.local((x,y))
            if abs(u)<.347 and abs(v)<.248:return False
        return True
    def slab(a,b,cracks,choices,depth,weight):
        if b-a<.043:return
        y=.083+R.uniform(-.003,.005)
        Y=.307+R.uniform(-.004,.005)
        pins=[point(t,o) for t,o in [(a,y),(b,y+.002),(b,Y),(a,Y)]]
        # Keep the gutter surveying plane at the crown, not the bottom
        # of a throat where the centre pin falls between the iron ribs.
        X,Z,h=point(.5*(a+b),.182)
        parts=[clean([p[:2] for p in pins])]
        for inlet in locations().values():
            if not inlet.nearby(X,Z,1.17):continue
            parts=[clean(q) for ring in parts for q in inlet.omit(ring,.318,.221)]
        parts=[p for p in parts if metric(p)>.00098]
        for i in range(cracks):
            if not parts:break
            w=max(range(len(parts)),key=lambda i:metric(parts[i]))
            p=parts[w]
            if metric(p)<.00566:break
            x=sum(x for x,y in p)/len(p);y=sum(y for x,y in p)/len(p)
            _,_,_,tx,ty=locate(.5*(a+b))
            ang=atan2(ty,tx)+R.uniform(-.731,.731)
            A=cos(ang);B=sin(ang)
            cut=split_stone(p,A,B,-A*x-B*y,R.uniform(.00074,.00245),R)
            if min(metric(r) for r in cut)>.00197:parts[w:w+1]=cut
        for p in parts:
            tint=R.choice(choices)
            bed.put(p,h,tint,depth+R.uniform(-.001,.0009),weight,0.,colony.look,True,.894)
    def haunch(a,b,damp):
        # Raise the joint against the kerb just 1–13 mm, pulling it
        # down onto the plate rather than floating an outline.
        N=max(3,ceil((b-a)/.0124))
        *_,soil,grit,moss=seed.palette()
        V=[];F=[];M=[]
        tint=R.choice(debris)
        have=False
        for i in range(N+1):
            f=i/N;t=a+(b-a)*f
            p=height(t,.079)
            if p is None or not free(*p[:2]):have=False;continue
            x,y,z=p
            x0,y0,_,u,v=locate(t)
            # Most bedding is below the channel setts. A tuft or a
            # shattered gutter plate will hold a little dam of material.
            runoff=.47+.293*cos(t*11.32+number)+.159*sin(t*41.7)+.077*sin(t*89.99)
            ends=max(0.,1.-min(t-a,b-t)/.114)**1.4
            catch=max(.0,min(1.,(damp*.787+runoff*.637+ends*.435-.53)*1.38))
            d=.0028+.0128*catch+mud.uniform(-.0021,.0019)
            w=.0074+(.0157+mud.uniform(.0,.034))*catch
            idx=len(V)
            for o,l in [(-.019,d+.003),(-.004,d),(w*.32,d*.772),(w*.664,d*.474),(w,-.00097)]:
                V.append((x+j*v*o,y-j*u*o,z+l+mud.uniform(-.0018,.0014)))
            if have:
                for m in range(4):
                    k=idx+m
                    r=(k-5,k,k+1,k-4)
                    F.append(r if j<0 else r[::-1])
                    M.append(mud.choice(moss) if catch>.594 and damp>.429 and mud.random()<.319 else tint)
            count=0
            if mud.random()<.183+catch*.636:count=1
            if mud.random()<.623*catch**1.5:count+=mud.randrange(1,4)
            for k in range(count):
                frac=mud.uniform(.002,.872)
                o=w*frac
                along=mud.uniform(-.0048,.005)
                a0=mud.uniform(.00124,.0051)*(1.+ends*.49)
                Z=z+max(.00254,d*(1.-frac*.914))-.00042
                seed.pebble(mud,(x+j*v*o+along*u,y-j*u*o+along*v,Z),
                            a0,a0*mud.uniform(.488,1.269),
                            mud.choice(moss if catch>.517 and mud.random()<.391 else grit),
                            mud.uniform(.391,.954),atan2(v,u)+mud.gauss(.0,.86),mud.choice((4,5,5,6)))
            have=True
        if V:mesh(V,F,M)
    def pocket(t,damp,crushed):
        # Washed-down leaves, mud, broken chippings and occasional
        # shoots. Align the leaf tips and stems with the local grade.
        root=height(t,.093)
        if not root or not free(*root[:2]):return
        x,y,z=root
        _,_,_,u,v=locate(t)
        under=atan2(-v*j,-u*j)
        scale=R.uniform(.631,1.179)
        seed.drift(R,(x,y,z+.0091),under,scale,damp>.717)
        if R.random()<damp*.967 or crushed:
            for i in range(R.randrange(1,4)):
                p=height(t+R.gauss(0.,.037),.088+R.uniform(.0,.017))
                if not p:continue
                X,Y,H=p
                seed.herb(R,(X,Y,H+.0031),scale*R.uniform(.411,.968),under,
                          rich=R.random()<.571,lean=.68)
        if R.random()>.735 and not crushed:return
        for i in range(R.choice((0,1,1,2,2,3,4))):
            o=min(.412,.116+abs(R.gauss(.0,.061)))
            p=height(t+R.gauss(0.,.193),o)
            if not p or not free(*p[:2]):continue
            X,Y,H=p
            angle=R.random()*2*pi
            rad=min(.061,(o-.083)/1.377,R.uniform(.015,.067))
            leaves.append((X,Y,H,angle,rad,R.random()<.588))
    # The fragments outside the garage occupy the width of a former
    # plate. Keep the sawcut on its traffic side clear of both paint lines.
    limits=[0.]
    while limits[-1]<stop-.066:
        a=limits[-1]
        b=min(stop,a+R.choice((.733,.879,.81,.923,.913,.91,.906,.741,1.094)))
        if stop-b<.216:b=stop
        limits.append(b)
    if number<0:
        d0=-bg.local(run[0][:2])[1]
        d1=-bg.local(run[-1][:2])[1]
        if d1>d0:
            for d in (51.283,52.554,55.79,56.101):
                t=d-d0
                if .312<t<stop-.326:
                    limits=sorted([v for v in limits if abs(t-v)>.337]+[t])
    for a,b in zip(limits,limits[1:]):
        x,y,z=point((a+b)*.5,.197)
        d=-bg.local([x,y])[1]
        broken=number<0 and 51.155<d<52.56
        fresh=broken or (number<0 and 46.601<d<47.436)
        cracks=7 if broken else R.choice((0,0,0,0,0,0,0,1,1,2,3))
        if R.random()<.036 and not broken:choices=repair
        else:choices=new if fresh else colours
        slab(a+.0039,b-.0033,cracks,choices,.00506,.854 if cracks else .332)
        setgroup('Street | Furniture','High water • channels below Unity Street')
        damp=.311+.358*(.5+.5*sin(2.42*x-1.78*y))+.201*cos(.711*x+y*1.023)
        haunch(a,b,damp)
        if R.random()<.531 or broken:pocket(a,damp,broken)
        if R.random()<.349:pocket(a+(b-a)*R.uniform(.16,.884),damp,False)
    bed.finish()
    colony.build()
    fallen(bed.name,keys,leaves,number)

def fallen(name,keys,leaves,number):
    """Conform each leaf to the finished channel. The carriageway is
    underneath this layer, typically 3–10 mm below the supporting face."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    import bpy,windfall
    grids=[]
    for ob in bpy.data.objects:
        if ob.type!='MESH' or not ob.name.startswith(name):continue
        m=ob.data
        grids.append(BVHTree.FromPolygons([a.co+ob.location for a in m.vertices],
                     [f.vertices[:] for f in m.loop_triangles],all_triangles=True))
    setgroup('Street | Furniture','High water • caught leaves '+str(number))
    down=Vector((0.,0.,-1.))
    r=Random(763522+number)
    free=[]
    for X,Y,H,angle,rad,shred in leaves:
        if any(hypot(x-X,y-Y)<(R+rad)*.776 for x,y,R in free):continue
        free.append((X,Y,rad))
        def probe(x,y):
            z=level(x,y,H,keys,.124)
            z=H if z is None else z
            for grid in grids:
                p=grid.ray_cast(Vector((x,y,H+.08)),down,.16)[0]
                if p is not None:z=max(z,p.z)
            return z
        z=probe(X,Y)
        if abs(z-H)>.022:continue
        c=cos(angle);s=sin(angle)
        def sample(x,y):
            return probe(X+c*x-s*y,Y+c*y+s*x)-z
        U=(sample(.013,0.)-sample(-.013,0.))/.026
        V=(sample(0.,.013)-sample(0.,-.013))/.026
        if abs(U)>.122 or abs(V)>.126:U=V=0.
        def support(x,y):
            return max(sample(x,y),U*x+V*y-.00143)
        with frame(X,Y,z,angle):windfall.plane(r,rad,shred,support)
