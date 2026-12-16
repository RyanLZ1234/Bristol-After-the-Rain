"""Low service wing, kitchen court and the red-brick south range with
later alterations on University Walk. Recessed wooden hatch, one wooden
door and a narrow pair of windows each side of the white downpipe."""
from oat_roof import *
from oat_entrance import leafgate,archway
from oat_hall import top
green=colours('43 / pressed store','2C5B52 265049 24564F 254F4B 265B54 2D6158','metal')
indigo=m('43 / bins','313955','paint')
nut=colours('43 / reused timbers','8A6D4A A48761 B0996B 917951 72573E 7B664F','wood')
def low_east(r):
    # Blanked off square opening. The end of the roof disappears
    # behind the head of the cavity wall from the other side of the street.
    E=edge((18.548,-4.028),(9.291,-3.964))
    w=E.w;head=73.268
    with frame(*E.place()):
        gap=1.248;t=4.91
        wall(w,69.348,head,[(gap-.536,gap+.536,70.532,72.719),
                            (t-.398,t+.398,71.049,72.033)],r,phys=head,weather=True)
        for a,b,z,Z in ((0.,gap-.537,69.958,70.106),(gap+.541,w,69.92,70.106)):
            course_stone(a,b,-.035,z,Z-z,r,ash)
        archway(gap,70.538,1.068,1.883,.2,r,t=.262,lip=.142,plain=True)
        leafgate(gap,70.535,1.066,1.885,.186,r,.159)
        piece(gap-.719,gap+.724,-.079,.19,72.679,72.842,r.choice(honey),r)
        piece(gap-.571,gap+.561,-.079,.191,70.292,70.558,r.choice(ash),r)
        box(gap+.704,-.06,71.792,.106,.117,.248,r.choice(stock))
        box(gap+.704,-.121,71.773,.081,.016,.097,iron)
        for i in range(3):box(gap+.7,-.128,71.843+i*.018,.069,.017,.007,zinc)
        bar(t,.162,71.534,.826,.078,1.076,void)
        for i in range(8):
            bar(t+(.099*i-.3465),.11,71.541,.098,.047,.984,r.choice(shutters))
        for h in (71.007,72.041):
            piece(t-.522,t+.522,-.064,.193,h-.058,h+.074,r.choice(stock),r)
        for u in (t-.403,t+.403):bar(u,.063,71.56,.018,.186,.937,ash[1])
        course_stone(0.,w,-.08,head,.081,r,ash,.783,.356)
        course_stone(-.065,w+.05,-.137,head+.078,.107,r,stock,1.065,.411)
        # Narrow damp courses beneath the coping including pale replacements.
        for i in range(4):
            x=.364+i*2.588
            grate(x,70.652,.139,.056,r)
        control('43 / kitchen board',t,0,71.546)
def low_range(r):
    a,b,c,d=LOW
    low_east(r)
    E=north(a,c,d)
    with frame(*E.place()):
        w=E.w;x=4.797
        lights=[(u,1.321,71.121,72.672,2,'cross') for u in (2.146,7.074,10.088,11.912)]
        slots(w,68.821,72.982,lights,r,gaps=[(x-.859,x+.859,70.081,72.441)],phys=72.982)
        archway(x,70.24,1.701,1.736,.344,r,lip=.161,t=.258,plain=True)
        leafgate(x,70.218,1.702,1.757,.336,r,y=.151,double=True)
        piece(x-1.025,x+1.019,-.238,.269,69.845,70.237,r.choice(stock),r)
        for t in (.645,8.442):
            rain(t,70.11,72.856,r,y=-.188,paint=strap)
            beam((t,-.181,72.982),(t,-.28,72.935),.059,strap,11)
        lamp(3.452,72.171,r)
    E=south(b,c,d)
    with frame(*E.place()):
        slots(E.w,68.936,72.991,[(u,1.536,71.236,72.735,2,'cross')for u in (2.,4.745,8.199,10.896)],r,phys=72.991)
        rain(E.w-.27,70.418,72.813,r,-.199,paint=strap)
    bare(west(a,b,d),68.759,73.161,r)
    hip(a,b,c+.398,d,72.876,74.631,r,cross=True,nose=(.848,.754),tones=coldtiles)
    with frame(*course(11.75,.27)):
        cyl(0,0,74.4,.189,.938,lead,12)
        cyl(0,0,74.884,.247,.104,zincdark,12)
        cyl(0,0,75.004,.279,.173,lead,12,.042)
def high_east(E,r):
    w=E.w
    with frame(*E.place()):
        # Three true window holes, an air brick, and evidence of former
        # services just above. Much more brick here than on the rear.
        slots(w,68.33,79.982,[(5.299,1.127,72.645,73.811,2,'service'),
                   (6.709,.571,72.652,73.837,1,'service'),(5.303,1.11,74.852,76.644,2,'casement')],r,
                   phys=79.982,weather=True)
        cornice(w,76.981,r,.701)
        cornice(w,79.703,r,.581)
        # Flat timber and lead along the exposed end of the hip.
        rain(6.096,70.384,79.723,r,y=-.155)
        for u in (.0,):
            beam((0.,-.066,74.197),(w*.56,-.066,74.203),.021,conduit,9)
            beam((w*.56,-.066,74.203),(w*.56+.173,-.066,74.167),.021,conduit,9)
            beam((w*.56+.173,-.066,74.167),(w,-.066,74.167),.021,conduit,9)
        for x in (.361,1.968,3.953,4.746,6.507,8.652,10.619):box(x,-.063,74.19,.064,.087,.029,iron)
        for x in (.31,w-.57):lamp(x,73.035 if x<2 else 75.681,r)
        grate(3.636,73.628,.391,.418,r,True)
        for u in (4.764,5.911,6.923,9.861):
            grate(u,74.013,.142,.057,r)
        for u in (1.485,8.889):
            grate(u,70.736,.223,.102,r)
        control('43 / white riser and repair',6.096,-.142,70.544)
def high_side(E,r,northside):
    with frame(*E.place()):
        panels=[]
        # Stone cross windows below small through-eaves dormers.
        positions=(1.991,6.155,10.212,14.224)if northside else (2.071,5.593,9.427,13.092)
        holes=[]
        for j,x in enumerate(positions):
            if x>E.w-.789:continue
            width=2.27 if j!=1 else 1.855
            if j==1 and northside:width=2.103
            for h,t in [(70.953,73.447),(74.638,77.089)]:
                if j==1 and northside:continue
                panels.append((x,width,h,t,3,'high' if j in (0,2) else 'plain'))
            holes.append((x-.846,x+.846,78.001,80.192))
        if northside:holes.append((4.257,8.011,70.152,77.36))
        slots(E.w,67.93,79.873,panels,r,phys=79.873 if not northside else 77.416,gaps=holes,weather=True)
        for x in positions:
            if x<E.w-.789:dormer(E_dummy(),x,2.133,77.935,80.541,r,2)
        cornice(E.w,77.468,r,.731)
        for u in ((.41,4.107,8.111,12.459,15.711)if northside else (.228,3.849,7.522,11.328,14.891)):
            if u>E.w-.014:continue
            rain(u,69.432,79.752,r,-.194,paint=r.choice(pearl),head=False)
            beam((u,-.194,79.712),(u,-.373,79.851),.061,r.choice(pearl))
        if northside:
            # Two-storey square bay in the service court.
            p=[(4.169,0.),(4.666,-.619),(7.668,-.619),(8.064,0.)]
            for i,(a,b) in enumerate(zip(p,p[1:])):
                edge0=Edge(a,b)
                with frame(*edge0.place()):
                    slots(edge0.w,67.817,77.363,[(edge0.w/2,edge0.w-.224,h,h+2.143,4 if i==1 else 1,'plain')for h in (70.941,74.693)],r)
                    course_stone(-.061,edge0.w+.061,-.129,77.368,.108,r,honey)
            plate([(u,v,77.415)for u,v in p],.08,lead)
def E_dummy():return Edge((0,0),(1,0))
def upper_range(r):
    a,b,c,d=HIGH
    high_east(east(a,b,c),r)
    high_side(north(a,c,13.11),r,True)
    high_side(south(b,c,10.271),r,False)
    hip(a,b,c+.32,d,79.797,83.287,r,depth=.271,cross=True,nose=(.716,0.),
        cuts={0:[(x-1.031,x+1.031)for x in (1.942,6.106,10.163,14.175)],
              2:[(x-1.031,x+1.031)for x in (5.609,9.131,12.965,16.63)]})
    flue(20.527,2.319,80.477,84.829,2,r,pi/2)
    flue(27.4,1.072,80.545,84.391,2,r,pi/2)
    flue(27.526,9.304,80.78,84.041,1,r,pi/2)
def build(group,r):
    setgroup(group,'43 Woodland · low kitchen and square hatch')
    low_range(r)
    setgroup(group,'43 Woodland · east return and corbelled bays')
    upper_range(r)
