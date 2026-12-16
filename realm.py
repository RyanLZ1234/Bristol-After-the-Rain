from kit import *
from scene import xyz
def build():
 p=city['park'];c=city['college']
 import parkbed
 surf=parkbed.land()
 for name,k,col in [('asphalt','asphalt','454648'),('deck','asphalt','454648'),('deckside','paving','999083'),('paving','paving','999083'),('college','paving','B2A28C'),('underpass','asphalt','464448'),('underfoot','paving','746F65'),('water','water','65706C'),('concrete','concrete','938879'),('grass','grass','5E703C')]:
  setgroup('01  /  Terrain & streets',name.title()+'   •   National Grid')
  v=surf[name+'V']
  if name in ('concrete','grass','paving'):
   import folk
   v=folk.apron(v)
  material=mat(name+'  /  weathered',col,k)
  if name=='concrete':
   north=[material,mat('North / sawn flags','988E81','paving'),mat('North / fine gravel','938875','concrete'),
          mat('North / service courts','5A5856','concrete'),mat('North / Pennant courts','847A6B','concrete'),
          mat('University Road / bitmac','544B48','asphalt'),mat('Tankard / exposed chippings','837D75','road.grit')]
   material=[north[j] for j in surf['concretePart'].tolist()]
  mesh(v.tolist(),surf[name+'F'].tolist(),material)
  flush()
 import street_weld
 street_weld.build()
 flush()
 R=random.Random(341)
 trims=[mat('Pennant kerb '+str(i),col,'trim') for i,col in enumerate(['938D83','8A857B','847B6F','9A948B'])]
 iron=mat('Wet cast iron','292B2C','iron');grate=mat('Grid covers','34322F','rust');low=mat('Tar & seams','232223','rubber')
 yellow=mat('Worn ochre • double yellow','DFB544','marking');white=mat('Thermoplastic white','DFDBCD','marking')
 from mathutils.bvhtree import BVHTree
 BV=BVHTree.FromPolygons(surf['asphaltV'].tolist()+surf['deckV'].tolist(),surf['asphaltF'].tolist()+(surf['deckF']+len(surf['asphaltV'])).tolist(),all_triangles=True)
 def drop(v,dh):
  x,y,z=v
  hit=BV.ray_cast(Vector((x,y,z+1)),Vector((0,0,-1)),2)[0]
  return (x,y,hit.z+dh) if hit else v
 def lane(t,v=0,h=0):return xyz(t,v,h)
 def interp(s,d=0,h=0):
  a=lane(floor(s),d,h);b=lane(ceil(s),d,h)
  return tuple(v+(w-v)*(s%1) for v,w in zip(a,b))
 def band(t0,t1,d,width,m,dh=.003):
  n=max(1,ceil((t1-t0)/.66))
  pts=[drop(interp(t0+(t1-t0)*i/n,d+v,dh),.003) for i in range(n+1) for v in (-width*.5,width*.5)]
  mesh(pts,[(j,j+2,j+3,j+1) for j in range(0,n*2,2)],m)
 def along(a,b,xz=.08,wy=.14,m=iron):
  dx,dy,dz=[v-u for u,v in zip(a,b)]
  with frame(*[(u+v)/2 for u,v in zip(a,b)],atan2(dy,dx),-atan2(dz,hypot(dx,dy))):
   box(0,0,0,max(.005,dist(a,b)-.007),wy,xz,m)
 setgroup('01  /  Terrain & streets','Pennant granite  |  kerbstones')
 import row_public
 import kerb_course as courses
 import north_domain
 local_stone=courses.granites()
 for index,seg in enumerate(parkbed.kerbs()):
  if index in courses.CHAINS:
   courses.draw(seg,index,local_stone)
   # Keep the old deterministic sequence for distant streets and lids.
   seq=parkbed.old_kerbs()[index]
   for a,b in zip(seq,seq[1:]):
    if hypot(b[0]-a[0],b[1]-a[1])<.014:continue
    if 23<(-.6226*(a[0]+163.92)+.78253*(a[1]+145.616))<36 and 8.91<abs(.78253*(a[0]+163.92)+.6226*(a[1]+145.616))<9.1:continue
    R.choice(trims)
   continue
  for a,b in zip(seg,seg[1:]):
   x,y,z=a;u,v,w=b;L=hypot(u-x,v-y)
   if L<.014:continue
   if 23<(-.6226*(x+163.92)+.78253*(y+145.616))<36 and 8.91<abs(.78253*(x+163.92)+.6226*(y+145.616))<9.1:continue
   m=R.choice(trims)
   if north_domain.inside((x+u)*.5,(y+v)*.5):continue
   if -369<x<-320 and 114<y<151:
    station,offset=parkbed.local([(x+u)*.5,(y+v)*.5])
    if -10.4<station<19.74 and abs(offset-row_public.track(station))<1.067:continue
   if L<=1.01:along((x,y,z+.038),(u,v,w+.038),.197,.152,m)
   else:face([(x,y,z-.12),(u,v,w-.12),(u,v,w+.135),(x,y,z+.135)],m)
 setgroup('01  /  Terrain & streets','White lines • junctions and stopping restrictions')
 # Legacy western end, away from the controlled survey area.
 for s in range(-170,-95,7):
  if -159<s<-3:band(s,s+3.15,0,.099,white)
 for side in (-1,1):
  for d in (4.1,4.29):band(-182,-92,d*side,.074,yellow)
 for s,j in [(-183,-1),(-177,1)]:
  band(s,s+.26,j*2.12,4.2,white)
  for d in np.arange(-3.8,4.2,.74):band(-180+j*1.67,-180+j*1.87,d,.145,white)
 import road_paint
 road_paint.plan()
 import park_mark
 park_mark.build()
 # Cast metal gully grates with longitudinal slots, repairs and offset utility covers
 setgroup('01  /  Terrain & streets','Gullies • ironwork • inspection covers')
 import street_drains as drains
 for a in range(-150,350,21):
  s=a+R.randint(0,3);side=R.choice([1,-1]);d=side*3.82
  if s>84.5:continue
  survey=-92<=s<=84.5
  if not survey:
   v=drop(interp(s,d,.001),-.008);p=interp(s-1,d);q=interp(s+1,d)
   with frame(*v,atan2(q[1]-p[1],q[0]-p[0]),-atan2(q[2]-p[2],2)):
    box(0,0,0,.62,.4,.02,grate);box(0,0,.011,.54,.32,.012,low)
    for t in range(13):box(.04*(t-6),0,.018,.017,.327,.012,iron)
  if R.random()<.62:
   lid={-87:(-81,1.413),-43:(-37.46,-.62),-23:(-18.12,1.83),0:(6.04,1.27),20:(26.01,1.31)}.get(s,(s+6,side*.84))
   if survey:
    drains.circle(*lid)
   else:
    with frame(*drop(interp(*lid,.001),-.008),atan2(q[1]-p[1],q[0]-p[0]),-atan2(q[2]-p[2],2)):
     cyl(0,0,.001,.36,.013,low,28);cyl(0,0,.01,.335,.015,grate,28)
     for a in range(-6,7):
      box(0,a*.044,.022,2*sqrt(.312**2-(a*.044)**2),.012,.007,iron)
 drains.build()
 import park_cross
 park_cross.build()
 bridge()
 row_public.build()

def bridge():
 import viaduct
 viaduct.build()
