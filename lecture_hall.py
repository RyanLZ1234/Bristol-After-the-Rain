"""Museum Lecture Theatre. The street elevation bends at the second
pilaster uphill from the central door. The ridge keeps going straight."""
from lecture_fabric import *

FOLD=16.46
GABLE=24.027
EDGE=28.216
YARD=4.147
BACK=15.707
H=64.021
LANTERN=(13.707,8.221)
def front(x):return max(.087,.087+(FOLD-x)*.248)
def baylight(x,y,b,t,w,r,glazed=False):
    # Blocked lancets continue above a recessed cill into the brick band.
    a=w/2
    h=t-a*1.84
    col=quarry[3] if not glazed else r.choice(umberlight)
    bar(x,y-.051,(b+h)*.5,w+.076,.126,h-b,shade)
    arch_fill(x,y-.112,h,a+.048,t-h+.064,shade,26,.498)
    skin(x-a+.026,x+a-.026,b+.018,h+.004,col,y-.121)
    arch_fill(x,y-.127,h,a-.021,t-h-.033,col,24,.494)
    for sign in (-1,1):
        bar(x+sign*(a+.026),y-.103,(b+h)*.5,.112,.216,h-b+.065,r.choice(sand))
    for k in range(2):
        mould(x,y-.137-k*.026,h,a-.033+k*.079,t-h-.041+k*.079,.081,.137,r.choice(quarry),24,.494)
    course(x,y-.136,b-.048,w+.187,.214,.081,groundstone[0])
    if not glazed:
        for z in np.arange(b+.237,h+.334,.267):
            bar(x,y-.123,z,w-.083,.006,.006,sand[3])
    else:
        for side in (-1,1):
            off=side*w*.25
            X=x+off
            mould(X,y-.181,h-a*.097,w*.25-.023,.211,.04,.106,r.choice(quarry),18,.397)
            for z in np.arange(b+.226,h-.078,.23):
                bar(X,y-.141,z,w*.47,.016,.008,rib)
            for u in (-.071,.071):bar(X+u,y-.142,(b+h)*.5,.009,.017,h-b,rib)
        bar(x,y-.187,(b+h)*.5,.055,.152,h-b+.122,light)
        for t in (b+.73,b+1.46,b+2.161):bar(x,y-.154,t,w-.119,.066,.018,iron)
def lower_light(r):
    with frame(22.167,-.004,0):
        # Three louvres under a stopped cusped arch, shielded by wire.
        bar(0,0,55.632,1.93,.147,1.366,brown)
        for i in (-1,0,1):
            x=i*.61
            grille(x,-.079,55.006,56.281,.538,r,.054)
            for h in np.arange(55.063,56.244,.089):bar(x,-.168,h,.524,.022,.039,cooper)
        for k in (-1.5,-.5,.5,1.5):bar(k*.61,-.118,55.625,.107,.219,1.401,sand[1])
        course(0,-.154,56.317,2.046,.207,.111,sandstone)
        course(0,-.154,54.941,2.238,.308,.123,capstone)
        arch_fill(0,-.112,56.338,.903,1.237,sill,28,.388)
        crown_arc(0,-.218,56.339,1.829,1.233,.229,quarry,r,.388,22,.139)
        for side in (-1,1):
            # Link the two orders back to the masonry rather than leaving
            # a cut-off cusped shape hovering in front of the tympanum.
            beam((side*.493,-.185,56.368),(side*.467,-.19,56.781),.027,brown,7)
            beam((side*.188,-.185,56.723),(side*.178,-.19,57.018),.028,brown,7)
            mould(side*.683,-.19,56.345,.196,.369,.039,.066,light,12,.422)
            mould(side*.357,-.193,56.704,.169,.201,.037,.067,light,12,.281)
        mould(0,-.206,56.917,.201,.381,.039,.081,light,14,.387)
def wall(r):
    batch('03 · Canted theatre wall')
    for j,(a,b,n) in enumerate(((YARD,FOLD,3),(FOLD,GABLE,2))):
        y0=front(a);y1=front(b)
        w=hypot(b-a,y1-y0)
        with frame(a,y0,0,atan2(y1-y0,b-a)):
            xs=[i*w/n for i in range(n+1)]
            box(w/2,.188,57.127,w,.353,13.771,bed)
            broken(r,.0,w,-.012,52.962,54.782,.213,'wet')
            broken(r,.0,w,-.014,54.782,58.342,.173,'wall',[(x+.126,.89) for x in xs])
            water(r,0.,w,-.029,58.317,.143,.315)
            for h in (54.649,54.792):
                course(w*.5,-.033,h,w+.026,.228,.093,r.choice(groundstone))
            broken(r,.0,w,-.014,58.439,61.236,.158,'ash',[(x-.217,1.38)for x in xs])
            broken(r,.0,w,-.01,61.181,63.877,.083,'tile')
            water(r,0.,w,.012,63.917,.184,.461)
            box(w/2,.141,64.001,w,.544,.076,capstone)
            for k,x in enumerate(xs):
                if j and k==0:continue
                bottom=54.133 if k==n or k==0 and j==0 else 58.223
                bar(x,-.058,(bottom+H)*.5,.438,.298,H-bottom,bed)
                broken(r,x-.219,x+.219,-.21,bottom,63.862,.356,'cut',[(x-.117,.552)])
                course(x,-.045,63.944,.538,.393,.141,capstone)
                if k in (0,n):course(x,-.109,58.291,.541,.347,.159,shade)
            for k in range(n):
                x=(k+.5)*w/n
                if j==1 and k==1:
                    for side in (-1,1):baylight(x+side*.74,-.038,58.817,62.147,.66,r,True)
                else:baylight(x,-.028,58.826,62.157,.423,r)
            pipes=[4.05,w-.343]if j==0 else [.398]
            for k,x in enumerate(pipes):
                z=here(x,-.317)
                rainpipe(x,-.279,z,64.134,r,not j or k==1,-.135,(58.726,))
            for x in ([w-.648] if j==0 else [.734]):
                cyl(x,-.164,59.436,.028,12.631,zinc,10)
                for z in np.arange(55.142,H-.216,1.371):box(x,-.094,z,.106,.206,.039,strap)
    lower_light(r)
    vent(18.293,.007,55.525,.408,1.207,r)
    vent(18.866,.052,57.678,.173,.188,r)

def skin_return(a,b,lo,hi,r,n=0):
    dx=b[0]-a[0];dy=b[1]-a[1]
    w=hypot(dx,dy)
    with frame(*a,0,atan2(dy,dx)):
        box(w/2,.118,(lo+hi)/2,w,.236,hi-lo,bed)
        broken(r,0,w,-.009,lo,hi-.153,.177,'ash',[(0,.62),(w,.38)])
        if hi>63.8:broken(r,.0,w,-.028,61.181,63.877,.083,'tile')
        water(r,.0,w,0.,hi-.09,.168,.354)
        if n:
            for i in range(n):
                x=(i+.5)*w/n
                if hi>63:vent(x,-.066,60.487,.482,1.297,r)
                vent(x,-.077,56.248,.604,.813,r)
            rainpipe(w-.273,-.211,here(w-.273,-.211),hi,r,False,hoppers=(hi-.216,))
def hull(r):
    batch('04 · Lane returns')
    # Outside wall of theatre. Keep the skylight court behind its lower
    # pitched end, between the gallery wall and the back of the lecture room.
    chain=[(GABLE,.087),(24.901,2.129),(24.911,13.781),(22.724,BACK),
           (14.725,BACK),(10.923,14.494),(7.423,13.214),(YARD,11.138),(YARD,front(YARD))]
    for j,(a,b) in enumerate(zip(chain,chain[1:])):
        skin_return(a,b,50.116,H,r,0 if j in (0,2,6,7)else 2 if j==3 else 1)
    prism([(YARD,front(YARD)),(FOLD,.087),*chain[:-1]],63.597,63.827,shade)
    # Service stage and low return behind the north entrance, around 60 m AOD.
    wing=[(-.014,2.801),(4.209,2.801),(4.207,11.154),(7.423,13.213),
          (7.463,20.629),(-.653,19.144)]
    prism(wing,50.757,60.271,course_dark)
    for j in [1,3,4,5]:
        a=wing[j];b=wing[(j+1)%len(wing)]
        dx,dy=b[0]-a[0],b[1]-a[1]
        w=hypot(dx,dy)
        with frame(*a,0,atan2(dy,dx)):
            broken(r,.0,w,-.01,53.022,60.294,.181,'rough',[(.356,1.121),(w-.429,.811)])
            water(r,0.,w,0.,60.352,.144,.355)
            if j in (3,4):
                for x in (w*.193,w*.5,w*.798):
                    vent(x,-.053,58.381,.679,1.204,r)
                    vent(x,-.05,55.771,.681,.834,r)
                rainpipe(.273,-.243,here(.273,-.243),60.41,r,False)
    prism(wing,60.176,60.311,deck)
    for x in (.71,3.649,5.391,6.029):
        for y in ([8.,12.,15.,18.] if x<4 else [16.,18.]):
            cyl(x,y,60.466,.115,.317,zincgrey,9)
            cyl(x,y,60.648,.194,.067,lead,10)
    # The adjacent workshop is lower than the entry gable.
    prism([(24.804,3.354),(28.238,3.371),(28.24,15.742),(26.287,15.886),
           (24.331,15.883),(24.214,13.923)],50.423,61.857,capstone)
    for a,b in [((28.203,15.661),(24.411,15.764)),((24.411,15.764),(24.142,13.524))]:
        skin_return(a,b,50.644,61.946,r,1)
    for j in range(9):
        box(26.605,3.855+j*1.37,61.869,3.042,1.352,.066,deck)


# Hip shell. All cells share their edges with the next facet. The line
# through the centre is a real ridge which reflects the DSM fall towards
# the eastern end. The cupola and vents have their own roof flashings.
LEFT=(8.018,8.216,66.461)
RIGHT=(19.106,8.216,66.898)
TILT=(RIGHT[2]-LEFT[2])/(RIGHT[0]-LEFT[0])
def ridge(x):return LEFT[2]+(x-LEFT[0])*TILT
def slope(x,y):
    return ridge(x)+.383*(min(0.,y-8.216) if y<8.216 else min(0.,8.216-y))
def pitched(r):
    batch('05 · Hipped slate')
    # Split the front at the fold in the stonework. The flat apron drains
    # inside the parapet, whose position departs from the roof's straight eave.
    L,R=LEFT,RIGHT
    A=(4.375,3.351,63.816);B=(16.471,.346,63.83);C=(23.877,.346,63.839)
    D=(24.616,2.488,63.878);E=(24.617,13.683,63.867);F=(22.572,15.461,63.864)
    G=(14.779,15.461,63.869);I=(10.98,14.211,63.81);J=(7.482,12.911,63.827);K=(4.375,11.036,63.866)
    faces=[(A,B,L),(B,R,L),(B,C,R),(C,D,R),(D,E,R),(E,F,R),(F,G,R),(G,L,R),(G,I,L),(I,J,L),(J,K,L),(K,A,L)]
    for i,tri in enumerate(faces):
        face(list(tri),slate)
        # Courses parallel to the eaves, in the plane of each triangle.
        xyz=np.array(tri)
        for z in np.arange(64.02,66.88,.192):
            points=[]
            for a,b in zip(xyz,np.roll(xyz,1,axis=0)):
                if (a[2]<z)!=(b[2]<z):points.append(a+(b-a)*(z-a[2])/(b[2]-a[2]))
            if len(points)==2 and dist(*points)>.34:
                beam(*points,.0078,zincgrey,5)
    for p,q in [(L,R),(A,L),(K,L),(C,R),(D,R),(F,R),(E,R)]:
        beam(p,q,.076,zincgrey,9)
        for j in np.arange(.223,dist(p,q)-.083,.53):
            a=np.array(p)+(np.array(q)-p)*j/dist(p,q)
            b=np.array(p)+(np.array(q)-p)*(j+.047)/dist(p,q)
            beam(a,b,.085,lead,9)
    for x,y in [(8.323,4.14),(19.774,3.647)]:dormer(x,y,r)
    lantern(r)
def dormer(x,y,r):
    z=slope(x,y)
    with frame(x,y,z):
        box(0,.641,-.217,1.317,1.503,1.423,lead)
        bar(0,-.127,.232,1.311,.119,.661,louvres)
        face([(-.654,-.186,.532),(.654,-.186,.532),(0,-.186,1.199)],louvres)
        bar(0,-.207,.364,1.137,.052,.577,glasswall)
        face([(-.552,-.229,.636),(.552,-.229,.636),(0,-.229,1.107)],glasswall)
        for i in range(8):
            h=.107+i*.115
            w=min(1.136,2.411*(1.065-h))
            bar(0,-.254,h,w,.122,.052,distemper)
        for side in (-1,1):
            with frame(side*.361,.698,.918,0,side*.721):
                box(0,0,0,1.043,2.119,.113,slate)
                box(0,-1.044,-.043,1.082,.107,.141,louvres)
                box(0,-1.108,.03,1.109,.055,.052,capstone)
            face([(side*.632,-.086,.183),(side*.632,1.672,.193),(side*.632,1.672,.693),(side*.632,-.086,.693)],lead)
        beam((0,-.394,1.276),(0,1.903,1.276),.063,zincgrey,8)
def lantern(r):
    batch('06 · Round skylight')
    with frame(*LANTERN,0):
        # Twenty-four radial bays over the ventilated drum.
        n=24
        R=2.195
        cyl(0,0,66.453,R,2.814,cooper,n)
        for h,f,b,ma in [(66.785,.108,.112,lead),(66.934,.049,.08,zincgrey),
                         (67.186,.021,.045,lead),(67.393,.019,.041,lead),
                         (67.637,.046,.088,lead),(67.801,.143,.135,zincgrey),
                         (67.934,.157,.078,r.choice(groundstone))]:
            cyl(0,0,h,R+f,b,ma,n)
        for i in range(n):
            u=tau*i/n;v=tau*(i+1)/n
            def q(a,rad,z):return (rad*cos(a),rad*sin(a),z)
            for z in (66.964,67.168,67.372,67.577):
                beam(q(u,R+.022,z),q(v,R+.022,z),.023,lead,6)
            beam(q(u,R+.011,66.844),q(u,R+.011,67.799),.041,zincgrey,7)
            for r0,r1 in [(2.282,1.293),(1.293,.359)]:
                def cone(a,t):return q(a,t,69.246-.553*t)
                a,b,c,d=cone(u,r0),cone(v,r0),cone(v,r1),cone(u,r1)
                face([a,b,c,d],r.choice(lanterns))
                beam(a,d,.035,lead,7)
                beam(a,b,.031,zincgrey,6)
                if i%2==0:beam(a,d,.049,zincgrey,7)
        cyl(0,0,69.047,.44,.159,lead,n)
        cyl(0,0,69.237,.327,.271,zincgrey,16,.217)
        cyl(0,0,69.465,.247,.31,lead,16,.207)
        cyl(0,0,69.654,.298,.117,zincgrey,16)
        cyl(0,0,69.818,.352,.236,lead,16,.047)
        sphere(0,0,69.971,.092,.092,.105,cooper,10,7)
        cyl(0,0,70.261,.022,.585,cooper,7,.013)
