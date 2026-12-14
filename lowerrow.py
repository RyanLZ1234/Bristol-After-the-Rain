"""Park Row 62–68a. Measured in the frame of No 70 facing the Wills Building.
The four cadastral outlines have skewed party walls. A joint parapet bridges
the short returns of 68/68a. Heights in metres AOD unless inside a shop frame.
Later uses of the buildings, interior displays and mural details are inferred.
"""
from parkrow import *
import kit
TEAID,CENTRAL,CUPP,VINYL,CEDARS=186310098,186310152,186310103,377768961,186310056
PLATES={CEDARS:'60  ·  Cedars Express',TEAID:"62  ·  Jo's Tea",CENTRAL:"64 + 66  ·  Central",
        CUPP:"68a  ·  CUPP",VINYL:"68  ·  Astro Vinyl"}
ASH=t.M('28292F','render');DUSK=t.M('32333A','brick');NIGHT=t.M('17171B')
ROSE=t.M('BB4D79');JAM=t.M('EF7771');FOG=t.M('58636A','render')
CLEAR=t.M('DBE2D6');LEMON=t.M('E8BD55');ORANGE=t.M('F09329')
CLAY=t.M('8C4938','brick');RUSSET=t.M('834337','slate')
TURQ=t.M('278580');DEEP=t.M('214260');TAN=t.M('BE9157')
CHAR=t.M('3E4246','concrete');GUTTER=t.M('555754','metal')
def plot(i):
    gg.remove_context(i)
    inv=kit._stack[-1].inverted()
    return [(inv@Vector((*p,0)))[:2] for p in gg.ext(i)]
def tag(i,part=''):
    setgroup('05  /  Backstreets','Park Row  /  '+PLATES[i]+'  ·  '+str(i)+part)
def rim(a,b,z,c=LEAD,h=.181):
    d=dist(a,b)
    with at(a,b):
        box(d*.5,.053,z+.5*h,d,.13,h,CHAR)
        box(d*.5,.053,z+h,d+.013,.181,.06,c)
def stack(a,b,z,h,n,r,rendered=False):
    with at(a,b):
        w=.187+.312*n
        box(0,.064,z+h*.5,w,.453,h,MILK if rendered else CLAY)
        for dz in (h-.261,h-.133,h-.068):
            box(0,.064,z+dz,w+.076,.525,.071,t.SILL if rendered else t.BRICK)
        box(0,.064,z+h,w+.049,.506,.084,t.SOOT)
        for j in range(n):
            x=(j-(n-1)*.5)*.306
            ht=r.uniform(.281,.674)
            col=r.choice((CLAY,t.SOOT,t.BRICK,t.WOOD))
            cyl(x,.064,z+h+ht*.5,.131,ht,col,10,.088)
            cyl(x,.064,z+h+ht-.038,.112,.084,col,10)
            cyl(x,.064,z+h+ht+.005,.081,.012,NIGHT,10)
def blackout(x,z,w,h,c=ASH):
    # The upstairs openings here are boarded and painted the same colour as
    # the wall. Show its real reveal in relief, including a narrow drip edge.
    t.panel(x,-.011,z,w+.016,h+.012,NIGHT)
    box(x,-.032,z,w-.087,.05,h-.109,c)
    box(x,-.158,z-h*.5-.021,w+.131,.293,.079,NIGHT)
    box(x,-.107,z+h*.5+.024,w+.078,.165,.069,DUSK)
def flyer(x,z,k):
    col=[LEMON,DEEP,t.M('60344B')][k]; ink=[RED,LEMON,CLOUD][k]
    box(x,-.092,z,.893,.053,1.314,CLEAR)
    box(x,-.139,z,.817,.017,1.248,col)
    for j in range(6):
        a=pi*(j*.477+k*.36)
        beam((x+.184*sin(a),-.147,z+.293*cos(a)),(x+.184*sin(a),-.159,z+.293*cos(a)),
             .088+j*.007,[ROSE,BLACK,ink][(j+k)%3],12)
    for j in range(3):
        box(x+.017*(-1)**j,-.17,z-.388-j*.078,.581-j*.102,.015,.026,ink)
    label(['KARAOKE','SING','LIVE'][k],x,-.175,z+.452,.152,ink,font='Narrow',max_width=.692)
def blackbay(w,high,r):
    B=42.894 if high else 43.017
    H=(52.181 if high else 49.397)-B
    f=[(.263,.52,.736,.90),(.267,.512,.731,.905)] if high else [(.317,.816)]
    floors=[(3.592,1.898),(6.643,1.865)] if high else [(3.637,1.473)]
    with frame(0,0,B):
        for k,(s,h) in enumerate(floors):
            b=0 if not k else 5.957
            e=5.957 if high and k==0 else H
            openings=[(a*w,(1.062 if j<3 else .887) if high else 1.278,s,s+h) for j,a in enumerate(f[k])]
            if not k:
                b=2.764
            gg.reveal(w,b,e,openings,DUSK if not k else ASH,.352,-.182)
            for x,d,lo,hi in openings:blackout(x,s+h*.5,d,h)
        box(w*.5,-.153,H,w,.203,.098,NIGHT)
        for k in (.071,.535,.976):
            u=w*k
            box(u,-.226,5.244,.213,.174,.144,INK)
            beam((u,-.251,5.256),(u-.071,-.691,5.272),.021,IRON)
            box(u-.071,-.693,5.259,.306,.167,.101,BLACK)
            box(u-.071,-.694,5.204,.266,.154,.022,W)
        if high:
            box(w*.5,-.151,6.041,w,.096,.044,IRON)
            box(w*.5,-.162,3.605,w,.196,.084,INK)
            openings=[(.211*w,2.352,.726,2.176),(.481*w,1.097,.041,2.286),
                      (.707*w,1.694,.716,2.201),(.904*w,1.086,.047,2.234)]
        else:
            openings=[(.253*w,2.937,.727,2.477),(.544*w,1.433,.028,2.472),
                      (.764*w,1.176,.712,2.326),(.918*w,.979,.041,2.357)]
        gg.reveal(w,-.551,2.764,openings,ASH,.406,-.185)
        for j,(x,d,lo,hi) in enumerate(openings):
            if j%2:
                box(x,.158,(lo+hi)*.5,d,.281,hi-lo,BLACK)
                count=2 if j==1 else 1
                for k in range(count):
                    u=x+(k-(count-1)*.5)*(d/count)
                    sc.panel_door(u,-.057,lo,d/count-.021,hi-lo-.012,NIGHT)
                    if j==1 and not high:
                        t.panel(u,-.113,1.567,d*.386,.792,t.GLAZES[4])
                        sc.trim(u,-.117,1.567,d*.4,.811,IRON,.042)
                        box(u+(.239 if not k else -.239),-.164,1.253,.029,.083,.312,GOLD)
                av.steps(x,lo,d,-.204)
            else:
                t.panel(x,.004,(lo+hi)*.5,d+.016,hi-lo+.02,NIGHT if high else t.GLAZES[1])
                if high:flyer(x,1.484,0 if not j else 2)
                else:
                    if not j:
                        flyer(x-.635,1.657,1)
                        box(x,-.063,1.582,.093,.24,1.775,BLACK)
                    for k,c in enumerate([GREEN,ORANGE,ROSE]):
                        a=x+(.325+.344*k if not j else -.288+.322*k)
                        box(a,-.075,1.013,.206,.035,.131,c)
                    sc.trim(x,-.115,(lo+hi)*.5,d,hi-lo,INK,.076)
                box(x,-.132,lo,d+.125,.269,.075,BLACK)
        if not high:
            label('Central',w*.539,-.296,3.003,1.049,t.M('DBAC63','metal'),font='Sans',max_width=w*.413)
            box(w*.544,-.334,2.541,.096,.336,.185,WHITE)
            box(w-.29,-.214,1.244,.153,.053,.321,RED)
            for k in range(3):t.panel(w-.291,-.248,1.193+.048*k,.107,.012,PALE)
        else:
            box(.379*w,-.212,4.543,.799,.112,.411,FOG)
            sphere(w*.622,-.247,4.964,.126,.108,.148,PALE)
        for k in (.024,.979):
            cyl(w*k,-.263,2.907,.052,5.977,IRON,8)
            for j in range(3):cyl(w*k,-.263,1.06+1.881*j,.072,.064,IRON,9)
        sc.wire([(.052,-.264,3.149),(w*.319,-.281,3.07),(w*.665,-.316,3.141),(w,-.27,3.059)],.05,0,.012)
def central(P,r):
    tag(CENTRAL)
    a,b,c,d,e,f,g,h=P
    # Party wall direction is NOT perpendicular to the fascia. A transverse
    # roof break behind 66 follows the court, descending almost four metres.
    u=lane.mix(c,d,.492);v=lane.mix(e,f,.637)
    main=[a,b,f,g,h]
    middle=[b,c,u,v,f]
    rear=[u,d,e,v]
    for shape,top,col in [(main,51.673,ASH),(middle,48.608,ASH),(rear,45.187,CLAY)]:
        prism(shape,41.929,42.447,t.KERB)
        prism(ch.cut(shape,.654),42.43,top-.118,col)
        prism(shape,top-.153,top,CHAR)
        for s,t0 in zip(shape[1:],shape[2:]+shape[:1]):
            rim(s,t0,top,GUTTER,.198 if top>48 else .11)
    for i,(p,q) in enumerate([(a,b),(b,c)]):
        with at(p,q):
            w=dist(p,q)
            blackbay(w,i==0,r)
            H=51.673 if not i else 48.608
            box(w*.5,.427,(42.293+H)*.5,w,.585,H-42.293,ASH)
            # Short return inside the frontage at the oblique ends.
            for x in (.362,w-.131):box(x,.57,(42.293+H)*.5,.262,.662,H-42.293,ASH)
    with at(b,f):
        box(2.622,.211,51.974,5.311,.224,.647,t.M('8C8070','render'))
        for j in (1.94,2.456):
            box(j,.009,50.698,.297,.34,3.509,t.M('82796B','render'))
        for j in range(5):
            u0=1.749+j*.407
            z=49.542+.252*sin(j*.941)
            beam((u0,-.134,z),(u0+.056,-.148,z+.177),.283,t.SOOT,10)
            beam((u0,-.155,z),(u0+.056,-.169,z+.167),.229,t.IVORY,10)
    with at(g,h):
        for z in (47.277,50.431):
            t.sash(.832,z-.796,.796,1.353,r,t.IVORY,rows=2)
    # Raised ridge of a service strip and exhausts over the two-stage roof.
    with at(b,f):
        box(3.57,-3.788,48.802,5.064,1.152,.389,CHAR)
        box(3.57,-3.788,49.121,5.124,1.207,.271,GUTTER)
        for j in range(9):
            box(1.298+j*.555,-3.796,49.263,.038,1.22,.042,LEAD)
    for j,(x,y) in enumerate([(-23.479,3.861),(-21.281,6.224),(-18.846,4.516),(-11.724,6.222),(-9.277,8.751)]):
        z=[51.66,51.66,51.66,48.587,45.16][j]
        box(x,y,z+.169,1.078,.898,.383,GUTTER,.965)
        box(x,y,z+.399,1.158,.974,.113,t.SILL,.965)
        for k in range(2):
            cyl(x+.294*k-.144,y+.383*k-.193,z+.465,.184,.059,INK,10)
    for a,b in [(d,e),(e,v),(v,u)]:
        with at(a,b):
            w=dist(a,b)
            for j in range(2):t.sash(w*(.264+.466*j),43.366,.928,1.031,r,IRON,rows=2)
            with frame(.144,0,42.104):t.pipe(0,3.366,r)

def teabar(P,r):
    tag(TEAID)
    a,b,c,d=P
    w=dist(a,b)
    base=42.916
    p=lane.mix(a,b,.356);q=lane.mix(d,c,.353)
    for Q,h in [([a,p,q,d],[49.366,49.879,49.894,49.318]),([p,b,c,q],[49.879,48.327,48.151,49.894])]:
        lane.deck(Q,h,RUSSET,FOG,48.023)
    prism(ch.cut(P,1.282),41.843,48.074,FOG)
    lane.edge(p,q,49.905,RUSSET,.093)
    for x,y in [(a,d),(c,b)]:
        with at(x,y):
            w0=dist(x,y)
            box(.5*w0,.044,49.021,w0,.178,.811,CLAY)
            box(.5*w0,.041,49.462,w0+.04,.226,.108,t.SILL)
    stack(lane.mix(b,c,.422),c,49.133,.893,3,r)
    stack(lane.mix(b,c,.77),c,49.121,.488,5,r)
    with at(c,d):
        t.sash(1.656,46.181,1.171,1.429,r,W)
        t.sash(2.492,43.308,.834,1.589,r,W,rows=1)
        with frame(.183,0,42.117):t.pipe(0,6.817,r)
    with at(a,b),frame(0,0,base):
        sill=3.877;h=1.223
        gg.reveal(w,3.528,6.519,[(.523*w,.803,sill,sill+h)],FOG,.354)
        t.sash(w*.523,sill,.803,h,r,W,rows=1)
        box(w*.523,-.188,sill+h+.083,.926,.223,.141,WARM)
        box(w*.523,-.175,sill-.055,.862,.281,.102,t.SILL)
        box(w*.5,.484,4.852,w,.817,2.468,FOG)
        box(w*.5,-.062,6.518,w,.373,.108,LEAD)
        shell(w,1.774,2.668,.084,t.M('8A7358'),r,11.712)
        ms.opening(.154,w-.126,2.701,BLACK,4,(3,),.746,2.373,.061)
        for u in (.057,w-.102):
            box(u,-.112,1.499,.192,.336,3.682,FOG)
        for k in range(6):
            box(w*.5,-.258,2.759+k*.152,w-.098,.141,.144,CLEAR)
        label("JO'S  TEA",w*.697,-.352,3.055,.645,NIGHT,font='Roman',max_width=w*.572)
        box(w*.368,-.189,.356,w*.737,.115,.787,FOG)
        for j in range(8):
            for k in range(4):
                if (j+k)%2:box(.192+j*.172,-.259,.092+k*.178,.167,.048,.17,W)
        for k in range(12):box(1.605+k*.121,-.258,.342,.054,.068,.762,t.M('3C4B4E'))
        box(1.506,.756,.606,2.572,.847,1.196,OAK)
        box(1.505,.754,1.234,2.617,.904,.052,MILK)
        for j in range(6):drink(.406+j*.302,.473,1.263,j)
        menu(1.923,-.217,1.663,.882,1.005,LEMON,BLACK)
        menu(.694,.871,1.965,.771,.941,INK,PALE)
        av.steps(w-.621,.088,1.045,-.15)
        sc.wire([(.136,-.215,5.593),(w*.35,-.311,5.378),(w*.841,-.225,5.275)],.031,0,.015)
        box(w*.861,-.237,4.767,.223,.274,.282,DARK)
        box(w*.861,-.384,4.762,.189,.042,.217,WARM)
        t.pipe(.111,6.441,r,-.389)
def drink(x,y,z,k,scale=1.):
    h=scale*.161
    colour=(ORANGE,TEAL,ROSE,CREAM,CLAY,TAN)[k%6]
    cyl(x,y,z+h*.5,.038*scale,h,colour,12,.054*scale)
    cyl(x,y,z+h,.058*scale,.015*scale,CLOUD,12)
    beam((x,y,z+h),(x+.017*scale,y,z+h*1.533),.006*scale,BLACK,6)
    beam((x,y-.043*scale,z+h*.539),(x,y-.05*scale,z+h*.539),.023*scale,CLEAR,10)
    for j in range(4):
        sphere(x+(j-1.5)*.015*scale,y-.037*scale,z+.025*scale,.007*scale,.007*scale,.008*scale,NIGHT,5,3)
def menu(x,y,z,w,h,bg,ink):
    box(x,y,z,w,.029,h,bg)
    box(x,y-.021,z+h*.393,w*.535,.009,.063,ink)
    for j in range(2):
        x0=x+w*(j-.5)*.467
        for k in range(8):
            a=z+h*(.258-k*.084)
            box(x0-w*.056,y-.022,a,w*(.232+.05*cos(k+j)),.01,.017,ink)
            box(x0+w*.147,y-.023,a,w*.057,.01,.023,ink)
def board(x,y,ang,word,bg,ink):
    z=footing.here(x,y)
    with frame(x,y,z,ang):
        for s in (1,-1):
            with frame(0,0,.99,(s-1)*pi*.5,0,-.219):
                box(0,0,-.46,.611,.052,.817,bg)
                for side in (-1,1):box(side*.282,0,-.517,.049,.054,1.039,NIGHT)
                label(word,0,-.033,-.265,.151,ink,font='Sans',max_width=.441)
                for j in range(3):box(0,-.033,-.444-j*.074,.252-.042*j,.012,.023,ink)
                for j in (-1,1):box(0,-.034,-.711,.19,.023,.025,ink,j*.1)
        box(0,0,.989,.606,.087,.058,IRON)
def seat(x,y,ang):
    with frame(x,y,footing.here(x,y),ang):
        for s in (-1,1):
            beam((s*.211,.188,-.02),(s*.211,-.147,.831),.013,LEAD)
            beam((s*.211,-.241,-.02),(s*.211,.168,.49),.015,LEAD)
            beam((s*.211,.171,.473),(s*.211,-.211,.476),.016,LEAD)
        for k in range(5):
            box(0,.143-k*.078,.491,.457,.067,.027,SILVER)
            box(0,-.122+k*.021,.816-k*.047,.434,.022,.037,t.M('576563','metal'))
def room(w,h,d,mat0):
    # Leave the back angled to follow the party wall. Low casework closes
    # the skew behind the shop window where the doorway is inset.
    P=[(0,-.182),(w,-.182),(w+.541*d,d),(.541*d,d)]
    prism(P,-.904,.056,t.KERB)
    prism(P,.054,.078,OAK)
    prism(P,h-.046,h+.165,WARM)
    for k,(a,b) in enumerate(zip(P[1:],P[2:]+P[:1])):
        with at(a,b):
            d0=dist(a,b)
            box(d0*.5,.041,h*.5,d0,.109,h,mat0)
            box(d0*.5,.088,.156,d0,.121,.218,INK)
            if k==1:
                for j in range(8):
                    u=(j+.5)*d0/8
                    box(u,.122,h*.47,.063,.044,h-.466,OAK)
    for y in (1.164,2.881):
        u=.5*w+y*.541
        box(u,y,h-.092,w-.579,.11,.109,IRON)
        for k in range(4):
            x=u+(k-1.5)*.724
            cyl(x,y,h-.191,.067,.154,BLACK,10)
            cyl(x,y,h-.271,.054,.028,SHINE,9)
        shoplight(u,y,h-.207,w*.729,57.4)
def cupp(w,r):
    b=3.788;h=2.946
    room(w,h,4.259,t.M('707877'))
    col=t.M('202632');mauve=t.M('BC78AB')
    box(w*.5,-.127,b-.484,w,.374,1.008,MILK)
    box(w*.573,-.332,b-.44,w*.86,.165,.876,col)
    box(.292,-.227,1.698,.578,.369,4.092,PALE)
    for z in (.183,2.924,3.783):
        box(.277,-.299,z,.61,.302,.116,WARM)
    label('BUBBLE TEA  ·  ICED TEA  ·  COFFEE',w*.315,-.437,b-.574,.111,W,font='Narrow',max_width=1.397)
    def bubbles(x,y,z,size):
        label('C U P P',x,y,z,size,WHITE,font='Light')
        for k in range(13):
            a=tau*k/13
            if abs(sin(a))<.48:continue
            p=(x+size*1.347*cos(a),y,z+size*.816*sin(a))
            beam(p,(p[0]+size*.163*cos(a+.14),y,p[2]+size*.079*sin(a+.14)),size*.023,WARM,6)
    bubbles(w*.833,-.434,b-.467,.314)
    # Recessed door and a plate glass corner. The projecting return lets
    # the doorway stay inside the oblique lot.
    fit.glass_span((.595,-.162),(1.797,1.063),.094,h,INK)
    with frame(0,1.221,0):ms.opening(1.801,2.781,h,BLACK,1,(0,),0,2.346,.073)
    fit.glass_span((2.781,1.084),(2.781,-.134),.095,h,INK)
    ms.opening(2.773,w-.084,h,INK,1,(),.127,2.416,.084)
    for x in (.586,2.759,w-.04):box(x,-.157,h*.496,.076,.139,h,BLACK)
    for x1,x2 in [(.611,2.75),(2.771,w-.116)]:
        box((x1+x2)*.5,-.169,h-.187,x2-x1,.111,.048,BLACK)
    bubbles(w*.835,-.226,2.102,.291)
    t.vpoly([(2.656,.424),(4.008,.424),(4.008,1.676),(3.293,1.702),(2.917,1.172)],-.202,-.181,mauve)
    for j,s in enumerate(('TAIWANESE','CHICKEN')):
        label(s,3.398,-.224,1.536-.175*j,.176,W,font='Sans',max_width=1.013)
    beam((2.982,-.219,1.333),(2.952,-.226,1.197),.162,ORANGE,10)
    for k in range(6):
        a=k*pi/3
        sphere(2.942+.119*cos(a),-.238,1.293+.174*sin(a),.083,.024,.098,OCHRE,7,4)
    box(3.773,2.512,.578,2.445,.621,1.113,OAK)
    box(3.773,2.516,1.156,2.579,.714,.078,IVORY)
    for k in range(8):drink(2.825+k*.281,2.366,1.196,k,1.12)
    menu(3.722,3.991,2.108,1.526,1.107,col,PALE)
    with frame(1.207,.44,0,.795):
        menu(0,-.049,1.315,1.073,1.249,W,INK)
        for s in (-1,1):cyl(.366*s,-.048,2.387,.005,.928,IRON,5)
    for x,a in [(2.164,-.432),(3.272,.369)]:seat(x,-.969,a)
    with frame(2.702,-1.122,footing.here(2.702,-1.122)):
        cyl(0,0,.368,.042,.751,IRON)
        cyl(0,0,.722,.318,.044,DARK,16)
        cyl(0,0,.011,.202,.049,IRON,14)
        drink(.099,0,.748,4)
def build(z,r):
    with frame(0,0,-z):
        cedars(plot(CEDARS),Random(186310056))
        P=plot(TEAID);teabar(P,r)
        P=plot(CENTRAL);central(P,r)
        A=plot(CUPP);B=plot(VINYL)
        tag(CUPP)
        with at(A[2],A[1]),frame(0,0,42.963):cupp(dist(A[2],A[1]),r)
        tag(VINYL)
        with at(B[0],B[3]),frame(0,0,42.986):records(dist(B[0],B[3]),r)
        joint(A,B,r)

def album(x,y,z,s,idx):
    # Draw original, varicoloured sleeves. A record sits slightly off-centre.
    colours=(DEEP,OCHRE,WARM,TEAL,ROSE,INK,TAN,FOG,TURQ)
    col=colours[idx%9];ink=colours[(idx*2+2)%9]
    box(x,y,z,s,.015,s,col)
    if idx%3==0:
        beam((x,y-.009,z),(x,y-.022,z),.344*s,BLACK,12)
        beam((x,y-.023,z),(x,y-.029,z),.13*s,LEMON,8)
    elif idx%3==1:
        for j in range(4):
            box(x+.039*(j-1),y-.018,z+.163*s-.041*j,s*.466,.007,.028,ink)
    else:
        for j in (-1,1):
            with frame(x,y-.018,z,0,.271):
                box(.129*s*j,0,0,s*.215,.009,s*.598,ink)
    box(x,y-.018,z-.398*s,.573*s,.004,.023,CLEAR)
def bin_records(x,y,z,n,r):
    w=.384*n
    box(x,y,z+.37,w,.741,.742,t.WOOD)
    box(x,y,z+.761,w+.038,.787,.062,OAK)
    for j in range(n+1):
        box(x+(j-n*.5)*.384,y,z+.859,.026,.78,.188,OAK)
        if j==n:break
        u=x+(j+.5-n*.5)*.384
        for k in range(10):
            a=y-.301+k*.065
            with frame(u,a,z+.932,0,0,-.121):
                box(0,0,0,.326,.052,.286+r.random()*.037,r.choice((INK,CREAM,OCHRE,ROSE,TURQ)))
                if not k:album(0,-.037,0,.323,r.randrange(46))
        box(u,y-.404,z+.716,.244,.022,.071,CREAM)
        box(u,y-.417,z+.726,.145,.012,.018,INK)
def records(w,r):
    b=3.773;h=2.901
    room(w,h,4.299,t.M('594737'))
    box(w*.5,-.105,b-.422,w,.374,.867,MILK)
    box(w*.423,-.348,b-.459,w*.846,.151,.889,ORANGE)
    label('Astro Vinyl',w*.329,-.448,b-.448,.659,NIGHT,font='Brush',max_width=w*.547)
    x=w*.749;u=b-.456
    for j,(rad,m) in enumerate([(.313,NIGHT),(.278,INK),(.195,NIGHT),(.103,GREEN),(.017,TAN)]):
        beam((x,-.419-j*.009,u),(x,-.43-j*.009,u),rad,m,32)
    box(w-.149,-.18,1.926,.315,.477,4.006,CLOUD)
    box(w-.244,-.277,3.801,.479,.411,.132,WARM)
    # Door at the left, full-depth walk-in reveal at the right.
    for x in (.064,w*.598,w-.373):
        box(x,-.145,h*.483,.137,.182,h+.229,W)
        box(x,-.191,1.451,.086,.11,2.336,IRON if x>.5 else W)
    for xx,col in [(.197,W),(.763,IRON),(1.983,W)]:
        box(xx,-.114,h-.272,.104,.148,.511,col)
    ms.opening(1.129,w*.592,h,IRON,1,(),.068,2.288,.094)
    fit.glass_span((.154,-.14),(.811,1.099),.103,h,WHITE)
    with frame(0,1.263,0):ms.opening(.801,1.812,h,INK,1,(0,),0,2.292,.084)
    fit.glass_span((1.129,-.141),(1.821,1.125),.126,h,BLACK)
    fit.glass_span((w*.592,-.113),(w*.612,1.164),.104,h,BLACK)
    fit.glass_span((w-.357,-.127),(w-.327,1.049),.114,h,INK)
    with frame(0,1.258,0):ms.opening(w*.612,w-.306,h,INK,1,(0,),0,2.313,.088)
    box(1.884,-.223,2.518,.938,.046,.243,GREEN)
    label('COFFEE',1.884,-.252,2.521,.172,t.M('B2F0B6','glow'),font='Sans',max_width=.823)
    for x in (1.526,2.343):cyl(x,-.198,2.699,.008,.382,BLACK,6)
    for k in range(3):
        box(4.343,3.884,1.267+k*.418,3.613,.317,.053,OAK)
        for j in range(9):
            album(2.884+.366*j,3.771,1.46+k*.418,.328,r.randrange(252))
    bin_records(4.053,2.337,.074,5,r)
    for j in range(2):
        with frame(2.159+j*2.541,2.751,.074,1.066):bin_records(0,0,0,3,r)
    with frame(1.879,.454,.074):
        bin_records(.104,0,0,3,r)
        for k in range(4):album(-.293+.237*k,.317,1.399,.212,k+2)
        box(0,.314,1.271,1.096,.257,.057,fit.RAW)
    for x in (1.443,2.244):
        y=-.433
        z=footing.here(x,y)
        for k in range(4):
            a=tau*k/4
            beam((x+.218*cos(a),y+.218*sin(a),z),(x+.143*cos(a),y+.143*sin(a),z+.624),.021,SILVER,7)
        cyl(x,y,z+.659,.195,.073,TAN,14)
    board(.358,-.818,.408,'VINYL',INK,CLEAR)
    board(2.959,-1.109,-.477,'CAFE',LEMON,NIGHT)
    av.steps(.689,.081,1.033,-.255)
    av.steps(w*.729,.081,1.173,-.252)
class Paint:
    """Clip each coloured shape to the plaster, leaving the windows open.
    The work here is a new vector study of a wave and two riders, not an
    imported photograph. Front X and height are relative to the fascia."""
    def __init__(self,w,h,windows):
        self.strips=[]
        a=0.
        for cut in sorted({0.,h,*[v for x,d,l,t0 in windows for v in (l,t0)]}):
            if cut<=a:continue
            x0=0.
            for x,d,lo,hi in sorted(windows):
                if hi<=a or lo>=cut:continue
                self.strips.append((x0,x-d*.5,a,cut));x0=x+d*.5
            self.strips.append((x0,w,a,cut));a=cut
    def poly(self,points,colour,level):
        x,y=zip(*points)
        lx=min(x);rx=max(x);lo=min(y);hi=max(y)
        for l,r,b,u in self.strips:
            if l>=rx or r<=lx or b>=hi or u<=lo:continue
            q=points
            for j,cut,s in ((0,l,1),(0,r,-1),(1,b,1),(1,u,-1)):
                raw=q;q=[]
                for a,c in zip(raw,raw[1:]+raw[:1]):
                    if (a[j]-cut)*s>=0:q.append(a)
                    if (a[j]-cut)*(c[j]-cut)<0:
                        ratio=(cut-a[j])/(c[j]-a[j])
                        q.append((a[0]+(c[0]-a[0])*ratio,a[1]+(c[1]-a[1])*ratio))
                if len(q)<3:break
            if len(q)<3:continue
            area=sum(x[0]*y[1]-x[1]*y[0] for x,y in zip(q,q[1:]+q[:1]))
            if abs(area)<1e-6:continue
            if area<0:q.reverse()
            face([(x,-.157-level*.00064,z) for x,z in q],colour)
    def oval(self,x,z,w,h,a,c,n):
        self.poly([(x+cos(a)*w*cos(phi)-sin(a)*h*sin(phi),
                    z+sin(a)*w*cos(phi)+cos(a)*h*sin(phi)) for phi in np.arange(28)*(tau/28)],c,n)
    def brush(self,pts,width,c,n):
        for j,(a,b) in enumerate(zip(pts,pts[1:])):
            d=max(.0001,dist(a,b));u=(b[1]-a[1])/d;v=(a[0]-b[0])/d
            r=width[j] if isinstance(width,list) else width
            s=width[j+1] if isinstance(width,list) else width
            self.poly([(a[0]+u*r,a[1]+v*r),(b[0]+u*s,b[1]+v*s),
                       (b[0]-u*s,b[1]-v*s),(a[0]-u*r,a[1]-v*r)],c,n)
def wave(w,H,windows,r):
    p=Paint(w,H,windows)
    azure=t.M('517F96');sea=t.M('619B96');mint=t.M('A1C4AF')
    navy=t.M('273B59');pink=t.M('E4A69A');rust=t.M('AC5640')
    for k,c in enumerate((pink,t.M('DC9E79'),ORANGE,t.M('DC7644'),rust)):
        p.oval(4.785,2.893,1.978-.118*k,2.044-.207*k,.117,c,1+k)
    p.poly([(0,0),(2.056,.036),(.815,.844),(0,1.837)],rust,6)
    for k in range(18):
        p.oval(r.uniform(.062,1.245),r.uniform(.077,1.316),r.uniform(.042,.175),r.uniform(.077,.218),.96,WARM,7)
    # A breaking lip sweeps up the right-hand bay. Vary the width, spray and
    # stroke colour and let window reveals interrupt every individual stroke.
    for k in range(29):
        f=k/28
        ctrl=[(4.617+2.797*f,-.129),(6.987+1.941*f,1.539),
              (7.149+2.499*f,3.371),(5.831+.619*f,5.102),
              (4.856+.167*f,4.345)]
        def interp(q,u):
            while len(q)>1:q=[lane.mix(a,b,u) for a,b in zip(q,q[1:])]
            return q[0]
        pts=[interp(ctrl,min(1.,.0363*j+.046*f)) for j in range(27)]
        a=.127 if k<7 else r.uniform(.058,.171)
        p.brush(pts,[.006+a*(.42+.69*sin(pi*j/26)) for j in range(27)],
                r.choice([TURQ,sea,sea,azure,mint,navy,sea,WARM]),9+k*.347)
    for j in range(72):
        x=r.uniform(4.813,8.831)
        z=4.887-.282*(x-6.143)**2+r.uniform(.002,.743)
        p.oval(x,z,r.uniform(.034,.208),r.uniform(.026,.121),-.393,r.choice([mint,CLEAR,WARM,sea]),21+j%3)
    for k in range(7):
        p.brush([(1.421+k*.042,3.584),(2.846+k*.116,2.869),(3.24+.057*k,1.529),(2.747+k*.061,.367)],
                [.048,.081,.034,.016],r.choice((navy,azure,sea,W)),22+k)
    # Tiny board riders and a leaping fish are drawn independently.
    for x,z,s,angle in [(.796,4.43,.934,-.35),(3.461,4.28,.82,.199),(5.892,1.232,.79,-.848)]:
        def u(a,b):return x+s*(cos(angle)*a-sin(angle)*b),z+s*(sin(angle)*a+cos(angle)*b)
        for a,b in [([(-.3,-.454),(-.12,-.158),(.11,0),(.23,-.348)],.077),
                    ([(-.14,.217),(.085,.406),(.176,.595),(.371,.418)],.047),
                    ([(.036,.177),(-.253,.074),(-.298,.266)],.049)]:
            for j,c in enumerate((navy,TAN)):p.brush([u(*v) for v in a],b*(1.-.51*j),c,31+j)
        for j,c in enumerate((DEEP,r.choice([LEMON,RED,CLEAR]))):
            p.oval(*u(-.081,.112),(.119-.035*j)*s,(.302-.049*j)*s,angle+.379,c,33+j)
        p.oval(*u(.043,.487),s*.115,s*.143,angle,navy,35)
        p.oval(*u(.049,.471),s*.087,s*.087,angle,TAN,36)
        p.oval(*u(-.055,-.459),s*.494,s*.059,angle+.157,NIGHT,37)
        p.oval(*u(-.055,-.428),s*.472,s*.046,angle+.157,WARM,38)
    p.oval(8.141,1.371,.984,.233,-.571,CLOUD,35)
    p.poly([(8.514,1.158),(8.093,1.977),(8.077,1.232)],CLOUD,36)
    p.oval(7.765,1.557,.049,.036,-.571,INK,37)
def joint(A,B,r):
    a,b,c,d,e=A[2],B[3],B[2],B[1],A[3]
    P=[a,b,c,d,e]
    w=dist(a,b)
    base=46.736;H=52.855
    tag(VINYL,'  /  shared upper house')
    ground_wall=ch.cut(P,4.251)
    prism(ground_wall,41.998,base+.058,MILK)
    prism(P,base-.123,base+.071,MILK)
    prism(ch.cut(P,.277),base,H-.159,PAPER)
    prism(P,H-.192,H,t.M('403E42','concrete'))
    prism(P,41.399,42.59,t.KERB)
    for p,q in zip(P[1:],P[2:]+[a]):
        rim(p,q,H,t.SILL,.147)
    stack(lane.mix(e,a,.199),a,52.774,.487,4,r,True)
    stack(lane.mix(b,c,.519),c,52.685,.555,4,r)
    with at(a,b),frame(0,0,base):
        h=H-base
        lower=[(.177*w,1.093,.213,2.183),(.487*w,1.777,.153,2.249),(.783*w,1.125,.211,2.164)]
        upper=[(.177*w,1.036,3.208,4.997),(.487*w,1.087,3.191,4.982),(.783*w,1.062,3.179,4.986)]
        gg.reveal(w,-.017,2.746,lower,PAPER,.471)
        gg.reveal(w,2.746,h,upper,PAPER,.471)
        wave(w,h,lower+upper,r)
        for k,(x,d0,lo,hi) in enumerate(lower+upper):
            col=(WARM,t.M('CABBA7'),CREAM,CLAY,t.WOOD,DARK)[k]
            c0=(WARM,OCHRE,TEAL,DARK,t.WOOD,TEAL)[k]
            t.sash(x,lo,d0,hi-lo,r,col,rows=1)
            for s in (-1,1):
                a0=x+s*(d0*.5+.058)
                box(a0,-.21,(lo+hi)*.5,.101,.222,hi-lo+.158,c0)
                if k==1:
                    box(x+s*.506,-.091,(lo+hi)*.5,.088,.181,hi-lo,CREAM)
                    box(a0+s*.096,-.202,(lo+hi)*.5,.142,.213,hi-lo+.221,OCHRE)
                if k<3:
                    box(a0,-.189,hi+.09,.21,.22,.157,c0)
                    box(a0,-.22,hi+.123,.262,.282,.069,c0)
            for q0,depth,size in [(lo-.059,.376,.101),(hi+.087,.307,.131),(hi+.176,.361,.057)]:
                box(x,-.172,q0,d0+.384,depth,size,c0)
        for x in (.193,w-.158):
            for j in range(15):
                ww=.427 if j%2 else .313
                box(x,-.164,.163+j*.346,ww,.126,.314,CREAM if j<6 else t.M('A8AE95'))
        for j,(z,dep,s,c0) in enumerate([(0,.468,.095,CLEAR),(2.704,.353,.087,t.SILL),(5.36,.414,.101,FOG),
                                         (5.486,.455,.079,DARK),(6.131,.465,.121,t.SILL)]):
            box(w*.5,-.129,z,w,dep,s,c0)
        for x in (1.333,4.172,7.131):
            word='SURF' if x<2 else 'SKATE' if x<5 else 'SNOW'
            for j,colour in enumerate([t.M('962C34'),LEMON]):
                label(word,x-.058*j,-.251-j*.018,5.771+.02*j,.653-.044*j,colour,font='Italic',max_width=2.289)
        box(.231,-.281,2.176,.234,.116,.287,NIGHT)
        for j in range(2):sc.wire([(0,-.378,2.72+.157*j),(2.307,-.39,2.674+.13*j),(3.309,-.36,.746),(3.056,-.391,.016)],.049,.01,.016)
        for s in (-1,1):
            x=.057 if s==-1 else w-.094
            with frame(x,0,-3.669):t.pipe(0,h+3.902,r,-.346)
        box(w*.5,-.174,5.781,w,.112,.653,DEEP)
    for a0,b0 in [(c,d),(d,e)]:
        with at(a0,b0):
            d0=dist(a0,b0)
            for j in range(2):
                x=d0*(.243+j*.492)
                for level in (47.249,50.013):
                    with frame(0,-.098,0):
                        t.sash(x,level,.874,1.768,r,WARM,rows=2)
            with frame(.081,-.057,42.129):t.pipe(0,10.779,r)
    with at(b,c):
        wd=dist(b,c)
        for j in (.38,.664,.957):
            box(wd*j,-.157,51.655,.041,.116,2.457,IRON)
        box(wd*.5,-.089,52.449,wd,.158,.628,DEEP)
        label('SURF   SKATE   SNOW',wd*.422,-.194,52.442,.576,LEMON,font='Italic',max_width=wd*.754)
        for j in range(19):
            x=wd*(j+.517)/19
            t.panel(x,-.019,51.231,.388,1.897,TEAL if j%3 else AQUA)
            beam((x,-.038,51.752),(x+.153,-.052,50.712),.034,IVORY,6)
    with at(e,a):
        box(dist(a,e)*.5,-.065,51.034,dist(a,e),.161,2.609,t.M('9B9179','render'))
        label('S H A R K B I T E',dist(a,e)*.689,-.173,52.113,.369,DARK,font='Sans',max_width=3.91)
    box(-2.519,7.121,53.056,1.648,.856,.414,GUTTER,-.449)
    box(-2.519,7.121,53.329,1.768,.97,.149,t.GLAZES[2],-.449)
    cl.pipehead(-3.315,6.244,52.866)
def cedars(P,r):
    """Chamfered takeaway entrance with a second shopfront running downhill."""
    tag(CEDARS)
    d,c,b,a,e=P
    wall=t.M('DDD5BF','render')
    base=42.774
    soffit=45.431
    roof=[48.59+.46*(x+33.872-.551*y) for x,y in P]
    lane.deck(P,roof,t.M('82473A','slate'),wall,46.027)
    for (u,v),h,k in zip(zip(P,P[1:]+P[:1]),roof,roof[1:]+roof[:1]):
        beam((*u,h+.035),(*v,k+.035),.064,LEAD,8)
    for j in range(1,16):
        u=lane.mix(a,b,j/18)
        v=lane.mix(e,d,j/18)
        beam((*u,roof[3]+(roof[2]-roof[3])*j/18+.021),(*v,roof[4]+(roof[0]-roof[4])*j/18+.026),.028,t.M('984F3C','slate'),6)
    stack(lane.mix(c,d,.081),d,49.171,.883,1,r,True)
    stack(lane.mix(c,d,.315),d,49.21,.766,3,r,True)
    # The face to Park Row has no upper window. Cap the parapet across the
    # chamfer, stepped around the stack rather than making a false gable.
    for s,q in [(a,b),(b,c)]:
        with at(s,q):
            w=dist(s,q)
            if s==b:
                box(w*.5,-.038,47.732,w,.292,3.302,wall)
            else:
                gg.reveal(w,46.081,49.383,[(w*.5,.944,46.451,48.175)],wall,.301,-.184)
            for h in (48.568,49.37):
                box(w*.5,-.069,h,w,.339,.082,t.SILL if h>49 else WARM)
            box(w*.5,-.173,45.797,w,.353,.871,INK)
            label('CEDARS EXPRESS' if s==b else 'CEDARS',w*.5,-.369,45.874,.365,W,font='Roman',max_width=w*.913)
            label('FALAFEL   ·   WRAPS   ·   COFFEE',w*.5,-.371,45.557,.081,t.IVORY,font='Narrow',max_width=w*.839)
            box(w*.5,-.12,46.278,w,.397,.071,NIGHT)
            for x in (.097,w-.091):
                box(x,-.07,44.079,.216,.394,2.822,wall)
            if s==b:
                box(w*.5,-.117,42.831,w,.264,1.092,MILK)
                fit.glass_span((.181,-.061),(w-.192,-.061),43.33,soffit,DARK)
                box(w*.5,-.084,44.938,w-.357,.096,.049,INK)
                t.panel(w*.5,-.141,43.451,w-.355,.191,TURQ)
                box(w*.5,-.042,44.894,w-.371,.112,.08,GREEN)
                for x in (.232,w-.23):
                    box(x,-.102,44.274,.06,.167,2.064,GUTTER)
                for k in range(4):
                    box(.66+k*.491,.462,43.552,.462,.453,.612,OAK)
                box(1.39,.488,43.866,1.92,.642,.051,PALE)
                for k in range(5):drink(.696+.285*k,.362,43.898,k)
            else:
                with frame(0,-.033,0):t.sash(w*.5,46.451,.934,1.724,r,WARM,rows=1)
                box(w*.5,-.157,48.234,1.196,.293,.162,CREAM)
                box(w*.5,-.19,46.409,1.059,.376,.081,t.SILL)
                with frame(0,.437,base):
                    ms.opening(.192,w-.192,soffit-base,IRON,1,(0,),.058,2.145,.027)
                for x in (.134,w-.132):
                    box(x,.22,44.06,.184,.648,2.737,WARM)
                av.steps(w*.5,base+.035,w-.233,-.114)
    prism(P,soffit-.082,46.283,wall)
    prism(P,40.671,base+.033,t.KERB)
    prism(P,base+.034,base+.072,fit.RAW)
    with at(c,d):
        w=dist(c,d)
        box(w*.5,.111,44.307,w,.224,3.615,CLAY)
        for k in range(2):menu(1.118+k*1.927,-.017,44.857,1.706,.773,DARK,W)
    with at(d,e):
        w=dist(d,e)
        box(w*.5,.018,44.523,w,.169,5.833,wall)
        for j in (1,2):t.sash(w*j/3,45.361,.918,1.445,r,W,rows=2)
    with at(e,a):
        w=dist(e,a)
        h=48.598
        gg.reveal(w,45.493,h,[(x,1.216,46.633,47.951) for x in (2.887,5.386,7.749)],wall,.222,-.16)
        box(w*.5,-.107,h,w,.268,.097,t.SILL)
        gg.reveal(6.384,40.993,45.571,[(2.911,1.663,43.416,44.694)],wall,.287,-.137)
        box(5.401,-.164,43.827,1.154,.373,3.455,wall)
        t.sash(2.911,43.416,1.663,1.278,r,W,rows=2)
        for x in (2.887,5.386,7.749):
            t.sash(x,46.633,1.216,1.318,r,CREAM,rows=1)
            box(x,-.188,46.569,1.37,.421,.133,WARM)
        sc.panel_door(5.357,-.384,42.668,1.149,2.569,WARM)
        av.steps(5.357,42.682,1.249,-.379)
        box((6.374+w)*.5,-.045,42.544,w-6.359,.229,1.852,wall)
        fit.glass_span((6.391,-.142),(w-.155,-.142),43.446,45.543,INK)
        for j in (6.421,8.517,w-.181):
            box(j,-.167,44.419,.072,.129,2.164,IRON)
        # Stainless counter and an inclined glazed food display running back
        # from the side window. Each insert is a recessed tray with a lip.
        steel=t.M('8B918B','metal')
        box(8.406,.644,43.242,3.454,.985,.756,steel)
        box(8.401,.644,43.646,3.509,1.011,.087,SILVER)
        cols=(t.M('783C28'),t.M('738548'),OCHRE,CREAM,t.M('913F32'),TAN)
        for k in range(6):
            u=7.039+k*.541
            box(u,.525,43.688,.521,.527,.059,INK)
            box(u,.525,43.727,.486,.487,.041,steel)
            box(u,.525,43.748,.433,.431,.034,cols[k])
            for j in range(16):
                sphere(u+r.uniform(-.193,.193),r.uniform(.364,.711),43.789,.043,.045,r.uniform(.021,.067),cols[k],6,4)
            if k in (0,2,5):beam((u,.605,43.769),(u+.043,.831,43.985),.014,LEAD,6)
        for u in (6.711,8.427,10.132):
            beam((u,.155,43.633),(u,.296,44.196),.019,LEAD,8)
        face([(6.711,.155,43.649),(10.132,.155,43.649),(10.132,.296,44.196),(6.711,.296,44.196)],GLASS)
        box(8.42,.472,44.214,3.462,.445,.044,SILVER)
        box(8.42,.473,44.174,3.21,.087,.019,SHINE)
        for j in range(4):drink(9.21+.171*j,.429,44.239,j+3)
        box(7.36,.435,44.392,.65,.066,.291,PALE)
        label('FALAFEL',7.36,.386,44.418,.146,IRON,font='Narrow',max_width=.519)
        box(3.861,1.793,44.061,.167,2.956,2.857,wall)
        for k in range(4):
            box(4.039,1.428,43.439+.435*k,.421,1.86,.048,LEAD)
            for j in range(7):drink(4.128,.724+j*.248,43.463+.435*k,j+k)
        box(w-1.598,-.213,45.879,3.204,.214,.812,INK)
        label('CEDARS EXPRESS',w-1.793,-.341,45.956,.406,W,font='Roman',max_width=2.407)
        beam((w-.357,-.329,45.851),(w-.357,-.366,45.851),.289,WARM,18)
        label('Halal food',w-2.827,-.347,45.617,.095,PALE,font='Sans')
        # Moss on the old canvas, brass joints and an outer rail.
        l=4.186
        for j in range(26):
            x=l+(w-l)*(j+.5)/26
            h0=45.507;h1=44.896
            d=(w-l)/26
            face([(x-d*.5,-1.657,h1),(x+d*.5,-1.657,h1),
                  (x+d*.5,-.284,h0),(x-d*.5,-.284,h0)],r.choice([t.M('5C6048'),t.M('62604A'),t.M('555544')]))
        box((l+w)*.5,-1.652,44.807,w-l,.056,.192,DARK)
        box((l+w)*.5,-1.661,44.904,w-l,.093,.049,t.SILL)
        label('WRAPS  ·  FALAFEL  ·  SHAWARMA  ·  BAKLAWA  ·  TEA  ·  COFFEE',(l+w)*.5,-1.692,44.8,.119,W,font='Sans')
        for x in (l+.124,7.128,w-.088):
            beam((x,-.233,45.412),(x,-1.617,44.842),.027,LEAD)
            beam((x,-.202,44.497),(x,-1.633,44.845),.024,LEAD)
        box(w-1.573,-.18,47.457,2.137,.141,2.213,t.M('BD513C'))
        label('WhatRubbish',w-1.566,-.271,48.32,.236,WHITE,font='Sans')
        for j,word in enumerate(('Bristol’s','Waste','Recycling','Company')):
            label(word,w-2.04,-.264,47.843-.227*j,.194,W,font='Sans')
        box(w-1.051,-.257,47.272,.651,.11,1.141,t.M('438349'))
        for dz in (-.492,.551):
            box(w-1.046,-.293,47.272+dz,.749,.123,.096,GREEN)
        with frame(4.392,0,41.886):t.pipe(0,6.33,r,-.377)
        with frame(7.561,1.493,base+.082):menu(0,0,1.329,1.693,.913,INK,PALE)
    for i in (1,2):
        with frame(-32.317+1.017*i,.976+2.162*i,45.091):shoplight(0,0,0,1.857,79)
