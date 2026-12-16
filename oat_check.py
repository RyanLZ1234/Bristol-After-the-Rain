"""Reopen a saved file in Blender and test the campus masonry, paths,
entrance throats, tyre patches and roof bearings. No render dependencies.
These checks validate geometry, not architectural survey accuracy.
"""
import os,sys
sys.path.insert(0,os.getcwd())
from math import sin,cos,pi,hypot
import numpy as np
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from north_street import through,floor_z,road_z
from walk_check import Read
from oat_axis import *
from oat_boundary import GATE43,mainwall,fields
from oat_court import here
from tank_check import geometry
from functools import lru_cache

@lru_cache(None)
def trees(prefix):
    result=[]
    for o in bpy.context.scene.objects:
        if o.type!='MESH' or not o.name.startswith(prefix):continue
        result.append((o.matrix_world.inverted(),BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get()),o))
    if not result:raise KeyError(prefix)
    return result
def ray(prefix,p,d=(0.,0.,1.),maxd=12.):
    hit=[]
    for inv,tree,o in trees(prefix):
        pt0=inv@Vector(p)
        u=inv.to_3x3()@Vector(d)
        q,n,f,r=tree.ray_cast(pt0,u.normalized(),maxd*u.length)
        if q is not None:hit.append(((o.matrix_world@q-Vector(p)).length,o.name))
    return min(hit)[0] if hit else 99.
def walk(b):
    group='1 University Walk / descending stair'
    # Test at both arrises and inboard, avoiding joints.
    for i in range(5):
        h=70.274-.155*i
        for s in np.arange(36.337,38.28,.113):
            for off in (.033,.12,.219,.287):
                d=-1.957+i*.315-off
                x,y=pt(s,d)
                v=b.at(group,(x,y,h))
                b.trace('steps crest',v-h,-.00015,.00015,(i,s,off))
                b.trace('slab covers slope',v-floor_z(x,y),.001,.269,(i,s,off))
    for s in [36.771,37.223,37.659]:
        k=-2.348
        b.trace('upper landing',70.274-here(s,k),.0,.026,s)
        for d in (-.269,-.432,-.608):
            v=b.at(group,(*pt(s,d),69.499))
            b.trace('last step',69.654-v,.152,.159,(s,d))
            b.trace('lower platform',v-here(s,d),.004,.073,(s,d))
    # Check both sides of the path, including the open leaf.
    for s in [36.927,37.076,37.223,37.361,37.512]:
        for d in np.linspace(-5.485,-2.349,64):
            x,y=pt(s,d)
            z=floor_z(x,y)
            b.trace('top walk level',z-70.298,-.051,.053,(s,d))
            h=ray('1 University Walk · arch',(x,y,z+.009),maxd=2.671)
            b.trace('arch headroom',h,2.089,99.,(s,d))
    b.trace('arch crown',ray('1 University Walk · arch',(*pt(DOOR,-4.111),here(DOOR,-4.111))),2.323,2.436,'apex')
    for s in [37.292,37.231,37.173]:
        for d in (2.363,2.572,2.885,3.218,3.72):
            b.trace('rear door step',69.596-here(s,d),.083,.159,(s,d))
    for d in [11.873,12.321,12.901,13.779]:
        for s in [-7.703,-7.637,-7.608]:
            x,y=pt(s,d)
            b.trace('tower sill',b.at('43 Woodland · stair tower',(x,y,70.293))-70.293,-.00031,.00031,(s,d))
            b.trace('step to tower',70.293-floor_z(x,y),.121,.198,(s,d))
    for s in [44.511,44.752,45.122]:
        b.trace('washroom',70.288-here(s,-4.445),.0,.056,s)
    for s in (17.023,17.292,17.558):
        b.trace('planked door',b.at('43 Woodland · low kitchen',(*pt(s,-4.065),70.558))-here(s,-4.17),.021,.115,s)

def gate(b):
    obs='43 Woodland Road / driveway'
    e=GATE43
    C=e.w/2.
    for d in np.arange(-1.35,3.642,.157):
        x,y=e.point(C,-d)
        z=road_z(x,y)
        for t in (.128,.424,.983,1.66):
            for side in (-1,1):
                L=ray(obs,(x,y,z+t),(e.u*side,e.v*side,0),2.876)
                b.trace('clear half drive',L,1.801,99.,(d,t,side))
        for p in np.arange(-1.508,1.51,.188):
            X,Y=e.point(C+p,-d)
            h=road_z(X,Y)
            if h is None:
                b.errors.append(('drive edge',d,p))
                continue
            b.trace('drive crossfall',abs(z-h),0.,.169,(d,p))
    for d in (.264,.489,.89,1.78,2.12):
        x,y=e.point(C,-d)
        z=road_z(x,y)
        # Aim at each horizontal rail centre. The two hinge plates stand
        # at different AODs and a single through-ray can go between pickets.
        gaps=[ray(obs,(x,y,floor_z(*e.point(u,.537))+.423),
                  (e.u*t,e.v*t,0),3.01) for t,u in ((-1,0.),(1,e.w))]
        b.trace('gate measured across',sum(gaps),3.682,4.47,d)
    for i,E in enumerate(mainwall()):
        z,Z,s=fields(E)
        for k in np.linspace(.046,.954,21):
            pos=E.w*k
            f=[floor_z(*E.point(pos,x))for x in [.327,.651,1.264,1.841,-.281]]
            b.trace('wall above bank',Z+.139-f[-1],.089,2.417,(i,k))
            b.trace('wall support',f[0]-z,.076,1.342,(i,k))
            if -32.5<s<53.217:
                b.trace('pavement fall per metre',max(abs((p-q)/(t-u))for p,q,t,u in zip(
                    f[:3],f[1:4],[.327,.651,1.264],[.651,1.264,1.841])),0.,.139,(i,k))
            if 1.e-3<k<.999:
                x,y=E.point(pos,.122)  # clear of the iron bottom rail
                h=b.at('43 Woodland Road / stepped brick',(x,y,Z+.144))
                b.trace('stepped cap',h-Z,.122,.16,(i,k))

def cars(b):
    from oat_parking import slots43
    from vehicles import wheel_layout
    footprints=[]
    for s,d,a,index in slots43:
        yaw=course()[-1]+a
        x,y=pt(s,d)
        V=geometry('Motor traffic  '+str(index))
        u,v=local(*V[:,:2].T)
        footprints.append((u.min(),u.max(),v.min(),v.max()))
        rear,fore,radius,tyre=wheel_layout('car',index)
        track=radius-.046-.295*tyre
        for k in (rear,fore):
            for sign in (-1,1):
                err=V[:,:2]-np.array([x+k*cos(yaw)-sign*track*sin(yaw),
                                      y+k*sin(yaw)+sign*track*cos(yaw)])
                focus=V[(err**2).sum(axis=1)<.166**2]
                _,X,Y,Z=min((p[2],*p)for p in focus)
                b.trace('parking tyre contact',Z-road_z(X,Y),-.011,.011,(index,k,sign))
    for i,(a,b0,c,d) in enumerate(footprints):
        for j,(A,B,C,D) in enumerate(footprints[:i]):
            b.trace('separate car bodies',max(a-B,A-b0,c-D,C-d),.225,17.,(i,j))
        if i<2:b.trace('bay to chapel',-17.972-b0,.256,2.124,i)
def crowns(b):
    import oat_plant
    stations={}
    for o in bpy.context.scene.objects:
        if 'Oatley stem' in o:
            p=tuple(round(k,3)for k in o['Oatley stem'])
            stations.setdefault(p,[]).append(o)
    assert len(stations)==len(oat_plant.crowns())
    for x,y,h,_,_ in oat_plant.crowns():
        key=(round(x,3),round(y,3))
        parts=stations[key]
        assert sorted(o['Branch index'] for o in parts)==list(range(len(parts)))
        base=floor_z(x,y)
        hi=max((o.matrix_world@Vector(v)).z for o in parts for v in o.bound_box)
        b.trace('tree envelope',hi-base+.047-h,-.0004,.0004,key)
        b.trace('tree clear of asphalt',float(road_z(x,y) is not None),0.,0.,key)
def coverings(b):
    # Check both eaves as well as the ridges. The step is independent
    # of the 193 mm clay tile width. In H the chapel parapet returned
    # 28 clear sky rays behind the tower.
    for name,sa,sb,da,db,H in [
        ('chapel',-17.11,.8,.179,9.411,78.61),('tower',-6.66,0.,9.55,16.23,82.94),
        ('hall',-.22,29.96,13.1,19.99,79.55),('court',7.19,13.81,9.28,13.1,79.83),
        ('east',18.718,29.427,-3.84,13.081,79.295),('service',9.412,16.02,-3.59,9.113,72.59),
        ('turn',30.092,32.79,10.334,18.417,79.392),('rear',33.07,40.599,9.078,18.832,76.43),
        ('house',38.21,48.669,1.294,18.117,76.43),('annex',38.701,48.233,-4.08,1.01,75.366)]:
        for s in np.arange(sa,sb,.217):
            for d in np.r_[np.arange(da,db,.211),db,9.301 if name=='chapel' else (da+db)*.5]:
                x,y=pt(s,d)
                h=95.-min(ray(p,(x,y,95.),(0,0,-1.),24.)for p in ('43 Woodland ·','1 University Walk ·'))
                b.trace('cover '+name,h-H,-.0002,10.,(s,d))
def run():
    b=Read()
    walk(b);gate(b);cars(b);crowns(b);coverings(b)
    for tag,v in b.hits.items():
        m=[t for t in v if abs(t)<90]
        print('43 CHECK',tag,len(v),'mm range',round(min(m)*1000,3)if m else None,
              round(max(m)*1000,3)if m else None,flush=True)
    print('Baptist College and No 1',sum(map(len,b.hits.values())),'samples',len(b.errors),'exceptions',flush=True)
    if b.errors:
        for tag in sorted(set(e[0]for e in b.errors)):
            err=[e for e in b.errors if e[0]==tag]
            print('FAIL',tag,len(err),err[:3],flush=True)
        raise AssertionError(b.errors[-3:])
if __name__=='__main__':run()
