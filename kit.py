"""Spatial / mesh kit • dimensions in metres, source heights AOD."""
import math,random,json,os,sys,contextlib,functools
from math import *
from mathutils import Vector,Matrix,Euler
import numpy as np
import bpy
base=os.path.dirname(os.path.abspath(__file__))
city=json.load(open(os.path.join(base,'city.json'),encoding='utf8'))
_G=np.load(os.path.join(base,'ground.npy'))
_P=city['park'];_C=city['college']
def ground(x,y):
 u=min(1698.99,max(0.,x+979.5));v=min(1598.99,max(0.,819.5-y));i=int(u);j=int(v);a=u-i;b=v-j
 return float((1-b)*((1-a)*_G[j,i]+a*_G[j,i+1])+b*((1-a)*_G[j+1,i]+a*_G[j+1,i+1]))
def nearprof(x,y,p):
 k=min(range(0,len(p),10),key=lambda i:(p[i][0]-x)**2+(p[i][1]-y)**2)
 k=min(range(max(0,k-10),min(len(p),k+12)),key=lambda i:(p[i][0]-x)**2+(p[i][1]-y)**2)
 a=p[max(0,k-1)];b=p[min(len(p)-1,k+1)]
 f=min(1.,max(0.,((x-a[0])*(b[0]-a[0])+(y-a[1])*(b[1]-a[1]))/max(.01,((b[0]-a[0])**2+(b[1]-a[1])**2))))
 return hypot(x-p[k][0],y-p[k][1]),a[2]+f*(b[2]-a[2]),k
def roadheight(x,y):
 d,z,k=nearprof(x,y,_P)
 if d<16 and (k or y>=-146):return z
 e,h,i=nearprof(x,y,_C)
 if e<16:return h
 return ground(x,y)
# Mesh assembler. Emit one mesh per named batch and keep material groups independent.
_mats={};_bm={};_blocks={};_stack=[Matrix.Identity(4)]; _current=('Unsorted','Parts')
_text=[];_fonts={};_total=0
def control(name,x,y,z):
 # Optional project landmarks are stored with the scene, not as visible props.
 sc=bpy.context.scene
 sc['Survey / '+name]=list(_stack[-1] @ Vector((x,y,z)))
def mat(name,color,kind='matte'):
 if name not in _mats:_mats[name]=(color.strip('#'),kind)
 return name
def getmat(m):
 if m not in _bm:
  import shaders
  if m not in _mats:print('missing material',m,flush=True)
  _bm[m]=shaders.material(m,*_mats.get(m,('89847A','matte')))
 return _bm[m]
def setgroup(collection,objectname):
 global _current
 _current=(str(collection),str(objectname))
def coll(n):
 c=bpy.data.collections.get(n)
 if not c:
  c=bpy.data.collections.new(n);bpy.context.scene.collection.children.link(c)
 return c
def commit(key):
 global _total
 v,f,m=_blocks.pop(key)
 if not f:return
 data=bpy.data.meshes.new(key[1])
 # Keep origins local to the object.
 v=np.array(v,dtype='f');pivot=(v.min(0)+v.max(0))*.5
 data.from_pydata((v-pivot).tolist(),[],f)
 keys={n:i for i,n in enumerate(dict.fromkeys(m))}
 for k in keys:data.materials.append(getmat(k))
 data.polygons.foreach_set('material_index',np.fromiter(map(keys.get,m),dtype='i',count=len(m)))
 data.update()
 import grades
 grades.add(data,v)
 if key[1].startswith('97655812 · Old City Museum / '):
  # Round only the limestone mouldings of this one site. Preserve arrises.
  if key[1].split('/ ')[1][:2] in ('05','06','08','14'):
   data.polygons.foreach_set('use_smooth',np.ones(len(f),dtype=np.bool_))
   data.set_sharp_from_angle(angle=radians(34))
 if key[0] in ('Transport  |  Bristol','Street | Walkers'):
  # Keep sharp corners on door returns and mirrors. Smooth adjacent points
  # of a continuous press forming, tyre sweep, face or cloth panel only.
  data.polygons.foreach_set('use_smooth',np.ones(len(f),dtype=np.bool_))
  data.set_sharp_from_angle(angle=radians(41 if key[0]=='Street | Walkers' else 34))
 obj=bpy.data.objects.new(key[1],data);coll(key[0]).objects.link(obj)
 obj.location=pivot;_total+=len(f)
 return obj
def flush():
 for key in list(_blocks):commit(key)
 print('Built',_total,'faces |',len(_bm),'finishes |',len(_text),'signs',flush=True)
def mesh(verts,faces,m):
 if not len(verts) or not len(faces):return
 key=_current
 if key in _blocks and len(_blocks[key][1])>65000:commit(key)
 v,f,mi=_blocks.setdefault(key,([],[],[]))
 off=len(v)
 if len(_stack)==1:v.extend(verts)
 else:
  T=_stack[-1]
  v.extend([tuple(T@Vector(p)) for p in verts])
 if off:f.extend([tuple(i+off for i in fi) for fi in faces])
 else:f.extend(faces)
 if isinstance(m,(tuple,list)):mi.extend(m)
 else:mi.extend([m]*len(faces))
def face(pts,m):mesh(pts,[tuple(range(len(pts)))],m)
@contextlib.contextmanager
def frame(x,y,z,yaw=0,pitch=0,roll=0):
 t=Euler((roll,pitch,yaw),'XYZ').to_matrix().to_4x4();t.translation=(x,y,z)
 _stack.append(_stack[-1]@t)
 try:yield
 finally:_stack.pop()
_bf=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(x,y,z,dx,dy,dz,m,yaw=0):
 a,b,h=abs(dx)*.5,abs(dy)*.5,abs(dz)*.5
 if yaw:
  c,s=cos(yaw),sin(yaw)
  verts=[(x+c*t-s*u,y+s*t+c*u,z+k) for k in (-h,h) for t,u in [(-a,-b),(a,-b),(a,b),(-a,b)]]
 else:verts=[(x+t,y+u,z+k) for k in (-h,h) for t,u in [(-a,-b),(a,-b),(a,b),(-a,b)]]
 mesh(verts,_bf,m)
@functools.lru_cache(None)
def _tube(n):
 return [(cos(tau*i/n),sin(tau*i/n)) for i in range(n)],[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
def cyl(x,y,z,r,h,m,n=12,r2=None):
 cs,fs=_tube(n)
 mesh([(x+a*r,y+b*r,z+d) for r,d in [(r,-h/2),(max(.0001,r2) if r2!=None else r,h/2)] for a,b in cs],fs,m)
def beam(a,b,r,m,n=8,r2=None):
 p=Vector(a);q=Vector(b);w=(q-p).normalized()
 if w.length_squared<.1:return
 u=w.orthogonal().normalized();v=w.cross(u)
 cs,fs=_tube(n);rr=max(.0001,r2) if r2!=None else r
 vec=[u*x+v*y for x,y in cs]
 mesh([tuple(p+t*r) for t in vec]+[tuple(q+t*rr) for t in vec],fs,m)
@functools.lru_cache(None)
def _ball(n,rings):
 vs=[(0,0,-1)]+[(cos(tau*i/n)*sin(pi*j/rings),sin(tau*i/n)*sin(pi*j/rings),-cos(pi*j/rings)) for j in range(1,rings) for i in range(n)]+[(0,0,1)]
 fs=[]
 for i in range(n):
  a=i+1;b=(i+1)%n+1
  fs.append((0,b,a))
  for j in range(rings-2):fs.append((a,b,b+n,a+n));a+=n;b+=n
  fs.append((a,b,len(vs)-1))
 return vs,fs
def sphere(x,y,z,rx,ry,rz,m,n=10,rings=6):
 vs,fs=_ball(n,rings);mesh([(x+rx*a,y+ry*b,z+rz*c) for a,b,c in vs],fs,m)
def prism(pts,z0,z1,m):
 pts=list(pts)
 if len(pts)<3:return
 if tuple(pts[0])==tuple(pts[-1]):pts=pts[:-1]
 if sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(pts,pts[1:]+pts[:1]))<0:pts.reverse()
 mesh([(x,y,z) for z in (z0,z1) for x,y in pts],_tube(len(pts))[1],m)
def label(text,x,y,z,size,m,yaw=0,max_width=None,font=None,outline=0.):
 if not text:return
 rot=Euler((pi/2,0,yaw),'XYZ').to_matrix().to_4x4();rot.translation=(x,y,z)
 _text.append((_current,str(text),_stack[-1]@rot,size,m,max_width,font,outline))
def shoplight(x,y,z,w,energy,colour=(1,.764,.49),depth=.32):
 # Rectangular emitters recessed into the shop ceilings, directed down.
 # No light links, so spill, reflections and shadowing work from all angles.
 name='Display   /   '+_current[1]
 data=bpy.data.lights.new(name,'AREA');data.shape='RECTANGLE'
 # Photometric balance against the outdoor exposure. The shop lights
 # should brighten a display without washing out reflected daylight.
 data.color=colour;data.energy=energy*.112;data.size=w;data.size_y=depth
 data.use_custom_distance=True;data.cutoff_distance=6.75
 ob=bpy.data.objects.new(name,data)
 coll('00B  /  Window lighting').objects.link(ob)
 ob.matrix_world=_stack[-1] @ Matrix.Translation(Vector((x,y,z)))
 return ob
def signs():
 # Live editable type objects with packed OFL typefaces
 for typ in ('Roman','Narrow','Sans','Carved','Italic','Light','Brush'):
  path=os.path.join(base,'fonts',typ+'.ttf')
  if os.path.isfile(path):
   f=bpy.data.fonts.load(path);f.pack();_fonts[typ]=f
 random.seed(87)
 objs=[]
 for key,s,T,size,m,width,font,outline in _text:
  data=bpy.data.curves.new('Lettering | '+s[:32],'FONT')
  data.align_x='CENTER';data.align_y='CENTER';data.size=size;data.body=s;data.resolution_u=3
  typ=font or (random.choice(['Narrow','Roman','Sans','Carved','Sans','Light']) if size>.24 and len(s)>2 else 'Narrow')
  if typ in _fonts:data.font=_fonts[typ]
  if outline:data.offset=outline
  data.extrude=min(.004,size*.016);data.materials.append(getmat(m))
  ob=bpy.data.objects.new('Type | '+s[:36],data);coll(key[0]).objects.link(ob);ob.matrix_world=T;objs.append((ob,width))
 bpy.context.view_layer.update()
 for ob,width in objs:
  if width and ob.dimensions.x>width:ob.scale.x*=width/ob.dimensions.x
 print(len(objs),'shop and transport legends',flush=True)
