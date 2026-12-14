import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scene import *
sc=bpy.context.scene
compute(sc)
sc.render.use_persistent_data=True
pfx,width,samples,ids=sys.argv[-1].split(':')
sc.render.resolution_x=int(width);sc.render.resolution_y=int(width)//2
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=94;sc.render.resolution_percentage=100
sc.cycles.samples=int(samples)
sc.cycles.use_adaptive_sampling=True
sc.cycles.adaptive_threshold=.042
sc.cycles.adaptive_min_samples=3
sc.cycles.use_denoising=True
sc.cycles.max_bounces=4
sc.render.use_compositing=True
poses=[((-166.6,-216,19.64),(-229.2,-215.2)),((-110.030267,-204.014923,20.148157),(-174.59,-127.65)),(xyz(-28,.04,1.96),(-413,187)),((-167.8,-105.1,14.15),(-184,-120)),(xyz(52,-3.81,1.82),xyz(87,-5.5)),(xyz(179,-.81,1.75),(-413,187)),(xyz(266,-.32,2.61),xyz(110,0)),(xyz(326,-3.34,1.79),(-413.26,186.84)),((-419.73,166.13,47.52),(-415.94,178.98))]
sc.frame_set(1)
cam=sc.camera
cam.data.dof.use_dof=False;cam.data.type='PANO';cam.data.panorama_type='EQUIRECTANGULAR'
for k in map(int,ids.split(',')):
 a,b=poses[k-1];cam.location=a
 cam.rotation_euler=Vector((b[0]-a[0],b[1]-a[1],0)).to_track_quat('-Z','Y').to_euler()
 sc.render.filepath=os.path.join(base,'previews',pfx+'%02d.jpg'%k)
 bpy.ops.render.render(write_still=True)
