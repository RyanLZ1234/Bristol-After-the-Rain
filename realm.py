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
  mesh(v.tolist(),surf[name+'F'].tolist(),mat(name+'  /  weathered',col,k))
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
 for seg in parkbed.kerbs():
  for a,b in zip(seg,seg[1:]):
   x,y,z=a;u,v,w=b;L=hypot(u-x,v-y)
   if L<.014:continue
   if 23<(-.6226*(x+163.92)+.78253*(y+145.616))<36 and 8.91<abs(.78253*(x+163.92)+.6226*(y+145.616))<9.1:continue
   m=R.choice(trims)
   if -369<x<-320 and 114<y<151:
    station,offset=parkbed.local([(x+u)*.5,(y+v)*.5])
    if -10.4<station<19.74 and abs(offset-row_public.track(station))<1.067:continue
   if L<=1.01:along((x,y,z+.038),(u,v,w+.038),.197,.152,m)
   else:face([(x,y,z-.12),(u,v,w-.12),(u,v,w+.135),(x,y,z+.135)],m)
 setgroup('01  /  Terrain & streets','White lines • junctions and stopping restrictions')
 # Temporary outer stretches, replaced in following verified stages.
 for s in list(range(-170,-95,7))+list(range(40,166,8))+list(range(191,281,8))+list(range(300,351,8)):
  if 30<s<350 or -159<s<-3:band(s,s+3.15,0,.099,white)
 for s,t in [(-182,-92),(33,64),(115,125),(168,174),(186,192),(232,238),(273,282),(297,299),(342,358)]:
  for side in (-1,1):
   if side<0 and s in [115,168,273]:continue
   for d in [4.1,4.29]:band(s,t,d*side,.074,yellow)
 for side in (-1,1):
  for a,b in ([(68,112),(128,162),(196,229),(240,269),(301,339)] if side==1 else [(201,231),(247,270)]):
   for s in range(a,b,2):band(s,s+.53,side*3.76,.082,white)
   for s in (a,b):band(s,s+.075,side*4.81,2.08,white)
 for a in [374,-180]:
  for s,j in [(a-3,-1),(a+3,1)]:
   band(s,s+.26,j*2.12,4.2,white)
   for d in np.arange(-3.8,4.2,.74):band(a+j*1.67,a+j*1.87,d,.145,white)
 band(33,48,3.78,.158,yellow)
 for y0 in (33,48):band(y0,y0+.123,2.55,2.61,white)
 for t in range(33,48,2):band(t,t+.85,1.32,.16,yellow)
 import road_paint
 road_paint.plan()
 # Cast metal gully grates with longitudinal slots, repairs and offset utility covers
 setgroup('01  /  Terrain & streets','Gullies • ironwork • inspection covers')
 from road_skin import edge
 for a in range(-150,350,21):
  s=a+R.randint(0,3);side=R.choice([1,-1]);d=side*3.82
  # Drain at the foot of the kerb. Keep covers out of the crossing throat,
  # its tactile approaches, the ends of legends and side street returns.
  hole=s
  if -92<=s<33:
   s={-87:-82,-66:-69,-43:-47,-23:-23,0:8,20:23}.get(s,s)
   d=edge(s,side)-side*.309
  v=drop(interp(s,d,.001),-.008);p=interp(s-1,d);q=interp(s+1,d)
  with frame(*v,atan2(q[1]-p[1],q[0]-p[0]),-atan2(q[2]-p[2],2)):
   box(0,0,0,.62,.4,.02,grate);box(0,0,.011,.54,.32,.012,low)
   for t in range(13):box(.04*(t-6),0,.018,.017,.327,.012,iron)
  if R.random()<.62:
   lid={-87:(-81,1.413),-43:(-37.46,-.62),-23:(-18.12,1.83),0:(6.04,1.27),20:(26.01,1.31)}.get(hole,(hole+6,side*.84))
   with frame(*drop(interp(*lid,.001),-.008),atan2(q[1]-p[1],q[0]-p[0]),-atan2(q[2]-p[2],2)):
    cyl(0,0,.001,.36,.013,low,28);cyl(0,0,.01,.335,.015,grate,28)
    for a in range(-6,7):
     box(0,a*.044,.022,2*sqrt(.312**2-(a*.044)**2),.012,.007,iron)
 bridge()
 row_public.build()

def bridge():
 setgroup('02  /  Frogmore crossing','1871  |  iron viaduct • spans')
 iron=mat('Rail  /  midnight enamel','263235','iron')
 rib=mat('Rail  /  weathered','494942','metal')
 rust=mat('Joint oxide','75462F','rust')
 rock=mat('Pennant rubble','726960','stone');floor=mat('Steps  /  sandstone','988E7F','trim')
 yaw=atan2(.78253,-.6226)
 with frame(-163.92,-145.616,0,yaw):
  def h(s):return 18.397+.0278*(s-30)
  for a,b in [(16,24.36),(35.56,43.39)]:
   box((a+b)/2,0,(h(a)-.14+9)/2,b-a,17.96,h(a)-.14-9,rock)
   for side in [-1,1]:
    for i in range(6):
     box((a+b)/2,side*8.995,13.1+i*.78,b-a,.14,.123,rock)
  with frame(30,0,h(30),0,-.02779):
   box(0,0,-.23,27.08,18.12,.413,iron)
   for d in range(-8,9,2):
    box(0,d,-.534,12.6,.146,.47,rib)
    for zz in [-.785,-.36]:box(0,d,zz,12.6,.354,.083,iron)
   for x in range(-5,6):
    box(x,0,-.563,.125,17.84,.287,iron)
   for side in [-1,1]:
    for d in [side*9,side*8.08]:
     box(.1,d,-.255,20,.176,.756,iron)
     for zv in [-.66,-.14,.105]:box(.1,d,zv,20,.245,.076,rib)
    for n in range(-9,10):
     beam((n,side*7.4,-1.044),(n,side*8.97,-.221),.097,iron)
     for j in range(4):sphere(n+.22*j,side*9.115,-.36,.043,.031,.043,rust,6,4)
    # 1871 overlapping circular cast balustrades
    with frame(0,side*8.39,.104):
     for end in [-1,1]:
      box(end*9.9,0,.53,.62,.75,1.21,rock)
      box(end*9.9,0,1.19,.77,.89,.157,floor)
     for j in range(13):
      x=(j-6)*1.58
      box(x,0,.593,.115,.135,1.22,iron)
      for z in [.12,.23,.93,1.04]:box(x,0,z,.154,.172,.065,rib)
      sphere(x,0,1.253,.096,.096,.134,iron,9,6)
     for z in [.13,1.06,1.18]:box(0,0,z,19.3,.129,.067,iron)
     # Rosettes in the pierced upper rail, repeated diamonds just below it.
     ivory=mat('Bridge • enamel flowers','DED8C6','paint')
     for j in range(13):
      x=(j-6)*1.58
      for o in [-.089,.089]:
       for k in range(6):
        a=tau*k/6
        sphere(x+.039*cos(a),o,.966+.039*sin(a),.023,.009,.022,ivory,7,4)
       sphere(x,o,.966,.018,.015,.018,rust,7,4)
     for n in range(132):
      u=(n-66)*.143
      for z in [.223,.972]:
       for sign in [-1,1]:beam((u,0,z+sign*.061),(u+.143,0,z-sign*.061),.018,iron,5)
     for z in [.041,.306,.882,1.125]:
      box(0,0,z,19.17,.112,.04,iron)
     for j in range(36):
      x=(j-17.5)*.525
      for r in [.391]:
       pts=[(x+r*cos(tau*k/18),0,.596+r*sin(tau*k/18)) for k in range(18)]
       for a,b in zip(pts,pts[1:]+pts[:1]):beam(a,b,.038,iron,6)
  # Open side retaining cheeks, stairs from bridge ends
  for side in [-1,1]:
   for a,b in [(9.5,23.75),(36,50.)]:
    box((a+b)/2,side*8.83,14.7,b-a,.36,6.24,rock)
  def flight(s1,d1,s2,d2,z1,z2,n):
   yaw=atan2(d2-d1,s2-s1);L=hypot(s2-s1,d2-d1);q=L/n
   with frame(s1,d1,z1,yaw):
    for j in range(n):
     z=(z2-z1)*(j+.5)/n
     box((j+.5)*q,0,z-.134,q+.021,1.67,.268,floor)
     box((j+.5)*q,0,z-1.14,q+.006,1.58,2.10,rock)
     box((j+1)*q-.022,0,z-.031,.059,1.656,.044,rib)
     for side in [-1,1]:
      if not j%2:
       box(j*q,.774*side,z+.45,.046,.056,.963,iron)
       box(j*q,.774*side,z+.12,.075,.091,.084,rust)
    for side in [-1,1]:
     box(L,.774*side,z2-z1+.451,.054,.059,1.007,iron)
     sphere(L,.774*side,z2-z1+.974,.069,.069,.094,iron,8,5)
     beam((0,.774*side,.93),(L,.774*side,z2-z1+.93),.042,iron)
     beam((0,.774*side,-.17),(L,.774*side,z2-z1-.17),.21,rock,6)
  flight(40.8,-8.2,40.8,-14.3,18.79,15.32,20)
  flight(40.8,-14.3,34.3,-14.3,15.32,12.49,18)
  flight(19,8.1,19,15.4,18.21,16.03,16)
  flight(19,15.4,21.7,15.4,16.03,16.03,2)
  flight(21.7,15.4,21.7,9.7,16.03,13.39,16)


  # Landings over the break between the returns and newel posts.
  for x,y,z in [(40.8,-14.30,15.32),(19,15.4,16.03),(21.7,15.40,16.03),(21.7,9.70,13.39),(34.03,-14.3,12.597)]:
   box(x,y,z-1.43,1.59,1.59,2.76,rock);box(x,y,z-.083,1.668,1.668,.145,floor)
  # Cast downpipes and corroded flange collars on the stone abutments.
  for side in (-1,1):
   for x in [23.592,36.472]:
    yy=side*9.132
    lo=12.77+yy*.047
    top=h(x)-.51
    cyl(x,yy,(top+lo)/2,.071,top-lo,rib,12)
    for j in range(5):
     z=lo+.31+j*.947
     cyl(x,yy,z,.097,.122,iron,12)
     cyl(x,yy,z+.063,.098,.016,rust,12)
     box(x,yy-side*.074,z,.303,.083,.056,rib)
  # The lights are recessed under the viaduct. The soffit still reads as a dark volume.
  white=mat('Frogmore  |  milky diffusers','FFD697','glow')
  for side in [-1,1]:
   for yy in [-5.3,.14,5.3]:
    x=30+side*4.35
    box(x,yy,17.419,.34,1.39,.169,iron);box(x,yy,17.321,.226,1.304,.051,white)
    for dy in [-.55,-.29,0,.29,.55]:box(x,yy+dy,17.283,.28,.022,.019,iron)
    data=bpy.data.lights.new('Soffit | protected lamp','POINT');data.energy=22;data.color=(1.,.744,.463);data.shadow_soft_size=.62
    ob=bpy.data.objects.new('Frogmore | underpass lighting',data);coll('02  /  Frogmore crossing').objects.link(ob)
    ob.location=(-163.92-.6226*x-.78253*yy,-145.616+.78253*x-.6226*yy,17.06)
