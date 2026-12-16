"""Bristol context. Roof ridges sampled from the LiDAR, articulated elevations on the approaches."""
from kit import *
# These parcels have custom geometry under terrace or wills. Consume their
# seeded generic geometry in the same order, then discard it *before* the
# scene-level flush. The sign queue survives a mesh flush and is separate.
import orchard,orchard_court
MODELED_CONTEXT=orchard.IDS | orchard_court.IDS | {190054111,1266944362,277784373,277783072,656842957,186310131,
                 186310103,377768961,186310152,186310098,186310056,
                 175420187,483814489,
                 511355829,511355830,511355831,511355832,1308339941,1308339942,435067907,
                 292008220,292008227,329050809,380874331,380874326,
                 289453760,468150399,289453747}
import north_domain
import george_city
from triangle_berkeley import GARAGE
MODELED_CONTEXT=MODELED_CONTEXT | north_domain.plots() | george_city.IDS | GARAGE
def build():
 R=random.Random(1511)
 excluded=set(map(int,open(os.path.join(base,'terrace_ids.txt'))))|{4309554,48937931,94482854,208691396,175488941,175488942,36990873,22751075,22751064,409874795,22751061}
 wall=[mat('Context | Bath '+str(i),c,k) for i,(c,k) in enumerate([('A48B72','stone'),('CAB697','stone'),('CBB697','render'),('D0C1AB','render'),('C8B997','stone'),('BFB4A2','render'),('A57A60','brick'),('916553','brick'),('906454','brick'),('8C7767','render'),('CABDA0','render'),('CDC4B6','paint'),('866359','brick')])]
 rf=[mat('Lead & slate '+str(i),c,'slate') for i,c in enumerate(['47494D','4D4F50','534E4D','724E43','565352','534546'])]
 s=mat('Architectural edging','D3C1A2','trim'); black=mat('Eaves','433D39','iron');white=mat('Satin frames','D7D0C5','paint')
 win=[mat('Surrounds | '+str(i),c,'window') for i,c in enumerate(['293336','414442','3F4648','4E5250','403735'])]
 pot=mat('Terracotta chimney','925B42','brick');green=mat('Estate shop','253C37','paint')
 rec=[]
 for b in city['buildings']:
  tag=b['tags'];i=b['id'];pts=b['pts']
  if i in excluded or tag.get('building') in ('no','roof','ruins','construction','bridge') or tag.get('parent'):continue
  x=sum(p[0] for p in pts)/len(pts);y=sum(p[1] for p in pts)/len(pts)
  if x< -879 or x>405 or y< -494 or y>522:continue
  road=min(nearprof(x,y,city['park'])[0],nearprof(x,y,city['college'])[0])
  z=roadheight(x,y) if road<13 else b['z']
  area=sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(pts,pts[1:]+pts[:1]))*.5
  if abs(area)<3:continue
  if area<0:pts=pts[::-1]
  try:floors=int(float(tag.get('building:levels',0)))
  except:floors=0
  h=b['eave']-z
  if h<3.5 or h<2.4*floors or h>80:h=(floors or (R.choice([2,3,3,4]) if abs(area)>42 else 1))*3.35
  if i==22751061:h=21
  top=z+h;rp=min(4.8,max(.04,b['ridge']-top))
  if not floors:floors=max(1,round((h-.5)/3.45))
  floors=min(floors,16)
  near=road<67 or (road<115 and (y>70 or y< -90)) or i==22751061
  mid=road<170 or h>27 or (x>-40 and y<-220)
  modern=h>=24 or (abs(area)>650 and R.random()<.43)
  m=R.choice(wall) if not modern else R.choice(wall[7:])
  if i==22751061:m=wall[1]
  if tag.get('building:material')=='brick':m=wall[6]
  if tag.get('building:material')=='stone':m=wall[1]
  ro=R.choice(rf)
  if near or i in MODELED_CONTEXT:setgroup('05  /  Backstreets',str(i)+'  '+tag.get('name',tag.get('addr:street','Rear elevation'))[:32])
  else:setgroup('06  /  Bristol • 1.3 km',f'Massing   E{int(x//100)}  N{int(y//100)}')
  edges=[(dist(a,b),a,b) for a,b in zip(pts,pts[1:]+pts[:1])]
  prism(pts,min(z-3,min(ground(*p) for p in pts)-1.21),top,m)
  # Roof skin and ridge for regular plots. Place chimneys at party walls.
  face([(u,v,top+.028) for u,v in pts],ro)
  w,a,b=max(edges);ang=atan2(b[1]-a[1],b[0]-a[0]);cs=cos(ang);sn=sin(ang)
  U=[cx*cs+cy*sn for cx,cy in pts];V=[cy*cs-cx*sn for cx,cy in pts]
  W=max(U)-min(U);H=max(V)-min(V);u0=(min(U)+max(U))/2;v0=(min(V)+max(V))/2
  with frame(cs*u0-sn*v0,sn*u0+cs*v0,top,ang):
   if abs(area)>.84*W*H and not modern and rp>.55:
    a=W/2+.1;g=H/2+.1;h2=min(rp,.63*min(W,H));L=max(.12,a-.55*g)
    mesh([(-a,-g,.025),(a,-g,.025),(a,g,.025),(-a,g,.025),(-L,0,h2),(L,0,h2)],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],ro)
    if near:box(0,0,h2,2*L,.16,.14,black)
    if (near or mid) and min(W,H)>3.8:
     for sign in [-1,1]:
      bx=sign*(a-.89);box(bx,0,h2*.5+.33,.73,1.19,h2+.76,wall[7])
      if near:
       box(bx,0,h2+.75,.81,1.35,.16,s)
       for iy in range(3):cyl(bx,(iy-1)*.4,h2+1.09,.14,.57,pot,9,.108)
   elif abs(area)>150:
    for j in range(2 if near else 1):
     box((j-.5)*W*.195,0,.05+rp*.17,min(4,W*.14),min(4,H*.24),.15+rp*.34,ro)
  if not near and not mid and R.random()<.64:
   if i in MODELED_CONTEXT:
    import kit
    kit._blocks.pop(kit._current,None)
   continue
  for w,a,b in edges:
   if w<1.54 or w>140:continue
   yaw=atan2(b[1]-a[1],b[0]-a[0])
   mx,my=(a[0]+b[0])*.5,(a[1]+b[1])*.5
   gaze=min(nearprof(mx,my,city['park'])[0],nearprof(mx,my,city['college'])[0])
   full=near and (gaze<54 or i==22751061 or (gaze<90 and R.random()<.39))
   if gaze>190 and w<4.5:continue
   z0=min(roadheight(mx,my) if gaze<13 else ground(mx,my),top-2.95)
   fl=min(floors,max(1,round((top-z0)/2.73)))
   n=max(1,min(40,round(w/(2.98 if not modern else 2.24))))
   dh=(top-z0)/fl;dx=w/n;ww=min(1.7,dx*.56) if not modern else dx*.78
   with frame(*a,0,yaw):
    if near:
     box(w/2,-.066,top-.24,w+.15,.22,.27,s)
     box(w/2,-.059,top-.008,w+.25,.31,.11,black)
     if full:
      box(w/2,-.09,z0+.23,w,.18,.47,s)
      box(w/2,-.105,z0+dh,w,.27,.23,s)
      cyl(.21,-.138,(top+z0)*.5,.065,top-z0,black,7)
    if fl>1 and gaze>142 and not mid:fl=min(fl,5);dh=(top-z0)/fl
    trade=full and gaze<32 and w>3.25 and fl>1 and not modern and i!=22751061
    for l in range(fl):
     vz=z0+(l+.485)*dh;wh=min(2.18,dh*.57)
     if l==0 and trade:
      box(w/2,-.093,z0+dh*.47,w,.21,dh*.98,green)
      if tag.get('name'):label(tag['name'].upper(),w/2,-.22,z0+dh*.84,.35,white,0,w-.42)
      for j in range(n):box((j+.5)*dx,-.19,z0+dh*.395,dx*.87,.067,dh*.68,R.choice(win))
      continue
     for j in range(n):
      cx=(j+.5)*dx;wm=R.choice(win)
      if not near:
       face([(cx-ww/2,-.06,vz-wh/2),(cx+ww/2,-.06,vz-wh/2),(cx+ww/2,-.06,vz+wh/2),(cx-ww/2,-.06,vz+wh/2)],wm)
      else:
       box(cx,-.044,vz,ww,.096,wh,wm)
       box(cx,-.094,vz-wh*.5,ww+.23,.22,.12,s)
       if full:
        for k in [-1,1]:box(cx+k*ww*.5,-.081,vz,.093,.131,wh+.13,s)
        box(cx,-.115,vz+wh*.5,ww+.26,.22,.175,s)
        box(cx,-.11,vz,.043,.063,wh,white)
        box(cx,-.11,vz,ww,.063,.072,white)
        if i==22751061:
         for k in [-1,1]:box(cx+k*ww*.5,-.125,vz,.21,.24,wh+.33,s)
  if i==296347561:
   import kit
   # The upper storeys of 40 bridge this plot. The corridor remains open.
   kit._blocks.pop(kit._current)
  if i==292008228:
   # Keep the seeded sequence for all other houses, replacing only this
   # uncommitted batch before the meshes are flushed.
   import kit,frogmore
   kit._blocks.pop(kit._current)
   frogmore.gable(pts if area>0 else pts[::-1])
  if i in MODELED_CONTEXT or i==380874334:
   import kit
   key=kit._current
   assert key[0]=='05  /  Backstreets' and key[1].startswith(str(i)+'  '),key
   kit._blocks.pop(key,None)
   kit._text[:]=[row for row in kit._text if row[0]!=key]
   if i==380874334:
    import frogmore_front
    frogmore_front.build()
  rec.append(i)
 import frog_shops
 frog_shops.build()
 import unity_college
 unity_college.build()
 orchard.build()
 orchard_court.build()
 george_city.build()
 # Cabot Tower landmark on Brandon Hill
 setgroup('06  /  Bristol • 1.3 km','Cabot Tower  /  Brandon Hill')
 with frame(-567.7,-42.1,78.75,.65):
  box(0,0,10.35,5.8,5.8,23,wall[7])
  for k in range(4):
   with frame(0,0,0,k*pi/2):
    for j in range(5):box(0,-2.94,3+j*3.65,.78,.24,1.52,black)
    for x in (-2,0,2):box(x,-2.4,24.2,.72,.72,4.92,wall[7])
    cyl(2.7,-2.7,13.4,.55,27.4,wall[7],8)
    cyl(2.7,-2.7,27,.61,2.6,s,8,.04)
    for j in range(8):box(j*.71-2.5,-2.94,22.61,.17,.18,1.28,black)
  for z in [7,14,20,21.87,26.5]:box(0,0,z,6.45,6.45,.46,s)
  cyl(0,0,29.1,3.85,5.35,rf[1],4,.04)
  beam((0,0,31),(0,0,33.5),.072,black)
