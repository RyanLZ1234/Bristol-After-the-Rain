"""Local contact and silhouette tests in saved meshes, T03.
The planting test examines actual horizontal sections through the disputed
air gap. The pot's bottom and its branches have separate checks.
"""
import sys,os
sys.path.insert(0,os.getcwd())
import math
import numpy as np
from mathutils import Vector
from brown_axis import xy,C,S
from brown_terrace import CP,FP,LIP,POD,PRE
from school_check import Read,compact,cast,top,trees,FULL
POTS=PRE+'14'
EL=PRE+'11'
SIDE=PRE+'12'
LOGGIA=PRE+'08'
def terrace(b):
    mat=[]
    from mathutils.bvhtree import BVHTree
    points=[];faces=[]
    for _,_,o in trees(POTS):
        m={i for i,v in enumerate(o.data.materials) if 'Library / olive tree' in v.name}
        if not m:continue
        off=len(points)
        points.extend(o.matrix_world@v.co for v in o.data.vertices)
        faces.extend([off+j for j in f.vertices] for f in o.data.polygons if f.material_index in m)
    bark=BVHTree.FromPolygons(points,faces)
    for sign in [-1.,1.]:
        for dx,y,h,layer,w in [(1.137,-2.981,LIP,EL,1.094),(1.914,-2.822,LIP,EL,.906),
                            (5.064,-3.429,LIP,SIDE,1.105),(9.128,-3.49,LIP,SIDE,1.136),
                            (-FP*sign+1.161,2.292,POD,LOGGIA,1.032)]:
            x=CP+sign*dx
            seats=[]
            for phi in np.linspace(0,2*math.pi,25,endpoint=False):
                p=xy(x+.164*w*math.cos(phi),y+.164*w*math.sin(phi))
                ground=top(layer,*p,h+.005,.021)
                vessel=cast(POTS,(*p,h-.035),limit=.05)-.035
                gap=vessel+h-ground
                seats.append(gap)
                b.trace('pot to floor',gap,-.003,.011,compact(x,y,phi))
            b.trace('pot bearing',min(seats),-.003,.001,compact(x,y))
        x=CP+sign*1.914
        y=-2.822
        soil=LIP+.456*.906*.987+.0055
        # Start the section just outside the stem. A root continuing through
        # this region can be seen in cross section from both sides.
        for d in np.linspace(.008,.134,43):
            for side in [-1,1]:
                p=xy(x+side*.148,y)
                hit,n,idx,dist=bark.ray_cast((*p,soil+d),(-C*side,-S*side,0.),.295)
                if hit is None:dist=99.
                b.trace('shrub section',dist,.001,.295,compact(x,y,d,side))
    print('Bark triangles and faces tested',len(faces))
    # Passage through the first bay. Include troughs, low gates, bushes and
    # both splayed plinths in the same object query.
    for x in np.linspace(CP-FP-.535,CP-FP+.535,21):
        for y in np.arange(-.681,2.791,.031):
            p=xy(x,y)
            z=cast(PRE,(*p,POD+.081),limit=2.16)
            b.trace('door width',z,2.2,100.,compact(x,y))
def return_stone(b):
    # A shallow facing stone used to hide the carved capital from the
    # sloping street, most visibly at collar height. Test the group that
    # is actually nearest, not only the sculpted stone in isolation.
    for v in np.linspace(.226,.504,27):
        for h in (54.98,55.188,55.278,55.326,55.509):
            p=(*xy(-1.,v),h)
            d=cast(PRE+'06',p,(C,S,0.),1.33)
            q=cast(PRE,p,(C,S,0.),1.33)
            b.trace('exposed corner shaft',d-1.,-.258,.219,compact(v,h))
            b.trace('return over shaft',d-q,-.0001,.0001,compact(v,h))
    for x in (CP,CP+FP):
        for t in (-1,1):
            # A shoe bears on a stone or its joint. Measure each against
            # the retained surface apart from the vertical bars.
            u=x+1.461*t-(.228 if t>0 and x>CP else .0)
            h=top(LOGGIA,*xy(u-t*.04,2.533),POD+.41,.445)
            b.trace('grille pads',h-POD,.0209,.0211,compact(u))
def run():
    b=Read()
    terrace(b)
    return_stone(b)
    for k,a in b.hits.items():print('T03',k,len(a),min(a),max(a))
    print('T03 details',sum(map(len,b.hits.values())),'samples',len(b.errors),'exceptions','full' if FULL else 'pilot')
    if b.errors:
        for k in sorted(set(e[0]for e in b.errors)):
            err=[e for e in b.errors if e[0]==k]
            print('FAIL',k,len(err),err[:2],err[-1])
        raise AssertionError(b.errors[-1])
if __name__=='__main__':run()
