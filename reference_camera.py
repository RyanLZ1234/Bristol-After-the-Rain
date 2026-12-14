"""Independent portrait camera, fixed for both the v1 and v2 meshes."""
import os,sys,bpy
from math import sin,cos,radians
from mathutils import Vector,Quaternion
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
def configure(cam):
 cam.location=(-110.030267,-204.014923,20.148157)
 heading,pitch,roll=map(radians,(319.784861,5.52735507,.0672562))
 cam.rotation_euler=(Vector((sin(heading)*cos(pitch),cos(heading)*cos(pitch),sin(pitch))).to_track_quat('-Z','Y') @ Quaternion((0,0,1),-roll)).to_euler()
 d=cam.data;d.sensor_fit='VERTICAL';d.sensor_height=36.;d.lens=3581.35230*36/1707
 d.clip_start=.05;d.clip_end=8000;d.passepartout_alpha=1;d.dof.use_dof=False
 cam['Print size']='1280 x 1707 / vertical fit'
 cam['Focal length']='Long side 36 mm, estimated from photograph. No EXIF.'
 return cam
def dimensions(sc,w=1280):
 sc.render.resolution_x=w;sc.render.resolution_y=round(w*1707/1280);sc.render.resolution_percentage=100
if __name__=='__main__':
 from scene import compute
 name,w,s=sys.argv[-1].split(':')
 sc=bpy.context.scene
 mark=next((m for m in sc.timeline_markers if m.camera and m.frame==31),None)
 if mark:sc.frame_set(31);sc.camera=mark.camera
 else:sc.frame_set(1);configure(sc.camera)
 dimensions(sc,int(w));sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=97
 sc.cycles.samples=int(s);sc.cycles.adaptive_threshold=.014
 sc.render.filepath=os.path.join(os.getcwd(),'previews',name+'.jpg')
 compute(sc);bpy.ops.render.render(write_still=True)
