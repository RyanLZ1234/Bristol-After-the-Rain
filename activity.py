"""A moment after the rain. Static, independently editable street actors."""
from kit import *
import north_domain
from scene import xyz
from streetlife import prop
from vehicles import vehicle,wheel_layout
from mathutils.bvhtree import BVHTree
def build():
 R=random.Random(273)
 import parkbed
 src=parkbed.land()
 def tree(ids):
  v=[];f=[]
  for k in ids:
   f.extend((src[k+'F']+len(v)).tolist());v.extend(src[k+'V'].tolist())
  return BVHTree.FromPolygons(v,f,all_triangles=True)
 street=tree(['asphalt','deck']);foot=tree(['concrete','paving','college','deckside','grass'])
 def hit(x,y,t=foot):
  p=t.ray_cast(Vector((x,y,140)),Vector((0,0,-1)),170)[0]
  return p.z if p else None
 def path(s,d):
  ps=city['park'] if s>=0 else city['college']
  j=min(len(ps)-2,int(abs(s)));a,b=ps[j:j+2];t=atan2(b[1]-a[1],b[0]-a[0])+(pi if s<0 else 0)
  f=min(1,abs(s)-j)
  return a[0]+sin(t)*d+f*(b[0]-a[0]),a[1]-cos(t)*d+f*(b[1]-a[1]),t
 def parked(x,y,t,category,i,base=street):
  size=2.84 if category=='bus' else 1.38
  h=[hit(x+cos(t)*l,y+sin(t)*l,base) for l in (-size,size,0)]
  if any(k==None for k in h):return
  a,b,z=h
  if abs(a-b)>size*.32:return
  rear,fore,w,rad=wheel_layout(category,i)
  offset=w-.046-.295*rad
  contacts=[(u,sy*offset) for u in (rear,fore) for sy in (1,-1)]
  # Fit a plane to the four wheel tracks, with residuals for suspension.
  # A second iteration accounts for pitch shortening the plan wheelbase.
  slope=(b-a)/(2*size);roll=0.
  for _ in range(2):
   T=Euler((roll,-atan(slope),t),'XYZ').to_matrix()
   xyzs=[T@Vector((u,v,0)) for u,v in contacts]
   h=[hit(x+p.x,y+p.y,base) for p in xyzs]
   if any(e is None for e in h):return
   rows=np.asarray([[1,p.x,p.y] for p in xyzs])
   Z,gx,gy=np.linalg.lstsq(rows,np.asarray(h),rcond=None)[0]
   slope=gx*cos(t)+gy*sin(t)
   roll=atan((-gx*sin(t)+gy*cos(t))/sqrt(1+slope*slope))
  travel={(int(u>0),int(copysign(1,v))):float(np.clip(e-Z-p.z,-.067,.067))
      for (u,v),p,e in zip(contacts,xyzs,h)}
  vehicle(x,y,float(Z)+.009,t,category,i,float(slope),roll,travel)
 def veh(s,d,i,category='car',fw=None):
  x,y,t=path(s,d)
  parked(x,y,t+(0 if (d<0 if fw==None else fw) else pi),category,i)
 # Left-hand traffic, vehicles pulled back from crossings and camera positions
 # Keep the approved College Green bus registration, plus a walking
 # envelope beside mirrors on both sides of the continuous camera line.
 moving=[(-163,1.943,'suv'),(-134,-1.915,'car'),(-116,-2.088,'bus'),(-69,1.941,'taxi'),
         (7.75,-2.046,'bus'),(92.583,1.867,'car'),(155,2.075,'bus'),(103,-1.933,'taxi'),
         (142,1.894,'car'),(163,-1.88,'car'),(208,2.018,'van'),(218,-1.944,'suv'),
         (262.744,1.901,'car'),(274,-2.087,'bus'),(314,-1.86,'car'),(338,1.925,'taxi'),
         (351,-1.559,'car'),(346.772,1.865,'suv')]
 for i,(s,d,k) in enumerate(moving):veh(s,d,i,k)
 # Keep the order of the asset IDs and colours. Leave the drop-off outside
 # the music shop clear and keep the front of the Folk House passage open.
 # Stations are metres along the measured Park Street centreline.
 bays=[70.64,78,91,-267.149,215.227,97,198.79,243.21,159.479,
       204.387,209.974,220.885,226.474,249.053,254.506,260.189,266.017,
       305,311,322,328,335]
 left=[218,212.42,226,250.218,255.854,261.457]
 for i,(s,d) in enumerate([(abs(u),1 if u>0 else -1) for u in bays]+[(u,-1) for u in left]):
  deviation=R.uniform(-.068,.053);model=R.choice(['car','car','suv','van','car'])
  if s<85:veh(s,(4.826+deviation)*d,30+i,model)
  elif d>0:
   # The eastern parking spaces stop short of the night rank and the
   # cycle extension. Compensate for the locally shifted OSM spine.
   from park_grade import EAST,interpolate,loc
   lane=interpolate(EAST,s)-loc(*path(s,0)[:2])[1]-1.057
   veh(s,lane+deviation,30+i,model)
  elif i==len(bays)+2:
   # The one short-stay delivery photographed by Rip Curl. No invented
   # row of parked cars on the restricted western shoulder.
   veh(237.18,-3.348,30+i,'van')
 for s,i,k,d in [(-46.18,22,'car',3.45),(-41.32,26,'suv',3.403),(-36.07,27,'car',3.436),(-31.29,30,'van',3.347)]:veh(s,d,i,k,True)
 idx=106
 for r in city['roads']:
  n=r['tags'].get('name')
  if n not in ["Queen's Road","Park Row","Charlotte Street","Great George Street","Park Street Avenue","Unity Street","Frogmore Street","Saint George's Road","Park Place","Deanery Road","Canons Road","Berkeley Square","College Street","Woodland Road","Anchor Road","St George's Road","Orchard Street"]:continue
  for a,b in zip(r['pts'],r['pts'][1:]):
   L=dist(a,b);t=atan2(b[1]-a[1],b[0]-a[0])
   if L<14:continue
   for s in np.arange(R.uniform(7,12),L-5,R.uniform(12,26)):
    d=R.choice([-1,1]);u,v=a[0]+s*cos(t)+1.32*d*sin(t),a[1]+s*sin(t)-1.32*d*cos(t)
    idx+=1
    if idx>166:break
    kind=R.choice(['car','car','van','taxi','suv'])
    if n not in ('Unity Street','Great George Street') and not north_domain.inside(u,v):parked(u,v,t+(0 if d<0 else pi),kind,idx)
 import george_lease
 george_lease.actors(parked)
 # The forecourt on Charlotte Street South is paved at footway level.
 import george_grade as gg
 parked(*gg.xy(163.356,53.746),gg.theta+pi-.017,'car',3847,foot)
 import unity_lane
 unity_lane.actors(parked)
 import row_public
 row_public.actors(parked)
 flush()
 occ=[];j=0
 import streetv2
 streetv2.build(path,hit,occ)
 def obj(x,y,t,k,i=None,w=.65):
  nonlocal j
  z=hit(x,y)
  if z is None:return False
  j+=1
  prop(x,y,z,t,k,j if i==None else i)
  occ.append((x,y,w))
  return True
 def p(s,d,k,theta=0,i=None,w=.7):
  x,y,t=path(s,d)
  return obj(x,y,t+(0 if d<0 else pi)+theta,k,i,w)
 # The register's point is a NaPTAN boarding reference. Column and glazing
 # positions reflect each shelter footprint and side of travel.
 import college_stops
 for code in ('P1','P2'):
  station,offset,pitch,count=college_stops.STOPS[code]
  import street_assets
  x,y,z,a=street_assets.mount(station,offset)
  a+=pi if offset>0 else 0
  j+=1
  prop(x,y,z,a,'shelter',j)
  j+=1 # Keep later furniture seeds stable after integrating the roof flags.
  for h in range(2*count+1):
   f=.5*pitch*(h-count)
   occ.append((x+f*cos(a),y+f*sin(a),.941))
 for s,d,k in [(7.663,-6.996,'bin'),(48,-5.41,'bollard'),(57,-5.39,'bin'),(74,-5.3,'bollard'),(108,6.68,'board'),(154,7.14,'parking'),(171,-6.3,'bin'),(189,6.44,'lamp'),(223,7.32,'board'),(278,-5.32,'parking'),(308,-5.43,'bike'),(332,-5.78,'zone'),(347,5.76,'zone'),(-168,6.62,'bike'),(-112,5.18,'lamp'),(6.15,-8.036,'pendant'),(-70,5.34,'bin'),(-114,-5.8,'bench'),(-69,-5.69,'bench'),(-45,-6.91,'bench')]:
  p(s,d,k,0 if k not in ('zone','board') else pi*.48)
 street_assets.bridge(occ)
 for s in [-174]:
  for side in [-1,1]:
   x,y,t=path(s-2*side,side*5.08)
   obj(x,y,t+pi/2*side,'signal',i=2*s+400+int(side==1))
   p(s+side*2,side*5.17,'crossing')
   p(s+side*3.6,side*5.21,'bollard')
 for s in [5.6,7.7,9.8,11.9]:
  p(s,5.17,'bollard')
 for x,y,k,name,ref,num,shelt in json.load(open(os.path.join(base,'sl_positions.json'),encoding='utf8')):
  park,_,ks=nearprof(x,y,city['park']);cg,_,cs=nearprof(x,y,city['college'])
  s=ks if park<cg else -cs
  cx,cy,t=path(s,0);d=(x-cx)*sin(t)-(y-cy)*cos(t)
  k={'street_lamp':'lamp','waste_basket':'bin','bicycle_parking':'bike','bus_stop':'busstop','bench':'bench','bollard':'bollard'}.get(k)
  if any(hypot(x-u,y-v)<w+.88 for u,v,w in occ[:11]):continue
  if not k or k=='busstop' and s<360 or any(hypot(x-u,y-v)<1.4 for u,v,w in occ):continue
  # The court and campus have individually surveyed replacements. Reserve
  # each OSM point so later placement and actor indices remain reproducible.
  if row_public.replaces(x,y,k):
   if hit(x,y) is not None:
    j+=1;occ.append((x,y,.65))
   continue
  if min(park,cg)<11 and 0<s<362:
   if k=='bench' and s>340:continue
   if k=='bollard' and 1.23<s<2.6 and d<0:continue
   if abs(d)<5.11:d=copysign(5.16,d)
   if 195<s<274 and abs(d)<6.5:d=copysign(6.64,d)
   if 66<s<339 and d>0:d=max(6.5,d)
   x,y,t=path(s,d)
  if s>377:t=-.33;d=-1 if y>176 else 1
  obj(x,y,t+(0 if d<0 else pi),k)
 import park_festoon
 park_festoon.build()
 for x,y in [(-156.2,-237.1),(-189.7,-248.2),(-145.4,-230.5),(-108.4,-229.3),(-152,-216),(-151.1,-216.36),(-152.5,-213.6),(-160.3,-219),(-159,-219.44),(-161.15,-219.4),(-178,-235),(-178.5,-237.6),(-106,-243.5)]:
  obj(x,y,R.uniform(0,tau),'gull')
 for i in range(7):
  prop(-264+R.uniform(-26,24),-21+R.uniform(-53,1),R.uniform(45,62),R.uniform(-.6,.45),'flying',i)
 flush()
 # Pedestrian clusters with collision clearances around seats, stops, and each other
 walkers=0
 for s,d in [(-22,-5.77),(-24,-6.6),(-15.5,-5.7),(9,-5.64),(27,5.6),(31,-6.54),(38,5.55),(47,6.62),(49,6.06),(55,6.4),(67,7.4),(69,7.36),(93,-5.49),(89,-5.6),(57,-6.2)]+[(R.uniform(-181,361),R.choice([-1,1])*R.uniform(5,7.33)) for i in range(158)]:
  if -31<s<6 and s>-14 and d>0:continue
  if (171<s<187 or 281<s<299) and abs(d)<7.4:continue
  if (56<s<91 and d< -5.45):continue
  if (d>0 and 65<s<344 or d<0 and 197<s<273) and abs(d)<6.45:d=copysign(R.uniform(6.5,7.36),d)
  x,y,t=path(s,d)
  if any(hypot(x-u,y-v)<w+.38 for u,v,w in occ):continue
  if any(hypot(x-xyz(a,b)[0],y-xyz(a,b)[1])<3.35 for a,b in [(-96,-6),(75,-5.88),(32,5.43),(285,-4.95),(216,-5.41)]):continue
  h=hit(x,y)
  if h is None or abs(h-roadheight(x,y))>.34:continue
  k='umbrella' if R.random()<.215 else 'person'
  obj(x,y,t+R.uniform(-.23,.23)+R.choice([0,pi]),k,walkers,.58 if k=='umbrella' else .37)
  walkers+=1
 for x,y,u,v in [(-144,-214,-162,-233),(-200,-263,-139,-246),(-94,-222,-156,-170),(-438,181,-402,173),(-395,162,-368,168),(-127,-271,-202,-281)]:
  for t in range(6):
   s=R.random();a=x+(u-x)*s;b=y+(v-y)*s
   if any(hypot(a-x1,b-y1)<1.23 for x1,y1,_ in occ):continue
   obj(a,b,atan2(v-y,u-x)+R.choice([0,pi]),R.choice(['person','person','umbrella']),walkers);walkers+=1
 row_public.people(obj)
 print('Walkers and groups:',walkers,'plus Park Row',flush=True)
