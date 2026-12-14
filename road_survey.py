"""College Green carriageway marks manually read in the native 1280 x 1707 photo.
Local lower crop ordinates start at row 1180. This is a fitting aid, not a ground survey.
Blender --factory-startup -b -P road_survey.py. No pixel data is needed or exported.
"""
import sys,os,bpy,math,csv
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
sys.path.insert(0,os.path.dirname(__file__))
import parkbed,road_section,reference_camera
from road_section import world,local

# Centres of endcaps, or samples along the continuous straights.
READINGS={
    'outer yellow':[(230,526),(168,477),(107,429),(65,388),(32,349),(3,310)],
    'inner yellow':[(269,526),(200,477),(134,429),(85,388),(49,349),(17,310)],
    'taxi seam':[(767,519),(675,482),(597,451),(529,419),(477,394),(426,369),
                 (385,350),(350,335),(315,318),(288,305),(264,294),(242,286),(223,275),(205,265)],
    'taxi first T':[(643,432),(610,430),(687,430)],
    'taxi last S':[(571,400)],
    'taxi next':[(305,287)],
    'red edge':[(320,257),(301,246),(289,237),(282,229),(278,222),(278,216),(279,210),
                (281,204),(284,199),(286,194),(289,189),(292,185),(296,181),(300,177),
                (304,173),(310,169),(316,165)],
    'red kerb':[(11,224),(48,209),(81,194),(111,179),(142,168)],
    'bus first':[(170,214),(172,207)],
    'bus second':[(210,182),(217,177)],
    'centre start':[(1074,345),(790,278),(634,242),(535,216),(494,202),(468,187),(461,177),(466,167)],
    'centre finish':[(942,313),(715,262),(587,231),(515,210),(478,195),(464,182),(463,172)],
    'centre middle':[(1187,367),(868,295),(675,252),(565,225),(505,206),(473,191),(463,180),(466,170)],
    'centre tangent':[(463,171),(465,169),(472,165),(486,161)],
    'right gutter':[(1264,264),(1162,249),(1078,236),(1010,225),(811,208)],
    'crossing zig':[(519,151),(549,146),(530,142),(557,137),(541,133),(562,129)],
    'far zig':[(558,116),(579,112),(569,108),(583,105),(575,101),(588,97),(582,94),(594,91)],
}
def photo_camera():
    cam=bpy.data.objects.new('Carriageway calibration',bpy.data.cameras.new('Calibration'))
    reference_camera.configure(cam)
    return cam.location.copy(),cam.rotation_euler.to_matrix()

origin,rotation=photo_camera()
def project(p):
    q=rotation.transposed()@(Vector(p)-origin)
    f=-3581.3523/q.z
    return (640+q.x*f,853.5-q.y*f)
def road():
    src=parkbed.land()
    return BVHTree.FromPolygons(src['asphaltV'].tolist()+src['deckV'].tolist(),
      src['asphaltF'].tolist()+(src['deckF']+len(src['asphaltV'])).tolist(),all_triangles=True)
def intersect(bv,u,v):
    ray=rotation@Vector((u-640,853.5-v,-3581.3523))
    return bv.ray_cast(origin,ray.normalized(),300)[0]
def ground(bv,s,d,h=.003):
    x,y,z=world(s,d);p=bv.ray_cast(Vector((x,y,z+1)),Vector((0,0,-1)),2)[0]
    if p is not None:p.z+=h
    return p
def survey():
    bv=road()
    with open(Path(__file__).parent/'checks/road-photo.csv','w',encoding='utf-8',newline='') as f:
        out=csv.writer(f)
        out.writerow('group u v s d x y z'.split())
        for name,pts in READINGS.items():
            res=[]
            for u,y in pts:
                v=y+1180
                p=intersect(bv,u,v)
                if p is None:res.append(None);continue
                assert math.dist((u,v),project(p))<.05
                q=local(*p[:2])
                res.append(tuple(round(k,3) for k in q))
                out.writerow((name,u,v,*(round(k,5) for k in (*q,*p))))
            print(name,res)
if __name__=='__main__':survey()
