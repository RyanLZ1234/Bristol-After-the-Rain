"""Campus street section, return walls, tactile ramps and stepped paths.
All z values are national datum. Project onto the actual ground triangles.
"""
from north_fabric import *
from north_domain import CACHE,street,inside
from mathutils.bvhtree import BVHTree
from collections import defaultdict
TOWN='11  /  Hill · streets'
joint=m('Pennant seams','413D36','rubber')
mortar=m('Lime joint','554C42','concrete')
wear=colours('Granite set','867E73 857D74 938A7D 968D80 80786E 827D76 8C8176','trim')
split=colours('Sandstone wall','725242 7A5643 6E4D3D 765140 865E4B','stone.rubble')
limestone=colours('Pennant wall','645B50 695D4D 665D52 5A554C 756756','stone.rubble')
tactile=colours('Dropped kerbs','9F765E 955C48 B0966D B69674','concrete')
flags=colours('Paving treads','968876 958979 928472 867866 827768','stone.tread')
@lru_cache(None)
def floor_mesh(name):
    import parkbed
    d=parkbed.land()
    v=d[name+'V'];f=d[name+'F']
    if name in ('concrete','grass','paving'):
        import folk
        v=folk.apron(v)
    return BVHTree.FromPolygons(v.tolist(),f.tolist(),all_triangles=True)
def through(x,y,key):
    h=floor_mesh(key).ray_cast((x,y,188.),(0.,0.,-1.),210.)[0]
    return h.z if h is not None else None
@lru_cache(180000)
def floor_z(x,y):
    for key in ('concrete','paving','grass','asphalt','water'):
        z=through(x,y,key)
        if z!=None:return z
    return ground(x,y)+.12
def road_z(x,y):return through(x,y,'asphalt')
def support(x,y):
    z=road_z(x,y)
    return floor_z(x,y) if z is None else z
def road(x,y):return road_z(x,y)!=None
def along(a,b,w,t,material):
    # Centred at a and b, pitched tangent in plan and in section
    x,y,z=a;dx,dy,dz=b[0]-x,b[1]-y,b[2]-z
    with frame(x+dx*.5,y+dy*.5,z+dz*.5,atan2(dy,dx),-atan2(dz,hypot(dx,dy))):
        box(0,0,0,hypot(dx,dy,dz)+.011,w,t,material)
def edge_blocks():
    # Directed asphalt boundary with the carriageway on the left.
    from north_domain import surface
    e=surface()['edges'].astype(float)
    r=Random(13559)
    delta=e[:,1,:2]-e[:,0,:2]
    ln=np.linalg.norm(delta,axis=1)
    valid=ln>.0008
    e=e[valid];delta=delta[valid];ln=ln[valid]
    normal=delta[:,::-1]*[1.,-1.]/ln[:,None]
    nodes,ix=np.unique(e[:,:,:2].reshape(-1,2),axis=0,return_inverse=True)
    ix=ix.reshape(-1,2)
    turns=np.zeros_like(nodes)
    count=np.zeros(len(nodes))
    for idx in ix.T:
        np.add.at(turns,idx,normal)
        np.add.at(count,idx,1.)
    turns/=np.maximum(.002,np.linalg.norm(turns,axis=1))[:,None]
    vec=turns[ix]
    c=(vec*normal[:,None]).sum(2)
    vec/=np.maximum(.77,c)[:,:,None]
    vec=np.where((c<.32)[:,:,None],normal[:,None,:],vec)
    # Continuous closed backing fills even the paving corner of an oblique joint.
    setgroup(TOWN,'Backing / behind the kerb')
    x=e[:,:,0];y=e[:,:,1];z=e[:,:,2];h=e[:,:,3]
    v=np.stack((np.stack([x,y,z-.068],2),np.stack([x,y,h+.0008],2)),axis=2)
    f=np.arange(len(e)*4).reshape(-1,4)[:,[0,1,3,2]]
    mesh(v.reshape(-1,3).tolist(),f.tolist(),joint)
    # Each sett gets a chamfer, its own skewed ends and a small dip.
    n=np.maximum(1,np.rint(ln/.892).astype(int))
    m=np.repeat(np.arange(len(e)),n)
    n0=np.arange(len(m))-np.repeat(n.cumsum()-n,n)
    gap=np.minimum(.12,.0046/ln[m])
    p=(n0/n[m]+gap)[:,None]
    q=((n0+1)/n[m]-gap)[:,None]
    base=e[m,0];step=e[m,1]-base
    a=base+step*p;b=base+step*q
    ua=vec[m,0];d=vec[m,1]-ua
    na=ua+d*p;nb=ua+d*q
    gen=np.random.default_rng(247581)
    granular=gen.uniform(.001,.0065,len(m))
    width=gen.uniform(.154,.181,len(m))
    ha=np.minimum(a[:,3]-a[:,2],.13);hb=np.minimum(b[:,3]-b[:,2],.13)
    def course(a,n,h):
        levels=[]
        for k,dh in [(-.015,-1.),(-.015,-.018),(.002,.0),(width,.002),(width,-.047)]:
            xy=a[:,:2]+n*np.broadcast_to(k,len(n))[:,None]
            z=a[:,2]-.031 if dh<-0.5 else a[:,3]+dh+granular
            levels.append(np.column_stack((xy,z)))
        return np.stack(levels,axis=1)
    vertices=np.concatenate((course(a,na,ha),course(b,nb,hb)),axis=1)
    spans=[(0,1,6,5),(1,2,7,6),(2,3,8,7),(3,4,9,8),(4,3,2,1,0),(5,6,7,8,9)]
    for start in range(0,len(m),6900):
        pp=vertices[start:start+6900]
        setgroup(TOWN,'Dressed granite / %02d'%(start//6900))
        fs=[tuple(i+l for l in seg) for i in range(0,len(pp)*10,10) for seg in spans]
        ms=[r.choice(wear) for _ in pp]
        mesh(pp.reshape(-1,3).tolist(),fs,[c for c in ms for _ in spans])
    print('Kerb stones / north',len(m),flush=True)
def crossings():
    setgroup(TOWN,'Blister paving / dropped crossings')
    r=Random(11796)
    done=[]
    import north_kerbs as nk
    for x,y,u,v,side,kind in street()['ramps']:
        if kind=='tankard':continue  # return wings in tank_passage
        if any(hypot(a-x,b-y)<1.4 for a,b in done):continue
        dx,dy=-v*side,u*side
        if road(x+.42*dx,y+.42*dy):continue
        done.append((x,y))
        control=kind in ('traffic_signals','controlled','zebra')
        mat=r.choice(tactile[:2] if control else tactile[2:])
        count=3 if nk.controlled((x,y,u,v,side,kind)) else 2
        for i in range(-count,count):
            for j in range(2):
                cx=x+(i+.5)*.405*u+(.414+j*.404)*dx
                cy=y+(i+.5)*.405*v+(.414+j*.404)*dy
                z=floor_z(cx,cy)
                if road(cx,cy):continue
                def pos(k,l):
                    a=cx+k*u+l*dx;b=cy+k*v+l*dy
                    return a,b,floor_z(a,b)
                ps=[pos(k,l) for k,l in [(-.2,-.2),(.2,-.2),(.2,.2),(-.2,.2)]]
                if max(abs(zz-z) for _,_,zz in ps)>.121:continue
                if side<0:order=[3,2,1,0]
                else:order=[0,1,2,3]
                verts=[(a,b,c+d)for d in (-.028,.01) for a,b,c in [ps[j] for j in order]]
                if count==3:
                    verts.append((cx,cy,z+.0102))
                    shell=[(4,5,8),(5,6,8),(6,7,8),(7,4,8)]
                else:shell=[(4,5,6,7)]
                mesh(verts,shell+[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat)
                for k in range(-3,3):
                    for l in range(-3,3):
                        a,b,c=pos((k+.5)*.066,(l+.5)*.066)
                        cyl(a,b,c+.009,.014,.013,mat,6,.011)
    print('Ramped crossings',len(done),flush=True)
def wall_run(a,b,w,stone,cap=coping,top=.128):
    x,y,z,h=a;X,Y,Z,H=b
    width=hypot(X-x,Y-y)
    if width<.013:return
    with frame(x,y,0,atan2(Y-y,X-x)):
        def slice(d,lo,hi,end1,end2,mat):
            pts=[(u,q,r)for u,c,t in [(-.012,lo,hi),(width+.012,end1,end2)] for q,r in [(-d,c),(d,c),(d,t),(-d,t)]]
            mesh(pts,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat)
        slice(w*.5,z,h,Z,H,stone)
        if top:
            slice(w*.5+.043,h-.044,h+top,H-.044,H+top,cap)
def guard(a,b,h=.967,r=.017,step=.15,material=iron):
    x,y,z=a;X,Y,Z=b;w=hypot(X-x,Y-y)
    if w<.061:return
    with frame(x,y,0,atan2(Y-y,X-x)):railing(0,w,0,z,Z,h,r,step,material)
def cuttings():
    r=Random(92314)
    for code,pts in street()['cuts']:
        setgroup(TOWN,'Retaining works / '+code)
        width=.422 if code!='Cecil Powell' else .51
        high=code in ('Cecil Powell','Lower Church Lane')
        for j,(a,b) in enumerate(zip(pts,pts[1:])):
            x,y,z,t=a;X,Y,Z,T=b
            lift=.327 if high else .268
            wall_run((x,y,z-.859,t+lift),(X,Y,Z-1.01,T+lift),width,limestone[2] if not high else rubble[1])
            if code=='Cecil Powell':continue
            guard((x,y,t+lift+.119),(X,Y,T+lift+.119),.846,.0146,.143)
            if j%6==0:
                cyl(x,y,t+lift+.565,.052,.96,iron,8)
                cyl(x,y,t+lift+.847,.069,.056,strap,8)
                sphere(x,y,t+lift+1.067,.067,.068,.075,iron,8,4)
            if j%15==3 and t-z>.66:
                with frame(x,y,0,atan2(Y-y,X-x)):
                    u=-1 if high else 1
                    for yy in (u*.22,u*.27):
                        cyl(0,yy,(z+t)/2,.053,t-z+.341,iron,8)
                    for zz in [z+.206,t-.111]:cyl(0,u*.259,zz,.077,.087,strap,8)
def build():
    edge_blocks()
    crossings()
    cuttings()

def cycle_store(p):
    """Clear one-way curving cover open on the garden side."""
    from streetlife import _bike,_init
    _init()
    i=p['i'];r=Random(i);edges=p['parts'][0]['walls']
    coords=np.array([v[:2] for v in edges])
    x,y=coords.mean(0)
    w=max(hypot(a-u,b-v) for a,b,u,v,*rest in edges)-.09
    angle=p['angle']
    t=min([row for k in ['4315921','4315922']for row in street()['profiles'][k][1]],key=lambda q:hypot(q[0]-x,q[1]-y))
    if (t[0]-x)*sin(angle)-(t[1]-y)*cos(angle)<0:angle+=pi
    def hf(a,b):
        return floor_z(x+a*cos(angle)-b*sin(angle),y+a*sin(angle)+b*cos(angle))
    z1,z2=hf(-w*.5,0),hf(w*.5,0)
    with frame(x,y,(z1+z2)/2,angle,-atan2(z2-z1,w)):
        box(0,0,-.082,w,2.131,.241,basecourse)
        box(0,0,.031,w,2.131,.067,flags[1])
        yz=[(-.973,.087),(-.973,.792)]+[(.987-1.96*cos(a),.792+1.411*sin(a)) for a in np.linspace(.131,pi/2,12)]
        for j in range(5):
            xx=w*(j/4-.5)
            for (b,z),(c,h) in zip(yz,yz[1:]):
                beam((xx,b,z),(xx,c,h),.035,zincdark,7)
                if j<4:
                    face([(xx,b,z),(xx+w/4,b,z),(xx+w/4,c,h),(xx,c,h)],clear)
            if j in (0,2,4):
                for yy in (-.863,.93):
                    height=1.23 if yy<0 else 2.192
                    box(xx,yy,height/2,.068,.075,height,iron)
                    box(xx,yy,.104,.177,.211,.095,zincdark)
                if j!=2:face([(xx,v,h) for v,h in yz]+[(xx,.987,.084)],clear)
        for yy,zz in (yz[0],yz[1],yz[-1]):box(0,yy,zz,w+.041,.063,.054,zincdark)
        for j in range(5):
            u=w*((j+.5)/5-.5)
            if r.random()<.462:
                with frame(u,.059,.072,r.choice([-pi/2,pi/2])+r.uniform(-.094,.094)):_bike(r.randrange(7))
            else:
                for b in (-.39,.39):
                    cyl(u,b,.445,.023,.78,zinc,7)
                beam((u,-.40,.831),(u,.40,.831),.023,zinc,7)
        for k in (-1,1):
            box(k*w*.5,-.879,.981,.073,.073,.075,gold)
