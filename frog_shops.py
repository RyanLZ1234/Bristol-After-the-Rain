"""Frogmore Street in the lee of the viaduct, up to the bend at Orchard St.
The six Doric columns noted at the rear of Unity St 4 by Historic England
1202649 are visible on the Frogmore frontage, not in the rear service well.
Structural frontages use separate shop, core and roof plans. Sign graphics,
flag folds, small plant equipment and the enclosed wells are interpretations.
"""
from kit import *
import unity_front as f,unity_site as u,terrace as t
from harris import turn,cut,block
from college import ring,stroke
from chambers import cut as clip
from random import Random
C='Frogmore  /  Orchard Street bend'
LOTS={292008220:(5,4,'Pink return'),292008227:(2,1,'Doric colonnade'),
      329050809:(1,2,'Twinned sashes'),380874331:(2,3,'No 7'),
      380874326:(2,3,'Queenshilling')}
M=t.M
JOIN=M('DBD8C6');COAL=M('343638');PINE=M('234B50');SOIL=M('5F584E','stone.leached')
BRICK=M('98654C','brick');PINK=M('B82D6C','paint');STRAW=M('BAAD91','brick')
GRIT=M('A89579','stone.leached');GLASS=M('627882','window');STEEL=M('6D716F','metal')
LIME=M('D3CDBC','render');STAIN=M('BAAF9E','render.viaduct');LIGHT=M('F4C379','glow')
BAND=M('242326','iron');BLACK=M('14141A');SOFT=M('9B9693','stone.portland')
LIP=M('BCB19E','stone.portland');TEAL=M('225665');BURG=M('5C3331')
FLEX=M('AB8365','rust');CLOUD=M('A2AAAF','iron');DRIP=M('6C6C5D','stone.leached')
def profile(i):
    j,k,name=LOTS[i];P=u.lots()[i]
    a=P[j];D=P[k]-a;w=hypot(*D);x,y=D/w;T=np.array([[x,y],[-y,x]])
    q=(P-a)@T.T
    return a,atan2(y,x),w,q.tolist()
def group(i,name):
    setgroup(C,'%d  /  '%i+LOTS[i][2]+'  •  '+name)
def wrap(q,y,Y,b,h,m):
    prism(clip(clip(q,y),Y,True),b,h,m)
def ribbon(a,b,z,w=.103,m=COAL,depth=.148,y=-.036):
    box((a+b)*.5,y,z,b-a,depth,w,m)
def mullions(a,b,z,h,div=2,mid=0.,y=.068,seed=83,j=JOIN,clear=False):
    # Glazing sits behind its jambs. Top hopper lights and vents are separate.
    G=Random(seed).choice(t.GLAZES) if not clear else t.M('566876','glass')
    X=(a+b)*.5
    box(X,y+.082,z+h*.5,b-a,.054,h,G)
    for i in range(div+1):
        x=a+(b-a)*i/div
        box(x,y-.006,z+h*.5,.064,.092,h+.088,j)
        box(x,y+.014,z+h*.5,.112,.084,h,j)
    for Z in (z,z+h):
        box(X,y,z+(Z-z),b-a+.142,.213,.061,j)
    if mid:box(X,y-.023,z+h*mid,b-a,.134,.048,j)
    box(X,y-.126,z-.061,b-a+.275,.331,.081,SOIL)
def fen(x,z,w,h,seed,join=JOIN,split=2,blind=False):
    f.sash(x,z,w,h,split,1 if split==2 else 2,seed,.371 if blind else .07,join=join)
    box(x,-.037,z-.034,w+.233,.316,.077,DRIP)
    box(x,.045,z+h+.059,w+.08,.216,.129,LIP)
def wall(a,b,z,Z,holes,m,y=0.,Y=.294):
    # Subtract the union of rectangular apertures from this masonry bin.
    lines=sorted({a,b,*[max(a,min(b,p)) for l,r,u,v in holes for p in (l,r)]})
    for l,r in zip(lines,lines[1:]):
        if r-l<.001:continue
        lo=z
        for u,v in sorted((u,v) for j,k,u,v in holes if j<r-.001 and k>l+.001 and u<Z and v>z):
            block(l,r,y,Y,lo,u,m);lo=max(lo,v)
        block(l,r,y,Y,lo,Z,m)
def slats(a,b,z,Z,y=.053,tint=COAL,pitch=.069):
    W=b-a;X=(a+b)*.5
    box(X,y+.043,(z+Z)/2,W,.084,Z-z,tint)
    for x in (a,b):box(x,y-.037,(z+Z)/2,.097,.165,Z-z,BAND)
    for h in np.arange(z+.052,Z,pitch):
        box(X,y-.008,h,W,.047,pitch*.311,BAND)
        box(X,y-.021,h+.008,W-.04,.038,pitch*.092,STEEL)
def fan(x,y,z,w,m=COAL):
    # An air-conditioning condenser, including wire grille and supports.
    H=w*.774
    box(x,y,z,w,.409,H,m)
    xx=x-w*.083
    beam((xx,y-.204,z),(xx,y-.221,z),H*.455,BLACK,22)
    for k in range(5):
        with frame(xx,y-.226,z,0,tau*k/5):
            box(.192*H,0,0,.364*H,.018,H*.124,COAL)
    beam((xx,y-.251,z),(xx,y-.232,z),H*.101,STEEL,12)
    for q in (.167,.28,.362,.432):ring(xx,y-.249,z,H*q,.008,BAND,20)
    for s in (-1,1):
        X=x+s*w*.337
        box(X,y,z-H/2-.048,.046,.57,.084,STEEL)
        beam((X,y-.16,z-H/2-.062),(X,y+.251,z-H/2-.314),.019,STEEL)
    for k in range(4):box(x+w*.382,y-.214,z+(.197-.089*k)*H,.114,.01,.015,BAND)
def tag(x,y,z,w,h,seed):
    """Original event cards behind metal frames."""
    rr=Random(seed)
    words=['AFTER','LOOP','LIVE','ECHO','FLOW','NIGHT','RHYTHM']
    bk,ink=rr.choice([(BLACK,M('DEDC71')),(M('F6B384'),BAND),(M('314859'),M('F06886')),
                       (M('BAD649'),BLACK),(BLACK,LIP),(M('64959E'),JOIN)])
    box(x,y,z,w+.059,.079,h+.052,STEEL)
    box(x,y-.044,z,w,.041,h,bk)
    label(rr.choice(words),x,y-.069,z+h*.313,h*.208,ink,0,w*.911,'Sans')
    label('%02d  /  %02d'%(rr.randrange(1,29),rr.randrange(1,12)),x,y-.07,z-.326*h,h*.136,ink,0,w*.85,'Narrow')
    for j in range(6):
        W=rr.uniform(.409,.874)*w
        box(x+(W-w)*.5+w*.063,y-.067,z+h*(.169-j*.062),W,.008,h*.034,ink)
def weed(a,b,y,z,r):
    # Short rooted annuals in a wet joint. The random stream is local.
    from frogmore_front import LEAF
    for j in range(round((b-a)*26)):
        x=r.uniform(a,b);Y=y+r.uniform(-.047,.035);H=.022+r.random()**2*.361
        X=x+r.uniform(-.076,.076)
        beam((x,Y,z),(X,Y-.033,z+H),.0046,LEAF[2],4)
        for k in range(4):
            f0=r.uniform(.336,1.);p=x+(X-x)*f0;q=Y-f0*.033;h=z+H*f0
            L=r.uniform(.034,.113)*(-1 if k%2 else 1);v=r.uniform(.018,.068)
            mesh([(p,q,h),(p+.517*L,q-.032,h+v*.8),(p+L,q-.007,h+v),
                  (p+L*.521,q+.02,h+v*.6)],[(0,1,2),(0,2,3)],r.choice(LEAF[:7]))
def pitches(W,Y,R,Z,H,E,m,offset=.0):
    # Unequal depths, ridge parallel to the street. Side closures run
    # between both eaves and are visible in the service courts.
    x=offset
    V=[(x,Y,Z),(W,Y,Z),(W,R,H),(x,R,H),(W,E,Z),(x,E,Z)]
    mesh(V,[(0,1,2,3),(3,2,4,5),(0,3,5),(1,4,2),(0,5,4,1)],m)
    beam(V[3],V[2],.078,m,8)
    for e in (Y,E):beam((x,e,Z),(W,e,Z),.078,t.IRON)
def basement(W,q):
    i=292008227
    group(i,'Paired roofs and light well')
    base=12.546;H=17.167;Z=22.693
    # The front edge stays high. A slim range returns along the eastern
    # party line. The remainder drops in two steps towards the well.
    prism(clip(q,.411),10.526,18.852,BRICK)
    # The ground body under the arcade is set back behind the infill.
    # The triangular cheek of the pitched roof closes each party wall.
    wrap(q,.27,5.397,18.829,Z,STAIN)
    wrap(q,5.34,7.762,18.753,22.129,BRICK)
    wrap(q,7.744,10.27,18.735,20.189,BRICK)
    block(W-1.045,W,.34,12.731,17.9,25.432,BRICK)
    block(W-.926,W-.076,.417,12.707,25.4,25.621,DRIP)
    pitches(W,.091,2.618,Z-.054,23.744,5.561,t.SLATE)
    pitches(W,5.354,6.384,22.093,22.694,7.85,t.SLATE)
    for d,z in ((7.979,20.232),(10.336,18.957)):
        block(2.191,W-1,d,d+.935,z-.322,z,STEEL)
        for x in (4.233,6.417):
            box(x,d+.63,z+.054,1.544,.921,.092,GLASS)
            for s in (-1,0,1):box(x+.703*s,d+.63,z+.114,.047,.933,.05,STEEL)
    f.stack(W-.483,3.22,25.551,26.389,3,4)
    f.stack(.238,3.759,22.208,24.676,7,3)
    group(i,'Upper sashes')
    holes=[]
    for k,x in enumerate((W*.201,W*.5,W*.789)):
        for j in (0,1):
            if j==1 and k==1:continue
            z=17.385 if not j else 20.591
            h=1.916 if not j else 1.572
            if k==1:z+=.88;h-=.88
            holes.append((x-.576,x+.576,z,z+h))
            fen(x,z,1.152,h,54+20*j+k,JOIN,2,j+k==3)
    wall(0,W,H,Z,holes,STAIN)
    for a,h,d,m in [(Z,.113,.111,DRIP),(Z+.044,.038,.145,STEEL),(H+.217,.117,.35,DRIP)]:
        f.edges(0,W,a,[(0,h,d,m)])
    for h,l,d,m in [(.455,2.036,.171,GRIT),(.934,2.223,.278,SOIL),(1.038,2.249,.361,DRIP)]:
        box(W*.5,-.124,H+h,l,d,.834 if h==.455 else .124,m)
    box(W*.5,-.267,H+.612,.298,.118,.221,t.M('963E2D'))
    group(i,'Six columns and recessed doors')
    # Exterior Doric order. Six free columns with the barred openings
    # behind, between the central pair and the flanking service doors.
    axes=np.linspace(.407,W-.364,6)
    slab=13.557;cap=16.502;front=-.112
    for j,x in enumerate(axes):
        turn(x,front,[(12.992,.249),(slab,.248),(slab+.288,.239),
                       (cap-.289,.189),(cap-.227,.207),(cap-.192,.209),
                       (cap-.172,.192),(cap-.096,.261),(cap-.09,.288)],SOFT,22)
        box(x,front,cap-.033,.64,.61,.111,LIP)
        box(x,front,slab-.276,.54,.545,.617,BAND)
        for k in range(18):
            a=tau*k/18
            cyl(x+.207*cos(a),front+.207*sin(a),cap-.201,.019,.052,DRIP,6)
        box(x,-.222,cap+.226,.154,.231,.443,BAND)
    for h,d,w,m in [(cap+.257,.612,.567,BAND),(cap+.546,.714,.124,BLACK),
                    (cap+.657,.89,.105,COAL),(cap+.742,.953,.066,DRIP)]:
        box(W*.5,-.061,h,W,d,w,m)
    for x in np.arange(.22,W,.371):
        box(x,-.42,cap+.574,.167,.061,.127,BLACK)
        for j in range(3):box(x+(j-1)*.042,-.459,cap+.549,.019,.026,.082,SOFT)
    for j,(a,b) in enumerate(zip(axes,axes[1:])):
        x=(a+b)/2;w=b-a
        block(a,b,.213,.433,base,cap,BAND)
        if j in (0,4):
            block(a+.185,b-.185,-.198,.449,base,13.148,SOIL)
            for s in (-1,1):
                X=x+s*(w-.419)*.25
                box(X,.162,14.468,(w-.433)*.5,.143,2.648,BLACK)
                box(X,.162,15.966,(w-.429)*.5,.119,.468,BAND)
                if j:
                    slats(X-.212,X+.212,13.352,13.766,.06,BLACK)
                else:
                    sphere(x+s*.091,.061,14.132,.039,.047,.036,STEEL)
            if j==0:brand45(x,.067,16.031,.779)
            else:
                beam((x,.031,16.063),(x,.162,16.063),.188,BLACK,12)
                ring(x,.021,16.063,.162,.022,COAL)
            continue
        box(x,.047,15.039,w-.369,.098,2.964,COAL)
        for X in np.arange(a+.254,b-.189,.12):
            box(X,-.073,15.756,.026,.038,1.414,BAND)
            cyl(X,-.073,16.414,.048,.104,COAL,5,.003)
        for z in (15.114,16.273):box(x,-.058,z,w,.063,.039,BAND)
        block(a,b,-.371,.136,12.961,slab,BAND)
        # Curved battered lower infill meets each column without covering it.
        with frame(b,0,0,pi/2):
            cut([(-.338,slab),(-.155,slab+.169),(-.04,slab+.374),(.014,slab+.675),(.14,slab+.687),(.14,slab)],-.012,w+.013,COAL)
        if j<3:tag(x,-.104,14.592,.693,.524,754+j)
        else:
            tag(x,-.102,14.592,.736,.533,711)
            fan(x,-.226,16.043,.873)
    for x in (.03,W-.034):box(x,-.037,14.713,.228,.421,3.591,BAND)
    beam((.084,-.389,cap+.274),(W-.337,-.388,cap+.274),.014,STEEL)
    for x in np.linspace(.39,W-.36,6):
        box(x,-.389,cap+.199,.064,.082,.18,BAND)
        beam((x,-.422,cap+.119),(x,-.466,cap+.076),.038,STEEL)
    X=.672*W
    box(X,-.692,16.927,.062,.654,.799,BLACK)
    for s in (-1,1):
        with frame(X+.034*s,-.702,16.927,s*pi/2):
            brand45(0,-.008,0,.544)
    for x in (1.344,6.531,8.229):weed(x,x+.604,-.204,H+.121,Random(73+round(30*x)))
def brand45(x,y,z,w):
    ring(x,y-.008,z+w*.122,w*.174,w*.025,JOIN,20)
    for k in range(3):
        a=tau*k/3
        ring(x+w*.079*sin(a),y-.011,z+w*(.122+.078*cos(a)),w*.067,w*.022,JOIN,10)
    label('basement',x,y-.016,z-w*.139,w*.15,JOIN,0,w*.928,'Light')
    label('45',x,y-.017,z-w*.261,w*.155,JOIN,0,w*.476,'Roman')


def pair(W,q):
    i=329050809;group(i,'White front and two ranks of paired sashes')
    H=16.972;top=22.672
    prism(clip(q,.245),10.553,18.663,BRICK)
    wrap(q,.273,5.791,18.65,top,LIME)
    wrap(q,5.721,8.821,18.483,19.531,DRIP)
    pitches(W,.131,3.102,top-.052,24.115,5.862,t.SLATE)
    f.stack(.436,2.791,22.464,24.813,4,4)
    holes=[]
    for a in (.264,.736):
        for s in (-1,1):
            for j in (0,1):
                x=W*a+s*.517;z=17.778+j*2.749;h=1.923-j*.366
                fen(x,z,.886,h,31+j+round(x*17),JOIN,3,j>0 and s==1)
                holes.append((x-.443,x+.443,z,z+h))
    wall(0,W,H,top,holes,LIME)
    f.edges(0,W,top,[(0,.084,.21,LIP),(-.083,.113,.137,DRIP),(-.153,.066,.161,LIP)])
    block(0,W,-.115,.288,12.263,H,COAL)
    ribbon(0,W,H,.125,BAND,.224,-.153)
    ribbon(0,W,13.098,.238,BAND,.175,-.121)
    X=W*.518
    box(X,-.159,14.519,1.127,.153,3.022,BAND)
    box(X,-.239,14.443,.997,.057,2.823,COAL)
    box(X+.431,-.304,14.185,.083,.13,.232,STEEL)
    box(X,-.281,14.717,.315,.04,.142,TEAL)
    for i in range(2):
        x=(.223+.552*i)*W
        box(x,-.15,15.193,2.59,.177,1.696,BAND)
        for k in range(3):tag(x+(k-1)*.8,-.289,14.761,.749,1.106,63+i*7+k)
        box(x,-.242,15.344,2.64,.192,.107,COAL)
        for k in range(9):
            box(x,-.241,15.414+k*.063,2.28,.042,.028,BLACK)
    cyl(.154,-.182,17.82,.056,9.807,BAND,8)

def pink_part(w,right):
    H=17.467;top=27.644
    holes=[]
    if not right:
        for j in range(3):
            for a in (1.179,3.409):
                z=18.117+3.479*j
                holes.append((a-.727,a+.727,z,z+1.758))
                mullions(a-.727,a+.727,z,1.758,2,.755,.104,31+j+round(a*11),BAND)
            x=4.727 if j==0 else 4.049
            box(x,-.056,18.995+j*3.316,.51,.117,.643,CLOUD)
            for k in range(11):
                box(x,-.121,18.727+j*3.316+.056*k,.435,.067,.041,BAND)
        for j in range(3):
            x=6.522;z=16.366+j*3.55
            h=1.145 if not j else 1.26
            holes.append((x-.937,x+.937,z,z+h))
            mullions(x-.937,x+.937,z,h,3,0.,.096,17+j,BAND)
        wall(0,w,H,top,holes,STRAW)
        wall(0,w,12.728,H,holes+[(.284,4.408,13.127,17.14),(5.586,7.466,13.117,15.684)],PINK)
        block(.266,4.446,.438,1.023,12.526,H,COAL)
        slats(.268,4.431,13.106,17.142,.197,COAL)
        for k in range(2):
            fan(.873+k*1.059,-.118,16.593,1.008,CLOUD)
        # Three steps lead into a recessed blue-black fire door.
        block(5.588,7.47,.064,1.64,15.662,16.341,PINK)
        for side in (-1,1):
            box(6.52+side*.922,.715,14.499,.081,1.41,2.641,PINK)
            box(6.522+side*.45,1.18,14.601,.89,.127,2.195,BAND)
        slats(5.813,6.441,13.916,14.223,1.091,STEEL,.059)
        for k in range(3):
            box(6.521,.106+.283*k,13.118+.152*k,1.869,.314,.199,SOIL)
        box(6.526,1.173,13.384,1.884,.947,.429,COAL)
        box(6.537,.727,15.628,.511,.337,.071,LIGHT)
        tag(5.072,-.124,14.48,.392,.767,22)
        cyl(4.976,-.078,15.853,.018,3.191,BAND,7)
        sign=5.562
    else:
        for j in range(3):
            for x in (1.254,3.537):
                z=17.714+3.464*j
                holes.append((x-.722,x+.722,z,z+1.814))
                mullions(x-.722,x+.722,z,1.814,2,.746,.11,209+round(x*22)+j,BAND)
        wall(0,w,H,top,holes,STRAW)
        wall(0,w,12.596,H,[(.366,2.573,13.081,15.706)],PINK)
        slats(.398,2.512,13.059,15.723,.085)
        box(1.456,-.012,15.533,2.259,.149,.389,BAND)
        box(1.456,-.192,16.122,2.813,.216,.89,BLACK)
        label('omg',1.457,-.314,16.169,.951,PINK,0,2.524,'Roman')
        label('B  A  R',1.43,-.312,15.855,.184,JOIN,0,.695,'Sans')
        for j,x in enumerate((.092,2.976,w-.315)):
            tag(x,-.118,14.77,.394,.64,41+j)
            cyl(x,-.061,15.914,.022,1.426,BAND,8)
        box(3.925,-.043,14.989,1.417,.167,1.148,PINK)
        ribbon(3.163,4.617,14.361,.161,PINK,.229,-.069)
        sign=0.
    f.edges(0,w,H,[(0,.094,.14,STEEL),(.073,.053,.16,DRIP)])
    f.edges(0,w,top,[(-.112,.117,.13,SOIL),(-.022,.078,.154,STEEL)])
    ribbon(0,w,13.018,.229,BAND,.269,.078)
    ribbon(0,w,16.589,.04,COAL,.06,-.057)
    if not right:ribbon(0,w,17.342,.036,COAL,.057,-.085)
def omg(W,q):
    group(292008220,'Shutters and staggered stair windows')
    # Two slightly different bearings. The service shutter and stair are
    # on the longer face, the smaller entrance on the turn towards the bridge.
    A,B=q[4],q[3];D=dist(A,B)
    a=atan2(B[1]-A[1],B[0]-A[0])
    prism(clip(q,1.436),10.26,27.491,STRAW)
    prism(clip(q,1.418),27.426,27.569,STEEL)
    for x,y,angle,w,right in [(0.,0.,0.,W,False),(*A,a,D,True)]:
        with frame(x,y,0,angle):
            pink_part(w,right)
            block(.063,w-.084,.272,1.634,17.46,27.599,STRAW)
            block(.013,w-.019,.008,1.602,27.508,27.654,STEEL)
            for s in (.034,w-.041):
                box(s,.729,19.414,.114,1.418,16.314,STRAW)
    group(292008220,'Stair enclosure and vented roof')
    block(2.517,8.817,.381,4.201,27.501,28.543,STRAW)
    pitches(8.892,.347,3.389,28.474,29.681,4.268,STEEL,2.487)
    block(4.061,6.173,6.779,9.584,27.416,28.363,COAL)
    for y in (7.366,8.946):
        for k in range(13):
            box(5.112,y-.579+k*.091,28.362,1.872,.028,.056,CLOUD)
    for X in (2.618,10.341):
        box(X,9.691,27.669,1.193,1.862,.262,DRIP)
        box(X,9.691,27.844,1.041,1.721,.099,GLASS)
    for k in range(8):
        box(.931+k*1.74,7.526,27.572,.029,9.694,.035,STEEL)


def no_seven(W,q):
    group(380874331,'Blue door and narrow teal return')
    wallstone=M('9C826A','brick');rust=M('8F4636','brick')
    a=1.364;top=21.738
    # Cadastral line is not the visible join: the narrow teal bay is
    # adjacent to the two-wide fan of gauged brick heads.
    prism(clip(q,.386),11.7,21.286,wallstone)
    prism(clip(q,.269),21.231,21.559,t.SLATE)
    block(0,W,.178,.327,21.517,top,wallstone)
    f.stack(3.324,3.616,21.499,22.104,1,3)
    for x in (.219,W-.193):
        box(x,5.151,21.683,.312,9.994,.364,SOIL)
    holes=[]
    x=W-.723
    for j in range(3):
        for k,X in enumerate((2.18,3.586)):
            z=13.776+2.848*j
            if j:X+=.306
            w=.803 if not j else .873
            h=1.568 if not j else 1.623
            holes.append((X-w/2,X+w/2,z,z+h+.093))
            f.sash(X,z,w,h,1,1,j*17+k,.896 if j==0 else .121,arc=True,join=t.IVORY)
            for s in (-1,1):
                box(X+s*w*.328,.029,z+.785,.024,.05,h-.1,JOIN)
                box(X+s*w*.416,-.073,z-.164,.159,.241,.137,GRIT)
            zh=z+h
            arc=f.vault(X,w/2,zh,.111,10)
            cut(arc+[(X+w/2,zh+.145),(X-w/2,zh+.145)],.018,.455,wallstone)
            for k2 in range(9):
                def corner(k3,top):
                    r=k3/9-.5
                    return X+r*(w+.383*top),zh+.109*(1.-4*r*r)+.202*top
                S=[corner(k2+.038,0),corner(k2+.954,0),corner(k2+.954,1),corner(k2+.038,1)]
                if k2==4:
                    S[0]=(S[0][0],S[0][1]-.063);S[1]=(S[1][0],S[1][1]-.063)
                    cut(S,-.078,.145,LIP)
                else:cut(S,-.031,.063,rust if k2%2 else BRICK)
        if j:
            z=13.768+2.875*j
            holes.append((.194,a-.194,z,z+1.622))
            fen(a*.493,z,a-.388,1.622,471+j,t.IVORY,1)
            f.casing(a*.493,z,a-.389,1.615)
    wall(0,a,16.394,top,holes,BRICK)
    wall(a,W,12.736,top,holes+[(x-.509,x+.509,13.16,15.946)],wallstone)
    block(0,a,.197,.462,12.816,16.419,COAL)
    for s in (-1,1):
        X=a*.483+s*a*.222
        box(X,.081,14.619,a*.424,.147,2.969,TEAL)
        box(X,-.009,15.191,.499,.044,1.332,BLACK)
        for j in range(4):box(X+(j-1.5)*.106,-.058,15.212,.037,.061,1.278,TEAL)
        box(X,-.058,14.979,.545,.053,.063,TEAL)
        for j in range(5):box(X-.216+j*.11,-.011,13.827,.104,.072,1.257,PINE)
        box(X,-.049,14.364,.572,.107,.139,TEAL)
    box(.428,-.128,14.351,.337,.073,.052,BAND)
    for k in (0,a):
        box(k,-.098,14.617,.139,.272,3.553,TEAL)
        box(k,-.126,13.224,.172,.328,.385,PINE)
    ribbon(0,a,16.176,.352,PINE,.326,-.064)
    box(.458,-.205,16.239,.201,.144,.24,t.M('983836'))
    z=13.194;h=2.054
    # The semicircular head, crown key, stone consoles and narrow step.
    f.door(7,x,z,1.047,h,.221,M('142742'))
    H=z+h
    cap=f.spring(x,H,.526,.484)
    cut(cap,.067,.254,M('142742'))
    cut(cap+[(x+.526,15.992),(x-.526,15.992)],-.099,.436,GRIT)
    stroke(cap,-.113,.158,.113,GRIT)
    for side in (-1,1):
        X=x+side*.619
        box(X,-.047,z+1.212,.218,.328,2.476,GRIT)
        box(X,-.131,H-.027,.27,.317,.128,LIP)
        box(X,-.124,H+.352,.252,.37,.277,GRIT)
        for b in range(4):box(X,-.116,H+.059+.056*b,.158+.024*b,.2+.037*b,.064,GRIT)
    cut([(x-.063,H+.376),(x+.064,H+.376),(x+.112,H+.656),(x-.111,H+.656)],-.232,-.039,LIP)
    f.ceilband(x,H+.765,1.651,.273)
    label('7',x,.049,14.697,.117,t.BRASS,font='Roman')
    box(x,-.055,13.097,1.612,.767,.198,DRIP)
    box(x,-.061,13.188,1.56,.805,.082,GRIT)
    block(a,x-.677,-.087,.381,12.663,13.496,GRIT)
    for X in (2.215,3.826):slats(X-.123,X+.128,13.157,13.336,-.118,BLACK,.039)
    f.edges(a,W,top,[(-.285,.112,.107,DRIP),(-.141,.17,.124,wallstone),(-.058,.066,.212,SOIL)])
    ribbon(.087,W,16.041,.018,BAND,.038,-.063)
    # Return from the blue door to the set-back stone and brick frontage.
    with frame(W,.012,0,pi/2):
        block(0,1.157,-.029,.377,12.447,top-.297,M('353C47','render'))
        box(.666,-.074,14.578,.509,.114,.439,M('2D844A'))
        for n in range(2):box(.211+.231*n,-.074,14.533,.171,.119,.19,M('902E37'))
        ribbon(0,1.16,top-.269,.051,BAND,.204,-.026)
def qmark(x,y,z,h):
    coral=M('D13C5E')
    ring(x,y-.023,z,h*.299,.114*h,coral,26)
    f.strip([(x+.096*h,z-.124*h),(x+.389*h,z-.384*h)],y-.026,.033,.092*h,coral)
    cut([(x+h*r,z+h*s)for r,s in [(-.292,.29),(-.301,.482),(-.146,.366),
         (0,.533),(.148,.374),(.302,.481),(.26,.272)]],y-.031,y,coral)
def flag(x,y,z):
    # Physical folds, a projecting pole and three separate stitching lines.
    beam((x,y,z),(x-.104,y-1.048,z+.436),.017,STEEL)
    colors=['DB3745','F58B45','FFC958','60AA63','4587B6','6A528C']
    for j,col in enumerate(colors):
        V=[]
        for k in range(9):
            d=k/8
            for r in (j,j+1):
                h=r/6
                V.append((x-.09+.106*sin(d*pi*2.4+h*2)*(.26+.674*h)-.456*d,
                    y-.916+.147*sin(d*pi*1.406)*(.57+.411*h),
                    z+.366-.693*h-.265*d+.059*cos(d*pi*2.1+h*.7)))
        mesh(V,[(k,k+1,k+3,k+2) for k in range(0,16,2)],M(col,'fabric'))
def queen(W,q):
    group(380874326,'Queenshilling frontage')
    SAND=M('B09C7C','stone.ashlar');red=M('A0634E','brick')
    H=16.464;Z=20.113
    prism(clip(q,.452),11.856,18.66,red)
    wrap(q,.321,7.934,18.519,Z,red)
    wrap(q,8.163,15.22,18.411,18.924,red)
    wrap(q,4.161,14.926,18.431,18.938,STEEL)
    # The roof turns the corner into Orchard Street. Do not extend the
    # high roof over the broad lower yard on the long return.
    pitches(W+.165,.09,3.289,20.079,22.614,6.617,t.SLATE,-.131)
    x=W*.49
    for X in (x-1.086,x+1.087,0.127,W-.264):
        box(X,-.054,14.667,.293,.344,3.742,SAND)
        box(X,-.111,13.338,.393,.391,.393,SOIL)
        box(X,-.116,16.249,.319,.461,.157,LIP)
    box(x,-.064,H,W,.344,.526,SAND)
    ribbon(.081,W,H+.263,.082,SOIL,.441,-.113)
    slats(x-.921,x+.918,13.366,16.261,.203,BLACK,.066)
    box(x,-.033,13.194,2.063,.783,.291,BRICK)
    box(x,-.247,H,1.777,.173,.446,BAND)
    for k,(word,X,m) in enumerate([('QUEEN',x-.375,JOIN),('SHILLING',x+.335,PINK)]):
        label(word,X,-.363,H,.215,m,0,.69 if not k else .879,'Sans')
    block(0,W,.11,.731,12.817,13.289,BRICK)
    holes=[]
    for i in range(3):
        X=(1.566,x,W-1.712)[i];a=1.213 if i!=1 else .446;b=1.096 if i!=1 else .353
        z=17.643;h=1.645
        holes.append((X-b,X+b,z,z+h))
        if i==1:
            for s in (-1,1):box(x+s*.577,.014,18.297,.423,.17,3.046,SAND)
            box(x,.043,17.102,1.432,.156,.961,SAND)
            for j in range(13):box(x+(j-6)*.062,-.074,17.271,.041,.075,.341,BRICK)
        for j in range(3 if i!=1 else 1):
            y=X+(j-1)*.743 if i!=1 else X
            mullions(y-.319,y+.319,z,h,1,.617,.084,100+j+i*13,JOIN)
            for s in (-1,1):box(y+s*.187,-.003,z+.822,.028,.041,h,JOIN)
        box(X,-.037,17.595,b*2+.309,.243,.117,GRIT)
        if i==1:continue
        block(X-a-.116,X+a+.184,-.032,.567,12.477,14.047,red)
        block(X-a,X+a,.162,.591,14.043,16.314,BAND)
        ribbon(X-a-.074,X+a+.093,14.057,.091,LIP,.331,-.064)
        box(X,.097,15.118,2*a,.073,2.067,BLACK)
        for X1 in (X-a,X-.829,X+.858,X+a):
            box(X1,-.017,15.131,.078,.145,2.177,COAL)
        box(X,-.033,15.759,2*a,.131,.083,COAL)
        label('QUEENSHILLING',X,.041,15.982,.177,PINK,0,1.561,'Sans')
        qmark(X,.047,14.932,.887)
        beam((X-a,-.347,16.974),(X+a,-.347,16.974),.089,BAND,9)
        for s in (-1,1):
            box(X+s*a*.899,-.193,16.985,.104,.422,.046,COAL)
        flag(X+.239,-.057,19.763)
    wall(0,W,H+.225,Z,holes,red)
    f.edges(0,W,Z,[(-.149,.271,.121,SAND),(-.027,.111,.261,BAND),(.096,.128,.342,DRIP)])
    # A short splay followed by a long brick return.
    for j,k in [(3,4),(4,5),(5,0)]:
        A=q[j];B=q[k];D=dist(A,B)
        with frame(*A,0,atan2(B[1]-A[1],B[0]-A[0])):
            box(D*.5,.038,16.472,D,.114,7.419,red)
            f.edges(0,D,Z,[(-.197,.313,.123,SAND),(-.031,.114,.232,COAL)])
            for s in (0,D):box(s,-.106,16.607,.184,.265,7.039,SAND)
            if D>6:
                for X in np.arange(1.791,D-.56,2.891):
                    with frame(X,-.217,0):mullions(-.638,.638,17.493,1.832,2,.621,.071,339+round(X*20),JOIN)
                with frame(0,.1,0):pitches(D,.147,1.772,20.076,22.486,3.49,t.SLATE)
    f.stack(W-.526,2.518,20.461,22.701,3,4)
    beam((W-.058,-.278,17.461),(W+.16,-.928,17.778),.042,STEEL)
    sphere(W+.16,-.924,17.756,.375,.375,.375,STEEL,18,12)
def build():
    f.palette()
    for i,fn in zip(LOTS,(omg,basement,pair,no_seven,queen)):
        a,t0,W,q=profile(i)
        assert min(y for x,y in q)>-.001
        with frame(*a,0,t0):fn(W,q)
