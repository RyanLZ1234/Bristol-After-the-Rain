"""Post-save checks for University Walk. Run in the Blender file made by
build_model.py. Coordinates in the facade frame use outward-positive d.
These are geometry checks only. Visual comparison remains independent.
"""
import os,sys
sys.path.insert(0,os.getcwd())
import bpy
from tyndall_check import probe
from mathutils import Vector
from north_street import road_z,floor_z
from north_course import route
from walk_axis import *
from math import ceil

class Read:
    def __init__(self):
        self.deps=bpy.context.evaluated_depsgraph_get()
        self.probes={}
        self.hits={}
        self.errors=[]
    def at(self,name,p):
        if name not in self.probes:
            self.probes[name]=[probe(o,self.deps)for o in bpy.context.scene.objects if o.type=='MESH' and o.name.startswith(name)]
            if not self.probes[name]:raise KeyError(name)
        return max(reach(p) for reach in self.probes[name])
    def grade(self,tag,axis,a,d,z,lo=-.0004,hi=.0005,ground=True):
        x,y=axis.point(a,d)
        hit=self.at('Queen’s Building / '+tag,(x,y,z))
        dz=hit-z
        floor=floor_z(x,y)-z
        self.hits.setdefault(tag,[]).append(dz)
        if dz<lo or dz>hi or (ground and floor>.0003):
            self.errors.append((tag[:10],round(a,4),round(d,4),round(z,4),round(dz,5),round(floor,5)))
        return dz
    def trace(self,tag,delta,lo,hi,p):
        self.hits.setdefault(tag,[]).append(delta)
        if not lo<=delta<=hi:self.errors.append((tag,p,round(delta,5)))
    def report(self):
        for tag,dz in self.hits.items():
            print('WALK',tag,len(dz),'min/max mm',round(min(dz)*1000,2),round(max(dz)*1000,2),flush=True)
        print('University Walk',sum(map(len,self.hits.values())),'probes',len(self.errors),'exceptions',self.errors[:11],flush=True)
        if self.errors:raise AssertionError(self.errors[-4:])

def access(b):
    for j in range(3):
        for a in (-1.349,-.933,-.249,.088,.749,1.549,2.017):
            for f in (.376,.257,.138,.093,.053):
                b.grade('chamfered steps',HALL,a,1.334+j*.428-f,DOOR-j*.134,hi=.0072)
        for a in (2.185,2.433,2.913,3.151,3.631,3.773):
            for f in (.251,.174,.093,.033):
                b.grade('recessed stair',RIGHT,a,2.221+j*.322-f,WEST_DOOR-j*.410/3,hi=.0072)
    for j in range(11):
        for f in (.048,.282,.455,.713):
            b.grade('chamfered steps',HALL,-1.416+.391*j,2.513+f,PAD+.019,hi=.0052)
    turn=TURN
    for d in (.261,.598,.922,1.159,1.521,1.867,2.145,2.434):
        for j in range(80):
            a=-6.48+4.902*(j+.5)/80.
            z=turn+(j+.5)/80.*(DOOR-turn) if d<1.332 else lower(a)
            if d>1.332 and a<RAMP_END and abs((a+6.48)*6/(RAMP_END+6.48)-round((a+6.48)*6/(RAMP_END+6.48)))<.004:continue
            b.grade('chamfered steps',HALL,a,d,z)
        for a in [-7.643,-7.016,-6.59]:b.grade('chamfered steps',HALL,a,d,turn)
    # Sample above the full exit, including the outer rail and its two feet.
    from mathutils.bvhtree import BVHTree
    obs=[o for o in bpy.context.scene.objects if o.type=='MESH' and o.name.startswith('Queen’s Building / chamfered steps')]
    for obj in obs:
        tree=BVHTree.FromObject(obj,b.deps)
        inv=obj.matrix_world.inverted()
        for i in range(33):
            a=-2.933+i*.041
            for j in range(17):
                d=1.46+j*.091
                x,y=HALL.point(a,d)
                p=inv@Vector((x,y,EXIT+.029))
                hit=tree.ray_cast(p,(0.,0.,1.),1.982)[0]
                b.trace('ramp exit overhead',0. if hit is None else 1.,0.,0.,(a,d))
    for a in (.173,.423,.702,1.097,1.344,1.727):
        for j in range(60):
            d=1.672+2.65*(j+.5)/60.
            z=EAST_DOOR-.046*(d-1.672)
            z+=max(0.,(d-3.262)/1.06)*(floor_z(*LEFT.point(a,4.352))+.0078-EAST_DOOR+.046*2.65)
            b.grade('slope to east',LEFT,a,d,z,-.0035,.0035)
        x,y=LEFT.point(a,4.359)
        z=floor_z(x,y)
        tread=b.at('Queen’s Building / slope to east',(*LEFT.point(a,4.313),z))
        slab=b.at('University hill paving / Engineering',(x,y,z))
        b.trace('east lip on installed flags',tread-slab,-.0034,.0069,a)
    for a in [-1.,.111,.895,1.627,2.279]:
        b.trace('lowest rise, door',DOOR-.268-floor_z(*HALL.point(a,2.285)),.111,.143,a)
    for a in [2.231,2.674,3.173,3.6]:
        b.trace('lowest rise, west',WEST_DOOR-2*.410/3-floor_z(*RIGHT.point(a,2.923)),.119,.146,a)
def rails(b):
    for lo,hi in SPANS:
        n=max(3,round((hi-lo)/1.082))
        for j in range(n):
            a=lo+(hi-lo)*(j+.5)/n
            for d in (.321,.73,1.017):
                b.grade('basement walks',HALL,a,d,68.375)
            outside=floor_z(*HALL.point(a,2.155))
            # Measure the outer shoulder beside the vertical pickets.
            b.grade('basement walks',HALL,a,1.955,outside+.139,-.041,.041)
def lines(b):
    walk=route('Walk')
    for j in range(160):
        s=152.739+j*.178
        for off in [.172,.33]:
            x,y=walk.world((s,2.85-setback(s)-off))[:2]
            z=road_z(x,y)
            if z is None:raise AssertionError(('asphalt',s,off))
            hit=b.at('Markings | Walk',(x,y,z))
            b.trace('double yellow return',hit-z,.0001,.012,(s,off))
def bicycle_line(b):
    values=[]
    for o in bpy.context.scene.objects:
        if o.type!='MESH' or not o.name.startswith('University Walk / west well cycle line'):continue
        M=o.matrix_world
        for v in o.data.vertices:
            p=M@v.co
            a,d=HALL.local(p.x,p.y)
            values.append((a,d,p.x,p.y,p.z))
    if not values:raise AssertionError('west cycle stands missing')
    pts=[v[1] for v in values]
    # The entire assembly, including handlebars, beyond the copings.
    b.trace('nearest bike to coping',min(pts)-2.035,.006,.395,'near')
    # Probe the outermost point every 10 cm. The nearest lamp has
    # distinct stationing, so exclude its footprint from the last strip.
    outer={}
    for a,d,*other in values:
        k=round(a*10)
        outer[k]=max(outer.get(k,0),d)
    for k,v in sorted(outer.items()):
        a=k/10;limit=v
        while not road_z(*HALL.point(a,limit)) and limit<6.2:limit+=.0125
        if limit>=6.2:raise AssertionError((a,v,limit))
        if abs(a-20.857)<.148:limit=min(4.59,limit)
        b.trace('outer pavement beside stands',limit-v-.165,1.093,3.25,a)
    # Read both tyre contacts from the actual saved triangles.
    for a,d,angle in ((16.063,2.473,-.229),(17.956,2.509,-.264),(19.91,2.572,-.381)):
        for sign in (-1,1):
            u=a+sign*.521*cos(angle);v=d-sign*.521*sin(angle)
            z,x,y=min((Z,X,Y) for t,w,X,Y,Z in values if abs(t-u)<.084 and abs(w-v)<.079)
            h=floor_z(x,y)
            flag=b.at('University hill paving / Engineering',(x,y,h))
            b.trace('tyre on flag',z-max(flag,h),-.007,.01,(a,sign))
def run():
    b=Read()
    access(b)
    rails(b)
    lines(b)
    bicycle_line(b)
    b.report()
if __name__=='__main__':run()
