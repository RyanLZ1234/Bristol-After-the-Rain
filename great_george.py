"""Two facing Thomas Paty houses, 1762, and the later recessed balcony.
Main elevations follow Great George Street. NO.47 has a narrower centre arch
on the Park Street return, two arches and three related openings round
the corner, two Park Street sashes upstairs. NO.49 has the curved corner.
The measured footprint of Highgate belongs to the composition of 43–45.
"""
from kit import *
from random import Random
import kit
import footing
import terrace as t,midstreet as ms,mid_shops as shops,chambers as ch,shopcraft as sc,rooftops as rt
CASS,GIN,NANDOS=277783075,277783063,186312035
HIGHGATE,GEORGE1,GEORGE2=277784373,277783072,656842957
CREAM=t.M('D3C2A6','trim')
LIME=t.M('BFAE8B','stone.parade')
RED=t.M('995F4E','brick')
RUBY=t.M('A66E55','brick')
PINK=t.M('9A7063','trim')
BASALT=t.M('3A3836','stone')
BLACK=t.M('171A1B')
W=t.M('EDE9E0')
def remove_context(i):
    # The context module has already been committed. Fail here if an
    # author forgets to register a replacement before that first flush.
    import context
    if i not in context.MODELED_CONTEXT:
        raise ValueError(f'Unregistered context replacement {i}')
    collection=bpy.data.collections.get('05  /  Backstreets')
    if collection and any(o.name.startswith(str(i)+'  ') for o in collection.objects):
        raise RuntimeError(f'Surviving context geometry for parcel {i}')

def ext(i):
    return next(q['pts'] for q in city['buildings'] if q['id']==i)
def stripe(l,r,z,t0,dep,mat,y=-.16):
    if r>l and t0>z:box((l+r)/2,y+dep*.5,(z+t0)/2,r-l,dep,t0-z,mat)
def reveal(w,b,e,bays,c,depth=.187,front=-.154):
    # Rectangular rough openings, deep enough to work on a raking view.
    last=0
    for x,width,sill,head in sorted(bays):
        stripe(last,x-width/2,b,e,depth,c,front)
        stripe(x-width/2,x+width/2,b,sill,depth,c,front)
        stripe(x-width/2,x+width/2,head,e,depth,c,front)
        last=x+width/2
    stripe(last,w,b,e,depth,c,front)

def cass(w,z,mini,P,r):
    B=3.913;E=37.19-z
    wall=t.M('D2C6AB','stone.parade')
    back=t.M('AB8470','brick')
    front=ch.cut(P,7.942,True)
    at=lambda d: ch.cut(P,d)
    prism(ch.cut(front,2.815),mini-z,E-.21,wall)
    prism(ch.cut(front,2.826,True),mini-z,.127,BASALT)
    # The loggia has a roof slab, a continuous floor and two deep returns.
    dx=(w-.694)/5
    xs=[.347+(j+.5)*dx for j in range(5)]
    span=dx*2.69
    left=(w-span)/2
    low=B+.421;high=E-3.534
    for x in [0,w-left]:stripe(x,x+left,B,high,2.82,wall,0)
    stripe(left,w-left,B,low,2.88,wall,-.147)
    stripe(left,w-left,low,high,.998,BLACK,1.824)
    stripe(0,w,high,E-.21,2.86,wall,0)
    reveal(w,B,high,[(xs[0],1.238,low,high),(w/2,span,low,high),(xs[-1],1.238,low,high)],wall)
    reveal(w,high,E,[(x,1.258,E-2.687,E-1.278) for x in xs],wall)
    for j,x in enumerate(xs):
        if j in (0,4):
            t.sash(x,low,1.238,high-low,r,W,rows=3)
            box(x,-.195,low-.037,1.316,.228,.069,BASALT)
        t.sash(x,E-2.687,1.258,1.409,r,W,rows=3)
        box(x,-.181,E-2.727,1.35,.211,.074,BASALT)
    box(w*.5,-.128,low-.031,span+.105,.389,.071,BASALT)
    for j in range(5):
        x=left+(j+.5)*span/5
        t.panel(x,1.74,(low+high)*.5-.053,span/5-.085,high-low-.262,t.GLAZES[j])
        sc.trim(x,1.687,(low+high)*.5-.053,span/5,high-low-.162,BLACK,.052)
        t.panel(x,-.114,low+.491,span/5-.018,.928,sc.GLASS)
        if j!=2:
            box(x,.236,low+.123,1.151,.324,.254,t.M('45505B'))
            for k in range(2):
                shops.herb(x+.421*k-.23,.227,low+.211,r,r.uniform(.636,1.018))
    for j in range(6):
        x=left+j*span/5
        box(x,-.069,low+.501,.037,.046,1.032,t.LEAD)
    box(w/2,-.091,low+1.022,span,.073,.052,t.LEAD)
    box(w/2,-.082,low+.082,span,.057,.043,t.LEAD)
    for x in [.226,w-.251]:
        box(x,-.159,(B+E)/2,.442,.088,E-B,wall)
    ms.railcap(w,E,wall)
    # Lower exposed service yard between two separate flat roofs.
    mid=ch.cut(at(7.938),12.583,True)
    prism(mid,mini-z,33.944-z,back)
    prism(mid,33.944-z,34.014-z,t.LEAD)
    stripe(6.49,w+.042,33.91-z,37.028-z,4.645,wall,7.938)
    for x in (2.027,4.725):
        ms.skylight(x,10.573,34.008-z,1.581,1.898)
    for k in range(3):
        with frame(1.241+k*2.125,7.943,0,pi):
            t.sash(0,34.528-z,1.221,1.686,r,t.IVORY,front=False)
    prism(front,E-.246,36.957-z,t.M('646160','slate'))
    for y in (.224,7.833):
        box(w/2,y,E-.088,w,.164,.259,wall)
        box(w/2,y,E+.059,w,.213,.05,t.LEAD)
    for x in (.119,w-.106):box(x,4.008,E-.09,.188,7.86,.267,wall)
    for x in (1.543,3.122,8.575):
        ms.skylight(x,5.781,36.956-z,.971,1.251)
    # The flat rear deck spans both OSM outlines, behind a thin light well.
    tail=at(12.582)
    prism(tail,mini-z,37.883-z,back)
    prism(tail,37.883-z,37.946-z,t.M('7B726D','slate'))
    for a,d in zip(tail,tail[1:]+tail[:1]):
        beam((*a,38.006-z),(*d,38.006-z),.108,t.LEAD,6)
        if dist(a,d)>9 and (min(a[1],d[1])>24 or max(a[1],d[1])<14):
            with frame(*a,0,atan2(d[1]-a[1],d[0]-a[0])):
                t.sidewall(dist(a,d),37.731-z,r,back,lod=0,base=2.634)
    for j in range(6):
        box(1.082+j*1.952,20.078,37.966-z,.026,14.771,.053,t.LEAD)
    with frame(.112,13.611,37.946-z):rt.plant(w-.162,11.69,r)
    shop_w=w-2.491
    ms.interior(shop_w,3.025,BLACK,r,2.824)
    h=sc.casing(shop_w,B,BLACK,W,.869)
    label('LET’S FILL THIS TOWN WITH ARTISTS',shop_w*.506,-.463,B-.434,.647,BLACK,font='Narrow',max_width=shop_w*.953)
    for i in range(5):
        x=.721+2.113*i
        beam((x,-.214,B+.192),(x,-.521,B+.206),.026,t.LEAD,7)
        box(x,-.563,B+.163,.121,.126,.129,BLACK)
    for sign in (-1,1):
        with frame(.399,-1.011,3.353,sign*pi/2):
            box(0,0,0,1.301,.058,1.256,BLACK)
            for l,s in enumerate(['CASS','ART']):
                label(s,0,-.041,.24-.471*l,.524,W,font='Sans',max_width=1.119)
    # Glass entrance inset into the line of merchandise.
    ms.opening(.147,7.245,h,BLACK,3,[],.399,2.878)
    for s in [7.287,9.643]:
        box(s,.602,1.595,.133,1.561,3.052,BLACK)
        box(s,1.312,1.55,.241,.358,2.979,t.IRON)
    with frame(7.351,1.421,0):
        ms.opening(0,2.221,h,BLACK,2,[0,1],.109,2.49,.303)
        label('No 43',1.637,-.204,2.745,.217,W,font='Roman')
    box(8.423,.373,.138,2.292,1.985,.331,BASALT)
    box(8.421,-.783,-.02,2.303,.409,.316,t.SOOT)
    hues=[t.M(a) for a in ['C91945','DA6624','F4A818','6B9C68','348C9E','3E4596','903768','DE6F71','586D2D','5875B5','DC983A']]
    for j in range(5):
        x=.927+1.39*j
        for k in range(4):
            y=.211+k*.191;a=.433+k*.276
            box(x,y,a,1.348,.189,.227,BLACK)
            for f in range(7):
                with frame(x-.56+f*.179,y-.111,a+.167,0,0,-.197):
                    box(0,0,0,.16,.048,.249,hues[(k*2+f+3*j)%len(hues)])
                    t.panel(0,-.026,.014,.124,.123,r.choice([W,BLACK,t.IVORY]))
                    t.panel(0,-.028,.022,.071,.044,r.choice(hues))
        if j%2==0:
            for a in range(3):
                with frame(x-.441+a*.391,1.489,1.937,0,0,-.11):
                    box(0,0,0,.369,.045,.631,t.IVORY)
                    sc.trim(0,-.029,0,.37,.635,t.WOOD,.028)
                    for p in range(9):
                        t.panel(r.uniform(-.082,.082),-.03-p*.001,r.uniform(-.211,.211),.137,.072,r.choice(hues))
    for j in range(14):
        x=9.928
        t.panel(x,-.249,1.336+j*.151-.917,.512,.153,hues[(6+j//3)%9])
    label('ART',9.92,-.256,1.85,.237,W,font='Sans')
    # Adjacent Highgate entrance. Same first floor and continuous cornice.
    stripe(shop_w,w,-.699,h,2.789,t.M('573E35'),.08)
    stripe(shop_w,w,h,B,.464,t.M('226449'),-.408)
    box(w-1.251,-.439,h+.144,2.464,.056,.291,W)
    label('Highgate Transportation',w-1.238,-.481,h+.14,.151,BLACK,font='Light',max_width=2.293)
    for j in range(2):
        x=shop_w+.659+1.142*j
        sc.panel_door(x,-.15,.476,1.06,2.11,t.M('533E34'))
        t.panel(x,-.121,2.823,1.042,.39,t.GLAZES[4])
        sc.trim(x,-.164,2.827,1.149,.452,BLACK)
        box(x,-.267,1.865,.277,.017,.236,CREAM)
        box(x+.11,-.287,1.581,.041,.046,.669,t.LEAD)
    stripe(shop_w,w,-.726,.478,.576,BASALT,-.445)
    shoplight(4.117,.051,2.781,6.285,177,(1.,.856,.707))

def dress(x,z,a,width,r,c,top=False,bars=1):
    # The single vertical glazing bar on the black sashes continues across
    # the meeting rail. The white sashes on the opposite corner use 6/6.
    t.sash(x,z,width,a-z,r,c,rows=bars)
    if bars==1:
        t.panel(x,-.066,(a+z)/2,.029,a-z-.08,c)
        for h in [z+(a-z)*.238,z+(a-z)*.747]:
            t.panel(x,-.063,h,width-.121,.017,c)
    for s in [-1,1]:
        u=x+s*(width*.5+.084)
        box(u,-.193,(a+z)/2,.145,.14,a-z+.08,CREAM)
        if top:
            box(u+s*.036,-.206,a+.077,.224,.17,.143,CREAM)
            box(u-s*.034,-.192,z-.166,.138,.178,.218,CREAM)
        else:
            for k in range(4):
                d=z+(a-z)*(.077+.296*k)
                box(u+s*.031,-.231,d,.292,.188,.234,LIME)
                t.vpoly([(u-.069,d-.093),(u+.151,d-.093),(u+.151,d+.102),(u-.069,d+.102)],-.344,-.308,CREAM)
    box(x,-.184,a+.071,width+.281,.148,.13,CREAM)
    if not top:
        for j in [-1,0,1]:
            w=.178;q=a+.271-(.064 if j else 0)
            t.vpoly([(x+w*(j-.485),a-.038),(x+w*(j+.485),a-.038),(x+w*(j+.485)*1.373,q),(x+w*(j-.485)*1.373,q)],-.311,-.198,CREAM if j!=0 else LIME)
    box(x,-.193,z-.061,width+.396,.196,.102,CREAM)

def rusticated(x,l,h,w=.61,depth=.216):
    n=max(1,round((h-l)/.429))
    dz=(h-l)/n
    for j in range(n):
        box(x,-.104,l+(j+.5)*dz,w+(j%2)*.053,depth,dz-.024,CREAM if j%4!=1 else LIME)
def ring(x,y,z,r,size,m):
    for i in range(32):
        p=lambda j:(x+r*cos(j*pi/16),y,z+r*sin(j*pi/16))
        beam(p(i),p(i+1),size,m,7)
def medallion(x,z):
    beam((x,-.162,z),(x,-.243,z),.223,t.SOOT,18)
    ring(x,-.263,z,.213,.028,CREAM)
    ring(x,-.251,z,.156,.018,LIME)
    sphere(x,-.268,z,.057,.037,.061,CREAM,8,4)
    for j in range(9):
        v=j*tau/9
        with frame(x+.111*cos(v),-.262,z+.111*sin(v),0,-v):
            sphere(0,0,0,.067,.03,.029,CREAM,7,4)
def crown(w,b,e,centres,r,c,side=False,opposite=False,start=True,end=True):
    col=W if opposite else BLACK
    m=1.374 if opposite else 1.42
    lev=[(b+.648,e-4.288),(e-2.949,e-1.327)]
    for k,(bot,top) in enumerate(lev):
        ww=m-(.023 if k else 0)
        reveal(w,b if not k else lev[0][1]+.596,lev[0][1]+.596 if not k else e,[(x,ww,bot,top) for x in centres],c)
        for x in centres:
            dress(x,bot,top,ww,r,col,k==1,3 if opposite else 1)
    if start:rusticated(.276,b,e-.195,.584)
    if end:rusticated(w-.269,b,e-.195,.601)
    for z in [b+ .612,e-.422]:
        box(w/2,-.184,z,w,.144,.065,t.SOOT)
        box(w/2,-.178,z+.024,w,.131,.039,LIME)
    t.cornice(w/2,w,e,CREAM)
    if side:
        x=centres[1];d=2.845
        # Central projection and circular sunk panel in the pediment.
        for s in [-1,1]:
            a=x+s*(d-.148)
            box(a,-.168,(b+e)/2,.273,.128,e-b,c)
        t.vpoly([(x-d,e-.181),(x+d,e-.181),(x,e+1.035)],-.292,.017,LIME)
        t.vpoly([(x-d+.286,e-.144),(x+d-.286,e-.144),(x,e+.918)],-.312,-.244,CREAM)
        beam((x,-.309,e+.294),(x,-.324,e+.294),.314,t.SOOT,24)
        ring(x,-.347,e+.294,.315,.046,CREAM)
        for s in [-1,1]:
            with frame(x+s*d*.5,-.177,e+.465,0,s*atan2(1.231,d)):
                box(0,0,0,hypot(d,1.23)+.242,.478,.119,CREAM)
                box(0,0,.074,hypot(d,1.23)+.242,.506,.046,t.LEAD)

def granite(x,base,top):
    # Pink columns under separate entablature blocks and acanthus leaves.
    for z,rad,dh,m in [(base-.343,.215,.693,t.SOOT),(base+.091,.227,.191,LIME),
                       (base+.228,.196,.096,CREAM),(base+.306,.165,.067,LIME),
                       (top-.666,.148,.091,CREAM),(top-.594,.166,.056,LIME)]:
        cyl(x,-.177,z,rad,dh,m,16)
    cyl(x,-.177,(base+.331+top-.689)/2,.141,top-.984-base,PINK,19,.128)
    cyl(x,-.177,top-.487,.142,.216,LIME,15,.229)
    for j in range(10):
        with frame(x,-.177,top-.532,j*tau/10):
            with frame(.18,0,.014,0,.424):
                sphere(0,0,0,.054,.044,.141,CREAM,7,4)
            sphere(.248,0,.092,.068,.058,.054,CREAM,7,4)
    for i,(a,d,h) in enumerate([(.431,.49,.041),(.394,.435,.182),(.467,.51,.045),(.557,.592,.065)]):
        box(x,-.147,top+[-.342,-.233,-.123,-.031][i],a,d,h,CREAM if i!=1 else LIME)
    for i in range(6):box(x-.184+i*.074,-.386,top-.131,.037,.087,.079,CREAM)

def gin_arch(x,ww,z,bot,r,awning=True,door=False):
    rad=ww/2;rise=.931 if rad>.91 else .89
    # Solid wedge spandrels extend right back to the dark glazed fanlight.
    for j in range(18):
        a=j*pi/18;b=(j+1)*pi/18
        def p(q):return (x+rad*cos(q),z+rise*sin(q))
        u,v=p(a),p(b)
        t.vpoly([u,(u[0],z+1.481),(v[0],z+1.481),v],-.152,.257,CREAM)
    for dr,dy,th,col in [(-.05,-.181,.107,LIME),(.063,-.284,.063,CREAM),(.137,-.211,.073,CREAM),(.207,-.288,.029,LIME)]:
        t.arch(x,dy,z,rise+dr,rad+dr,th,col,21,.354,False)
    for j in range(32):
        a=(j+.5)*pi/32
        with frame(x+(rad+.169)*cos(a),-.294,z+(rise+.172)*sin(a),0,-a):
            box(0,0,0,.061,.048,.031,LIME)
    t.vpoly([(x-.083,z+rise-.019),(x+.083,z+rise-.019),(x+.182,z+1.438),(x-.182,z+1.438)],-.376,-.188,CREAM)
    ch.scroll(x,z+1.244,-.398,1.021)
    box(x,-.344,z+1.461,.494,.299,.084,CREAM)
    box(x,-.317,z+1.533,.578,.342,.069,LIME)
    # Daylight remains visible in the arch above the canopy.
    t.panel(x,.226,z+.512,ww+.037,1.221,r.choice(t.GLAZES))
    box(x,.156,z+rise*.5,.043,.086,rise,BLACK)
    box(x,.089,z-.091,ww+.211,.257,.172,BLACK)
    for j in range(12):box(x+ww*((j+.5)/12-.5),-.038,z-.172,.064,.069,.072,CREAM)
    t.panel(x,.181,(z+bot-.177)*.5,ww+.038,z-bot-.161,sc.GLASS)
    sc.trim(x,.143,(z+bot-.173)*.5,ww+.083,z-bot-.173,BLACK,.099)
    box(x,.136,bot+.198,ww,.222,.413,BLACK)
    if door:
        for s in [-1,1]:
            sc.trim(x+s*ww*.24,.077,bot+1.41,ww*.477,2.799,BLACK,.07)
            box(x+s*.113,.004,bot+1.127,.028,.059,.533,t.BRASS)
        box(x,-.194,bot-.048,ww,.882,.12,t.M('9D513E','brick'))
    if awning:
        shops.canopy(ww-.089,x,z-.176,1.39,t.M('222225','fabric'),'GIN & JUICE',W,1.093)
    else:
        for s in (-1,1):
            for j in range(4):
                v=x+s*(rad+.121)
                box(v,-.192,bot+.453+.934*j,.306,.199,.467,CREAM)
                t.vpoly([(v-.156,bot+.283+.934*j),(v+.156,bot+.283+.934*j),(v+.102,bot+.566+.934*j),(v-.102,bot+.566+.934*j)],-.319,-.232,LIME)
            box(x+s*(rad+.132),-.198,z-.082,.521,.28,.189,CREAM)
        t.arch(x,-.301,z,rise+.11,rad+.113,.073,CREAM,19,.148)

def hip(w,d,e,ridge,r,flip):
    c=t.M('99563C' if not flip else '785551','slate')
    y0,y1=3.357,d-3.283
    # Ridge is perpendicular to the street on both houses.
    corners=[(.147,.137,e),(w-.147,.137,e),(w-.147,d-.137,e),(.147,d-.137,e)]
    if flip:corners[0]=(.682,.665,e)
    front=(w/2,y0,ridge);back=(w/2,y1,ridge)
    for i,f in enumerate([(corners[0],corners[1],front),(corners[1],corners[2],back,front),
                          (corners[2],corners[3],back),(corners[3],corners[0],front,back)]):
        face(f,c)
        beam(corners[i],corners[(i+1)%4],.092,t.LEAD,9)
        beam(corners[i],front if i<2 else back,.069,t.M('804B3A','trim'),9)
        # Horizontal runs of tiles die into both hips.
        u=corners[i];v=corners[(i+1)%4]
        def lerp(a,b,p):return tuple(x+(y-x)*p for x,y in zip(a,b))
        for j in range(1,14):
            a=lerp(u,f[-1],j/14);b=lerp(v,f[2],j/14)
            beam(a,b,.016,t.M('694637','trim'),5)
    beam(front,back,.098,t.M('814937','trim'),9)
    # The three dormers are on Great George Street. Their casings follow
    # the local rise, with separate cheek lead and two little gable planes.
    with frame(0 if flip else w,d if flip else 0,0,-pi/2 if flip else pi/2):
        for j in range(3):
            x=d*(.194+.313*j)
            b=e+.641
            with frame(x,.946,b):
                box(0,.833,.366,1.147,1.781,1.338,t.LEAD)
                t.sash(0,.021,1.037,1.016,r,W,front=False)
                t.vpoly([(-.584,1.012),(.584,1.012),(0,1.377)],-.081,1.49,t.SILL)
                for s in [-1,1]:
                    with frame(s*.323,.748,1.245,0,s*.531):
                        box(0,0,0,.767,1.914,.064,t.SLATE)
                beam((0,-.192,1.442),(0,1.768,1.442),.045,t.LEAD,7)
    with frame(0,0,e-.262):
        for y in [4.173,d-3.78]:
            rt.stack(w-.47 if flip else .443,y,1.682 if flip else 1.573,r,t.SOOT,True,False)
def railing(length):
    col=t.IRON
    n=round(length/1.003)
    a=length/n
    for j in range(n):
        x=j*a
        # A stepped fence, resting on the actual terrace. The return rises
        # nearly two metres in 18 m, most of it after the third side arch.
        h=max(footing.here(x+a*q,-.89) for q in (.038,.501,.967))-.024
        box(x+a*.5,-.891,h-.179,a,.258,.692,t.SOOT)
        box(x+a*.5,-.891,h+.147,a,.303,.091,t.SILL)
        for x0 in [x,x+a*.5]:
            cyl(x0,-.89,h+.707,.022,1.126,col,7)
            cyl(x0,-.89,h+1.261,.045,.118,col,6,.006)
        for v in [.352,1.066]:
            box(x+a*.5,-.891,h+v,a,.043,.036,col)
        for s in [-1,1]:
            beam((x+a*.5+s*.469*a,-.892,h+.343),(x+a*.5-s*.469*a,-.892,h+1.055),.016,col,6)
        for k in range(4):
            ring(x+a*(k+.5)/4,-.89,h+.265,.083,.012,col)
        if j%3==0:
            cyl(x,-.89,h+.799,.041,1.278,col,8)
            for v in [.397,1.114,1.291]:sphere(x,-.89,h+v,.07,.067,.061,col,7,4)
            cyl(x,-.89,h+1.403,.064,.166,col,8,.008)
def pots(x,b,r):
    box(x,-.585,b-.281,1.852,.816,.656,BLACK)
    for i in range(3):
        u=x+(i-1)*.571
        c=CREAM if i!=1 else LIME
        cyl(u,-.586,b+.061,.225,.082,c,12)
        cyl(u,-.586,b+.356,.158,.537,c,13,.278)
        cyl(u,-.586,b+.638,.287,.078,c,15)
        for j in range(7):
            a=j*tau/7
            sphere(u+.223*cos(a),-.586+.223*sin(a),b+.413,.042,.036,.044,c,7,4)
        cyl(u,-.586,b+.689,.236,.041,t.SOOT,12)
        beam((u,-.586,b+.692),(u+.021,-.586,b+1.682),.038,t.WOOD,6,.021)
        for j in range(13):
            a=j*2.399
            p=Vector((u+.238*cos(a),-.586+.226*sin(a),b+r.uniform(1.459,2.136)))
            beam((u,-.586,b+1.191),p,.014,t.WOOD,5)
            for k in range(31):
                q=p+Vector((r.uniform(-.19,.19),r.uniform(-.183,.183),r.uniform(-.348,.318)))
                v=Vector((cos(k*2.399),sin(k*2.399),r.uniform(-1.15,1.16)))*r.uniform(.067,.136)
                h=Vector((-v.y,v.x,0))*.29
                face([q-v*.611,q+h,q+v,q-h],t.M(r.choice(['263626','394F2A','50663D','5C7246']),'leaf'))

def gin(w,d,z,mini,r):
    b=5.814;e=40.683-z
    up=4.219;bot=.247
    box(w/2,d/2,(e+b)/2-.097,w,d,e-b-.191,RED)
    box(w/2,d/2,e-.128,w-.066,d-.086,.275,t.SOOT)
    crown(w,b,e,[w*.276,w*.72],r,RED)
    # Recess both front and return glass behind the thin stone arcades.
    stripe(0,w-2.086,mini-z,b,d-2.793,t.M('573B2D'),2.793)
    stripe(0,w,mini-z,bot,d,BLACK,.0)
    stripe(0,w,up+1.449,b+.039,d,LIME,-.097)
    for x in [.288,w-.285]:rusticated(x,-.627,b,.614,.443)
    ports=[.697,3.018,w-3.018,w-.697]
    for j,(a,q) in enumerate(zip(ports,ports[1:])):
        x=(a+q)*.5
        gin_arch(x,q-a-.174,up,bot,r,True,j==1)
        if j!=1:pots(x,footing.here(x,-.701)+.268,r)
    for j,x in enumerate(ports):
        granite(x,bot-.041,up)
        medallion(x+(.278 if not j else -.278 if j==3 else 0),up+.972)
    box(w/2,-.199,b+.023,w,.294,.119,LIME)
    for k in range(2):
        box(w*.5,-.452-.311*k,bot-.065-.147*k,2.043,.333,.148,BASALT)
    shops.beer(.546,2.89,r)
    shops.beer(4.967,7.193,r)
    for i in range(3):
        x=.913+i*2.991
        beam((x,1.053,b),(x,1.053,3.111),.019,BLACK,6)
        sphere(x,1.053,3.018,.184,.184,.211,t.FIRE,10,5)
    shoplight(w*.5,1.177,3.115,5.888,153,(1,.641,.332))
    with frame(w,0,0,pi/2):
        crown(d,b,e,[3.143,d*.504,d-3.056],r,RED,True)
        for x in [.289,5.419,d-.299]:
            rusticated(x,.086,b,.614,.411)
        for x in [.691,2.819,4.967]:granite(x,.327,up)
        for x in [1.754,3.884]:
            gin_arch(x,1.984,up,.296,r,True)
            medallion(x+.881,up+.911)
        for l,q in [(5.714,6.714),(8.664,9.941),(11.876,12.706),(14.658,d-.482)]:
            stripe(l,q,-.067,up+1.216,.542,RED)
        for x in (7.692,10.907,13.678):
            gin_arch(x,1.924,up,.461,r,False,x==10.907)
            box(x,1.782,up*.5,2.078,.219,up+.159,t.M('38302B'))
        box(d/2,-.166,b+.023,d,.281,.116,LIME)
        stripe(0,d,-.603,.532,.135,BASALT,-.137)
        box(6.273,-.278,3.513,1.796,.1,.287,BLACK)
        label('GREAT GEORGE STREET',6.273,-.343,3.513,.139,W,font='Narrow',max_width=1.68)
        railing(d)
        for j,x in enumerate([7.692,10.907,13.678]):
            for s in [-1,1]:
                box(x+.841*s,-.037,2.044,.088,.176,2.919,BLACK)
                box(x+.828*s,-.064,2.226,.039,.033,2.134,t.BRASS)
            if j!=1:
                shops.herb(x,.449,1.146,r,1.572)
                box(x,.521,.983,1.711,.686,.323,t.SOOT)
                t.panel(x,1.248,2.42,1.639,2.865,t.GLAZES[4])
            else:
                box(x,-.086,2.648,.653,.121,.766,sc.CREAM)
                label('47',x,-.161,2.651,.37,BLACK,font='Roman')
                box(x,.169,1.202,1.999,.831,.218,BASALT)
            shoplight(x,.554,3.478,1.144,24,(1,.791,.496))
    for y in (.25,d-.154):box(w-.64,y,5.371,.301,.194,.601,CREAM)
    hip(w,d,e,42.946-z,r,False)

def nando_window(x,u,bot,top,r,door=False,vent=False):
    rise=min(u*.49,1.063)
    spring=top-rise
    t.panel(x,.178,(top+bot)/2,u,top-bot,sc.GLASS)
    sc.trim(x,.146,(top+bot)/2,u,top-bot,BLACK,.079)
    for s in (-1,1):
        p=[(x+s*u*.5*cos(i*pi/30),spring+rise*sin(i*pi/30)) for i in range(16)]
        t.vpoly(p+[(x+s*u*.5,top)],.028,.179,BLACK)
        if door:
            box(x+s*u*.26,.055,bot+1.276,.052,.089,2.631,BLACK)
            box(x+s*u*.161,-.057,bot+1.149,.028,.067,.615,t.BRASS)
    box(x,.061,spring-.026,u,.222,.143,BLACK)
    if vent:
        for k in range(18):
            box(x,.083,spring+.061+k*rise/19,u,.087,.033,t.IRON)
    if not door:
        box(x,.082,bot+.177,u,.323,.389,BLACK)
        t.panel(x,.129,bot+1.187,u-.064,.761,t.M('716050','window'))
    box(x,.166,bot-.451,u,.318,.941,t.IRON)
    if door:
        for k in range(3):
            box(x,-.199-.261*k,bot-.078-.132*k,u+.013,.276,.151,BASALT)
def nando_face(length,n,bot,b,r,side):
    step=(length-.491)/n
    for j in range(n):
        x=.167+(j+.5)*step
        nando_window(x,step-.413,bot,b-.987,r,False,side and j<2)
        stripe(x-step/2-.212,x-step/2+.212,-.81,b,.477,W)
    stripe(length-.53,length,-.821,b,.476,W)
    stripe(0,length,b-1,b,.497,W)
    box(length*.5,-.216,b-.018,length,.22,.103,CREAM)
    l=length*(.719 if side else .456)
    label('Nando’s',l+.014,-.272,b-.495,.834,BLACK,font='Roman',max_width=3.413)
    label('Nando’s',l,-.311,b-.469,.834,t.M('A31814'),font='Roman',max_width=3.413)

def nando(w,d,z,mini,r):
    b=5.115;e=41.256-z;rad=1.947
    arc=[(rad+rad*cos(pi+i*pi/32),rad+rad*sin(pi+i*pi/32)) for i in range(17)]
    curve=arc+[(w,0),(w,d),(0,d)]
    prism(curve,b,e-.17,RUBY)
    prism(curve,e-.17,e+.033,t.SOOT)
    prism(curve,mini-z,.076,BASALT)
    box((w+2.179)/2,(d+2.937)/2,(b+mini-z)/2,w-2.179,d-2.937,b-mini+z,t.M('472F25'))
    stripe(w-.174,w,-.84,b,d,t.M('423532'),0)
    stop=d-rad;run=w-rad
    with frame(rad,0,0):
        nando_face(run,2,.164,b,r,False)
        crown(run,b,e,[1.119,run-1.879],r,RUBY,False,True,False)
        with frame(run-1.005,-.227,b-.852,-pi/2):
            box(.673,0,.268,1.418,.111,.066,BLACK)
            beam((1.167,-.065,-.133),(1.167,.064,-.133),.337,BLACK,22)
            label('N',1.167,-.081,-.132,.443,t.M('AE2323'),font='Roman')
    with frame(0,d,0,-pi/2):
        nando_face(stop,5,.218,b,r,True)
        crown(stop,b,e,[2.617,stop*.556,stop-1.678],r,RUBY,True,True,True,False)
    # Circular brickwork, three swept stone bands and a recessed chord
    # for the sashes and diagonal restaurant door. No planar chamfer in silhouette.
    for j,(p,q) in enumerate(zip(arc,arc[1:])):
        yaw=atan2(q[1]-p[1],q[0]-p[0])
        length=dist(p,q)
        with frame(*p,0,yaw):
            if j<4 or j>=12:stripe(-.017,length+.017,-.683,b+.012,.336,W)
            stripe(-.013,length+.013,b-1.046,b+.014,.399,W)
            # The underlying brick skin runs up to the projecting sash cases.
            for h,dep,dh,c in [(b-.006,.314,.101,CREAM),(b+.644,.21,.081,t.SOOT),(e-.264,.214,.16,CREAM),(e-.124,.31,.144,LIME),(e-.032,.386,.092,CREAM),(e+.031,.406,.035,t.LEAD)]:
                box(length*.5,-dep/2,h,length+.046,dep,dh,c)
    x,y=arc[8]
    with frame(x,y,0,-pi/4):
        nando_window(0,1.476,-.068,b-1.034,r,True)
        for s in [-1,1]:
            box(s*.806,-.019,1.668,.176,.414,4.951,W)
        for k,(lo,hi) in enumerate([(b+.648,e-4.288),(e-2.949,e-1.327)]):
            dress(0,lo,hi,1.323,r,W,k==1,3)
            for s in [-1,1]:
                box(.731*s,.035,(lo+hi)/2,.181,.438,hi-lo+.101,CREAM)
        sc.board(1.388,-.492,footing.here(1.388,-.492)-.014,-.086,'MENU')
        box(0,1.832,1.423,1.473,.097,3.012,BLACK)
        t.panel(0,1.721,1.464,1.386,2.789,t.GLAZES[4])
        sc.trim(0,1.698,1.467,1.4,2.802,t.LEAD,.046)
        label('WELCOME',0,1.651,1.86,.187,CREAM,font='Sans')
        shoplight(0,.841,2.943,1.04,49,(1,.685,.436))
    # Interior continues around to the Great George Street return.
    for j in range(5):
        y=2.974+2.582*j
        for q in (-.481,.481):
            box(1.171,y+q,.522,1.272,.374,.85,t.M('7B3825'))
        box(1.157,y,.816,1.232,.698,.091,t.WOOD)
        box(1.157,y,.426,.124,.119,.824,t.IRON)
        beam((1.049,y,2.461),(1.049,y,b),.018,BLACK,6)
        cyl(1.049,y,2.416,.212,.259,t.M('B07642'),13,.115)
        cyl(1.049,y,2.279,.176,.034,t.FIRE,11)
    for j in (3.23,5.905):
        box(j,1.285,.696,1.732,1.001,1.221,t.WOOD)
        box(j,1.287,1.361,1.779,1.094,.124,t.SOOT)
        for k in range(5):cyl(j-.5+k*.25,1.,1.556,.057,.279,r.choice(t.STOCK),8)
    shoplight(4.718,.912,3.743,4.591,139,(1,.665,.343))
    with frame(0,d,0,-pi/2):shoplight(7.123,.922,3.763,11.886,252,(1,.711,.423))
    hip(w,d,e,43.823-z,r,True)

def annex(i,r):
    remove_context(i)
    setgroup('05  /  Backstreets','Great George St  /  '+str(i))
    P=ext(i)
    small=i==GEORGE2
    if small:P=[P[k] for k in (1,0,3,2)]
    else:P=[P[k] for k in (2,1,0,3)]
    L=t.local_coords(P);w=L[1][0]
    x,y=P[0];a=atan2(P[1][1]-y,P[1][0]-x)
    top=36.957 if small else 39.988
    c=RUBY if small else RED
    with frame(x,y,0,a):
        prism(L,26.444,top,c)
        prism(L,top,top+.064,t.SLATE)
        if small:
            for j in range(2):
                x=w*(.294+.421*j)
                t.sash(x,33.756,1.337,1.976,r,W,rows=1)
                sc.panel_door(x,-.194,29.727,1.387,2.562,BLACK)
            box(w*.5,-.103,32.786,w,.207,.199,CREAM)
            with frame(0,0,top):rt.plant(w,7.34,r)
        else:
            for j in range(4):
                x=w*(.132+.245*j)
                for k in range(2):
                    dress(x,32.583+3.929*k,35.051+3.094*k,1.189,r,BLACK,bool(k))
                if j!=1:dress(x,29.031,31.104,1.023,r,BLACK)
                else:
                    sc.panel_door(x,-.214,28.823,1.354,2.387,BLACK,True)
                    ch.head(x,31.476,1.832,1)
            rusticated(.306,28.073,top,.549)
            for z in (32.076,32.504,36.353):
                box(w/2,-.177,z,w,.217,.12,LIME)
            t.cornice(w/2,w,top+.08,CREAM)
            railing(w)
            for j in range(3):
                for k in range(3):
                    if k>0 and j==0:continue
                    ms.skylight(1.512+k*1.789,2.027+j*1.949,top+.065,1.348,1.416)
            with frame(6.632,0,top):rt.plant(3.877,7.333,r)
            for j in range(5):
                cyl(4.466+.361*j,7.11,40.632,.123,1.412,t.BRICK,10)
        for a0,b0 in zip(L,L[1:]+L[:1]):
            u=dist(a0,b0)
            with frame(*a0,0,atan2(b0[1]-a0[1],b0[0]-a0[0])):
                box(u/2,.091,top+.168,u,.239,.247,CREAM)
                if a0==L[2]:
                    t.sidewall(u,top-.281,r,c,lod=0,base=30.721)
def replace(i,p,z,mini,h,r,occupied):
    if i not in (CASS,GIN,NANDOS):return False
    x,y=p[0]
    if i==CASS:
        remove_context(HIGHGATE)
        extra=ext(HIGHGATE)
        p=[p[0],extra[2],extra[3],extra[4]]+p[2:]
        z=(roadheight(x,y)+roadheight(*p[1]))/2+.134
        setgroup('03 • Park Street | West','PS 43–45  /  Cass Art + Highgate · 277783075 + 277784373')
    L=t.local_coords(p)
    w=L[1][0];d=max(v[1] for v in L)
    with frame(x,y,z,atan2(p[1][1]-y,p[1][0]-x)):
        if i==CASS:cass(w,z,mini,L,r)
        if i==GIN:gin(w,d,z,mini,r)
        if i==NANDOS:nando(w,d,z,mini,r)
    if i==GIN:annex(GEORGE1,r)
    if i==NANDOS:annex(GEORGE2,r)
    return True
