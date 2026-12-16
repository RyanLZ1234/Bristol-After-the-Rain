import bpy,os,sys,math,collections,csv
from mathutils import Vector
sys.path.insert(0,os.getcwd())
import kit
import context_guard
from scene import xyz,route_xyz
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
print('Saved data:',s.name,len(s.timeline_markers),len(s.objects),len(bpy.data.materials),'materials',len(bpy.data.meshes),'meshes',sum(len(m.polygons) for m in bpy.data.meshes),'polygons',sum(len(m.polygons)*m.users for m in bpy.data.meshes),'incl instances')
print('font and image problems:',[(ob.name,ob.filepath) for ob in [*bpy.data.fonts,*bpy.data.images] if not ob.packed_file and ob.filepath and not ob.filepath.startswith('<')])
print('Collections',[(c.name,len(c.objects)) for c in bpy.data.collections])
print('invalid transforms',sum(1 for ob in s.objects if not all(math.isfinite(u) for row in ob.matrix_world for u in row)))
for scene in bpy.data.scenes:
 layers=[n.scene.name if n.scene else 'self' for e in scene.compositor_effects for n in e.node_group.nodes if n.type=='R_LAYERS']
 print('Saved scene',scene.name,scene.frame_current,scene.camera.name,scene.render.resolution_x,scene.render.resolution_y,len(scene.objects),'compositor',layers)
vehicle_set={o.original.name for c in bpy.data.collections if c.name=='Transport  |  Bristol' for o in c.all_objects}
inventory=[]
def assess(ca,s):
 # A coarse fixed grid over the full frame, plus the middle 60% x 60%.
 fr=ca.data.view_frame(scene=s)
 rear=min(v.x for v in fr);front=max(v.x for v in fr)
 low=min(v.y for v in fr);high=max(v.y for v in fr)
 R=ca.matrix_world.to_3x3();a=ca.matrix_world.translation
 count=core=0;nearest=999.;tags=collections.Counter()
 for j in range(25):
  for k in range(45):
   u=(k+.5)/45;v=(j+.5)/25
   d=R@Vector((rear+(front-rear)*u,low+(high-low)*v,fr[0].z))
   hit,p,n,ix,o,m=s.ray_cast(dg,a,d.normalized(),distance=80)
   if not hit:continue
   nearest=min(nearest,(p-a).length)
   if o.original.name in vehicle_set:
    count+=1;tags[o.name]+=1
    if .2<u<.8 and .2<v<.8:core+=1
 print('Vehicle mask',ca.name.split()[0],count,'/ 1125, middle',core,'/ 405, nearest surface',round(nearest,2),tags.most_common(3))
 return [count,core,round(nearest,3) if nearest<999 else '',str(tags.most_common(3))]
def ray(x,y,z,l,d=(0,0,-1)):
 hit,a,n,k,o,mat=s.ray_cast(dg,Vector((x,y,z)),Vector(d),distance=l)
 return (o.name,round(a.z,4)) if hit else ('-',0.)
for delta in [0,.5,-.5]:
 valid=0;blocked=[];ground=[];misc=collections.Counter()
 for i in range(-200,381):
  x,y,z=route_xyz(i,delta)
  name,h=ray(x,y,z+1.67,2.8)
  if abs(h-z)>.22:blocked.append((i,name,round(h-z,2)))
  else:valid+=1;ground.append((i,h));misc[name]+=1
 print('Route stride',delta,valid,'of',581,'hits',misc.most_common(5),'blocked',blocked[:16])
for i in range(19,43,2):
 x,y,z=xyz(i)
 print('bridge',i,ray(x,y,z+1.65,2.3),ray(x,y,14.32,6),ray(x,y,14.32,10,(0,0,1)))
for m in s.timeline_markers:
 if not m.camera:continue
 s.frame_set(m.frame)
 ca=m.camera
 a=ca.matrix_world.translation
 hit,p,_,_,o,_=s.ray_cast(dg,a,ca.matrix_world.to_3x3()@Vector((0,0,-1)),distance=2000)
 print('camera',m.frame,ca.name,round((p-a).length,2) if hit else 'sky',o.name if hit else '')
 if m.frame<101:
  inventory.append([m.frame,ca.name,round((p-a).length,3) if hit else '',o.name if hit else 'sky',*assess(ca,s)])
if os.path.isdir('checks'):
 file_id=os.path.splitext(os.path.basename(bpy.data.filepath))[0]
 with open('checks/'+file_id+'-cameras.csv','w',encoding='utf-8-sig',newline='') as fd:
  w=csv.writer(fd)
  w.writerow(('frame','camera','centre_m','object','vehicle_1125','central_vehicle_405','near_m_under80','notable_vehicles'))
  w.writerows(inventory)
print('Saved viewport',[(a.spaces.active.region_3d.view_location[:],a.spaces.active.region_3d.view_rotation[:])for a in bpy.context.screen.areas if a.type=='VIEW_3D'])


# Eye and shoulder checks along the continuous ruler, including exactly where the camera moves.
track=next(m.camera for m in s.timeline_markers if m.frame==101)
bad=[];drift=[];clearance=1e6;mins=1e6
for k in range(-200,381):
 a=Vector(route_xyz(k,0,1.76))
 s.frame_set(301+k)
 if s.camera!=track or (s.camera.matrix_world.translation-a).length>.02:drift.append((k,s.camera.name))
 if k>=380:break
 vec=Vector(route_xyz(k+1,0,1.76))-a
 for step in (0.,.5):
  for offset in (-.205,0,.205):
   origin=a+step*vec+offset*Vector((vec.y,-vec.x,0))
   hit,p,normal,n,obj,M=s.ray_cast(dg,origin,vec.normalized(),distance=.56)
   if hit:bad.append((k,round(offset,2),obj.name))
print('Camera centre and sides at eye level, obstacles',len(bad),bad[:16],'keyframe mismatch',drift)
print('Packed',sum(bool(x.packed_file) for x in bpy.data.images),'images',sum(bool(x.packed_file) for x in bpy.data.fonts),'fonts','Readme.txt' in bpy.data.texts,'readme')
print('Navigation settings',s.frame_start,s.frame_end, s.camera.name)
