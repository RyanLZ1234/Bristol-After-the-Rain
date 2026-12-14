"""Upper middle section, Park Street at Charlotte Street.
Ashlar geometry after the list entries and the September 2025 survey.
2025 corner apartment conversion supersedes the low 2022 roof in the DSM.
"""
from kit import *
import kit
import terrace as t, midstreet as ms, mid_shops as shops, chambers as ch, shopcraft as sc
import great_george as gg, rooftops as rt, footing
from random import Random
# OSM corner coordinates in the city file. See v2_refs for dating.
KTV=190054111
CORNER=1266944362
REAR=483814487
# Number, AOD of fascia relative to road, parapet AOD, upper depth, material,
# lot-specific roof profile in absolute elevations, length of projecting front.
DATA={
190054080:(66,4.012,45.666,17.36,'D7C39E',
    [(.16,45.097),(2.886,47.572),(4.881,47.283),(15.617,47.206),(17.339,45.823)],'7E5748'),
414502922:(68,4.026,46.768,11.461,'C4AF87',
    [(.126,46.216),(3.252,49.442),(6.573,48.369),(10.696,50.324),(11.443,49.743)],'9E5A42'),
190054079:(70,4.368,49.551,11.277,'C8B594',
    [(.171,49.474),(2.004,49.472),(4.727,50.154),(8.476,49.557),(11.223,48.04)],'746D64'),
296347560:(72,4.059,49.217,11.252,'CFB994',
    [(.173,49.08),(5.121,51.972),(10.047,50.447),(11.238,49.517)],'875741'),
186310153:(67,4.239,48.429,10.488,'C4B598',
    [(.137,48.384),(2.894,50.831),(5.277,49.689),(7.786,50.755),(10.451,48.916)],'9E533C'),
186312026:(69,4.464,49.233,10.114,'BCAC94',
    [(.152,49.127),(2.621,51.884),(5.19,50.48),(7.631,51.876),(10.102,49.806)],'935039')}
W=gg.W;BLACK=gg.BLACK;CREAM=gg.CREAM;GLASS=sc.GLASS
RED=t.M('BC2B29');GOLD=t.M('C6A166','metal')
LIME=gg.LIME
BLUE=t.M('273439'); OCHRE=t.M('C58B50')
def studs(x,y,z,span,n,r,m):
    for j in range(n):
        u=x+span*((j+.5)/n-.5)
        box(u,y,z,.075,.071,.086,m)
        sphere(u,y-.041,z,.032,.035,.051,m,7,4)
def garland(x,y,z,width,r,m,fall=.174):
    # Scalloped stone swag with a central pendant and leaves.
    def at(k):
        v=k/16-.5
        return (x+width*v,y,z-fall*(1-4*v*v))
    for k in range(16):
        a=Vector(at(k));b=Vector(at(k+1))
        beam(a,b,.032,m,6)
        with frame(*a,0,.343*(-1 if k<8 else 1)):
            sphere(.018,-.028,.014 if k%2 else -.016,.031,.031,.067,m,7,4)
    for k in [0,8,16]:
        u,v,p=at(k)
        sphere(u,v,p,.052,.054,.063,m,7,4)
        cyl(u,v,p-.065,.027,.094,m,7,.048)
def sashrow(w,b,e,n,margin,sill,head,ww,r,c,rows=3,framecol=t.WHITE,lower_lights=2):
    dx=(w-2*margin)/n
    xs=[margin+(j+.5)*dx for j in range(n)]
    gg.reveal(w,b,e,[(x,ww,sill,head) for x in xs],c)
    for x in xs:
        t.sash(x,sill,ww,head-sill,r,framecol,rows=rows,lower_lights=lower_lights)
        box(x,-.173,sill-.037,ww+.119,.211,.113,t.SOOT)
        box(x,-.169,sill+.022,ww+.139,.208,.043,t.SILL)
    return xs
def banded(w,b,e,r,c):
    # No.70, Henry Masters refront of 1879. One frame of pilasters and
    # dentils below, two storeys sharing a second order above.
    mid=w*.5;dx=1.631;ww=1.321
    levels=[(b+.581,b+2.956),(b+3.963,b+5.731),(b+6.696,e-.862)]
    spans=[b,b+3.446,b+6.417,e]
    for k,(u,v) in enumerate(levels):
        for x in sashrow(w,spans[k],spans[k+1],3,mid-1.5*dx,u,v,ww,r,c,1,W):
            if k==2:
                box(x,-.244,u-.521,1.265,.184,.649,t.SOOT)
                box(x,-.332,u-.513,1.198,.103,.544,CREAM)
                sc.trim(x,-.396,u-.523,1.13,.483,t.SILL,.036)
                garland(x,-.433,u-.422,.857,r,CREAM,.155)
    for j in range(4):
        x=mid+dx*(j-1.5)
        for k,(lo,hi) in enumerate([(b+.062,b+3.137),(b+3.67,e-.69)]):
            box(x,-.271,(lo+hi)/2,.339,.312,hi-lo,c)
            for d,dz,th in [(.372,-.133,.062),(.422,-.017,.123),(.493,.076,.063)]:
                box(x,-.278,hi+dz,d,.429,th,CREAM)
            studs(x,-.486,hi-.027,.417,5,r,CREAM)
            box(x,-.27,lo+.091,.419,.351,.181,LIME)
        ch.scroll(x,e-.377,-.466,1.198)
        ch.corbel(x,e-.462,.423)
    for z in [b+3.526,e-.189]:
        length=5.974
        t.cornice(mid,length,z,CREAM,True)
        box(mid,-.295,z+.024,length,.562,.102,t.SOOT)
        studs(mid,-.464,z-.216,length,44,r,c)
    for s in [-1,1]:
        x=mid+s*(mid*.5+1.336)
        for i in range(24):
            box(x,-.161,b+.214+i*(e-b-.312)/24,mid-2.781,.036,.016,t.M('907F68','trim'))
        box(x,-.203,e-.041,mid-2.599,.293,.118,CREAM)
        for j in range(3):
            u=mid+s*(1.153+.884*j)
            garland(u,-.415,e-.115,.591,r,CREAM,.137)
    # Two open ends made from genuine radiused blocks, not a flat triangle.
    for s in (-1,1):
        for j in range(11):
            a=.449+j*.216;u=a+.214
            def h(x):return e+.991-.109*x*x
            for y,h0,step,m in [(-.206,-.071,.169,CREAM),(-.302,.071,.039,t.LEAD),(-.164,-.252,.13,c)]:
                t.vpoly([(mid+s*a,h(a)+h0-step),(mid+s*u,h(u)+h0-step),
                         (mid+s*u,h(u)+h0),(mid+s*a,h(a)+h0)],y,y+.411,m)
        t.vpoly([(mid+s*.436,e-.116),(mid+s*2.861,e-.116),(mid+s*.436,e+.73)],-.096,.249,c)
    box(mid,-.042,e+.291,.816,.598,1.025,c)
    for u,d,h in [(.793,.946,.082),(.861,1.043,.071),(.914,1.064,.035)]:box(mid,-.061,e+u,d,.762,h,CREAM)
    gg.medallion(mid,e+.347)
    garland(mid,-.431,e+.64,.648,r,LIME)

def sash_section(num,w,b,e,r,m):
    if num==70:return banded(w,b,e,r,m)
    # Keep the tall area of blank wall between the two rows on 66 and 68.
    bays,margin,width,pl,vh,uh,lowerbars,upperbars={
        66:(3,.92,1.155,.572,2.137,1.803,3,1),
        67:(3,.62,1.197,.621,2.354,1.882,1,1),
        68:(4,.48,1.223,.511,2.761,1.762,3,3),
        69:(3,.521,1.198,.626,2.634,1.803,3,3),
        71:(2,1.102,1.292,.41,2.733,1.941,3,3),
        72:(3,.757,1.211,.775,2.452,1.741,3,3)}[num]
    framecol=BLACK if num==67 else W
    cut=(b+e)*.5+.231
    low=b+pl
    xs=sashrow(w,b,cut,bays,margin,low,low+vh,width,r,m,lowerbars,framecol,3 if num in (68,71,72) else 2)
    hi=e-(1.167 if num!=71 else 1.009)
    sashrow(w,cut,e,bays,margin,hi-uh,hi,width,r,m,upperbars,framecol)
    # Low lights with a taller lower sash. Six over nine in the reading room,
    # six over six in the shallower upper storey.
    if num==72:
        for x in xs:
            if num==72:
                for j in range(12):
                    for k in range(6):
                        if r.random()<.54:continue
                        v=x+(k-2.5)*.168+r.uniform(-.021,.021)
                        u=low+(j+.79)*.19
                        with frame(v,-.049,u,0,r.uniform(-.2,.2)):
                            t.panel(0,0,0,.112,.147,r.choice([t.IVORY,W,sc.GOLD,t.STOCK[2],RED]))
    if num in (67,69,71):
        for x in (.212,w-.212):
            box(x,-.189,(b+e-.22)*.5,.414,.203,e-b-.22,m)
        for dz,tt,depth in ((.105,.081,.259),(.043,.112,.306)):
            box(w/2,-.105,low-dz-.104,w,depth,tt,CREAM)
    t.cornice(w/2,w,e-(.526 if num in (66,71) else .192),CREAM)
    box(w/2,-.015,e,w+.046,.422,.083,t.LEAD if num!=71 else W)
    for x in (.133,w-.133):
        if num in (68,69):box(x,-.043,e+.19,.28,.543,.36,t.SILL)
    if num!=71:
        pp=[(.072,-.287,b+.112),(.54*w,-.281,b+.045),(w-.034,-.361,b+.169)]
        sc.wire(pp,.147)
        sc.wire(pp,.085,-.045,.007)
        for j in range(bays):
            if j==0 and num!=68:continue
            x=xs[j]-.765
            box(x,-.175,low+.47,.036,.099,.221,t.IRON)
            beam((x,-.174,low+.526),(x,-.355,low+.427),.017,t.IRON,6)
        for j in range(1,4 if num==72 else 2):
            x=w*.5
            beam((x,-.178,b+j*1.2),(x+(-1)**j*.345,-.779,b+j*1.2+.145),.012,t.IRON,6)
    # Dark water along a few stones below the parapet, not each sill.
    if num in (67,68,69,72):
        for j in range(10):
            x=r.uniform(.23,w-.22)
            z=e-.517
            drop=r.uniform(.04,.294)
            t.panel(x,-.158,z-drop*.5,.028,drop,t.M('8F806E','trim'))

def hips(x,y,z,r):
    with frame(x,y,z):
        box(0,.695,.451,1.29,1.448,1.474,t.LEAD)
        t.sash(0,.024,1.121,1.127,r,W,front=False)
        # Three individual sloping sides and a ridge that dies into the main roof.
        q=[(-.778,-.185,1.171),(.778,-.185,1.171),(.778,1.75,1.171),(-.778,1.75,1.171),(0,.61,1.748),(0,1.751,1.748)]
        mesh(q,[(0,1,4),(1,2,5,4),(3,0,4,5),(2,3,5)],t.M('815341','slate'))
        for a,b in [(0,4),(1,4),(4,5),(0,1),(0,3),(1,2)]:
            beam(q[a],q[b],.042,t.LEAD,7)
        box(0,-.141,1.142,1.507,.133,.099,CREAM)
        rt.strip(0,1.41,(-.312,-.341),(.117,.028),.022,.027,t.LEAD)

def gallery_sign(x,h,r):
    # Projecting semi-circular sign, fitted glyphs around an actual drum.
    with frame(x,-.335,h-.196):
        R=1.32
        def polar(a,z,s=0):return ((R+s)*sin(a),-(R+s)*cos(a),z)
        for j in range(42):
            a=(j/42.-.5)*pi;b=a+pi/42
            v=[polar(k,z,d) for d in (0,-.058) for z in (-.358,.358) for k in (a,b)]
            mesh(v,[(0,1,3,2),(5,4,6,7),(2,3,7,6),(4,5,1,0)],BLACK)
            for z in (-.367,.359):beam(polar(a,z),polar(b,z),.019,t.LEAD,6)
        for j,ch0 in enumerate('GUILD  GUILD'):
            a=(j-5.5)*.241
            label(ch0,*polar(a,-.014,.022),.61,W,a,.311,'Roman')
        for x1 in (-1.28,1.28):
            box(x1,0,0,.146,.393,.746,BLACK)
        for i in [-1,1]:
            beam((i*.91,-.884,.349),(i*.98,.155,.817),.014,t.IRON,6)

def spot(x,h):
    # Goose-neck lamp fixed to the top of the fascia.
    beam((x,-.353,h-.052),(x,-.702,h+.062),.023,t.LEAD)
    beam((x,-.702,h+.062),(x,-.79,h-.122),.021,t.LEAD)
    cyl(x,-.792,h-.163,.158,.126,t.LEAD,16,.033)
    cyl(x,-.792,h-.227,.134,.014,t.IVORY,16)
    sphere(x,-.781,h-.253,.043,.043,.046,t.FIRE,7,4)

def digs(x,b,num):
    base=footing.here(x,-.269)+.047
    dark=t.M('454C4A') if num==66 else t.M('47575C')
    sc.panel_door(x,-.151,base,1.015,2.161,dark)
    box(x,-.105,base+2.244+(b-base-2.244)*.5,1.131,.204,b-base-2.244,t.M('29787A'))
    label('digs',x,-.222,b-.234,.285,W,font='Sans')
    label(str(num)+' Park Street',x,-.223,b-.457,.064,W,font='Light')
    box(x+.451,-.207,base+1.171,.077,.089,.241,t.LEAD)
    sc.trim(x,-.208,b*.5,1.164,b,dark,.078)

def thumbprint(x,y,z,w,h,r):
    # Small paper handbills at the doors and the shop-letting boards.
    t.panel(x,y,z,w,h,r.choice((W,CREAM,t.IVORY)))
    t.panel(x,y-.003,z+h*.331,w*.876,h*.179,r.choice((RED,t.BRASS,sc.BLUE)))
    for v in range(3):
        for u in range(2):
            t.panel(x+(.444*u-.222)*w,y-.006,z+(.127-.208*v)*h,w*.393,h*.175,r.choice(t.STOCK))
    for k in range(3):t.panel(x,y-.011,z-(.401-.036*k)*h,w*.747,.008,t.IRON)

def quinn(w,B,r):
    h=sc.casing(w,B,W,W,.834)
    ms.interior(w,h,W,r,2.473)
    label('O L L I E   Q U I N N',w*.515,-.429,h+.414,.356,BLACK,font='Sans',max_width=3.71)
    digs(.884,h,66)
    with frame(0,.349,0):ms.opening(1.457,3.388,h,W,2,(0,1),.09,2.348,.209)
    for x in (1.484,3.398):
        box(x,.064,h*.5,.152,.709,h,W)
    for j in range(2):
        for k in (0,1):
            x=1.918+.971*j
            thumbprint(x,.136,.78+.983*k,.636,.782,r)
    ms.opening(3.414,w-.31,h,W,2,(),.379,2.408,.107)
    for j in range(17):
        x=3.514+r.random()*(w-3.931);z=2.525+r.random()*.47
        for k in (-1,0,1):sphere(x+.063*k,-.164,z-.027*abs(k),.069,.013,.052,W,7,4)
    for x in (4.238,5.596,6.231):
        sphere(x,-.165,2.786,.086,.022,.11,OCHRE,8,6)
        t.panel(x,-.195,2.673,.057,.049,t.WOOD)
    t.panel(4.416,-.159,1.704,1.531,1.138,t.M('B32749'))
    label('TO LET',4.416,-.17,1.883,.35,W,font='Sans')
    label('ALL ENQUIRIES',4.416,-.17,1.59,.184,W,font='Sans')
    for j in range(4):box(3.775+j*.069,-.174,1.946,.023,.012,.464,W)
    thumbprint(6.286,-.159,1.601,1.115,1.223,r)
    label('66',w-.148,-.402,2.427,.163,BLACK)
    sc.board(w-.778,-1.043,footing.here(w-.778,-1.043),-.269,'MARKET')

def guild(w,B,r):
    h=B-.378
    c=t.M('E2DFD3','render')
    for j in range(12):
        x=w*(j+.5)/12.;width=w/12.
        box(x,-.081,h*.5-.41,width-.006,.416,h+.843,c)
    for x0,x1,z,h0 in [(.624,3.317,1.172,1.714),(3.26,4.317,.806,1.413),(5.872,7.854,.817,1.131),(7.795,10.337,.696,1.782),(10.228,w-.233,.621,1.813)]:
        t.panel((x0+x1)*.5,-.296,z,x1-x0,h0,t.M('BCB8B8','render'))
    box(w/2,-.174,h+.185,w,.482,.399,W)
    for s in (-1,1):
        u=.151 if s<0 else w-.151
        for z in (.294,1.234,2.781):
            box(u,-.257,z,.138,.214,1.643,W)
        ch.scroll(u,h-.237,-.389,1.446)
        box(w/2+s*(w*.25+.746),-.271,h+.017,w*.5-1.498,.485,.134,CREAM)
    x=w*.496
    for u in (-.556,.611):box(x+u,-.312,1.368,.025,.031,2.711,t.SOOT)
    box(x,-.314,2.741,1.173,.028,.023,t.SOOT)
    for j in range(3):box(x+.612,-.338,.321+j*1.062,.188,.064,.032,t.LEAD)
    t.panel(1.813,-.307,1.214,1.441,.983,t.M('273B82'))
    t.panel(1.813,-.314,.849,1.445,.208,t.M('31B8DF'))
    label('AVAILABLE',1.817,-.319,1.322,.153,W,font='Sans')
    for j in range(8):
        for k in range(8):
            if r.random()<.44:box(2.043+j*.04,-.325,.973+.041*k,.04,.006,.04,W)
    for u in (4.502,7.612):
        t.panel(u,-.309,2.889,.234,.284,t.IVORY)
        t.vpoly([(u-.09,2.913),(u+.09,2.913),(u,3.064)],-.32,-.314,OCHRE)
    gallery_sign(x,h,r)

def finisterre(w,B,r):
    h=sc.casing(w,B,BLACK,t.M('303334'),1.015)
    ms.interior(w,h,BLUE,r,2.613)
    digs(.871,h,70)
    ms.opening(1.472,w-.288,h,BLACK,5,(1,),.329,2.556,.19)
    box(.513*w,-.434,h+.487,1.904,.113,.498,t.M('6A6250','metal'))
    label('finisterre',w*.513,-.497,h+.477,.291,sc.CREAM,font='Italic')
    for x in (.972,w*.5,w-.972):spot(x,B-.141)
    box(w*.5,-.416,h+.054,w-.402,.174,.127,W)
    for x in (4.67,5.765,7.056):
        ms.rack(x,.254,t.IRON,1.792,.934)
    for j in range(2):
        box(2.201,.763,.594+j*.499,1.228,.959,.31,t.WOOD)
        for v in range(4):
            box(2.124,.744,.795+j*.508+v*.041,.778,.599,.042,t.STOCK[v+j])
    t.panel(4.711,.041,1.439,1.231,1.797,t.M('8E928C','fabric'))
    t.panel(4.711,.037,1.134,1.231,1.157,t.M('59645E','fabric'))
    label('THE  COAST',4.706,.026,1.877,.179,W,font='Light')
    for x in [-.186,.186]:
        box(w-.269,-.602,x+2.548,.136,1.042,.058,BLACK)
    box(w-.269,-.863,2.532,.134,.647,.472,BLACK)
    label('finisterre',w-.34,-.854,2.524,.094,sc.GOLD,-pi/2,.618,'Italic')

def golden(x,y,z,w,h,mat=GOLD):
    # Circle and four acanthus curls inside a rectangular grille.
    sc.trim(x,y,z,w,h,mat,.024)
    radius=min(.443*w,.444*h)
    gg.ring(x,y-.028,z,radius,.018,mat)
    box(x,y-.009,z,.021,.029,h-.031,mat)
    for s in (-1,1):
        for a in (-1,1):
            def path(index):
                v=index/12
                angle=pi*(.061+v*2.014)
                return (x+s*radius*(.346+(.571-.378*v)*sin(angle)),y-.037,z+a*radius*(.396+(.532-.394*v)*cos(angle)))
            for k in range(12):beam(path(k),path(k+1),.013,mat,5)
    sphere(x,y-.048,z,.053,.027,.081,mat,7,4)

def oriental(w,B,r):
    h=sc.casing(w,B,t.M('504B47'),t.M('48443E'),1.072)
    ms.interior(w,h,BLUE,r,2.37)
    v=1.612
    box((w+v)*.5,-.397,h+.517,w-v,.254,1.022,RED)
    label('BBQ KTV',.817,-.43,h+.383,.349,RED,font='Sans',max_width=1.409)
    for j,text1 in enumerate(('ORIENTAL','BISTRO')):
        label(text1,(w+v)*.5,-.534,h+.711-.318*j,.338,sc.GOLD,font='Sans')
    label('BBQ      LUNCH      DINNER      KTV',w*.595,-.537,h+.127,.097,sc.GOLD,font='Light')
    for side in (v+.361,w-.392):
        gg.ring(side,-.537,h+.521,.324,.013,GOLD)
        for i in range(-2,3):
            for j in range(-2,3):
                if i*i+j*j>=7:continue
                x=side+i*.118;z=h+.521+j*.118
                box(x,-.535,z,.083,.019,.026,GOLD)
                box(x+.036,-.535,z+.049,.023,.021,.113,GOLD)
    for j in range(6):
        x=v+.529+(w-v-1.098)*j/5
        beam((x,-.534,B-.058),(x,-.868,B-.091),.012,t.LEAD,7)
    beam((v+.459,-.868,B-.091),(w-.41,-.868,B-.091),.023,W)
    sc.panel_door(.771,-.121,footing.here(.771,-.215)+.067,.884,2.181,t.M('474540'))
    box(1.422,-.134,1.564,.264,.313,3.143,t.SOOT)
    label('KTV',.766,-.174,2.193,.162,W)
    with frame(0,.781,0):ms.opening(1.565,2.988,h,BLACK,1,(0,),.107,2.349,.343)
    box(2.912,.242,1.611,.168,1.183,3.181,t.SOOT)
    box(2.251,.198,.243,1.327,1.212,.199,t.KERB)
    ms.opening(3.026,w-.275,h,RED,4,(),.852,2.64,.133)
    box(5.433,-.242,.12,4.898,.392,1.264,t.M('928779','concrete'))
    for j in range(4):
        x=3.61+j*1.205
        if j<2:
            t.panel(x,-.454,.973,1.186,.85,W)
            label('Oriental Bistro',x,-.461,1.26,.131,RED,font='Sans')
            for u in range(3):
                for k in (0,1):
                    t.panel(x+(u-1)*.361,-.461,1.077-k*.222,.327,.203,r.choice((t.STOCK[0],t.STOCK[5],OCHRE)))
                    sphere(x+(u-1)*.361,-.464,1.077-k*.222,.113,.018,.092,r.choice(t.STOCK[:4]),7,4)
            label('LUNCH',x,-.466,.673,.117,BLACK)
        else:
            sc.trim(x,-.416,1.11,1.176,.692,RED,.046)
            for j1 in [-1,1]:
                for j2 in [-1,1]:
                    beam((x+.489*j1,-.418,1.11),(x,-.418,1.11+.303*j2),.017,GOLD,6)
    box(6.717,-.454,.136,1.182,.046,.569,t.KERB)
    for x in (3.964,5.685,7.312):
        ch.lamp(x,.57,h,.579)
    sc.board(3.921,-1.131,footing.here(3.921,-1.131),-.882,'LUNCH')

def bar(w,b,r,num):
    gold=num==69
    m=t.M('242126') if gold else t.M('282926')
    h=sc.casing(w,b,m,m if gold else t.M('D7CEB9'),.992 if gold else .755)
    ms.interior(w,h,m,r,2.446)
    if gold:
        ms.opening(.371,3.726,h,m,4,(),.694,2.668,.061)
        ms.opening(4.283,5.907,h,m,1,(0,),.109,2.668,.111)
        for j in range(4):
            u=.371+(j+.5)*.83875
            for y1 in [1.121,1.624,2.123,3.042]:
                box(u,-.199,y1,.846,.085,.043,m)
            box(u,-.206,1.901,.049,.06,3.055,m)
        box(4,-.157,1.656,.552,.468,3.381,m)
        for k in (1.36,2.273):shops.menu(4,-.407,k,'BAR',.491,.818)
        for x in (.284,3.847,5.968,w-.209):
            box(x,-.241,1.684,.156,.371,3.497,m)
            box(x,-.272,2.91,.212,.426,.316,m)
        for k in range(3):
            golden(.94+k*1.113,-.442,1.186,1.102,.994)
        box(6.579,.532,1.72,1.051,.058,3.449,BLUE)
        golden(6.562,-.271,1.973,1.029,1.089)
        golden(6.562,-.271,2.91,1.029,.793)
        for k in range(9):
            box(6.096+k*.119,-.267,.821,.021,.032,1.337,GOLD)
        beam((6.057,-.274,1.456),(7.061,-.274,1.456),.024,GOLD)
        # Trough planters and wall-mounted projecting sign.
        for j in range(3):
            u=1.376+j*2.312
            box(u,-.494,b-.105,2.134,.49,.282,t.WOOD)
            for k in range(3):
                box(u+k*.69-.69,-.75,b-.117,.054,.039,.328,t.IRON)
            for l in range(17):
                sphere(u+(l-8)*.122,-.549,b+.052,.071,.096,r.uniform(.037,.132),t.M('3B4E34','leaf'),6,4)
        label('GOLDBRICK HOUSE',1.977,-.449,h+.346,.347,sc.GOLD,font='Light',max_width=2.643)
        gg.ring(.457,-.442,h+.345,.122,.014,GOLD)
        box(w-.124,-.936,b-.414,.139,.877,.652,m)
        beam((w-.124,-.097,b),(w-.124,-1.494,b),.032,t.IRON)
        label('GBH',w-.206,-.957,b-.402,.199,sc.GOLD,-pi/2,font='Carved')
        shops.beer(.421,3.477,r)
    else:
        ms.opening(.371,1.922,h,m,1,(),.47,2.41,.045)
        ms.opening(3.591,w-.295,h,m,2,(),.47,2.41,.045)
        for x in (.342,1.917,3.597,w-.273):
            box(x,-.224,1.688,.141,.337,3.522,m)
        with frame(0,.366,0):ms.opening(2.031,3.53,h,m,2,(0,1),.02,2.314,.112)
        box(2.789,-.214,.019,1.571,.939,.187,t.KERB)
        box(2.798,-.261,2.682,1.686,.173,.514,m)
        label('yia mass',2.815,-.356,2.651,.278,W,font='Brush')
        shops.beer(3.865,w-.422,r)
        for u in (1.293,4.333,6.492):ch.lamp(u,.656,h,.599)
        for j in range(51):
            x=.331+(w-.673)*j/50
            z=h+.312+.068*sin(x*3.36)
            beam((x,-.466,z),(x+.127,-.466,h+.312+.068*sin((x+.127)*3.36)),.014,t.IRON,6)
            for k in range(3):
                sphere(x+r.uniform(.01,.1),-.486,z+r.uniform(-.117,.083),.032,.025,.068,t.M(r.choice(('47522C','425336','655833')),'leaf'),5,4)
        label('OPEN',1.052,-.143,1.716,.143,W)
        label('5 years',4.619,-.149,2.048,.242,W,font='Sans')
        label('5+10',4.619,-.149,1.814,.171,W,font='Sans')
        shops.menu(5.872,-.202,1.082,'DINNER',.573,.858)
        box(w-.387,-.921,b-.596,.171,.924,.595,BLACK)
        label('yia',w-.485,-.924,b-.585,.173,W,-pi/2,.743,'Brush')
        beam((w-.383,-.092,b-.152),(w-.383,-1.471,b-.152),.027,t.IRON)

def long_glazing(x,dx,b,head,r,slogan,rise=1.481):
    # Dark steel spandrels are recessed with the sashes and project a
    # separate shadow on both the lintel and the brick reveal.
    mid=(b+head)*.5+.091
    for z0,z1 in ((b,mid-rise*.5),(mid+rise*.5,head)):
        centre=(z0+z1)*.5
        t.panel(x,-.013,centre,dx,z1-z0,r.choice(t.GLAZES))
        sc.trim(x,-.067,centre,dx,z1-z0,t.INK,.054)
        if z0==b:box(x,-.061,z0+.814,dx,.081,.048,t.INK)
        if r.random()<.48:t.panel(x,-.025,z1-.29,dx-.143,.468,t.VENETIAN)
    box(x,-.044,mid,dx,.069,rise,t.M('363B40'))
    sc.trim(x,-.084,mid,dx,rise,t.INK,.047)
    for j,text1 in enumerate(slogan):
        label(text1,x,-.093,mid+.267-j*.586,.538,t.M('5D6364'),font='Light',max_width=dx-.112)
    box(x,-.096,b-.042,dx+.151,.193,.097,t.LEAD)
    box(x,-.056,head+.045,dx+.063,.127,.08,t.INK)

def hoarding(x,y,base,width,r):
    h=2.06
    m=t.M('465960')
    box(x,y,base+h*.5,width,.027,h,t.M('B0B2AB'))
    t.panel(x,y-.018,base+.564,width,1.121,m)
    for i,text1 in enumerate(('Student','Apartments.','Redefined.')):
        label(text1,x-.083*width,y-.026,base+h-.241-i*.182,.214,W,font='Sans',max_width=.781*width)
    # Angular illustration printed on the notice, vinyl panels behind glass.
    for i in range(5):
        t.vpoly([(x-.47*width,base+.11*i+.025),(x+width*.486,base+.094*i+.351),
                 (x+width*.486,base+.092*i+.408),(x-.47*width,base+.11*i+.13)],y-.022,y-.019,t.STOCK[(3*i+1)%len(t.STOCK)])
    if width>1.2:
        for j in range(5):
            for k in range(6):
                if r.random()<.5:t.panel(x+.247*width+.045*j,y-.028,base+.196+k*.042,.036,.036,W)

def corner_roof(w,d,e,r):
    # L across the front right hand corner and second parallel pitch to
    # the west with a flat well at the back of both. Heights estimated.
    m=t.M('A3533A','slate')
    box(w*.5,d*.5,e-.159,w-.194,d-.209,.243,t.LEAD)
    for x in (.075,w-.082):box(x,d*.5,e+.011,.167,d,.276,t.M('ABABA1','trim'))
    for y in (.135,d-.123):box(w*.5,y,e+.091,w,.192,.298,t.LEAD)
    # A linked, pitched U enclosing the front service alley.
    def pair(a,b,u,length):
        for x,hi,k in [(a,0,1),(b,0,-1)]:
            c=(a+b)*.5
            pts=[(x,u,e),(x,u+length,e),(c,u+length,e+.781),(c,u,e+.781)]
            face(pts if k<0 else list(reversed(pts)),m)
            for j in range(1,7):
                v=x+(c-x)*j/7
                beam((v,u,e+.781*j/7),(v,u+length,e+.781*j/7),.019,t.M('904A36','trim'),5)
        for y in (u,u+length):face([(a,y,e),(b,y,e),((a+b)*.5,y,e+.781)],m)
        beam(((a+b)*.5,u,e+.793),((a+b)*.5,u+length,e+.793),.059,t.LEAD,7)
    pair(3.228,w-.487,.79,12.49)
    pair(.457,3.123,16.314,10.461)
    with frame(w-.446,.351,0,pi/2):pair(.091,3.609,.083,5.732)
    for k in range(6):
        box(w-.638,4.529+k*.94,e+.389,1.039,.898,.827,t.M('383F44','metal'))
        box(w-.56,4.529+k*.94,e+.813,1.029,.863,.071,t.GLAZES[3])
    for j in range(4):ms.skylight(1.361,5.011+1.481*j,e,1.59,1.311)
    box(w*.511,1.284,e+.512,3.986,1.11,1.173,t.INK)
    for j in range(4):
        t.panel(.523*w+(j-1.5)*.908,.703,e+.584,.863,.643,t.GLAZES[3])
    box(.5*w,1.199,e+1.121,4.191,1.376,.119,t.LEAD)
    box(.676*w,18.813,e+.447,2.712,6.314,.948,t.KERB)
    box(.676*w,18.813,e+.938,2.796,6.391,.063,t.LEAD)
    for j in range(4):
        cyl(1.291,10.884+j*.686,e+.304,.304,.644,t.LEAD,12)
        cyl(1.291,10.884+j*.686,e+.641,.367,.099,t.IRON,12)
    with frame(.072,10.744,e):rt.plant(6.11,5.411,r)
    with frame(2.142,20.589,e):rt.plant(4.112,5.342,r)

def corner71():
    gg.remove_context(CORNER)
    r=Random(1266944362)
    q=gg.ext(CORNER);p=[q[v] for v in (3,2,1,0,4)]
    L=t.local_coords(p);w=L[1][0]
    x,y=p[0];yaw=atan2(p[1][1]-y,p[1][0]-x)
    z=roadheight((x+p[1][0])*.5,(y+p[1][1])*.5)+.132
    e=51.231-z
    B=6.042
    m=t.M('ECE2CA','render')
    brick=t.M('AF684B','brick')
    setgroup('03 • Park Street | West','PS 71  /  Park Street • furnished apartments  ·  1266944362')
    with frame(x,y,z,yaw):
        # Leave a deeper glass return on Charlotte Street. Floor, rear
        # stop and ceilings are independent even in the corner glazing.
        prism(L,-1.008,.147,t.KERB)
        prism(L,B-.103,e-.24,brick)
        box(w*.5,.061,e-.143,w,.413,.482,m)
        prism([(0,2.306),(w-2.344,2.306),(w-2.344,14.198),(w+.157,14.198),(L[2]),L[3],L[4]],-.926,B,brick)
        sash_section(71,w,B,e,r,m)
        # Park Street shopfront.
        for xp in (.25,w-.246):box(xp,-.107,2.962,.476,.413,6.218,m)
        box(w*.5,-.097,5.858,w,.402,.516,m)
        box(w*.5,-.141,4.293,w-.896,.281,.492,t.INK)
        box(w*.5,.053,.053,w-.813,.292,.362,t.INK)
        with frame(0,.075,.037):
            ms.opening(.489,w-.496,4.024,t.INK,4,(3,),.117,3.17,.112)
        for j in range(4):
            xp=.477+(j+.5)*(w-.954)*.25
            t.panel(xp,-.049,5.083,1.414,1.12,sc.GLASS)
            sc.trim(xp,-.105,5.061,1.439,1.121,t.INK,.093)
        hoarding(w*.459,-.011,.284,2.532,r)
        box(.346,1.074,2.79,.611,2.224,5.911,t.M('665647','brick'))
        for j in range(3):
            xp=1.473+j*1.234
            box(xp,2.247,2.555,1.205,.111,4.421,t.M('857F70','paint'))
            t.panel(xp,2.177,2.987,.956,1.754,t.M('C8C1AE','paint'))
        for j in range(6):
            box(3.551,4.28+j*1.411,2.901,1.445,.048,2.119,t.M('DAD4C3','fabric'),.344)
            box(4.615,4.428+j*1.411,1.679,1.554,.607,.169,t.WOOD)
        box(5.512,7.982,2.927,1.699,.436,5.689,t.INK)
        shoplight(5.33,5.944,4.368,1.612,198,(1,.872,.731),3.621)
        shoplight(5.33,11.232,4.932,1.612,161,(1,.858,.769),3.414)
        for xp in (1.053,2.107,5.508):
            ch.lamp(xp,.514,B-.117,.498)
        shoplight(2.814,1.314,4.542,3.476,113)
        # Small floor ledge and one low step at the glazed entry.
        box(w-.981,-.195,.193,1.303,.581,.216,t.KERB)
        for d in (1.644,4.283,6.792,9.312,11.487):
            box(w-2.013,d,3.552,.397,.289,5.619,BLACK)
            box(w-1.157,d,3.964,2.128,.116,.272,BLACK)
        length=dist(L[1],L[2]);turn=atan2(L[2][1],L[2][0]-w)
        setgroup('03 • Park Street | West','18 Charlotte Street  /  brick return and stair glazing · 1266944362')
        with frame(w,0,0,turn):
            a=13.788
            for u in (0.275,a-.265):
                box(u,-.066,e*.5-.034,.561,.389,e+.113,m)
            box(a*.5,-.059,5.918,a,.397,.686,m)
            box(a*.5,-.037,e-.612,a,.378,.209,m)
            box(a*.5,-.162,e-.487,a,.431,.116,CREAM)
            openings=[(1.945+i*2.446,1.031,B+.372,e-1.068) for i in range(5)]
            gg.reveal(a,B+.212,e,openings,brick)
            for vals,words in zip(openings,[('TH','JUM'),('E Q','PS'),('UIC','OV'),('K','ER'),('BR','THE')]):
                long_glazing(*vals,r,words,1.483)
            for j in range(2):
                x1=.562 if j==0 else 6.582;x2=5.167 if j==0 else a-.56
                n=(3,5)[j]
                dx=(x2-x1)/n
                for k in range(n):
                    xp=x1+(k+.5)*dx
                    top=5.575
                    bot=footing.here(xp,-.171)+.134
                    if j==0:bot=.773
                    else:bot=2.851
                    box(xp,-.054,(bot-.278)*.5,dx,.239,bot+.287,t.INK)
                    for limit,ceil0 in ((bot,4.107),(4.584,top)):
                        mid=(limit+ceil0)*.5
                        t.panel(xp,-.132,mid,dx-.077,ceil0-limit,GLASS)
                        sc.trim(xp,-.141,mid,dx+.037,ceil0-limit+.033,t.INK,.085)
                    box(xp,-.131,4.351,dx,.194,.534,t.INK)
                    if j==1:
                        box(xp,-.104,3.735,dx,.172,.734,t.M('31353B'))
                        label(('OVE','R TH','E LA','ZY D','OG')[k],xp,-.196,3.739,.351,t.M('5C6161'),font='Light',max_width=dx-.142)
                    else:
                        box(xp,-.154,3.176,dx,.136,.085,t.INK)
                box((x1+x2)*.5,-.149,4.518,x2-x1,.212,.071,t.LEAD)
            box(5.873,-.081,2.853,1.422,.293,5.532,t.INK)
            for j in range(4):box(5.367+j*.329,-.237,3.045,.041,.069,4.782,BLACK)
            hoarding(1.341,-.096,.836,1.178,r)
            # Door and continuous dark glass panel at the stair core.
            a2=15.707
            box((a2+a)*.5,-.069,.5*e,a2-a,.26,e+.083,BLACK)
            low=footing.here(14.736,-.157)+.071
            for j in range(4):
                t.panel(14.726,-.203,low+3.33+j*2.179,1.768,2.091,t.GLAZES[(j+3)%6])
            t.panel(14.726,-.219,low+2.766,1.764,.942,t.M('789693'))
            label('18',14.726,-.241,low+2.751,.691,BLACK,font='Sans')
            with frame(13.892,-.208,low):sc.panel_door(.745,-.011,0,1.325,2.262,BLUE)
            box(14.72,-.269,low-.063,1.718,.438,.146,t.SILL)
            for j in range(9):t.panel(14.564,-.258,low+.941+.069*j,.48,.017,t.SILL)
            # Four further tall bays, an unpierced return at the end.
            with frame(a2,0,0):
                d=length-a2
                xs=[1.292+2.139*j for j in range(4)]
                apertures=[(xp,.935,B+.404,e-.984) for xp in xs]
                gg.reveal(d,B,e,apertures,brick)
                for k,ap in enumerate(apertures):long_glazing(*ap,r,[('O','L'),('W','A'),('N','Z'),('F','Y')][k],1.664)
                for j,xp in enumerate(xs):
                    base=footing.here(xp,-.262)
                    if j:box(xp,-.081,(base+5.885)*.5,.979,.22,5.928-base,BLACK)
                    t.panel(xp,-.211,5.199,.901,1.272,t.GLAZES[4])
                    sc.trim(xp,-.214,5.203,.993,1.332,BLACK,.067)
                box(d*.5,-.069,e-.039,d,.299,.128,BLACK)
                t.pipe(d-.258,e,r,-.122)
            # The pavement inclines quickly. Each bicycle stand has its own
            # two world-space foot points, avoiding a floating rigid row.
            for j in range(6):
                xp=5.878+j*1.331
                yp=-1.241
                u,v=xp-.442,xp+.442
                z0=footing.here(xp,yp)+.769
                for q1 in (u,v):
                    beam((q1,yp,footing.here(q1,yp)-.021),(q1,yp,z0),.036,t.LEAD)
                    cyl(q1,yp,footing.here(q1,yp)+.027,.082,.056,t.IRON)
                beam((u,yp,z0),(v,yp,z0),.036,t.LEAD)
            g=footing.here(5.802,-.508)
            box(5.808,-.509,g+.606,1.147,.573,1.293,t.M('28554B'))
            box(5.808,-.509,g+1.234,1.209,.614,.122,t.M('245145'))
            box(5.808,-.808,g+.65,.023,.019,1.041,BLACK)
        with frame(*L[2],0,atan2(L[3][1]-L[2][1],L[3][0]-L[2][0])):
            t.sidewall(dist(L[2],L[3]),e-.174,r,brick,1,base=3.92)
        setgroup('03 • Park Street | West','PS 71  /  U-plan clay roof and rooflights')
        corner_roof(w,length,e,r)

def service72(p,mini,r):
    x,y=p[0];L=t.local_coords(p)
    top=45.546
    with frame(x,y,0,atan2(p[1][1]-y,p[1][0]-x)):
        prism(L,mini,top-.128,t.M('9C6352','brick'))
        prism(L,top-.128,top,t.M('6E6763','slate'))
        for j in range(3):ms.skylight(-.24,3.444+j*2.782,top,1.461,1.718)
        with frame(1.128,0,top):rt.plant(5.10,6.452,r)
        for u,v in zip(L,L[1:]+L[:1]):
            a=dist(u,v)
            if a<1:continue
            with frame(*u,0,atan2(v[1]-u[1],v[0]-u[0])):
                box(a*.5,.038,top+.065,a,.147,.192,t.LEAD)
                if a>5.631 and min(u[1],v[1])>7.:
                    with frame(0,0,38.947):t.sidewall(a,6.295,r,t.SILL,1,0)
        for j in range(4):box(3.481,12.731+.18*j,top+.112,3.112,.046,.221,t.IRON)

def replace(i,p,z,mini,h,r,occupied):
    if i==REAR:
        setgroup('04 • Park Street | East','PS 72  /  rear club skylights · 483814487')
        service72(p,mini,r)
        return True
    if i not in DATA:return False
    num,B,H,d,col,profile,tone=DATA[i]
    if num==72:
        q=gg.ext(KTV);p=[q[2],p[1],p[2],q[3]]
        gg.remove_context(KTV)
    group='04 • Park Street | East' if num%2==0 else '03 • Park Street | West'
    setgroup(group,'PS %d  /  %s · %d'%(num,{66:'Ollie Quinn',67:'Yia Mass',68:'Guild',69:'Goldbrick House',70:'Finisterre',72:'Oriental Bistro + BBQ KTV'}[num],i))
    x,y=p[0];yaw=atan2(p[1][1]-y,p[1][0]-x)
    z=roadheight((x+p[1][0])*.5,(y+p[1][1])*.5)+.132
    L=t.local_coords(p);w=L[1][0];e=H-z
    m=t.M(col,'stone.parade')
    P=ch.cut(L,d,True)
    with frame(x,y,z,yaw):
        prism(ch.cut(P,2.385),mini-z,B,m)
        prism(ch.cut(P,2.393,True),mini-z,.083,t.SOOT)
        box(w*.5,-.041,-.226,w-.021,.571,.821,t.M('635B56','concrete'))
        prism(P,B-.078,e-.714,m)
        box(w*.5,.054,e-.356,w,.281,.772,m)
        sash_section(num,w,B,e,r,m)
        if num==66:quinn(w,B,r)
        if num==68:guild(w,B,r)
        if num==70:finisterre(w,B,r)
        if num==72:oriental(w,B,r)
        if num in (67,69):bar(w,B,r,num)
        entrance={66:.322,67:.375,69:.691,70:.413,72:.263}.get(num)
        if entrance:
            q=entrance*w
            base0=footing.here(q,-.365)
            top0={66:.25,67:.082,69:.185,70:.221,72:.328}[num]
            h=top0-base0
            count=ceil(h/.173)
            for j in range(count):
                box(q,-.302-j*.264,top0-.179-j*h/count,1.441,.423,.354,t.KERB)
    with frame(x,y,0,yaw):
        setgroup(group,'PS %d  /  measured roof lines  ·  %d'%(num,i))
        delta={70:.026,69:-.011,68:-.006}.get(num,0)
        ms.deck(w,d,H,(profile,tone,0),r,m,num,delta)
        if num in (67,69,66,68):
            for a,b in zip(profile,profile[1:]):
                if abs(a[1]-b[1])<.733 or num in (66,68) and a[0]>2:continue
                with frame(.5*delta*(a[0]+b[0]),0,0):
                    rt.pantiles(w,a,b,r,t.M(tone,'slate'))
        if num==68:
            for k in range(3):hips(2.13+3.729*k,.891,46.949,r)
            for j in range(2):ms.skylight(1.947+7.241*j,6.512,48.591,1.198,1.524)
        if num==66:
            for j in range(6):
                y0=6.143+j*1.593
                box(w*.5,y0,47.246,w-.132,.047,.094,t.LEAD)
            with frame(.666,4.89,47.273):rt.plant(w-1.419,9.864,r)
            for a,b,level in ((17.36,19.00,45.64),(19.,24.72,41.118)):
                S=ch.cut(ch.cut(L,b,True),a)
                prism(S,mini,level-.044,t.BRICK)
                prism(S,level-.044,level,t.LEAD)
            ms.skylight(1.361,22.919,41.118,1.243,1.884)
            with frame(3.243,24.725,35.86,pi):t.sidewall(3.171,5.201,r,m,1,base=0)
        if num==70:
            S=ch.cut(L,d)
            prism(S,mini,47.193,t.BRICK)
            prism(S,47.193,47.316,t.LEAD)
            for j in range(3):ms.skylight(1.754+2.413*j,2.392,49.602,1.044,.891)
        if num==72:
            for x0 in (1.429,6.601):ms.skylight(x0,6.026,51.863,.924,1.183)
        with frame(w+delta*d,d,z,pi):
            for k in range(3):
                x0=w*(k+.5)/3
                t.sash(x0,e-3.231,1.014,1.696,r,t.IVORY,front=False)
                if num in (67,68,69,70):t.sash(x0,e-6.276,1.051,1.964,r,t.IVORY,front=False)
            t.pipe(.238,e-.61,r,-.223)
        box(w*.5+delta*d,d,H-.641,w,.242,.164,t.IRON)
    if num==69:corner71()
    return True
