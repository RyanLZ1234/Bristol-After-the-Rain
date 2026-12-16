"""Contact between the built frontage and the actual top of the footway.
The survey is in EPSG:27700 shifted to the kit origin. This pass runs after
the city has been assembled, so steps, pipes and projecting bases interrupt
damp deposits and rooting pockets in plan. No screen-space outlines.
"""
from math import hypot,dist,cos,sin,atan2,pi,sqrt,ceil
from random import Random
import numpy as np
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import bridge_grade as g
from kit import setgroup,mesh,mat,flush
from paving_stone import level,DOWN
import seam_growth as seeds

ARCH=('02 • College','02  /  Frogmore','03 • Park','04 • Park','03A  /',
      'College Green |','Unity Street  /','Merchant Venturers  /','Frogmore  /  Orchard',
      "Queen's Road •",'Park Row  /','Woodland Road  /','05  /  Backstreets',
      'Orchard Street  /')
TOP=('Solids •','Flags •','Pavers •','Paving •','Crossing • tactile','Haunch •')
def triangles(objects,kind):
    vertices=[];polys=[]
    for ob in objects:
        if ob.type!='MESH' or ob.hide_render:continue
        col=ob.users_collection[0].name if ob.users_collection else ''
        if kind=='walk':
            if not ob.name.startswith(TOP):continue
        elif not col.startswith(ARCH):continue
        m=ob.data
        if not m.polygons:continue
        v=np.empty((len(m.vertices),3),'f')
        m.vertices.foreach_get('co',v.ravel())
        A=np.array(ob.matrix_world,'f')
        v=v@A[:3,:3].T+A[:3,3]
        tr=m.loop_triangles
        f=np.empty((len(tr),3),'i')
        tr.foreach_get('vertices',f.ravel())
        if len(f)==0:continue
        a,b,c=v[f].transpose(1,0,2)
        u=b-a;w=c-a
        normal=np.cross(u,w)
        if kind=='walk':
            active=(normal[:,2]>.000002)
        else:
            # Low, substantially upright architectural faces, including
            # returns. Keep treads, rebates and narrow downpipes, exclude
            # glazing, lettering, inside furniture and the roof mass.
            terms=['glass','plate.glass','busglass','window','clear','fabric',
                   'leaf','bark','glow','opal','water','sootfall','mineral']
            allowed=np.array([bool(m0) and m0.get('surface_family','') not in terms for m0 in m.materials]+[False])
            slots=np.empty(len(tr),'i')
            tr.foreach_get('material_index',slots)
            span=np.hypot(normal[:,0],normal[:,1])
            low=np.minimum(np.minimum(a[:,2],b[:,2]),c[:,2])
            active=(span>.00063)&(np.abs(normal[:,2])<span*.61)&allowed[slots]&(low<60.8)
            attr=m.attributes.get('Bristol street level')
            if attr and attr.domain=='POINT':
                z=np.empty(len(v),'f')
                attr.data.foreach_get('value',z)
                active&=(v[:,2]-z)[f].min(1)<3.98
        if not active.any():continue
        idx,new=np.unique(f[active].ravel(),return_inverse=True)
        polys.extend((new.reshape(-1,3)+len(vertices)).tolist())
        vertices.extend(v[idx].tolist())
    if polys:return BVHTree.FromPolygons(vertices,polys,all_triangles=True)

class Foot:
    def __init__(self):
        bpy.context.view_layer.update()
        whole=bpy.context.scene.objects
        self.walls=triangles(whole,'wall')
        self.pavers=triangles(whole,'walk')
    def height(self,x,y,z,limit=.528):
        h=level(x,y,z,dz=limit)
        if self.pavers:
            hit=self.pavers.ray_cast(Vector((x,y,z+limit)),DOWN,2*limit)[0]
            if hit is not None and (h is None or hit.z>h):return float(hit.z)
        return h

    def edge(self,base,u,v,near,far):
        if self.walls is None:return
        X,Y,Z=base
        D=Vector((u,v,0.))
        h=Z
        for n in range(3):
            p,normal,ii,d=self.walls.ray_cast(Vector((X+near*u,Y+near*v,h+(.114 if not n else .042 if n==1 else .021))),D,far-near)
            if p is None or abs(normal.z)>.46:return
            cosine=normal.x*u+normal.y*v
            if abs(cosine)<.393:return
            sign=-1 if cosine>0 else 1
            nx=normal.x*sign;ny=normal.y*sign
            xy=hypot(nx,ny)
            nx/=xy;ny/=xy
            # Sample on the accessible side of a well, not on its floor.
            z=self.height(p.x+.031*nx,p.y+.031*ny,h,limit=.679 if not n else .173)
            if z is None:return
            h=z
        if abs(h-Z)>.628:return
        return (float(p.x),float(p.y),h,nx,ny)
def roads():
    from road_section import cross
    from unity_grade import grade
    # ray origin, estimated pavement level, plan direction and reach
    for j in (-1,1):
        def street(t,j=j):
            x,y,z,u,v=cross(t)
            return (x,y,z+.126),j*u,j*v,3.651,15.64
        yield 'College Green' if j>0 else 'Green west',-188.,-1.404,street
        yield 'Park St east' if j>0 else 'Park St west',-1.404,378.6,street
        def unity(d,j=j):
            return g.world(0.,-d,grade(d)+.129),j*g.A[0,0],j*g.A[0,1],1.616,10.79
        yield 'Unity north' if j>0 else 'Unity south',8.64,85.92 if j>0 else 80.854,unity
        def lane(d,j=j):
            x=g.centre(-d)
            return g.world(x,-d,g.lane(x,-d)+.13),j*g.A[0,0],j*g.A[0,1],1.18,11.97
        yield 'Frogmore north' if j>0 else 'Frogmore south',-16.6,45.62,lane
    def denmark(x):
        from unity_grade import denmark
        return g.world(x,-84.422,denmark(x,81.948)),g.A[1,0],g.A[1,1],1.976,8.51
    yield 'Denmark Street',-45.31,-8.3,denmark
    # At the garage and stairs the exposed return faces along the road.
    # Trace them from the approach. A transverse ray misses these faces.
    from unity_grade import WELLS,foot
    ends=[(d,u,5.989,7.836 if a<30 else 8.212)
        for a,b in WELLS for d,u in ((a,1.),(b,-1.)) if d<64.]
    ends.extend([(68.684,-1.,6.067,7.635),(68.623,-1.,5.429,6.085),
                 (68.039,1.,5.431,6.051)])
    for d,u,lo,hi in ends:
        def turn(q,d=d,u=u):
            return g.world(-q,-d+u*.477,foot(d,-q)),-u*g.A[1,0],-u*g.A[1,1],.012,.529
        yield 'Unity returns',lo,hi,turn

def walks(model,spacing=.103):
    # Short changes in depth belong to the return of a pier. Long changes
    # are separate walls. Never pull a ribbon across a door or a stair.
    for name,a,b,fn in roads():
        prev=None;line=[]
        for station in np.linspace(a,b,ceil((b-a)/spacing)+1):
            p=model.edge(*fn(station))
            if prev and p:
                x,y,z,u,v=p
                X,Y,Z,U,V=prev
                length=hypot(x-X,y-Y)
                dot=u*U+v*V
                if length<.0035:continue
                if (length>spacing*1.87 or dot<.873 or abs(Z-z)>.035+.199*length
                      or abs((x-X)*u+(y-Y)*v)>.018+length*.13):
                    if len(line)>1:yield name,line
                    line=[]
            elif prev:
                if len(line)>1:yield name,line
                line=[]
            if p:line.append(p)
            prev=p
        if len(line)>1:yield name,line

def bedding(model,name,line,r):
    green,lime,straw,soil,grit,moss=seeds.palette()
    quiet=name.startswith(('Frogmore','Unity','Denmark'))
    soilmat=mat('Sill  /  eroded lime','756B57','foot.sand')
    mortar=mat('Sill  /  old cement','61584B','foot.sand')
    silt=mat('Sill  /  dark sediment','4C463A','foot.sand')
    rot=mat('Sill  /  damp moss','504D34','foot.sand')
    # Dense spots, isolated dead patches and a clean edge at worn doors.
    # Join several lateral profiles. The first point is beneath the wall,
    # the last is under the adjacent flag, never an exposed cut edge.
    profile=[];faces=[];mi=[];clusters=[];length=0.
    last=None
    soil_type=r.choice([silt,silt,mortar,mortar,soilmat])
    # The measured strip is a succession of short tangents to the wall.
    # Resolve the exposed hand-packed edge more finely than these rays.
    # Adjacent stones change level right across the width of the joint.
    grains=Random(round((line[0][0]*119+line[0][1]*216+line[0][2]*838)*1047))
    raw=line
    line=[raw[0]]
    for a,b in zip(raw,raw[1:]):
        n=max(1,ceil(dist(a[:2],b[:2])/.0142))
        line.extend(tuple(x+(y-x)*j/n for x,y in zip(a,b)) for j in range(1,n))
        line.append(b)
    mossy=False
    for i,(x,y,z,u,v) in enumerate(line):
        damp=sin(1.527*x+.407*y)+sin(.842*x+2.891*y)+.618*cos(7.821*x-6.26*y)+.3*sin(20.1*x+13.171*y)
        damp=max(0.,min(1.,.416+.219*damp+(.057 if quiet else -.076)))
        d=sin(13.147*x+14.331*y)+.788*sin(28.311*x-21.226*y)+.508*cos(61.7*y+5.2*x)
        fade=max(.06,min(1.,.418+.638*damp+.193*d+grains.uniform(-.201,.174)))
        lift=grains.uniform(.0031,.0094)*(.266+1.09*damp)*fade
        width=grains.uniform(.0101,.0318)*(.48+.894*damp)*fade
        if not i or i==len(line)-1:
            width*=.441;lift*=.536
        h=model.height(x+u*.0083,y+v*.0083,z,.074)
        if h is None:h=z
        width=max(.0054,width)
        row=[(x+u*t,y+v*t,h+a) for t,a in [(-.009,.003+lift),(.0014,lift)]]
        for e,dh in ((.331,lift*.434),(.71,grains.uniform(-.00128,.00156)),(1.,-.0082)):
            t=width*e
            q,w=x+u*t,y+v*t
            base=model.height(q,w,z,.077)
            if base is None or abs(base-z)>.041:base=z
            row.append((q,w,base+dh))
        idx=len(profile)
        profile.extend(row)
        if last:
            dx=x-last[0];dy=y-last[1]
            a=hypot(dx,dy)
            length+=a
            pos=dx*v-dy*u
            # Millimetre-sized stones interrupt the toe of the fillet.
            # The front dies into individual flag surfaces rather than
            # having a straight cliff along the edge of a pavement.
            mossy=damp>.748 and (mossy or d>.35)
            tint=rot if mossy else soil_type
            if grains.random()<a*(4.7+damp*23.4)*fade:
                for _ in range(grains.randrange(2,10)):
                    longitudinal=grains.gauss(0.,.01)
                    normal=width*grains.uniform(.28,1.152)
                    X=x+u*normal+v*longitudinal
                    Y=y+v*normal-u*longitudinal
                    H=model.height(X,Y,z,.067)
                    if H is None:continue
                    size=grains.uniform(.0009,.00438)
                    depth=max(0.,.773-normal/width)*lift
                    seeds.pebble(grains,(X,Y,H+depth-.00036),size,size*grains.uniform(.38,1.12),
                         grains.choice(moss if mossy else soil if grains.random()<.692 else grit),
                         grains.uniform(.56,1.),atan2(-u,v),5)
            for j in range(4):
                k=idx+j
                quad=(k-5,k,k+1,k-4)
                faces.append(quad if pos>0 else quad[::-1])
                mi.append(tint if j<3 else silt)
            # Watersheds at a blocked joint host several shoots together.
            if r.random()<a*(.221+damp*2.61):
                lush=r.random()<damp**1.76*(.726 if quiet else .469)
                clusters.append((x,y,h,u,v,damp,width,lift,lush))
        last=(x,y,z)
    mesh(profile,faces,mi)
    n=0
    for x,y,z,u,v,damp,width,lift,lush in clusters:
        a=atan2(-u,v)
        S=r.uniform(.426,1.251)
        nco=r.randrange(1,5) if lush else 1
        for j in range(nco):
            t=0 if j==0 else r.gauss(.0,.072)
            d=r.uniform(.0021,min(.014,width*.671))
            p=x+u*d+t*v;y0=y+v*d-t*u
            h=model.height(p,y0,z,.052)
            if h is None:continue
            drift_h=h+max(.001,(1-d/width)*lift*.673)
            seeds.drift(r,(p,y0,drift_h),a,S*(.83 if j else 1.211),lush or damp>.697)
            if lush:
                base=(p,y0,h-.0005)
                seeds.herb(r,base,S*r.uniform(.623,1.614),a,rich=True,lean=.936)
                n+=1
            elif r.random()<.549:
                for j in range(r.randrange(2,6)):
                    d=r.uniform(.018,.085);t=r.uniform(-.09,.09)
                    p=x+u*d+t*v;y0=y+v*d-t*u
                    z1=model.height(p,y0,z,.036)
                    if z1 is not None:
                        seeds.pebble(r,(p,y0,z1),r.uniform(.0025,.0091),r.uniform(.0019,.006),
                                     r.choice(grit),r.uniform(.461,.883),r.uniform(0,pi),6)
    return length,len(clusters),n

def build():
    from collections import Counter
    model=Foot()
    stats=Counter();last=None;r=Random(160765)
    for street,run in walks(model,.0672):
        if street!=last:
            setgroup('Street | Furniture','Margins • wall foot  /  '+street)
            last=street
        length,n,g=bedding(model,street,run,r)
        stats['Contact / '+street]+=length
        stats['Sprouts']+=g;stats['Drifts']+=n
    total=sum(n for k,n in stats.items() if k.startswith('Contact'))
    print('Dressed contacts',round(total,2),'m',[(str(k),round(float(n),2)) for k,n in stats.items()],flush=True)
    flush()
