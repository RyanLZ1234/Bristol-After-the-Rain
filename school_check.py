"""Post-save contact checks, University Road and the Museum Lecture Theatre.

Run in the saved Blender file, using the terrain actually stored in the file.
All positions use the local metre axes and UK AOD. A signal here calls for
inspection of actual geometry. It does not certify dimensions in the field.
"""
import os,sys
sys.path.insert(0,os.getcwd())
from functools import lru_cache
from math import pi,sin,cos
import numpy as np
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import school_axis as ax
from north_course import route
from walk_check import Read
from school_apron import PLATES

GE='Geography · South Block / '
E=GE+'entrance and cant'
W=GE+'street gable and area'
L='Museum Lecture Theatre / '
FULL=bpy.data.objects.get('Concrete   •   National Grid') is not None
PAVE=('Concrete   •   National Grid','Paving   •   National Grid') if FULL else ('concrete','paving')
ROAD='Asphalt   •   National Grid' if FULL else 'asphalt'
c=route('University Road')
@lru_cache(None)
def trees(prefix):
    dg=bpy.context.evaluated_depsgraph_get()
    obs=[]
    for o in bpy.context.scene.objects:
        if o.type!='MESH' or not o.name.startswith(prefix):continue
        mat=o.matrix_world
        obs.append((mat.inverted(),BVHTree.FromObject(o,dg),o))
    if not obs:raise KeyError(prefix)
    return obs
def cast(prefix,p,d=(0,0,1),limit=15.,info=False):
    nearest=99.
    detail=None
    for inv,tree,o in trees(prefix):
        a=inv@Vector(p);u=inv.to_3x3()@Vector(d)
        hit,n,f,dist0=tree.ray_cast(a,u.normalized(),limit*u.length)
        if hit is not None:
            dist=(o.matrix_world@hit-Vector(p)).length
            if dist<nearest:
                nearest=dist
                if info:detail=(o.name,o.data.materials[o.data.polygons[f].material_index].name)
    return (nearest,detail) if info else nearest
def top(pre,x,y,safe=79.,depth=32.):return safe-cast(pre,(x,y,safe),(0,0,-1),depth)
def base(x,y,road=False):
    return top(ROAD if road else PAVE,x,y,65.,17.)
def pt(s,d):return c.world((s,d))[:2]
def compact(*args):return tuple(round(float(i),4) for i in args)
def entrance(b):
    # Entrance landing, four nosings then the pavement. Distinguish
    # stone surfaces from the narrow mortar between neighbouring blocks.
    for u in np.linspace(-1.439,1.451,32):
        s=-7.114+u
        for j in range(4):
            z=58.767-.151-.152*j-.0015
            for k in (.058,.138,.229,.287):
                d=3.871-1.017-.3025*j-k
                a=compact(s,d)
                x,y=ax.world(s,d)
                h=top(E,x,y,z+.061,.161)
                b.trace('main step top and bed',h-z,-.063,.00013,a)
                b.trace('main step exposure',z-base(x,y),.117,.775,a)
        g=base(*ax.world(s,1.584))
        b.trace('lowest porch rise',58.1585-g,.135,.183,s)
    for s in np.linspace(-8.188,-6.091,13):
        for d in (2.928,3.107,3.292):
            x,y=ax.world(s,d)
            h=top(E,x,y,58.802,.12)
            b.trace('porch landing',h-58.7665,-.00012,.00012,compact(s,d))
            b.trace('porch clear',cast(E,(x,y,h+.014),limit=4.8),2.101,5.,compact(s,d))

def well(b):
    for s0,s1 in [(1.101,4.302),(5.602,9.109)]:
        for s in np.arange(s0+.04,s1-.03,.039):
            d=ax.parapet(s)
            # Coping is sampled ahead of the ironwork, within the stone.
            x,y=ax.world(s,d-.105)
            v=top(W,x,y,ax.coping(s)+.038,.19)
            a=compact(s,d)
            b.trace('coping surface',v-ax.coping(s),-.074,.0001,a)
            b.trace('kerb over footway',ax.coping(s)-base(*ax.world(s,d-.208)),.099,.23,a)
            # Ensure the cut is clear behind the street face.
            if s<s0+.205 or s>s1-.205 or 5.5<s<6.661:continue
            for k in [.196,.291,.349]:
                if d+k>-.817:continue
                x,y=ax.world(s,d+k)
                h=top(W,x,y,ax.FLOOR+.065,.17)
                b.trace('well flag top and bed',h-ax.FLOOR,-.0283,.0123,a)
                b.trace('well below stone',ax.FLOOR-base(x,y),.044,.101,a)
    # The gate opens on a level pad, then the route turns and descends
    # parallel to the facade. Include the side closest to the door leaves.
    for s in np.arange(4.474,5.449,.041):
        for d in (-1.909,-1.751,-1.508,-1.362,-1.219,-.953,-.857):
            x,y=ax.world(s,d)
            h=top(W,x,y,56.977,.16)
            b.trace('iron gate pad',h-56.941,-.0001,.0001,compact(s,d))
            b.trace('gate pad exposed',h-base(x,y),.002,1.035,compact(s,d))
        b.trace('pad and street',56.941-base(*ax.world(s,-1.959)),.002,.047,s)
    for j in range(4):
        for u in (.058,.101,.167,.212):
            s=5.601+.236*j+u
            z=56.941-.181*(j+1)
            for d in np.arange(-1.692,-.856,.077):
                x,y=ax.world(s,d)
                h=top(W,x,y,z+.037,.093)
                b.trace('area treads',h-z,-.00009,.00009,compact(s,d))
                b.trace('area step exposure',h-base(x,y),.18,.836,compact(s,d))
    for s0 in (7.175,8.396):
        for u in np.linspace(-.446,.447,15):
            s=s0+u
            h=top(W,*ax.world(s,-.947),56.21,.11)
            b.trace('service door sill',h-ax.FLOOR,.0944,.0946,s)
            for d in (-1.17,-1.357,-1.583):
                k=top(W,*ax.world(s,d),56.08,.086)
                b.trace('red door apron',k-ax.FLOOR,-.0282,.00015,compact(s,d))
def utilities(b):
    g='South Block / inspection plates'
    for s,d,w,t,kind in PLATES:
        for u in np.linspace(-w/2+.007,w/2-.007,27):
            for k in np.linspace(-t/2+.007,t/2-.007,17):
                x,y=pt(s+u,d+k)
                z=base(x,y,kind!='zinc')
                h=top(g,x,y,z+.029,.05)
                b.trace('lid '+kind,h-z,.003,.016,compact(s+u,d+k))
    paint='Markings | University Road'
    for s in np.arange(85.618,86.913,.023):
        for u in (-.02,0.,.02):
            for d in (3.565+u,3.712+u):
                x,y=pt(s,d)
                h=top(paint,x,y,65.,14.)-base(x,y,True)
                if d>3.65 and 85.935<s<86.557:
                    b.trace('clear gully rim',int(h>-.01),0,0,compact(s,d))
                elif d<3.65 or s<85.89 or s>86.62:
                    b.trace('yellow continuity',h,.00155,.00171,compact(s,d))
    for lab,road in [('bitumen repairs',True),('footway seams',False)]:
        for _,_,o in trees('South Block / '+lab):
            mat=o.matrix_world
            for k in range(0,len(o.data.polygons),2):
                p=mat@o.data.polygons[k].center
                h=base(p.x,p.y,road)
                b.trace('support '+lab,p.z-h,.00038,.00145,compact(p.x,p.y))

def passage(b):
    pre=L+'01'
    for u in np.arange(1.284,2.921,.067):
        for d in (-.767,-.58,-.432,-.289,-.159,-.054):
            x,y=ax.museum(u,d)
            h=top(pre,x,y,56.458,.46)
            b.trace('gate ramp',h-base(x,y),-.001,.235,compact(u,d))
    # One leaf is closed. Follow the open half all the way under the arch.
    for u in np.linspace(2.205,2.601,9):
        for d in np.arange(.01,2.297,.063):
            x,y=ax.museum(u,d)
            h=top(pre,x,y,56.433,.124)
            b.trace('covered passage floor',h-56.373,-.007,.032,compact(u,d))
            b.trace('covered passage clearance',cast(pre,(x,y,h+.014),limit=5.),2.067,4.754,compact(u,d))
    for i,(s,z) in enumerate(((29.803,53.993),(32.481,53.771),(35.153,53.573))):
        for u in np.linspace(s-.683,s+.683,11):
            x,y=ax.museum(u,-.196)
            b.trace('street lip '+str(i),z-base(x,y),.007,.233,u)
            x,y=ax.museum(u,-.132)
            b.trace('arcade floor '+str(i),top(L+'08',x,y,z+.039,.129)-z,-.00013,.00013,u)
            if i==1:
                for d in np.arange(-.119,1.26,.129):
                    x,y=ax.museum(u,d)
                    b.trace('entrance clear',cast(L+'08',(x,y,z+.017),limit=4.521),2.041,4.51,compact(u,d))
                    b.trace('entrance above apron',z-base(x,y),.003,.754,compact(u,d))
    for u in np.linspace(25.235,27.008,26):
        x,y=ax.museum(u,-.422)
        b.trace('pointed doorway rise',54.299-base(x,y),.013,.218,u)
        for v in (-.379,-.214,-.081):
            x,y=ax.museum(u,v)
            h=top(L+'07',x,y,54.333,.056)
            b.trace('pointed doorway bearing',h-54.299,-.00012,.00012,compact(u,v))
    # Sample the actual public pavement along the hill. A projection from
    # the old gable at the uphill return used to cross it above eye level.
    for s in np.arange(46.58,111.727,.115):
        edge=c.at(s)[5]
        for offset in [.239,.439,.673,.813]:
            x,y=pt(s,edge+offset)
            z=base(x,y)
            b.trace('continuous public surface',z-c.at(s)[2],-.23,.341,compact(s,offset))
            h=cast((L,GE,'414723534'),(x,y,z+.026),limit=12.031)
            b.trace('public headroom',h,2.11,99.,compact(s,offset))
            if 56.<s<66.5:b.trace('gable return clearance',h,10.,99.,compact(s,offset))
def roof(b):
    for name,pre,f,a,A,d,D,z,hi in [
       ('gate',L+'01',ax.museum,.189,3.94,.192,2.736,61.,2.),
       ('stage',L+'04',ax.museum,.438,4.061,3.31,18.91,60.26,5.),
       ('hall',L,ax.museum,4.559,23.953,3.535,11.196,63.793,7.),
       ('back',L,ax.museum,7.59,22.681,11.181,13.161,63.736,5.),
       ('gable',L+'07',ax.museum,24.121,28.119,.104,3.85,64.101,4.5),
       ('arcade',L+'08',ax.museum,28.244,38.756,.386,2.637,58.202,2.7),
       ('school',('414723534',GE),ax.world,.174,9.62,.331,15.11,68.26,8.6),
       ('porch',('414723534',GE),ax.world,-16.447,-5.438,4.183,11.112,68.221,7.)]:
        for u in np.arange(a,A,.193):
            for v in np.arange(d,D,.209):
                h=top(pre,*f(u,v))
                b.trace('roof '+name,h-z,-.00016,hi,compact(u,v))
    for u in np.linspace(-.5,.596,31):
        for d in np.linspace(-.048,.749,28):
            h=top(('414723534',GE),*ax.world(u,d))
            b.trace('roof skew valley',h-68.26,-.00016,8.6,compact(u,d))
    # Check all 24 lantern facets away from the radial bars.
    for j in range(24):
        t=2*pi*(j+.5)/24.
        for r in [.563,.991,1.634,2.081]:
            x,y=ax.museum(13.707+cos(t)*r,8.221+sin(t)*r)
            h=top(L+'06',x,y)
            b.trace('lantern facets',h-(69.246-.553*r/cos(pi/24)),-.00015,.00015,(j,r))
def run():
    b=Read()
    for step in (entrance,well,utilities,passage,roof):step(b)
    for tag,v in b.hits.items():
        m=[t for t in v if abs(t)<90]
        if not m:
            print('SCHOOL',tag,len(v),'clear to ray limit',flush=True)
            continue
        print('SCHOOL',tag,len(v),'mm',round(min(m)*1000,3) if m else None,
              round(max(m)*1000,3) if m else None,flush=True)
    print('University Road',sum(map(len,b.hits.values())),'samples',len(b.errors),'exceptions','full' if FULL else 'pilot',flush=True)
    if b.errors:
        for tag in sorted(set(e[0] for e in b.errors)):
            err=[e for e in b.errors if e[0]==tag]
            print('FAIL',tag,len(err),err[:2],err[-1:],flush=True)
        raise AssertionError(b.errors[-2:])
if __name__=='__main__':run()
