"""Small scale features matched at College Green and above Frogmore."""
from kit import *
def build(path,hit,occ):
 red=mat('Post Office  /  enamel','C31321','carpaint')
 deep=mat('Oxide in cast rebates','6E1214','paint')
 iron=mat('Post Office  /  shoe','202123','iron')
 lit=mat('Gilt crest','9C6033','metal')
 white=mat('Collection card','E7E2D8','paint')
 alloy=mat('Stainless cycle hoop','939B99','metal')
 dark=mat('Slot recess','131619','rubber')
 def post(x,y,yaw,pair,ref):
  z=hit(x,y)
  if z is None:return
  print('Mail',ref,x,y,z,flush=True)
  inset=.046 if pair else 0.
  if pair:
   control('Pillar box cap',x,y,z+1.36-inset)
   control('Pillar box base',x,y,z)
  occ.append((x,y,.68 if pair else .48))
  setgroup('08  /  Royal Mail',ref)
  with frame(x,y,z,yaw):
   u=.207 if pair else .0
   def oval(r,h,g,m,top=None):
    if pair:
     h-=inset if h>.6 else 0
     g-=inset if g>.6 else 0
     r*=.939
     if top:top*=.939
    n=20
    c=[(sign*u,pi*j/n+(0 if sign>0 else pi)) for sign in (1,-1) for j in range(n+1 if pair else n)]
    k=len(c)
    verts=[(a+sin(t)*b,-cos(t)*b,e) for b,e in [(r,h),(top or r,g)] for a,t in c]
    mesh(verts,[(j,(j+1)%k,k+(j+1)%k,k+j) for j in range(k)]+[tuple(range(k-1,-1,-1)),tuple(range(k,2*k))],m)
   for a in [(.287,-.088,.062,iron),(.273,.062,.305,iron),(.273,.305,.336,iron,.254),(.252,.335,1.245,red),(.261,1.203,1.223,deep),(.268,1.218,1.246,red),(.29,1.245,1.271,red,.304),(.302,1.272,1.305,red),(.278,1.305,1.342,red,.235),(.236,1.341,1.36,red,.024)]:oval(*a)
   if pair:
    # A blank raised tablet on each end of the oval. The collection
    # cards read from the paving, obliquely to the survey camera.
    for side in (-1,1):
     box(side*.432,0,1.114,.028,.311,.139,deep)
     box(side*.446,0,1.114,.014,.296,.122,red)
     for d in [-.13,.13]:
      sphere(side*.454,d,1.114,.004,.009,.009,lit,8,4)
     for j in range(7):
      y=sin(3.647*j)*.117
      sphere(side*(u+sqrt(.2369**2-y**2)),y,.395+.082*j,.004,.003+j%3*.002,.008,deep,5,3)
   for q in ([-u,u] if pair else [0.]):
    with frame(0,.014 if pair else 0,-inset):door(q)
 def door(q):
    box(q,-.248,.804,.352,.028,.815,deep);box(q,-.258,.803,.341,.023,.798,red)
    for b in [.5,.98]:cyl(q+.157,-.272,b,.012,.1,deep,10)
    box(q,-.275,1.103,.314,.035,.066,dark)
    box(q,-.286,1.154,.345,.075,.026,red);box(q,-.284,1.136,.323,.044,.011,deep)
    box(q,-.273,.884,.157,.013,.191,iron);box(q,-.282,.882,.142,.007,.175,white)
    for j in range(6):box(q,-.287,.928-.014*j,.096+(.015 if j%2 else 0),.003,.003,iron)
    box(q,-.287,.951,.138,.001,.014,red)
    label('E  II  R',q,-.274,.631,.059,deep,max_width=.22,font='Roman')
    label('ROYAL MAIL',q,-.274,.471,.032,deep,max_width=.242,font='Roman')
    for j in range(5):box(q+(j-2)*.019,-.273,.702,.011,.009,.019+.01*abs(j-2),deep)
    beam((q+.12,-.278,.799),(q+.12,-.291,.799),.012,lit)
 # Two door oval, its near end and right reveal visible in the photograph.
 x,y,t=path(-47.61,5.068)
 post(x,y,t-.491,True,'College Green  /  BS1 2405D + 2406D')
 for s,num in [(136.3,2404),(137.53,2403)]:
  x,y,t=path(s,6.52);post(x,y,t+pi,False,'Park Street  /  BS1 '+str(num))
 for s in [-49.91,-44.85,-43.78,-42.71,-41.64,-36.927,-35.804]:
  x,y,t=path(s,5.388 if s < -48 else 5.49);z=hit(x,y)
  if z==None:continue
  setgroup('08  /  Royal Mail','College Green  /  Sheffield stands')
  if s in (-43.78,-41.64):
   from streetlife import prop
   prop(x,y+.293,z,t+1.1,'bike',399 if s==-43.78 else 402)
   occ.append((x,y,.783))
   continue
  with frame(x,y,z,t+(.34 if s < -48 else 1.15)):
   pts=[(-.382,-.05),(-.382,.64)]+[(-.25-.132*cos(j*pi/16),.64+.132*sin(j*pi/16)) for j in range(1,9)]+[(.25+.132*cos(j*pi/16),.64+.132*sin(j*pi/16)) for j in range(8,-1,-1)]+[(.382,-.05)]
   for (a,b),(c,d) in zip(pts,pts[1:]):beam((a,0,b),(c,0,d),.026,alloy,10)
   for q in [-.382,.382]:cyl(q,0,.008,.051,.019,iron,16)
  occ.append((x,y,.47))
