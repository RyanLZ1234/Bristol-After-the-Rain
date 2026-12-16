"""University Walk and Fort Lodge. Validate saved geometry against the
road mesh and design frame, with independent footprint and kerb probes.
Run with Blender from the root. The Cantocks landing is checked only in
the full build. The pilot has no Cantocks flight.
"""
import os,sys
sys.path.insert(0,os.getcwd())
from math import sin,cos,hypot
import numpy as np
import bpy
from mathutils import Vector
from north_course import route
from north_street import through,road_z,floor_z
from lodge_axis import OUTLINE,GATE,THRESHOLD,lane,Edge
from walk_check import Read

def vehicles(b):
    from tank_check import geometry
    from vehicles import wheel_layout
    from lodge_bays import cars
    w=route('Walk')
    for s,d,a,index in cars:
        x,y,z=w.world((s,0.))
        yaw=w.yaw(s)
        V=geometry('Motor traffic  '+str(index))
        rel=V[:,:2]-np.array([x,y])
        t=s+rel[:,0]*cos(yaw)+rel[:,1]*sin(yaw)
        for _ in range(3):
            u=np.array([w.at(q)for q in t])
            dx=V[:,0]-u[:,0];dy=V[:,1]-u[:,1]
            t+=dx*u[:,3]+dy*u[:,4]
        r=dx*u[:,4]-dy*u[:,3]
        gap=r-np.array([lane(q,-1) for q in t])
        b.trace('car to kerb',float(gap.min()),.069,.73,index)
        b.trace('clear to centre',float(-r.max()),1.219,2.87,index)
        rear,fore,radius,tyre=wheel_layout('car',index)
        track=radius-.046-.295*tyre
        x,y,_=w.world((s,d))
        for k in (rear,fore):
            for sign in (-1,1):
                err=V[:,:2]-np.array([x+k*cos(yaw+a)-sign*track*sin(yaw+a),
                                       y+k*sin(yaw+a)+sign*track*cos(yaw+a)])
                focus=V[(err**2).sum(axis=1)<.166**2]
                _,X,Y,Z=min((p[2],*p) for p in focus)
                b.trace('tyre to asphalt',Z-road_z(X,Y),-.011,.011,(index,k,sign))

def trees(b):
    from lodge_plant import crowns
    chunks={}
    for o in bpy.context.scene.objects:
        if 'Lodge stem' not in o:continue
        p=tuple(round(a,3)for a in o['Lodge stem'])
        chunks.setdefault(p,[]).append(o)
    roots=crowns()
    assert len(roots)==len(chunks)
    for X,Y,h,k,w in roots:
        p=round(X,3),round(Y,3)
        parts=chunks[p]
        assert len(parts)>1 and sorted(o['Branch index']for o in parts)==list(range(len(parts)))
        z=floor_z(X,Y)
        b.trace('grass at tree',z-through(X,Y,'grass'),-.001,.001,p)
        H=max((o.matrix_world@Vector(v)).z for o in parts for v in o.bound_box)
        b.trace('surveyed crown envelope',H-(z-.047+h),-.001,.001,p)

def passage(b):
    import lodge_iron as iron
    # The continuous drive passes between the opened iron leaves.
    # The wing walls must not extend across the kerbs or the topcoat.
    tt=route('Fort Lodge')
    for d in [-1.31,-.414,0.,.412,1.27]:
        last=None
        for s in np.linspace(68.,105.,186):
            x,y,_=tt.world((s,d))
            z=road_z(x,y)
            if z is None:raise ValueError(('break in drive',s,d))
            if last is not None:
                b.trace('drive 20cm increments',z-last,-.03,.03,(round(s,2),d))
            last=z
    entry=Edge(OUTLINE[3],OUTLINE[4])
    house=next(o.name.split(' · west lodge')[0]+' · west lodge'for o in bpy.context.scene.objects if ' · west lodge' in o.name)
    for f in [.22,.37,.53,.74]:
        for d in (.068,.138,.195,.25):
            x,y=entry.point(entry.w*f,d)
            b.trace('side threshold',b.at(house,(x,y,THRESHOLD+.012))-THRESHOLD,.011,.013,(f,d))
        x,y=entry.point(entry.w*f,.29)
        b.trace('step to gate path',THRESHOLD+.012-floor_z(x,y),.032,.092,f)
    # A series of profiles across the actual path, including its
    # diagonal throat. Check both transitions onto and off the road.
    for x0,d0,x1,d1 in [(8.014,-3.73,11.239,-3.672),(11.25,-3.678,13.109,-3.399),
                         (7.921,-3.954,11.394,-3.968)]:
        last=None
        for t in np.linspace(.0,1.,39):
            x,y=GATE.point(x0+(x1-x0)*t,d0+(d1-d0)*t)
            z=floor_z(x,y)
            assert through(x,y,'grass') is None,(t,x,y)
            if last is not None:b.trace('path surface',z-last,-.017,.017,(x0,d0,round(t,3)))
            last=z
    v=[]
    group='Royal Fort west / gate posts, wings and ironwork'
    for o in bpy.context.scene.objects:
        if not o.name.startswith(group) or o.type!='MESH':continue
        for vert in o.data.vertices:
            p=o.matrix_world@vert.co
            u,d=GATE.local(p.x,p.y)
            if -2.19<d<.491 and p.z<76.825:v.append(u)
    left,right=max(a for a in v if a<6.78),min(a for a in v if a>=6.78)
    b.trace('gate clear width',right-left,3.18,3.91,(left,right))
    print('Clear opening',left,right,right-left,flush=True)
def ramps(b):
    from north_domain import street
    ramps=[q for q in street()['ramps'] if q[5]=='lodge']
    assert len(ramps)==2
    for x,y,u,v,side,k in ramps:
        for a in (-.6075,-.2025,.2025,.6075):
            for d in (.414,.818):
                X=x+a*u-d*side*v;Y=y+a*v+d*side*u
                z=floor_z(X,Y)
                b.trace('tactile corners supported',b.at('Blister paving / dropped crossings',(X,Y,z))-z,.003,.017,(x,a,d))
            X=x+a*u+.055*side*v;Y=y+a*v-.055*side*u
            z=road_z(X,Y)
            U=x+a*u-.202*side*v;V=y+a*v+.202*side*u
            b.trace('step from road',floor_z(U,V)-z,-.003,.021,(x,a))
def cheeks(b):
    from tank_axis import CANT,CANT_STEPS,CANT_HALF,cant_z
    from tank_stairs import SIDE_LO,SIDE_HI
    group='Tankard / Cantocks Steps'
    a=CANT_STEPS[13]+.008
    f=CANT_STEPS[14]-.009
    # Stay between the saw cuts. Rail posts sit on the tread side
    # of the joint. All three returns are now supported by one bed.
    for A,B,k,W,n in [(a,SIDE_LO-.003,1,2.449,1),(SIDE_HI+.004,f,1,2.689,2),(a,f,-1,2.549,5)]:
        for j in range(n):
            for t in [.22,.46,.716]:
                x=A+(B-A)*(j+t)/n
                for d in [CANT_HALF+.021,CANT_HALF+.142,W-.082]:
                    z=cant_z(x)+.001-.014*(d-CANT_HALF)
                    X,Y=CANT.point(x,d*k)
                    hit=b.at(group,(X,Y,z))
                    b.trace('Cantocks wing',hit-z,-.003,.016,(round(x,4),d*k))
                    # Verify the substrate as well as the slab itself.
                    # Clearances at the upper cheek had been masked by turf.
                    b.trace('Cantocks cheek ground',z-floor_z(X,Y),.0005,.314,(round(x,4),d*k))


    from tank_axis import aisle
    for start,end,d0,pitch,rows,cols in [(SIDE_LO,SIDE_HI,2.072,.657,12,3),(9.39,10.566,4.49,.63,6,1)]:
        for row in range(rows):
            for n in range(cols):
                for q in [.034,.239,.527,.796,.952]:
                    x=start+(n+q)*(end-start)/cols
                    for v in [.044,.246,.528,.749,.951]:
                        d=d0+(row+v)*pitch
                        X,Y=CANT.point(x,d)
                        top=aisle(x,d)
                        b.trace('Cantocks aisle bearing',top-floor_z(X,Y),.006,.139,(round(x,3),round(d,3)))

def markings(b):
    # Direct test on the saved vertices including the white letter
    # footprint. Inspect both yellow cages and the adjacent road type.
    marks={'U Walk / gold hatch':[], 'U Walk / exhausted white':[]}
    for ob in bpy.context.scene.objects:
        if not ob.name.startswith('Markings | Walk') or ob.type!='MESH':continue
        m=ob.data
        xyz=np.empty(len(m.vertices)*3,'f')
        m.vertices.foreach_get('co',xyz)
        a=xyz.reshape(-1,3)
        M=np.array(ob.matrix_world)
        v=a@M[:3,:3].T+M[:3,3]
        mid=np.empty(len(m.polygons),'i');m.polygons.foreach_get('material_index',mid)
        first=np.empty(len(m.polygons),'i');m.polygons.foreach_get('loop_start',first)
        ix=np.empty(len(m.loops),'i');m.loops.foreach_get('vertex_index',ix)
        mx=np.repeat(mid,np.diff(np.r_[first,len(ix)]))
        for i,name in enumerate(m.materials):
            if name.name in marks:marks[name.name].append(v[np.unique(ix[mx==i]),:2])
    yellow,white=[np.vstack(p) for p in marks.values()]
    t=route('Walk')
    for start in [50.769,95.532]:
        x,y,z,u,v,_=t.at(start)
        def scatter(p):
            X,Y=(p-[x,y]).T
            a=X*u+Y*v;d=X*v-Y*u
            return d[(a>-.677)&(a<2.253)]
        w=scatter(white);g=scatter(yellow)
        assert min(len(w),len(g))>2,(start,len(w),len(g))
        b.trace('words to hatch',w.min()-g.max(),.071,.954,(start,len(w),len(g)))

def run(full=True):
    b=Read()
    vehicles(b);trees(b);passage(b);ramps(b);markings(b)
    if full:cheeks(b)
    for tag,v in b.hits.items():
        print('CHECK',tag,len(v),'mm range',round(min(v)*1000,3),round(max(v)*1000,3),flush=True)
    print('University Walk / Lodge',sum(map(len,b.hits.values())),'samples',len(b.errors),'exceptions',flush=True)
    if b.errors:
        for tag in sorted(set(e[0] for e in b.errors)):
            err=[e for e in b.errors if e[0]==tag]
            print('FAIL',tag,len(err),err[:4],flush=True)
        raise AssertionError(b.errors[-3:])
if __name__=='__main__':run()
