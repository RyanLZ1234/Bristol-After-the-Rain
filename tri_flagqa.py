"""Compare the saved solid tops to their substrate. No timing or engine limits."""
import bpy,numpy as np,os,sys,csv
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from pathlib import Path
sys.path.insert(0,os.getcwd())
from park_flags import DEPOT
from paving_stone import level,DOWN
def test(tag,hill=False):
    if hill:
        from hill_paving import FIELDS
        fields=[('University hill paving / '+name,slot) for name,slot in FIELDS]
    else:
        from triangle_paving import LABELS
        fields=[('Triangle paving / '+name,j==0) for j,name in enumerate(LABELS)]
    dest=Path('checks')/(tag+('-campus-paving.csv' if hill else '-triangle-paving.csv'))
    with dest.open('w',encoding='utf-8',newline='') as fp:
        writer=csv.writer(fp)
        writer.writerow(['name','piece','x','y','lowest_mm','highest_mm','hits'])
        for label,slot in fields:
            keys=('asphalt',) if slot else DEPOT
            count=hits=bad=0
            for o in bpy.context.scene.objects:
                if o.type!='MESH' or not o.name.startswith(label):continue
                v=np.empty((len(o.data.vertices),3),'f')
                o.data.vertices.foreach_get('co',v.ravel())
                M=np.array(o.matrix_world)
                v=v@M[:3,:3].T+M[:3,3]
                n=0
                # A weathered course can insert a second rim after a chipped
                # top face. Every piece starts with the reversed base and
                # finishes with its cap, regardless of the rim's vertex count.
                # A clipped cap may also contain a reversed -3,-3 sequence.
                # Only the bearing face has zero fresh-face weights.
                layer=o.data.attributes['Paving / fresh face'].data
                starts=[p.index for p in o.data.polygons if p.vertices[1]-p.vertices[0]==-3 and
                        p.vertices[2]-p.vertices[1]==-3 and all(layer[j].value==0. for j in p.vertices)]
                if not starts or starts[0]!=0:raise AssertionError(starts[:2])
                for stop in starts[1:]+[len(o.data.polygons)]:
                    p=o.data.polygons[stop-1]
                    q=v[list(p.vertices)]
                    centre=q.mean(0);n+=1
                    darts=np.r_[centre[None,:],centre*.27+q*.73]
                    gap=[]
                    for x,y,z in darts:
                        base=level(x,y,z,keys)
                        if base is not None:gap.append((z-base)*1000.)
                    count+=1;hits+=len(gap)
                    if len(gap)<len(darts) or min(gap)<.2 or max(gap)>21.:
                        t,w=centre[:2]
                        bad+=1
                        writer.writerow([label,count,round(t,4),round(w,4),round(min(gap,default=-99.),4),round(max(gap,default=-99.),4),len(gap)])
                if n!=o['Sett count']:raise AssertionError((n,o['Sett count']))
            if count==0:raise AssertionError(label)
            print('HILL' if hill else 'TRIANGLE',label,count,hits,bad,flush=True)
if __name__=='__main__':
    test(sys.argv[-1])
    if any(o.name.startswith('University hill paving / ')for o in bpy.context.scene.objects):
        test(sys.argv[-1],True)
