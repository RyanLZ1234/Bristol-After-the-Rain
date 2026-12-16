"""Park Street 8–20 • the ten-bay composition of Central Chambers.
AOD storey lines are shared across cadastral boundaries. The entrance, stock,
hardware, lights, and the roof accommodation are inferred from public views.
Dimensions for built components are in metres, positive y runs into the plot.
"""
import math
from math import sin,cos,pi,hypot,atan2
from kit import *
import terrace as t
import corner as c
EIGHT,PARK,WORK,HAIR,WOOD,BEAN=436318796,277783064,191952473,191952471,190054112,190054084
# parapet / upper roof / top of fascia, AOD
LEVEL={EIGHT:(35.56,37.94,23.53),PARK:(36.27,38.,23.53),WORK:(36.27,38.,23.53),
       HAIR:(36.27,38.,23.53),WOOD:(35.32,37.41,23.68),BEAN:(34.41,35.17,23.93)}
W=t.M('E7E6DD','trim')
TON=t.M('B8AB94','trim')
ARC=t.M('EAE8E2','render')
GRAN=t.M('A08A7B','stone')
DARK=t.M('272C30')
MILK=t.M('F2E9D6')
GLASS=t.M('729599','plate.glass')
WARM=t.M('FFD7A8','glow')

def scroll(x,z,y,scale=1):
    # Broken foliage and two carved volutes around an impost.
    for s in [-1,1]:
        beam((x+s*.104*scale,y,z+.062*scale),(x+s*.104*scale,y-.077,z+.062*scale),.06*scale,W,12)
        beam((x+s*.104*scale,y-.077,z+.062*scale),(x+s*.104*scale,y-.083,z+.062*scale),.029*scale,TON,10)
    for j in range(-2,3):
        with frame(x+j*.056*scale,y-.027,z-.032*scale,0,j*.336):
            sphere(0,0,0,.039*scale,.072*scale,.098*scale,W,7,4)

def corbel(x,z,d=.26):
    for i,(w,h,p,col) in enumerate([(.167,.12,.046,TON),(.207,.071,.098,W),(.238,.049,.14,W)]):
        box(x,-d/2-.01,z+.08*i,w,d+p,h,col)
    with frame(x,-d*.89,z-.058,0,.0,-.31):
        box(0,0,0,.147,.08,.245,W)

def head(x,z,w,mode=0):
    for s in [-1,1]:corbel(x+s*.397*w,z-.101)
    for dz,dep,thick,extra,col in [(0,.21,.148,0.,W),(.086,.28,.041,.106,TON),(.12,.335,.048,.16,W),(.18,.376,.065,.233,W)]:
        box(x,-dep*.5,z+dz,w+extra,dep,thick,col)
    if mode==1:
        a=w*.55;v=z+.206
        t.vpoly([(x-a,v),(x+a,v),(x,v+a*.363)],-.286,-.063,W)
        t.vpoly([(x-a*.768,v+.039),(x+a*.768,v+.039),(x,v+a*.302)],-.291,-.283,TON)
        for s in [-1,1]:
            with frame(x+s*a*.5,-.209,v+a*.197,0,s*.347):
                box(0,0,0,1.131*a,.317,.083,W)
                box(0,0,.054,1.152*a,.328,.024,TON)
    if mode==2:
        rad=w*.307;v=z+.17
        t.vpoly([(x+rad*cos(j*pi/16),v+.293*sin(j*pi/16)) for j in range(17)],-.281,-.058,W)
        t.arch(x,-.368,v,.252,rad,.086,W,17,.184,False)
        t.arch(x,-.377,v,.339,rad+.089,.036,TON,19,.165,False)
        for s in (-1,1):corbel(x+s*w*.202,z-.124)
    t.vpoly([(x-.075,z-.157),(x+.075,z-.157),(x+.135,z+.1),(x-.135,z+.1)],-.337,-.216,W)

def roundel(x,z,r=.128):
    for ra,d,end,m in [(r+.042,-.072,-.127,W),(r,-.124,-.129,TON),(r*.798,-.128,-.132,t.SILL)]:
        beam((x,d,z),(x,end,z),ra,m,16)

def arch_light(x,b,w,h,r,col=True):
    rad=w/2;z=b+h-rad
    # Joined sash, fanlight and masonry, all sharing the exact springing line.
    g=r.choice(t.GLAZES[:4])
    t.sash(x,b,w,z-b,r,t.WHITE,0,g,rows=1)
    t.vpoly([(x+rad*cos(j*pi/22),z+rad*sin(j*pi/22)) for j in range(23)],-.034,-.018,g)
    box(x,-.082,(z+b+rad)/2,.044,.071,h-.062,t.WHITE)
    box(x,-.09,z,w,.084,.058,t.WHITE)
    for rad2,dep,size,m in [(rad-.031,.111,.036,t.WHITE),(rad+.012,.168,.096,W),(rad+.106,.184,.034,TON),(rad+.143,.234,.061,W)]:
        t.arch(x,-dep,z,rad2,rad2,size,m,21,dep-.003,False)
    t.vpoly([(x-.062,z+rad-.061),(x+.062,z+rad-.061),(x+.123,b+h+.393),(x-.123,b+h+.393)],-.32,-.104,W)
    for s in (-1,1):
        if not col:continue
        xx=x+s*(rad+.139)
        box(xx,-.09,(b+z)*.5,.256,.168,z-b,W)
        box(xx,-.18,(b+z)*.5,.111,.023,z-b-.257,GRAN)
        roundel(xx,(b+z)*.5,.069)
        box(xx,-.154,z-.15,.323,.286,.069,TON)
        box(xx,-.168,z-.027,.378,.335,.093,W)
        scroll(xx,z-.151,-.293)
        roundel(xx,b+h+.017,.138)
    # Shallow black iron guard fixed to the masonry.
    n=round(w/.121)
    for j in range(n+1):
        xx=x-w*.48+w*.96*j/n
        cyl(xx,-.208,b+.443,.012,.886,t.IRON,6)
    for dz in (.07,.743,.88):box(x,-.208,b+dz,w*.996,.043,.031,t.IRON)

def casing(x,b,w,h,r,m=W,division=True,hood=None):
    t.sash(x,b,w,h,r,t.WHITE,rows=1)
    if division:box(x,-.077,b+h/2,.038,.054,h-.082,t.WHITE)
    for s in (-1,1):
        for offset,dp,w2,col in [(.036,.139,.073,TON),(.1,.17,.114,m),(.17,.195,.032,m)]:
            box(x+s*(w*.5+offset),-.5*dp,b+h/2,w2,dp,h+.043,col)
    box(x,-.082,b+h+.079,w+.368,.18,.166,m)
    box(x,-.086,b-.093,w+.377,.198,.095,m)
    if hood!=None:head(x,b+h+.172,w+.417,hood)

def front(i,w,z,r,m):
    parapet,upper,fs=LEVEL[i];h=parapet-z;b=fs-z
    if i==BEAN:
        for x in [w*.191,w*.50,w*.809]:
            for sht,ht in [(24.154,2.498),(27.74,2.147)]:
                casing(x,sht-z,1.243,ht,r,m,False)
            xh=31.279-z
            casing(x,xh,1.177,1.65,r,m,False)
            spring=xh+1.585
            t.vpoly([(x+.611*cos(j*pi/18),spring+.192*sin(j*pi/18)) for j in range(19)],-.044,-.026,t.GLAZES[1])
            t.arch(x,-.224,spring,.181,.632,.103,m,13,.132)
            t.vpoly([(x-.088,spring+.118),(x+.088,spring+.118),(x+.158,spring+.387),(x-.158,spring+.387)],-.266,-.094,t.TRIM)
            for s in [-1,1]:corbel(x+s*.527,xh-.26,.212)
        c.ledge(w,30.915-z,[(-.313,.107,.192,m),(-.173,.177,.079,t.SOOT),(-.046,.318,.187,m),(.047,.34,.042,t.LEAD)])
        t.cornice(w/2,w,h,m,True)
        t.pipe(.088,h,r,-.213)
        return
    # Two slightly recessed bays, five central bays (including the triplet),
    # then the three bays where the cornice falls at the bridge.
    main=i in (WORK,HAIR,PARK)
    q1=23.848-z;q2=28.00-z;q3=31.999-z
    if main:
        xgrid={WORK:[(w*.369,True),(w*.911,False)], HAIR:[(w*.253,False),(w*.742,False)],
               PARK:[(w*.545,False)]}[i]
        for x,triple in xgrid:
            arch_light(x,q1,1.589,3.007,r,not triple)
            if triple:
                for s in [-1,1]:
                    xc=x+s*1.449
                    arch_light(xc,q1,.794,2.606,r,False)
                    xx=x+s*.929
                    cyl(xx,-.198,q1+1.047,.131,2.13,GRAN,16,.106)
                    for dz,ra,ht,mat in [(.078,.178,.156,W),(.19,.154,.075,TON),
                          (1.967,.136,.062,TON),(2.071,.17,.149,W),(2.185,.192,.075,W)]:
                        cyl(xx,-.198,q1+dz,ra,ht,mat,16)
                    scroll(xx,q1+2.079,-.316)
                    xx=x+s*1.99
                    box(xx,-.091,q1+1.101,.232,.206,2.21,W)
                    box(xx,-.2,q1+1.,.081,.026,1.722,TON)
                    scroll(xx,q1+2.08,-.206)
                    roundel(xx,q1+2.87)
                for dx in [-1.38,1.38]:
                    casing(x+dx,q2,.86,2.469,r,division=False)
                    casing(x+dx,q3,.833,1.991,r,division=False)
            casing(x,q2,1.292,2.469,r,hood=1 if not triple else None)
            if triple:head(x,q2+2.64,3.927,2)
            casing(x,q3,1.275,1.991,r)
            span=4.30 if triple else 2.264
            for dz,d,ht,col in [(-.41,.229,.113,W),(-.293,.282,.076,TON),(-.17,.25,.216,W),(-.025,.311,.078,W)]:
                box(x,-d/2,q2+dz,span,d,ht,col)
            with frame(0,-.151,0):roundel(x,q2-.184,.106)
            for s in [-1,1]:box(x+s*span*.259,-.255,q2-.174,span*.311,.027,.154,TON)
        c.ledge(w,q2,[(-.422,.197,.066,TON),(-.36,.231,.064,W),(-.016,.269,.044,W)])
        c.ledge(w,q3,[(-.206,.15,.12,W),(-.1,.197,.061,TON)])
    else:
        n=2 if i==WOOD else 3
        for j in range(n):
            x=(j+.5)*w/n
            casing(x,q1+.119,1.197,2.635,r,division=False,hood=0 if i==WOOD else 1)
            casing(x,q2-.117,1.216,2.402,r,division=False)
            casing(x,q3-.3,1.19,1.876,r,division=False)
            t.arch(x,-.194,q3+1.485,.228,.613,.085,W,13,.114)
            for s in (-1,1):
                corbel(x+s*.516,q3-.568,.185)
            if i==EIGHT:roundel(x,q3-.736,.111)
        c.ledge(w,q3,[(-.981,.183,.124,W),(-.387,.251,.086,W)])
    c.ledge(w,b,[(-.15,.257,.174,W),(-.032,.36,.07,W),(.055,.404,.048,t.LEAD)])
    t.cornice(w/2,w,h-.19,W,True)
    c.ledge(w,h,[(0,.28,.158,W),(.107,.309,.051,t.LEAD)])

def fabric(x,w,h,length,drop,colour,trim=None,scallop=False,rib=None):
    n=max(1,round(w/.231))
    for k in range(n):
        a=x+w*(k/n-.5);b=a+w/n
        mat=colour if k%2 or not rib else rib
        face([(a,-.27,h),(a,-length,h-drop),(b,-length,h-drop),(b,-.27,h)],mat)
        if k%5==0 or k==n-1:
            beam((a,-.273,h-.346),(a,-length+.018,h-drop-.027),.018,t.IRON,7)
        v=h-drop
        if scallop:
            t.vpoly([(a,v),(b,v)]+[((a+b)/2+w/n*.50*cos(j*pi/10),v-.081-.1*sin(j*pi/10)) for j in range(11)],-length-.016,-length,mat)
        else:
            box((a+b)/2,-length,v-.106,b-a,.026,.212,mat)
    if trim:box(x,-length-.022,h-drop-.013,w,.011,.049,trim)
    beam((x-w*.505,-length,h-drop+.007),(x+w*.505,-length,h-drop+.007),.027,colour,9)

def bowl(x,y,z,r,m):
    cyl(x,y,z+.037,r*.61,.078,m,12,r)
    cyl(x,y,z+.086,r,.021,m,12)
    cyl(x,y,z+.098,r*.82,.004,t.SILL,12)
def lamp(x,y,ceiling,d=.31):
    cyl(x,y,ceiling-d/2,.008,d,t.IRON,6)
    cyl(x,y,ceiling-d,.118,.148,t.COPPER,12,.043)
    sphere(x,y,ceiling-d-.083,.069,.069,.075,WARM,8,5)
def interior(i,w,h,r,finish):
    # Real optical depth. The side walls stop before the street line.
    back=t.M('B2A18A') if i!=HAIR else t.M('918E87')
    box(w/2,2.826,h/2,w,.091,h+.4,back)
    box(w/2,1.347,h-.055,w,3.,.114,t.IVORY)
    box(w/2,1.398,-.116,w,3.095,.31,t.SILL)
    shoplight(w/2,.403,h-.19,w*.86,w*(9.0 if i==WORK else 6.4))
    for xx in [.056,w-.056]:box(xx,1.389,h/2,.114,2.827,h+.05,finish)
    for j in range(max(1,round(w/1.33))):
        x=(j+.5)*w/max(1,round(w/1.33))
        box(x,.628,h-.127,.783,.132,.033,WARM)
        if i in (WOOD,BEAN,EIGHT):lamp(x,.997,h-.132,r.uniform(.62,1.17))
    if i==WORK:
        # Jacket rail and stacks of folded twill. Recessed portal, not a sign plane.
        for xx in [1.56,w-1.574]:
            beam((xx-1.14,1.94,1.917),(xx+1.14,1.94,1.917),.034,t.IRON)
            for s in [-1,1]:cyl(xx+s*1.11,1.94,.937,.034,1.885,DARK)
            for k in range(13):
                m=r.choice([t.M('363A3D','fabric'),t.M('AA753D','fabric'),t.M('656644','fabric'),t.M('BFAD8E','fabric')])
                x=xx+(k-6)*.162
                beam((x,1.94,1.9),(x,1.94,1.839),.018,t.BRASS)
                with frame(x,1.919,1.365,r.uniform(-.31,.13)):
                    sphere(0,0,.338,.086,.276,.141,m,9,5)
                    box(0,0,-.009,.127,.447,.764,m)
                    box(0,-.267,-.013,.128,.112,.718,m)
            box(xx,.909,.446,1.856,.735,.071,t.WOOD)
            for s in (-.68,.68):box(xx+s,.909,.235,.055,.65,.47,DARK)
            for j in (-1,0,1):
                for k in range(r.randint(3,6)):
                    box(xx+.482*j+r.uniform(-.045,.045),.843,.538+.075*k,.43,.443,.075,r.choice(t.STOCK),r.uniform(-.067,.067))
        x=1.328
        cyl(x,.425,1.,.026,1.83,DARK)
        sphere(x,.43,1.481,.248,.137,.388,t.M('9F9C83','fabric'),12,7)
        cyl(x,.43,1.834,.095,.146,t.IVORY,12)
        for s in [-1,1]:
            beam((x+s*.184,.42,1.722),(x+s*.312,.441,1.256),.097,t.M('9F9C83','fabric'),8,.069)
    if i in (BEAN,WOOD,EIGHT,HAIR):
        x=w*.57
        box(x,1.979,.538,w*.736,.74,1.056,t.WOOD if i!=HAIR else DARK)
        box(x,1.942,1.06,w*.754,.82,.084,t.IVORY)
        for row in range(3):
            box(x,2.49,1.57+row*.411,w*.658,.331,.049,t.WOOD)
            for j in range(int(w*2.4)):
                xx=x+w*.63*((j+.5)/int(w*2.4)-.5)
                u=1.58+row*.411;ht=r.uniform(.157,.261);m=r.choice(t.STOCK)
                cyl(xx,2.411,u+ht/2,.067,ht,m,8)
                cyl(xx,2.411,u+ht,.035,.062,t.BRASS,8)
                cyl(xx,2.411,u+ht*.43,.068,.065,t.WHITE,8)
        if i!=HAIR:
            for k in range(4):bowl(w*.397+.266*k,1.799,1.106,.115,t.WHITE)
            box(w*.774,1.85,1.348,.751,.463,.541,t.LEAD)
            for s in (-1,0,1):
                cyl(w*.774+s*.182,1.626,1.279,.032,.179,t.INK)
                cyl(w*.774+s*.182,1.806,1.681,.056,.125,t.IVORY,10,.074)
            for j in [1,w-1]:
                cyl(j,.837,.414,.042,.812,t.IRON)
                cyl(j,.837,.837,.373,.055,t.WOOD,18)
                bowl(j,.837,.872,.112,t.IVORY)
    if i==PARK:
        box(w/2,1.906,h/2,w,.083,h,t.SILL)
        for x in (w*.38,w*.62):
            box(x,1.808,1.367,w*.237,.139,2.789,t.WOOD)
            t.panel(x,1.729,1.793,w*.185,1.463,t.GLAZES[0])
            for dz in (.391,.801):box(x,1.72,dz,w*.188,.05,.295,t.COPPER)
            cyl(x,1.676,1.086,.024,.44,t.BRASS)
        label('10',w*.502,1.795,2.998,.40,t.INK,font='Roman')

def pane(x1,x2,h,m,door=False,y=-.081,framebars=0,knee=.284):
    w=x2-x1;x=(x1+x2)/2
    b=.079 if door else knee
    t.panel(x,y,(h+b)*.5,w,h-b,GLASS)
    for k in range(framebars+2):
        box(x1+w*k/(framebars+1),y-.013,h*.5,.074 if door else .056,.107,h,m)
    for dz in [b,h-.037,min(h-.166,2.392)]:
        box(x,y-.027,dz,w,.107,.069,m)
    box(x,y-.012,b*.5-.092,w,.17,b+.167,m)
    if door:
        for dx in [-.097,.097]:cyl(x+dx,y-.109,1.053,.022,.485,t.BRASS)
    else:
        box(x,y-.081,b+.018,w,.113,.053,t.LEAD)

def bow(x,sign,h):
    # Quarter-cylindrical shop glass curls from the frontage into the entry.
    rad=.634
    for j in range(16):
        a=j*pi/32;b=a+pi/32
        def V(t,z):return (x+sign*rad*sin(t),.471-rad*cos(t),z)
        for z0,z1,m in [(-.17,.269,DARK),(.269,2.72,GLASS),(2.72,h,DARK)]:
            face([V(a,z0),V(b,z0),V(b,z1),V(a,z1)],m)
        for z in [.269,2.687,2.736]:
            beam(V(a,z),V(b,z),.022,t.LEAD,7)
    for a in (0.,pi/2):beam(V(a,0),V(a,h),.021,t.IRON,8)
    xx=x+sign*rad
    face([(xx,.471,.269),(xx,1.064,.269),(xx,1.064,2.72),(xx,.471,2.72)],GLASS)
    for z in (.172,2.77):box(xx,.764,z,.052,.62,.17,DARK)

def souffle(x,y,z,r):
    cream=t.M('FFF1C7');honey=t.M('D49B54')
    cyl(x,y,z+.017,r*1.31,.034,MILK,16)
    for j in (0,1):
        k=z+.039+j*.101
        cyl(x,y,k+.044,r,.089,t.M('F2C686'),16,r*.94)
        cyl(x,y,k+.093,r*.955,.009,honey,16)
    sphere(x+r*.161,y,z+.26,r*.61,r*.63,.044,cream,11,6)
    for j in (-1,1):
        sphere(x+j*r*.17,y-.037,z+.315+j*.006,.026,.033,.033,t.M('A9493E'),8,5)
    sphere(x,y-.069,z+.297,.021,.029,.025,t.M('564255'),8,4)

def pancake_blade(x,h):
    # Double-sided projecting bracket, clear of the stair-head return.
    ink=t.M('22201E'); edge=t.M('E4B260','metal')
    with frame(x,-.264,h):
        for z in (.247,-.247):
            box(0,.026,z,.101,.078,.165,DARK)
            beam((0,0,z),(0,-.386,z),.019,t.IRON,8)
        box(0,-.623,0,.109,.793,.768,ink)
        for j in (-1,1):
            with frame(.056*j,-.623,0,j*pi/2):
                for s in (-1,1):
                    box(s*.363,-.002,0,.008,.007,.711,edge)
                    box(0,-.002,s*.355,.731,.007,.009,edge)
                # Foreshortened stack with a butter curl and syrup on top.
                for k in range(3):
                    z=-.058+.076*k
                    sphere(0,-.004,z,.194,.013,.068,edge,17,5)
                    sphere(0,-.013,z+.012,.177,.012,.052,ink,17,5)
                sphere(-.038,-.022,.162,.062,.009,.026,edge,9,5)
                box(.111,-.028,.071,.018,.008,.092,edge)
                label('Fluffy Fluffy',0,-.014,-.225,.107,MILK,font='Roman',max_width=.644)

def souffle_window(w,h):
    # Poster sheets behind the glass, a plated display and an interior
    # pendant cluster. All units sit in the local 8 Park Street frame.
    biscuit=t.M('E9C67F')
    for j,(u,z) in enumerate([(.393,1.448),(.865,1.373)]):
        x=w*u
        box(x,-.065,z,.678,.018,.929,t.IVORY)
        box(x,-.076,z,.646,.009,.897,biscuit if j==0 else t.M('F1DCB1'))
        label('Fluffy Fluffy',x,-.087,z+.336,.089,DARK,font='Roman')
        for k in range(3):
            sphere(x,-.089,z-.072+.058*k,.183,.012,.068,t.M('C18143'),14,5)
            sphere(x,-.096,z-.059+.058*k,.18,.012,.055,t.M('F4C784'),14,5)
        sphere(x,-.101,z+.119,.103,.016,.047,MILK,11,5)
        sphere(x-.031,-.116,z+.178,.041,.008,.04,t.M('A64638'),8,4)
        for k in range(3):box(x,-.091,z-.251-k*.044,.421-.059*k,.008,.012,DARK)
    x=w*.621
    box(x,.429,.484,2.113,.513,.479,t.M('D3C1A5'))
    box(x,.428,.754,2.186,.523,.066,MILK)
    for k in range(4):souffle(x+(k-1.5)*.469,.348,.793,.158)
    for k in (-1,0,1):
        y=.521+.093*k*k
        X=x+.319*k
        z=2.461+k*.162
        cyl(X,y,(z+h-.167)*.5,.005,h-.167-z,t.IRON,6)
        cyl(X,y,z,.044,.09,t.BRASS,9)
        sphere(X,y,z-.149,.122,.122,.123,WARM,12,7)
    pancake_blade(w-.617,h-.72)

def shop(i,w,b,r):
    shade=t.M('383F44');red=t.M('BB2832')
    m,word,size,typ,clr={EIGHT:(DARK,'FLUFFY FLUFFY',.367,'Light',MILK),
        HAIR:(t.M('697679'),'M c Q U E E N S',.465,'Roman',MILK),
        WORK:(t.M('23262B'),'carhartt',.687,'Sans',t.M('D5AF76','metal')),
        PARK:(shade,'Park House',.536,'Light',MILK),WOOD:(t.M('AC997F'),'Woodes',.489,'Roman',DARK),
        BEAN:(shade,'CRAFTY  BEANS',.404,'Light',MILK)}[i]
    h=b-.847
    interior(i,w,h,r,m)
    box(w/2,-.052,b-.499,w,.378,.907,m)
    for dz,d,k,mat in [(h-.039,.526,.068,t.LEAD),(h+.016,.521,.024,t.IRON),(b-.121,.496,.046,t.SILL)]:
        box(w/2,-d*.5+.005,dz,w,d,k,mat)
    if i==BEAN:
        box(w/2,-.272,b-.489,w*.626,.094,.637,DARK)
        for d in (-.248,.248):box(w/2,-.329,b-.489+d,w*.59,.024,.041,red)
    if i!=EIGHT:
        label(word,w*(.315 if i==WOOD else .5),-.351 if i==BEAN else -.252,b-(.414 if i==WORK else .51),size,clr,font=typ,max_width=w*(.4 if i==WOOD else .824))
    if i==WORK:
        label('WORK IN PROGRESS',w/2,-.254,b-.739,.194,clr,font='Light')
        for x,s in [(w*.5-1.713,1),(w*.5+1.713,-1)]:
            bow(x,s,h)
            pane(.225 if s==1 else x,x if s==1 else w-.225,h,DARK,y=-.161,knee=.273)
            box(x+s*.615,.684,.131,.111,.784,.266,DARK)
        pane(w/2-1.092,w/2+1.092,h,DARK,True,1.065,1)
        label('WIP',w*.147,-.181,1.238,.428,t.WHITE,font='Sans')
    if i==HAIR:
        box(w*.176,.699,h*.5,w*.312,1.816,h,DARK)
        label('M c Q U E E N S',w*.176,-.218,h*.667,.171,MILK,max_width=w*.265,font='Roman')
        pane(.343*w,.56*w,h,DARK,True,.183)
        pane(.56*w,w-.18,h,DARK,knee=.193)
        label('M c Q U E E N S',w*.761,-.097,2.099,.242,MILK,font='Roman')
        label('HAIRDRESSING',w*.799,-.097,1.919,.102,MILK,font='Light')
        fabric(w/2,w-.56,h-.024,.514,.062,DARK,rib=MILK)
    if i==PARK:
        for s in [-1,1]:
            box(w*.5+s*w*.4,.751,h*.5,w*.178,1.97,h,t.IVORY)
            box(w*.5+s*w*.4,-.199,1.732,.511,.132,.838,shade)
        box(w*.5,.52,.035,w,2.074,.106,t.KERB)
    if i==EIGHT:
        pane(.157,w*.306,h,DARK,True,.19,1)
        pane(w*.308,w-.148,h,DARK,False,-.157,2)
        label(word,w*.5,-.267,b-.506,.508,MILK,font=typ,max_width=w*.76)
        label('SOUFFLÉ PANCAKES',w*.618,-.187,1.704,.129,MILK,font='Light',max_width=1.343)
        souffle_window(w,h)
    if i==WOOD:
        walnut=t.M('7A4E34')
        label('Est 1966',w*.772,-.26,b-.524,.209,DARK,font='Roman')
        pane(.164,w*.331,h,walnut,True,.12)
        pane(w*.334,w-.17,h,walnut,False,-.129,2,.584)
        fabric(w/2,w-.19,h,.27+1.51,.376,t.M('C7AD7C','fabric'),scallop=True,rib=t.M('D9C196','fabric'))
    if i==BEAN:
        pane(.182,1.22,h,shade,True)
        pane(1.345,w-1.601,h,shade,False,-.132,1,.292)
        pane(w-1.56,w-.183,h,shade,True,.197)
        fabric(w*.493,w*.608,h,1.771,.789,t.M('24252D','fabric'),trim=red)
        label('CAKES       BREAD',w*.478,-.159,1.186,.267,DARK,font='Light')
    for xx in [.091,w-.091]:
        box(xx,-.071,h/2,.212,.409,h+.064,t.TRIM if i!=BEAN else shade)
        box(xx,-.164,.269,.237,.394,.86,t.SOOT if i!=BEAN else DARK)
        if i!=BEAN:
            scroll(xx,h-.281,-.357,1.28)
            box(xx,-.202,h-.145,.391,.423,.083,W)

def cut(poly,x,keep_front=False):
    """Clip to a depth interval without replacing the party-wall outlines."""
    out=[]
    for a,b in zip(poly,poly[1:]+poly[:1]):
        ina=(a[1]<x) if keep_front else (a[1]>=x)
        inb=(b[1]<x) if keep_front else (b[1]>=x)
        if ina:out.append(a)
        if ina!=inb:
            out.append((a[0]+(x-a[1])*(b[0]-a[0])/(b[1]-a[1]),x))
    return out

def roof(i,w,L,h,top,r):
    if i==BEAN:
        for y,z,sgn in [(3.2,1.8,1),(8.68,1.7,-1)]:
            with frame(w/2,y,h+.184,0,0,sgn*.222):
                box(0,0,0,w,5.688,.114,t.SLATE)
                for j in range(int(w/.56)):box(.281-w/2+j*.56,0,.067,.035,5.67,.053,t.LEAD)
        with frame(w-.163,5.828,top+.584,pi/2):
            c.chimney(0,0,0,7)
        for x in [.123,w-.108]:
            box(x,5.7,h+.023,.236,11.14,.795,t.SILL)
        return
    # Service storey visible above the parapet in the DSM, not a street floor.
    strip=cut(cut(L,2.92 if i!=EIGHT else 2.58),10.11 if i!=WOOD else 11.12,True)
    prism(strip,h-.341,top-.093,t.M('656260','slate'))
    prism(strip,top-.093,top,t.M('898984','metal'))
    for j in range(1,round(w/.581)):
        x=.307+j*.544
        d=3.627 if i==EIGHT and x>3.576 else 9.911
        box(x,(d+3.)/2,top+.01,.021,d-3,.024,t.LEAD)
    if i in (WORK,HAIR,PARK,WOOD):
        for xx in [w*.21,w*.51,w*.813]:
            t.panel(xx,2.89,h+.877,w*.203,.971,r.choice(t.GLAZES))
            for q in (-.103,0,.103):box(xx+w*q,2.873,h+.868,.042,.064,.987,t.LEAD)
            box(xx,2.883,h+.37,w*.228,.131,.081,t.SILL)
    for k in range(1 if i!=PARK else 2):
        x=.964+k*.847
        cyl(x,8.339,top+.143,.161,.372,t.COPPER,12)
        cyl(x,8.339,top+.362,.221,.134,t.LEAD,12)
    if i in (WOOD,PARK):
        with frame(w-.101,5.16,top+.331,pi/2):c.chimney(0,0,0,6)

def replace(i,p,z,mini,h,r,occupied):
    if i not in LEVEL:return False
    wall=t.M('BBA382','stone') if i==BEAN else ARC
    h,top,fs=[q-z for q in LEVEL[i]]
    X,Y=p[0];a=atan2(p[1][1]-Y,p[1][0]-X)
    with frame(X,Y,z,a):
        L=t.local_coords(p);w=L[1][0]
        prism(L,mini-z,-.12,t.KERB)
        if i==EIGHT:
            rear=cut(L,2.858)
            inset=[(y,x) for x,y in cut([(y,x) for x,y in rear],w-1.421,True)]
            prism(inset,-.14,fs-.892,wall)
        else:prism(cut(L,2.858),-.14,fs-.892,wall)
        prism(L,fs-.892,h-.164,wall)
        prism(L,h-.164,h-.128,t.LEAD)
        front(i,w,z,r,wall)
        shop(i,w,fs,r)
        roof(i,w,L,h,top,r)
    for j,((x,y),(u,v)) in enumerate(zip(p,p[1:]+p[:1])):
        if not j:continue
        b=atan2(v-y,u-x);g=hypot(v-y,u-x)
        with frame(x,y,z,b):
            if i==EIGHT and j==1:
                with frame(0,0,18.925-z):c.bridge_arcade(0,g,r)
            elif i==EIGHT and j==4:
                continue  # Party wall with 1 Frogmore
            elif g>1.6 and not occupied((x+u)*.5+.315*sin(b),(y+v)*.5-.315*cos(b),i):
                dz=max(-6.57,min(0,ground((x+u)/2,(y+v)/2)-z))
                box(g/2,-.039,(h+dz)/2,g,.091,h-dz,t.M('9E6950','brick'))
                with frame(0,-.093,0):t.sidewall(g,h,r,wall,int(g>6.7),base=dz)
    return True
