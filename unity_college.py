"""Unity Street 10 and the red-brick return onto Denmark Street.
OSM 289453760, 468150399, 289453747. The rendered wall line is set by
the EA surface returns and street photographs in front of the OSM line.
Open areas are retained. Upper additions and rear yards are inferred.
"""
from merchant_arch import *
import bridge_grade as g, unity_grade as grade
import school_ground as campus
from road_skin import footway
from frog_shops import tag
from math import sqrt
# west d, east d, facade distance from the g.x origin, parapet
A=(26.071,36.036,7.804,32.253)
B=(36.036,40.121,7.348,33.861)
C=(40.121,63.521,8.233,32.267)
D=(63.521,78.197,7.706,32.68)
K=1.623
# Centres of the five Gothic bays read from the western end.
PITCH=4.116
ARCADE=[45.267+PITCH*i for i in range(5)]
def local_front(p):
    a,b,q,_=p
    return frame(-q,-b,0,pi/2)
def cell(a,b,l,r,z,Z,m=RED):
    # Positive q = deeper towards College Green. Positive d = east.
    block(-r,-l,-b,-a,z,Z,m)
def foot(q,d):
    x,y,z=g.world(-q,-d,grade.grade(d) if d<76 else 12.8)
    h=footway().height(x,y,z)
    if h is None:raise ValueError(('college step base',q,d,z))
    return h

def coping(w,h,kind=0):
    string(0,w,18.853)
    if kind==1:
        string(0,w,23.832,2)
        for d in ARCADE:
            for k in range(4):
                u=C[1]-d+(k-1.5)*.326
                if u<.1:continue
                cut(disk(u,23.635,.118,12),-.125,-.091,SHADOW)
                ring(u,-.146,23.635,.113,.023,OLD,12)
                for j in range(4):
                    a=tau*j/4+pi/4
                    ring(u+.069*cos(a),-.152,23.635+.069*sin(a),.044,.016,SAND,8)
    else:string(0,w,23.748,1)
    string(0,w,28.164,1)
    block(0,w,-.035,.046,31.457,31.734,HONEY)
    for j in range(round(w/.229)):
        n=w/round(w/.229)
        box((j+.5)*n,-.079,31.59,n*.6,.14,.122,OLD)
    block(0,w,-.078,.419,h-.135,h,LEDGE)
    block(0,w,-.113,.451,h-.011,h+.052,LEAD)

def finish(w,h,H):
    wall(0,w,10.081,h-.023,H,CLAY,0,.367)
    # Continuous side returns and a second wall behind the recesses.
    block(0,w,.446,.547,10.1,h-.111,RED)
    for x in [0,w-.218]:block(x,x+.218,0,1.135,10.128,h-.109,RED)
def west():
    a,b,q,h=A;W=b-a
    with local_front(A):
        group('Unity  •  western classrooms, 2–3–2')
        holes=[]
        for i,(x,n,w) in enumerate([(1.704,2,1.931),(4.968,3,2.736),(8.297,2,1.874)]):
            for k in range(3):
                opening(holes,x,SILLS[k],HEADS[k],w,n,i*9+k,top=k>0,vented=k==0)
            opening(holes,x,14.38,17.775,w,n,i*9+6,blind=True,vented=True)
        finish(W,h,holes);coping(W,h)
        drain(.189,15.06,32.177)
        drain(W-.147,15.393,32.096)

def number(x,y,z):
    box(x,y,z,.276,.053,.347,BLACK)
    label('10',x,y-.03,z,.271,M('4BBA82','paint'),0,.229,'Narrow')
def lancet(x,z,w,H,holes,high=True):
    h=.594*w if high else .113*w
    b=H-h;L=w*.5
    if high:
        holes.append((x-L,x+L,z,H))
        pts=arch(x,b,w,h,14)
        # Separate spandrel, no brick plane lying across the glass.
        cut(pts+[(x+L,H+.09),(x-L,H+.09)],-.008,.383,CLAY)
        pointed(x,b,w,h)
        for j in (-1,0,1):
            r=.194 if j==0 else .128;u=x+j*.368;v=b+.484-.18*abs(j)
            cut(disk(u,v,r,16),.077,.133,SMOKE)
            ring(u,.037,v,r,.056,PALE,16)
    else:holes.append((x-L,x+L,z,H+.008))
    for j in (-1,1):
        shaft(x+j*(L+.072),z-.062,b+.027,.204,SAND)
        box(x+j*L,.066,(b+z)/2,.143,.284,b-z,OLD)
        u=x+j*w*.24
        block(u-w*.218,u+w*.218,.106,.157,z,b,SMOKE)
        trefoil(u,b-h*.161,w*.425,.016,True)
        if high:
            box(u,-.024,b-.088,w*.5,.133,.103,OLD)
    box(x,.041,(b+z)/2,.144,.334,b-z+.006,PALE)
    box(x,-.046,z-.032,w+.37,.37,.137,LEDGE)
    box(x,-.068,b,w+.37,.181,.123,SAND)
def stair_tower():
    a,b,q,h=B;w=b-a;c=w/2
    group('Unity  •  brass letterplate and twin lancets')
    with local_front(B):
        holes=[];sill=16.827
        holes.append((c-1.091,c+1.091,sill,21.117))
        # Multiple stone rolls, notched lintel, fanlight and recessed door.
        with frame(c,0,0):
            p=arch(0,19.637,2.369,1.352,12)
            cut(p+[(1.185,21.16),(-1.185,21.16)],.002,.357,CLAY)
            pointed(0,19.637,2.369,1.352)
            for i in (-1,1):
                shaft(i*1.189,sill,19.649,.274,SAND)
                box(i*1.043,.137,(sill+19.75)*.5,.216,.652,19.75-sill,HONEY)
                box(i*1.16,-.166,18.234,.122,.106,2.901,OLD)
                box(i*.944,.155,17.909,.114,.393,2.203,SAND)
                cut([(i*.613,19.574),(i*.902,19.156),(i*.981,19.156),(i*.981,19.718),
                    (i*.559,19.718)],-.081,.243,OLD)
                box(i*.452,.361,17.856,.887,.128,2.082,PINE)
                for z,H in [(17.272,.58),(18.271,1.04)]:
                    box(i*.452,.277,z,.711,.053,H,BLACK)
                    box(i*.452,.234,z,.604,.053,H-.08,PINE)
                box(i*.168,.193,17.729,.074,.044,.377,GILT)
                beam((i*.166,.173,17.682),(i*.166,.181,17.992),.024,GILT,10)
                box(i*.437,.185,19.332,.849,.066,.738,SMOKE)
            box(0,.139,19.319,.083,.113,.855,SAND)
            box(0,.111,18.954,1.869,.127,.145,BAND)
            box(0,.07,19.741,2.017,.231,.211,SAND)
            cut(arch(0,19.781,2.118,.992),.091,.297,RED)
            number(.986,-.219,18.212)
            box(-1.374,-.131,18.204,.155,.063,.324,BAND)
            for z in (18.211,18.154,18.097):beam((-1.37,-.162,z),(-1.37,-.172,z),.014,GILT,8)
            campus.front_stairs(sill)
        lancet(c,21.407,1.918,24.384,holes,False)
        lancet(c,24.928,2.061,31.384,holes,True)
        string(0,w,21.245,1);string(0,w,24.68,1);string(0,w,h-.175,1)
        finish(w,h,holes)
        block(0,w,-.053,.402,h-.131,h+.03,LEDGE)

def central():
    a,b,q,h=C;w=b-a
    group('Unity  •  five blind arches, rosettes and vents')
    with local_front(C):
        H=[]
        for x in [b-ARCADE[-1]+(i-.5)*PITCH for i in range(6)]:
            for z,Z in [(19.01,21.184)]:
                box(x,-.054,(z+Z)*.5,.277,.231,Z-z,OLD)
                box(x,-.171,(z+Z)*.5,.064,.127,Z-z,PALE)
                for k in range(4):box(x,-.173,z+.133+k*.589,.26,.06,.213,REPAIR)
            fleuron(x,-.243,21.248,.19,OLD,7)
        for i,d in enumerate(ARCADE+[41.469]):
            x=b-d
            width=1.895 if i!=5 else .883;n=2 if i!=5 else 1
            for j in range(3):
                opening(H,x,SILLS[j]-(.273 if i==5 and j==0 else 0.),HEADS[j],
                     width,n,64+i*7+j,top=j>0,vented=(j==0))
            if i!=5:pointed(x,21.285,PITCH-.024,2.161)
        for i,(d,n,width) in enumerate([(41.42,1,.844),(45.127,2,1.894),(49.534,1,.995),
                                     (58.078,1,.922),(61.52,2,1.856)]):
            x=b-d
            if i==2:
                H.append((x-.514,x+.514,14.369,17.719))
                slats(x-.509,x+.509,14.369,17.717,.107,ASH,.092)
                for j in (-1,1):box(x+.583*j,.045,16.043,.218,.328,3.469,OLD)
                vent(x,18.049,.99,1)
            else:campus.low_lights(H,x,width,n,[15.681,15.365,15.22,14.988,14.882][i],17.781,i)
        x=b-54.247
        H.append((x-1.399,x+1.399,14.627,17.724))
        campus.drive(x)
        campus.cabinet(b-56.696,15.113)
        finish(w,h,H);coping(w,h,1)
        for d in [40.517,47.853,56.152,63.283]:drain(b-d,14.338,h-.07,.312)
def areas():
    campus.areas()

def gold(name,x,y,z,w,h,vertical=False,turn=0):
    # Small hand-built relief strokes for the historic 華人行 shop sign.
    # The shop lettering is editable as part of the same batch.
    hua=[[(.063,.798),(.935,.825)],[(.337,.969),(.357,.71)],[(.713,.979),(.646,.707)],
        [(.184,.681),(.832,.707)],[(.08,.476),(.922,.504)],[(.182,.315),(.864,.336)],
        [(.106,.181),(.942,.196)],[(.515,.694),(.492,.046)],[(.296,.647),(.292,.335)],
        [(.723,.673),(.697,.345)]]
    ren=[[(.533,.943),(.48,.576),(.37,.341),(.22,.161),(.051,.051)],
         [(.492,.665),(.582,.454),(.74,.229),(.936,.087)]]
    hang=[[(.39,.921),(.234,.738),(.071,.633)],[(.444,.68),(.264,.484),(.047,.324)],
          [(.27,.466),(.251,.033)],[(.533,.803),(.89,.843)],[(.416,.544),(.971,.58)],
          [(.783,.552),(.766,.088),(.724,.054),(.584,.134)]]
    with frame(x,y,z,turn):
        for i,gl in enumerate([hua,ren,hang]):
            cx=0 if vertical else (i-1)*w/3
            cz=(1-i)*h/3 if vertical else 0
            a=w*.803 if vertical else min(w*.242,h*1.143)
            c=h*.267 if vertical else h*.899
            for j,line in enumerate(gl):
                p=[(cx+(u-.5)*a,cz+(v-.5)*c) for u,v in line]
                stroke(p,-.008,.019,c*(.064 if j%2 else .053),GOLD)
                if j%3==0:
                    x,z=p[-1]
                    cut([(x,z+c*.045),(x+c*.063,z),(x-c*.045,z-c*.035)],-.019,-.006,GILT)

def rose(x,y,z,r,petals):
    ring(x,y,z,r,.076,SAND,26)
    ring(x,y-.047,z,r-.039,.022,OLD,24)
    ring(x,y,z,r*.301,.046,HONEY,14)
    for j in range(petals):
        a=tau*j/petals
        with frame(x,y,z,0,a):
            rr=.292*r
            ring(0,-.016,r*.607,rr,.057,CARVE,16)
            cut(disk(0,.617*r,rr-.018,10),.049,.093,BLACK)
def pointed_gate(x,sill):
    with frame(x,.288,-.114):
        campus.porch(sill+.114)
        campus.left_return()
    block(x-1.478,x+1.478,-.165,.048,16.689,18.824,CLAY)
        # Raised gable and tracery share the plane of the ledge.
    with frame(x,-.544,-.114):
        block(-1.688,1.688,-1.004,.903,16.837,17.316,RED)
        cut([(-1.712,17.28),(1.712,17.28),(0,19.506)],-1.008,.086,CLAY)
        cut([(-.824,18.525),(.824,18.525),(.674,18.73),(-.674,18.73)],-1.042,-.981,HONEY)
        stroke([(-1.832,17.32),(0,19.642),(1.832,17.32)],-1.045,.492,.102,LEDGE)
        stroke([(-1.829,17.238),(0,19.545),(1.829,17.238)],-1.079,.288,.084,OLD)
        # A dark back to the carved fanlight with three pierced motifs.
        lens=arch(0,16.792,2.668,1.442,14)
        cut(lens+[(1.326,16.581),(-1.326,16.581)],-1.049,-.962,SHADOW)
        with frame(0,-.939,0):pointed(0,16.792,2.755,1.587,False,True)
        with frame(0,-1.089,0):
            rose(0,0,17.462,.454,7)
            for j in (-1,1):rose(.766*j,0,17.135,.227,4)
            stroke([(1.231*cos(pi*i/16),16.656+.281*sin(pi*i/16)) for i in range(17)],
                   -.017,.149,.093,PALE)
        for i in (-1,0,1):
            box(i*.206,-1.044,18.977-.141*abs(i),.078,.086,.419,IRON)
        turn(0,-1.073,[(19.304,.074),(19.515,.069),(19.654,.089),(19.691,.049),
                         (19.961,.032),(20.19,.021)],OLD,10)
        fleuron(0,-1.142,19.98,.183,LEDGE,5)

def return_side():
    a,b,q,h=D;w=b-a
    with local_front(D):
        group('Unity  •  gabled gate, numbered grille and rose')
        H=[];X=b-66.829
        pointed_gate(X,14.431)
        H.append((X-1.185,X+1.185,14.111,17.972))
        for k,(d,n,W) in enumerate([(66.782,3,2.617),(71.276,1,1.091),(73.047,1,1.091),(76.361,2,2.039)]):
            x=b-d
            for v in range(3):
                opening(H,x,SILLS[v],HEADS[v],W,n,242+5*k+v,top=v>0,vented=v==0)
        opening(H,b-76.361,14.026,17.772,2.037,2,255,vented=True)
        x=b-72.053
        H.append((x-1.715,x+1.715,13.295,17.83))
        for j in (-1,1):
            box(x+1.793*j,.034,15.704,.276,.36,4.22,HONEY)
            box(x+1.668*j,-.063,15.699,.088,.286,4.252,OLD)
            vent(x+j*.892,18.051,1.374,1)
        box(x,.18,15.501,3.47,.273,4.757,BAND)
        for i in range(4):
            box(x+(i-1.5)*.851,.037,15.259,.813,.048,3.842,M('202424'))
        for z in (13.902,14.964,16.953):box(x,-.013,z,3.325,.075,.045,BLACK)
        box(x,.012,17.429,3.376,.161,.833,BLACK)
        label('WAH  YAN  HONG   ORIENTAL  FOOD  SPECIALISTS',x,-.076,17.698,.114,GOLD,0,3.288,'Narrow')
        gold('sign',x,-.081,17.334,2.253,.452)
        for i in range(4):
            u=x-2.296+i*.156
            cyl(u,-.134,14.45,.017,1.557,IRON,8)
            cyl(u,-.134,15.216,.031,.149,IRON,6,.002)
        for z in (14.011,15.063):box(x-2.063,-.14,z,.579,.053,.031,IRON)
        campus.forge.grille(b-76.361,-.22,-.95,.95,14.042,15.337,board=.454)
        for i in range(2):
            tag(b-76.848+.963*i,.016,14.647,.431,.581,64+i)
        finish(w,h,H);coping(w,h)
        drain(b-74.571,13.557,32.54)
        string(0,3.413,23.76,2)
        for j in range(6):
            u=.397+.481*j
            fleuron(u,-.136,23.57,.154,OLD,5)
        for u in [.476,3.044]:fleuron(u,-.186,23.282,.186,CARVE,7)


def round_corner(cx=-9.329,long=78.197,r=K):
    """Quarter round at the head of Denmark Street. Retain solid soffits."""
    group('Denmark  •  round return and hanging shaft')
    with frame(cx,-long,0):
        def pie(q,z,Z,m):
            p=[(q*cos(i*pi/28),q*sin(i*pi/28)) for i in range(-14,1)]
            prism([(0.,0.),*p],z,Z,m)
        pie(r,10.093,32.579,CLAY)
        pie(r+.042,32.579,32.711,LEAD)
        for z in (18.82,23.765,28.157):
            pie(r+.149,z-.118,z+.067,OLD)
            pie(r+.185,z+.067,z+.139,LEDGE)
        # The corner shaft and its foliate corbel nest just below the
        # projecting stone ledge, instead of protruding through the roof.
        with frame(0,0,0,pi/4):
            q=-r-.144
            turn(0,q,[(19.433,.046),(19.524,.156),(19.783,.23),(19.888,.31),(19.927,.248),
                (20.031,.287),(20.13,.193),(20.207,.17),(21.738,.151),
                (21.823,.17),(21.917,.238),(22.009,.265),(22.181,.31)],OLD,24)
            for v in (20.031,21.874):
                turn(0,q,[(v,.222),(v+.046,.229),(v+.09,.197)],LEDGE,18)
            block(-.302,.302,q-.17,-r+.154,22.148,22.291,HONEY)
            for j in range(5):
                with frame(0,q,0,(j-2)*.597):
                    fleuron(0,-.167,19.773,.087,CARVE,5)
            turn(0,-1.332,[(23.106,.056),(23.226,.215),(23.387,.408),(23.486,.635),
                 (23.57,.764),(23.653,.815),(23.816,.809),(23.886,.847)],OLD,24)
            for j in range(8):
                a=pi*(j+.5)/8
                fleuron(.611*cos(a),-1.362-.583*sin(a),23.454,.127,CARVE,5)

def build():
    import denmark
    t.init();st._init()
    import college_masonry
    college_masonry.PANS.clear()
    with frame(*g.O,0,g.THETA):
        west();central();stair_tower();areas();return_side();round_corner()
        denmark.build()
        import merchant_roof
        merchant_roof.build()
