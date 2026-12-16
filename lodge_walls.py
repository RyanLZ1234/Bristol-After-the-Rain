"""Royal Fort Lodge. Both walls at the foot of the garden are retained.
The street faces see individual rubble beds. Surface elevations shared
with lodge_grade.py. The gate at Tyndall is not on University Walk.
"""
from math import ceil,sin,cos,pi,hypot,atan2,dist
from random import Random
import numpy as np
from lodge_axis import *
from north_street import wall_run,floor_z,along
from north_fabric import box,beam,face,mesh,frame,cyl,mat,setgroup,colours
from tyndall_ground import KERB,plate
from walk_leaves import frost,sprig,stems
from tank_masonry import bed,repaired,grey
from north_gardens import GARDEN

cap=colours('Garden / old cappings','766C58 7D735D 6B6051 786E60 726257 817364 7A7163','stone.coping')
moss=colours('Garden / moss seams','4E5135 666443 5F533B 46422A 404336 41402A 515636','stone.soiled')
iron=colours('1950s black rails','282A24 282824 303230 232320 2D2824 292625 1F2323','iron')
brick=colours('Garden / brick slips','743E2F 7E493D 814D37 805242 774635 6F4433 89523C 82513B','stone.split')
green=colours('Garden / wet treated timber','4B6751 607555 4F6651 3B5647 435E47 415341 6D825C','wood')
pale=colours('Garden / planed timber','9E946F 938E71 998F71 9C9B80 9B9166 A7A986','wood')
gap=mat('Garden / iron chases','423429','stone.soiled')
def chain(a,b,n):
    return [((1.-t)*a[0]+t*b[0],(1.-t)*a[1]+t*b[1]) for t in np.linspace(0.,1.,n+1)]
# Vertical stones and variable dark streaks interrupt the pale weathering
# in the upper third. No decal planes facing the viewer.
def drops(edge,h,H,r,deep):
    w=edge.w
    with frame(*edge.place()):
        for j in range(round(w*(.45 if deep else .27))):
            a=r.uniform(.04,w-.04)
            U=h+(H-h)*a/w
            length=r.uniform(.153,1.227)if deep else r.uniform(.106,.391)
            width=r.uniform(.02,.131)
            d=r.uniform(.225,.23)
            vertices=[];faces=[];mats=[]
            for i in range(8):
                top=U-length*i/8.
                x=a+.023*sin(i*.92)+r.uniform(-.017,.017)
                extent=(1.-i/9.)*width
                vertices.extend([(x-extent*r.uniform(.32,1.),-d,top),
                                 (x+extent*r.uniform(.43,.87),-d,top-.017)])
                if i:
                    faces.append((2*i,2*i+1,2*i-1,2*i-2));mats.append(r.choice(moss))
            mesh(vertices,faces,mats)
        for j in range(round(w*(.55 if deep else .216))):
            x=r.uniform(.082,w-.082)
            U=h+(H-h)*x/w
            if sin(1.619*x+.437*U)+r.uniform(-.4,.5)<-.196:continue
            height=r.uniform(.276,1.862) if deep else r.uniform(.123,.566)
            stem=(x,.137,U+.086)
            n=8+round(height/.113)
            for k in range(n):
                t=(k+1.)/n
                p=(x+.075*sin(t*10.)+.041*cos(k*2.7),max(-.312,.07-t*2.091),
                   U+.151-max(0,t-.156)*height)
                beam(stem,p,.0048,stems,5)
                if k%2==0 or r.random()<.319:sprig(*p,r,frost,r.uniform(.491,.731))
                stem=p

def segment(a,b,h,H,r,deep=False,dress=True,thick=.119):
    e=Edge(a,b)
    if e.w<.02:return
    # Keep the footing under the lowest adjacent toe. The planar core
    # supports the caps, even in a setback or at the diagonal of a bend.
    z=min([h,H]+[floor_z(*e.point(x,d)) for x in np.linspace(0,e.w,ceil(e.w/.914)+1)
                 for d in (.423,-.444)])-.379
    p=(*a,z,h);q=(*b,z,H)
    wall_run(p,q,.426,r.choice(grey),top=0.)
    if dress:bed(e,h+.011,H+.011,r)
    with frame(*e.place()):
        dy=0.;a=0
        while a<e.w-.041:
            b=a+r.uniform(.411,.814)
            if b>e.w-.247:b=e.w
            y=r.uniform(.249,.283)
            Z=thick+r.uniform(-.011,.009)
            def v(u,k):return u,k,h+Z+(H-h)*u/e.w+.018*k
            stone=[v(a+.004,-y+dy),v(b-.004,-y),v(b-.004,.249),v(a+.004,.262)]
            plate(stone,Z+.038,r.choice(cap))
            for _ in range(r.randrange(5)):
                x=r.uniform(a,b)
                t,r0=r.uniform(.014,.08),r.uniform(.017,.04)
                m=r.choice(moss)
                plate([(*v(u,f)[:2],v(u,f)[2]+.0021) for u,f in [(x-t,.001-y),(x+t,.001-y),(x+.011,.001-y+r0)]],.005,m)
            if r.random()<.093:
                x=r.uniform(a,b)
                u,j,k=v(x,-y)
                face([(u-.039,j-.004,k+.004),(u+.059,j-.004,k+.004),(u+.008,j-.006,k-.049)],gap)
            a=b
        if e.w>.512:drops(e,h,H,r,deep)
    # Buried vertical join at tight changes of direction.
    for q in (p,q):
        cyl(q[0],q[1],.5*(q[2]+q[3]),.212,q[3]-q[2]+.039,grey[1],10)
def garden(r):
    setgroup(GARDEN,'Royal Fort / low garden terrace and outer wall')
    # Split the outside of the bow from its upper return. From the
    # disabled spaces both walls rise in the same view, then merge.
    z=[73.326,73.321,73.297,73.242,73.171,73.063,72.967,72.876,
       72.721,72.597,72.526,72.463,72.398,72.087,72.064,71.672,
       73.891,73.857,73.584,72.938,72.281]
    for i,(a,b) in enumerate(zip(BOUNDARY,BOUNDARY[1:])):
        h=z[i] if i!=15 else 73.973
        if i==14:
            seq=chain(a,b,5)
            heights=[h,72.023,71.967,71.887,71.778,z[i+1]]
        elif i in (17,18,19):
            parts=ceil(dist(a,b)/8.36)
            seq=chain(a,b,parts)
            heights=np.linspace(h,z[i+1],parts+1)
        else:seq=[a,b];heights=[h,z[i+1]]
        for j,(u,v) in enumerate(zip(seq,seq[1:])):
            segment(u,v,heights[j],heights[j+1],r,i>=15,True,.076 if i>=15 else .11)
    setgroup(GARDEN,'Royal Fort / stepped inner bow, timber trellis')
    hs=[74.596,74.553,74.406,74.369,74.293,74.17,73.973]
    for i,(a,b) in enumerate(zip(BOW,BOW[1:])):
        segment(a,b,hs[i],hs[i+1],r,True,True,.068)
    # Horizontal, green pressure-treated slats above the garden wall.
    for i in (3,4,5):
        e=Edge(BOW[i],BOW[i+1])
        with frame(*e.place()):
            h=hs[i]+.156
            end=e.w if i<5 else e.w-.372
            n=ceil(end/1.721)
            for j in range(n):
                a=end*j/n;b=end*(j+1)/n
                for k in range(6):
                    # Slight pitch and an open shadow seam between boards.
                    barz=74.676+(k-2.5)*.143
                    box(.5*(a+b),.218,barz,b-a-.017,.073,.124,r.choice(green if k%2 else pale))
            for j in range(n+1):
                x=j*end/n
                box(x,.139,74.529,.081,.107,1.314,green[4])
                box(x,.144,75.2,.106,.133,.051,pale[3])
def gateway(r):
    setgroup(GARDEN,'Royal Fort / curved return to the left pier')
    # The end of 1160637735 crosses the actual gateway. Stop masonry at
    # the outside face of its western pier, never across the driveway.
    pts=[*reversed(GATEWAY[3:]),GATE.point(1.615,0.)]
    h=[floor_z(x,y)+.422 for x,y in pts]
    h[-1]=75.353
    for j,(a,b) in enumerate(zip(pts,pts[1:])):
        segment(a,b,h[j],h[j+1],r,False,True,.085)

def fence(r):
    setgroup(GARDEN,'Woodland Road / garden plinth, railings and cross motif')
    for i,(a,b) in enumerate(zip(FENCE,FENCE[1:])):
        # North brick pier and open entrance at 43 Woodland Road.
        if i==0:continue
        e=Edge(b,a)
        n=ceil(e.w/1.69)
        z=[]
        for x in np.linspace(0,e.w,n+1):
            toe=floor_z(*e.point(x,.269))
            z.append(toe+(.342 if i<10 else .192)+.019*sin(.39*x+.673*i))
        with frame(*e.place()):
            for j,(h,H) in enumerate(zip(z,z[1:])):
                a=j*e.w/n;b=(j+1)*e.w/n
                colour=r.choice(iron);dh=1.011 if i>9 else 1.082
                far=min(floor_z(*e.point(x,-.388))for x in (a,(a+b)*.5,b))-.176
                t=min(h-.493,H-.493,far)
                # A sloped plinth must not stop at the lower end of the
                # coping. The raised end on Woodland Road could be seen
                # through the unfilled mortar joints.
                if i<6:
                    k=[(u,y,l)for u,q in ((a,h),(b,H)) for y,l in
                        [(-.138,t),(.138,t),(.138,q-.019),(-.138,q-.019)]]
                    mesh(k,[(3,2,1,0),(4,5,6,7)]+[(m,(m+1)%4,(m+1)%4+4,m+4) for m in range(4)],brick[5])
                else:
                    box((a+b)*.5,0,t+.5*(min(h,H)-t),b-a+.004,.277,min(h,H)-t,brick[5])
                # Rough, ageing brick in a plum-brown lime bed.
                for k in range(4 if i<11 else 3):
                    x=a
                    while x<b-.008:
                        X=x+(.119 if x==a and k%2 else r.uniform(.195,.269))
                        if X>b-.059:X=b
                        u=(x+X)*.5
                        base=h+(H-h)*(u-a)/(b-a)
                        box(u,-.143,base-.057-k*.082,X-x-.009,.037,.073,r.choice(brick))
                        x=X
                def rod(u,h,v,H,w,m):
                    beam((u,0.,h),(v,0.,H),w,m,6)
                for p0 in (0.,.069,dh-.121,dh):
                    rod(a,h+p0,b,H+p0,.016,colour)
                plate([(a,-.154,h),(b,-.154,H),(b,.154,H),(a,.154,h)],.075,r.choice(cap))
                cnt=max(1,round((b-a)/.119))
                for k in range(cnt):
                    x=a+(b-a)*k/cnt
                    d=h+(H-h)*k/cnt
                    if i>11 and j%3==0 and 3<k<8:continue
                    box(x,0.,d+dh*.497,.031 if k==0 else .02,.038 if k==0 else .021,dh+.048,colour)
                if i>11 and j%3==0 and cnt>9:
                    for sign in (-1,1):
                        old=None
                        for k in range(12):
                            f=k/11
                            u=a+(b-a)*(5.5+sign*2.38*(1-f*4*(1-f)))/cnt
                            v=h+(H-h)*(u-a)/(b-a)+.069+f*(dh-.19)
                            if old:rod(*old,u,v,.011,colour)
                            old=u,v
def build():
    r=Random(8309454)
    garden(r)
    gateway(r)
    fence(r)
