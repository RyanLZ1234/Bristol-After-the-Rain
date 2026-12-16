"""Supplementary *private* view looking down Park Street from Queen's Road.
Use Blender -b example.blend -P park_photo.py -- work/shot.jpg 1600 24
The external street photograph itself is never loaded into Blender.
"""
from math import radians,sin,cos,tan
import sys,os
sys.path.insert(0,os.getcwd())
import bpy
from mathutils import Vector,Quaternion
from park_grade import E,xy,sd
import scene
def camera(sc,s=367.830661,d=.05961347,h=1.696193,f=1098.39073,theta=.025754319,pitch=.059065334,roll=.037752393):
    p=Vector(sd((s,d)))+Vector((0.,0.,h))
    a,b=E
    direction=Vector((-a*cos(theta)-b*sin(theta),-b*cos(theta)+a*sin(theta),tan(pitch)))
    dat=bpy.data.cameras.new('From the refuge   /   field of view')
    dat.lens=f*36./1600
    dat.clip_start=.035;dat.clip_end=7800
    cam=bpy.data.objects.new('Park Street  /  photographic check • upper terrace',dat)
    sc.collection.objects.link(cam)
    cam.location=p
    cam.rotation_mode='QUATERNION'
    cam.rotation_quaternion=direction.to_track_quat('-Z','Y')@Quaternion((0,0,1),roll)
    cam['Survey east']=p.x+358500;cam['Survey north']=p.y+173000
    cam['Purpose']='Fitted to 15 approximate shop-front foot points, not an independently measured camera.'
    return cam
def run(sc,path,w=1600,q=24):
    scene.compute(sc)
    sc.timeline_markers.clear()
    sc.camera=camera(sc)
    sc.render.resolution_x=w;sc.render.resolution_y=round(w*.5625)
    sc.render.resolution_percentage=100
    sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=97
    sc.cycles.samples=q
    sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_min_samples=min(6,q)
    sc.cycles.adaptive_threshold=.019
    sc.render.filepath=os.path.abspath(path)
    bpy.context.view_layer.update()
    bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    fn,w,q=sys.argv[sys.argv.index('--')+1:]
    run(bpy.context.scene,fn,int(w),int(q))
