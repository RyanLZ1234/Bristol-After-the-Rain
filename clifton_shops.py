"""Sloping eastern pavement at the last four full-depth shops.
The facing, arc returns and display joinery are entirely modelled. No signs
or photographs are baked into the glass. Interior fittings are illustrative.
"""
from kit import *
import terrace as t, great_george as gg, midstreet as ms, mid_shops as shops
import avenue as av, shopcraft as sc, chambers as ch, clifton as cl, footing
from random import Random
W=gg.W; CREAM=gg.CREAM; BLACK=gg.BLACK; GLASS=sc.GLASS; IVORY=t.IVORY
SILVER=t.M('ABAEAF','metal'); DARK=t.M('212429','metal'); TEAK=t.M('835C3F')
OAK=t.M('BA946A'); RAW=t.M('D8B98A'); PALE=t.M('DBCDB6'); LIME=t.M('D6C7A5','trim')
INK=t.M('111317'); AQUA=t.M('7EADA6'); JADE=t.M('3D7774')
CLOUD=t.M('EEEAE2'); GREEN=t.M('445B41'); MINT=t.M('9AB6A3'); SAGE=t.M('B1C6B0')
OLIVE=t.M('667456'); PINK=t.M('CE6F77'); VIVO=t.M('19202E'); ORANGE=t.M('E76C22')
LIT=t.M('FFBB75','glow'); FROST=t.M('FAF6EE','glow')
DEPTH={78:5.92,80:5.617,82:6.517,84:6.125}
FLOOR={78:.208,80:.157,82:.103,84:.101}
EDGE={78:.945,80:.913,82:.669,84:.923}
def inside(num,w,h,r):
    d=DEPTH[num];z=FLOOR[num]
    c={78:t.M('604232','brick'),80:LIME,82:PALE,84:RAW}[num]
    box(w*.5,d*.5-.078,z-.362,w,d+.594,.722,t.M('675F56','concrete'))
    box(w*.5,d*.5,h+.096,w,d+.16,.21,PALE if num!=78 else DARK)
    for x in (.108,w-.108):box(x,d*.5,(h+z)*.5,.218,d+.158,h-z+.04,c)
    box(w*.5,d-.003,(h+z)*.5,w,.164,h-z+.04,c)
    if num!=82:
        wd=w/23;cs=[RAW,OAK,LIME,PALE] if num!=78 else [OAK,TEAK,t.WOOD]
        for i in range(23):
            for j in range(3):
                box((i+.5)*wd,-.116+(j+.5)*d/3,z,wd-.004,d/3-.008,.023,r.choice(cs))
    for y in (.863,d-.989):
        box(w*.5,y,h-.033,w-.82,.043,.066,DARK)
        for j in range(5):
            x=.781+(w-1.562)*j*.25
            with frame(x,y,h-.087,0,r.uniform(-.321,.276),r.uniform(-.221,.264)):
                cyl(0,0,-.042,.074,.146,DARK,10)
                cyl(0,0,-.121,.062,.014,FROST if num!=78 else LIT,10)
        shoplight(w*.501,y,h-.253,w*.763,110 if num!=78 else 77,
                  (1,.813,.607) if num!=78 else (1,.539,.287),depth=.5)
    # The deep lintel over the setback continues under the wall, including
    # the darker ends at the two party walls.
    box(w*.5,1.607,h+.317,w,3.571,.557,c)
    for x in (.13,w-.13):
        box(x,-.093,z-.225,.283,.443,.797,t.SOOT)
def sign(x,z,w,h,col,callback,tip=-.434,th=.122):
    # Both faces of the flag read correctly walking up and down the hill.
    for k in (-1,1):
        box(x,tip-.046,z+k*h*.241,.071,.376,.059,t.IRON)
    mid=tip-.206-w*.5
    box(x,mid,z,th,w,h,col)
    for s in (-1,1):
        with frame(x+s*(th*.5+.004),mid,z,s*pi/2):callback()
def glass_span(a,b,lo,hi,col,plinth=.0,edge=.039):
    # An individual piece of clear glass with a mortised bottom rail.
    length=dist(a,b)
    with frame(*a,0,atan2(b[1]-a[1],b[0]-a[0])):
        t.panel(length*.5,0,(hi+lo)*.5,length,hi-lo,GLASS)
        for z in (lo,hi):box(length*.5,-.012,z,length+.004,.068,edge,col)
        if plinth:box(length*.5,.018,lo-plinth*.5,length+.003,.115,plinth,INK)
def feet(x,y,z,dx,dy,h,col):
    for i in (-1,1):
        for j in (-1,1):
            beam((x+i*dx,y+j*dy,z),(x+i*dx*.73,y+j*dy*.73,z+h),.017,col,7,.028)
def chair(x,y,z,yaw,col):
    with frame(x,y,z,yaw):
        feet(0,0,0,.185,.201,.437,DARK)
        box(0,0,.446,.417,.401,.059,col)
        for j in (-1,1):beam((j*.166,.162,.466),(j*.184,.237,.833),.021,DARK,7)
        box(0,.211,.76,.409,.066,.18,col)
def bowl(x,y,z,r):
    cyl(x,y,z+.053,.071,.109,CREAM,12,.139)
    cyl(x,y,z+.113,.137,.018,INK,12)
    cyl(x,y,z+.124,.126,.013,r.choice([OAK,TEAK,ORANGE]),12)
    for k in (-1,1):
        beam((x-.072+k*.014,y,z+.121),(x+.167,y+.131+k*.013,z+.286),.006,PALE,5)
def shop78(w,h,r):
    # Charcoal glazed tiles, a private upper entrance, lit menu and open bar.
    c=t.M('232329')
    lime=t.M('C5CC35','glow')
    sc.casing(w,h+EDGE[78],c,c,EDGE[78])
    for row in range(6):
        q=round(w/.303)
        for i in range(q):
            x=w*(i+.5)/q
            box(x,-.459,h+.117+.137*row,w/q-.009,.103,.131,r.choice((DARK,c,INK)))
    for z in (h+.018,h+.873):box(w*.5,-.392,z,w,.336,.074,BLACK)
    label('Yakinori',w*.177,-.531,h+.47,.543,lime,font='Sans',max_width=w*.263)
    label('Noodle • Bento • Sushi',w*.455,-.53,h+.427,.228,t.M('E37E3B','glow'),font='Narrow',max_width=w*.288)
    for x in (.078*w,.319*w,.614*w):
        beam((x,-.312,h+.947),(x,-.726,h+.972),.018,DARK,8)
        cyl(x,-.734,h+.964,.093,.08,INK,10)
        cyl(x,-.734,h+.921,.083,.013,LIT,10)
    sign(w*.936,h+.062,.722,.823,BLACK,lambda:label('Y',0,-.014,0,.712,lime,font='Sans'),-.538)
    for x,ww in [(w*.205,.748),(.29,.164),(w-.279,.192)]:
        box(x,-.118,h*.5,ww,.488,h+.069,c)
    x=w*.112;lo=.397
    box(x,.447,1.817,1.26,1.126,2.787,BLACK)
    sc.panel_door(x,-.274,lo,1.045,2.189,c)
    box(x,-.221,2.849,1.092,.092,.501,PALE)
    sc.trim(x,-.29,2.856,1.138,.547,c,.063)
    label('78',x,-.335,2.834,.143,BLACK,font='Narrow')
    av.steps(x,lo,1.17)
    shops.menu(w*.204,-.412,1.656,'YAKINORI',.59,1.322)
    z=FLOOR[78]
    ms.opening(2.04,3.659,h,c,2,(1,),.386,2.49,z)
    av.steps(3.254,z,.98)
    for a,b in [(3.651,5.879),(5.879,w-.327)]:
        glass_span((a,-.159),(b,-.159),.451,h,c,.871,.075)
        box((a+b)*.5,-.202,2.486,b-a,.118,.084,c)
    for x in (3.657,5.879,w-.322):
        box(x,-.214,h*.5+.191,.079,.114,h-.382,c)
    box(5.879,-.275,1.417,.027,.022,2.042,ORANGE)
    box(w*.711,.374,1.153,w*.552,.565,.089,OAK)
    box(w*.711,.372,.695,w*.548,.499,.821,TEAK)
    for k in range(24):
        box(3.704+k*.183,.102,.737,.094,.066,.771,OAK)
    for j in range(5):
        x=4.086+j*.832
        chair(x,.994,z,.106*(j-2),ORANGE)
        bowl(x,.441,1.201,r)
        ch.lamp(x,.472,h,.612)
    for y in (2.203,3.671,5.019):
        for x in (1.144,w-1.147):
            cyl(x,y,z+.388,.064,.767,t.IRON,9)
            box(x,y,z+.79,1.429,.787,.087,OAK)
            chair(x-.352,y-.557,z,pi,ORANGE)
            chair(x+.352,y+.559,z,0,ORANGE)
            ch.lamp(x,y,h,.401)
    for i in range(3):
        x=2.805+i*1.342
        shops.menu(x,5.734,2.231,('NOODLES','BENTO','SUSHI')[i],1.191,1.117)
    box(4.302,4.513,.764,4.076,.661,1.159,TEAK)
    box(4.302,4.513,1.343,4.244,.789,.059,INK)
    shoplight(4.26,3.026,h-.141,4.97,123,(1,.532,.289))

def display_form(x,y,z,angle,dress,scarf,motion=.09):
    from streetlife import _loft as loft
    with frame(x,y,z,angle):
        box(0,0,.036,.477,.454,.063,SILVER)
        # Cast mannequin, in a folded wrap and heels.
        for s in (-1,1):
            sh=s*.105
            loft([(sh*1.12,-.153-s*motion,.056,.043,.082),(sh*1.133,-.109-s*motion,.101,.051,.127),
                  (sh*1.135,-s*motion,.177,.031,.038),(sh,-s*motion*.75,.386,.059,.067),
                  (sh,-.049-s*motion*.36,.555,.055,.061),(sh,.016,.861,.092,.091)],
                  [INK,INK,CLOUD,CLOUD,CLOUD],10)
        loft([(0,.011,.619,.261,.204),(0,.029,.747,.218,.156),(0,.028,.936,.188,.134),
              (0,0,1.123,.126,.103),(0,-.021,1.257,.179,.142),(0,.006,1.4,.202,.093),
              (0,.007,1.442,.104,.083)],dress,17,.051)
        for k in range(5):
            sphere(.024,-.129,1.158+.052*k,.008,.009,.008,t.BRASS,6,3)
        for s in (-1,1):
            a=(s*.163,.008,1.359);b=(s*.241,-s*.042,1.103);c=(s*.196,-.089-.057*s,.914)
            sphere(*a,.08,.08,.073,dress,8,5)
            beam(a,b,.073,dress,9,.058)
            beam(b,c,.061,dress,9,.044)
            sphere(*b,.066,.056,.067,dress,8,5)
            sphere(c[0],c[1]-.017,.865,.029,.047,.084,CLOUD,9,5)
        loft([(0,.01,1.391,.061,.055),(0,.012,1.526,.055,.059),(0,-.05,1.569,.052,.066),
              (0,-.03,1.667,.082,.104),(0,-.019,1.734,.08,.088),(0,-.019,1.781,.037,.041)],CLOUD,11)
        cyl(0,0,1.436,.112,.061,scarf,10,.09)
        beam((.066,-.059,1.457),(-.016,-.172,1.256),.051,scarf,8,.028)
def poster(x,y,z,w,h,col,legend):
    box(x,y,z,w,.026,h,col)
    label(legend,x,y-.022,z+.022,.291,CLOUD,font='Narrow',max_width=w*.757)
    box(x,y-.022,z-.192,w*.384,.011,.014,CLOUD)
    for s in (-1,1):
        cyl(x+s*w*.407,y,z+h*.5+.217,.006,.451,t.IRON,5)
def shop80(w,h,r):
    sc.casing(w,h+EDGE[80],JADE,AQUA,EDGE[80])
    box(w*.5,-.455,h+.441,w-.398,.168,.694,AQUA)
    label('J  I  G  S  A  W',.623*w,-.554,h+.506,.351,BLACK,font='Italic',max_width=2.246)
    label('L O N D O N      E N G L A N D',.62*w,-.553,h+.251,.071,BLACK,font='Light')
    sign(w*.953,h-.065,.795,.683,AQUA,lambda:label('J I G S A W',0,-.012,0,.142,BLACK,font='Light',max_width=.632))
    box(.376,-.112,h*.5,.213,.444,h,AQUA)
    x=.928;sl=.371
    av.steps(x,sl,1.096)
    box(x,.475,sl-.156,1.166,1.167,.314,t.KERB)
    box(x,.937,1.724,1.038,.331,3.213,DARK)
    sc.panel_door(x,.723,sl,1.03,2.21,JADE)
    poster(x,.671,1.611,.629,1.086,t.M('715C57'),'JIGSAW')
    for xx in (.411,1.52):
        box(xx,.481,h*.5,.132,1.283,h,AQUA)
        box(xx,-.221,h*.5,.19,.17,h,JADE)
    z=FLOOR[80]
    for a,b in [(1.613,4.212),(5.977,w-.267)]:
        ms.opening(a,b,h,JADE,3 if a<2 else 2,(),.497,2.741,z)
        box((a+b)*.5,-.114,.071,b-a,.34,.758,JADE)
        box((a+b)*.5,-.182,.449,b-a+.065,.321,.078,AQUA)
        for j in range(6):box(a+(j+.48)*(b-a)/6,-.294,.131,.032,.04,.531,AQUA)
    for x,s in [(4.206,1),(5.972,-1)]:
        glass_span((x,-.152),(x+s*.292,.759),z,h,JADE)
        box(x,-.121,(h+z)*.5,.099,.181,h-z,JADE)
        beam((x,-.191,2.741),(x+s*.292,.759,2.741),.046,JADE,6)
    with frame(0,.932,0):ms.opening(4.421,5.737,h,JADE,1,(0,),.0,2.741,z)
    av.steps(5.097,z,1.734,-.265)
    box(5.093,.253,z-.058,1.79,1.062,.126,t.KERB)
    display_form(2.142,.427,.413,-.253,t.M('31404B'),CLOUD)
    display_form(2.927,.706,.42,.36,t.M('C1AD91'),PINK,-.116)
    display_form(6.647,.635,.353,-.33,t.M('70585F'),RAW)
    for x,y,z0 in [(2.142,.427,.413),(2.927,.706,.42),(6.647,.635,.353)]:
        box(x,y,(z+z0)*.5,.65,.682,z0-z,CLOUD)
    poster(3.739,.031,1.891,.653,1.115,PINK,'SALE')
    poster(7.151,.152,2.113,.468,.701,PINK,'SALE')
    for y in (2.274,3.885):
        for x in (1.363,w-1.347):
            with frame(x,y,0,pi*.5):ms.rack(0,z,t.BRASS,1.681,1)
        shoplight(w*.479,y,h-.097,w*.577,99,(1,.842,.743))
    for x in (2.443,4.005,5.46):
        with frame(x,4.191,0):ms.rack(0,z,SILVER,1.721,.97)
    box(4.243,3.15,.592,1.802,1.047,.835,OAK)
    for j in range(8):
        box(4.247+.659*(j%2)-.323,3.121,1.041+j//2*.089,.481,.526,.08,t.STOCK[j])

def ionic(x,y,z,c):
    box(x,y,z+.15,.626,.434,.087,c)
    box(x,y,z+.082,.567,.364,.061,c)
    for s in (-1,1):
        u=x+s*.182
        beam((u,y,z),(u,y-.216,z),.118,c,18)
        last=None
        for k in range(30):
            angle=pi*.5-k*.344
            R=.109-.00323*k
            q=(u+s*R*cos(angle),y-.219,z+R*sin(angle))
            if last:beam(last,q,.011,t.SILL,5)
            last=q
        sphere(u,y-.227,z,.026,.018,.026,c,8,4)
    for k in range(5):
        sphere(x+.065*(k-2),y-.183,z-.077,.023,.045,.053,CREAM,7,5)
    box(x,y,z-.166,.461,.368,.077,c)
def crown(w,b):
    x=w*.5
    for z,depth,ht,c in [(b+.081,.63,.103,CREAM),(b+.02,.533,.082,LIME),
                         (b-.048,.504,.071,CLOUD),(b-.101,.466,.047,CREAM)]:
        box(x,-depth*.5+.018,z,w+.021,depth,ht,c)
    for j in range(31):
        q=pi/2*(j-15)/16
        a=1.689*sin(q);d=1.689*sin(q+pi/32)
        def disp(xx):return b+.132+.489*(1-(xx/1.689)**2)
        t.vpoly([(x+a,b+.071),(x+d,b+.071),(x+d,disp(d)),(x+a,disp(a))],-.465,-.159,CREAM)
    cl.cap_curve(x,b+.088,3.417,.523,-.546,-.129,.077,LIME)
    cl.cap_curve(x,b+.167,3.514,.527,-.629,-.124,.069,CLOUD)
    cl.cap_curve(x,b+.219,3.493,.536,-.647,-.22,.042,CREAM)
    for s in (-1,1):
        last=(x+s*.251,-.511,b+.316)
        for j in range(11):
            u=.292+j*.108
            p=(x+s*u,-.512,b+.191+.051*sin(j*.624))
            beam(last,p,.023,cl.PALE,6,.017)
            last=p
            for a in (1,-1):
                with frame(p[0],p[1],p[2]+a*.027,0,s*a*.936):
                    sphere(0,-.008,a*(.076-.004*j),.042,.049,.138-.006*j,CLOUD,7,4)
        cl.bud(x+s*1.493,-.487,b+.168,.107,CLOUD)
    for rad,y,c in [(.304,-.527,LIME),(.269,-.553,CLOUD),(.226,-.576,CREAM)]:
        beam((x,-.374,b+.329),(x,y,b+.329),rad,c,36)
    label('82',x,-.593,b+.337,.282,cl.DARK,font='Roman')
def blank(x,y,z,scale=1):
    for s in (-1,1):
        label('BLANK' if s<0 else 'STREET',x+s*.528*scale,y,z,.243*scale,CLOUD,font='Sans',max_width=.783*scale)
    box(x,y+.006,z,.154*scale,.032,.154*scale,CLOUD)
    for u in (-1,1):box(x+u*.046*scale,y-.015,z,.028*scale,.011,.094*scale,MINT)
def flat_white(x,y,z,clr):
    cyl(x,y,z+.061,.037,.122,clr,11,.049)
    cyl(x,y,z+.118,.049,.018,CLOUD,11)
    cyl(x,y,z+.134,.042,.018,CREAM,11)
    cyl(x,y,z+.067,.044,.053,MINT,11)
def bench(x,y,z,w):
    box(x,y,z+.211,w,.558,.405,OLIVE)
    box(x,y-.036,z+.435,w+.044,.574,.109,MINT)
    box(x,y+.217,z+.686,w+.018,.127,.471,MINT)
    beam((x-w*.5,y+.171,z+.899),(x+w*.5,y+.171,z+.899),.04,SAGE,9)
    for i in range(1,round(w/.144)):
        box(x-w*.5+i*.144,y+.147,z+.706,.012,.019,.398,OLIVE)
def olive_tree(x,y,z,r):
    clay=t.M('A6876B','trim');wood=t.M('594931')
    leaves=[t.M(c,'leaf') for c in ('7C8951','455D31','334121','677344','677959')]
    cyl(x,y,z+.237,.226,.471,clay,15,.291)
    cyl(x,y,z+.464,.301,.078,clay,15)
    cyl(x,y,z+.501,.284,.015,wood,15)
    p=Vector((x+.046,y-.13,z+1.211))
    beam((x,y,z+.457),p,.049,wood,8,.036)
    for k in range(12):
        a=2.4*k
        u=Vector((cos(a),sin(a),0))
        q=p+u*.294+Vector((0,0,r.uniform(.324,.992)))
        beam(p,q,.023,wood,6,.009)
        for j in range(4):
            v=a+j*.961-1.469
            s=p.lerp(q,.548+j*.149)
            b=s+Vector((cos(v)*.291,sin(v)*.271,r.uniform(.221,.457)))
            beam(s,b,.008,wood,5,.003)
            for l in range(16):
                pt=s.lerp(b,l/16)
                t0=v+2.398*l
                m=Vector((cos(t0),sin(t0),r.uniform(-.819,.74)))*r.uniform(.097,.162)
                n=Vector((-m.y,m.x,r.uniform(-.042,.077)))*.172
                tip=pt+m
                mid=pt+m*.481+Vector((0,0,.019))
                col=r.choice(leaves)
                face([pt,mid-n,tip,mid+n],col)
def blank_counter(w,z,h,r):
    # The round end is drawn in the floor plane. Two metal edges catch the
    # front windows in reflection as the camera passes.
    u=w-.991;y=2.739;R=.573
    c=t.M('E6DDD0','concrete')
    pts=[(u+R*cos(j*pi/26),y-R*sin(j*pi/26)) for j in range(27)]
    p=pts+[(u-R,5.673),(u+R,5.673)]
    prism(p,z,z+1.001,c)
    for dh,rr in ((.114,.014),(.932,.018),(1.017,.034)):
        for p0,p1 in zip(p,p[1:]):
            beam((*p0,z+dh),(*p1,z+dh),rr,SILVER,7)
    for j,(a,b) in enumerate(zip(pts,pts[1:])):
        if j%2:cyl(*a,z+.512,.01,.714,LIME,5)
    for j in range(3):
        box(u,3.235+j*.831,z+1.239,.568,.708,.459,SILVER if j<2 else DARK)
        box(u-.293,3.24+j*.831,z+1.271,.067,.69,.177,INK)
        for k in (0,1):
            cyl(u-.345,3.073+k*.277+j*.831,z+1.137,.032,.13,SILVER,10)
            flat_white(u+.152,3.132+k*.173+j*.831,z+1.471,CLOUD)
    box(w*.549,5.942,z+.62,5.736,.609,1.191,OLIVE)
    box(w*.549,5.934,z+1.219,5.801,.739,.094,LIME)
    box(w*.548,6.336,z+2.087,5.781,.19,1.787,MINT)
    for i in range(4):
        box(3.954,6.05,z+1.381+i*.374,5.637,.369,.054,OLIVE)
        for j in range(17):
            x=1.563+j*.299
            if i<2 and j<5 or j>10:
                box(x,5.957,z+1.552+i*.374,.177,.168,.277,r.choice([SAGE,CLOUD,LIME]))
                box(x,5.861,z+1.534+i*.374,.093,.035,.082,OLIVE)
    for j in range(3):
        x=3.135+j*.873
        box(x,5.749,z+2.019,.836,.057,1.077,PALE)
        label(('COFFEE','COLD','MATCHA')[j],x,5.707,z+2.387,.107,BLACK,font='Narrow')
        for k in range(10):
            box(x-.099,5.711,z+2.241-.069*k,.43-.094*(k%3),.032,.014,OLIVE)
            box(x+.232,5.71,z+2.241-.069*k,.117,.031,.014,OLIVE)
        ch.lamp(x,4.227,h,.455)
def shop82(w,h,r):
    z=FLOOR[82];b=h+EDGE[82]
    c=t.M('EEE7D8','trim')
    # Ionic jambs flank the rolled plate-glass display.
    for x in (.351,w-.351):
        box(x,-.09,(h-.47)*.5,.686,.639,h+.526,c)
        box(x,-.299,(h-.066)*.5,.411,.387,h+.112,CREAM)
        for j in range(7):
            box(x+.051*(j-3),-.498,h*.528,.023,.018,h-.97,PALE)
        box(x,-.269,.143,.607,.622,1.006,INK)
        box(x,-.379,.686,.519,.482,.095,CREAM)
        box(x,-.329,.764,.495,.491,.059,LIME)
        ionic(x,-.391,h-.124,c)
    crown(w,b)
    box(w*.5,-.106,h+.267,w-.994,.672,.534,MINT)
    for dz in (.017,.489):box(w*.5,-.326,h+dz,w-.814,.362,.053,CLOUD)
    blank(w*.5,-.46,h+.262)
    sign(w-.607,h-.24,.817,.492,MINT,lambda:blank(0,-.013,0,.359),-.568)
    # Quarter rounds run into parallel internal returns to the inset doors.
    centre=w*.5;R=.399;inset=.817;low=z+.331
    for s in (-1,1):
        a=.668 if s<0 else w-.668
        x=centre+s*(R+inset)
        chain=[(a,-.177),(x,-.177)]
        for j in range(1,19):
            u=j*pi/36
            chain.append((x-s*R*sin(u),-.177+R*(1-cos(u))))
        chain.append((centre+s*inset,1.497))
        for q,t0 in zip(chain,chain[1:]):
            glass_span(*( (q,t0) if s<0 else (t0,q)),low,h-.053,SILVER,1.018,.064)
            beam((*q,1.739),(*t0,1.739),.012,SILVER,6)
            beam((*q,low-.109),(*t0,low-.109),.013,t.LEAD,6)
        for xx,yy in ((a,-.201),(a*.288+x*.712,-.186),(centre+s*inset,.919)):
            box(xx,yy,(h+low-.019)*.5,.028,.04,h-low,SILVER)
    with frame(0,1.665,0):ms.opening(centre-inset,centre+inset,h-.026,CLOUD,2,(0,1),0,2.684,z)
    for s in (-1,1):
        beam((centre+s*.147,1.321,.965),(centre+s*.147,1.321,1.547),.019,SILVER,10)
        box(centre+s*inset*.5,1.452,1.441,.034,.062,2.479,CREAM)
        for j in range(4):
            box(centre+s*inset*.5,1.453,.647+.497*j,inset-.152,.061,.034,CREAM)
    av.steps(centre,z,1.722,-.301)
    # Pale checkerwork returns behind the bent plate.
    for j in range(18):
        for k in range(17):
            q=w/18;d=6.847/17
            box((j+.5)*q,-.373+(k+.5)*d,z,q-.007,d-.007,.023,CREAM if (j+k)%2 else t.M('B1A896','concrete'))
    box(centre,1.081,z+.02,1.459,.681,.027,OLIVE)
    bench(1.727,.931,z,1.721)
    bench(1.779,3.712,z,2.151)
    for x,y in [(1.503,.292),(1.321,2.993),(2.347,3.083)]:
        cyl(x,y,z+.361,.037,.72,SILVER,9)
        cyl(x,y,z+.752,.306,.049,CREAM,22)
        flat_white(x+.028,y,z+.789,CLOUD)
    olive_tree(1.717,1.914,z,r)
    box(5.877,.241,z+1.016,1.853,.396,.073,CREAM)
    for j in range(3):
        x=5.239+j*.586;y=.829
        feet(x,y,z,.158,.176,.682,SILVER)
        cyl(x,y,z+.724,.202,.094,MINT,14)
        for s in (-1,1):
            beam((x+s*.151,y+.14,z+.665),(x+s*.162,y+.209,z+1.093),.018,SILVER,7)
        box(x,y+.193,z+1.029,.404,.077,.189,MINT)
        if j!=1:flat_white(x,.237,z+1.056,CLOUD)
    blank_counter(w,z,h,r)
    box(w-.252,3.988,2.271,.129,3.451,1.114,TEAK)
    box(w-.32,3.989,1.678,.182,3.383,.027,LIT)
    for x,y in [(1.673,.857),(5.758,.915),(2.911,2.892)]:
        cyl(x,y,h-.291,.009,.589,SILVER,6)
        sphere(x,y,h-.617,.126,.126,.127,FROST,11,7)
    shoplight(3.581,3.197,h-.18,3.972,167,(1,.814,.696))

def hexagon(x,y,z,R,bar,col,flat=False):
    chain=[]
    for s in range(7):
        a=pi*(s+.5)/3
        chain.append((x+R*cos(a),y+R*sin(a),z) if flat else (x+R*cos(a),y,z+R*sin(a)))
    for k in range(6):beam(chain[k],chain[k+1],bar,col,6)
def mark(x,y,z,R):
    for q in [(-1,0),(0,0),(1,0),(-.5,1),(.5,1)]:
        hexagon(x+q[0]*R*1.765,y,z+(q[1]-.5)*1.528*R,R,R*.112,CLOUD)
def trainer(x,y,z,angle,col,r,lace=True):
    # Low rubber sole, rounded last, contrasting heel, laces, tongue.
    outline=[(-.143,-.028),(-.075,-.041),(.026,-.051),(.094,-.058),
             (.134,-.046),(.16,-.016),(.158,.019),(.128,.048),(.041,.055),
             (-.05,.033),(-.139,.037),(-.153,.01)]
    with frame(x,y,z,angle):
        c=r.choice([BLACK,t.SILL,CREAM])
        prism(outline,.002,.02,c)
        vs=[];fs=[];n=len(outline)
        for k in range(4):
            for i,(u,v) in enumerate(outline):
                rise=.132 if u<-.049 else .073 if u<.06 else .043
                if k==0:vs.append((u,v,.019))
                if k==1:vs.append((u*.973,v*.983,rise*.655+.007))
                if k==2:vs.append((u*.891,v*.727,rise))
                if k==3:vs.append((u*.847,v*.164,rise*1.031))
                if k:fs.append(((k-1)*n+i,(k-1)*n+(i+1)%n,k*n+(i+1)%n,k*n+i))
        fs.append(tuple(range(3*n,4*n)))
        mesh(vs,fs,col)
        sphere(-.081,0,.134,.039,.027,.009,INK,7,4)
        for s in (-1,1):box(-.067,s*.033,.074,.04,.006,.014,c)
        if lace:
            for j in range(4):
                a=-.036+.017*j
                beam((a,-.028,.127-.015*j),(a+.007,.028,.123-.015*j),.0031,c,5)
def shop84(w,h,r):
    sc.casing(w,h+EDGE[84],VIVO,VIVO,EDGE[84])
    box(w*.5,-.45,h+.417,w-.171,.159,.692,VIVO)
    mark(.865,-.549,h+.441,.117)
    label('VIVOBAREFOOT',2.633,-.553,h+.444,.328,CLOUD,font='Sans',max_width=2.656)
    sign(w-.42,h-.149,.824,.843,VIVO,lambda:mark(0,-.021,0,.097),-.578)
    z=FLOOR[84];u=w*.5
    for a,b in [(.253,u-1.013),(u+1.013,w-.25)]:
        box((a+b)*.5,-.061,.023,b-a,.346,.814,VIVO)
        ms.opening(a,b,h,VIVO,1,(),.378,2.812,z)
        box((a+b)*.5,-.18,.41,b-a+.037,.259,.079,DARK)
    for signum in (-1,1):
        x=u+signum*1.013
        glass_span((x,-.184),(x,.876),z,h,VIVO)
        box(x,-.146,h*.5,.143,.203,h,VIVO)
        box(x,.361,2.794,.086,1.066,.096,VIVO)
    with frame(0,1.066,0):ms.opening(u-1.025,u+1.025,h,VIVO,2,(0,1),0,2.794,z)
    box(u,.376,z-.061,2.022,1.634,.135,t.KERB)
    av.steps(u,z,2.061)
    # Honeycomb ceiling frames, backlit stock wall and island plinths.
    for j in range(3):
        for k in range(5):
            xx=1.256+k*1.267+(.609 if j%2 else 0)
            if xx>w-.81:continue
            hexagon(xx,1.558+1.103*j,h-.196,.719,.042,BLACK,True)
            if j%2==0:
                cyl(xx,1.558+1.103*j,h-.12,.026,.154,SILVER,7)
                cyl(xx,1.558+1.103*j,h-.273,.067,.192,BLACK,9)
                cyl(xx,1.558+1.103*j,h-.375,.062,.01,FROST,9)
    palette=[W,OLIVE,VIVO,INK,t.M('C77452'),t.M('996D54'),t.M('83928B')]
    for s in (-1,1):
        with frame(u+s*(u-.351),3.286,z,-s*pi*.5):
            box(0,.003,1.473,4.889,.206,2.607,OAK)
            for j in range(5):
                x=(j-2)*.845
                for k in range(4):
                    zz=.725+k*.431
                    box(x,-.193,zz,.546,.274,.053,RAW)
                    trainer(x,-.227,zz+.028,.092,r.choice(palette),r,False)
            box(0,-.135,2.532,4.486,.041,.024,LIT)
        x=u+s*2.316
        box(x,.613,.516,1.752,1.097,.824,OAK)
        box(x,.598,.926,1.806,1.107,.061,RAW)
        for j in range(3):
            xx=x+(j-1)*.477
            box(xx,.433,1.031,.384,.324,.151,CREAM)
            trainer(xx,.407,1.11,.401,r.choice(palette),r)
            box(xx,.192,1.019,.171,.029,.085,INK)
        shops.herb(x+s*.76,1.269,z,r,1.871)
        for j in range(5):
            box(x,5.577,.576+j*.357,2.086,.362,.064,RAW)
            for k in range(4):
                trainer(x+(k-1.5)*.477,5.513,.609+j*.357,-.1,r.choice(palette),r,False)
    box(u,5.829,1.586,2.335,.382,2.75,GREEN)
    for j in range(6):
        for k in range(3):shops.herb(u-.94+j*.386,5.512,.202+k*.753,r,1.192)
    box(u,5.149,2.128,1.949,.096,.412,VIVO)
    label('VIVOBAREFOOT',u,5.084,2.127,.189,CLOUD,font='Sans',max_width=1.674)
    for y in (2.013,3.674):
        box(u,y,.387,1.827,.619,.574,OAK)
        box(u,y,.713,1.847,.638,.084,PALE)
        shoplight(u,y,h-.242,3.021,97,(1,.816,.579))
def shop(num,w,b,r):
    h=b-EDGE[num]
    inside(num,w,h,r)
    {78:shop78,80:shop80,82:shop82,84:shop84}[num](w,h,r)
