"""Charlotte Street / Park Street Avenue. Common stone details, different plots.
All survey lines are absolute metres. Window sill and interior work are
offset from the centre of the frontage. No changes to the base map.
"""
from kit import *
import terrace as t, great_george as gg, charlotte as ct, midstreet as ms
import shopcraft as sc, chambers as ch, mid_shops as shops, rooftops as rt, footing,uphill
from random import Random
W=gg.W; BLACK=gg.BLACK; CREAM=gg.CREAM; GLASS=sc.GLASS
NAVY=t.M('153752'); HARBOR=t.M('154873'); BLUE=t.M('29557B')
SKY=t.M('ABCDD4'); CORAL=t.M('DB8295','render'); GRAY=t.M('535A61')
GOLD=t.M('C79555','metal'); GREIGE=t.M('AFA38C'); GRANITE=t.M('514E4B','stone')
# num, top of shopfront, parapet AOD, wall, first sill rel. cornice,
# first opening height, upper opening height, window width and margin.
DATA={
186312046:(73,4.082,51.257,'CDB78D',.727,2.63,1.732,1.158,.32),
190054081:(74,4.642,50.263,'D9BE98',.112,2.709,1.683,1.257,.796),
186312018:(75,4.076,52.533,'C6B897',.812,2.751,1.721,1.246,.363),
186312034:(76,4.317,52.357,'F1F1E9',1.012,2.539,1.813,1.208,.621),
186312036:(77,4.551,53.615,'EBE7DE',.483,2.478,1.826,1.249,.487),
186312021:(79,4.578,54.116,'F3F0E6',.505,2.574,1.827,1.264,.447)}
PROFILE={
75:([(.174,52.147),(3.451,54.537),(5.971,53.083),(7.79,54.429),(10.674,51.398)],'655C59',3),
77:([(.174,53.431),(3.197,55.523),(5.387,53.984),(7.851,55.316),(10.454,53.154)],'A55B44',0),
79:([(.174,53.731),(3.419,55.989),(5.497,54.591),(7.724,56.001),(10.116,53.861)],'744D45',3)}
def rail(x,b,span,bow=.314,ht=.648,ornate=True,col=t.IRON):
    # Shallow cast-iron balconies, parabolic bow with paired diagonals.
    def p(q,h):
        return (x+span*q,-.201-bow*(1-3.41*q*q),b+h)
    n=10
    for h in [.062,ht-.087,ht]:
        for j in range(n):
            beam(p(j/n-.5,h),p((j+1)/n-.5,h),.019 if h==ht else .012,col,6)
        for s in (-.5,.5):
            beam(p(s,h),(x+span*s,-.093,b+h),.014,col,6)
    for j in range(n+1):
        v=j/n-.5
        beam(p(v,.042),p(v,ht),.016 if j%2==0 else .011,col,6)
        if j%2==0:
            sphere(*p(v,ht+.033),.029,.029,.035,col,7,4)
        if j%2==0 and ornate and j<n:
            beam(p(v,.087),p(v+.195,ht-.106),.011,col,5)
            beam(p(v+.195,.087),p(v,ht-.106),.011,col,5)
            a,u,z=p(v+.0975,ht*.482)
            for l in range(10):
                f=lambda j:(a+.078*cos(j*pi/5),u-.029,z+.091*sin(j*pi/5))
                beam(f(l),f(l+1),.009,col,6)
    for s in [-.41,.41]:
        beam((x+span*s,-.132,b-.107),p(s,.024),.027,col,6)
def stonehead(x,z,ww,m,keys=True):
    w=ww/5
    for j in range(-2,3):
        h=.313 if j==0 and keys else .234
        bottom=z+.004-abs(j)*.009
        a,b=(j-.489)*w,(j+.489)*w
        t.vpoly([(x+a,bottom),(x+b,bottom),(x+1.28*b,bottom+h),(x+1.28*a,bottom+h)],
             -.198 if j==0 else -.175,-.09,m)
def plate(x,h,txt,w=1.864,y=-.256):
    box(x,y,h,w,.062,.312,BLACK)
    box(x,y-.038,h,w-.038,.035,.277,W)
    label(txt,x,y-.061,h,.164,BLACK,font='Narrow',max_width=w-.098)
def steps(x,top,width,y=-.259,max_rise=.167,m=t.KERB):
    low=footing.here(x,y-.202)
    n=max(1,ceil((top-low)/max_rise))
    for k in range(2):
        low=footing.here(x,y-.211-.265*(n-1))
        n=max(1,min(6,ceil((top-low)/max_rise)))
    if low>top+.006:return
    for j in range(n):
        h=top-j*(top-low)/n
        box(x,y-j*.265,h-.186,width,.436,.372,m)
        box(x,y-.214-j*.265,h-.027,width+.022,.071,.047,t.SILL)
def semicircle(x,z,y,w,rad,metal=GOLD):
    t.vpoly([(x+w*cos(i*pi/20),z+rad*sin(i*pi/20)) for i in range(21)],y+.013,y+.069,t.GLAZES[2])
    for j in range(9):
        a=j*pi/8;beam((x,y,z),(x+w*cos(a),y,z+rad*sin(a)),.011,metal,6)
    for j in range(16):
        at=lambda q:(x+.297*w*cos(q*pi/16),y-.015,z+.29*rad*sin(q*pi/16))
        beam(at(j),at(j+1),.012,metal,7)
    beam((x-w,y,z),(x+w,y,z),.035,metal,8)
def portal(x,base,h,r,blue):
    m=t.M('E4E2D6','trim') if blue else t.M('67634D','trim')
    pc=t.M('22477F') if blue else BLACK
    w=1.161
    spring=base+2.137;ledge=spring+.739
    # Deep side jambs and individual flutes, abacus, frieze, pediment.
    sc.panel_door(x,-.225,base,w,2.119,pc)
    for s in (-1,1):
        u=x+s*.849
        box(u,-.257,(ledge+base)*.5,.297,.202,ledge-base,m)
        if blue:
            box(u,-.394,(base+spring)*.5,.279,.194,spring-base,m)
            for j in range(-2,3):cyl(u+.049*j,-.498,base+1.117,.017,1.681,m,7)
        else:cyl(u,-.466,base+1.098,.156,1.795,m,14,.127)
        for dh,w0,sz,c in [(.102,.411,.218,m),(.241,.382,.059,t.SILL),(.311,.339,.083,m),
                         (1.983,.313,.085,m),(2.073,.378,.076,t.SILL),(2.142,.434,.093,m)]:
            box(u,-.413,base+dh,w0,.447,sz,c)
        box(u,-.43,spring+.353,.299,.302,.676,m)
        box(x+s*.612,-.281,base+1.034,.068,.146,2.107,m)
    semicircle(x,spring,-.354,.62,.563,GOLD if blue else t.SILL)
    t.arch(x,-.487,spring,.564,.621,.115,m,13,.27,True)
    for s in (-1,1):
        t.vpoly([(x+s*.246,spring+.67),(x+s*.69,spring+.062),(x+s*.837,spring+.065),(x+s*.864,spring+.671)],-.314,-.154,m)
    for dh,width,d,th,c in [(-.021,2.101,.57,.172,m),(.092,2.19,.623,.047,t.SOOT),(.163,2.338,.633,.101,m)]:
        box(x,-.338,ledge+dh,width,d,th,c)
    t.vpoly([(x-1.073,ledge+.185),(x+1.073,ledge+.185),(x,ledge+.631)],-.479,-.103,m)
    for s in (-1,1):
        for rise,rad,mat in [(.179,.057,m),(.246,.035,t.SILL),(.289,.018,t.LEAD)]:
            beam((x-1.179*s,-.611,ledge+rise),(x,-.611,ledge+rise+.471),rad,mat,6)
    steps(x,base,1.863,-.407,.167)
    label('76' if blue else '74',x,-.252,base+1.746,.129,GOLD,font='Roman')
def rain_marks(x,b,h,r,length=.452):
    # Texture-space edge fade of sootfall means no rectangular decal edge.
    color=t.M('493D32','sootfall')
    for k in range(11):
        a=x+(k-5)*.046+r.uniform(-.006,.006);l=r.uniform(.125,length)
        w=r.uniform(.006,.018)
        # Do not stack coplanar transparent triangles into a dark wedge.
        y=-.162-k*.00008
        face([(a-w,y,h),(a+.007,y,max(b,h-l)),(a+w,y,h)],color)
def face_row(num,w,b,e,r,m,dim,side=False):
    import park_sash
    if not side and num!=75:m=park_sash.front_wall(num,m,e)
    if num==75 and not side:m=t.M('C2B18E','stone.parade')
    first,wh,uh,ww,margin=dim
    n=(7 if num==73 else 5) if side else 3
    c=t.M('965240','brick') if num==74 and side else t.M('E9E9DF','brick') if num==76 and side else m
    x0s=[margin+(j+.5)*(w-2*margin)/n for j in range(n)]
    s1=b+first;top=e-(1.212 if num in (73,75,76) else 1.184);s2=top-uh
    for tier,(low,high,sill,head) in enumerate([(b,(s1+wh+s2)*.5,s1,s1+wh),((s1+wh+s2)*.5,e,s2,top)]):
        blind=({3,4} if num==74 else ({0,1,4} if tier else {0,1,3,4}) if num==76 else set()) if side else set()
        pane=1 if num in (77,79) and (not tier or num==79) else 3
        gg.reveal(w,low,high,[(x,ww,sill,head) for x in x0s],c)
        for j,x in enumerate(x0s):
            if j not in blind:
                small=side and num==76 and not tier
                t.sash(x,sill,ww,head-sill,r,W,rows=1 if small else pane,
                       lower_lights=2 if tier or small or pane==1 else 3)
                if small:box(x,-.059,(head+sill)*.5,.058,.051,head-sill,W)
            else:
                box(x,-.016,(sill+head)*.5,ww,.128,head-sill,c)
            if side:
                box(x,-.172,sill-.058,ww+.116,.224,.115,t.SILL)
                box(x,-.179,sill-.01,ww+.168,.211,.052,CREAM if num<76 else W)
            if (side and num in (74,76)) or num==81:stonehead(x,head,ww,t.TRIM if num==74 else W if num==76 else c)
            if not tier and j not in blind:
                if num in (73,75,79) and not side or side and (num==74 or num==73 and j==6):
                    rail(x,sill-.069,ww+.157,.233 if num==73 else .293,.673,num in (73,75))
                if num in (73,75) and not side:
                    # A continuous swept sill follows the bow of the rail.
                    span=ww+.157;bow=.233 if num==73 else .293
                    arc=[]
                    for k in range(21):
                        q=k/20-.5
                        y=-.223-bow*(1-3.41*q*q)
                        arc.append((x+q*span,y))
                    prism(arc+[(x+.5*span,-.12),(x-.5*span,-.12)],sill-.132,sill-.038,t.SILL)
                    lip=[(u,v-.008) for u,v in arc]+[(u,v+.026) for u,v in reversed(arc)]
                    prism(lip,sill-.073,sill-.039,t.M('C9B692','trim'))
                    for q in (-.4,0.,.4):
                        y=-.201-bow*(1-3.41*q*q)
                        u=x+q*span
                        box(u,y,sill-.034,.079,.094,.054,t.IRON)
                        beam((u,-.134,sill-.283),(u,y+.022,sill-.104),.023,t.IRON,7)
                    beam((x,-.156,head-.243),(x,-.221,head-.243),.142,t.IRON,14)
                    beam((x,-.225,head-.243),(x,-.237,head-.243),.113,W,14)
            if num in (75,85) and tier:rain_marks(x-.376,b,e-.348,r,1.445)
        if (num in (76,81) and not side and not tier) or (num==74 and not tier and not side):
            box(w*.5,-.151,sill-.146,w,.251,.123,t.TRIM if num!=76 else W)
        if num==77 and not side:
            for j in range(11):
                z=low+.134+j*.336
                if z>=high:continue
                if sill<z<head:
                    us=[0]+[k for x in x0s for k in (x-.5*ww,x+.5*ww)]+[w]
                    for a,l in zip(us[::2],us[1::2]):box((a+l)*.5,-.157,z,l-a,.009,.011,t.M('A99F91'))
                else:box(w*.5,-.157,z,w,.009,.011,t.M('A99F91'))
    ms.railcap(w,e,t.TRIM if num==74 and side else c)
    if num in (73,75):
        rng=Random(127*num+int(side))
        for k in range(round(w*1.538)):
            rain_marks((k+.5)*w/round(w*1.538),b,e-.422,rng,rng.uniform(.634,1.985))
        if num==75:
            box(w*.5,-.209,e-.577,w,.182,.124,t.M('5B5247','trim'))
            for j in range(2):
                x=.287 if not j else w-.261
                last=(x,-.173,e-.637)
                for k in range(29):
                    p=(x+rng.uniform(-.022,.022),-.173,last[2]-rng.uniform(.075,.275))
                    beam(last,p,.0063,t.SOOT,4)
                    last=p
    box(w*.5,-.11,b+.039,w,.262,.137,CREAM if num<=75 else W)
    if not side:
        xx=w-.134 if num in (74,75,77,79,83) else .137
        t.pipe(xx,e-.304,r,-.221)
        sc.wire([(.231,-.236,b+.313),(.436*w,-.218,b+.232),(w-.142,-.225,b+.325)],.112,0,.009)
    return x0s

def tea_leaves(x,y,z,size,c0,c1):
    for k in range(3):
        ang=(k-1)*.956
        with frame(x,y-.008*k,z,0,ang):
            # Separate veins behind the curled tips of a small painted sprig.
            a,b=.191*size,.321*size
            t.vpoly([(0,0),(-a*.5,b*.384),(-a*.6,b*.741),(-a*.311,b),(a*.331,b*.713),(a*.538,b*.31)],-.021,-.014,c0)
            beam((0,-.027,.017),(-a*.197,-.027,b*.776),.009*size,c1,5)
def cup_motif(x,y,z,size,c):
    profile=[(-.34,.121),(.34,.121),(.31,-.037),(.201,-.138),(-.21,-.138),(-.316,-.037)]
    t.vpoly([(x+a*size,z+b*size) for a,b in profile],y-.026,y,c)
    for i in range(13):
        at=lambda k:(x+(.338+.144*cos(.621+k*.324-2.577))*size,y-.016,z+.123*size*sin(.621+k*.324-2.577))
        beam(at(i),at(i+1),.022*size,c,6)
    box(x,y-.021,z-.188*size,.674*size,.019,.026*size,c)
def plume(x,y,z,sz=1):
    # Concentric arcs and spray on the painted fascia. No photo projection.
    for k,(dx,dz,r0) in enumerate([(-.406,-.045,.143),(-.252,.062,.176),(-.055,-.015,.197),(.101,.089,.237),(.333,.004,.18),(.463,.103,.069)]):
        yp=y-.004*k
        for off,rad,col in [(0,1.07,NAVY),(-.003,.963,W)]:
            sphere(x+dx*sz,yp+off,z+dz*sz,r0*sz*rad,.011,r0*sz*rad,col,14,6)
        for j in range(7):
            at=lambda u:(x+sz*(dx+r0*.683*cos(-.67+u*.274)),yp-.017,z+sz*(dz+r0*.683*sin(-.67+u*.274)))
            beam(at(j),at(j+1),.011,NAVY,5)
def teabar(x,w,y=-.435,z=3.593):
    box(x,y,z,w,.042,.702,W)
    for side in (-1,1):
        for j in range(16):
            u=j/16
            at=lambda q:(x+side*w*(.224+.273*q),y-.028,z-.332+.145*q+.082*sin(8.49*q))
            beam(at(u),at(u+.0625),.016,NAVY,6)
        plume(x+side*w*.481,y-.039,z+.017,1.189)
    label('BIRD & BLEND',x-.113,y-.049,z+.052,.412,t.M('193583'),font='Narrow',max_width=w*.586)
    label('TEA CO.',x-.687,y-.05,z-.184,.147,HARBOR,font='Sans')
    tea_leaves(x+w*.264,y-.038,z-.052,.631,BLUE,W)
def side73(w,b,e,r,m,dim):
    face_row(73,w,b,e,r,m,dim,True)
    # September 2025: two glazed ranks with their own stock, a narrow blue
    # door and a separate recessed public entrance to the next shop at the rear.
    dark=t.M('102E67')
    c=t.M('263744')
    h=3.212
    d=3.263
    box(w*.5,-.072,b-.426,w,.273,.86,dark)
    box(w*.5,-.121,b-.055,w,.26,.134,W)
    # The public floor and ceiling turn the corner in tea_room, below.
    box(.121,1.266,1.695,.264,2.931,4.049,c)
    box(d-.164,1.291,1.763,.328,2.972,3.836,c)
    box(d*.5,2.299,1.901,d,.229,3.188,c)
    box(d*.5,-.233,3.666,d,.121,.832,c)
    label('Boston Tea Party',d*.472,-.307,3.71,.285,W,font='Roman',max_width=d-.469)
    label('SPECIALITY COFFEE',d*.489,-.303,3.442,.096,SKY,font='Sans')
    box(d*.5,1.081,3.229,d,2.738,.27,c)
    with frame(d*.5,1.42,1.433):ms.opening(-1.292,1.31,1.733,BLUE,2,[1],.142,1.477,.039)
    box(d*.5,1.551,.864,d,1.606,1.152,t.KERB)
    for j in range(3):box(d*.502,.731-.298*j,1.233-.141*j,d-.509,.362,.416,GRANITE)
    shoplight(d*.5,.253,2.997,1.527,65)
    box(3.541,-.091,1.705,.674,.317,4.129,dark)
    box(4.419,-.055,1.583,1.126,.287,3.736,dark)
    sc.panel_door(4.411,-.206,.839,.936,2.223,t.M('214987'))
    sc.trim(4.421,-.222,2.049,1.036,2.398,W,.085)
    steps(4.414,.876,1.153,-.214)
    for x0,x1,sill in [(4.978,9.488,1.146),(10.138,w-.494,.675)]:
        dx=(x1-x0)/3
        box((x0+x1)*.5,-.132,.5*(sill-.572),x1-x0,.221,sill+.573,dark)
        for j in range(3):
            x=x0+dx*(j+.5)
            t.panel(x,-.184,(h+sill)*.5,dx-.016,h-sill,GLASS)
            sc.trim(x,-.198,(h+sill)*.5,dx+.017,h-sill+.033,W,.077)
            if x0>9:
                for row in range(4):
                    z=sill+.064+row*.386
                    box(x,.316,z,dx,.351,.055,t.WOOD)
                    for k in range(7):
                        u=x+dx*(k-3)/7.41
                        shade=r.choice([BLUE,t.M('8AA669'),ct.OCHRE,t.M('C56671'),t.M('4E7588')])
                        box(u,.24,z+.139,.17,.154,.231,shade,r.uniform(-.167,.164))
                        t.panel(u,.139,z+.133,.101,.079,W)
                    box(x,.111,z-.014,dx,.038,.024,t.FIRE)
                if j==1:label('M A T C H A',x,.067,sill+.604,.231,t.M('71A060'),font='Narrow')
            else:
                box(x,1.049,1.262,dx,.759,.826,t.WOOD)
                shops.shelf(r,x,1.081,1.69,dx,52)
            ch.lamp(x,.853,h,.286)
        box((x0+x1)*.5,-.249,sill-.037,x1-x0+.133,.263,.066,W)
        shoplight((x0+x1)*.5,.801,h-.121,x1-x0-.156,95)
        # Small alternating painted arches and cups on real stallrisers.
        for k in range(7):
            x=x0+(.5+k)*(x1-x0)/7
            if footing.here(x,-.317)>sill-.391:continue
            for j in range(8):
                at=lambda q:(x+.325*cos(pi*q/8),-.268,sill-.519+.397*sin(pi*q/8))
                beam(at(j),at(j+1),.009,W,6)
            cup_motif(x,-.258,sill-.317,.433,W)
    for x,l in [(9.812,.644),(w-.247,.516)]:
        box(x,-.116,1.729,l,.319,4.645,dark)
        for k in range(4):
            cup_motif(x,-.295,.846+.511*k,.499,SKY)
            tea_leaves(x,-.298,1.004+.511*k,.432,W,NAVY)
    for x in [4.284,5.044,6.03,7.127,8.228,9.167,14.21,15.094]:
        plume(x,-.223,3.581+.083*sin(x*3.84),1.053)
    teabar(11.744,3.939,-.232,3.629)
    plate(w-3.159,b+.416,'CHARLOTTE STREET',1.676)
    t.pipe(2.877,e-.312,r,-.355)
    rail(1.407,b+.674,1.327,.251,.549,False)
    beam((w-.13,-.133,4.145),(w-.13,-1.139,4.145),.026,t.IRON)
    for arm in (-.393,-.922):beam((w-.13,arm,4.145),(w-.141,arm,4.012),.021,t.IRON)
    # Double-sided projecting blade, clear of the rail above.
    with frame(w-.151,-.681,3.648,pi/2):
        box(0,0,0,.868,.115,.764,NAVY)
        for s in (0,pi):
            with frame(0,0,0,s):
                box(0,-.064,0,.762,.038,.639,W)
                for j,txt in enumerate(('BIRD','& BLEND','TEA CO.')):
                    label(txt,0,-.093,.166-.18*j,.149,NAVY,font='Sans',max_width=.683)
def tea_room(L,w,b,r):
    # A single open L-shaped room instead of two independent display boxes.
    # Depth on Charlotte Street is measured from the sloping side, not the
    # Park Street party line. Low and high floors finish behind the mullion.
    d=L[-2][1]
    n=5.933
    prism([(3.521,3.181),(w,3.181),L[2],L[3],(2.961,d),(2.961,12.411),(3.521,12.411)],-.177,b,t.M('CBBA9D','render'))
    box(w-.089,1.659,1.653,.18,3.442,3.46,t.M('B29A74','brick'))
    prism([(-.058,.017),(w,.017),(w,3.24),(3.601,3.24),(3.601,n),(-.06,n)],-.143,.282,t.M('896D50'))
    prism([(-.067,n),(3.608,n),(3.608,12.514),(-.079,12.514)],-.148,.774,t.M('74533A'))
    for j in range(3):box(1.992,n-.144-.271*j,.629-.164*j,2.783,.316,.281,t.WOOD)
    prism([(-.081,-.109),(w,-.109),(w,3.225),(3.661,3.225),(3.661,d),(-.091,d)],3.205,b,t.IVORY)
    box(1.631,12.373,1.712,3.652,.113,3.253,t.M('BAA789','render'))
    for j in range(5):
        x=.977+j*1.113
        cyl(x,1.046,3.192,.081,.023,t.IRON)
        cyl(x,1.046,3.175,.058,.017,t.FIRE)
    shoplight(w*.62,1.467,3.053,w*.623,107,(1,.851,.684),1.317)
    with frame(3.487,3.512,.777,pi/2):
        # Shelves face the side windows.
        with frame(7.873,0,0,pi):
            for j in range(3):
                z=.596+.403*j
                shops.shelf(r,3.194,.252,z,5.633,52)
            label('BLENDING   ROOM',3.163,.015,1.983,.254,NAVY,font='Roman')
    for j in range(3):ch.lamp(2.065,7.017+1.618*j,3.206,.448)
    shoplight(1.94,8.923,3.084,1.359,87,(1,.824,.668),3.559)
def shop73(w,b,r):
    h=sc.casing(w,b,W,NAVY,.816)
    teabar(w*.5,3.673,-.452,b-.418)
    for x in (.788,w-.788):
        cup_motif(x,-.447,b-.383,.641,SKY)
        ct.spot(x,b-.036)
    door=w*.5
    box(.318,-.171,1.571,.611,.262,3.696,NAVY)
    for l,u in ((.598,door-.739),(door+.739,w-.241)):
        ms.opening(l,u,h,W,2,(),.591,h-.337,.253)
        for j in range(3):
            a=l+(u-l)*(j+.5)/3
            sc.trim(a,-.262,.385,(u-l)*.307,.342,BLUE)
            tea_leaves(a,-.287,.303,.52,HARBOR,SKY)
        for z in (.967,1.362,1.747):
            box((l+u)*.5,.526,z,u-l-.28,.47,.056,t.WOOD)
            for k in range(6):
                u0=l+(u-l)*(.141+.142*k)
                m=r.choice([SKY,HARBOR,t.M('BF6D64'),t.M('DEA95B'),NAVY,t.M('638F68')])
                cyl(u0,.422,z+.147,.083,.241,m,10)
                cyl(u0,.422,z+.268,.089,.026,GOLD,10)
                t.panel(u0,.337,z+.138,.089,.064,W)
        ch.lamp((l+u)*.5,1.22,h,.626)
    with frame(0,.349,.238):ms.opening(door-.717,door+.717,h-.238,NAVY,1,[0],0,h-.889,.037)
    for x in [door-.732,door+.732]:box(x,-.014,1.68,.153,.582,h+.167,W)
    for i in [0,1]:
        box(door,.153,.182+.051*i,1.334,.722,.162,t.KERB)
    steps(door,.281,1.516)
    for x in (3.741,5.977):
        box(x,2.725,1.309,.099,.502,2.074,t.WOOD)
    for j in range(3):
        z=1.211+j*.426
        box(4.859,2.644,z,2.277,.52,.061,t.WOOD)
        for i in range(8):
            x=3.898+i*.271
            cyl(x,2.557,z+.165,.106,.278,r.choice(t.STOCK),11)
            cyl(x,2.557,z+.309,.107,.025,BLACK,11)
    sc.board(w-.876,-1.023,footing.here(w-.876,-1.023),-.34,'TEA')
def chinese(x,y,z,size,c):
    # Bespoke linear forms for the three principal characters 多多面.
    parts=[[(.39,.964),(.234,.832),(.089,.771)],[(.326,.875),(.798,.884),(.682,.753),(.393,.628),(.069,.551)],
           [(.217,.755),(.353,.697)],[(.624,.608),(.402,.456),(.219,.388)],[(.506,.524),(.897,.539),(.713,.287),(.393,.132),(.113,.071)],[(.317,.364),(.507,.251)]]
    end=[[(.051,.899),(.949,.899)],[(.488,.896),(.392,.697)],[(.119,.055),(.119,.706),(.878,.706),(.878,.055)],[(.124,.104),(.87,.104)],
         [(.353,.697),(.353,.104)],[(.649,.697),(.649,.104)],[(.363,.512),(.648,.512)],[(.363,.314),(.648,.314)]]
    for k,paths in enumerate([parts,parts,end]):
        at=lambda u:(x+size*(u[0]-.5+(k-1)*1.167),y,z+size*(u[1]-.5))
        for path in paths:
            for a,l in zip(path,path[1:]):beam(at(a),at(l),.037*size,c,8)
            for u in path:sphere(*at(u),.038*size,.033*size,.039*size,c,6,4)
def shop74(w,b,r):
    tau=t.M('918472')
    pink=t.M('DC9FA6','render')
    ceramic=t.M('E0B9B4')
    h=sc.casing(w,b,pink,pink,.843)
    # September 2025 road survey. Nine folding lights over a single masonry
    # plinth, no front door. The high centre doorway is on the Avenue.
    for dx,dz,col in [(.031,-.026,t.M('503F34')),(-.011,.013,t.IVORY)]:
        chinese(w*.277+dx,-.461+dx,b-.398+dz,.632,col)
    label('T O R O   C H I N E S E',.489*w,-.457,b-.547,.167,t.WHITE,font='Sans')
    for xx in (.396,w-.396):
        box(xx,-.181,1.837,.778,.412,4.913,pink)
        box(xx,-.307,-.017,.772,.187,1.114,t.M('C8878C','render'))
    start=.768;dx=(w-start*2)/3
    box(w*.5,-.199,-.023,w,.326,1.52,pink)
    box(w*.5,-.343,.744,w-1.048,.259,.09,tau)
    for j in range(3):
        l=start+j*dx;u=l+dx;ctr=(l+u)*.5
        ms.opening(l,u,h,tau,3,[],0,3.272,1.232)
        for k in range(3):
            x=l+(k+.5)*dx/3
            # Sunscreen strip low on the glass plus panelled spandrels.
            t.panel(x,-.136,1.703,dx/3-.09,.755,t.M('354B60' if (j+k)%2 else '43565A','window'))
            if k==1:box(x+.193,-.173,1.713,.102,.027,.723,t.M('BF693B'))
            box(x,-.241,2.212,.083,.127,2.115,tau)
            box(x,-.224,3.542,.067,.078,.458,tau)
        box(ctr,-.16,.979,dx,.291,.581,tau)
        for sign in [-1,1]:
            x=ctr+sign*dx*.244
            box(x,-.315,.973,dx*.44,.086,.349,ceramic)
            sc.trim(x,-.36,.978,dx*.453,.364,tau,.041)
            sc.trim(x,-.38,.494,.259,.228,t.M('CE8E94'),.022)
            for k in range(4):
                box(x+.033*cos(k*pi/2),-.389,.491+.034*sin(k*pi/2),.054,.018,.054,t.M('C38785'))
        for z in (1.241,3.238,h-.072):box(ctr,-.237,z,dx,.174,.124,tau)
        ch.lamp(ctr,1.115,h-.119,.812)
        box(ctr,1.068,1.336,1.623,.714,.072,t.WOOD)
        for k in (-1,1):
            ch.bowl(ctr+k*.495,.894,1.378,.113,t.IVORY)
            cyl(ctr+k*.316,1.17,1.485,.063,.196,t.IVORY,10)
            box(ctr+.621*k,1.036,.969,.064,.424,.737,t.IRON)
    for j in range(4):
        x=start+dx*j
        box(x,-.244,2.295,.119,.26,3.111,pink)
        box(x,-.389,2.297,.044,.141,3.119,pink)
        for z in (1.218,3.688):box(x,-.304,z,.181,.284,.123,ceramic)
    for z,dep,th,col in ((h+.073,.821,.094,t.SILL),(h-.063,.696,.079,tau),(h-.131,.592,.059,pink),(b-.044,.536,.045,t.SOOT)):
        box(w*.5,-dep*.498,z,w-.116,dep,th,col)
    ct.studs(w*.5,-.602,h-.094,w-.683,64,r,t.M('996D68'))
    box(w*.5,1.168,.328,w-.119,2.455,.595,t.M('514839'))
    shoplight(w*.541,1.331,h-.262,4.471,53,(1,.847,.667))
    for j in range(4):
        x=1.319+1.981*j
        box(x,2.253,1.911,1.928,.139,2.63,t.M('6B5043','brick'))
        box(x,2.053,2.074,1.612,.119,1.878,t.M('584635'))
        for k in range(6):
            box(x-.734+.295*k,1.937,2.061,.051,.075,1.914,t.WOOD)
    for x in (w-.462,w-.235):
        box(x,-.238,b+.293,.168,.255,.301,t.LEAD)
        sc.wire([(x,-.421,b+.202),(x+.076,-.446,b-.072),(w+.041,-.446,b-.116)],.07)
def side74(w,b,e,r,m,dim):
    xs=face_row(74,w,b,e,r,m,dim,True)
    box(w*.5,-.087,(b-.451)*.5,w,.218,b+.467,t.M('D0919A','render'))
    lip=t.M('925A5C','trim')
    box(w*.5,-.211,b-.092,w,.22,.128,t.M('50413C','trim'))
    for k,x in enumerate(xs):
        if k==2:
            # The high doorstep comes under a lower, compact fanlight.
            # Apply the same vertical scaling to all the stone orders,
            # leaving the tread positions in world space.
            import kit
            with frame(x,0,1.451):
                kit._stack[-1]=kit._stack[-1] @ Matrix.Diagonal((1.,1.,.854,1.))
                portal(0,0,b,r,False)
            continue
        bot=max(1.712,footing.here(x,-.35)+.515)
        ww=1.088;top=4.059
        with frame(0,-.203,0):
            t.sash(x,bot,ww,top-bot,r,t.M('47403B'),rows=3)
            for j in [0,1]:
                ct.thumbprint(x-.266+.444*j,-.171,bot+.709,.312,.531,r)
            if k in (1,3):
                shops.menu(x+(.921 if k==3 else -.921),-.13,bot+.762,'KARAOKE' if k==3 else 'TORO',.611,.941)
        box(x,-.293,bot-.093,ww+.165,.248,.169,lip)
    t.pipe(4.66,e-.349,r,-.304)
    beam((.432,-.316,1.735),(4.683,-.316,1.735),.041,t.LEAD,7)
    for x in (2.469,9.974):
        box(x,-.283,b-.352,.348,.156,.383,BLACK)
        for k in range(6):box(x,-.384,b-.24-.048*k,.331,.048,.024,t.LEAD)
    sc.wire([(.23,-.242,3.852),(3.73,-.24,3.903),(4.83,-.271,3.802)],.142)
    box(.442,-.277,3.373,.662,.316,.89,GRAY)
    label('KTV',.44,-.448,3.409,.237,W,font='Sans')
    plate(w-1.292,b+.294,'PARK STREET AVENUE',1.875)
    for j in range(4):box(.307+j*.079,-.318,2.496,.044,.044,1.914,t.LEAD)

def timber_bench(x,y,z,w,r):
    z=footing.here(x,y)
    for s in (-1,1):
        for c in (-1,1):
            a=x+s*(w*.5-.158);v=y+.169*c
            bottom=footing.here(a,v)-.015
            box(a,v,.5*(bottom+z+.431),.078,.087,z+.431-bottom,t.IRON)
        box(x+s*(w*.5-.159),y,z+.409,.097,.514,.052,t.IRON)
    for j in range(5):box(x,y+(j-2)*.096,z+.458,w,.089,.053,t.WOOD)
def swan(x,z,finish=t.IRON):
    # A cast bracket lands back on the wall, not on the edge of the board.
    box(x,-.241,z,.107,.231,.158,finish)
    prev=(x,-.306,z)
    for i in range(13):
        q=i/12
        p=(x,-.327-.538*q,z+.155*sin(pi*q)-.101*q)
        beam(prev,p,.015,finish,8)
        prev=p
    cyl(x,-.865,z-.167,.129,.111,finish,14,.042)
    cyl(x,-.865,z-.217,.147,.027,finish,14)
    cyl(x,-.865,z-.233,.118,.011,t.IVORY,14)
    sphere(x,-.865,z-.244,.028,.028,.031,t.FIRE,8,4)

def shop75(w,b,r):
    m=t.M('192B3B')
    h=sc.casing(w,b,m,m,1.029)
    for j in range(5):box(w*.5,-.426,b-.153-.182*j,w-.037,.017,.013,t.M('0E1820'))
    label('Boston',w*.187,-.467,b-.526,.572,W,font='Roman',max_width=1.779)
    label('Tea Party',w*.502,-.466,b-.532,.548,t.M('4C8DBB'),font='Roman',max_width=2.46)
    tea_leaves(w*.269,-.462,b-.368,.725,BLUE,SKY)
    for j in range(4):swan(.651+j*(w-1.303)/3,b+.219)
    for k in range(3):
        a=w*(k+.5)/3
        sc.wire([(a,-.176,b+.347),(a+.086,-.223,b+.281),(a-.153,-.220,b+.111)],.057,0,.009)
    with frame(.311,-.762,b+.677,pi/2):
        box(0,0,0,.942,.107,.864,m)
        beam((-.513,0,.462),(.688,0,.462),.026,t.IRON,7)
        for turn in [0,pi]:
            with frame(0,0,0,turn):
                sc.trim(0,-.062,0,.846,.751,SKY,.025)
                label('BTP',0,-.105,.032,.351,W,font='Roman')
    ms.opening(.178,w-1.683,h,m,3,(),1.325,2.678,.217)
    with frame(0,.611,.233):ms.opening(w-1.63,w-.228,h-.235,m,1,[0],0,2.269,.014)
    for x in (w-1.67,w-.223):box(x,.096,1.417,.153,.861,h+.318,m)
    steps(w-.918,.277,1.465)
    box(w-.926,.071,.185,1.392,1.093,.183,t.KERB)
    ink=t.M('0E223D')
    box(w*.388,-.227,.562,w*.719,.129,1.619,ink)
    # A large horizontal fork, solid enamel letters and the sandwich posters.
    t.vpoly([(.213,.918),(1.504,.852),(1.853,.701),(2.063,.702),(2.063,1.214),
             (1.853,1.214),(1.504,1.038),(.213,1.027)],-.309,-.286,W)
    for j in range(4):box(2.216,-.311,.731+.149*j,.426,.033,.071,W)
    label('BREAKFAST',3.677,-.315,1.066,.435,W,font='Narrow',max_width=2.36)
    label('LUNCH, COFFEE & CAKE',3.632,-.315,.732,.213,W,font='Narrow',max_width=2.329)
    ch.interior(ch.BEAN,w,h,r,t.WOOD)
    for i,(word,txt,shade) in enumerate([('LOCALLY','SOURCED','112A48'),('FRESH','COFFEE','8D3D52'),('CARE FOR','THE EARTH','173F58'),('REFILL','REUSE','BE9838')]):
        x=.839+i*1.091
        with frame(x,-.113,1.867,0,(-1)**i*.083):
            t.panel(0,0,0,.731,.832,t.M(shade))
            t.vpoly([(-.365,-.262),(.365,.312),(.365,.118),(-.364,-.397)],-.004,-.001,t.M('429892' if i%2 else '345878'))
            for j,txt0 in enumerate((word,txt)):
                label(txt0,0,-.017,.126-.216*j,.193 if j else .153,W,font='Sans',max_width=.644)
            box(0,-.011,-.311,.534,.019,.009,t.IVORY)
    timber_bench(2.671,-.691,.0,4.648,r)
    for j in range(2):
        x=1.354+j*2.412
        box(x,.605,.814,1.432,.579,.086,t.WOOD)
        for k in [-1,1]:ch.bowl(x+k*.377,.57,.86,.122,W)
def shop76(w,b,r):
    panel=t.M('43494C')
    h=sc.casing(w,b,GRAY,panel,.911)
    label('Coffee Under Pressure',w*.5,-.445,b-.371,.254,W,font='Light')
    label('Speciality coffee & tea',w*.5,-.444,b-.597,.167,CREAM,font='Light')
    door=2.452
    ms.opening(.226,door-.666,h,GRAY,1,(),.381,2.57,.139)
    with frame(0,.114,.149):
        ms.opening(door-.64,door+.64,h-.149,GRAY,1,[0],0,2.317,.02)
    steps(door,.176,1.432)
    ms.opening(door+.692,w-.159,h,GRAY,4,(),.356,2.569,.11)
    for l,u in ((.211,door-.618),(door+.638,w-.16)):
        box((l+u)*.5,-.187,1.011,u-l,.094,.113,BLACK)
    label('Speciality coffee & tea',w*.708,-.195,1.778,.162,W,font='Roman')
    # One interior around the corner, no opaque stock side wall behind glass.
    box(w*.5,2.566,.061,w,5.374,.188,t.M('977554'))
    box(w*.5,2.566,h,w,5.424,.152,W)
    box(w-1.175,4.789,h*.5,2.251,.141,h,t.M('80644E','brick'))
    box(.071,1.387,h*.5,.146,3.002,h,t.M('8A6B50','brick'))
    box(w*.323,1.774,.623,w*.527,.727,1.094,t.M('98603E'))
    box(w*.323,1.774,1.158,w*.531,.811,.111,t.IVORY)
    for j in range(3):shops.shelf(r,2.749,2.315,1.513+.406*j,4.629,52)
    for j in range(5):ch.lamp(.931+j*1.449,.834,h,.879)
    for j in range(3):ch.lamp(w-.808,1.826+j*1.276,h,1.035)
    shoplight(w*.41,.957,h-.144,4.654,114)
    shoplight(w-1.143,2.746,h-.192,1.611,82,depth=3.776)
    for x in (4.821,6.563):
        uphill.cafe_table(x,-.944,footing.here(x,-.944),CREAM)
        for s in [-1,1]:
            xp=x+.507*s
            uphill.seat(xp,-.963,footing.here(xp,-.963),-s*1.478,t.IRON)
    sc.board(3.436,-1.201,footing.here(3.436,-1.201),-.29,'COFFEE')
def side76(w,b,e,r,m,dim):
    xs=face_row(76,w,b,e,r,m,dim,True)
    l=5.343
    h=b-.911
    box(l*.5,-.141,b-.452,l,.557,.949,t.M('43494C'))
    box(l*.5,-.204,b-.044,l,.602,.093,GRAY)
    box(l*.5,-.237,h+.016,l,.542,.081,BLACK)
    label('COFFEE  •  TEA',l*.507,-.446,b-.403,.163,t.M('868786'),font='Light')
    ms.opening(.149,l-.158,h,GRAY,5,(),.372,2.572,.147)
    box(l*.5,-.206,1.011,l-.281,.119,.114,BLACK)
    box(l*.5,-.085,-.256,l,.351,.852,GRAY)
    for x in (.141,l-.121):box(x,-.221,1.404,.292,.373,4.117,GRAY)
    gg.stripe(l,w,-.933,b,.399,t.M('727A7E','render'))
    box(w*.5,-.139,b+.036,w,.246,.163,W)
    plate(3.118,b+1.346,'PARK STREET AVENUE',1.646,-.207)
    for j in range(43):
        x=.296+(l-.603)*j/42
        box(x,-.285,.742,.019,.031,.783,t.IRON)
    for z in (.361,1.123):box(l*.5,-.298,z,l-.537,.061,.043,t.IRON)
    mint=t.M('A5B892','metal')
    for x in [1.417,3.727]:
        for y,m1 in ((-.953,mint),(.681,t.WOOD)):
            low=footing.here(x,y) if y<0 else .157
            uphill.cafe_table(x,y,low,m1)
            for s in [-1,1]:
                xp=x+.527*s
                level=footing.here(xp,y) if y<0 else low
                uphill.seat(xp,y,level,-s*1.617,mint if y<0 else GRAY)
    portal(xs[2],.576,b,r,True)
    for s in (-1,1):
        a=xs[2]+s*.831
        box(a,-.531,.458,.357,.907,.962,W)
        box(a,-.527,.948,.392,.93,.071,t.TRIM)
    box(xs[2],-.911,.124,1.512,.995,.173,t.SILL)
    for j in range(12):
        p=lambda k:(xs[2]+.177*cos(k*pi/6),-.401,2.984+.093*sin(k*pi/6))
        beam(p(j),p(j+1),.009,t.FIRE,6)
    for i,x in enumerate(xs[3:]):
        with frame(0,-.176,0):
            t.sash(x,1.093,1.263,2.352,r,W,rows=3,lower_lights=3)
            stonehead(x,3.451,1.263,CREAM)
        for s in [-1,1]:
            box(x+s*.691,-.203,2.279,.129,.178,2.593,GRAY)
        box(x,-.217,.937,1.542,.279,.17,GRAY)
    box(6.265,-.232,2.733,.212,.223,.118,t.INK)
    sphere(6.265,-.311,2.817,.123,.102,.095,t.IVORY,12,5)
    sc.panel_door(w-.656,-.239,.653,.906,2.176,GRAY)
    steps(w-.656,.653,1.078,-.327)
    t.pipe(w-.216,e-.314,r,-.253)
    sc.wire([(w-.226,-.214,4.076),(w*.766,-.233,4.127),(w*.637,-.221,4.207)],.147,.014,.013)
    for i in range(4):
        x=9.557+1.234*i
        low=footing.here(x,-1.606)
        for s in (-1,1):
            a=x+s*.353
            beam((a,-1.606,footing.here(a,-1.606)),(a,-1.606,low+.776),.032,GRAY,8)
            beam((a,-1.606,low+.776),(x+s*.27,-1.606,low+.847),.032,GRAY,8)
        beam((x-.276,-1.606,low+.847),(x+.276,-1.606,low+.847),.032,GRAY,8)

def spiral(x,y,z):
    for dz in [-.42,.42]:
        cyl(x,y,z+dz,.132,.091,t.LEAD,14)
        sphere(x,y,z+dz*1.085,.144,.144,.124,t.IRON,12,6)
        beam((x,y,z+dz),(x,y+.481,z+dz),.024,BLACK,6)
    cyl(x,y,z,.111,.783,W,18)
    for k,m in [(0,ct.RED),(1,ct.RED)]:
        def p(i,offset):
            a=i*pi/6+.5*k*pi*2+offset
            return (x+.116*cos(a),y+.116*sin(a),z-.384+.768*i/36)
        for i in range(36):face([p(i,0),p(i,1.2),p(i+1,1.2),p(i+1,0)],m)
def shop77(w,b,r):
    span=w-1.353
    h=sc.casing(span,b,GRAY,t.M('4A5054'),1.067)
    x=span*.501
    box(x,-.458,b-.51,2.651,.092,.944,BLACK)
    sc.trim(x,-.511,b-.51,2.558,.862,t.M('CCBDA0'),.018)
    label("MEN’S CAVE",x,-.537,b-.462,.477,W,max_width=2.42,font='Roman')
    label('B  R  I  S  T  O  L',x,-.538,b-.781,.127,t.IVORY,font='Sans')
    for side,words in [(-1,'HAIR CUT & SHAVE'),(1,'BARBER SHOP')]:
        w0=span*.5-1.37
        a=x+side*(1.326+w0*.5)
        label(words,a,-.444,b-.507,.211,t.IVORY,max_width=w0-.134,font='Sans')
        for i in range(10):
            point=lambda k:(x+side*1.153*k/10,-.533,b-.159-.148*(k/10)**2)
            beam(point(i),point(i+1),.009,t.IVORY,6)
        swan(x+side*.842,b+.124,GOLD)
    ms.opening(.19,3.677,h,BLACK,2,(),.427,2.608,.176)
    with frame(0,.488,.453):ms.opening(3.705,4.992,h-.453,BLACK,1,[0],0,2.155,.029)
    for x in (3.673,5.022):box(x,.059,h*.5,.139,.761,h,BLACK)
    ms.opening(5.049,span-.164,h,BLACK,1,(),.432,2.606,.188)
    steps(4.323,.518,1.262,-.074)
    box(4.329,.363,.338,1.219,.676,.361,t.KERB)
    timber_bench(1.694,-.634,footing.here(1.194,-.655),2.125,r)
    spiral(span-.174,-.671,b-1.206)
    for j in range(4):
        shops.shelf(r,1.892,.494,.859+j*.411,2.381,52)
    for x in [1.116,2.931,5.216]:
        box(x,2.285,1.859,1.221,.057,1.519,t.GLAZES[2])
        sc.trim(x,2.21,1.853,1.26,1.576,t.WOOD,.081)
        cyl(x,1.679,.489,.104,.788,t.LEAD,12)
        box(x,1.627,.804,.614,.619,.142,t.M('4B382D'))
        box(x,1.847,1.119,.613,.141,.632,t.M('4B382D'))
    # White entrance for the independent upper stair.
    box(span+.055,1.076,2.159,.167,2.689,4.91,W)
    box(w-.053,1.064,2.207,.147,2.679,4.82,W)
    box((span+w)*.5,-.043,b-.549,w-span,.348,1.138,W)
    box((span+w)*.5,1.102,b-1.093,w-span,2.563,.136,W)
    box((span+w)*.5,1.026,.34,w-span,2.59,.276,GRANITE)
    box((span+w)*.5,1.914,1.792,1.182,.214,2.962,W)
    sc.panel_door((span+w)*.5,1.754,.491,1.071,2.251,W)
    steps((span+w)*.5,.475,1.221,-.248)
    label('77',w-.68,-.237,b-.723,.226,BLACK,font='Sans')
    ch.lamp(1.748,1.051,h,.743)
    ch.lamp(5.557,.778,h,.797)
def shop79(w,b,r):
    h=sc.casing(w,b,BLACK,BLACK,1.022)
    label('The Bagel Place',w*.493,-.443,b-.472,.639,CREAM,font='Italic')
    for x in [1.246,3.513,5.853]:ct.spot(x,b-.044)
    case=w*.54
    with frame(0,-.205,0):ms.opening(.165,case,h,BLACK,3,(),.511,2.672,.268)
    box(case*.5,-.201,.133,case,.337,.727,BLACK)
    # Recessed entrance with a glazed perpendicular pane at both sides.
    for x in (case,w-1.378):
        with frame(x,-.318,0,pi/2):
            ms.opening(0,1.317,h,BLACK,1,(),.496,2.676,.259)
        box(x,-.349,1.739,.131,.163,3.726,BLACK)
    with frame(0,1.086,.275):ms.opening(case+.096,w-1.292,h-.275,BLACK,1,[0],0,2.102,0)
    box(.5*(case+w-1.216),.487,.134,w-case-1.061,1.447,.361,t.KERB)
    steps((case+w-1.382)*.5,.306,w-1.414-case,-.214)
    x=w-.752
    box(x,-.063,1.886,1.194,.264,3.74,BLACK)
    sc.panel_door(x,-.143,.362,1.004,2.368,BLACK)
    sc.trim(x,-.162,3.039,.954,.605,GRAY,.036)
    label('79',x,-.222,3.076,.366,W,font='Roman')
    steps(x,.36,1.096)
    for j in range(3):
        z=.84+.449*j
        box(case*.52,.074,z,case-.587,.567,.077,t.WOOD)
        box(case*.52,-.22,z+.006,case-.623,.028,.054,t.FIRE)
        for k in range(6):
            with frame(.593+k*.541,-.037,z+.205,0,.214*k,.23):
                m=r.choice([t.M('BD7841'),t.M('A26932'),t.M('CB8C55')])
                for n in range(11):
                    g=lambda a:(.097*cos(2*pi*a/11),.017,.092*sin(2*pi*a/11))
                    beam(g(n),g(n+1),.049,m,6)
    for j in range(5):ch.lamp(.523+j*.773,.116,h,r.uniform(.562,1.102))
    for j in range(2):
        shops.menu(1.374+j*1.236,2.266,2.027,'BAGELS' if not j else 'DRINKS',1.131,1.52)
    shops.herb(5.912,-.51,footing.here(5.912,-.51),r,.858)
def hip74(w,d,r,m):
    a=50.056;top=52.793
    x=w*.483;y0=4.022;y1=7.904
    A=(.164,.137,a);B=(w-.134,.137,a);C=(w-.134,d-.133,a-.312);D=(.164,d-.133,a-.318)
    U=(x,y0,top);V=(x,y1,top)
    tile=t.M('A85E45','slate')
    for k,tri in enumerate([(A,B,U),(B,C,V,U),(C,D,V),(D,A,U,V)]):
        face(tri,t.M('514F52','slate') if k==3 else tile)
    # Close the deck behind the eaves, to the exact ring of party walls.
    prism([(.07,.098),(w-.08,.098),(w-.082,d-.08),(.081,d-.08)],49.318,49.692,t.LEAD)
    for k in range(1,15):
        p=k/15
        def side(u,v):
            return tuple(a+(b-a)*p+(.011 if j==2 else .0) for j,(a,b) in enumerate(zip(u,v)))
        beam(side(B,U),side(C,V),.016,t.M('754737','trim'),5)
    for l,u in [(A,U),(B,U),(C,V),(D,V),(U,V)]:beam(l,u,.064,t.LEAD,8)
    with frame(.0,.0,49.386):
        rt.stack(w-.447,5.626,3.518,r,m,True,False)
        rt.stack(w-.476,10.952,2.471,r,t.SOOT,False,True)
    rt.dormer(x,.961,50.394,1.575,1.173,r)
    with frame(.993,6.741,50.346,-pi/2):rt.dormer(0,0,0,1.239,1.161,r)
    with frame(x,d-1.219,50.224,pi):rt.dormer(0,0,0,1.299,1.131,r)
    for u in (.116,w-.134):
        box(u,d*.5,50.037,.219,d,.487,m)
        box(u,d*.5,50.288,.234,d,.065,t.SOOT)
    box(w/2,d-.108,49.863,w,.248,.692,m)
def hip73(w,d,r,m):
    # Main pitch turns through 90 degrees above Charlotte Street, giving
    # an L in plan. A lower deck continues almost eight metres to the rear.
    h=50.399;hi=53.491
    e=.144;u=2.231;v=2.453;k=7.121
    A=(.078,e,h+.198);B=(w-.053,e,h+.2);C=(w-.065,4.868,h+.019)
    D=(4.412,4.869,h);E=(4.407,8.31,h);F=(.061,8.314,h+.19)
    U=(u,v,hi);V=(w-.065,v,hi-.382);J=(u,k,hi-.69)
    tile=t.M('59585C','slate')
    for face0 in [(A,B,V,U),(C,D,U,V),(D,E,J,U),(E,F,J),(F,A,U,J)]:
        face(face0,tile)
    for l,n in [(A,U),(U,V),(D,U),(U,J),(J,E),(J,F)]:beam(l,n,.079,t.LEAD,9)
    prism([(.0,.128),(w,.128),(w,d),(-.061,d)],h-.185,h,t.M('807F78','trim'))
    for x in [.011,w-.052]:
        box(x,d*.5,h+.381,.166,d,.784,m)
        box(x,d*.5,h+.79,.21,d,.077,t.LEAD)
    rt.dormer(w*.539,1.141,51.664,2.006,1.223,r)
    with frame(1.095,5.371,51.359,-pi/2):rt.dormer(0,0,0,1.394,1.167,r)
    with frame(0,0,h-.301):
        rt.stack(.517,6.95,3.733,r,m,True,False)
        rt.stack(w-.506,2.647,3.609,r,t.BRICK,False,True)
    for x in [1.389,4.603]:
        ms.skylight(x,11.761,h,1.018,1.614)
    for x in (1.151,1.74,2.362,2.975):
        cyl(x,14.061,h+.384,.174,.792,t.LEAD,10)
        cyl(x,14.061,h+.813,.21,.104,t.IRON,10)
    box(w*.5,d,h+.241,w,.218,.514,m)

def rear(w,h,b,r,m,num):
    # Rear sash positions are a reconstruction, not a measured survey.
    n=3 if w>6.4 else 2
    x0s=[(j+.5)*w/n for j in range(n)]
    for j,x in enumerate(x0s):
        for k in (0,1):
            z=h-(6.906 if k==0 else 3.448)
            if k==0 and j==n-1 and num in (73,74):continue
            t.sash(x,z,1.118,1.751 if k else 1.941,r,t.IVORY,front=True)
            if num in (73,75,76,77,79):stonehead(x,z+(1.751 if k else 1.941),1.118,t.SILL)
    for at in (.199,w-.202):t.pipe(at,h-.746,r,-.296)
    box(w*.5,-.032,h-.722,w,.258,.157,t.LEAD)
def fit_roof(num,L,w,H,r,m,z):
    d=max(v[1] for v in L)
    if num==73:hip73(w,d,r,m)
    elif num==74:hip74(w,d,r,m)
    elif num==76:
        uphill.roofcourt(uphill.CUP,L,w,(L[2][1]+L[3][1])*.5,H-.601,54.773-H+.601,r,m)
    else:
        shape,tone,qty=PROFILE[num]
        delta=(L[3][0]+L[2][0]-w)*.5/d
        # The profile follows the party walls. Correct for a skew rear boundary.
        ms.deck(w,d,H,(shape,tone,qty),r,m,num,delta)
        if num in (77,79):
            for a,n in zip(shape,shape[1:]):
                with frame(.5*delta*(a[0]+n[0]),0,0):
                    rt.pantiles(w,a,n,r,t.M(tone,'slate'))
        if num==77:
            rt.dormer(w*.504,1.123,53.933,1.845,1.185,r)
        with frame(0,0,H-.696):
            rt.stack(w-.377,7.737,max(a[1] for a in shape)-H+1.335,r,t.BRICK,True,num==75)
            if num==77:rt.stack(.407,7.706,2.646,r,t.TRIM,False,True)
        for k in (1,2):
            with frame(w*k/3+.019,9.163,shape[-2][1]-.735,0,0,-.659):
                box(0,0,0,.762,.945,.095,t.LEAD)
                box(0,0,.075,.692,.852,.062,t.GLAZES[3])
def replace(i,p,z,mini,h,r,occupied):
    if i not in DATA:return False
    num,b,H,color,*dim=DATA[i]
    group='04 • Park Street | East' if num%2==0 else '03 • Park Street | West'
    setgroup(group,'PS %d  /  %s  ·  %d'%(num,t.TERRACE[i][2],i))
    L=t.local_coords(p);w=L[1][0];e=H-z
    m=t.M(color,'render' if num in (76,77,79) else 'stone.parade')
    X,Y=p[0];U,V=p[1];A=atan2(V-Y,U-X)
    with frame(X,Y,z,A):
        prism(L,mini-z,-.104,t.KERB)
        if num==73:
            tea_room(L,w,b,r)
        elif num==76:
            prism([(0,2.332),(w-2.245,2.332),(w-2.245,5.277),(w-.093,5.277),L[2],L[3]],-.147,b,m)
        else:
            prism(ch.cut(L,2.396),-.127,b,gg.RED if num==74 else m)
            if num!=75:ms.interior(w,b-.918,t.M('967E62'),r,2.452)
        prism(L,b-.041,e-.735,m)
        box(w*.5,.059,e-.376,w,.274,.787,m)
        box(w*.5,-.028,-.109,w,.309,.561,t.SOOT)
        face_row(num,w,b,e,r,m,dim)
        {73:shop73,74:shop74,75:shop75,76:shop76,77:shop77,79:shop79}[num](w,b,r)
        if num in (74,73,76):
            u,v=(L[1],L[2]) if num==76 else (L[-2] if num==73 else L[-1],L[0])
            a=atan2(v[1]-u[1],v[0]-u[0]);size=dist(u,v)
            with frame(*u,0,a):
                box(size*.5,.031,e-.372,size,.237,.818,m)
                {73:side73,74:side74,76:side76}[num](size,b,e,r,m,dim)
        u,v=(L[3],L[4]) if num==73 else (L[3],L[-1]) if num==74 else (L[2],L[3])
        with frame(*u,0,atan2(v[1]-u[1],v[0]-u[0])):rear(dist(u,v),e,b,r,m,num)
    with frame(X,Y,0,A):
        setgroup(group,'PS %d  /  roof and party stacks · %d'%(num,i))
        fit_roof(num,L,w,H,r,m,z)
    return True
