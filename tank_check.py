"""Reopen the saved meshes, including each automatic kit split. Check
the walking surfaces and the feet of cycles and cars in Blender.
Run at the root like walk_check.py with --python-exit-code 2.
"""
import sys,os
sys.path.insert(0,os.getcwd())
import bpy,numpy as np
from math import sin,cos
from north_street import floor_z,road_z
from north_domain import street
from north_course import route
from walk_check import Read
from tank_axis import *

def on(b,group,axis,x,d,z,low=-.001,high=.0075,check=True):
    u,v=axis.point(x,d)
    p=(round(x,3),round(d,3))
    h=b.at(group,(u,v,z))
    b.trace(group,h-z,low,high,p)
    if check:b.trace(group+' / exposed',floor_z(u,v)-z,-6.,.003,p)
def gate(b):
    """Measure the tread below loose leaves and the loose cover separately.
    Do not skip other occluders, the mortar bed, nosing or the floor."""
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    group='Tankard / two gate steps'
    trees=[]
    for o in bpy.context.scene.objects:
        if o.type!='MESH' or not o.name.startswith(group):continue
        m=o.data
        keep=[list(f.vertices) for f in m.polygons
              if 'University / decaying leaves ' not in m.materials[f.material_index].name]
        if keep:trees.append(BVHTree.FromPolygons([o.matrix_world@v.co for v in m.vertices],keep))
    assert trees
    for j in range(2):
        z=72.064+.164*j
        for d in (-.662,-.218,.208,.612):
            for t in (.074,.26,.387):
                u=.417*j+t
                x,y=BRICK_DOOR.point(u,d)
                p=Vector((x,y,z+.077))
                h=max((hit.z for tree in trees if (hit:=tree.ray_cast(p,(0,0,-1),.231)[0]) is not None),default=-1000.)
                b.trace(group,h-z,-.001,.0075,(u,d))
                b.trace(group+' / exposed',floor_z(x,y)-z,-6.,.003,(u,d))
                b.trace(group+' / leaf cover',b.at(group,(x,y,z))-h,-.00004,.015,(u,d))

def stairs(b):
    for j in range(7):
        for x in (23.736,24.431,25.638,25.699,26.931,28.297,29.836,31.851):
            for t in (.063,.142,.191):
                on(b,'Tankard / Biomedical',FACE,x,1.544*j/7+t,DOOR-j*.136)
    # Joint centre has exposed mortar 13 mm below the stones. Its two
    # edges and the floor of the slot are three distinct measurements.
    for j in range(7):
        for t in (.063,.142,.191):
            z=DOOR-j*.136
            x,y=FACE.point(25.668,1.544*j/7+t)
            b.trace('Biomedical recessed joint',b.at('Tankard / Biomedical',(x,y,z))-z,-.0134,-.0126,(j,t))
    for j in range(15):
        for x in (-6.244,-5.482,-4.831,-3.603,-2.989,-1.113,-.593):
            for t in (.032,.126,.226):
                on(b,'Ada Lovelace / Engineering',AD,x,-j*.296-t,ALANDING+(j+1)*.136)
    for a,h,n in ((N1,NBASE,6),(N2,NBASE+.888,5)):
        for k in range(n):
            for d in (-.839,-.325,.517,.839):
                for t in (.049,.174,.293):
                    on(b,'Ada Lovelace / stepped',NORTH,a+k*NSTEP+t,d,h+.148*(k+1))
    for j in range(23):
        for d in (.405,.789,1.141,1.457):
            for t in (.049,.157,.251):
                on(b,'729752004 · ',FIRE,10.332-.2874*j-t,d,CROWN+.161*(j+1))
    for j in range(2):
        for a in (.497,1.583,2.331,3.673):
            for t in (.09,.231):on(b,'Tankard / lower entrance',SHIELD,a,1.373-.331*j-t,APRON+(j+1)*.143)
    gate(b)
    end=COURT+.02;mid=YARD-(YARD-end)*9/21.
    for axis,n,top,low,u0,u1 in ((FLIGHT_A,9,YARD,mid,.173,3.132),(FLIGHT_B,12,mid,end,.281,4.776)):
        for j in range(n):
            for t in (.33,.69):
                for d in (-.704,-.283,.281,.643):
                    on(b,'Tankard / court escape',axis,u0+(u1-u0)*(j+t)/n,d,top-(j+1)*(top-low)/n)
    for j in range(6):
        for t in (.073,.141,.231):
            for k in (-.643,-.217,.224,.673):
                on(b,'Tankard / slotted exit',FACE,23.103*2.5/6.+k,2.515-j*.289-t,72.578-(5-j)*.169,high=.012)
def cantocks(b):
    # Sample before and after *every* change of plane, avoiding the
    # traction strip and the open 4 mm joints between individual stones.
    for j,x in enumerate(CANT_STEPS):
        for d in (-1.746,-1.163,-.823,-.344,.273,.91,1.36,1.787):
            for a in (x-.033,x+.058,x+.312):
                z=cant_z(a)+.003
                if a<CANT_STEPS[0]:z=CANT_TOP+.003
                on(b,'Tankard / Cantocks Steps',CANT,a,d,z,-.004,.012)
    for i in range(28):
        a=CANT_STEPS[i];A=CANT_STEPS[i+1];s=.363*a+.637*A
        for d in (-1.439,-.402,.24,1.663):
            on(b,'Tankard / Cantocks Steps',CANT,s,d,cant_z(s)+.003,-.014,.014)
    # Contact heights at the first and last ends of the top landing
    # depend on the actual triangulated footpath.
    for d in (-1.849,-1.263,-.293,.824,1.571):
        t=floor_z(*CANT.point(-1.248,d))
        on(b,'Tankard / Cantocks Steps',CANT,-1.23,d,t+.007,-.003,.018)
def bridge(b):
    b0,b1,b2=[np.array(FACE.local(*p)) for p in RAILS[1160692282]]
    a0,a1,a2,a3,a4=[np.array(FACE.local(*p)) for p in RAILS[1160692283]]
    turn=71.884
    for l,r,L,R,z,h,n in [(a0,b0,a1,b1,RAMP_BASE,turn,9),
            (a3,np.array([a3[0],.11]),a4,np.array([a4[0],.11]),turn,DOOR,17)]:
        for j in range(n):
            for v in (.073,.466,.944):
                t=(j+v)/n
                for f in (.167,.373,.703,.829):
                    x,d=((1-f)*l+f*r)*(1-t)+t*((1-f)*L+f*R)
                    on(b,'Tankard / red switchback',FACE,x,d,z+(h-z)*t,-.002,.002)
    for f in (.188,.446,.777):
        x,d=a0*(1-f)+b0*f
        on(b,'Tankard / red switchback',FACE,x-.141,d+.212,RAMP_BASE+.003)
def crossing(b):
    n=0
    for x,y,u,v,side,k in street()['ramps']:
        if k!='tankard':continue
        n+=1
        for i in range(-2,2):
            for j in (0,1):
                for a,t in [(.0,.0),(-.066,-.132),(.132,.132),(-.132,.132),(.066,-.132)]:
                    s=(i+.5)*.403+a;d=.39+j*.403+t
                    X=x+s*u-d*side*v;Y=y+s*v+d*side*u
                    z=floor_z(X,Y)
                    delta=b.at('Tankard / tactile inserts',(X,Y,z))-z
                    b.trace('drop tiles',delta,.001,.021,(n,i,j,a,t))
    assert n==3
    c=route('Walk')
    for d in (-2.114,-1.052,.0,1.053,2.111):
        for i in (-.434,-.013,.427):
            x,y,h=c.world((CROSS+i,d))
            z=road_z(x,y)
            delta=b.at('Markings | Walk',(x,y,z))-z
            b.trace('piano crossing',delta,.001,.002,(i,d))
def geometry(name):
    rows=[]
    for o in bpy.context.scene.objects:
        if not (o.type=='MESH' and o.name.startswith(name)):continue
        a=np.empty(len(o.data.vertices)*3,'f')
        o.data.vertices.foreach_get('co',a)
        M=np.array(o.matrix_world)
        rows.append(a.reshape(-1,3)@M[:3,:3].T+M[:3,3])
    if not rows:raise KeyError(name)
    return np.concatenate(rows)

def traffic(b):
    from tank_passage import cars,coords
    from vehicles import wheel_layout
    w=route('Walk')
    for s,d,a,index in cars:
        x,y,z=w.world((s,0.))
        yaw=w.yaw(s)
        V=geometry('Motor traffic  '+str(index))
        rel=V[:,:2]-np.array([x,y])
        t=s+rel[:,0]*cos(yaw)+rel[:,1]*sin(yaw)
        for _ in range(3):
            v=np.array([w.at(q)for q in t])
            dx=V[:,0]-v[:,0];dy=V[:,1]-v[:,1]
            t+=dx*v[:,3]+dy*v[:,4]
        r=dx*v[:,4]-dy*v[:,3]
        gap=np.array([offset(q,-1) for q in t])+r
        b.trace('car clear of kerb',float(gap.min()),.035,.77,index)
        b.trace('car clear of lane',float(-r.max()),1.21,2.16,index)
        # The lowest actual vertices below each axle against the surface.
        rear,fore,radius,tyre=wheel_layout('car',index)
        track=radius-.046-.295*tyre
        x,y,_=w.world((s,d))
        for u in (rear,fore):
            for sign in (-1,1):
                err=V[:,:2]-np.array([x+u*cos(yaw+a)-sign*track*sin(yaw+a),
                                       y+u*sin(yaw+a)+sign*track*cos(yaw+a)])
                focus=V[(err**2).sum(axis=1)<.166**2]
                _,X,Y,Z=min((p[2],*p) for p in focus)
                b.trace('parked tyre',Z-road_z(X,Y),-.011,.011,(index,u,sign))
    spots=geometry('Tankard / roadside cycle bay')
    for s,d,a,col in coords:
        if col is None:continue
        yaw=w.yaw(s)+a
        x,y,_=w.world((s,d))
        for sign in (-1,1):
            u=x+.521*sign*cos(yaw);v=y+.521*sign*sin(yaw)
            opt=spots[(spots[:,0]-u)**2+(spots[:,1]-v)**2<.089**2]
            X,Y,Z=opt[opt[:,2].argmin()]
            b.trace('roadside cycle',Z-road_z(X,Y),-.002,.002,(s,sign))

def woodland(b):
    # Large crowns can span multiple kit pieces. A translated last
    # piece alone produces a deceptively plausible trunk at ground level.
    from mathutils import Vector
    from tank_crown import sites
    expected=sites()
    chunk={}
    for obj in bpy.context.scene.objects:
        if 'Cantocks stem' not in obj:continue
        x,d=obj['Cantocks stem']
        key=(round(x,3),round(d,3))
        chunk.setdefault(key,[]).append(obj)
    for x,d,h,k,w in expected:
        key=(round(x,3),round(d,3))
        items=chunk[key]
        if sorted(i['Branch index'] for i in items)!=list(range(len(items))):raise AssertionError(key)
        # All pieces use the same transform about the root.
        X,Y=CANT.point(x,d)
        z=floor_z(X,Y)-.047
        zz=max((o.matrix_world@Vector(c)).z for o in items for c in o.bound_box)
        b.trace('tree height',zz-z-h,-.001,.001,key)
        assert len(items)>1
    assert len(chunk)==len(expected)

def report(b):
    for tag,v in b.hits.items():
        print('CHECK',tag,len(v),'min/max mm',round(min(v)*1000,2),round(max(v)*1000,2),flush=True)
    print('Tankard and Cantocks',sum(map(len,b.hits.values())),'samples',len(b.errors),'exceptions',flush=True)
    if b.errors:
        for s in sorted(set(e[0] for e in b.errors)):
            pts=[q for q in b.errors if q[0]==s]
            print('FAIL',s,len(pts),pts[:5],flush=True)
        raise AssertionError(b.errors[-2:])
def run():
    b=Read()
    stairs(b);bridge(b);cantocks(b);crossing(b);traffic(b);woodland(b)
    report(b)
if __name__=='__main__':run()
