"""7 km LiDAR context. A light-weight skyline field, explicitly separate from measured building footprints."""
from kit import *
def build():
 d=np.load(os.path.join(base,'horizons.npz'))
 t=d['terrain'];s=d['surface'];g=d['ground']
 R=random.Random(560)
 setgroup('08  /  Distant terrain','Bristol basin  |  16 m DEM')
 row,col=t.shape
 y,x=np.mgrid[:row,:col]
 X=x*16-3496;Y=2996-y*16
 # Fade down below the high resolution patch and conceal mismatched boundary samples
 inside=np.minimum.reduce([X+886,410-X,Y+499,528-Y])
 # Curve the rear limit around the new precinct. Leave the valley to
 # either side of the extension intact and drop the 16 m surface beneath it.
 inside=np.maximum(inside,np.minimum.reduce([X+754,224-X,Y-471,644-Y]))
 Z=t-np.clip((inside+26.)*.145,0,12)-.62
 Z[inside>28]=-22.
 mats=[mat('Valley  |  '+str(i),co,'matte') for i,co in enumerate(['686B54','676450','686455','514F43','66705A','6A645D','6E6C63'])]
 V=np.stack((X,Y,Z),axis=-1).reshape(-1,3).tolist()
 far=inside[:-1,:-1].ravel()<38
 idx=(y*col+x)[:-1,:-1].ravel()[far]
 F=np.column_stack([idx,idx+col,idx+col+1,idx+1]).tolist()
 mesh(V,F,[R.choice(mats) for _ in F])
 flush()
 m=[mat('Foothills  |  '+str(i),co,'matte') for i,co in enumerate(['7B6F62','9C8A7A','9E8B79','6F6B66','A59D8F','A29387','69705D','706B5F','766C61','83776D','756E65','B2A691','7D6F67','61614E','7C795E'])]
 roofs=[mat('Roofs  |  '+str(i),co,'matte') for i,co in enumerate(['625753','634940','655F5A','50504D','5E554E'])]
 for step,origin,end in [(2,0,1420),(3,1420,2250),(4,2250,4100)]:
  setgroup('08  /  Distant terrain','Hillside roofscape  |  '+str(end)+' m')
  for yy in range(0,len(s)-step,step):
   cy=3000-(yy+step*.5)*8
   for xx in range(0,len(s)-step,step):
    cx=(xx+step*.5)*8-3500;dd=hypot(cx+216,cy+72)
    if (cx> -891 and cx<414 and cy>-500 and cy<539) or dd<origin or dd>=end:continue
    zz=s[yy:yy+step,xx:xx+step];rr=g[yy:yy+step,xx:xx+step]
    b=float(rr.mean());top=float(zz.max());h=float((zz-rr).max())
    if h<4.3 or top<b+3.7:continue
    w=R.uniform(6.7,8.14)*step;l=R.uniform(4.35,7.76)*step
    yaw=R.choice([-.32,.24,.66,-.18,1.01])
    if h>26:w*=1.18;l*=1.23
    co=R.choice(m);ro=R.choice(roofs)
    if -757<cx<229 and 507<cy<648:continue
    with frame(cx,cy,b,yaw):
     a=w/2;c=l/2
     pts=[(-a,-c),(a,-c),(a,c),(-a,c)]
     z=top-b-.37;mesh([(u,v,d) for d in (-4,z) for u,v in pts],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],[co,co,co,co,ro])
