"""Roof above the western entrance. Narrow EW bodies below 77.1 m,
long north hip and shorter return toward University Walk. Roof, underside,
fascia and flues have depth so the entrance works from both directions.
"""
from lodge_fabric import *
from tyndall_ground import plate
from math import ceil
slate=colours('Lodge / thin slate','565654 4A5052 505351 535759 4C5150 585852 505250 484D4E 55595C 535351 4F5158 495054','slate')
moss=colours('Lodge / lichen','77704B 606038 626141 69543A 786E4C 524C34','soil')
joint=m('Lodge / tile beds','343D3D','slate')
gutter=m('Lodge / painted gutter','373C34','iron')
pottery=colours('Lodge / pale clay','A37D57 B69064 946F55 8E7559 977E5E B1956A','tile.clay')
fibre=colours('Lodge / galvanized boards','838079 8D8783 726F69 877A6F 81796A 7A7569 786E63','metal')
seal=m('Lodge / solder','5E605E','metal')
copper=m('Lodge / top hinge','484A3D','metal')
EAVE=76.924
WIDTH=5.716
HALF=WIDTH/2
START=-9.563
END=9.296
OUT=-.419
REAR=8.659
RIM=((START,OUT),(END,OUT),(END,REAR),(END-WIDTH,REAR),(END-WIDTH,OUT+WIDTH),(START,OUT+WIDTH))
CHAIN=((-4.327,2.438),(4.253,2.46))

def covering(w,T,l,rgt,r):
    n=17
    slope=(RIDGE-EAVE)/T
    # Wing meets the long ridge at a mitre. The inside valley extends
    # past the end of its eave, unlike the other five convex hips.
    def left(d):return l*d
    def right(d):return w-rgt*d
    def z(d):return EAVE+slope*d
    def row(x,d,dz=0.):return (x,d,z(d)+dz)
    q=[(0.,0.),(w,0.),(right(T),T),(left(T),T)]
    if abs(q[-1][0]-q[-2][0])<.0001:q=q[:-1]
    plate([row(*p) for p in q],.093,joint,umber)
    for j in range(n):
        d=j*T/n;D=(j+1)*T/n
        a=min(left(d),left(D));b=max(right(d),right(D))
        w0=.294
        x=(a//w0-(.46 if j%2 else 0))*w0
        while x<b:
            X=x+w0
            patch=[(x+.002,d),(X-.002,d),(X-.002,D+.002),(x+.002,D+.002)]
            patch=clip(clip(patch,-1,l,0.),1,rgt,w)
            if len(patch)>2:
                tone=r.choice(slate)
                high=r.uniform(.015,.021)
                verts=[row(u,h,.005+high*(D-h)/(D-d))for u,h in patch]
                if abs(sum(a*v-c*f for (a,f),(c,v)in zip(patch,patch[1:]+patch[:1])))>.00047:
                    plate(verts,.018,tone,joint)
                    if j<14 and r.random()<.122:
                        u=(X+x)/2
                        if left(d)<u-.044 and right(d)>u+.044:
                            v=r.uniform(.018,.041)
                            face([row(u-v,d,high+.007),row(u+v,d,high+.007),
                                  row(u+.012,d+.026,high+.005),row(u-v*.63,d+.025,high+.006)],r.choice(moss))
            x=X
    # The underside projects over the approach; no unsupported black strip.
    box(w/2,.04,EAVE-.096,w+.006,.116,.161,umber)
    box(w/2,.205,EAVE-.106,w+.019,.461,.052,r.choice(course))
    box(w/2,.027,EAVE-.042,w+.032,.068,.035,shade)
    beam((-.035,-.062,EAVE-.084),(w+.035,-.062,EAVE-.084),.064,gutter,14)
    for i in range(1,ceil(w/1.332)):
        x=w*i/ceil(w/1.332)
        beam((x-.019,-.062,EAVE-.084),(x+.019,-.062,EAVE-.084),.069,shade,14)
        box(x,.159,EAVE-.167,.091,.353,.153,umber)
def cap(a,b,r):
    u,v,z=a;x,y,Z=b
    def at(t):return (u+(x-u)*t,v+(y-v)*t,z+(Z-z)*t+.026)
    n=ceil(dist(a,b)/.571)
    for i in range(n):
        beam(at(i/n),at((i+1)/n),.058,r.choice(slate),9)
        beam(at((i+.924)/n),at((i+1.012)/n),.064,lead if r.random()<.17 else r.choice(slate),9)

def flue(x,y,first,r):
    # Each pair has its own corbelled base, lead skirt and crown pots.
    a=78.391 if first else 78.356
    box(x,y,77.928,.862,.576,.846,join[0])
    for i in range(4):
        for s in [-1,1]:
            n=2 if i%2 else 3
            for j in range(n):
                box(x-.432+(j+.5)*.864/n,y+s*.295,a-.639+.154*i,.868/n-.009,.037,.147,
                    r.choice(buff if r.random()<.559 else shale))
            box(x+s*.44,y,a-.639+.154*i,.048,.61,.146,r.choice(shale))
    for w,d,z,h,material in [(1.02,.843,77.855,.119,seal),(.978,.766,77.914,.054,lead),
                            (.944,.69,a-.139,.082,course[3]),(1.094,.747,a-.056,.098,spall[1]),
                            (.95,.659,a+.006,.071,moist[4])]:
        box(x,y,z,w,d,h,material)
    for i in (-1,1):
        p=x+i*.219
        h=a+.022
        mat=r.choice(pottery)
        cyl(p,y,h+.079,.177,.156,mat,12,.158)
        cyl(p,y,h+.33,.148,.514,mat,14,.131)
        for o,R in [(.134,.158),(.497,.145),(.562,.164)]:
            cyl(p,y,h+o,R,.037,pottery[2] if i>0 else mat,14)
        cyl(p,y,h+.607,.151,.09,r.choice(pottery),14)
        cyl(p,y,h+.655,.114,.009,iron,16)
        for j in range(10):
            angle=j*.2*pi
            u=p+.136*cos(angle);v=y+.136*sin(angle)
            cyl(u,v,h+.69,.039,.094,mat,5,.014)

def shell(r):
    with frame(*FRONT.place()):
        # The low rear addition has no return hip behind the entrance.
        # Its plan contains a narrow skew stone return on the southwest.
        outer=[(-7.898,4.429),(8.889,4.429),(8.868,11.285),
              (6.207,9.739),(6.207,9.253),(-7.898,9.253)]
        plate([(x,y,ROOF-.035) for x,y in outer],.284,felt[2],sashes[4])
        for i in range(18):
            x=-7.833+i*.915
            box(x+.451,6.72,ROOF-.032,.901,4.897,.014,r.choice(felt))
            box(x,6.928,ROOF-.012,.019,4.516,.042,lead)
        for a,b in zip(outer[1:6],outer[2:]):
            x,y=a;u,v=b
            with frame(x,y,0,atan2(v-y,u-x)):
                w=dist(a,b)
                box(w*.5,-.003,ROOF+.004,w+.013,.148,.089,lead)
                box(w*.5,-.084,ROOF-.114,w+.021,.098,.176,stock[2])
        mid=OUT+HALF
        x1=START+HALF;x2=END-HALF
        for i,(a,b) in enumerate(zip(RIM,RIM[1:]+RIM[:1])):
            x,y=a;u,v=b
            with frame(x,y,0,atan2(v-y,u-x)):
                covering(dist(a,b),HALF,-1 if i==4 else 1,-1 if i==3 else 1,r)
            target=(x1 if i in (0,5)else x2,REAR-HALF if i in (2,3)else mid,RIDGE)
            cap((*a,EAVE),target,r)
        cap((x1,mid,RIDGE),(x2,mid,RIDGE),r)
        cap((x2,mid,RIDGE),(x2,REAR-HALF,RIDGE),r)
        # A hipped, lead-lined projection over the chamfered bay.
        ridge=(-1.553,.433,77.348)
        edge=[(-3.49,-.185,76.911),(-2.584,-.885,76.911),(-.539,-.885,76.911),(.349,-.185,76.911)]
        for first,last in zip(edge,edge[1:]):
            plate([first,last,ridge],.082,lead,umber)
            beam(first,last,.034,lead,7)
            beam(first,ridge,.026,gutter,7)
        for i,(x,y) in enumerate(CHAIN):flue(x,y,i==0,r)
        box(2.691,2.419,74.387,11.94,4.962,.123,void)
        # Hood over the recessed door at the garden end.
        box(-8.682,5.833,76.824,1.854,1.678,.168,umber)
        box(-8.685,5.833,76.925,1.908,1.781,.047,lead)
        for t in range(4):box(-9.475+.436*t,5.792,76.695,.075,1.709,.107,umber)

def shed(r):
    from lodge_axis import WEST
    a=76.406;b=77.558;w=WEST.w;t=7.357
    with frame(*WEST.place()):
        box(w/2,t/2,74.727,w,t,3.356,fibre[2])
        for i,(x,y,turn,d) in enumerate(((0.,0.,0.,w),(w,0.,pi*.5,t),(w,t,pi,w),(0.,t,-pi*.5,t))):
            with frame(x,y,0.,turn):
                if i%2==0:face([(0,0,a),(d,0,a),(d/2,0,b)],fibre[4])
                n=round(d/.149)
                for j in range(n):
                    u=(j+.5)*d/n
                    h=a if i%2 else a+min(u,d-u)*2*(b-a)/d
                    bar(u,-.016,(h+73.481)/2,.068,.057,h-73.481,r.choice(fibre))
                    bar(u-.032,-.039,(h+73.481)/2,.012,.024,h-73.481,fibre[2])
                box(d/2,-.052,74.003,d,.146,.186,basecourse)
                if i==3:
                    for k in range(2):
                        bar(2.91+k*.941,-.055,75.167,.934,.071,2.211,fibre[1])
                        bar(2.91+k*.941,-.096,75.551,.773,.027,.643,pane[1])
                        for v in range(11):bar(2.521+k*.941+v*.078,-.113,74.676,.026,.017,.967,fibre[3])
        for side in (-1,1):
            end=w+.207 if side==1 else -.207
            e=a-.074
            plate([(w/2,-.148,b),(end,-.148,e),(end,t+.148,e),(w/2,t+.148,b)],.084,slate[5])
            for j in range(54):
                y=(j+.5)*(t+.29)/54-.145
                beam((w/2,y,b),(end,y,e),.043,r.choice(slate),7)
            beam((end,-.208,e-.03),(end,t+.207,e-.03),.072,lead,10)
        beam((w/2,-.182,b+.038),(w/2,t+.182,b+.038),.093,fibre[2],9)
