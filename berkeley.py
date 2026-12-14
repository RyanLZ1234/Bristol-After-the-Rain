"""Top of Park Street facing east. See v2_refs.txt for survey epochs.
All the upper sills share the sloping street datum with the surrounding
terrace. The clock and the Berkeley Avenue doors turn the corner in 3-D.
"""
from kit import *
import terrace as t, great_george as gg, charlotte as ct, midstreet as ms
import shopcraft as sc, chambers as ch, mid_shops as shops, rooftops as rt
import avenue as av, footing, pitch
from random import Random
W=gg.W; BLACK=gg.BLACK; CREAM=gg.CREAM; GLASS=sc.GLASS
IRON=t.M('28282B','iron');GOLD=t.M('D29E54','metal'); SAND=t.M('DBC6A0','trim')
WARM=t.M('BD9C79','trim');OAK=t.M('A07953');EBONY=t.M('161519')
BHF=t.M('C1192D');PINK=t.M('D94589');PETAL=t.M('FFBAD9');GREEN=t.M('627065')
STONE=t.M('C9B997','stone.parade')
# Ref. planes are confined to each footprint. Fitted to gated EA samples.
DATA={
186312032:(81,4.581,54.559,'D4C19D',.134,2.536,1.733,1.157,.495),
186312027:(83,4.505,55.135,'E5DCC8',.237,2.482,1.718,1.163,.502),
186312045:(85,4.388,55.702,'E9E5E0',.216,2.634,1.699,1.254,.603),
186312020:(87,4.399,56.201,'EDE8D9',.414,2.706,1.667,1.239,.447),
186312029:(89,5.062,58.010,'E5D6B6',.227,2.946,1.813,1.325,.427)}
ROOFS={
81:([(.154,54.093),(3.392,56.122),(5.786,54.877),(7.84,56.045),(None,54.635)],
    ['66483D','9A5D46','57473F','965443']),
83:([(.162,54.769),(5.703,57.750),(None,55.047)],['4C5057','605C5D']),
85:([(.171,55.226),(3.04,57.205),(5.072,55.952),(7.663,57.136),(None,56.012)],
    ['86503F','995744','7C4B3A','9E5D45']),
87:([(.168,55.678),(3.197,58.024),(5.072,56.429),(7.675,57.658),(None,56.282)],
    ['535255','905444','854839','6C625B'])}
def roof(num,L,H,r,m):
    if num==89:
        return distillery_roof(L,H,m,r)
    w=L[1][0]
    section,colors=ROOFS[num]
    roof=pitch.Pitched(L,H,section,m)
    roof.roof(r,colors)
    if num==81:
        roof.dormer(w*.212,.754,1.374,1.116,r)
        roof.dormer(w*.571,.894,2.502,1.142,r,3)
        roof.light(w*.782,4.474,.715,.651)
        for j in range(2):roof.light(w*(.611+.131*j),4.628,.475,.663)
    else:
        for j in range(3):
            roof.dormer(w*(.207+.297*j),.712 if num==87 else .887,1.246 if num!=83 else 1.321,1.108 if num!=83 else 1.212,r)
    if num==83:
        for j in range(3):
            x=w*(.22+j*.28)
            cyl(*roof.p(x,3.853,.143),.112,.243,t.LEAD,10)
            cyl(*roof.p(x,3.853,.276),.16,.053,t.SOOT,10)
        for x in (w*.268,w*.612):roof.light(x,8.526,.562,.488)
    if num in (85,87):
        roof.light(w*.165,8.829,.733,.662)
        if num==87:roof.light(w*.722,4.071,1.141,1.085)
        if num==85:
            for j in range(2):
                roof.light(w*(.361+j*.217),5.471,1.546,.415)
    # The main stacks are shared, stepping up one party wall at a time.
    for x,y,cap,group,air in {
        81:[(.284,2.637,56.742,True,False),(.263,7.584,56.337,True,False)],
        83:[(.139,3.244,57.543,False,False),(.173,7.502,57.301,True,False)],
        85:[(.168,3.226,57.864,True,False),(.167,7.43,57.984,False,False),
            (w-.399,2.317,58.477,True,False),(w-.324,7.534,58.108,True,False)],
        87:[(w-.142,3.677,58.906,True,False),(w-.192,7.243,58.404,True,False)]}[num]:
        roof.stack(x,y,cap,r,group,air)

def arch81(x,h,w,r,c):
    # Three independent spandrels. Nothing extends through the opening.
    radius=w*.5-.169
    pt=lambda a,d=0:(x+(radius+d)*cos(a),h+(radius+d)*sin(a))
    shape=[(x-w*.5,h),(x-w*.5,4.621),(x+w*.5,4.621),(x+w*.5,h)]
    t.vpoly(shape+[pt(j*pi/32) for j in range(33)],-.193,.327,c)
    t.arch(x,-.216,h,radius,radius,.134,SAND,23,.249,False)
    # Cocked band, fine reed, carved sunken field, outer roll.
    for depth,off,tube,mat in [(-.239,.012,.021,WARM),(-.259,.059,.022,SAND),
                 (-.254,.139,.028,WARM),(-.23,.194,.041,t.SILL),(-.267,.247,.024,SAND)]:
        for j in range(34):
            a0=j*pi/34;a1=(j+1)*pi/34
            if off>.169:
                trim=.253 if off>.213 else .146
                a0=max(a0,trim);a1=min(a1,pi-trim)
                if a0>=a1:continue
            def P(a):
                u,z=pt(a,off)
                return (u,depth,z)
            beam(P(a0),P(a1),tube,mat,7)
    for j in range(13):
        a=.276+(pi-.552)*j/12;u,z=pt(a,.193)
        beam((u,-.229,z),(u,-.254,z),.062,t.SOOT,10)
        beam((u,-.268,z),(u,-.308,z),.026,SAND,8)
        for n in range(6):
            b=n*pi/3+a
            sphere(u+.037*cos(b),-.275,z+.037*sin(b),.022,.021,.022,SAND,5,3)
def capital81(x,z,end,m):
    # Shallow taper, neck rolls and a double crown of cut leaves.
    c=.162
    y=-.091
    low=.237
    box(x,y,low-.218,.485,.601,.895,t.SOOT)
    box(x,y,low,.482,.551,.102,STONE)
    cyl(x,y,(z+low)*.5-.085,c+.004,z-low-.162,m,20,c-.004)
    for h,R,d,col,nextR in [(.327,.237,.108,t.TRIM,.211),(.405,.201,.067,WARM,.166),
            (z-.437,.208,.053,t.SILL,.196),(z-.392,.205,.038,SAND,.205),
            (z-.238,.194,.308,STONE,.308),(z-.063,.303,.041,WARM,.307)]:
        cyl(x,y,h,R,d,col,18,nextR)
    for n in range(14):
        a=n*tau/14
        with frame(x,y,z,a):
            # Undercut stems, lobed terminal and shadow recesses.
            beam((0,-.189,-.381),(0,-.289,-.128),.028,WARM,7,.053)
            for s in (-1,1):
                beam((0,-.217,-.319),(s*.048,-.27,-.222),.019,t.TRIM,5,.031)
                sphere(s*.039,-.291,-.144,.033,.038,.053,SAND,6,4)
            sphere(0,-.312,-.185,.037,.049,.052,t.TRIM,7,4)
            sphere(0,-.321,-.107,.048,.041,.04,SAND,6,4)
    box(x,y,z-.005,.563,.622,.084,SAND)
    box(x,y,z+.055,.608,.658,.042,t.TRIM)
    if end:
        # Edge pier is embedded in the adjoining party wall.
        box(x,.15,z*.5,.307,.291,z,m)
def railing81(x,w,z):
    # Cast iron with diagonal stays, and a sloping stone wash.
    with frame(x,-.208,z,roll=.182):
        box(0,0,-.013,w,.634,.133,WARM)
        box(0,-.014,.049,w+.046,.694,.066,SAND)
    a=x-w*.5+.035;d=x+w*.5-.035;y=-.382
    for h in [.117,.439,.547]:
        beam((a,y,z+h),(d,y,z+h),.028 if h==.547 else .015,t.IRON)
    for j in range(17):
        xx=a+j*(d-a)/16
        beam((xx,y,z+.081),(xx,y,z+.564),.017 if j%4 else .026,t.IRON,7)
        if not j%4:sphere(xx,y,z+.572,.038,.038,.05,t.IRON,7,4)
    for j in range(4):
        xx=a+j*(d-a)/4
        beam((xx,y-.014,z+.111),(xx+(d-a)/4,y-.014,z+.436),.014,t.IRON,6)
        beam((xx,y-.014,z+.436),(xx+(d-a)/4,y-.014,z+.111),.014,t.IRON,6)
    for xx in (a,d):
        beam((xx,y,z+.539),(xx,.064,z+.539),.023,t.IRON,6)
def shop81(w,b,r):
    c=STONE;h=2.991
    span=(w-.511)/3; left=.2555
    for i in range(4):capital81(left+i*span,h,i==0 or i==3,c)
    for i in range(3):
        x=left+span*(i+.5)
        arch81(x,h,span,r,c)
        if i<2:
            t.panel(x,.251,2.244,span-.067,3.965,GLASS)
            box(x,.126,.031,span-.033,.376,.691,t.SOOT)
            railing81(x,span-.359,.296)
            for u in (-1,1):
                box(x+u*(span*.5-.15),.218,1.796,.077,.115,h-.196,BLACK)
            box(x,.742,.572,span-.485,.666,.566,OAK)
            box(x,.742,.865,span-.447,.714,.067,t.TRIM)
            for j in range(9):
                box(x+(j-4)*.193,.398,.578,.012,.031,.498,t.WOOD)
            if not i:
                # Screen-printed mountain artwork, cut by hand.
                box(x,.63,2.251,1.689,.082,1.786,t.M('244057'))
                for k,c0 in enumerate(['EF802B','D75135','984359','775186','36849F']):
                    pts=[(x,2.23)]+[(x+.776*cos(n*tau/36),2.23+.776*sin(n*tau/36)) for n in range(7*k,7*k+9)]
                    t.vpoly(pts,.551-k*.003,.614,t.M(c0))
                t.vpoly([(x-.733,2.021),(x-.477,2.245),(x-.331,2.553),(x-.18,2.247),(x+.092,2.743),(x+.178,2.574),
                     (x+.265,2.477),(x+.339,2.171),(x+.41,2.342),(x+.695,2.115),(x+.454,1.821),(x-.476,1.811)],.516,.537,t.M('19334A'))
                label('patagonia',x,.489,1.917,.271,W,font='Roman')
            else:
                ms.rack(x+.243,1.02,t.IRON,1.164,.877)
                box(x-.513,.483,1.852,.636,.073,1.462,t.M('414D44'))
                label('BUILT',x-.508,.437,2.338,.147,W,font='Sans')
                label('TO LAST',x-.508,.437,2.182,.136,W,font='Sans')
                for j in range(7):box(x-.503,.441,2.022-j*.052,.456,.012,.012,CREAM)
                label('patagonia',x,.218,.991,.178,W,font='Roman')
        else:
            base=.306
            t.vpoly([(x+1.097*cos(i*pi/24),h+1.098*sin(i*pi/24)) for i in range(25)],-.026,.297,EBONY)
            label('patagonia',x,-.055,h+.462,.442,W,font='Roman')
            box(x,.521,h-.01,span-.313,1.58,.122,EBONY)
            for s in (-1,1):
                box(x+s*(span*.5-.227),.979,h/2+.154,.143,1.688,h-.203,EBONY)
                box(x+s*.837,.261,1.657,.086,.151,h-.222,IRON)
            with frame(0,1.361,0):
                ms.opening(x-.967,x+.967,h,EBONY,2,[0,1],0,2.585,base)
            box(x,.662,base-.223,span-.259,1.887,.444,t.KERB)
            av.steps(x,base,span-.521,-.241)
            label('81',x+.814,.155,2.583,.134,CREAM,font='Sans')
            # The short wall and reverse side behind the stair are visible
            # through the actual door. A recessed light picks up the frames.
            for j in range(4):shops.shelf(r,x,2.169,.634+j*.411,1.547,52)
            box(x,2.39,1.448,1.983,.119,2.453,t.M('816B51'))
            for u in (-.538,.538):
                cyl(x+u,.597,h-.096,.084,.061,t.FIRE,12)
            shoplight(x,.758,h-.199,1.275,86,(1,.811,.61))
            shoplight(x,1.863,h-.222,1.539,173,(1,.762,.438))
    shoplight(2.476,.409,h+.431,3.441,191,(1,.841,.652))
    shoplight(3.133,1.556,h+.347,3.723,275,(1,.831,.672))
    for xx in (.116,w-.116):
        box(xx,-.016,(b+h)*.5,.264,.337,b-h,c)
    for xx in (1.386,4.005):
        ch.lamp(xx,1.234,4.321,.967)
        with frame(0,1.321,0):ms.rack(xx,.322,IRON,1.673)
    box(w*.5,-.218,b-.066,w,.288,.169,IRON)
    for j in range(3):
        x=.634+j*2.744
        beam((x,-.217,b-.121),(x,-.591,b-.198),.023,t.IRON,7)
        sphere(x,-.595,b-.174,.097,.066,.068,t.IRON,8,4)
    sc.board(w-.34,-.849,footing.here(w-.34,-.849),-.163,'OUTDOORS')

def star(x,y,z,R,c):
    t.vpoly([(x+sin(j*pi/5)*R*(.42 if j%2 else 1),z+cos(j*pi/5)*R*(.42 if j%2 else 1)) for j in range(10)],y,y+.023,c)
def wall_legs(x,lo,h,ww,c,decorated=False):
    box(x,-.094,(lo+h)*.5,ww,.443,h-lo,c)
    for dz,width,dep,th in [(lo+.313,1.102,.541,.743),(lo+.683,1.191,.552,.094),
            (h-.251,1.113,.521,.071),(h-.164,1.181,.566,.073),(h-.071,1.247,.625,.054)]:
        box(x,-.113,dz,ww*width,dep,th,c)
    sc.trim(x,-.338,(h+lo)*.5+.208,ww*.813,h-lo-1.213,c,.044)
    if decorated:
        xsz=ww*.293
        box(x,-.338,(h+lo)*.5+.318,ww*.714,.08,.468,c)
        beam((x,-.362,(h+lo)*.5+.322),(x,-.416,(h+lo)*.5+.322),xsz,c,18)
        for j in range(8):
            a=j*pi/4
            sphere(x+.084*cos(a),-.421,(h+lo)*.5+.322+.084*sin(a),.025,.019,.037,t.IRON,7,4)
def vacant_sign(x,y,z,w=.91):
    # Neutral letting particulars, no contact information.
    box(x,y,z,w,.042,1.286*w,t.M('F6F2E9'))
    t.panel(x,y-.022,z+.282*w,.938*w,.63*w,t.M('1E354E'))
    label('TO LET',x,y-.037,z+.303*w,.386*w,W,font='Sans',max_width=w*.917)
    label('PARK STREET',x,y-.036,z-.156*w,.125*w,BLACK,font='Sans')
    for j in range(5):box(x,y-.032,z-(.265+j*.059)*w,w*(.569 if j%2 else .774),.009,.018,t.SOOT)
def shop83(w,b,r):
    mid=w*.715;h=sc.casing(w,b,BLACK,EBONY,1.127)
    ms.opening(.187,mid,h,BLACK,2,(),.521,2.881,.295)
    box(mid*.5,-.137,.021,mid,.323,.946,EBONY)
    for x in (.381,mid,w-.213):wall_legs(x,footing.here(x,-.531)-.162,h,.319,EBONY)
    box(mid,1.016,h*.5,.164,2.386,h,BLACK)
    box(w-.113,1.081,h*.5,.153,2.406,h,BLACK)
    with frame(0,1.513,0):ms.opening(mid+.045,w-.161,h,BLACK,2,[0,1],0,2.586,.347)
    box((w+mid)*.5,.683,.153,w-mid-.106,1.946,.351,t.KERB)
    av.steps((w+mid)*.5,.332,w-mid-.39,-.206)
    shops.canopy(w-.249,w*.5,h-.05,.837,BLACK,'T H E   G E L A T O   &   D E S S E R T   H O U S E',CREAM,.419)
    for j in range(3):
        for x in (.394+j*.273,w-.394-j*.273):star(x,-1.313,h-.604,.082,W)
    # A pale outline sits behind the raised pink script.
    with frame(w*.5,-.467,b-.551,0,-.132):
        label("Kaspa’s",0,0,.037,.768,PINK,font='Brush',max_width=2.629)
        label("Kaspa’s",0,-.032,.053,.691,W,font='Brush',max_width=2.517)
        label('DESSERTS',.419,-.033,-.231,.101,PETAL,font='Sans')
    for x in (w*.241,w*.759):
        for j in range(-1,2):star(x+j*.419,-.457,b-.512,.097,CREAM)
        for d in (-.172,.177):box(x,-.436,b-.53+d,1.278,.068,.034,PINK)
    shoplight(2.737,1.526,h-.263,4.047,172,(1,.727,.664))
    shoplight(w-.92,.607,h-.233,1.411,77,(1,.852,.676))
    for j in range(7):
        x=.58+j*.629
        with frame(x,.678,.447,0 if j%2 else pi):
            c=PINK if j%2==0 else BLACK
            box(0,0,.338,.515,.541,.148,c)
            box(0,.213,.676,.511,.098,.652,c)
            for dx in (-.193,.193):
                for yy in (-.183,.183):cyl(dx,yy,.016,.022,.594,t.LEAD,6)
    for k in range(4):
        x=1.063+k*1.054
        cyl(x,1.092,.513,.069,.868,t.LEAD,10)
        cyl(x,1.092,.946,.443,.072,t.M('F0DCC4'),22)
        ch.lamp(x,.908,h,.921+k%2*.16)
    for j in range(2):
        x=.983+.873*j
        box(x,.038,1.674+.295*j,.749,.033,1.68-.571*j,t.M('B73273') if j==0 else PETAL)
        for colour,a in zip(('F0D156','FDCE90','EF5AA0'),(-.732,.675,0)):
            sphere(x+.151*a,.011,1.769+.185*j+.188*cos(2*a),.144,.029,.137,t.M(colour),10,6)
        label('SUMMER' if not j else 'SUNDAE',x,-.019,1.19+.445*j,.124,W if not j else EBONY,font='Sans')
    # Horizontal projecting roundel.
    x=w-.18;y=-1.073
    beam((x,-.163,b-.032),(x,y-.307,b-.032),.026,BLACK)
    beam((x,y,b-.029),(x,y,b-.321),.016,IRON)
    beam((x-.071,y,b-.514),(x+.071,y,b-.514),.354,BLACK,30)
    for s in (-1,1):
        with frame(x+s*.087,y,b-.514,s*pi/2):
            gg.ring(0,0,0,.32,.012,PETAL)
            label("Kaspa’s",0,-.014,0,.186,PETAL,font='Brush',max_width=.563)
def shop85(w,b,r):
    mid=w*.685;h=sc.casing(w,b,BLACK,EBONY,.992)
    for x in (.307,w-.306):wall_legs(x,footing.here(x,-.32)-.068,h,.504,BLACK)
    for x in (.832,w-.832):box(x,-.366,b-.557,.055,.188,.606,EBONY)
    sc.trim(w*.5,-.451,b-.474,w-.473,.676,BLACK,.047)
    # Narrow oak-framed bay. Chamfered glass at the recess, with a tiled
    # threshold visible right through to the boarded rear lobby.
    with frame(0,-.29,0):
        ms.opening(.508,mid,h,OAK,4,(),.293,h-.216,.169)
    box((mid+.522)*.5,-.269,.017,mid-.444,.458,.603,EBONY)
    a=mid-.102;u=a+.562;v=.276
    with frame(a,-.379,0,atan2(.655,.562)):
        ms.opening(-.062,.902,h,OAK,1,(),.265,h-.212,.223)
    with frame(u,v,0,pi/2):ms.opening(0,1.447,h,OAK,1,(),.295,h-.226,.215)
    with frame(0,1.749,0):ms.opening(u+.03,w-.473,h,BLACK,1,[0],0,2.661,.351)
    box(w-.347,.738,h*.5,.299,2.148,h,BLACK)
    box(w-.536,.771,h*.482,.161,2.014,h,t.M('473727','brick'))
    box((a+w-.268)*.5,.694,.151,w-.261-a,2.074,.369,t.KERB)
    for j in range(9):
        box(a+.073+j*.224,.725,.341,.215,2.135,.022,t.M('706C68','concrete'))
    av.steps((mid+w-.407)*.5,.352,w-mid-.608,-.204)
    c=t.M('79746A','render')
    box(mid*.5,1.944,h*.5,mid,.041,h-.207,c)
    shoplight(w-.939,.516,h-.271,1.212,66,(1,.83,.627))
    for j in range(3):box(mid*.5,.147+j*.592,h-.155,mid-.79,.129,.128,t.TRIM)
    for j in range(6):box(.651+j*.841,1.898,1.626,.04,.052,2.913,t.IVORY)
    vacant_sign(1.224,-.351,1.741,.832)
    vacant_sign(4.833,-.35,1.816,.874)
    box(3.847,.085,.468,.894,.563,.412,t.M('977B54'))
    box(3.858,.09,.674,.057,.569,.017,t.SILL)
    label('85',w-.325,-.412,2.351,.18,CREAM,font='Roman')
def heart(x,y,h,rad,c):
    def p(j):
        a=j*tau/36
        return x+rad*sin(a)**3,y,h+.006+rad*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))/16
    for i in range(36):beam(p(i),p(i+1),rad*.059,c,6)
    wave=[(-1.705,-.687),(-1.348,-.71),(-1.112,-.162),(-.912,-1.047),(-.691,-.674),(-.202,-.674)]
    for a,b in zip(wave,wave[1:]):beam((x+a[0]*rad,y,h+a[1]*rad),(x+b[0]*rad,y,h+b[1]*rad),rad*.061,c,6)
def shop87(w,b,r):
    c=t.M('34383F');mid=w*.714;h=sc.casing(w,b,c,EBONY,.855)
    box(w*.5,-.435,b-.446,w-.145,.05,.382,BHF)
    label('British Heart Foundation',w*.431,-.476,b-.438,.349,W,font='Sans',max_width=4.681)
    heart(w*.835,-.48,b-.429,.151,W)
    for x in (.787,w*.367,w*.603):ct.spot(x,b-.016)
    for x in (.272,mid,w-.252):
        wall_legs(x,footing.here(x,-.382)-.043,h,.37,c)
    box((mid+.203)*.5,-.023,-.008,mid-.209,.415,.931,c)
    box((mid+.195)*.5,-.129,.496,mid-.177,.414,.115,t.SILL)
    ms.opening(.453,mid-.147,h,c,3,(),.503,h-.595,.326)
    for j in (1,2):
        x=.453+j*(mid-.6)/3
        cyl(x,-.215,1.929,.064,2.839,IRON,11)
        for dz in (.558,.698,h-.602,h-.704):cyl(x,-.216,dz,.091,.135,c,10)
    for j in range(3):
        ms.rack(1.213+j*1.511,.402-.044*j,IRON,1.675-.044*j,.909)
    shoplight(2.335,1.344,h-.183,3.551,178,(.931,.948,1.))
    shoplight(w-.906,.73,h-.913,1.221,79,(1,.837,.69))
    for j in range(2):
        with frame(.174,1.009,.073):
            ms.rack(1.342+j*2.087,.352,IRON,1.919,1.243)
    for j in range(5):
        x=.79+j*.911
        ch.lamp(x,1.384,h,r.uniform(.256,.857))
    box(mid,1.037,h-.375,.211,2.493,.755,c)
    box(mid,1.887,h*.5,.211,.738,h,c)
    box(w-.113,1.045,h*.5,.189,2.442,h,c)
    box((mid+w)*.5,-.061,h-.361,w-mid-.203,.31,.732,c)
    t.panel((mid+w)*.5,-.243,h-.384,w-mid-.368,.441,t.GLAZES[4])
    sc.panel_door(w-.769,1.871,.324,1.042,h-1.023,EBONY)
    t.panel(mid+.385,1.881,1.514,.515,h-.991,GLASS)
    box((mid+w)*.5,.892,.142,w-mid-.116,2.411,.347,t.KERB)
    for j in range(6):box(mid+.261+.285*j,.997,.315,.275,2.545,.029,t.M('978E83','trim'))
    av.steps((w+mid)*.5,.323,w-mid-.377,-.262)
    # Door into retail is perpendicular to the street.
    with frame(mid+.163,.057,0,pi/2):
        ms.opening(.024,1.506,h-.837,c,1,[0],0,2.39,.318)
    x=w-.193;y=-1.031
    beam((x,-.135,b+.144),(x,y-.423,b+.144),.04,t.IRON)
    beam((x,-.162,b-.279),(x,y+.052,b+.136),.016,t.IRON)
    for dx in (-.283,.283):beam((x,y+dx,b+.134),(x,y+dx,b-.046),.018,t.IRON)
    box(x,y,b-.381,.115,.774,.704,BHF)
    for s in (-1,1):
        with frame(x+.063*s,y,b-.381,s*pi/2):heart(0,-.003,0,.232,W)
    sc.board(mid-.21,-1.117,footing.here(mid-.21,-1.117),.141,'DONATE')
    # Flaked grey paint over an older ivory on the downhill end.
    for j in range(22):
        x=r.uniform(.467,2.614);bottom=footing.here(x,-.36)+.037
        if bottom>.292:continue
        t.vpoly([(x-.081,bottom),(x-.027,bottom+.042),(x+.097,bottom+.015),(x+.069,bottom-.039)],
                -.266,-.231,r.choice((t.SILL,t.TRIM,t.SOOT)))

def dial():
    # Double-sided projecting clock. Numerals and the two hands are solid.
    beam((0,-.133,0),(0,.133,0),.489,IRON,44)
    for s in (1,-1):
        with frame(0,0,0,0 if s==1 else pi):
            beam((0,-.129,0),(0,-.149,0),.436,CREAM,44)
            for a,R,size,c in [(-.124,.488,.025,IRON),(-.137,.454,.017,GOLD),(-.162,.391,.006,t.IRON),(-.154,.274,.007,t.IRON)]:
                gg.ring(0,a,0,R,size,c)
            for j in range(60):
                a=j*pi/30
                with frame(.406*sin(a),-.163,.406*cos(a),0,a):
                    box(0,0,0,.014 if j%5==0 else .007,.014,.044 if j%5==0 else .026,t.IRON)
            for j in range(12):
                a=pi*j/6
                with frame(.337*sin(a),-.159,.337*cos(a),0,a):
                    label(('XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI')[j],0,-.007,0,.119,EBONY,max_width=.141,font='Roman')
            for i,(tm,sz) in enumerate([(10.267,.246),(3.20,.347)]):
                with frame(0,-.175-.013*i,0,0,tm*pi/6):
                    t.vpoly([(-.011,-.062),(-.026,sz*.737),(0,sz),(.026,sz*.737),(.011,-.062)],-.01,.01,EBONY)
            beam((0,-.19,0),(0,-.213,0),.041,GOLD,14)
def clock(w,b):
    x=w-.341;y=-1.446;z=b+1.339
    with frame(x,y,z,pi/2):dial()
    box(x,-.194,z,.127,.106,1.151,IRON)
    for s in (-1,1):
        beam((x,-.198,z+.216*s),(x,y+.432,z+.216*s),.027,IRON)
        for j in range(3):
            with frame(x,y+.514+j*.239,z+s*.123,pi/2):
                gg.ring(0,0,0,.106,.013,IRON)
        with frame(x,-.435,z+.414*s,pi/2):
            gg.ring(0,0,0,.201,.022,IRON)
        beam((x,y+.491,z+.002),(x,-.219,z+s*.593),.018,IRON)
    for j in range(7):
        a=.077+j*.468
        with frame(x,y+.584*cos(a),z+.584*sin(a),pi/2):gg.ring(0,0,0,.085,.017,IRON)
    # Hanging bow on the lower projecting sign.
    beam((x,-.113,b+.081),(x,-1.693,b+.081),.036,IRON)
    for dy in (-.291,.291):
        beam((x,-1.071+dy,b+.079),(x,-1.071+dy,b-.207),.012,IRON)
    with frame(x,-1.081,b-.474,pi/2):
        t.vpoly([(-.596,.206),(0,.293),(.596,.206),(.491,-.133),(0,-.304),(-.491,-.133)],-.061,.061,t.M('956938'))
        for a in (0,pi):
            with frame(0,0,0,a):
                label('BRISTOL & BATH',0,-.079,.088,.107,EBONY,font='Roman')
                label('D I S T I L L E R Y',0,-.079,-.075,.105,EBONY,font='Carved')
def d_band(span,b,message,side=False):
    h=b-.915
    box(span*.5,-.058,b-.447,span,.607,.868,BLACK)
    box(span*.5,-.377,b-.475,span,.077,.482,GREEN)
    for dz,th,depth,c in [(-.901,.097,.457,IRON),(-.816,.041,.481,BLACK),(-.747,.054,.466,IRON),(-.164,.095,.496,BLACK),(-.071,.087,.561,IRON),(.012,.043,.604,t.LEAD)]:
        box(span*.5,-.5*depth,b+dz,span+.018,depth,th,c)
    if message:
        label(message,span*.5,-.429,b-.463,.391 if side else .454,GOLD,font='Roman',max_width=.738*span)
        if span>4:
            for s in (-1,1):
                xx=span*(.5+s*.425)
                for j in range(7):
                    a=pi*j/6
                    q=xx+s*.337*cos(a);z=b-.547+.168*sin(a)
                    beam((q,-.442,z),(q+s*.124,-.461,z+.071),.032,GOLD,8,.006)
                    sphere(q,-.442,z,.056,.015,.029,GOLD,7,4)
    return h
def sconce(x,b):
    beam((x,-.152,b+.047),(x,-.594,b+.325),.031,IRON,7)
    with frame(x,-.572,b+.35,roll=.759):
        box(0,0,0,.357,.237,.115,IRON)
        box(0,0,-.059,.297,.188,.026,t.FIRE)
def lobby(w,L,b):
    # Chamfer at shop level only. Upper floors retain their whole footprint.
    inset=1.411
    a=(w-inset,0);q=(w+inset*(L[2][0]-w)/L[2][1],inset)
    d=dist(a,q);yaw=atan2(q[1],q[0]-a[0])
    with frame(*a,0,yaw):
        h=d_band(d,b,'D I S T I L L E R Y',True)
        box(d*.5,-.202,h-.495,d,.397,1.073,IRON)
        sc.trim(d*.5,-.399,h-.482,d-.169,.782,BLACK,.048)
        t.panel(d*.5,-.404,h-.481,d-.259,.684,t.M('183342'))
        label('COCKTAILS',d*.5,-.426,h-.468,.315,W,font='Brush',max_width=d-.363)
        top=h-.977
        for s in (-1,1):
            x=d*(.5+s*.441)
            wall_legs(x,.187,h,.273,IRON)
            box(x,.991,top/2+.116,.241,2.241,top-.116,OAK)
            for j in range(11):
                box(x-s*.109,.025+.19*j,top*.5+.145,.049,.168,top-.258,t.M('936A46') if j%2 else OAK)
        box(d/2,1.026,top-.024,d,2.213,.123,OAK)
        box(d/2,.852,.173,d+.125,2.803,.391,t.KERB)
        av.steps(d*.5,.368,d-.446,-.419)
        with frame(0,2.123,0):ms.opening(.134,d-.134,top,BLACK,2,[0,1],0,2.629,.364)
        for x in (d*.26,d*.727):cyl(x,.495,top-.098,.102,.063,t.FIRE,12)
    # Fill the return block above the diagonal, behind all three fascias.
    prism([a,L[1],q],b-.047,b+.056,STONE)
    return a[0],q
def d_front(w,h,b,r):
    x0=.413;x1=w-.956
    for x in (.245,x1+.134,w-.125):wall_legs(x,footing.here(x,-.312)-.179,h,.384,IRON,True)
    box(w-.529,-.151,h*.5,.764,.339,h+.091,GREEN)
    shops.menu(w-.518,-.333,1.951,'BAR',.449,.637)
    ms.opening(x0,x1,h,GREEN,4,(),.536,2.953,.437)
    for i in range(5):
        x=x0+i*(x1-x0)/4
        cyl(x,-.194,(h+.529)*.5,.051,h-.528,GREEN,12)
        for z in (.627,2.942,h-.133):cyl(x,-.191,z,.073,.142,GREEN,11)
    for j,txt in enumerate(['COCKTAILS','MUSIC & RUM','CELEBRATE','FLAVOUR & FUN']):
        x=x0+(j+.5)*(x1-x0)/4
        t.panel(x,-.168,h-.169,(x1-x0)/4-.068,.246,t.M('282D2C'))
        label(txt,x,-.177,h-.166,.136,W,font='Brush',max_width=(x1-x0)*.211)
    box((x0+x1)*.5,-.035,.026,x1-x0,.311,1.021,IRON)
    box((x0+x1)*.5,-.14,.554,x1-x0+.033,.38,.124,GREEN)
    for x in (.923,4.672):
        for j in range(7):box(x+.033*j,-.213,.225,.018,.017,.195,BLACK)
    for j in (1,2):sconce(w*.337*j,b)
    # Bar behind glass, stocked shelves and the copper still.
    box(2.51,3.716,1.864,4.754,.411,3.669,t.M('49352A'))
    for j in range(5):
        z=1.549+j*.41
        shops.shelf(r,2.472,3.267,z,4.237,52)
        box(2.434,3.444,z-.032,4.349,.059,.034,t.FIRE)
    box(2.146,2.382,.784,3.915,.742,1.134,OAK)
    for j in range(26):
        box(.361+j*.141,1.998,.776,.05,.062,.957,t.M('946443'))
    box(2.155,2.272,1.363,4.142,.941,.084,BLACK)
    for x in (.783,1.766,2.753,3.624,4.817):
        cyl(x,1.171,.681,.049,.844,t.LEAD,10)
        cyl(x,1.171,.409,.236,.065,t.IRON,12)
        cyl(x,1.171,1.093,.241,.083,OAK,14)
        ch.lamp(x,1.674,h,r.uniform(1.269,1.553))
    copper=t.M('B77641','metal')
    x=4.72;y=2.548
    cyl(x,y,1.101,.493,1.529,copper,20,.434)
    sphere(x,y,1.815,.455,.455,.374,copper,16,8)
    cyl(x,y,2.291,.253,.487,copper,20,.099)
    beam((x,y,2.522),(x,3.418,2.955),.097,copper,12,.059)
    for dh in (.587,1.106,1.668):cyl(x,y,dh,.501,.045,t.BRASS,20)
    shoplight(2.936,1.714,h-.25,3.721,127,(1,.622,.321))
    shoplight(2.381,3.056,h-.117,3.767,242,(1,.562,.301))

def wall_art(l,b,section,r):
    # Original vector shapes, painted into the two local wall planes.
    # No embedded street photos. Hues and subject follow the Berkeley return.
    violet=t.M('302541');cream=t.M('D9D3B9');orange=t.M('D76B2F')
    sand=t.M('E9BC53');green=t.M('80A742');jade=t.M('237978')
    ink=t.M('191622');lime=t.M('BCCC49');pink=t.M('AC4465')
    blue=t.M('387DA4')
    def patch(points,depth,c):
        face([(x,-.231-depth,z) for x,z in points],c)
    def oval(x,z,rx,rz,depth,c,rho=0,n=19):
        def at(a):
            return x+rx*cos(a)*cos(rho)-rz*sin(a)*sin(rho),z+rx*cos(a)*sin(rho)+rz*sin(a)*cos(rho)
        patch([at(j*tau/n) for j in range(n)],depth,c)
    def leaf(x,z,scale,a):
        with frame(x,0,z,0,-a):
            for k,c in enumerate((ink,jade,green,lime)):
                s=scale*(1-.144*k)
                patch([(0,0),(.221*s,-.17*s),(.573*s,-.209*s),(.862*s,-.117*s),(s,.104*s),(.708*s,.069*s),(.373*s,.16*s),(.197*s,.11*s)],.006+.0007*k,c)
            patch([(0,0),(.468*scale,-.061*scale),(.792*scale,.024*scale),(.411*scale,-.012*scale)],.009,violet)
    h=b-.931
    box(l*.5,-.046,h*.5,l,.364,h+.071,violet)
    low=footing.here(l*.5,-.351)
    # Tropical foliage, discs and angular brushwork behind the figures.
    for j in range(81 if not section else 147):
        x=r.uniform(.19,l-.19);z=r.uniform(low+.097,h-.096)
        a=r.uniform(-pi,pi);s=r.uniform(.287,.894)
        if z>.5*(h+low):a=-abs(a)
        else:a=abs(a)
        if x<.857:a=atan2(sin(a),abs(cos(a)))
        if l-x<.857:a=atan2(sin(a),-abs(cos(a)))
        leaf(x,z,s,a)
    if not section:
        with frame(l*.537,0,2.479,0,.229):
            oval(.053,.266,1.176,1.114,.003,orange)
            oval(.012,.308,1.062,1.016,.004,sand)
            for q,c in enumerate((ink,t.M('685972'),t.M('B7AEB8'),cream)):
                s=1-.063*q
                oval(.159,.176,.911*s,.828*s,.011+q*.001,c)
                patch([(x*s,z*s) for x,z in [(-.752,.441),(-.807,-.216),(-.665,-.358),(-.819,-.689),(-.666,-.979),(.092,-1.075),(.584,-.477),(.747,.166),(-.213,.591)]],.0113+q*.001,c)
            for j in (-1,1):
                x=j*.394-.107
                oval(x,0,.297,.351,.016,t.SOOT,j*.372)
                oval(x,.021,.254,.313,.017,violet,j*.372)
                oval(x,.028,.188,.257,.018,ink,j*.205)
            patch([(-.223,-.176),(-.37,-.553),(-.237,-.522),(-.127,-.529)],.018,violet)
            for k in range(7):
                x=-.673+k*.123
                oval(x,-.717-.024*k,.086,.146,.021,ink,-.256,9)
                oval(x,-.728-.021*k,.057,.092,.022,cream,-.231,9)
            leaf(-.877,.455,.707,.591)
            for angle in (-.11,.522,-.489):
                with frame(.313,0,.379,0,angle):
                    patch([(0,.03),(.128,.111),(.049,.211),(.299,.328),(.076,.216),(.147,.11)],.021,WARM)
        # Long glass and mint at the end of the first panel.
        with frame(l-.521,0,1.926,0,-.086):
            patch([(-.231,-.777),(.297,-.777),(.36,.651),(-.352,.614)],.017,ink)
            patch([(-.209,-.741),(.264,-.741),(.311,.596),(-.317,.59)],.018,cream)
            patch([(-.172,-.707),(.224,-.707),(.288,.471),(-.29,.45)],.019,orange)
            for j in range(7):
                oval(.131*sin(j*2),-.564+j*.128,.103,.087,.02,cream if j%2 else sand,j,7)
            oval(.256,.573,.209,.176,.021,green)
            oval(.256,.573,.151,.132,.022,lime)
    else:
        # Two dancers in a ring of botanical scrolls and a blue mask.
        def brush(x,z,u,v,w,c,depth):
            size=hypot(u-x,v-z)
            oval((x+u)*.5,(z+v)*.5,size*.524,w,depth,c,atan2(v-z,u-x),12)
        for j in range(23):
            a=tau*j/23
            oval(2.156+1.352*cos(a),2.377+1.145*sin(a),.479,.288,.011,pink if j%2==0 else orange,a)
        for k in range(2):
            with frame(1.584+k*1.294,0,2.501+k*.312,0,.147 if k else -.207):
                pale=t.M('8FD0CE')
                oval(.011,-.464,.478,.816,.012,ink)
                for s in (-1,1):
                    p0=(s*.457,-.132)
                    p1=(s*.763,-.544 if s==2*k-1 else .319)
                    p2=(s*.439,-.914 if s==2*k-1 else .629)
                    for u,v in [(p0,p1),(p1,p2)]:
                        brush(*u,*v,.082,ink,.013);brush(*u,*v,.039,pale,.014)
                        oval(*v,.065,.073,.014,jade)
                    for j in range(7):
                        z=-.864+j*.12
                        brush(0,z,s*(.224+j*.026),z+.126,.036,jade,.014)
                        brush(.042*s,z+.011,s*(.199+j*.026),z+.135,.017,pale,.015)
                brush(0,-.932,0,-.003,.049,jade,.016)
                oval(0,.362,.457,.451,.016,ink)
                oval(0,.351,.39,.378,.017,pale)
                oval(0,.104,.286,.224,.017,pale)
                for s in (-1,1):
                    oval(.162*s,.303,.13,.098,.018,violet,.12*s)
                    oval(.147*s,.324,.071,.069,.019,ink,.12*s)
                    oval(.147*s,.344,.023,.021,.02,cream)
                patch([(0,.213),(-.061,.104),(.068,.104)],.02,violet)
                for j in range(6):oval((j-2.5)*.055,.022,.014,.04,.019,violet,0,7)
                if not k:
                    oval(.041,.653,.555,.101,.024,ink,-.1)
                    patch([(-.373,.631),(-.292,.969),(.271,.947),(.402,.576)],.022,orange)
                    brush(-.301,.727,.372,.661,.042,violet,.023)
        with frame(l*.687,0,2.655,0,-.144):
            for s in (-1,1):
                for j in range(7):
                    oval(s*(.26+.113*j),.891-.174*j,.302,.24,.01,sand if j%2 else orange,s*(j*.343))
            oval(0,.248,.982,1.007,.012,ink)
            oval(0,.268,.907,.941,.013,blue)
            oval(.154,.533,.704,.526,.014,t.M('6D9BC4'))
            oval(.356,.704,.314,.189,.015,t.M('A7C7CE'),-.21)
            oval(0,-.454,.553,.488,.015,blue)
            for s in (-1,1):
                oval(.412*s,.142,.441,.383,.016,ink,.12*s)
                oval(.412*s,.142,.395,.332,.017,pink,.12*s)
                for j in range(6):
                    z=.367-j*.086
                    brush(.103*s,z,.743*s,z+.023,.031,ink,.018)
                    brush(.119*s,z+.031,.73*s,z+.056,.023,t.M('EE94A1'),.019)
                for j in range(8):
                    oval(s*(.169+j*.098),-.592+.142*sin(j*.824),.229,.213,.021,ink,j)
                    oval(s*(.175+j*.098),-.58+.142*sin(j*.824),.213,.176,.022,sand,j)
                    oval(s*(.175+j*.098),-.523+.142*sin(j*.824),.156,.09,.023,orange,j)
            patch([(0,.055),(-.142,-.298),(0,-.244),(.148,-.307)],.022,ink)
        # Service door seams remain visible through the paint.
        for x in (.412,):
            for dx in (-.515,.515):box(x+dx,-.255,2.717,.015,.007,2.249,BLACK)
            box(x,-.255,3.845,1.04,.007,.024,BLACK)
            for k in range(6):box(x,-.253,3.337+k*.056,.516,.026,.032,IRON)
            beam((x+.336,-.26,2.312),(x+.336,-.303,2.312),.052,GOLD,10)
    for j in range(round(l*10)):
        x=r.uniform(.11,l-.11);z=r.uniform(low+.166,h-.167)
        oval(x,z,r.uniform(.008,.038),r.uniform(.011,.056),.025,r.choice([cream,sand,ink,pink]),0,7)
def side89(l,b,e,m,r,section):
    if not section:
        xx=l*.587
        s=b+.521;head=s+2.582;u=e-3.015
        gg.reveal(l,b,(head+u)*.5,[(xx,1.347,s,head)],m)
        gg.reveal(l,(head+u)*.5,e,[(xx,1.347,u,u+1.792)],m)
        for z,h in [(s,2.582),(u,1.792)]:
            t.sash(xx,z,1.347,h,r,W,rows=3,lower_lights=3 if z==s else 2)
            av.stonehead(xx,z+h,1.347,CREAM,False)
        t.pipe(l-.476,e-.225,r,-.224)
        ms.railcap(l,e,m)
    else:
        # A lip below the set-back attic follows the curve of the street.
        # Recess the sashes in a real second wall above the painted band.
        lower=b+1.688;top=lower+1.426;cap=e-3.386
        step=cap-.198
        xs=[l*(.134+.239*j) for j in range(4)]
        gg.reveal(l,b,step,[(x,1.203,lower,top) for x in xs],m,.424,-.312)
        for x in xs:
            with frame(0,-.162,0):
                t.panel(x,-.044,lower+.709,1.218,1.439,t.GLAZES[4])
                sc.trim(x,-.102,lower+.713,1.193,1.428,W,.035)
                for u in (x-.203,x+.203):box(u,-.071,lower+.713,.026,.026,1.402,W)
                box(x,-.072,lower+.711,1.193,.034,.026,W)
                box(x,-.136,lower-.057,1.293,.202,.085,t.SILL)
                import shaders
                shaders.runoff(t.panel,x,lower,1.166,0)
                box(x,-.176,lower-.097,1.258,.101,.028,t.M('92856F','trim'))
        box(l*.5,-.217,top+.166,l,.221,.095,t.M('D2BB93','trim'))
        box(l*.5,-.228,top+.229,l,.269,.039,t.SILL)
        box(l*.5,-.174,step,l,.511,.114,t.LEAD)
        box(l*.5,-.196,step-.104,l,.391,.103,m)
        high=[l*u for u in (.152,.516,.833)]
        gg.reveal(l,step,e,[(x,1.016,cap,cap+1.563) for x in high],m)
        for x in high:
            t.sash(x,cap,1.016,1.563,r,W,rows=3)
            av.stonehead(x,cap+1.563,1.016,CREAM,False)
        ms.railcap(l,e,m)
        sconce(l*.153,b);sconce(l*.85,b)
        # The side has a second panelled service door at the end of the mural.
        xx=l-.559;z=footing.here(xx,-.533)+.077
        box(xx,-.325,(b-.9+z)*.5,1.119,.181,b-.9-z,IRON)
        sc.panel_door(xx,-.427,z,.945,min(b-.971-z,2.123),GREEN)
        av.steps(xx,z,.974,-.496)
        label('89',xx-.422,-.503,z+1.239,.116,W,font='Roman')
        for x in (.468,l-.517):av.rain_marks(x,step,e-.49,r,2.136)

def sweep(L,b,e,m):
    # Radius in the short return inferred from the two elevations. Build the
    # outward edge as a quadratic with tangent continuity at both ends.
    p,q,r=[Vector(v) for v in L[1:4]]
    a=(q-p).normalized();c=(r-q).normalized()
    u=q-a*.971;v=q+c*.971
    def outline(depth,frac):
        U=u+Vector((a.y,-a.x))*depth
        V=v+Vector((c.y,-c.x))*depth
        Q=q+(Vector((a.y,-a.x))+Vector((c.y,-c.x)))*depth*.505
        return U*(1-frac)**2+Q*(2*frac*(1-frac))+V*frac**2
    for z,h,d,col in [(b-.879,.063,.515,IRON),(b-.784,.049,.476,BLACK),
          (b-.435,.524,.433,GREEN),(b-.177,.062,.535,IRON),(b-.048,.114,.602,BLACK),
          (b+.027,.05,.672,t.LEAD),(e-2.927,.115,.507,t.LEAD),
          (e-.569,.167,.509,t.SILL),(e-.482,.045,.517,t.SOOT),
          (e-.387,.156,.604,m),(e-.256,.064,.648,m),(e+.043,.103,.356,t.LEAD)]:
        for j in range(8):
            aa,bb=outline(d,j/8),outline(d,(j+1)/8)
            prism([aa,bb,outline(0,(j+1)/8),outline(0,j/8)],z-.5*h,z+.5*h,col)
    for j in range(9):
        pt=outline(.264,j/9)
        cyl(*pt,b+.185,.034,.225,t.LEAD,9)
def shop89(w,b,r,L,e,m):
    a,q=lobby(w,L,b);h=d_band(a,b,'BRISTOL  &  BATH')
    d_front(a,h,b,r)
    clock(w,b)
    for j,(s,u,v) in enumerate([(q,L[1],L[2]),(L[2],L[2],L[3])]):
        ang=atan2(v[1]-u[1],v[0]-u[0]);l=dist(s,v)
        with frame(*s,0,ang):
            d_band(l,b,'BRISTOL  &  BATH   D I S T I L L E R Y' if j else '',True)
            wall_art(l,b,j,r)
        with frame(*u,0,ang):
            side89(dist(u,v),b,e,m,r,j)
    sweep(L,b,e,m)
    # floor and ceilings follow the ground-level cut, including the soffit.
    bay=[L[0],(a,0),q,L[2],L[3],L[4],L[5]]
    prism(bay,-.533,.353,t.KERB)
    prism(bay,h-.062,b-.026,t.M('76543B'))
    prism(ch.cut(L,4.039),.33,b,m)
    box(.054,2.074,h*.507,.127,4.182,h,t.M('7D6854'))
def distillery_roof(L,H,m,r):
    # Front and return slopes meet along a skew hip. The flat zinc ridge
    # continues westward over the annex. Slender light strip at the front.
    w=L[1][0]
    a,b,c,d,e,f=L
    skin=t.M('52565A','slate')
    A=(.02,.121,57.779);B=(w-.024,.121,56.304)
    C=(*c,56.184);D=(*d,57.371);E=(*e,58.288)
    F=(*f,60.764);G=(2.469,11.021,60.764)
    P=(3.037,3.913,60.764);Q=(.022,3.913,60.764)
    K=(6.748,.121,57.779)
    # Flat section; leading half-hip; side falls away toward the alley.
    face([F,Q,P,G],t.M('898983','concrete'))
    face([A,K,P,Q],skin)
    face([K,B,C,P],skin)
    face([C,D,E,G,P],skin)
    for u,v in zip([A,K,B,C,D,E,G,F,Q],[K,B,C,D,E,G,F,Q,A]):
        face([(u[0],u[1],H-2.271),(v[0],v[1],H-2.271),v,u],m)
    for u,v in [(P,K),(Q,P),(P,G),(G,E),(C,D),(A,Q),(Q,F)]:
        beam(u,v,.079,t.SOOT,9)
    for u,v in [(A,Q),(Q,F)]:
        beam((*u[:2],u[-1]+.128),(*v[:2],v[-1]+.128),.147,m,7)
    for j in range(1,14):
        def i(a,b,q):return tuple(x+(y-x)*q for x,y in zip(a,b))
        u=i(A,Q,j/14);v=i(K,P,j/14)
        beam(u,v,.019,t.SOOT,6)
    for j in range(8):
        x=.831+j*.672
        with frame(x,.937,58.447,roll=.666):
            box(0,0,0,.703,1.063,.087,t.LEAD)
            box(0,0,.077,.638,.976,.087,t.IVORY)
            box(0,0,.128,.573,.883,.051,t.GLAZES[1])
    for j in range(5):
        beam((.141+j*.504,4.056,60.771),(.145+j*.504,10.454,60.771),.022,t.LEAD,6)
    for x,y in [(.745,8.535),(1.915,8.513),(.987,6.951)]:
        cyl(x,y,60.887,.117,.252,t.LEAD,10)
        cyl(x,y,61.028,.157,.045,IRON,12)

def weather(num,w,b,e,r,dim,xs):
    c=t.M('463C2E','sootfall')
    if num==85:
        for x0 in (xs[1]+.476,xs[2]-.562):
            top=e-1.174-dim[2]-.098
            for j in range(7):
                x=x0+r.uniform(-.163,.102)
                ht=r.uniform(.211,1.802) if j else 2.163
                # Leak under the corner of the sill, slowly dividing.
                v=[(x,-.16,top)]
                for k in range(8):
                    v.append((v[-1][0]+r.uniform(-.013,.01),-.16,top-(k+1)*ht/8))
                for k in range(8):
                    beam(v[k],v[k+1],.0051*(1-k/13),t.M('8F8173','trim'),4)
                face([(x-.012,-.159,top),v[-1],(x+.018,-.159,top)],c)
    if num in (85,87,89):
        x=xs[2]+.511
        sc.wire([(x,-.233,e-3.126),(w-.148,-.201,e-3.11),(w-.099,-.214,b+.236)],.054,0,.011)
    if num in (83,85,87):
        for side in [-1,1]:
            x=.144 if side<0 else w-.144
            box(x,-.149,b+(e-b-.423)*.5,.283,.11,e-b-.423,t.M('EEEAE3','render'))
            box(x,-.204,e-.762,.345,.157,.205,t.TRIM)
            box(x,-.207,e-.641,.401,.199,.06,CREAM)
    if num==87:
        # Partial drop curtains, behind the vertical glazing bars.
        for idx,x in enumerate(xs):
            z=b+dim[0];h=dim[1]
            for s in [-1,1]:
                for j in range((4,3,6)[idx]):
                    a=x+s*(.511-j*.087)
                    t.panel(a,-.046,z+h*.5,.102,h-.125,t.M('C9C1B2') if j%2 else t.M('E7E2D8'))
        box(w*.5,-.182,b+.236,w,.192,.12,t.TRIM)
    if num==81:
        for k in range(10):av.rain_marks((k+.5)*w/10,b,e-.389,r,r.uniform(.91,2.671))
    if num in (85,87):
        for j in range(11):
            x=r.uniform(.24,w-.21);z=b+r.uniform(.023,.158)
            sphere(x,-.162,z,.073,.024,.064,t.SILL,6,4)
def replace(i,p,z,mini,h,r,occupied):
    if i not in DATA:return False
    num,b,H,color,*dim=DATA[i]
    group='03 • Park Street | West'
    title='PS %d  /  %s  ·  %d'%(num,t.TERRACE[i][2] if num!=85 else 'Vacant unit',i)
    setgroup(group,title)
    L=t.local_coords(p);w=L[1][0];e=H-z
    m=t.M(color,'stone.parade' if num==81 else 'render')
    X,Y=p[0];U,V=p[1];A=atan2(V-Y,U-X)
    with frame(X,Y,z,A):
        prism(L,mini-z,-.317,t.KERB)
        if num!=89:
            prism(ch.cut(L,2.53),-.442,b,m)
            floor_h=b-(1.127 if num==83 else .855 if num==87 else .992 if num==85 else .241)
            ms.interior(w,floor_h,t.M('99836B') if num==81 else IRON,r,2.577)
            box(w*.5,1.176,-.19,w,2.933,.514,t.KERB)
            box(w*.5,1.237,(floor_h+b)*.5,w,2.546,b-floor_h,m)
        prism(L,b-.021,e-(2.052 if num==89 else .767),m)
        box(w*.5,.088,e-.361,w,.251,.821,m)
        xs=av.face_row(num,w,b,e,r,m,dim)
        weather(num,w,b,e,r,dim,xs)
        setgroup(group,title+' · ground')
        if num==89:
            shop89(w,b,r,L,e,m)
        else:
            {81:shop81,83:shop83,85:shop85,87:shop87}[num](w,b,r)
            u,v=L[2],L[3]
            with frame(*u,0,atan2(v[1]-u[1],v[0]-u[0])):av.rear(dist(u,v),e,b,r,m,num)
    with frame(X,Y,0,A):
        setgroup(group,title+' · roof')
        roof(num,L,H,r,m)
        if num==89:
            import lane
            lane.build(L,r)
    return True
