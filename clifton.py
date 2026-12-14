"""East parade, 78–84. Mouldings, sash lights and hipped returns.
Coordinates on the street elevations are relative to the shop datum.
The roof section coordinates and cuts are in metres AOD.
"""
from kit import *
import terrace as t, great_george as gg, midstreet as ms, pitch
import avenue as av, shopcraft as sc, chambers as ch, college_blocks as cb
from random import Random
W=gg.W; CREAM=gg.CREAM; ACCENT=t.M('C4AC82','trim')
LIME=t.M('DACAAB','trim'); PALE=t.M('D7CCB7','trim')
DARK=t.M('8A775F','trim'); STONE=t.M('CAB391','stone.parade')
SHADOW=t.M('998E78','trim')
DATA={
186312041:(78,4.067,52.578,'CAB798',.452,2.264,1.674,1.061,.339),
186312030:(80,4.312,53.458,'DACBAD',.331,2.509,1.749,1.097,.428),
186312050:(82,4.107,54.332,'CFB683',.783,2.808,1.831,1.224,.396),
186312038:(84,4.336,54.814,'CEB991',.251,2.437,1.786,1.113,.489)}
SECTIONS={
78:([(.141,51.926),(3.764,54.819),(4.805,53.214),(12.982,53.167),(None,53.103)],
   ['9E583A','99553F','65656A','676469']),
80:([(.145,52.713),(3.776,56.017),(6.191,54.817),(9.461,54.582),(11.92,56.155),(None,52.414)],
   ['555359','5D5B5B','706960','514F52','4E4C50']),
82:([(.148,53.886),(3.598,56.463),(5.985,55.252),(7.748,54.115),(9.443,55.097),(11.946,56.434),(13.764,55.258),(14.524,51.137),(None,51.094)],
   ['A05D41','904E38','625754','60504B','9B573C','8A4E39','6B605C','6E776B']),
84:([(.137,54.117),(3.954,57.016),(5.644,56.215),(None,55.983)],
   ['5A5550','625759','666564'])}
def lantern(x,y,z,w,d,base):
    box(x,y,z+.031,w+.221,d+.236,.074,t.LEAD)
    box(x,y,z+.122,w,d,.203,base)
    for k in (-1,1):
        with frame(x,y+k*d*.25,z+.331,roll=-k*.241):
            box(0,0,0,w+.101,d*.517,.119,t.LEAD)
            for s in (-1,1):
                box(w*s*.25,0,.069,w*.5-.083,d*.5-.091,.041,t.GLAZES[2])
                box(w*s*.25,0,.099,.022,d*.511,.037,t.IVORY)
    for u in (-.5,0,.5):box(x+w*u,y,z+.237,.034,d,.112,t.SILL)
    box(x,y,z+.419+d*.061,w+.16,.067,.075,t.LEAD)
def pipehead(x,y,z):
    cyl(x,y,z+.329,.091,.681,t.LEAD,11)
    cyl(x,y,z+.659,.114,.065,t.IRON,11)
    cyl(x,y,z+.711,.131,.093,t.SILL,11,.061)
    box(x,y,z+.023,.419,.519,.058,t.LEAD)
def roof(num,L,H,r,m):
    w=L[1][0];sec,col=SECTIONS[num]
    a=pitch.Pitched(L,H,sec,m)
    if num==78:
        # The service court at the rear steps down in the middle only.
        a.profile=a.profile[:-1]
        a.roof(r,col,parapet=.159)
        for x in (w*.283,w*.742):a.dormer(x,1.058,1.413,1.221,r)
        # Narrow upstand alongside the raised flat and the lower slate strip.
        box(2.193,5.331,54.115,3.393,3.993,2.151,m)
        box(2.192,5.32,55.197,3.568,4.073,.079,t.M('A69C89','concrete'))
        for x in (.479,3.901):box(x,5.319,55.261,.127,4.103,.154,t.LEAD)
        cb.solar(1.354,4.336,55.22,2,2,1.433,1.112)
        for x in (1.024,2.133,3.311):
            box(x,6.743,55.372,.967,.766,.304,t.SILL)
            box(x,6.743,55.548,1.025,.825,.074,t.LEAD)
        for s,e,level in [(0,2.821,53.117),(2.821,5.557,49.434),(5.557,w,54.952)]:
            P=[a.plan(s,12.886),a.plan(e,12.886),a.plan(e,a.d),a.plan(s,a.d)]
            prism(P,48.771,level,m)
            prism(P,level,level+.046,t.M('696567','concrete'))
            for u in (s+.093,e-.096):
                beam((*a.plan(u,12.919),level+.106),(*a.plan(u,a.d),level+.1),.108,t.SILL,7)
        box(4.198,13.355,50.497,2.989,1.157,2.451,m)
        box(3.272,13.333,52.361,1.829,1.135,1.518,m)
        box(3.282,13.333,53.121,1.924,1.149,.104,t.LEAD)
        box(4.421,14.089,50.142,1.183,1.445,1.462,m)
        box(4.421,14.089,50.923,1.23,1.475,.132,t.LEAD)
        box(7.868,13.323,55.854,.935,1.756,1.859,t.BRICK)
        box(7.868,13.323,56.846,.993,1.882,.184,t.SILL)
        a.stack(w-.463,13.592,56.894,r,True,True)
        a.stack(.312,8.511,54.742,r,False)
        for i in range(2):
            a.light(2.038+i*2.974,10.058,1.117,1.84)
        for x,y in [(7.122,6.949),(2.349,8.285),(6.274,10.668)]:
            pipehead(*a.p(x,y))
    else:
        a.roof(r,col,parapet=.287 if num==80 else .163)
        if num==80:
            a.dormer(w*.503,.965,2.547,1.271,r,2)
            lantern(3.807,7.98,54.699,3.452,3.293,t.IVORY)
            for i in range(2):a.light(1.989+i*3.93,12.991,.916,1.201)
            a.stack(.393,3.918,56.765,r,True,False)
            a.stack(w-.315,10.959,56.542,r,True,True)
            for u,v in [(1.035,7.693),(6.664,9.443)]:
                pipehead(*a.p(u,v))
        elif num==82:
            # Paint on the dormer cheeks also returns around the window.
            red=t.M('994C33','trim')
            for x in (w*.185,w*.502,w*.818):
                y=.859
                a.dormer(x,y,1.454,1.263,r)
                with frame(*a.p(x,y,.049)):
                    for s in (-1,1):
                        box(.687*s,-.101,.618,.112,.076,1.243,red)
                        box(.732*s,.68,.673,.022,1.41,1.158,red)
                    box(0,-.217,1.258,1.605,.051,.125,red)
                    box(0,-.112,.028,1.528,.225,.092,red)
            # Green membrane on the inner valley, seen from the south-west.
            sheet=t.M('5A905E','concrete')
            for j in range(2,5):
                lo,hi=a.profile[j][0],a.profile[j+1][0]
                if j==4:hi=11.784
                n=13
                for k in range(n):
                    x0=.232+(w-.464)*k/n
                    x1=.232+(w-.464)*(k+1)/n
                    face([a.p(x0,lo,.117),a.p(x1,lo,.117),a.p(x1,hi,.117),a.p(x0,hi,.117)],sheet)
                    if k:beam(a.p(x0,lo,.119),a.p(x0,hi,.119),.014,t.M('687F65','trim'),5)
            for u in (.874,6.332):
                a.light(u,6.919,.87,1.016)
            # The lower gutter is broken by one central light.
            lantern(3.666,7.663,54.224,1.779,1.834,CREAM)
            a.stack(w-.324,3.524,57.292,r,True)
            a.stack(.311,10.794,56.912,r,False,True)
            box(2.82,14.977,51.211,4.512,.653,.132,t.M('69877F','metal'))
            for i in range(3):pipehead(.802+i*2.561,14.789,51.167)
        elif num==84:
            for k in (.195,.502,.806):
                a.dormer(w*k,.784,1.283,1.214,r)
            a.stack(.277,4.304,57.496,r,True,True)
            a.stack(w-.351,11.947,56.793,r,True)
            for j in range(3):
                a.light(1.684+2.349*j,7.711,1.236,1.541)
                a.light(1.688+2.338*j,11.878,.927,1.463)
            for q in range(1,18):
                x=q*w/18
                beam(a.p(x,5.65,.003),a.p(x,15.148,.003),.015,t.LEAD,5)
            for x in (.917,4.13,6.682):pipehead(*a.p(x,13.716))

def cap_curve(x,z,width,rise,y0,y1,thickness,c,n=21):
    # Segmental moulding with real spring ends, concentric fillets and soffit.
    rad=(width*width*.25+rise*rise)/(2*rise)
    a=atan2(width*.5,rad-rise)
    points=[]
    for i in range(n+1):
        angle=-a+2*a*i/n
        for R,y in ((rad,y0),(rad,y1),(rad+thickness,y1),(rad+thickness,y0)):
            points.append((x+R*sin(angle),y,z+rise-rad+R*cos(angle)))
    fs=[(0,3,2,1),tuple(4*n+i for i in range(4))]
    for j in range(n):
        for k in range(4):
            p=4*j+k;q=4*j+(k+1)%4
            fs.append((p,q,q+4,p+4))
    mesh(points,fs,c)
def bud(x,y,z,size,c,petals=7):
    for j in range(petals):
        a=j*2*pi/petals
        with frame(x,y,z,0,a):
            sphere(0,-.009,.432*size,.192*size,.254*size,.481*size,c,7,4)
    sphere(x,y-.016,z,.293*size,.324*size,.296*size,c,9,5)
def corbel(x,y,z,w,h,c):
    pts=[(0,0),(.98,0),(.97,.22),(.843,.34),(.618,.38),(.433,.71),(.297,.899),(.33,1),(0,1)]
    with frame(x,y,z,-pi/2):
        t.vpoly([(u*w,-v*h) for u,v in pts],-.396*w,.396*w,c)
        for a,r in ((.717,.129),(.273,.092)):
            beam((a*w,-w*.415,-(.227 if a>.5 else .814)*h),
                 (a*w,w*.415,-(.227 if a>.5 else .814)*h),r*w,PALE,10)
    box(x,y-w*.53,z-.013,w*1.041,w*1.092,.058,LIME)
def impost(w,z,hh,xs,ww,m,y0=-.154,y1=-.241):
    left=0
    for x in xs+[w+.5*ww]:
        right=x-ww*.5
        if right-left>.005:
            box((left+right)*.5,(y0+y1)*.5,z,right-left,abs(y0-y1)+.016,hh,m)
        left=x+.5*ww
def round_plate(x,b,ww,hh,top,r):
    # Plate sash behind the curved upper corners. The narrow glass rebate is
    # visible from the pavement on both sides of the street.
    head=b+hh; shoulder=head-(.121 if top else .208)
    rd=head-shoulder
    glass=r.choice(t.GLAZES)
    t.panel(x,-.011,b+hh*.5,ww+.019,hh+.025,t.INK)
    t.panel(x,-.022,b+hh*.5,ww-.116,hh-.124,glass)
    for s in (-1,1):
        a=x+s*ww*.5
        box(a-s*.047,-.067,(shoulder+b)*.5,.094,.103,shoulder-b,W)
        box(a+s*.068,-.172,(shoulder+b)*.5,.135,.123,shoulder-b+.009,LIME)
        box(a+s*.017,-.198,(shoulder+b)*.5,.047,.084,shoulder-b+.018,ACCENT)
        for k in range(9):
            aa=k*pi/18;ab=(k+1)*pi/18
            def p(theta,radius):return a+s*(cos(theta)*radius-rd),shoulder+sin(theta)*radius
            for lo,hi,y,col in [(rd-.082,rd,-.121,W),(rd,rd+.097,-.202,LIME),(rd+.097,rd+.133,-.217,ACCENT)]:
                t.vpoly([p(aa,lo),p(aa,hi),p(ab,hi),p(ab,lo)],y,-.047,col)
        t.vpoly([p(j*pi/18,rd+.131) for j in range(10)]+[(a+s*.131,head+.131)],-.169,-.017,STONE)
        box(a+s*.084,-.182,shoulder,.237,.176,.087,LIME)
        box(a+s*.091,-.193,shoulder-.078,.213,.159,.046,PALE)
        box(a-s*.07,-.121,b+.154,.023,.023,.081,t.BRASS)
    for dz,ht in [(.049,.091),(hh*.496,.081),(hh-.039,.079)]:
        box(x,-.073,b+dz,ww-(rd*2-.031 if dz>hh*.9 else .152),.097,ht,W)
    box(x,-.036,head-.177,ww-.166,.014,.171,t.VENETIAN)
    for k in range(4):box(x,-.047,head-.102-k*.043,ww-.178,.016,.014,t.SILL)
    box(x,-.174,b-.045,ww+.349,.311,.108,LIME)
    box(x,-.219,b-.118,ww+.269,.216,.062,ACCENT)
    t.vpoly([(x-.079,head-.097),(x+.079,head-.097),(x+.135,head+.253),(x-.135,head+.253)],-.284,-.092,LIME)
    box(x,-.24,head+.222,.307,.138,.067,PALE)
    for s in (-1,1):
        corbel(x+s*(ww*.5+.041),-.196,b-.148,.177,.238,ACCENT)
    if top:
        cap_curve(x,head+.141,ww+.394,.124,-.297,-.13,.082,LIME)
        cap_curve(x,head+.224,ww+.425,.128,-.331,-.132,.046,PALE)
    else:
        for dz,d,ht,col in [(.123,.264,.084,ACCENT),(.198,.326,.059,LIME),(.294,.393,.122,LIME)]:
            box(x,-d*.5,head+dz,ww+.456,d,ht,col)
        bud(x,-.344,head+.133,.103,PALE)
def fronts82(w,b,e,r,m,dim):
    a,h,u,ww,margin=dim
    xs=[margin+(i+.5)*(w-2*margin)/3 for i in range(3)]
    upper=e-1.667-u
    for top,(sill,height,lo,hi) in enumerate([(b+a,h,b,upper-.583),(upper,u,upper-.583,e)]):
        gg.reveal(w,lo,hi,[(x,ww,sill,sill+height) for x in xs],m)
        for x in xs:
            round_plate(x,sill,ww,height,top,r)
        impost(w,sill+height-(.121 if top else .208),.081,xs,ww,LIME)
        impost(w,sill+height-(.201 if top else .288),.039,xs,ww,ACCENT)
        box(w*.5,-.117,sill-.159,w,.183,.09,ACCENT)
        if top:
            box(w*.5,-.169,sill-.231,w,.243,.112,LIME)
            box(w*.5,-.141,sill-.313,w,.241,.036,SHADOW)
        for x in xs:
            for j in (-1,1):
                box(x+j*(.5*ww+.126),-.169,sill+.037,.077,.092,.053,t.SILL)
    x=w*.5
    z=b+a+h+.349
    cap_curve(x,z,ww+.554,.345,-.371,-.12,.109,LIME)
    cap_curve(x,z+.073,ww+.681,.368,-.465,-.127,.074,PALE)
    cap_curve(x,z+.159,ww+.634,.341,-.485,-.182,.035,ACCENT)
    bud(x,-.229,z+.126,.117,LIME)
    for s in (-1,1):
        for k in range(6):
            with frame(x+s*(.163+k*.081),-.166,z+.064+.011*k,0,s*(.713+.396*k)):
                sphere(0,0,.019,.044,.046,.093,LIME,8,4)
    ms.railcap(w,e,m)
    for x in (.181,w-.181):
        box(x,-.135,(e+b)*.5,.373,.23,e-b-.832,m)
        for xx in (x-.134,x+.134):box(xx,-.247,(e+b)*.5,.032,.067,e-b-.721,LIME)
        for k in range(15):
            box(x,-.253,b+.633+.491*k,.344,.021,.011,ACCENT)
        for k in (b+.577,e-.697):
            box(x,-.21,k,.413,.252,.141,PALE)
    for i in range(1,32):box(w*i/32,-.243,e-.606,.117,.179,.154,LIME)
    t.pipe(w-.069,e-.418,r,-.314)
    return xs
def standard(num,w,b,e,r,m,dim):
    first,h,u,ww,margin=dim
    xs=av.face_row(num,w,b,e,r,m,dim)
    for sill,ht in [(b+first,h),(e-1.184-u,u)]:
        for j,x in enumerate(xs):
            av.stonehead(x,sill+ht,ww,ACCENT if num==78 else m,False)
            for s in (-1,1):
                box(x+s*(.5*ww+.031),-.153,sill+ht*.5,.062,.039,ht+.071,m)
            if num==78 and ((j<2 and ht==h) or j==1):
                depth=.483 if j else .286
                box(x,-.033,sill+ht-.069-.5*depth,ww-.158,.006,depth,PALE)
                for k in range(round(depth/.042)):
                    box(x,-.04,sill+ht-.073-k*.042,ww-.187,.012,.017,t.IVORY)
            if num==80 and ht==h:
                box(x,-.188,sill-.103,ww+.194,.246,.086,LIME)
        if num in (80,84) and ht==u:
            box(w*.5,-.147,sill-.089,w,.297,.133,LIME)
            box(w*.5,-.134,sill-.193,w,.231,.051,ACCENT)
    rng=Random(num*7)
    for k in range(9):
        av.rain_marks((k+.541)*w/9,b,e-.61,rng,rng.uniform(.58,1.866))
    for k in range(1,8):box(w*k/8,-.126,e-.211,.034,.177,.218,SHADOW)
    return xs

def backs(num,w,e,b,r,m,L,z):
    u,v=L[2:4]
    width=dist(u,v)
    with frame(*u,0,atan2(v[1]-u[1],v[0]-u[0])):
        if num in (80,84):
            av.rear(width,e,b,r,m,num)
        else:
            # Service doors looking out over the returns on Park Row.
            sill=(47.202 if num==78 else 48.201)-z
            for j in range(3):
                x=(j+.501)*width/3
                for dz in (0,-3.187):
                    t.sash(x,sill+dz,1.072,1.703,r,t.IVORY,rows=2)
                if num==78 and j!=1:
                    t.sash(x,sill+3.541,1.026,1.496,r,W,rows=2)
            for x in (.172,width-.213):
                t.pipe(x,(51.034 if num==82 else 53.19)-z,r,-.223)
            if num==82:box(width*.5,-.108,51.078-z,width,.228,.141,t.LEAD)
def replace(i,p,z,mini,h,r,occupied):
    if i not in DATA:return False
    import clifton_shops as ground
    num,b,H,colour,*dim=DATA[i]
    X,Y=p[0];U,V=p[1];A=atan2(V-Y,U-X)
    L=t.local_coords(p);w=L[1][0];e=H-z
    group='04 • Park Street | East'
    title='PS %d  /  %s  ·  %d'%(num,t.TERRACE[i][2],i)
    m=t.M(colour,'stone.parade')
    with frame(X,Y,z,A):
        setgroup(group,title)
        prism(L,mini-z,-.415,t.KERB)
        prism(ch.cut(L,ground.DEPTH[num]),-.426,b,m)
        if num in (78,82):
            level=(48.879 if num==78 else 50.997)-z
            prism(L,b-.018,level,m)
            prism(ch.cut(L,12.916 if num==78 else 13.813,True),level-.027,e-1.013,m)
        else:
            prism(L,b-.018,e-1.011,m)
        box(w*.5,.074,e-.531,w,.251,1.098,m)
        if num==82:fronts82(w,b,e,r,m,dim)
        else:standard(num,w,b,e,r,m,dim)
        backs(num,w,e,b,r,m,L,z)
        setgroup(group,title+' · ground')
        ground.shop(num,w,b,r)
    with frame(X,Y,0,A):
        setgroup(group,title+' · roof')
        roof(num,L,H,r,m)
    return True
