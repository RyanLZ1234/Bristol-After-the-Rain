"""Sett, flag and threshold courses on both sides of Park Street.
Run park_slabs_prep separately to reconstruct the reserved plan shapes.
All heights, local colour, settlement and wear are resolved in Blender.
"""
from math import sin,cos,atan2,hypot,exp
from random import Random
from pathlib import Path
import numpy as np
from kit import flush,setgroup,mesh,mat
from park_grade import xy,sd,loc,E,drops
from road_skin import footway,Inlay
from paving_stone import Course,stone,level,sand
from utility_paving import Openings
from seam_growth import Colony

ARCHIVE=Path(__file__).with_name('precinct')/'flags.npz'
COURSES={144:'Merchants to Great George',157:'West flags by the Guild',151:'Boston to Berkeley',
         189:'Wills corner',104:'Music and east parade',163:'Avenue to the refuge'}
DEPOT=('paving','concrete')

def palette():
    # Suppress random hard jumps in hue between stones. Replacements
    # can be pale, dark or red but most contiguous flags share one batch.
    def turn(s):
        def aged(c):
            return ''.join('%02X'%int(int(c[2*j:2*j+2],16)*u)for j,u in enumerate((.871,.849,.817)))
        return [stone(aged(c)) for c in s.split()]
    return [turn('888075 857C71 897F73 8F8579 817B72 928B80 827A6D 777168'),
        turn('ACA699 B0A99D ADA597 A9A294 A8A297 ADA69D A9A297 A7A093 A29C90 B1A997'),
        turn('756D63 827A71 7D756D 726E66 7E7569 898379 837A6E'),
        turn('BEB6A6 B8B2A9 B1A797 C1B8A8 B3ADA3'),
        turn('878174 969182 999185 94877A 9E9587'),
        turn('705E4F 785E51 8C7869 8C7061')]
def counter(k):
    # Threshold and service entrances receive different reinstatement
    # batches. Coordinates approximate the actual service runs.
    if k==104:return ((105.32,1.07),(114.26,.973),(124.73,.841),(144.09,.79),(173.264,.684),
               (193.72,1.12),(207.07,1.49),(238.15,.61),(246.478,.93),(274.58,1.83))
    if k==144:return ((88.72,.697),(112.71,1.056),(122.561,1.38),(142.,1.37),(165.29,1.791))
    if k==157:return ((192.327,.687),(212.506,1.181),(216.11,.65),(223.679,.819),
                       (236.587,1.402),(246.381,.723),(264.317,1.217),(277.087,1.41))
    if k==151:return ((296.162,1.673),(308.497,1.22),(325.71,.619),(339.31,1.491),(354.118,1.282))
    return ((293.157,.868),(315.809,1.34),(322.91,.77),(348.43,1.33),(364.025,1.017),(378.83,.826))
def grade_pieces(poly,h,depth=0,axis=None,corner=False):
    """Use smaller units at a dipped kerb. An intact rigid flag can be
    wider than the eased part of the ramp. Seat before chipping, and
    compare at edge middles as well as at the four corners."""
    from paving_stone import clean,metric
    from road_skin import clip
    from park_grade import a,b,ox,oy
    if axis is not None:a,b=axis
    # A narrow stone where two skew entrances meet can straddle the
    # change of grade in its last 9 cm even after four longitudinal cuts.
    if depth>(6 if corner else 3):return [poly]
    A=np.asarray(poly)
    centre=A.mean(axis=0)
    q=A-centre
    width=q@np.array([[a,b],[b,-a]])
    extent=np.ptp(width,axis=0)
    if max(extent)<(.106 if corner else .195) or metric(clean(poly))<(.00318 if corner else .0078):return [poly]
    n=len(A)
    xy0=np.concatenate([q,(q+np.roll(q,1,axis=0))*.5,q*.463,[[0.,0.]]])
    Z=[level(x,y,h,DEPOT)for x,y in xy0+centre]
    if None in Z:return [poly]
    plane=np.linalg.lstsq(np.column_stack([xy0,np.ones(len(Z))]),np.array(Z),rcond=None)[0]
    err=Z-xy0@plane[:2]-plane[2]
    if np.ptp(err)<.00421 and np.linalg.norm(plane[:2])<.257:return [poly]
    curv=[]
    for j in range(2):
        L=extent[j]
        if L<(.098 if corner else .171):curv.append(-1.);continue
        u,v=((a,b),(b,-a))[j]
        def Z0(w):
            p=level(centre[0]+w*u*L,centre[1]+w*v*L,h,DEPOT)
            return Z[-1] if p is None else p
        curv.append(abs(Z0(.432)+Z0(-.432)-2*Z[-1])+.004*L)
    for j in sorted(range(2),key=curv.__getitem__,reverse=True):
        if curv[j]<0:continue
        u,v=((a,b),(b,-a))[j]
        c=-centre[0]*u-centre[1]*v-.5*(width[:,j].min()+width[:,j].max())
        rings=[clean(clip(poly,(u,v,c-.00185))),clean(clip(poly,(-u,-v,-c-.00185)))]
        if min(metric(p) for p in rings)<(.00149 if corner else .00348):continue
        return sum([grade_pieces(p,h,depth+1,axis,corner) for p in rings],[])
    return [poly]

def one(data,k):
    label=COURSES[k]
    shade=palette()
    V=data['V'+str(k)]
    blocks=data['P'+str(k)]
    covers=data['D'+str(k)]
    ducts=Openings()
    t=atan2(E[1],E[0])
    for ent,finish in zip(covers,data['K'+str(k)]):
        s,d,w,v,ang=map(float,ent)
        x,y,h=sd((s,d))
        ducts.add(x,y,h+.136,t+ang,w,v,str(finish))
    if ducts.items:
        name='Pavers • hatches  /  '+label
        layer=Inlay(name,footway())
        ducts.make(layer,name)
        layer.commit()
    r=Random(52408+k*13)
    flags=Course('Flags • '+label,351777+k,DEPOT)
    flags.old.update(shade[2][-2:]+shade[0][-2:]+shade[4][-1:])
    grading=counter(k)
    # The random exposure follows the ragged outer edge of each stone.
    # Keep the pedestrian line, ramps and front edge of metalwork clear.
    cover_grid={}
    for s,d,w,v,a in covers:
        for h in range(int(s)-1,int(s)+2):
            cover_grid.setdefault(h,[]).append((s,d,w*.5+.072,v*.5+.072))
    ramps=[p for p in drops if p.d*V[0,1]>0]
    def shelter(x,y):
        s,d=loc(x,y)
        a=abs(d)
        high=7.47 if d<0 else 8.63
        low=5.04 if d<0 else 6.266
        u=max((a-high)/.98,(low-a)/.721)
        return .047+min(.675,max(0.,u*.653))*(.772+.243*cos(s*.816+.49*a))
    flags.wet=shelter
    flora=Colony(label,715093+k,DEPOT,shelter)
    def seed(centre,perimeter,plane):
        x,y,h=centre;s,d=loc(x,y)
        # Do not route grass through a cover or in the centre of dropped
        # tactile crossings. Retain occasional sheltered deposits near lids.
        if any(abs(s-a)<w and abs(d-b)<v for a,b,w,v in cover_grid.get(int(s),())):return
        if any(abs(s-a.s)<2.407 and abs(d-a.d)<2.583 for a in ramps):return
        if shelter(x,y)<.136 and r.random()>.363:return
        flora.look(centre,perimeter,plane)
    kinds=[0,0,0]
    for begin,l,f,area in blocks:
        i,n,kind=int(begin),int(l),int(f)
        a=V[i:i+n]
        ud=a.mean(axis=0)
        s,d=map(float,ud);x,y,H=sd(ud)
        P=[xy(float(sx),float(v))for sx,v in a]
        face=kind!=0
        # Traffic, old mortar, cuts and wet corners drive damage. Most
        # flags on the central clear strip should remain almost intact.
        field=.39*sin(s*.76+d*.11)+.303*cos(s*.312+d*1.76)+.276*sin(s*3.71-d*.787)
        work=any(abs(s-centre)<w*.5 for centre,w in grading)
        corner=any(abs(s-p.s)<2.683 and abs(d-p.d)<2.97 for p in ramps)
        lid=any(abs(s-a)<w+.246 and abs(d-b)<v+.192 for a,b,w,v in cover_grid.get(int(s),()))
        frost=min(1.,max(0.,.144+field*.404+.204*work+.221*lid+.147*corner+.05*(kind==2)))
        if not face:
            tone=5 if field>.62 and s<138.2 and r.random()<.248 else 0
        elif kind==2:
            tone=2 if r.random()>.034 else 4
        elif work and (sin(s*2.703+d*.684)>.237 or lid):
            tone=3 if cos(s*.11)>0 else 4
        else:
            tone=1 if r.random()>.037 else r.choice((1,3,4))
        m=r.choice(shade[tone]);kinds[kind]+=1
        z=.00839+.00071*field
        if corner:z-=.00061
        if lid:z-=.00036
        if work:z+=.00054
        if r.random()<.013+.032*frost:z+=r.uniform(-.00296,.00372)
        weather=.067+frost*.516
        broken=(.0104+.061*frost if face else .0039+.009*frost)
        if area<.0062:weather*=.574;broken=0.
        near=any(abs(s-p.s)<(5.61 if kind==2 else 3.53) and abs(d-p.d)<3.73 for p in ramps)
        tiles=grade_pieces(P,H+.113) if face and near else [P]
        for tile in tiles:
            flags.put(tile,H+.113,m,z+.00075*near,weather,broken if len(tiles)==1 else 0.,seed,face,
                      lean=(.972+frost*.854) if not near else .662)
    flags.finish()
    print('Climb paving',k,kinds,len(ducts.items),'openings,',flags.rejected,'absent',flush=True)
    if flags.rejected:raise ValueError(('No bearing under flags',k,flags.rejected))
    flora.build()
    flush()
    return kinds
def build(keys=COURSES):
    total=np.zeros(3,int)
    with np.load(ARCHIVE,allow_pickle=False)as data:
        for k in keys:total+=one(data,k)
    print('Park Street fitted courses',total.tolist(),int(total.sum()),flush=True)
