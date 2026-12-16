"""After rain · Bristol | run from this directory with Blender 5.3, no add-ons."""
import sys,os,time,traceback
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def setup():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 sc=bpy.context.scene
 sc.name='Bristol   /   After the rain'
 sc.unit_settings.system='METRIC';sc.unit_settings.length_unit='METERS'
 sc.render.engine='CYCLES'
 sc.cycles.samples=64;sc.cycles.preview_samples=12;sc.cycles.use_denoising=True;sc.cycles.use_preview_denoising=True
 sc.cycles.max_bounces=11;sc.cycles.diffuse_bounces=5;sc.cycles.glossy_bounces=5;sc.cycles.transparent_max_bounces=10
 sc.cycles.sample_clamp_indirect=8;sc.cycles.filter_width=1.25
 sc.render.resolution_x=1920;sc.render.resolution_y=1100
 sc.render.resolution_percentage=100;sc.render.image_settings.file_format='PNG'
 sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.19
 world=bpy.data.worlds.new('Warm front  /  Kloofendal • Poly Haven')
 sc.world=world
 if not world.node_tree:world.use_nodes=True
 nt=world.node_tree;nodes=nt.nodes;nodes.clear()
 out=nodes.new('ShaderNodeOutputWorld');out.location=(660,220)
 bg=nodes.new('ShaderNodeBackground');bg.location=(405,220);bg.inputs[1].default_value=.98
 img=nodes.new('ShaderNodeTexEnvironment');img.location=(-40,220)
 img.image=bpy.data.images.load(os.path.join(base,'maps','kloofendal_overcast_puresky.hdr'));img.image.pack()
 tc=nodes.new('ShaderNodeTexCoord');tc.location=(-600,220);mp=nodes.new('ShaderNodeMapping');mp.location=(-355,220);mp.inputs['Rotation'].default_value[2]=.87
 nt.links.new(tc.outputs['Generated'],mp.inputs['Vector']);nt.links.new(mp.outputs[0],img.inputs[0]);nt.links.new(img.outputs[0],bg.inputs[0]);nt.links.new(bg.outputs[0],out.inputs['Surface'])
 sun=bpy.data.lights.new('Pale break in cloud','SUN');sun.energy=.36;sun.angle=radians(27);sun.color=(1,.883,.747)
 o=bpy.data.objects.new('Filtered south-west sun',sun);sc.collection.objects.link(o);o.rotation_euler=(radians(39),radians(-27),radians(-12))
 sc['Bristol drying']=.0
 return sc
def xyz(k,d=0,z=0):
 p=city['park'] if k>=0 else city['college']
 j=min(len(p)-1,abs(int(k)));v=p[j];a=p[max(j-1,0)];b=p[min(j+1,len(p)-1)]
 t=atan2(b[1]-a[1],b[0]-a[0])+(0 if k>=0 else pi)
 return v[0]+sin(t)*d,v[1]-cos(t)*d,v[2]+z
def route_xyz(k,d=0,z=0):
 # The nominal OSM spine crosses the tip of the Queen's Road splitter.
 # Ease the survey rig into the clear strip on its east side. Other
 # assets retain their original centreline and the 1 m frame spacing.
 def ease(x):
  x=max(0.,min(1.,x))
  return x*x*(3.-2.*x)
 move=1.071*(ease((k-350)/13.)-ease((k-365)/12.5))
 return xyz(k,d+move,z)
def cameras(sc):
 import folk
 lenses=[
 ('College Green  •  Looking north',xyz(-28,-1.46,2.04),(-422.8,180.24,56.6),64),
 ('A  /  Green and the cathedral',(-194,-232,19.48),(-143,-308,33),24),
 ('B  /  City Hall',(-170,-225,19.37),(-227,-205,27),23),
 ('C  /  The old tram road',xyz(-96,-6,1.84),xyz(-39,1,6.4),32),
 ('D  /  Over Frogmore',xyz(21,-2.8,1.8),(-413.1,186.8,61.5),51),
 ('E  /  Mauretania',xyz(32,5.43,1.91),xyz(48,-8.8,6.9),23),
 ('F  /  Stepped parapets',xyz(83,-4.99,1.86),xyz(197,3.15,10),34),
 ('G  /  At Great George Street',xyz(173,.22,1.86),(-413.4,186.7,64),38),
 ('H  /  Looking back towards the Green',xyz(266,-.37,2.98),xyz(131,-1,8.8),50),
 ('I  /  Top of Park Street',xyz(285,-4.95,1.85),(-413.26,186.84,70.8),31),
 ('J  /  The university',(-387.75,132.11,46.15),(-413,187,72.5),18),
 ('K  /  Across the roofs',(-16,-427,236),(-241,-46,24),31),
 ('L  /  The iron viaduct',(-165.8,-103.2,14.4),(-186,-123,17.45),31),
 ('M  /  Tower stonework',(-366,127,77),(-414,187,94.8),36),
 ('N  /  The middle terrace',xyz(238,-2.48,1.98),xyz(257,8.7,6.68),35),
 ('O  /  West into the side street',(-270.5,-1.25,29.75),(-318,-39,37),35),
 ('P  /  Lord Mayor’s Chapel',xyz(-66,-5.11,1.96),(-113,-171,25.4),22),
 ('Q  /  From the museum',(-475,168,49.6),(-399,174,58),27),
 ('R  /  Nine Muses',(-419.73,166.13,47.52),(-415.94,178.98,50.44),34),
 ('S  /  Faculty & museum',(-462,166.8,49.7),(-457,189,56.5),21),
 ('T  /  Across the green',(-111,-230,20.03),(-201,-221,24.9),24),
 ('U  /  Abbey Gate',(-224,-287,19.24),(-223.9,-313,23.89),25),
 ('V  /  The silver maples',(-102.915,-252.504,19.13),(-109.745,-256.604,21.61),48),
 ('W  /  Temple of commerce',xyz(118,1.14,1.81),xyz(196,-1,10.6),36),
 ('X  /  Lower Park Street',xyz(-5,3.07,1.82),(-410,188,66),37),
 ('Y  /  The climb',xyz(49,-3.13,1.61),(-411,185,64),54),
 ('Z  /  College Green crossing',xyz(-147,-4.8,1.82),xyz(-78,2.64,5.73),40),
 ('Pool  /  Across the water',(-214.5,-241,18.71),(-226,-210,22.66),22),
 ('Deanery  /  The library',(-239,-288,19.47),(-241.5,-312,25.9),21),
 ('Landing  /  Royal Hotel',(-58,-222,19.1),(-52,-266,27.65),27)]
 for i,(n,a,b,f) in enumerate(lenses):
  dat=bpy.data.cameras.new(n);dat.lens=f;dat.clip_start=.065;dat.clip_end=8000;dat.passepartout_alpha=1
  dat.dof.use_dof=True;dat.dof.aperture_fstop=6.3;dat.dof.aperture_blades=8;dat.dof.focus_distance=min(70.,max(9.,dist(a,b)*.76))
  cam=bpy.data.objects.new('%02d   '%(i+1)+n,dat);coll('00  /  Optics').objects.link(cam);cam.location=a;cam.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler()
  mark=sc.timeline_markers.new(n,frame=i+1);mark.camera=cam
  if i==0:sc.camera=cam
 from reference_camera import configure
 tag='31   College Green  /  Photo survey'
 photo=configure(bpy.data.objects.new(tag,bpy.data.cameras.new(tag)))
 coll('00  /  Optics').objects.link(photo)
 sc.timeline_markers.new('Photo  /  1280 x 1707',frame=31).camera=photo
 for k,(name,pos,tgt,lens) in enumerate([
    ('East  /  High sash windows',xyz(106,-4.12,1.89),xyz(119,9.3,4.97),26),
    ('Music  /  The blue arches',xyz(130,-3.88,1.72),xyz(133,9.52,3.88),25),
    ('Unity  /  The corner',xyz(-28,-4.615,1.66),xyz(7,13.8873,6.0537),47.59),
    ('Roof survey  /  The rise',(-109,-238,111),(-248,-26,15),41),
    ('College  /  A new morning',xyz(-58,-3.73,1.83),xyz(-39,9.,6),26),
    ('Park Street  /  Looking north',xyz(110,-.57,2.34),xyz(176,4.21,10.24),28),
    ('Lodge  /  The circular portico',xyz(64,-.36,1.71),xyz(80,-9.1,6.07),22),
    ('Lodge  /  Roof from the bridge',xyz(48,21.5,46),xyz(92,-20.5,12),51),
    ('Lodge  /  Service elevation',xyz(126,-54,35),xyz(93,-21,11.9),38),
    ('East  /  Across Unity Street',xyz(26,-3.66,1.76),xyz(11,9.5,5.8),26),
    ('Downhill  /  Music and books',xyz(137,3.,1.73),xyz(128,9.1,3.38),23),
    ('College  /  Post and stonework',xyz(-40,6.56,1.72),xyz(-55,9.92,4.21),22),
    ('Over Frogmore  /  Looking down',xyz(56,-.1,1.75),xyz(9,.3,4.58),29),
    ('Lodge  /  Entrance and columns',xyz(72,-2.41,1.73),xyz(78,-10.6,4.51),20),
    ('Lodge  /  Thirty one',xyz(111,.49,1.76),xyz(99,-9.,4.6),22),
    ('Lodge  /  Copper from the south',xyz(33,-16,47),xyz(94,-20.,12),46),
    ('Chambers  /  The arcades',xyz(46,-5.12,1.87),xyz(58,9.3,8.37),19),
    ('Chambers  /  Down from Woodes',xyz(75,-3.93,1.76),xyz(60,9.33,7.98),20),
    ('Chambers  /  Curved plate glass',xyz(53,6.17,1.68),xyz(57,9.28,2.18),23),
    ('Chambers  /  Parapet from the east',xyz(75,38.,28.),xyz(56,15,12.),37),
    ('Chambers  /  The triplet',xyz(56,0.,6.81),xyz(57,9.5,8.7),23),
    ('Woodes  /  Cafe twenty',xyz(80,1.17,1.72),xyz(72,9.4,4.09),20),
    ('The music shop  /  Stair and guitars',xyz(131,4.04,1.65),xyz(133,9.19,2.08),22),
    ('East  /  Doorways of twenty-eight',xyz(105,.18,1.79),xyz(103,9.5,3.62),23),
    ('East  /  Beneath the awning',xyz(114,3.03,1.751),xyz(110,9.02,2.182),20),
    ('East  /  Terrace backs',xyz(121,35.,24.8),xyz(137,16.,9.),30),
    ('Up the hill  /  A collection of doorways',xyz(101,-.36,1.851),xyz(109,9.412,5.342),18),
    ('Fifty-one  /  The blue door',xyz(203,-1.317,1.797),xyz(199,-8.21,4.43),17),
    ('Fifty-three  /  Four arches',xyz(205,.02,1.78),xyz(205,-8.43,3.47),19),
    ('Avenue  /  Coffee under pressure',xyz(293,3.349,1.876),xyz(300,9.457,4.812),17.85),
    ('Upper street  /  At Jigsaw',xyz(321,5.534,1.787),xyz(316,9.43,3.167),15),
    ('Looking back  /  The pink corner',xyz(290,2.976,1.798),xyz(280,9.32,4.679),21.1),
    ('Roof survey  /  Behind the Avenue',xyz(286,32.3,32.),xyz(309,17.,11.65),30),
    ('Park Street  /  Reworked clothing',xyz(81,-2.854,1.83),xyz(85,9.11,4.91),21),
    ('West  /  The iron railings',xyz(203,-2.46,1.68),xyz(200,-8.54,2.18),21),
    ('College House  /  The four storeys',xyz(-95,-2.7,1.88),xyz(-105,9.71,8.13),17),
    ('College Green  /  A copper screen',xyz(-158,-2.7,1.88),xyz(-169,9.98,7.75),16),
    ('College House  /  The stair core',xyz(-80,41.46,37.),xyz(-112,17,10.4),32),
    ('College Green  /  Rear service wing',xyz(-186,48.63,29.84),xyz(-166,17.17,10.17),27),
    ('Culver  /  Behind Park Street',xyz(67,38.2,39.),xyz(106,25.,8.),39),
    ('Lodge  /  Roof plan',xyz(89,-22.6,73.81),xyz(89,-22.71,10.09),46),
    ('The chapel  /  End of the colonnade',xyz(-54,2.27,1.736),xyz(-43,9.96,3.976),23),
    ('College  /  Above the chapel',xyz(-36,34.7,37.33),xyz(-48,12.76,11.172),29),
    ('Kerb  /  A silver compact',xyz(-54,.743,1.431),xyz(-46.79,3.446,.886),43),
    ('Post box  /  Wide on the bonnet',xyz(-43,-2.53,1.62),xyz(-46.25,3.527,.887),35),
    ('Weston  /  Overcast',xyz(-9,1.241,1.723),xyz(7,-1.967,2.69),41),
    ('Great George  /  The lantern',(-397.3,141.4,97.5),(-412,184.87,101.792),37),
    ('North-east  /  Above the Hall',(-363.3,218.49,126.45),(-414,187,94.32),35),
    ('The two arches  /  Changing levels',xyz(20,-3.449,1.832),xyz(34,10.455,6.836),20),
    ('The parapet  /  College Green',xyz(28,.124,1.862),xyz(22,14.422,4.39),18),
    ('Wills  /  A view down on the roof',(-410.412,181.32,149.55),(-413.26,186.84,107.5),35),
    ('The Green  /  Beside the trees',xyz(-77,1.11,1.81),xyz(-48,-10.221,6.36),22),
    ('Late September  /  Through the leaves',xyz(-30,-8.9,1.89),xyz(-67,-12.96,4.988),26),
    ('Gable  /  Red brick over Frogmore',xyz(40,4.91,1.82),(-165.68,-110.29,23.377),29),
    ('The courtyard  /  Looking back from Unity Street',(-153.05,-101.67,53.76),(-164.88,-116.2,21.36),46),
    ('Frogmore  /  Abutments',(-173.656,-111.34,15.625),(-166.61,-109.993,20.081),14),
    ('Frogmore  /  Painted window',xyz(33,5.148,1.735),(-166.91,-114.753,22.485),36),
    ('Folk House  /  The covered passage',xyz(151,3.843,1.923),xyz(147,9.34,4.083),15.08),
    ('The camera shop  /  Shelf lights',xyz(152,6.229,1.545),xyz(152,9.1,2.156),15),
    ('The turquoise doors  /  Towards the hill',xyz(166,-2.971,1.751),xyz(170,9.414,5.948),20),
    ('West  /  A noodle bar',xyz(142,2.02,1.73),xyz(144,-9.101,4.876),19),
    ('Folk House  /  Looking over the roofs',xyz(140,42.025,34.33),xyz(158,10.961,10.81),32),
    ('Upstairs  /  The cast iron flues',xyz(183,33.872,27.03),xyz(168,12.749,10.56),30),
    ('Red clay  /  The middle of Park Street',xyz(169,-4.461,41.72),xyz(161,12.821,10.4),27),
    ('Folk House  /  The sign',folk.walk(-3.171),folk.walk(3.214,.0,2.14),26),
    ('Folk House  /  Under Park Street',folk.walk(2.314),folk.walk(15.421),18),
    ('Folk House  /  Six steps',folk.walk(17.484),folk.walk(24.31,0,1.11),22),
    ('Folk House  /  Rear courtyard',folk.walk(26.907),folk.place(5.183,35.192,28.296),22),
    ('The Last Bookshop  /  The orange window',xyz(219,5.129,1.923),xyz(221,9.23,2.836),16.18)
    ],32):
  dat=bpy.data.cameras.new(name);dat.lens=lens;dat.clip_start=.06;dat.clip_end=8000;dat.passepartout_alpha=1
  if k==34:dat.shift_y=.0596
  cam=bpy.data.objects.new('%02d   '%k+name,dat);coll('00  /  Optics').objects.link(cam)
  cam.location=pos;cam.rotation_euler=(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
  sc.timeline_markers.new(name,frame=k).camera=cam
 # Along-street ruler. Camera bookmarks remain independent of this optional scrubbing camera.
 dat=bpy.data.cameras.new('Traverse  |  street survey');dat.lens=29;dat.clip_start=.04;dat.clip_end=7200;dat.passepartout_alpha=1
 cam=bpy.data.objects.new('101   Route   /   1 m per frame',dat);coll('00  /  Optics').objects.link(cam)
 cam.rotation_mode='QUATERNION'
 for i in range(-200,381):
  a=Vector(route_xyz(i,0,1.76))
  t=Vector(xyz(min(i+53,384),0,7.4))
  # Turn up the last section to read the tower.
  s=min(1.,max(0.,(i-239)/85));s=s*s*(3-2*s)
  b=t.lerp(Vector((-413.26,186.84,64.8)),s)
  cam.location=a;cam.rotation_quaternion=(b-a).to_track_quat('-Z','Y')
  cam.keyframe_insert(data_path='location',frame=i+301)
  cam.keyframe_insert(data_path='rotation_quaternion',frame=i+301)
 for frame,lens in [(101,29),(531,29),(597,25),(627,21),(681,18)]:
  dat.lens=lens;dat.keyframe_insert(data_path='lens',frame=frame)
 sc.timeline_markers.new('Traverse    /    1 m',frame=101).camera=cam
 for frame,name in [(301,'Park Street'),(331,'Viaduct'),(481,'Great George St'),(592,'Park St Ave'),(681,'Queen’s Road')]:
  sc.timeline_markers.new(name,frame=frame)
 sc.frame_start=1;sc.frame_end=681;sc.frame_set(1)
def view(sc):
 bpy.context.view_layer.update()
 cam=sc.camera
 for screen in bpy.data.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    s=area.spaces.active;s.overlay.show_overlays=False;s.show_gizmo=False;s.clip_end=6200;s.clip_start=.055
    s.lens=63;s.shading.type='SOLID';s.shading.color_type='MATERIAL';s.shading.light='STUDIO';s.shading.studio_light='paint.sl' if any(z.name=='paint.sl' for z in bpy.context.preferences.studio_lights) else s.shading.studio_light
    s.shading.show_cavity=True;s.shading.cavity_type='WORLD';s.shading.curvature_ridge_factor=1.13;s.shading.curvature_valley_factor=1.17
    s.shading.background_type='VIEWPORT';s.shading.background_color=(.39,.45,.50)
    r=s.region_3d;r.view_perspective='PERSP';r.view_rotation=cam.matrix_world.to_quaternion();r.view_distance=14;r.view_location=cam.location+r.view_rotation@Vector((0,0,-14))
def compute(sc):
 try:
  prefs=bpy.context.preferences.addons['cycles'].preferences
  prefs.compute_device_type='OPTIX';prefs.get_devices()
  cards=[d for d in prefs.devices if d.type=='OPTIX']
  if cards:
   for d in prefs.devices:d.use=d in cards
   sc.cycles.device='GPU'
   print('Optics:',[d.name for d in cards],flush=True)
 except Exception:traceback.print_exc()
def shots(sc,spec):
 folder,name,width,samples,nos=spec.split(':')
 sc.render.use_persistent_data=True;sc.render.resolution_x=int(width);sc.render.resolution_y=round(int(width)*.58)
 sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=96
 sc.cycles.samples=int(samples);sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_min_samples=min(5,int(samples));sc.cycles.adaptive_threshold=.025;compute(sc)
 for i in map(int,nos.split(',')):
  sc.frame_set(i);sc.camera=max((m for m in sc.timeline_markers if m.frame<=i and m.camera),key=lambda m:m.frame).camera
  sc.render.filepath=os.path.join(base,folder,name+'%02d.jpg'%i)
  bpy.ops.render.render(write_still=True)
if __name__=='__main__':
 if args and args[0]=='shots':
  shots(bpy.context.scene,args[1])
 else:
  sc=setup();cameras(sc)
  from light import relight
  relight(sc,'T40')
  start=time.time()
  if 'library_arch' in args[1].split(','):
   import library_arch, college
   college.gatehouse=library_arch.gatehouse
  for name in args[1].split(','):
   print('BEGIN',name,int(time.time()-start),'s',flush=True)
   __import__(name).build()
   flush()
  if 'realm' in args[1].split(',') and 'details' in args[1].split(','):
   # Set footway stones before taking the wall and shopfront contact rays.
   import park_flags,wall_foot
   park_flags.build()
   wall_foot.build()
  if 'context' in args[1].split(',') and 'realm' in args[1].split(','):
   # Append new lettering after T40. The old font selections stay stable.
   import north_city
   print('BEGIN north_city',int(time.time()-start),'s',flush=True)
   north_city.build()
   flush()
  signs()
  view(sc)
  compute(sc)
  if os.path.isfile('Readme.txt'):bpy.data.texts.load(os.path.abspath('Readme.txt'),internal=True)
  sc['Spatial reference']='EPSG:27700, origin E358500 N173000, elevations in metres AOD'
  sc['Credits']='Map data © OpenStreetMap contributors • Environment Agency 2022 • Poly Haven CC0 • see Readme.txt'
  sc['Navigation']='Timeline 1–100 views, 101–681 street traverse. Use View > Navigation > Walk Navigation for free exploration.'
  for f in os.listdir('fonts'):
   if f.endswith('.txt'):bpy.data.texts.load(os.path.abspath(os.path.join('fonts',f)),internal=True)
  from reference_camera import dimensions
  second=sc.copy()
  second.name='College Green   /   Portrait'
  second.use_fake_user=True
  from light import portrait_light
  portrait_light(sc,second)
  # Keep the city linked but give the second image gate its own render layer.
  # A shared compositor can silently render the 1920 x 1100 main scene.
  for effect in second.compositor_effects:
   nt=effect.node_group.copy()
   nt.name='Bristol • Silver air  /  portrait'
   effect.node_group=nt
   for node in nt.nodes:
    if node.type=='R_LAYERS':node.scene=second
  dimensions(second);second.frame_set(31)
  second.camera=next(m.camera for m in sc.timeline_markers if m.frame==31)
  sc.frame_set(1)
  bpy.context.preferences.filepaths.file_preview_type='NONE'
  print('SCENES',[(s.name,s.users,s.frame_current,len(s.objects)) for s in bpy.data.scenes],flush=True)
  print('SAVE',int(time.time()-start),'s',flush=True)
  if args[0]!='-':bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(args[0]+'.blend'),compress=True)
  if len(args)>2:shots(sc,args[2])
