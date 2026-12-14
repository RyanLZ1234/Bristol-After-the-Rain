"""Park Street head, Park Row return. The two public sides have separate
ground levels, but the 86 and 90 plots each have one shared shell. The roof
of 88 and 88a follows the same two ridges over both tenancies.
"""
from kit import *
import terrace as t, great_george as gg, midstreet as ms, mid_shops as shops
import avenue as av, shopcraft as sc, chambers as ch, clifton as cl
import clifton_shops as fit, footing, pitch, lane, rooftops as rt
from random import Random
ACE=186312025; LEXIE=296347558; PHONE=186312028; JIMMY=186312031
ESTATE=186310092; ART=186310047; SERVICE=277783071
LOTS={ACE,LEXIE,PHONE,JIMMY,ESTATE,ART,SERVICE}
NAMES={ACE:'86  ·  Ace & Tate',LEXIE:'88  ·  Lexie',PHONE:'88a  ·  Pocket Geek',
 JIMMY:'90  ·  Jimmy Fairly',ESTATE:'70  ·  Berkeley',ART:'74  ·  Bristol Fine Art',SERVICE:'74a  ·  Apartments'}
W=gg.W;BLACK=gg.BLACK;CREAM=gg.CREAM;OAK=fit.OAK;SILVER=fit.SILVER;CLOUD=fit.CLOUD
INK=fit.INK;GREEN=t.M('1C392B');SLATE=t.M('53575B','slate')
LIME=cl.LIME; IVORY=t.IVORY; PALE=fit.PALE; DARK=fit.DARK; OLIVE=fit.OLIVE
CORN=t.M('C9B794','trim');BUFF=t.M('C3A67C','stone.parade')
PAPER=t.M('E3DECC','render');MILK=t.M('D8CCAA','render');WARM=t.M('E8E3D4','trim')
WHITE=t.M('EBE8DF'); IRON=t.M('1A2023','iron')
RED=t.M('CE1D24');BLUE=t.M('304B7E');TEAL=t.M('275257')
GLASS=sc.GLASS; GOLD=t.M('BD9559','metal');OCHRE=t.M('CF7646')
AQUA=t.M('527C86'); LEAD=t.M('686A6C','metal'); SHINE=t.M('F4D8AB','glow')
def at(a,b):return frame(*a,0,atan2(b[1]-a[1],b[0]-a[0]))
def cornice(w,h,b,m,xs,glass,ww,heights,r,pipe=True):
    # Common eaves. Sash divisions and cills are different on each house.
    for k,(sill,ht) in enumerate(heights):
        split=(heights[1][0]+sum(heights[0]))*.5
        gg.reveal(w,split if k else b,h if k else split,[(x,ww,sill,sill+ht) for x in xs],m)
        for j,x in enumerate(xs):
            panes=glass[k]
            t.sash(x,sill,ww,ht,r,W,rows=3 if panes==3 else 1)
            if panes==2:box(x,-.071,sill+.5*ht,.037,.055,ht-.125,W)
            if panes==1 and (not k or j<2):
                a=(.33 if j==2 else .446 if k else .813)*ht
                if k:a=max(a,.47*ht)
                box(x,-.036,sill+ht-a*.5-.049,ww-.136,.012,a,t.M('A69E98'))
                box(x,-.059,sill+ht-a-.048,ww-.128,.03,.029,t.IVORY)
            for dh,d,dep,c in [(-.077,.278,.131,t.SILL),(-.031,.364,.056,W)]:
                box(x,-.114,sill+dh,ww+.116,d,dep,c)
            if j==1 and not k:
                box(x,-.067,sill+ht-.021,ww-.071,.108,.061,IRON)
    ms.railcap(w,h,m)
    for j in range(11):
        av.rain_marks((j+.507)*w/11,b,h-.444,r,r.uniform(.561,1.931))
    if pipe:t.pipe(.096,h-.392,r,-.203)
def shell(w,d,h,z,c,r,power=12.74):
    box(w*.5,d*.5,h+.068,w,d+.169,.155,CREAM)
    box(w*.5,d*.5,z-.291,w,d+.461,.646,t.KERB)
    for x in (.095,w-.129):
        box(x,d*.5,(z+h)*.5,.237,d+.06,h-z+.166,c)
    box(w*.5,d-.079,(h+z)*.5,w,.182,h-z+.113,c)
    for j in range(15):
        box((j+.5)*w/15,d*.5,z+.045,w/15-.006,d+.163,.022,fit.RAW if j%3 else OAK)
    for y in (.724,d-.958):
        box(w*.5,y,h-.056,w-.406,.059,.084,BLACK)
        for j in range(4):
            x=w*(j+.55)/4.1
            cyl(x,y,h-.162,.066,.174,INK,8)
            cyl(x,y,h-.259,.063,.022,SHINE,9)
        shoplight(w*.459,y,h-.302,w*.736,power*w,(1,.779,.561))
def glasses(x,y,z,col,radius=.031):
    # Lenticular frame, bridge and temples, a single original display pair.
    for s in (-1,1):
        a=x+s*radius*1.133
        pts=[(a+radius*cos(k*pi/6),y,z+radius*.807*sin(k*pi/6)) for k in range(12)]
        for u,v in zip(pts,pts[1:]+pts[:1]):beam(u,v,.0038,col,5)
        if col==INK:face(pts,t.M('4D4238','window'))
        beam((a+s*radius,y,z),(a+s*radius*.921,y+.127,z-.025),.0027,col,4)
    beam((x-.012,y,z+.005),(x+.012,y,z+.005),.0028,col,4)
def eyewear(w,h,z,c,r,count=4,lit=True):
    for k in range(count):
        zz=z+.302*k
        box(w*.5,.076,zz,w,.273,.024,c)
        box(w*.5,.058,zz+.014,w-.008,.215,.01,PALE)
        if lit:box(w*.5,-.058,zz,w,.016,.012,SHINE)
        for s in (-1,1):box(w*.5+s*w*.397,.172,zz+.026,.018,.131,.087,IRON)
        n=max(1,round(w/.426))
        for j in range(n):
            glasses((j+.522)*w/n,.023,zz+.048,r.choice((INK,t.WOOD,GOLD,t.LEAD)),.034)
    for s in (-1,1):
        box(w*.5+s*w*.463,.146,(h+z)*.5,.02,.062,h-z+.32,SILVER)
def shop86(w,b,r):
    h=sc.casing(w,b,BLACK,INK,1.146)
    z=.312
    shell(w,5.133,h,z,t.M('B9946B'),r)
    box(w*.5,-.398,h+.58,w-.266,.159,.839,INK)
    label('ace & tate',w*.556,-.503,h+.536,.428,CLOUD,font='Light')
    def mark():
        for k,word in enumerate(['ace &','tate']):label(word,0,-.009,.09-k*.177,.171,CLOUD,font='Sans',max_width=.53)
    fit.sign(w-.291,h+.331,.687,.603,INK,mark,-.486)
    for j in (-1,1):box(w*.5,-.187,h+.567+j*.494,w,.616,.071,BLACK)
    # Entrance in the left reveal beside the dark lintel over the doorway.
    box(1.126,-.158,h-.339,1.761,.376,.714,INK)
    for x0 in (.304,1.839):
        box(x0,.483,h*.5,.149,1.565,h,BLACK)
        box(x0,-.224,h*.5,.203,.293,h+.037,BLACK)
    with frame(0,1.283,0):ms.opening(.334,1.841,h-.567,BLACK,2,(0,1),.0,h-.76,z+.049)
    av.steps(1.061,z+.045,1.482,-.245)
    for k in range(3):
        a=1.881+k*(w-2.16)/3;c=a+(w-2.16)/3
        fit.glass_span((a,-.128),(c,-.128),.883,h,BLACK,1.347)
        box(a,-.151,h*.5,.071,.204,h,INK)
        box((a+c)*.5,-.164,h-.658,c-a,.178,.091,BLACK)
        box((a+c)*.5,-.191,.818,c-a,.212,.151,INK)
        box((a+c)*.5,.487,.868,c-a-.099,1.064,.914,OAK)
        box((a+c)*.5,.483,1.333,c-a-.077,1.074,.055,fit.RAW)
        with frame(a+.097,.157,0):eyewear(c-a-.191,1.585,1.385,fit.RAW,r,1,True)
        for x in (a+.221,c-.221):
            box(x,.278,1.367,.064,.157,.062,INK)
        with frame(a+.317,.591,0):
            box(.507,.066,1.622,1.012,.194,.029,OAK)
            for x in (.043,.966):box(x,.074,1.492,.04,.153,.248,GOLD)
            for j in range(4):glasses(.097+j*.269,.008,1.671,(INK,GOLD,t.WOOD,INK)[(j+k)%4],.036)
        ch.lamp((a+c)*.5,.649,h,.403)
    for j in (0,1):
        u=1.382+2.825*j
        with frame(u,4.736,0):eyewear(2.383,2.791,1.092,OAK,r,6)
        box(u+1.119,2.891,.795,2.025,.816,.939,OAK)
        box(u+1.119,2.891,1.284,2.143,.846,.106,fit.RAW)
    for x,s in [(w-.243,1),(.18,-1)]:
        with frame(x,2.82,0,-s*pi*.5):
            with frame(-1.448,0,0):eyewear(2.977,h-.58,.998,OAK,r,6)
    shoplight(w*.463,2.888,h-.273,3.818,137,(1,.696,.494))
    for k in range(2):
        x=4.076+k*.484
        beam((x,.264,h),(x,.264,2.466),.005,IRON,5)
    fit.poster(4.323,.251,1.988,.759,.842,t.M('494237'),'ace & tate')
def lexie(w,b,r):
    h=sc.casing(w,b,BLACK,BLACK,1.18)
    z=.082
    shell(w,4.565,h,z,t.M('6A6660'),r)
    box(w*.5,-.435,h+.675,w-.582,.221,.953,RED)
    box(w*.5,-.466,h-.328,w-.586,.224,.512,RED)
    for x in (.349,w-.36):box(x,-.337,h*.489,.107,.341,h+.506,RED)
    label('L E X I E',w*.5,-.567,h+.771,.394,CLOUD,font='Light',max_width=w*.646)
    box(w*.5,-.553,h+.417,1.245,.076,.186,INK)
    label('OFF  LICENCE',w*.5,-.602,h+.411,.119,CLOUD,font='Narrow')
    box(w*.5,-.566,h-.093,w-.825,.071,.48,INK)
    for line,msg in enumerate(['O P E N   T I L L   L A T E','BEER   WINE   SPIRITS   &   MORE']):
        label(msg,w*.5,-.612,h+.011-line*.193,.116,CLOUD if line else RED,font='Narrow',max_width=w*.66)
    ms.opening(.403,w-.405,h-.395,RED,3,(1,),.378,2.21,z+.05)
    av.steps(w*.5,z+.045,1.166,-.263)
    for k in (0,1):
        x=.829+k*(w-1.69)
        box(x,.301,.485,.882,.965,.776,RED)
        for a in range(4):
            with frame(0,.521,0):shops.shelf(r,x,.0,.794+a*.249,.745,52)
    box(.925,-.173,1.965,.657,.033,.221,INK)
    label('OPEN',.924,-.201,1.949,.158,t.M('ED3845','glow'),font='Narrow')
    for k in range(2):
        with frame(.634+2.442*k,2.338,0,pi*.5):
            for j in range(5):shops.shelf(r,0,0,.565+j*.331,2.133,9)
        box(.64+2.504*k,3.286,1.622,.132,1.556,2.617,RED)
    fit.sign(w-.416,h+.86,.72,.447,BLUE,lambda:label('LEXIE',0,-.019,0,.191,WHITE,font='Sans'),-.29)
def tech(w,b,r):
    h=sc.casing(w,b,WHITE,WHITE,.966)
    c=t.M('2F74A5');z=.085
    shell(w,4.592,h,z,W,r)
    label('pocket',1.813,-.448,h+.57,.407,BLACK,font='Sans',max_width=.976)
    label('geek',2.675,-.448,h+.57,.407,c,font='Sans',max_width=.718)
    label('tech repair',2.251,-.451,h+.262,.279,BLACK,font='Light')
    gg.ring(.911,-.456,h+.501,.233,.032,c)
    for xx in (.825,1.003):gg.ring(xx,-.474,h+.48,.069,.017,INK)
    box(.912,-.469,h+.547,.358,.039,.038,INK)
    box(w*.5,-.212,h-.369,w-.447,.313,.756,fit.DARK)
    label('Expert Repair  •  Service Guaranteed',w*.5,-.384,h-.25,.151,WHITE,font='Light')
    label('Phones   Tablets   Laptops',w*.5,-.384,h-.492,.151,WHITE,font='Sans')
    ms.opening(.246,1.429,h-.687,W,1,(0,),0,2.283,z+.114)
    ms.opening(1.435,w-.247,h-.687,W,1,(),.472,h-.778,z+.082)
    av.steps(.856,z+.116,1.192)
    box(2.715,.617,.568,2.391,1.102,1.011,WHITE)
    box(2.715,.617,1.091,2.433,1.174,.053,c)
    for j in range(6):
        with frame(1.727+.371*j,.412,1.218,roll=-.301):
            box(0,0,0,.162,.04,.259,BLACK)
            box(0,-.026,0,.142,.014,.229,r.choice((BLUE,AQUA,TEAL,INK)))
    for j in range(7):
        for k in range(4):
            x=.658+j*.493;zz=.984+k*.32
            box(x,4.295,zz,.316,.09,.256,r.choice([OCHRE,BLUE,CREAM,t.SOOT,INK]))
            box(x,4.232,zz,.174,.036,.136,WHITE)
    box(2.56,2.457,.633,2.024,.683,1.136,CLOUD)
    box(2.56,2.443,1.211,2.077,.714,.107,BLUE)

def barber_back(w,h,offset,r):
    # Park Row is at the back of 86 and rises differently to Park Street.
    xlist=[.146*w,.382*w,.617*w,.854*w]
    y=offset
    lid=49.758-y; fascia=46.603-y; sill=47.594-y; high=49.154-y
    box(w*.5,-.163,(fascia+sill)*.5,w,.176,sill-fascia,MILK)
    box(w*.5,-.216,sill-.061,w,.291,.096,LIME)
    gg.reveal(w,sill-.046,lid,[(x,1.373 if j in (1,2) else 1.195,sill,high) for j,x in enumerate(xlist)],MILK,.264,-.236)
    for j,x in enumerate(xlist):
        ww=1.391 if j in (1,2) else 1.198
        t.panel(x,-.021,(sill+high)*.5,ww+.013,high-sill+.029,t.GLAZES[(j*2+1)%5])
        sc.trim(x,-.113,(sill+high)*.5,ww,high-sill,W,.057)
        box(x,-.12,(sill+high)*.5,ww,.064,.048,W)
        box(x,-.119,(sill+high)*.5,.047,.065,high-sill,W)
        if j in (1,2):
            for s in (-1,1):
                beam((x,-.058,sill+.391),(x+s*ww*.455,-.06,high-.122),.033,t.SILL,6)
        elif j==0:t.panel(x,-.053,high-.338,ww-.102,.633,IVORY)
    box(w*.5,-.081,lid,w,.354,.124,MILK)
    box(w*.5,-.078,lid+.072,w,.38,.041,t.LEAD)
    box(.211,-.128,fascia-.927,.458,.447,3.726,BLACK)
    z=footing.here(1.113,-.413)+.093
    zz=footing.here(w-1.065,-.428)+.083
    for x,lo,ww in [(1.063,z,1.289),(w-.991,zz,1.003)]:
        box(x,-.121,(lo+fascia)*.5,ww+.343,.205,fascia-lo+.617,BLACK)
        box(x,-.248,(lo+fascia)*.5,ww,.144,fascia-lo,INK)
        sc.trim(x,-.321,lo+1.273,ww,2.531,IRON,.068)
        box(x,-.335,lo+2.531,ww,.092,.086,BLACK)
        if x<2:
            for j in (-1,1):
                t.panel(x+j*.293,-.332,lo+1.605,.471,1.411,t.M('252068'))
                sc.trim(x+j*.297,-.362,lo+.456,.457,.517,t.IRON,.039)
        else:t.panel(x,-.332,lo+1.762,.758,1.165,t.GLAZES[0])
        box(x+ww*.376,-.385,lo+1.17,.039,.109,.168,SILVER)
        av.steps(x,lo,ww+.068,-.349)
    for x in (.21,1.902,w-1.782,w-.187):
        lo=footing.here(x,-.469)-.071
        box(x,-.178,(lo+fascia)*.5,.312,.393,fascia-lo,BLACK)
        box(x,-.217,lo+.375,.363,.422,.812,BLACK)
        ch.scroll(x,fascia-.166,-.373,1.106)
    orange=t.M('CB624B');cobalt=t.M('27267B')
    box(w*.5,-.134,fascia-1.688,w-3.911,.348,3.617,BLACK)
    for j in range(2):
        a=2.099+j*(w-3.98)*.5
        ww=(w-3.98)*.5
        x=a+ww*.499;dz=fascia-1.286
        col=INK if j==0 else W
        box(x,-.325,dz,ww-.048,.089,2.521,orange if not j else cobalt)
        if not j:
            for k,word in enumerate(('visit','around','the','corner')):
                label(word,x-.539+k*.325,-.389,dz+.697-.413*k,.201,INK,font='Light')
            coords=[(-.687,.549),(.186,.549),(.186,.224),(-.498,.224),(-.498,-.441),(.653,-.441)]
            for u,v in zip(coords,coords[1:]):
                beam((x+u[0],-.382,dz+u[1]),(x+v[0],-.382,dz+v[1]),.015,BLACK,6)
        else:
            label('86  Park',x-.143,-.384,dz+.468,.227,W,font='Sans')
            label('Street',x+.189,-.384,dz-.019,.218,W,font='Sans')
            label('ace & tate',x-.385,-.384,dz-.953,.179,W,font='Light')
            beam((x-.864,-.387,dz-.106),(x-.176,-.387,dz+.276),.02,OCHRE,6)
            for dxx,dz0 in [(-.26,0),(.123,.284),(.123,-.284)]:
                beam((x-.171 if dxx<0 else x+.123,-.387,dz+.276+dz0),(x+.702,-.387,dz+.276),.021,OCHRE,6)
        box(x,-.342,dz-1.289,ww+.077,.152,.071,INK)
    box(w-.553,-.268,sill+.034,.283,.172,.327,BLACK)
def roof86(L,H,r,m):
    w=L[1][0]
    P=[L[0],L[1],lane.mix(L[1],L[2],10.527/L[2][1]),lane.mix(L[0],L[7],10.526/L[7][1])]
    a=pitch.Pitched(P,H,[(.143,54.279),(3.542,57.163),(6.991,57.208),(9.314,55.469),(10.056,54.21),(None,52.257)],m)
    a.roof(r,['985743','626D75','474445','575157','655F54'],parapet=.164)
    a.dormer(w*.518,.991,2.404,1.227,r,2)
    a.stack(.238,3.756,57.746,r,True)
    for k in range(18):
        u=(k+.5)*w/18
        beam(a.p(u,3.523,.031),a.p(u,6.986,.031),.014,t.SILL,5)
    for k in (.911,1.952,5.674):a.light(k,8.69,.638,1.013)
    for k in (2.356,5.037):cl.pipehead(*a.p(k,6.582))
    t0=P[2];start=L[6];mid=lane.mix(L[5],L[6],.55);far=lane.mix(L[2],L[1],.17)
    low=t.M('484648','concrete')
    lane.deck([start,t0,far,mid],[49.008,49.182,48.753,48.698],low,MILK,48.432)
    lane.deck([mid,far,L[2],L[3],L[4],L[5]],[48.994,49.095,49.763,49.763,49.714,49.512],low,MILK,48.156)
    for j in range(4):
        x=.877+j*1.437
        y=13.847+j*.547
        box(x,y,49.454,1.089,.753,.119,t.LEAD)
        box(x,y,49.539,.973,.708,.061,t.GLAZES[2])
    for x in (1.079,5.104):
        cl.pipehead(x,11.818,48.843)
def house86(L,z,r,m):
    H=55.083;e=H-z;w=L[1][0];b=4.532
    side=ch.cut(L,10.511,True)
    prism(ch.cut(L,5.024),-.427,48.628-z,MILK)
    prism(side,b-.061,52.193-z,m)
    prism(ch.cut(side,10.05,True),52.178-z,e-.923,m)
    lane.deck(ch.cut(side,10.028),[54.112-z-(y-10.05)*4.171 for x,y in ch.cut(side,10.028)],m,m,52.129-z)
    box(w*.5,.103,e-.47,w,.232,1.011,m)
    cornice(w,e,b,m,[w*v for v in (.192,.503,.812)],(1,3),1.063,[(b+.353,2.418),(e-2.876,1.513)],r,False)
    shop86(w,b,r)
    for j in (0,1):
        u=1.027+j*2.538
        sc.wire([(u,-.213,b+2.671),(3.875,-.321,b+2.163),(3.595-j*.866,-.468,b+1.923)],.081,.013,.016)
    sc.wire([(2.131,-.201,b+1.864),(3.417,-.342,b+2.12),(3.824,-.391,b+2.114)],.039,.003,.017)
    box(2.142,-.211,b+1.834,.053,.136,.337,BLACK)
    a,v=L[3],L[4]
    with at(a,v):barber_back(dist(a,v),e,z,r)
    u=lane.mix(L[1],L[2],10.499/L[2][1]);v=lane.mix(L[0],L[7],10.499/L[7][1])
    with at(u,v):
        width=dist(u,v)
        for j,x in enumerate([width*.171,width*.514,width*.832]):
            t.sash(x,50.283-z,1.194,1.523,r,W,rows=2)
        t.pipe(.158,52.267-z,r)
        box(width*.5,-.069,52.228-z,width,.227,.134,t.LEAD)
def combined88(L,z,r,m):
    # The façades meet on the shop seam. The middle sash and dormer straddle
    # that seam. Keep both sides of the OSM party line on the ground floor.
    w=L[1][0];e=55.594-z;b=47.398-z
    prism(L,b-.064,e-1.059,m)
    box(w*.5,.01,e-.573,w,.311,1.199,m)
    cornice(w,e,b,m,[w*u for u in (.194,.512,.824)],(1,1),1.158,[(b+.195,2.478),(e-2.884,1.461)],r,False)
    box(w*.5,-.151,b+.018,w,.297,.121,cl.DARK)
    with at(L[2],L[3]):
        d=dist(L[2],L[3])
        for x,h,ht in [(.165*d,48.848,1.551),(.623*d,49.135,1.412),(.648*d,52.033,1.123),(.87*d,51.503,1.361)]:
            t.sash(x,h-z,1.069,ht,r,W,rows=2)
        for x in (.143,d-.266):t.pipe(x,e-.56,r,-.221)
        for x in (d-.294,d-.597):
            sc.wire([(x,-.219,48.009-z),(x+.064,-.231,50.848-z),(x+.049,-.253,54.823-z)],.049,0,.031)
        box(d*.5,-.051,e-.939,d,.263,.127,LEAD)
def roof88(L,r,m):
    w=L[1][0]
    a=pitch.Pitched(L,55.594,[(.161,55.145),(3.438,57.536),(5.491,56.173),(7.572,57.492),(None,54.719)],m)
    a.roof(r,['9A5335','544845','905037','894934'],parapet=.171)
    a.dormer(w*.502,.782,2.571,1.316,r,2)
    a.stack(.311,3.742,58.111,r,True,False)
    a.stack(w-.412,7.146,58.024,r,True,True)
    for dx in (.226,.515,.819):a.light(w*dx,8.914,1.055,.987)
    for k in range(2):
        beam(a.p(w*.48+k*.367,4.538,.023),a.p(w*.48+k*.367,5.454,.162),.079,LEAD,8)

def display_sheet(x,z,idx,r,ww=.482,hh=.322,y=-.242):
    # Suspended property cards. Different horizons, stock and page layouts.
    ink=t.M('566267');cloud=t.M('BEB8A6')
    box(x,y,z,ww,.022,hh,cloud)
    box(x,y-.019,z+.034,ww*.893,.016,hh*.548,r.choice([AQUA,t.SILL,TEAL,t.SOOT]))
    s=abs(idx)%5
    if s in (0,3):box(x-.154,y-.036,z-.01,.101,.012,.064,GREEN)
    n=(1,3,3,2,1)[s]
    wid=ww*.755/n
    for j in range(n):
        u=x+wid*(j-.5*(n-1))
        a=z-.048;v=z+r.uniform(.026,.069)
        box(u,y-.031,(a+v)/2,wid-.007,.013,v-a,r.choice([MILK,OCHRE,LIME,CORN]))
        face([(u-wid*.5,y-.042,v),(u+wid*.5,y-.042,v),(u+.036,y-.042,v+.047)],INK)
        for m in (-1,1):
            t.panel(u+m*wid*.24,y-.039,v-.028,wid*.203,.031,ink)
    box(x-.051,y-.019,z-.09,ww*.447,.006,.021,INK)
    box(x+.131,y-.021,z-.089,ww*.138,.009,.023,TEAL)
def stoneframe(x,sill,w,h):
    for s in (-1,1):
        a=x+s*(w*.5+.076)
        box(a,-.156,sill+.5*h,.147,.234,h+.186,WARM)
        for j in (1,2,3):
            box(a+s*.051,-.123,sill+.25*h*j,.256,.251,.159,WARM)
        box(a+s*.046,-.154,sill+h+.011,.253,.289,.187,WARM)
        for dz in (.089,.171):
            box(a+s*.095,-.217,sill+dz,.189,.194,.154,WARM)
        with frame(a+s*.182,-.155,sill+.086):cl.bud(0,-.142,0,.106,WARM)
    box(x,-.14,sill+h+.083,w+.466,.286,.148,WARM)
    box(x,-.152,sill-.057,w+.361,.329,.123,WARM)
    box(x,-.134,sill-.156,w+.58,.302,.069,t.SILL)
    t.vpoly([(x-.069,sill+h-.101),(x+.075,sill+h-.101),(x+.143,sill+h+.523),(x-.134,sill+h+.523)],-.319,-.118,WARM)
    box(x,-.238,sill+h+.551,.299,.198,.063,CREAM)
def estate(L,z,r):
    w=L[1][0]
    top=50.452-z;H=50.311-z;b=46.986-z
    h=b-.938
    low=48.822-z
    m=t.M('A8553E','brick')
    prism(ch.cut(L,2.535),-.381,b,m)
    prism(L,b-.041,low,m)
    green=[L[0],L[1],L[2],(8.605,5.116),(7.692,5.097),(7.321,4.516),(5.851,4.532),(6.116,5.422),(4.207,5.455),(2.884,5.374)]
    prism(green,low-.088,H,m)
    prism(green,H,H+.054,t.M('6AA85C','concrete'))
    prism(ch.cut(L,4.424),low,low+.068,t.M('60666A','concrete'))
    for k in range(1,10):
        y=min(4.415 if k in (6,7,9) else 5.061,(k*w/10)/.566)
        if y>.15:beam((k*w/10,.075,H+.078),(k*w/10,y,H+.073),.014,TEAL,6)
    for x in (w*.637,w*.823):cl.pipehead(x,3.762,H+.02)
    for s in (1,2,3,4):
        a,b0=L[s],L[(s+1)%len(L)]
        with at(a,b0):
            d=dist(a,b0)
            ht=(H+.154 if s==1 else low+.134)
            box(d*.5,.059,ht-.222,d,.169,.455,CREAM)
            box(d*.5,.051,ht+.036,d+.087,.254,.085,t.LEAD)
    sill=47.448-z;head=49.126-z
    xs=[w*(.148+j*.235) for j in range(4)]
    gg.reveal(w,b,top,[(x,1.094,sill,head) for x in xs],m)
    for j,x in enumerate(xs):
        t.sash(x,sill,1.094,head-sill,r,W)
        stoneframe(x,sill,1.094,head-sill)
        if j!=3:
            t.panel(x,-.033,head-.668,.921,1.251,PALE)
    for k in range(28):box((k+.5)*w/28,-.209,49.632-z,.143,.222,.151,CREAM)
    for dz,th,ext in [(-.249,.092,.218),(-.142,.101,.328),(-.067,.087,.475)]:
        box(w*.5,-ext*.5,49.912-z+dz,w,ext,th,CREAM)
    box(w*.5,-.062,50.154-z,w,.312,.711,MILK)
    box(w*.5,-.16,50.521-z,w+.103,.325,.067,t.LEAD)
    box(w*.5,-.135,b+.027,w,.486,.102,IRON)
    box(w*.5,-.108,b-.437,w,.651,.921,PAPER)
    label('B E R K E L E Y',w*.484,-.458,b-.467,.405,t.SOOT,font='Roman',max_width=w*.435)
    for x in (1.467,5.487,7.906):
        box(x,-.473,b-.063,1.846,.096,.06,DARK)
        box(x,-.463,b-.111,1.719,.082,.031,SHINE)
    for x in (.548,w-.066):
        box(x,-.23,h*.5,.301,.547,h+.714,CREAM)
    x0=2.033;x1=w-1.662
    base=.391
    shell(w,2.594,h,.08,t.M('999389'),r,4.47)
    ms.opening(x0,x1,h,W,4,(),base,h-.833,.129)
    box((x0+x1)*.5,-.186,base-.297,x1-x0,.248,.573,INK)
    for j in range(4):
        s=(x1-x0)/4;u=x0+(j+.5)*s
        t.panel(u,-.166,h-.443,s-.086,.796,t.IVORY)
        for k in (-1,1):
            q=u+k*.307
            for d in (-1,1):
                xx=q+d*.26
                beam((xx,.028,base),(xx,.028,h-.826),.006,t.IRON,5)
            if j in (0,2) and k==1:
                box(q,.06,1.273,.561,.111,1.371,TEAL)
                for n in range(4):
                    box(q,.0,.837+.298*n,.342,.014,.059,t.IVORY)
                continue
            for i in range(4):
                if (j,i,k) in [(1,1,1),(2,0,-1),(0,2,-1),(1,2,1)]:continue
                display_sheet(q,.848+i*.365,i+j*4+k,r,y=.037)
    for x in (1.301,w-.941):
        fz=footing.here(x,-.631)+.045
        box(x,.072,(h+fz)*.5,1.424,.464,h-fz+.207,W)
        sc.panel_door(x,-.221,fz,1.107,h-fz-.836,W)
        box(x,-.194,h-.439,1.147,.114,.883,TEAL if x>4 else t.GLAZES[1])
        if x>4:label('digs',x,-.265,h-.437,.233,W,font='Light')
        else:
            t.panel(x,-.242,1.374,.885,1.157,t.GLAZES[3])
            t.panel(x,-.246,.549,.89,.495,t.GLAZES[1])
        av.steps(x,fz,1.202,-.271)
    fit.sign(.607,b-.281,.746,.842,BLACK,lambda:label('m',0,-.028,.003,.646,W,font='Sans'))
def art(L,z,r):
    # Angled party walls and staggered levels on the two narrow service plots.
    w=L[1][0];H=46.822-z
    prism(ch.cut(L,1.491),-.426,H,MILK)
    prism(L,H-.271,H,t.M('685F55','concrete'))
    for j in (1,2,3,4,5):
        a,v=L[j],L[(j+1)%6];d=dist(a,v)
        with at(a,v):
            box(d*.5,.057,H-.348,d,.192,.901,MILK)
            box(d*.5,.045,H+.086,d,.181,.054,LEAD)
            box(d*.5,.058,(H-.254)*.5,d,.131,H+.485,WARM)
    # The point cloud straddles the neighbouring walls. The direct view along
    # Park Row shows the white rear wall and sash, not two projecting stacks.
    shape=ch.cut(L,3.065)
    for u,v in [(L[5],L[4]),(L[2],L[3])]:
        with at(u,v):
            d=dist(u,v)
            box(d*.5,.007,H+.192,d,.153,.391,MILK)
            box(d*.5,.007,H+.409,d,.201,.087,t.LEAD)
    prism(shape,H-.062,49.177-z,t.M('938B80','concrete'))
    prism(shape,49.177-z,49.237-z,SLATE)
    cz=footing.here(.921,-.481)+.026
    h=H-.846
    c=t.M('354958')
    box(w*.5,-.054,H-.424,w,.565,.859,c)
    sc.trim(w*.5,-.365,H-.41,w-.155,.716,W,.043)
    label('B R I S T O L   F I N E  A R T',w*.49,-.414,H-.436,.28,CLOUD,font='Light',max_width=w*.835)
    for x in (.094,w-.102):
        box(x,-.168,H*.486,.188,.348,H+.404,W)
    box(w*.5,-.123,cz-.259,w,.821,.506,t.KERB)
    box(w*.5,.724,cz-.131,w,1.683,.276,fit.RAW)
    box(w*.5,1.497,h*.5,w,.082,h+.117,t.M('765D43'))
    ms.opening(.193,1.144,h,W,1,(0,),0,cz+2.118,cz)
    box(.674,-.191,cz+.291,.89,.076,.543,c)
    av.steps(.672,cz,1.037,-.263)
    ms.opening(1.157,w-.149,h,W,1,(),.427,cz+2.118,cz)
    for k in range(3):
        box(2.081+1.016*k,-.16,h-.373,.047,.085,.723,W)
    for x in (1.786,3.082,4.398):
        for j in range(6):
            shops.shelf(r,x,1.167,.586+j*.308,1.137,52)
        ch.lamp(x,.646,h,.309)
    for i in range(12):
        z0=.376+.124*i
        for j in (-1,1):
            c=r.choice(t.STOCK+[W,INK,TEAL])
            beam((1.728,.149,z0+.219),(1.728+.322*j,.149,z0-.052),.049,c,4)
    for k in range(5):
        for j in range(4):
            x=2.374+k*.511;yy=.193+j*.118
            zz=r.uniform(.291,.77)+.116*j
            box(x,yy,.413+zz*.5,.471,.049,zz,r.choice([t.WHITE,t.IVORY,W]))
            t.panel(x,yy-.032,.367+zz,.419,.089,r.choice([TEAL,BLUE,OLIVE,RED]))
    shoplight(2.788,.744,h-.206,3.481,97,(1,.856,.728))
def service(L,z,r):
    w=L[1][0];m=t.M('505962');d=47.886-z
    prism(L,-.458,d,m)
    prism(L,d,d+.069,SLATE)
    box(w*.5,-.164,d-.527,w,.421,.958,m)
    for y in (.291,1.438,2.146,d-.171,d-1.017):box(w*.5,-.213,y,w,.361,.081,INK)
    for x in (.131,w-.136):box(x,-.166,d*.5,.271,.418,d+.11,m)
    z0=footing.here(1.197,-.511)+.044
    sc.panel_door(1.136,-.296,z0,1.144,2.264,m)
    label('Park Row',1.129,-.375,z0+1.856,.145,BLACK,font='Roman')
    label('Apartments',1.129,-.375,z0+1.676,.106,BLACK,font='Roman')
    av.steps(1.137,z0,1.153,-.331)
    box(2.984,-.127,1.451,2.181,.286,1.644,t.GLAZES[2])
    sc.trim(2.984,-.312,1.451,2.21,1.694,m,.089)
    box(3.314,-.284,1.449,.073,.098,1.648,BLACK)
    fit.poster(3.707,-.318,1.412,.677,1.116,t.M('9F463E'),'TO  LET')
    box(w*.5,-.068,d+.171,w,.332,.456,t.M('A39780','concrete'))
    box(w*.5,-.081,d+.436,w,.351,.083,LEAD)

def replace(i,p,z,mini,h,r,occupied):
    if i not in LOTS:return False
    L=t.local_coords(p);w=L[1][0]
    X,Y=p[0];U,V=p[1];A=atan2(V-Y,U-X)
    group='04 • Park Street | East'
    origin='Park Row ' if i in (ESTATE,ART,SERVICE) else 'PS '
    title=origin+NAMES[i]+'  /  '+str(i)
    setgroup(group,title)
    # AOD is fixed independently at each entrance on Park Row.
    if i==SERVICE:z=43.618
    with frame(X,Y,z,A):
        prism(L,mini-z,-.306,t.KERB)
        if i==ACE:
            house86(L,z,r,BUFF)
            setgroup(group,title+' · roof')
            with frame(0,0,-z):roof86(L,55.083,r,BUFF)
        elif i==JIMMY:
            import triangle
            triangle.build(L,z,r)
        elif i in (PHONE,LEXIE):
            b=47.398-z;ww=4.607
            prism(ch.cut(L,ww-.084),-.414,b,MILK)
            box(w*.5,2.104,b-.253,w,4.551,.541,CREAM)
            if i==PHONE:
                tech(w,b,r)
                setgroup(group,'PS 88 and 88a  /  Shared upper storeys · 186312028 + 296347558')
                q=t.TERRACE[LEXIE][-1]
                T=t.local_coords([p[0],q[1],q[2],p[3]])
                m=t.M('C8AE82','stone.parade')
                combined88(T,z,r,m)
                with frame(0,0,-z):roof88(T,r,m)
            else:lexie(w,b,r)
        elif i==ESTATE:
            estate(L,z,r)
            import lowerrow
            lowerrow.build(z,Random(63103))
        elif i==ART:art(L,z,r)
        else:service(L,z,r)
    return True
