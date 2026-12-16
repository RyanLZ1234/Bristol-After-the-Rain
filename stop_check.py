"""Re-open T40. Check the modelled support points and shoe soles against
the visible walking surfaces. Measurements are in metres in project space.
Run Blender -b <city.blend> -P stop_check.py -- --strict
"""
import bpy,sys
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from collections import Counter

def check(sc,strict=False):
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get()
    beds=[]
    for o in sc.objects:
        if o.type!='MESH':continue
        if not (o.name.endswith('National Grid') or o.name.startswith(('Pavers •','Crossing • tactile'))):continue
        if o.name.startswith(('Asphalt','Underpass','Grass','Water')):continue
        tr=o.matrix_world
        corners=np.array([tr@Vector(v) for v in o.bound_box])
        beds.append((corners.min(0),corners.max(0),o.name,tr.inverted(),BVHTree.FromObject(o,dg)))
    down=Vector((0,0,-1))
    def face(p):
        x,y,z=p
        base=Vector((x,y,z+.17))
        hits=[]
        for a,b,name,tr,tree in beds:
            if not (a[0]<=x<=b[0] and a[1]<=y<=b[1] and a[2]<=z+.17 and b[2]>=z-.21):continue
            q,n,i,d=tree.ray_cast(tr@base,down,.38)
            if q is not None:hits.append((.17-d,name))
        if not hits:raise ValueError(('No surface',x,y,z))
        rise,name=max(hits)
        return -rise*1000,name
    errors=[]
    for key,n in [('Stop P1',13),('Stop P2',8),('Pizzarova',48)]:
        values=[face(sc[k]) for k in sc.keys() if k.startswith('Survey / '+key+' foot ')]
        low=min(v for v,_ in values);high=max(v for v,_ in values)
        print(key,len(values),'ground offset, mm',round(low,2),round(high,2),dict(Counter(s for _,s in values)))
        if len(values)!=n or low< -5 or high>4:errors.append(key)
    people=Counter()
    for ob in sc.objects:
        if ob.type!='MESH' or not ob.name.startswith(('Seated  /','Waiting  /','Dining  /')):continue
        key=ob.name.split()[0];people[key]+=1
        verts=ob.data.vertices
        feet=[]
        for f in ob.data.polygons:
            if len(f.vertices)!=10 or f.normal.z>-.87:continue
            if ob.data.materials[f.material_index].get('surface_family')!='rubber':continue
            src=np.array([ob.matrix_world@verts[k].co for k in f.vertices])
            # Exclude the circular underside of a boot cuff. Sole rings
            # have a 2.54:1 aspect ratio even under arbitrary yaw.
            u,v,w=np.linalg.svd(src-src.mean(0),compute_uv=False)
            if u<2*v:continue
            d=np.array([face(p)[0] for p in src])
            feet.append([float(d.min()),float(d.mean()),float(d.max())])
        # The three waiting figures are stationary. They are evaluated on
        # both feet, as are seated passengers and the two dining guests.
        print(ob.name,'sole offsets min/mean/max, mm',np.round(feet,2).tolist())
        if len(feet)!=2 or any(a< -12 or a>6 or c>15 for a,b,c in feet):errors.append(ob.name)
    print('People',dict(people),'flagged',errors)
    if strict and (errors or people!={'Seated':6,'Waiting':3,'Dining':2}):
        raise RuntimeError('Unexpected pavement or shoe contact')
if __name__=='__main__':check(bpy.context.scene,'--strict' in sys.argv)
