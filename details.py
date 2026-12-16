"""Finishing pass • hand-marked road paint, service repairs and additional joinery."""
from kit import *
from mathutils.bvhtree import BVHTree
from scene import xyz
from terrace_plan import TERRACE
def build():
 R=random.Random(9772)
 import parkbed
 src=parkbed.land()
 def surface(keys):
  v=[];f=[]
  for k in keys:
   f.extend((src[k+'F']+len(v)).tolist());v.extend(src[k+'V'].tolist())
  return BVHTree.FromPolygons(v,f,all_triangles=True)
 tar=surface(['asphalt','deck'])
 feet=surface(['college','paving','deckside','concrete'])
 def basepos(s,d):
  a=xyz(floor(s),d);b=xyz(ceil(s),d)
  return Vector(a).lerp(Vector(b),s%1)
 def locate(s,d,lift=.005,bv=tar):
  p=basepos(s,d);h=bv.ray_cast(p+Vector((0,0,1)),Vector((0,0,-1)),2.1)[0]
  if h==None:return None
  return h.x,h.y,h.z+lift
 white=mat('Timeworn road paint','D8D5CB','marking');amber=mat('Stop paint','CFAB55','marking')
 def slash(s,d,a,b,w,m):
  length=hypot(s-a,d-b)
  n=max(1,ceil(length/.27))
  dx=(a-s)*w*.5/length;dy=(b-d)*w*.5/length
  for j in range(n):
   vs=[locate(s+(a-s)*t+dy*u,d+(b-d)*t-dx*u) for t,u in [(j/n,1),(j/n,-1),((j+1)/n,-1),((j+1)/n,1)]]
   if all(z!=None for z in vs):face(vs,m)
 setgroup('01  /  Terrain & streets','Crossing approaches  |  thermoplastic')
 for s in [-174]:
  for sign in [-1,1]:
   for d in [-3.72,0,3.72]:
    for i in range(7 if s!=16 else 6):
     t=s+sign*(3.57+1.68*i)
     x=d+(-.24 if i%2 else .24)
     slash(t,x,t+sign*1.68,2*d-x,.098,white)
 import crossing_grade,foot_paving
 foot_paving.build()
 crossing_grade.build()
 for s,d in [(-168,-1)]:
  for n in [-1,1]:
   z=locate(s,n*5.11,.006,feet)
   if z is None:continue
   a=basepos(s-1,n*5.11);b=basepos(s+1,n*5.11)
   with frame(*z,atan2(b.y-a.y,b.x-a.x),-atan2(b.z-a.z,2)):
    for j in range(-3,4):
     for l in [-1,0,1]:
      m=mat('Red blister slab '+str((l+j)%3),['9C5548','AD6150','99534A'][(l+j)%3],'concrete')
      x=j*.4;y=l*.4;box(x,y,-.014,.395,.395,.046,m)
      for aa in range(-2,3):
       for bb in range(-2,3):
        cyl(x+aa*.075,y+bb*.075,.012,.015,.006,m,6,.013)

 for s,d,fw in [(-131,2.01,-1)]:
  slash(s,d,s+3*fw,d,.141,white)
  for k in [-1,1]:
   slash(s+3.02*fw,d,s+1.82*fw,d+.47*k,.134,white)
 # Pavement drains and cast GPO access hatches
 setgroup('01  /  Terrain & streets','Street covers  |  lead utility details')
 iron=mat('Weathered post box','48413B','iron');rim=mat('Concrete ring','827B70','concrete');silver=mat('Zinc edges','655F57','metal')
 for s in range(-156,351,13):
  d=R.choice([-1,1])*R.uniform(5.15,6.75);z=locate(s,d,.007,feet)
  if z is None or s>84:continue
  a,b=basepos(s-.5,d),basepos(s+.5,d)
  with frame(*z,atan2(b.y-a.y,b.x-a.x),-atan2(b.z-a.z,1)):
   box(0,0,-.03,.99,.55,.076,rim);box(0,0,.002,.914,.493,.026,iron)
   for k in [-1,1]:
    box(0,.234*k,.016,.88,.019,.013,silver)
    box(.435*k,0,.016,.02,.485,.013,silver)
   for j in range(-8,9):
    for k in range(-4,5):box(j*.047,k*.045,.019,.031,.014,.009,silver,.68*(-1)**k)
 # Ivy-coloured expansion joints and leaves caught by kerbs
 setgroup('Street | Furniture','Deposits  |  wet sycamore leaves')
 import windfall
 leaves=random.Random(924109)
 for s in range(-151,350,6):
  side=R.choice([-1,1])
  for k in range(R.randint(5,19)):
   v=locate(s+R.gauss(0,1.45),side*R.uniform(3.79,4.426),.00157)
   if v is None:continue
   size=R.uniform(.029,.061);a=R.uniform(-pi,pi)
   # Keep subsequent wires and signs on their previous deterministic seed.
   for _ in range(17):R.random()
   R.randrange(6)
   with frame(*v,a):windfall.plane(leaves,size,leaves.random()<.31)
 # Small fittings on returning elevations. No silhouettes on image planes.
 metal=mat('Iron  /  traditional fittings','383735','iron');zinc=mat('Copper salts','746956','rust')
 enamel=mat('Street name plates','E0D9CA','paint');letter=mat('Street lettering','171F29','paint')
 black=mat('Service cable','292622','rubber')
 red=mat('Red ceramic','8C4632','brick')
 setgroup('Street | Furniture','Old street signs & service wires')
 for i,(street,num,name,trade,hero,p) in TERRACE.items():
  if not hero:continue
  # Keep the sequence for every other plot. Services on these remodelled
  # fronts would otherwise hang in the pavement at the old OSM alignment.
  bespoke=i in (724180495,295034133,1379193377,160205288,352139899,263601063,292008217)
  (x,y),(u,v)=p[:2];a=atan2(v-y,u-x);w=hypot(u-x,v-y)
  z=roadheight((x+u)*.5,(y+v)*.5)+.132
  if i==292008217:
   x+=.782*.76;y+=.624*.76
  with frame(x,y,z,a):
   if i in (436318796,190054092,291696832,190054081,186312018,292008217):
    with frame(w-1.02,-.496,4.74):
     box(0,0,0,1.52,.065,.374,metal)
     box(0,-.034,0,1.474,.011,.326,enamel)
     label('PARK STREET' if street=='P' else 'COLLEGE GREEN',0,-.048,0,.236,letter,max_width=1.35,font='Narrow')
     for xx in (-.704,.704):sphere(xx,-.049,0,.016,.009,.016,zinc,6,4)
   if w<3.5:continue
   basez=R.uniform(4.55,4.81)
   for n in range(R.choice([0,1,1,2])):
    ht=basez-.051*n;curve=R.uniform(.036,.156)
    if bespoke:continue
    ps=[(j*w/10,-.235,ht-sin(j*pi/10)*curve) for j in range(11)]
    for t,f in zip(ps,ps[1:]):beam(t,f,.014,black,5)
    for j in [0,5,10]:box(ps[j][0],-.184,ps[j][2],.074,.163,.056,zinc)
   if R.random()<.48:
    at=R.choice([.261,w-.261])
    if not bespoke:
     box(at,-.257,basez,.323,.172,.377,metal)
     box(at,-.351,basez,.29,.039,.343,zinc)
     beam((at,-.28,basez),(at,-.28,basez+2.78),.021,metal,6)
   if R.random()<.31:
    pos=R.choice([.49,w-.5])
    if bespoke:continue
    beam((pos,-.18,4.77),(pos,-.61,4.76),.034,metal)
    sphere(pos,-.595,4.68,.109,.112,.103,black,10,6)
    cyl(pos,-.595,4.756,.137,.094,enamel)
