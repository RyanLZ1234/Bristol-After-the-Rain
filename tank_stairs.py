"""Cantocks Steps, OSM 89374510. Grey granite treads, darker side
terraces, stainless handrails and flecks of paint on the vertical faces.
See field_notes_t41.txt for the two dates, sources and uncertainties.
"""
from tank_landing import *
from walk_objects import streetlamp
from walk_leaves import sprig,frost
from north_gardens import bark
from math import ceil
import streetlife
granules=colours('Cantocks / granite caps','9F9C94 A3A097 A09A8D 9D998F A29C90 A5A399 A09A92 958F84 918F88','stone.tread')
stone=colours('Cantocks / dark risers','645E54 5D554B 61594F 665E54 635846 5E574E 574F43','stone.tread')
seat=colours('Cantocks / side stone','7E7768 776E5F 7D776D 786F60 736F68 706959 685F54','stone.tread')
band=colours('Cantocks / sanded strip','B7A06C AA9562 C4AB71 B5A16B C4A862','concrete')
colour=[colours('Cantocks / riser '+str(j),tones,'paint')for j,tones in enumerate([
 'A83F38 A3473A AC473C AD463D B84238','D2793D C96831 C97636 D27636 D97835',
 'CFAB34 DBB631 D5AC2F DDB538 DBB338','258359 20855C 26895B 2A885A 328259',
 '334F9B 2A4893 2D509D 31519D 244B9D','624283 603779 653C82 633D78 613B7B'])]
wetcrest=colours('Cantocks / limestone bleed','77736A 7B756A 7D776C 726B60 888173 87816D','stone.tread')
upright=m('Cantocks / satin steel','979891','metal')
side=m('Cantocks / lead edges','46423A','iron')
etched=m('Cantocks / old engraving','46382B','paint')
brown=m('Cantocks / stained post','82725A','metal')
tray=m('Cantocks / seat wood','695341','paint')
sand=colours('Cantocks / worn sandstone','8F846E 94816B 927D61 9F9077 928570 92816C','stone.tread')
SIDE_LO=10.575
SIDE_HI=12.238
HAND=.681
def level(x,d):return floor_z(*CANT.point(x,d))
def lip_z(x,d):
    # Let the upper slab meet the pavement instead of carrying the flight's
    # 4.5% gradient past the crest. Tie the lip to three actual mesh levels.
    u=min(1.,max(0.,(x+1.248)/1.248))
    d=min(2.072,max(-2.072,d))
    z=level(-1.248,d)+.007
    return z+(CANT_TOP+.003-z)*u
def step_top(a,b):
    if a<0:return lip_z
    h=cant_z((a+b)*.5)+.003
    return lambda x,d:h-CANT_PITCH*(x-(a+b)*.5)
def stripes(s,k,r):
    """Thin film only on the middle of the riser. The overhanging
    stone remains visible above. Stop at the ends of the slab joints."""
    h=cant_z(s-.0001)
    q=[j for j,(u,n,p) in enumerate(CANT_RUNS) if s>=u][-1]
    with frame(s,0,0,pi*.5):
        low=h-CANT_RISE+.005;high=h-.059
        skin(-CANT_HALF,CANT_HALF,h-.222,h-.049,r.choice(stone),.006)
        for t in np.arange(-1.986,CANT_HALF,.311):
            if t>1.887:break
            skin(t-.003,t+.002,h-.212,h-.056,tar,.005)
        for a,b in ((-1.946,-.993),(-.989,-.003),(.003,.994),(.998,1.931)):
            tone=r.choice(colour[q])
            skin(a,b,low,high,tone,-.001)
            for i in range(r.randrange(5,15)):
                c=r.uniform(a,b-.02)
                z=r.choice([high,low]);length=r.uniform(.003,.043)
                hh=(1 if z==low else -1)*r.uniform(.004,.029)
                face([(c,-.002,z),(c+.24*length,-.002,z+hh),(c+length,-.002,z+.49*hh),
                      (c+1.31*length,-.002,z)],r.choice(stone))
        if k in (0,4,5,9,10,13,14,18,19,23,24,28):
            for t in np.arange(-1.962,2.,.134):
                if r.random()<.08:continue
                skin(t,min(t+.134,1.977),h-.056,h-.023,r.choice(band),-.009)
def staircap(a,b,k,r):
    top=step_top(a,b)
    rect(a+.015,b-.013,-CANT_HALF,CANT_HALF,lambda x,d:top(x,d)-.013,.263,tar,stone[2])
    # North abutment, then 29 actual stone risers of varying going.
    n=max(1,round((b-a)/.689))
    for j in range(n):
        u=a+j*(b-a)/n;v=u+(b-a)/n
        p=.49*((k+j)%2)
        for i in range(4+(p>0)):
            d=max(-CANT_HALF,-CANT_HALF+(i-p)*CANT_HALF/2)
            D=min(CANT_HALF,-CANT_HALF+(i+1-p)*CANT_HALF/2)
            mat=r.choice(granules)
            rect(u+.0023,v-.0023,d+.002,D-.002,top,.065,mat)
            if j+1<n:continue
            rect(v-.023,v+.006,d+.002,D-.002,lambda x,d:top(x,d)-.003,.056,mat)
            for f in [.037,.073]:
                rect(v-f-.015,v-f,d+.004,D-.004,lambda x,d:top(x,d)+.0009,.013,r.choice(aggregate))
            for l in range(1+r.randrange(3)):
                spr=r.uniform(d+.006,D-.061)
                rect(v-.016,v+.007,spr,spr+r.uniform(.013,.054),lambda x,d:top(x,d)-.001,.011,r.choice(wetcrest))
    if k>=0:stripes(b,k,r)
    for l in range(r.randrange(4,14)):
        d=r.choice((-1.,1.))*r.uniform(1.427,2.059)
        s=r.uniform(a+.076,b-.105)
        leaf(s,-d,top(s,d)+.003,r)
def wing_seats(r):
    # The lateral terraces overhang the bed at a different spacing.
    # Keep a clear through-route from the west in the middle landing.
    for i,(a,b) in enumerate(zip(CANT_STEPS,(*CANT_STEPS[1:],CANT.w))):
        if i in (13,28):continue
        n=int(round((b-a)/.702))
        for sign in (-1,1):
            for j in range(n):
                first=a+j*(b-a)/n+.003
                last=a+(j+1)*(b-a)/n-.004
                ext=3.214+.256*sin(i*1.52+sign)+r.uniform(-.079,.091)
                h=cant_z(first+.018)+.061
                d,D=sorted([sign*2.069,sign*ext])
                brownstone=r.choice(stone)
                rect(first,last,d+.018,D-.018,h-.042,.679,brownstone,brownstone)
                rect(first-.012,last+.024,d,D,h,.087,r.choice(seat))
                for k in range(r.randrange(6,14)):
                    x=r.uniform(first,last);y=r.uniform(d+.039,D-.029)
                    leaf(x,-y,h+.003,r)
        if b-a>1.:
            for d in (-2.416,2.469):
                s=(a+b)*.5
                z=level(s,d)
                if z>cant_z(s)+.031:sprig(s,-d,z+.08,r,frost,.731)
def tactile(x,z,r):
    # Keep warning bars transverse and on the horizontal surface.
    for i in range(2):
        a=x+i*.391;b=a+.391
        for j in range(10):
            d=-2.004+j*.4
            mat=r.choice(sand)
            rect(a+.003,b-.003,d+.002,d+.398,z,.064,mat)
            for k in range(8):
                v=a+(k+.5)*.391/8
                rect(v-.011,v+.011,d+.009,d+.391,lambda x,d:z(x,d)+.0045,.008,mat)
def rails(r):
    for d in (-HAND,HAND):
        for low,high in ((0,14),(14,29)):
            # One continuous rising rail per side, with separate returns
            # at the top, halfway path and the final level foot.
            anchors=[]
            for k,(a,n,p) in enumerate(CANT_RUNS):
                j=0 if k<3 else 1
                if (j==0)!=(low==0):continue
                end=a+p*(n-1)
                for x,h in ((a-.118,cant_z(a-.119)+.905),(end+.187,cant_z(end+.188)+.897)):
                    anchors.append((x,d,h))
            left=anchors[0];right=anchors[-1]
            anchors.insert(0,(left[0]-.336,d,left[-1]))
            anchors.append((right[0]+.416,d,right[-1]))
            for a,b in zip(anchors,anchors[1:]):
                length=b[0]-a[0]
                count=max(1,int(round(length/1.295)))
                tube(a,b,.029,upright,True)
                for j in range(count):
                    x=a[0]+length*j/count
                    if j==0 and a==anchors[1]:continue
                    if a==anchors[0] or b==anchors[-1]:continue
                    # Never bolt to the void in a head joint.
                    if min(abs(x-v) for v in CANT_STEPS)<.062:x+=.081
                    h=a[2]+(b[2]-a[2])*(x-a[0])/length
                    z=cant_z(x)+.004 if x>=0 else lip_z(x,d)
                    tube((x,d,z-.011),(x,d,h-.04),.023,upright)
                    cyl(x,-d,z+.011,.066,.021,flashing,14)
                    cyl(x,-d,z+.034,.033,.051,upright,14)
                    beam((x,-d,h-.096),(x,-d,h+.012),.017,upright,10)
            for pos,sgn in ((anchors[0],-1.),(anchors[-1],1.)):
                x=pos[0];h=pos[2]
                tube((x,d,h),(x-.032*sgn,d,h-.074),.029,upright)
                x-=.032*sgn
                Z=cant_z(x) if x>=0 else lip_z(x,d)
                tube((x,d,Z-.049),(x,d,h-.074),.025,upright)
                cyl(x,-d,Z+.018,.054,.043,steel,12)
                for q in (.882,.814):
                    a=x-.061*sgn
                    tube((a,d,h+q-.9),(a-.306*sgn,d,h+q-.9),.014,steel)
                    tube((a,d,h+q-.9),(x,d,h+q-.9),.022,upright)
            for j in (0,-1):
                a=anchors[j];b=anchors[1 if j==0 else -2]
                x=a[0]+(.337 if j==0 else -.342)
                tube((x,d,a[2]-.123),(x,d,a[2]-.007),.017,steel)
aggregate=colours('Cantocks / quartz inlay','6D6659 757166 7A7164 7E786B 776F66','stone.tread')
def fork_z(x,d):
    from tank_axis import aisle
    return aisle(x,d)
def fork(r):
    v=np.linspace(SIDE_LO,SIDE_HI,4)
    for j in range(12):
        d=CANT_HALF+j*.657;D=d+.657
        for a,b in zip(v,v[1:]):
            rect(a+.002,b-.002,d+.003,D-.003,fork_z,.127,r.choice(seat))
    # Broad slabs and a shallow outer buttress at the seat on the Queen’s side.
    for j in range(6):
        y=4.49+j*.63
        rect(9.39,10.566,y+.002,y+.626,fork_z,.159,r.choice(seat))
    x=9.926;d=6.191
    h=fork_z(x,d)+.013
    with frame(x,-d,h,pi/2):
        for t in (-.842,.842):
            for b in (-.236,.191):
                box(t,b,.13,.061,.047,.55,cast)
                base=fork_z(x-b,d-t)-h
                box(t,b,base+.019,.128,.121,.069,cast)
            box(t,0,.396,.063,.614,.066,cast)
            box(t,.226,.642,.061,.069,.564,cast)
        for j in range(6):box(0,-.254+.091*j,.451,2.076,.082,.047,tray)
        for j in range(4):box(0,.211,.559+.092*j,2.083,.061,.081,tray)
        for t in (-.842,.842):beam((t,-.264,.754),(t,.206,.754),.027,cast)
def build():
    setgroup(KERB,'Tankard / Cantocks Steps  ·  29 risers')
    r=Random(69374510)
    with frame(*CANT.place()):
        levels=[-1.248,*CANT_STEPS,CANT.w+.063]
        for j,(a,b) in enumerate(zip(levels,levels[1:])):
            staircap(a,b,j if j<29 else -1,r)
        tactile(-1.043,lambda x,d:lip_z(x,d)+.007,r)
        tactile(CANT.w-.988,lambda x,d:cant_z(x)+.012,r)
        wing_seats(r)
        rails(r)
        fork(r)
        from tank_verge import bolster
        bolster()
