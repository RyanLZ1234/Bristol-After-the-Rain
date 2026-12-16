"""South channel blocks and pedestrian pavement in the three streets."""
from math import sin,cos,hypot
from random import Random
from collections import defaultdict
import numpy as np
import kit
from north_domain import CACHE,street
from north_kerbs import survey
from north_street import floor_z,road_z
from paving_stone import Course,stone,subtract,clean,cuts,metric
from park_flags import palette,grade_pieces
from seam_growth import Colony

LABELS=('Three course channel','Berkeley to Scribbler','Berkeley island',
        'Triangle to Byron Place','Doolally and the north parade',
        'Coconut Tree and west','Clifton Heights','Clifton Suits',
        'Queens to the arcade','Ryman and eastern parade',
        'Brass Pig to the fork','Letting office to Suits','Berkeley Place refuge',
        'Old Museum forecourt')
DEPOT=('paving','concrete')
def make(data,tag,grates,hill=None):
    slot=tag==0 if hill is None else hill[1]
    name=LABELS[tag] if hill is None else hill[0]
    title='Triangle' if hill is None else 'University hill'
    seed=tag if hill is None else tag+934
    keys=('asphalt',) if slot else DEPOT
    if tag==13 and hill is None:
        from brown_paving import Fitted as Fit
    else:Fit=Course
    flags=Fit(title+' paving / '+name,32011+seed,keys)
    shade=palette()
    granite=[stone(c) for c in '6D645C 675D54 5D5952 625452 6C5146 73716B 7C6B56 6D615D 7B7069 615A51'.split()]
    if tag==3 and hill is not None:
        granite=[stone(c) for c in '72695D 685E53 787265 67655E 726860 6E655B 6C6255 786956'.split()]
    if tag==12 and hill is None:granite=[stone(c) for c in '906759 886351 795446 815A49 835B4D 896556 956858 805143'.split()]
    yard=hill is not None and tag in (16,17,19,20,21,22)
    if yard:
        stock=('736B60 766C60 786E64 736C5F 6F665E 756D67 7E7365 817369 746B62 675D54'
            if tag in (17,20) else '756E68 7A726D 6E655D 736A62 83796F 686059 756B61 746D67 736B67 635D56')
        if tag==21:stock='958A78 9F917F 928778 948371 A49D8B 918577 918673 928578 847765 958877'
        if tag==22:stock='7E7367 776D63 7F776A 90806E 867968 928676 8C7D6C 7C7063 746E61 797266'
        earth=[stone(c) for c in stock.split()]
    if tag==13 and hill is None:
        apron=[stone(c) for c in '948779 898379 978974 998577 8E8172 A09387 9E9180 837B71 8C7F71 87796E 8E7E73 8B8176 9A8A7B 938577'.split()]
    flags.old.update(shade[2][-2:]+shade[0][-2:]+shade[4][-1:]+granite[:3])
    r=Random(160120+seed)
    marks=survey(street()['ramps'])
    if hill is not None and tag in (16,17,19,20):
        marks=marks+[q for q in street()['ramps'] if q[-1]=='tankard' or (q[-1]=='uncontrolled' and -180.<q[0]<-161. and 292.<q[1]<305.)]
    if hill is not None and tag in (21,22):marks=marks+[q for q in street()['ramps'] if q[-1]=='lodge']
    def shelter(x,y):
        w=.346+.18*cos(.454*x-.323*y)+.221*sin(.372*x+.411*y)
        return max(.041,min(w+(.112 if slot else -.052),.707))
    flags.wet=shelter
    flora=None if slot else Colony(title+' / '+name,8475+seed,keys,shelter)
    def seed(centre,perimeter,plane):
        x,y,h=centre
        if shelter(x,y)<.326 or r.random()<.611:return
        if any(abs(a-x)<3.42 and abs(b-y)<3.42 for a,b,*_ in marks):return
        flora.look(centre,perimeter,plane)
    XY=data['xy'];ids=data['offset']
    for idx in np.where(data['tag']==tag)[0]:
        cell=XY[ids[idx]:ids[idx+1]]
        x,y=cell.mean(0)
        poly=clean(cell.tolist())
        h=road_z(x,y) if slot else floor_z(x,y)
        assert h is not None,(tag,idx,x,y)
        if metric(poly)<.00046:continue
        near=not slot and any(abs(a-x)<4.117 and abs(b-y)<4.117 for a,b,*_ in marks)
        fresh=sin(x*1.381+y*.591)*.69+.54*sin(x*.207+y*1.106)
        field=.347*sin(x*.927+y*.436)+.553*cos(x*.294-y*.36)+.154*sin(x*2.717)
        tone=1 if fresh<.863 else 4 if field<.42 else 3
        if r.random()>.957:tone=r.choice((0,1,3,4))
        m=r.choice(granite if slot or (tag==12 and hill is None) else earth if yard and r.random()<.949 else shade[tone])
        if tag==13 and hill is None and r.random()<.931:m=r.choice(apron)
        z=(.0063 if slot else .0081)+.0011*field
        if r.random()<.017:z+=r.uniform(-.002,.002)
        rough=.383 if slot else .119+.192*max(0.,field)
        if slot:
            parts=[poly]
            for gx,gy,cut in grates:
                if abs(gx-x)<1.19 and abs(gy-y)<1.19:
                    parts=[p for piece in parts for p in subtract(piece,cut) if metric(p)>.00136]
        elif tag==13 and hill is None:parts=[poly]
        else:
            # Alignment changes by ninety degrees around the junction.
            # Make narrower full-depth stones where a long edge crosses
            # a local break in slope, including well away from the ramps.
            u,v=max(((u-x,v-y)for (u,v),(x,y)in zip(poly,poly[1:]+poly[:1])),
                    key=lambda d:d[0]**2+d[1]**2)
            span=hypot(u,v)
            parts=grade_pieces(poly,h,axis=(u/span,v/span),corner=tag==13 or (hill is not None and tag in (14,16,17,19,20,21,22)))
        for face in parts:
            flags.put(face,h,m,z,rough,.023 if not slot and not near else .0061,None if slot else seed,
                      not slot,lean=.834 if not near else .63)
    flags.finish()
    if flags.rejected:raise ValueError((title+' pavers rejected',tag,flags.rejected))
    if flora is not None:flora.build()
    kit.flush()

def slots(seats):
    grates=[]
    for x,y,a in seats:
        u,v=cos(a),sin(a)
        ring=[(x+s*u-t*v,y+s*v+t*u) for s,t in [(-.34,-.219),(.34,-.219),(.34,.219),(-.34,.219)]]
        grates.append((x,y,list(cuts(ring))))
    return grates

def build(seats):
    grates=slots(seats)
    with np.load(CACHE/'triangle.npz',allow_pickle=False) as d:
        assert str(d['stamp'])==street()['surface_hash'],'Regenerate triangle_prep after a terrain change'
        data=dict(d)
        for tag in range(13):make(data,tag,grates)
    forecourt()
def forecourt():
    with np.load(CACHE/'brown.npz',allow_pickle=False) as d:
        assert str(d['stamp'])==street()['surface_hash'],'Regenerate brown_prep after a terrain change'
        make(dict(d),13,[])
