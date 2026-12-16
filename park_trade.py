"""Park Street west, a pair of different shop bays below the same sash line.
Based on the September 2025 view. Profiles, fixings and lettering are
reconstructions. Local z is the centre of this unit, not the uphill step.
"""
from kit import box,cyl,beam,frame,face,mesh,label,sphere
import shopcraft as sc
import terrace as t
from math import pi,cos,sin,ceil,hypot
from random import Random
from footing import here

def curved(points,width,colour,n=7):
    for a,b in zip(points,points[1:]):
        if sum((u-v)**2 for u,v in zip(a,b))>1.e-9:beam(a,b,width,colour,n)

def vent(x,z,width,y,m):
    h=.171
    box(x,y,z,width,.026,h,sc.INK)
    sc.trim(x,y-.016,z,width+.035,h+.027,m,.016)
    count=max(3,round(width/.021))
    for i in range(count):
        box(x+(i+.5-count/2)*(width-.014)/count,y-.024,z,.006,.008,h,t.LEAD if i%5!=3 else t.IRON)
    for dz in (-.056,-.02,.016,.052):
        box(x,y-.029,z+dz,width,.009,.006,t.IRON)

def hook(x,y,z,c):
    box(x,y+.033,z,.087,.091,.127,c)
    curved([(x,y-.005,z-.038),(x,y-.126,z-.089),(x,y-.211,z-.027),(x,y-.21,z+.034),(x,y-.177,z+.052)],.009,c)

def pair(x,y,z,wide=.241):
    light=t.M('CFCCBC','paint')
    box(x,y+.023,z,wide+.013,.091,.24,sc.DUST)
    box(x,y-.028,z,wide,.022,.215,light)
    box(x,y-.043,z-.054,.79*wide,.017,.045,t.M('A74135'))
    for i in (-1,1):
        beam((x+i*(wide/2-.031),y-.053,z+.07),(x+i*(wide/2-.031),y-.064,z+.07),.005,t.IRON)
    box(x,y-.038,z+.028,.71*wide,.01,.055,t.IVORY)

def turn(x,y,z,rad,start,end,wire):
    curved([(x+rad*cos(start+t*(end-start)/16),y,z+rad*sin(start+t*(end-start)/16)) for t in range(17)],wire,sc.CABLE)

def drape(x,z,x1,z1,low,y,wire,offset=0):
    n=max(10,int(abs(x1-x)*5))
    v=[]
    for j in range(n+1):
        f=j/n
        v.append((x*(1-f)+x1*f,y-.015*sin(pi*f),z*(1-f)+z1*f-4*low*f*(1-f)+offset))
    curved(v,wire,sc.CABLE,6)
    for a,b,c in (v[0],v[-1]):
        box(a,.5*(b-.135),c,.031,abs(b+.135),.04,t.IRON)

def services(w,b,h,num):
    # One set of clips and downleads for the whole shop. Stop under
    # the sills rather than sending black lines through the openings.
    if num==63:
        a=w-.348
        bends=[(.123,5.035),(1.628,5.158),(3.156,5.10),(4.442,5.16),(5.899,5.123),(a,5.158)]
        for (u,v),(x,z),fall in zip(bends,bends[1:],(.095,.083,.043,.077,.058)):
            drape(u,v,x,z,fall,-.211,.011)
        curved([(a,-.212,5.158),(a+.05,-.221,5.21),(a+.054,-.223,h-.856),(a+.078,-.36,h-.59)],.014,sc.CABLE)
        for j in range(5):box(a+.051,-.175,5.517+j*1.454,.051,.112,.037,t.IRON)
        for i,(sag,r) in enumerate(((.099,.013),(.16,.009),(.204,.006))):
            d=.024*i
            drape(.19,b+.384,w*.61,b+.467,sag,-.208-d,r,-d)
            drape(w*.61,b+.467,w-.516,b+.516,sag*.71,-.213-d,r,-d)
        curved([(a,-.211,5.182),(a,-.245,4.567),(a-.062,-.246,4.515),(w-.625,-.218,4.47)],.012,sc.CABLE)
        turn(a-.113,-.226,4.454,.103,-pi*.63,pi*.993,.009)
        pair(w-.642,-.217,4.548,.206)
        box(w-.304,-.201,4.271,.19,.132,.296,t.LEAD)
        box(w-.303,-.272,4.272,.181,.023,.276,sc.DUST)
        hook(.46,-.216,4.766,t.IRON)
    elif num==61:
        pair(2.122,-.215,b+.304)
        pair(w-2.561,-.222,b+.263,.274)
        r=Random(61003)
        for x in (.512,1.824,2.459,4.717,6.12,w-.363):
            u=x+r.uniform(-.05,.08)
            z=b+.251+r.uniform(.012,.142)
            beam((u,-.143,z),(u,-.156,z),.018,t.M('857158','trim'),7)
            beam((u,-.155,z),(u,-.168,z),.006,t.IRON,8)
        drape(w-.37,b+.323,w-.151,b+.514,.146,-.235,.012)
    elif num in (55,57):
        for x in (.69,w-.768):
            beam((x,-.231,b+.171),(x,-.981,b+.384),.017,t.IRON)
            box(x,-.216,b+.174,.124,.16,.084,t.IRON)
            with frame(x,-.953,b+.377,0,0,-.337):
                box(0,0,0,.305,.177,.087,t.IRON)
                box(0,0,-.052,.267,.142,.024,t.IVORY)
    elif num==59:
        hook(.352,-.219,b+.39,t.IRON)
        drape(.345,b+.337,w-.226,b+.266,.12,-.204,.009)
    elif num==65:
        drape(.153,b+.253,w-.277,b+.221,.142,-.235,.011)
        hook(w-.263,-.217,b+.261,t.IRON)

def threshold(left,right,deep,nominal,join,trans):
    """Cut the apron in levels counted from the uphill corner. The last
    tread buries into the actual surveyed pavement at its lower edge."""
    x=(left+right)/2;w=right-left
    kerb=t.M('988D7A','stone')
    high=max(here(i,-.405) for i in (left,x,right))
    mid=here(x,-.456)
    z0=max(nominal,high+.018)
    n=max(1,ceil((z0-mid)/.168))
    lift=(z0-mid)/n
    for j in range(n):
        z=z0-j*lift
        y= -.344-.269*j
        start=deep+.035 if j==0 else y+.263
        box(x,.5*(y+start),.5*(z-.616),w+.036,start-y,z+.616,kerb)
        box(x,y+.036,z-.027,w+.013,.096,.05,t.SILL)
        box(x,y-.006,z-.058,w-.014,.008,.012,sc.INK)
    for a in (left,right):
        box(a,(deep-.263)/2,trans/2-.082,.114,deep+.324,trans+.315,join)
        box(a,-.274,trans/2-.073,.155,.155,trans+.392,join)
    t.panel(x,deep,(z0+trans)/2,w,trans-z0,sc.GLASS)
    sc.trim(x,deep-.043,(z0+trans)/2,w-.042,trans-z0,join,.069)
    box(x,deep-.076,z0+.095,w,.05,.172,join)
    box(x,deep-.053,trans-.053,w,.075,.116,join)
    hnd=x+w*.327
    beam((hnd,deep-.145,z0+.745),(hnd,deep-.145,z0+1.207),.016,t.LEAD)
    for q in (z0+.776,z0+1.179):beam((hnd,deep-.145,q),(hnd,deep-.049,q),.016,t.LEAD)
    box(x,(deep-.113)/2,trans+.038,w,deep+.336,.076,join)
    return z0

def square(x,z,w,h,y,m):
    box(x,y,z,w,.032,h,m)
    sc.trim(x,y-.019,z,w+.007,h+.01,t.LEAD,.013)

def fan(a,d,height,m):
    # The metal fan is a separate insert inside a rectangular transom.
    # Two concentric rails and short radial bars, with the centre clear.
    x=(a+d)*.5
    trans=height-1.194
    w=d-a
    rx=w*.491;rz=height-.078-trans
    t.panel(x,-.166,(height+.324)/2,w,height-.324,sc.GLASS)
    sc.trim(x,-.219,(height+.328)/2,w+.018,height-.308,m,.063)
    box(x,-.224,trans,w,.132,.077,m)
    for offset in (-.231,.231):
        box(x+offset*w,-.207,(trans+.321)/2,.04,.067,trans-.321,m)
    # Darkened sheet above the decorative light.
    for j in range(32):
        a0=pi*j/32.;a1=pi*(j+1)/32
        u=x+rx*cos(a0);v=x+rx*cos(a1)
        face([(v,-.198,trans+rz*sin(a1)),(u,-.198,trans+rz*sin(a0)),(u,-.198,height),(v,-.198,height)],m)
    for k in (.395,.746,.983):
        curved([(x+rx*k*cos(i*pi/36),-.253,trans+rz*k*sin(i*pi/36)) for i in range(37)],.022 if k==.983 else .012,m)
    for i in range(1,16):
        c=i*pi/16
        L=.395 if i%2==0 or i==1 else .746
        beam((x+rx*L*cos(c),-.248,trans+rz*L*sin(c)),(x+rx*.984*cos(c),-.248,trans+rz*.984*sin(c)),.011,m,6)
    box(x,-.124,-.11,w,.299,1.132,m)
    box(x,-.198,.445,w+.034,.215,.069,t.M('46463F','metal'))
    box(x,-.273,.365,w-.065,.056,.05,t.LEAD)
    vent(x,.154,w*.36,-.28,m)

def rip(w,b,r):
    import midstreet as ms
    ink=t.M('242928','metal');sand=t.M('C6B291','trim')
    h=sc.casing(w,b,sand,t.M('E3DCCD'),.994)
    right=w-1.748;left=.266;centre=(right+left)/2
    for u in (left-.055,centre,right,w-.231):
        box(u,-.236,h*.5-.217,.19,.306,h+.569,sand)
        box(u,-.288,.051,.216,.243,1.147,t.M('9D8E7A','trim'))
        box(u,-.303,.65,.218,.222,.097,sand)
        for k in range(9):
            box(u,-.393,.751+k*.315,.192,.017,.008,t.M('8C7F70','trim'))
        for k in range(3):box(u,-.236,h-.21+k*.06,.219+.036*k,.346+.027*k,.059,sand)
    fan(left+.033,centre-.078,h-.054,ink)
    fan(centre+.078,right-.083,h-.054,ink)
    a=right+.106;d=w-.3
    z=threshold(a,d,.234,.251,ink,2.658)
    t.panel((a+d)/2,-.16,(2.658+h)/2,d-a,h-2.658,sc.GLASS)
    sc.trim((a+d)/2,-.228,(2.658+h)/2,d-a,h-2.658,ink,.066)
    for j in range(1,5):box(a+(d-a)*j/5,-.223,(2.658+h)/2,.031,.088,h-2.658,ink)
    square((a+d)/2,2.577,.401,.158,-.293,ink)
    label('61',(a+d)/2,-.328,2.577,.143,t.IVORY,font='Roman')
    # Hand-set fascia. A small raised red wave and a double-faced bracket.
    curve=[(-.412,-.121),(-.313,-.044),(-.138,.085),(.018,.151),(.234,.174),(.37,.137),(.207,.121),(.126,.047),(.134,-.02),(.22,-.089),(.312,-.094),(.16,-.159),(-.015,-.138),(-.135,-.082),(-.274,-.081)]
    with frame(w*.336,-.454,b-.528):
        t.vpoly(curve,-.028,.036,t.M('BC3732'))
    label('RIP CURL',w*.566,-.457,b-.511,.604,sc.INK,font='Italic',max_width=w*.361,outline=.0021)
    for u in (.713,w-.701):
        beam((u,-.34,b+.012),(u,-.873,b+.036),.017,ink)
        box(u,-.821,b+.034,.342,.144,.063,ink)
        box(u,-.844,b-.002,.287,.094,.018,t.WHITE)
    with frame(w-.16,-.781,3.517,pi/2):
        box(0,0,0,.685,.085,.724,ink)
        for dz in (-.277,.277):
            beam((.312,0,dz),(.529,0,dz),.024,ink)
            box(.516,0,dz,.116,.113,.132,t.LEAD)
        for turn in (0,pi):
            with frame(0,0,0,turn):
                label('RIP',0,-.06,.104,.213,t.IVORY,font='Italic',max_width=.543)
                label('CURL',0,-.06,-.112,.202,t.IVORY,font='Italic',max_width=.542)
    for u in (1.604,4.539):ms.rack(u,.341,sc.INK,1.531)

def paper(w,b,r):
    from mid_shops import books
    cream=t.M('D7D4C6');navy=t.M('263753');blue=t.M('30528B');red=t.M('BD3B34')
    h=sc.casing(w,b,cream,t.M('D6CFC0'),.958)
    a=w*.326-.587;d=a+1.174
    end=w-1.338
    tr=2.501
    # A short return set into the recess, and a second, narrow upper-floor door.
    threshold(a,d,.267,.198,cream,tr)
    for j,(l,u) in enumerate([(.2,a-.049),(d+.042,end)]):
        x=(l+u)/2;span=u-l
        t.panel(x,-.154,(h+.438)/2,span,h-.438,sc.GLASS)
        sc.trim(x,-.202,(h+.438)/2,span+.021,h-.438,cream,.058)
        box(x,-.165,-.065,span,.285,1.175,navy)
        box(x,-.17,.513,span,.352,.061,cream)
        box(x,-.239,.565,span,.1,.04,navy)
        box(x,-.225,tr,span,.096,.092,cream)
        if j:
            box(x,-.205,(tr+.514)/2,.036,.062,tr-.514,cream)
            box(x,-.217,(h+tr)/2,.052,.062,h-tr,cream)
        vent(x,.256,.446 if j else .345,-.315,navy)
    for x in (.172,end,w-.146):
        box(x,-.25,h/2-.151,.191,.307,h+.388,cream)
        box(x,-.248,.024,.224,.372,1.02,navy)
        box(x,-.275,.513,.212,.326,.082,cream)
    box((a+d)/2,-.181,(tr+h)/2,d-a,.135,h-tr,navy)
    label('ENTRANCE',(a+d)/2,-.261,tr+.215,.115,t.IVORY,font='Sans')
    low=max(here(w-.352,-.41)+.064,.271)
    ux=(end+w-.12)*.5
    sc.panel_door(ux,-.162,low,w-end-.331,2.254,navy)
    box(ux,-.176,low*.5-.294,w-end-.115,.527,low+.588,t.KERB)
    box(ux,-.108,(low+2.254+h)/2,w-end-.115,.21,h-2.254-low,cream)
    label('63',ux,-.243,low+2.096,.186,t.WHITE,font='Roman')
    # Weathered projection mouldings, vinyl set directly on the sign tray.
    for x in (.122,w*.475,w-.103):
        for dz in (.162,.752):beam((x,-.409,b-dz),(x,-.449,b-dz),.009,t.LEAD,6)
        box(x,-.424,b-.462,.006,.009,.732,t.M('ACAB9F'))
    label('63',.439,-.451,b-.29,.279,red,font='Sans')
    label('stationery',w*.281,-.452,b-.325,.532,blue,font='Sans',max_width=2.612)
    label('W O R L D',w*.292,-.453,b-.684,.342,blue,font='Sans',max_width=2.013)
    box(w*.488,-.442,b-.469,.012,.015,.623,blue)
    for j,words in enumerate(('PAPER   /   PENS   /   ART MATERIALS','PRINTING    •    COPYING','STATIONERY   &   OFFICE SUPPLIES')):
        label(words,w*.712,-.449,b-.264-j*.183,.138 if j!=1 else .157,navy,font='Sans',max_width=3.009)
    books(r,1.031,1.081,sc.INK,display=2)
    books(r,(d+end)/2,2.788,sc.INK,display=4)

def window_shop(w,b,num,r,fall):
    if num==61:rip(w,b,r)
    else:paper(w,b,r)


def lower_east(w,b,h,num):
    # Return cables below the lowest sill, just off the plaster face.
    # The existing cast downpipe occupies x=.131 all the way to the roof.
    if num==34:
        z=4.814
        t0=t.M('DBD5C5','render')
        box(.5*w,-.146,.5*(z+b)-.025,w-.08,.018,z-b-.131,t0)
        box(.5*w,-.179,z-.141,w-.06,.108,.041,t.M('DBD6CB','trim'))
        x=.362
        for i,(y,r) in enumerate(((-.213,.012),(-.239,.008),(-.206,.006),(-.263,.008))):
            a=x+i*.021
            v=b+.423-i*.029
            drape(a,v,1.762,v+.093,.139+i*.024,y,r)
            drape(1.762,v+.093,4.743,v-.01,.214-i*.018,y,r)
            drape(4.743,v-.01,w-.23,v-.046,.163+i*.021,y,r)
        turn(.6,-.242,b+.387,.188,-pi*.51,pi*1.42,.013)
        turn(.594,-.237,b+.388,.15,-pi*.47,pi*1.254,.009)
        pair(.607,-.215,b+.335,.193)
        hook(w-.261,-.211,b+.361,t.IRON)
        pair(w-.496,-.237,b+.438,.214)
        box(w-.496,-.298,b+.507,.206,.049,.066,t.M('E7C234'))
        box(.5*w,-.206,z-.156,w-.035,.146,.063,t.M('D5CFBD','trim'))
        box(.5*w,-.173,z-.228,w-.043,.109,.079,t.M('E7E2D4','trim'))
    elif num==32:
        u=.362
        for a,v in [((u,-.213,b+.129),(u,-.18,h-.217)),
                    ((w-.164,-.186,b+.201),(w-.234,-.196,b+1.012))]:
            beam(a,v,.011,sc.CABLE,6)
        drape(.14,b+.292,w*.29,b+.206,.063,-.195,.007)
        for j in range(5):box(u,-.155,b+.486+j*1.643,.05,.117,.038,t.IRON)
        hook(.388,-.196,b+.576,t.IRON)
        import avenue
        for j in range(3):
            u=(.188+.312*j)*w
            avenue.swan(u,b+.106)
            drape(u-.42,b+.157,u,b+.109,.056,-.186,.007)
        # One narrow old service cut below the left reveal. No full-width band.
        points=[(.384,h-.58),(.573,h-1.632),(.523,h-1.791),(.672,h-2.546),
                (.418,h-3.617),(.512,h-3.85),(.484,h-4.886),(.883,h-4.944)]
        for (x,z),(x1,z1) in zip(points,points[1:]):
            face([(x,-.143,z),(x1,-.143,z1),(x1+.022,-.143,z1),(x+.028,-.143,z)],t.M('B1AA99','render'))
