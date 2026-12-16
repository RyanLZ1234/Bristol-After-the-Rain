"""Frogmore Street, 1–3. Central Chambers' southern return.
Local +x runs from the stair towards Orchard Street, +y into the house.
See the bridge survey notes in road_markings.txt. Board layouts, interior,
weather stains and roof fixtures are interpretations, all built in 3D.
"""
from kit import *
import kit,terrace as t,corner as c,viaduct as v,streetlife as st,shaders
from random import Random
BRICK=t.M('B4785B','brick')
RUSSET=t.M('975C49','brick')
HONEY=t.M('B6A589','stone.ashlar')
SAND=t.M('95816E','stone.soiled')
RIM=t.M('C8B99F','trim')
GLASS=t.M('8CA0A0','plate.glass')
SAGE=t.M('BAC7B8')
GREEN=t.M('326652','paint')
PINE=t.M('204734','paint')
RED=t.M('CC4246','render')
WALNUT=t.M('593F2F')
LINEN=t.M('E6DED0','fabric')
WHITE=t.M('F7EFDB')
LIGHT=t.M('FFBD78','glow')
PEN=t.M('968D7B','stone.pennant')
LEAF=[t.M(k,'leaf') for k in ('749744','AFBD61','576936','92A64E','839048','687539','9DA367','BE8242','804331','C1AD72')]
GARDEN=t.M('794636','brick')
# Raking cornices and common storey lines across three cadastral plots.
SILL=18.925
def coursing(w,z0,z1,holes,r,start=0.,stop=None):
    """Unequal Pennant courses kept clear of basement openings."""
    z=z0
    while z<z1-.02:
        h=min(z1-z,r.choice([.114,.151,.164,.193,.217,.101]))
        x=start;b=w if stop is None else stop
        while x<b-.012:
            u=min(b,x+r.uniform(.217,.732))
            if b-u<.128:u=b
            if all(u<=X or x>=U or z>=Z or z+h<=A for X,U,A,Z in holes):
                d=r.uniform(.045,.085)
                v.stone((x+u)/2,-.016,z+h*.5,u-x-.009,d,h-.009,r.choice(v.split+[PEN]*5),.0095)
            x=u
        z+=h
def orders(w):
    for level in (23.687,27.756,31.729):
        c.ledge(w,level,[(-.199,.147,.079,t.SOOT),(-.043,.174,.131,HONEY),(.047,.216,.048,t.LEAD)])
    for dz,dep,h,m in [(-.581,.165,.227,HONEY),(-.425,.333,.133,t.SOOT),(-.284,.434,.174,SAND),
                         (-.074,.481,.216,HONEY),(.04,.512,.041,t.LEAD)]:
        box(w*.5,-dep*.5,35.56+dz,w+.061,dep,h,m)
def upper(w,locations,r,one=False):
    orders(w)
    for x in locations:
        for j,(z,h) in enumerate([(24.115,2.623),(27.951,2.221),(31.978,1.801)]):
            c.stone_window(x,z,1.197,h,r,HONEY,False,False)
            if j==0 and one:
                import chambers
                chambers.head(x,z+h+.175,1.816,1)
            else:
                box(x,-.127,z+h+.12,1.58,.255,.119,SAND)
                box(x,-.141,z+h+.176,1.65,.296,.074,HONEY)
                t.vpoly([(x-.081,z+h-.042),(x+.081,z+h-.042),(x+.153,z+h+.264),(x-.153,z+h+.264)],-.312,-.124,RIM)
            if j>0:
                for k in [-1,1]:
                    box(x+k*.494,-.104,z-.222,.14,.192,.216,SAND)
                    beam((x+k*.494,-.043,z-.312),(x+k*.494,-.215,z-.127),.078,HONEY,7)
def capital(x,z):
    box(x,-.102,z-.168,.308,.267,.234,SAND)
    box(x,-.119,z-.046,.397,.328,.073,HONEY)
    box(x,-.136,z+.007,.422,.346,.052,RIM)
    for j in range(-2,3):
        with frame(x+j*.064,-.224,z-.176,0,j*.312):
            sphere(0,0,0,.057,.076,.118,SAND,7,4)
    for j in [-1,1]:
        for y,r,m in [(-.287,.069,HONEY),(-.304,.046,SAND),(-.311,.021,RIM)]:
            beam((x+j*.119,-.227,z-.108),(x+j*.119,y,z-.108),r,m,10)
def arcade(w,openings,r,side=False,board=None):
    # Real recessed glazed bays. The spandrel is built outside the arch, so
    # the same transparent plate continues into a half-round fanlight.
    b=-.173;h=2.545;top=4.442
    prev=0
    for j,(x,a) in enumerate(openings):
        left=x-a;right=x+a
        if left>prev:box((prev+left)*.5,.122,(b+top)*.5,left-prev,.284,top-b,BRICK)
        prev=right
        pts=[(x+a*cos(k*pi/26),h+a*sin(k*pi/26)) for k in range(27)]
        t.vpoly([(left,top),(right,top)]+pts,-.022,.286,BRICK)
        t.panel(x,.097,(b+h)/2,a*2,h-b,GLASS)
        face([(xx,.097,zz) for xx,zz in pts],GLASS)
        for d,m in [(0.,t.M('51473A')),(h-.028,t.M('7C6A54')),(1.398,t.M('7C6A54'))]:
            box(x,.055,d if d else b+.038,2*a+.05,.13,.069,m)
        if board==j:
            for z1,z2 in [(b,1.39),(1.416,h)]:
                box(x,.166,(z1+z2)*.5,2*a,.024,z2-z1,SAGE)
        if not side:
            face([(xx,.13,zz) for xx,zz in pts],t.M('778F85'))
        else:
            # Pale backs above the springing, seen from Park Street.
            face([(xx,.137,zz) for xx,zz in pts],t.M('E6E2D5'))
            for k in (1,2,3):
                u=pi*k/4
                beam((x,.074,h),(x+a*.989*cos(u),.074,h+a*.989*sin(u)),.014,t.IVORY,6)
        for u,depth,thick,m in [(-.045,.023,.046,t.LEAD),(.0,.094,.084,SAND),
                                 (.084,.142,.051,HONEY),(.135,.188,.039,t.SOOT),(.17,.216,.068,HONEY)]:
            t.arch(x,-depth,h,a+u,a+u,thick,m,25,depth+.142,False)
        t.vpoly([(x-.072,h+a-.041),(x+.072,h+a-.041),(x+.155,top+.02),(x-.155,top+.02)],-.292,-.094,HONEY)
        for s in [-1,1]:
            X=x+s*(a+.101)
            box(X,-.067,(h+b)/2,.19,.24,h-b,HONEY)
            box(X,-.193,(h+b)/2,.066,.035,h-b,SAND)
            box(X,-.123,b+.033,.254,.312,.167,RIM)
            capital(X,h)
            shaders.runoff(t.panel,X,b+.033,.177,0)
        if side or j!=board:
            # Cake counter / gallery lights and furnishings seen through glass.
            Y=.716
            box(x,Y,.417,1.483,.556,.914,t.M('976D49'))
            box(x,Y,.882,1.545,.567,.074,t.IVORY)
            for q in [-.431,0,.431]:
                cyl(x+q,Y,.951,.167,.043,t.WHITE,16)
                cyl(x+q,Y,1.044,.119,.143,r.choice([t.M('CB934E'),t.M('DFA966'),t.M('ECC99D')]),14)
                sphere(x+q,Y,1.123,.11,.11,.048,t.WHITE,9,4)
                sphere(x+q,Y,1.18,.041,.042,.053,RED,8,4)
            cyl(x,.79,3.572,.009,1.449,t.IRON,6)
            sphere(x,.79,2.841,.149,.149,.172,LIGHT,12,7)
            box(x,1.256,2.206,1.295,.033,.872,t.M('E5D4AF'))
            box(x,1.23,2.214,1.181,.031,.736,t.M('6F5846'))
            label('f f',x,1.207,2.222,.342,LINEN,0,.698,'Roman')
    if prev<w:box((prev+w)*.5,.115,(b+top)*.5,w-prev,.298,top-b,BRICK)
    box(w*.5,.702,top-.044,w,1.491,.12,t.WHITE)
    box(w*.5,1.347,2.09,w,.119,4.593,t.M('B9AD94','render'))
    box(w*.5,.713,b-.042,w,1.532,.129,t.KERB)
    for x in [-.033,w-.025]:box(x,.705,2.07,.076,1.4,4.548,t.M('CBC2AA','render'))
    shoplight(w*.51,.591,4.216,w*.817,w*10.1,(1.,.829,.633),.608)
    c.ledge(w,top,[(-.047,.19,.108,SAND),(.04,.229,.079,HONEY)])
    c.ledge(w,b,[(-.346,.155,.42,HONEY),(-.067,.203,.143,SAND),(.032,.264,.063,RIM)])
def stucco(x,y,z,w,h,m):
    box(x,y,z,w,.26,h,m)
    for j in (-1,1):
        box(x+j*w*.5,y-.109,z,.056,.108,h+.084,SAND)
        box(x,y-.092,z+j*h*.5,w+.041,.124,.085,SAND)
def poster(x,y,z,w,h):
    # Layered colour print, flyer corners and an abstract red arrow.
    box(x,y,z,w,.043,h,t.IRON)
    t.panel(x,y-.025,z,w-.074,h-.072,t.M('9C9A77'))
    r=Random(round(z*2621))
    for i in range(40):
        u=x+r.uniform(-.377,.359)*w;q=z+r.uniform(-.406,.43)*h
        with frame(u,y-.027-i*.00072,q,0,r.uniform(-.256,.22)):
            t.panel(0,0,0,r.uniform(.069,.211)*w,r.uniform(.076,.149)*h,r.choice(t.STOCK))
    with frame(x,y-.063,z+.092):
        box(0,0,.027,w*.741,.017,.43,t.IVORY)
        label('FROGMORE',-.033,-.013,.077,.134,PINE,0,w*.62,'Sans')
        box(-.003,-.026,-.073,w*.481,.011,.053,RED)
        for side in [-1,1]:beam((.213*w,-.037,.098*side-.073),(.322*w,-.037,-.073),.028,RED,6)
def along_stair(w):
    r=Random(1892)
    arcade(w,[(1.89,1.374),(5.394,1.365)],r,True)
    box(w/2,.084,-1.971,w,.28,2.802,SAND)
    for x in (.33,3.41,4.55,6.863):
        box(x,-.073,-1.981,.227,.187,2.737,HONEY)
    stucco(5.732,-.031,-2.161,1.477,2.412,t.M('4B453E'))
    for i in [-1,1]:
        box(5.732+i*.329,-.167,-2.151,.638,.045,2.312,t.M('36383B'))
        cyl(5.732+i*.041,-.211,-2.327,.018,.252,t.LEAD,8)
    poster(4.463,-.184,-1.861,.706,1.372)
    box(5.423,-.203,-1.185,.261,.026,.182,WHITE)
    label('PRIVATE',5.423,-.224,-1.193,.064,t.INK,0,.236,'Sans')
    for h in (-.84,-1.29):
        box(.248,-.278,h,.182,.118,.287,t.LEAD)
        cyl(.194,-.286,h-.274,.028,.413,t.IRON)
    box(.246,-.314,4.408,.188,.159,.384,t.IRON)
    for s in [-1,1]:
        beam((.218,-.18,4.182+s*.131),(.218,-.474,4.019+s*.098),.022,t.IRON)
    box(.218,-.484,4.067,.286,.127,.326,t.IRON)
    box(.218,-.552,4.037,.242,.019,.241,t.IVORY)
def foliage(x,y,z,r,size=1.,length=0.,palm=False):
    # Opposed contoured blades, hanging chains and a few marginal dead leaves.
    n=29 if palm else 15
    if length:
        for k in range(3):
            a=tau*k/3
            beam((x+.122*size*cos(a),y+.122*size*sin(a),z+.03),(x,y,z+length),.0043,t.IRON,5)
        cyl(x,y,z-.027,.075*size,.131*size,WALNUT,11,.162*size)
    for j in range(n):
        m=r.choice(LEAF[1:]+LEAF[:2] if palm else LEAF[:7])
        a=j*2.39996;L=r.uniform(.169,.391)*size
        if palm:L*=1.29
        dx,dy=cos(a),sin(a)
        J=r.uniform(.035,.158)*size if palm else 0.
        height=L*r.uniform(.439,1.69)
        if palm:height*=1.46
        slope=r.uniform(.142,.903) if palm else r.uniform(.42,1.13)
        if length:slope+=r.uniform(.48,1.29)
        # Fold each leaf gently over its midrib.
        def vertex(f,u):
            d=L*(.147*f+(1.15*f)/(1+.648*f*f))
            h=J+height*f*(1-slope*f)
            w=(.029 if palm else .048)*size*sin(pi*max(.033,min(f,.968)))*u
            return (x+dx*d-dy*w,y+dy*d+dx*w,z+h-abs(w)*.327)
        vs=[vertex(f,u) for f in (0,.433,.769,1) for u in (-1,0,1)]
        mesh(vs,[(k,k+1,k+4,k+3) for k in (0,1,3,4,6,7)],m)
        if palm and j<4:beam((x,y,z-.07),(x,y,z+J+.044),.016,WALNUT,6)
        if length and j%2:
            X,Y,Z=vertex(.84,0)
            m=r.choice([LINEN,t.M('D58D86'),t.M('E2AA7B')])
            for k in range(4):
                sphere(X+cos(k*pi/2)*.017,Y+sin(k*pi/2)*.017,Z,.017,.017,.016,m,6,4)
def dome(x,z,r):
    # Quarter of an ellipsoid above a half-round opening. Fabric runs
    # over iron ribs, with two contrasting thin stripes and a scalloped edge.
    def pt(a,h,offset=0):
        return (x+(r+offset)*cos(a)*cos(h),-.127-(r*1.042+offset)*sin(a)*cos(h),z+r*.957*sin(h))
    sections=[0.,.065,.104,.133,.166,.268,.378,.501,.629,.75,.887,1.016,1.176,1.318,1.472,pi/2]
    for j in range(40):
        a=pi*j/40;b=a+pi/40
        for k,(p,q) in enumerate(zip(sections,sections[1:])):
            m={1:RED,3:GREEN}.get(k,LINEN)
            vs=[pt(b,p),pt(a,p),pt(a,q),pt(b,q)]
            face(vs[:3] if q==pi/2 else vs,m)
        for h in [0.,.401,.951]:
            beam(pt(a,h,-.023),pt(b,h,-.023),.0092,t.IVORY,6)
        if j%8==0:
            st._chain([pt(a,h,-.033) for h in np.linspace(0,pi/2,10)],.011,t.IRON,6)
        for k in range(2):
            u=a+k*(b-a)*.5;v=u+(b-a)*.5
            def drop(s):
                X,Y,Z=pt(s,0.)
                return X,Y,Z-.057-.071*(1.-cos(20*s))*.5
            face([pt(u,0),pt(v,0),drop(v),drop(u)],LINEN)
    for s in [-1,1]:beam((x+s*r,-.134,z),(x+s*r,.029,z),.027,t.IRON)
def menu(x,y,z,a,w,word,m,fold):
    with frame(x,y,z,a):
        for s in ([1,-1] if fold else [1]):
            angle=.233*s if fold else -.091
            with frame(0,0,.919,0,0,angle):
                box(0,0,-.39,w,.061,.787,m)
                for j in [-1,1]:
                    box(j*w*.486,0,-.426,.036,.057,.992,m)
                    if fold:box(j*w*.476,0,.052,.044,.079,.079,t.IRON)
                for q in (1,-1):
                    with frame(0,0,0,0 if q==1 else pi):
                        t.panel(0,-.033,-.392,w-.051,.738,t.INK)
                        label(word,0,-.039,-.128,.093,LINEN,0,w-.081,'Italic')
                        for k,text in enumerate(('ANTIPASTI','PASTA','PIZZA','DOLCI')):
                            label(text,0,-.039,-.246-k*.117,.056,WHITE,0,w-.103,'Roman')
                            box(0,-.042,-.293-k*.117,w*.48,.007,.004,LINEN)
                        label('Sergio’s',0,-.039,-.706,.073,LINEN,0,w-.098,'Italic')
def brass(x,z):
    beam((x,-.126,z+.194),(x,-.667,z+.194),.017,t.BRASS)
    st._chain([(x,-.673-.088*sin(a),z+.106+.09*cos(a)) for a in np.linspace(0,pi/2,7)],.018,t.BRASS,6)
    cyl(x,-.761,z+.035,.141,.14,t.BRASS,15,.039)
    sphere(x,-.761,z-.021,.072,.072,.061,LIGHT,9,5)
    shoplight(x,-.767,z-.097,.214,10.5,(1.,.752,.526),.21)
def sign(x):
    with frame(x,-.565,2.109,-.121):
        box(0,0,1.729,.563,.086,3.492,PINE)
        for d in [-1,1]:
            with frame(0,0,0,0 if d==1 else pi):
                box(0,-.048,2.088,.544,.016,2.731,GREEN)
                for j,k in enumerate('Sergio’s'):
                    label(k,-.044,-.066,3.228-j*.318,.491,LINEN,0,.416,'Italic')
                box(.219,-.062,2.087,.009,.006,2.7,LINEN)
                t.panel(0,-.061,.594,.544,.263,RED)
                t.panel(0,-.061,.347,.544,.23,LINEN)
                label('ITALIAN',0,-.069,.594,.084,LINEN,0,.496,'Roman')
                label('RESTAURANT',0,-.069,.347,.076,GREEN,0,.492,'Roman')
        box(0,-.182,3.571,.526,.351,.086,t.IRON)
        box(0,-.207,3.515,.484,.258,.04,LIGHT)
        shoplight(0,-.241,3.477,.378,4.6,(1.,.61,.341),.104)
        for z in (.71,3.349):box(0,.273,z,.043,.586,.043,t.IRON)
def room(w,r):
    # Fitted below the upper roof, the return rises to a 2nd basement
    # storey. The plate glazing looks onto a three metre deep restaurant.
    box(w*.5,1.471,-.079,w,3.224,.154,t.M('9C7652'))
    box(w*.5,1.471,2.736,w,3.224,.081,t.M('AC946F'))
    box(w*.5,2.997,1.332,w,.134,2.824,t.M('81483B','render'))
    for x in [.286,w-.261]:box(x,1.476,1.313,.552,3.18,2.974,WALNUT)
    for x in (1.355,2.78,7.228,8.423):
        with frame(x,1.52,.014,r.uniform(-.229,.224)):
            cyl(0,0,.354,.046,.708,t.IRON)
            cyl(0,0,.724,.426,.076,WALNUT,20)
            cyl(0,0,.767,.439,.019,LINEN,20)
            for a in [0,pi]:
                with frame(0,0,0,a):
                    cyl(0,.217,.788,.113,.027,t.WHITE,14)
                    cyl(.177,.118,.867,.045,.173,t.M('A1AEA8','shelter.glass'),10)
                    box(0,.654,.431,.367,.341,.056,WALNUT)
                    for j in [-1,1]:
                        box(.148*j,.522,.229,.037,.04,.46,WALNUT)
                        box(.148*j,.796,.451,.038,.04,.901,WALNUT)
                    for dz in [.681,.801,.892]:box(0,.799,dz,.361,.035,.05,WALNUT)
            cyl(0,0,2.33,.009,.773,t.IRON)
            cyl(0,0,1.864,.211,.217,t.M('AE693B','fabric'),14,.121)
            sphere(0,0,1.762,.102,.102,.084,LIGHT,10,5)
            shoplight(0,0,1.674,.289,7.4,(1.,.45,.224),.292)
    for x in (2.112,4.777,7.791):
        box(x,2.495,.486,2.222,.558,.923,WALNUT)
        for k in range(3):
            box(x,2.764,1.163+k*.43,2.23,.271,.052,WALNUT)
            for l in range(12):
                u=x-.974+l*.176;h=1.192+k*.43
                m=r.choice([PINE,GARDEN,t.M('623934'),t.M('545732')])
                cyl(u,2.693,h+.107,.054,.209,m,8)
                cyl(u,2.693,h+.241,.029,.083,m,7)
                cyl(u,2.693,h+.107,.055,.066,r.choice([LINEN,t.IVORY,RED]),8)
    shoplight(w*.468,.979,2.639,w*.745,61.,(1.,.737,.479),.438)
def restaurant(w,r):
    room(w,r)
    # Left window, a pair of recessed doorways, then the shorter right
    # window. The timber glazing bars each sit just ahead of the glass.
    for a,b in [(0.,.895),(3.908,4.137),(5.137,5.553),(6.556,6.792),(8.934,w)]:
        box((a+b)/2,.013,1.175,b-a,.248,3.162,GREEN)
    for a,b in [(.0,.746),(9.103,w)]:box((a+b)/2,-.046,.39,b-a,.159,1.911,RED)
    for j,(a,b) in enumerate([(.874,3.927),(6.781,8.955)]):
        x=(a+b)*.5
        box(x,-.009,.061,b-a,.275,.614,GREEN)
        box(x,-.018,.373,b-a+.077,.292,.068,WALNUT)
        box(x,.221,.394,b-a,.541,.057,t.WOOD)
        t.panel(x,-.054,1.384,b-a,2.018,GLASS)
        for k in range(4):
            box(a+(b-a)*k/3,-.067,1.382,.042 if k in [1,2] else .083,.104,2.056,WALNUT)
        for z in (.424,1.511,2.379):box(x,-.067,z,b-a,.133,.056,WALNUT)
        for k in range(2 if j else 6):
            X=a+.291+k*.447;h=r.uniform(.187,.322)
            cyl(X,.218,.421+h*.5,.117,h,r.choice([t.SILL,GARDEN,WALNUT]),10,.177)
            cyl(X,.218,.394+h,.189,.043,GARDEN,10)
            foliage(X,.209,h+.432,r,.832)
        box(x,-.061,1.254,.243,.011,.334,t.WHITE)
        label('OPEN',x,-.069,1.284,.069,PINE,0,.188,'Roman')
        for k in range(6):box(x,-.069,1.205-.011*k,.167-k*.009,.003,.003,PINE)
    for x in [4.636,6.054]:
        for j in [-1,1]:
            box(x+j*.528,.24,1.153,.098,.754,2.366,WALNUT)
            box(x+j*.432,.61,1.22,.086,.095,2.351,WALNUT)
            box(x+j*.418,.606,1.081,.039,.066,1.993,t.IVORY)
        for z in [.163,1.912,2.305]:box(x,.559,z,.918,.118,.104,WALNUT)
        box(x,.553,.144,.92,.091,.261,WALNUT)
        t.panel(x,.612,1.302,.846,2.101,GLASS)
        cyl(x+.337,.452,1.047,.021,.417,t.BRASS,8)
        box(x,.079,-.056,1.008,.752,.104,t.SILL)
        for j in range(4):box(x+(j-1.5)*.227,.176,.002,.223,.614,.012,t.M('BD8E69'))
        dome(x,2.339,.571)
        shoplight(x,.146,2.242,.367,5.7,(1.,.669,.382),.19)
        control('Frogmore threshold '+str(x),x,-.222,.0)
    box(w*.5,.012,2.542,w,.251,.334,WALNUT)
    box(w*.5,-.123,2.639,w-.112,.186,.187,PINE)
    for i in range(24):
        X=.311+i*(w-.622)/23
        sphere(X,-.221,2.628,.111,.019,.049,r.choice(LEAF),6,4)
    box(w*.5,-.176,2.921,w,.454,.392,GREEN)
    box(w*.5,-.279,2.781,w,.293,.082,PINE)
    box(w*.5,-.185,3.137,w+.011,.572,.07,GREEN)
    box(w*.5,-.191,3.189,w-.169,.461,.103,t.M('524438','soil'))
    for x in [2.292,7.506]:brass(x,2.471)
    for x in [.789,3.753,5.294,6.879,8.708]:
        foliage(x,-.39,2.348,r,.971,.417)
    for x in np.linspace(.117,w-.116,52):
        foliage(x,-.263+r.uniform(-.141,.139),3.236,r,r.uniform(.486,.849))
    for j in range(10):foliage(.762+j*.871,-.177,3.231,r,r.uniform(.783,1.311),palm=True)
    sign(w-.268)
    box(w-.058,-.298,.977,.149,.783,2.662,RED)
    menu(5.271,-.359,-.022,.146,.528,'Set Lunch',WALNUT,False)
    menu(5.926,-.68,-.054,-.496,.579,'OPEN',GREEN,True)
def basement(w,r):
    box(w*.5,.039,1.102,w,.137,3.112,PEN)
    holes=[(2.189,3.75,.196,2.426),(6.381,7.88,.196,2.426)]
    coursing(w,.01,2.714,holes,r)
    for j,(a,b,A,B) in enumerate(holes):
        x=(a+b)*.5
        for s in [-1,1]:v.stone(x+s*.809,-.051,1.366,.213,.178,2.462,SAND)
        v.stone(x,-.071,2.519,1.91,.211,.253,HONEY)
        t.panel(x,-.048,1.336,1.452,2.135,t.INK)
        shaders.runoff(t.panel,x,.401,1.417,1)
        if j==0:
            for z in np.linspace(.434,2.317,6):
                with frame(x,-.093,z,0,0,-.369):box(0,0,0,1.422,.042,.379,t.M('373D41','metal'))
        else:
            dome(x,1.888,.796)
            for k in range(-5,6):
                box(x+k*.122,-.116,1.107,.017,.027,1.594,WALNUT)
                if k<5:
                    t.panel(x+(k+.5)*.122,-.079,1.061,.11,1.436,t.M('503932'))
    for n in range(20):
        a=r.uniform(-.092,.093)
        foliage(6.045+a,-.057,.175+n*.13,r,r.uniform(.3,.613))
        cyl(6.048,-.047,.263+n*.13,.012,.342,WALNUT,6)
    for z in (.178,1.012):box(w/2,-.472,z,w-.281,.014,.015,t.IRON)
    for x in np.linspace(.221,w-.215,5):cyl(x,-.47,.49,.011,1.242,t.IRON,7)
def side(w,r):
    box(w/2,.065,16.876,w,.166,3.625,HONEY)
    c.ledge(w,18.197,[(-.131,.086,.24,SAND),(.061,.162,.13,HONEY)])
    x=w*.469
    stucco(x,.067,16.894,1.931,2.151,SAND)
    poster(x,-.104,16.873,1.856,2.031)
    for j in (-1,1):box(x+j*1.024,-.089,16.879,.153,.197,2.341,HONEY)
    box(x,-.093,18.071,2.114,.218,.162,RIM)
    for i in range(6):
        z=16.05+i*.369
        box(w-.168,-.104,z,.039,.034,.388,t.IRON)
        box(w-.163,-.117,z,.088,.043,.034,t.LEAD)
    with frame(0,0,SILL):
        arcade(w,[(w*.487,1.399)],r,True)
    upper(w,[w*.504],r,True)
    for k in range(4):
        box(.189,-.039,19.258+4.034*k,.133,.237,.471,HONEY)
def lower_wing(w,r):
    blue=t.M('35646A')
    box(w/2,-.086,14.429,w,.192,3.642,blue)
    for j in range(3):
        x=w*(.186+j*.312)
        box(x,-.194,14.5,.876,.084,2.796,t.M('325A61'))
        for z in (13.692,14.53,15.463):
            box(x,-.238,z,.681,.043,.596,t.M('263E41'))
            for k in range(5):box(x,-.276,z+(k-2)*.114,.673,.081,.071,blue)
        box(x,-.229,14.317,.038,.053,2.663,blue)
    for j in range(13):box(w*j/13,-.153,16.038,.144,.432,.218,blue)
    for z in [16.224,16.316]:box(w*.5,-.094,z,w,.57,.079,blue)
    box(w*.828,-.291,14.8,.391,.144,1.223,t.M('34656B'))
    label('3',w*.828,-.381,14.871,.415,WHITE,0,.287,'Roman')
    for z in [16.711,19.381]:c.stone_window(w*.462,z,1.11,1.969,r,SAND,False)
    box(w*.46,-.248,16.799,1.064,.231,.214,GARDEN)
    for j in range(-2,3):foliage(w*.46+j*.18,-.263,16.905,r,.445)
    cyl(w-.122,-.157,18.899,.052,5.482,t.COPPER,8)
    c.ledge(w,21.877,[(-.178,.18,.222,SAND),(-.066,.29,.097,HONEY),(.044,.286,.061,t.LEAD)])
def roofs(p,r):
    # Cadastral footprint, split at the sharp change of datum in the EA
    # surface model. Set back the plant room from its stone parapet.
    from chambers import cut
    P=[p[j] for j in (6,5,0,12,11,10,9,8,7)]
    low=[p[j]for j in (5,4,3,2,1,0)]
    prism(low,11.29,21.853,RUSSET)
    prism(low,21.853,21.902,t.LEAD)
    for x in [10.911,11.625]:
        cyl(x,4.311,22.157,.125,.595,t.COPPER,12)
        cyl(x,4.311,22.461,.201,.049,t.LEAD,12)
    prism(P,11.107,12.977,SAND)
    prism(cut(P,2.959),12.914,15.763,t.M('644D45'))
    prism(P,15.737,18.714,PEN)
    # Recess both public faces of the gallery. Leave no mass at the
    # corner where real window glass admits views from adjacent streets.
    prism([(1.579,1.427),(9.813,1.427)]+P[2:-2]+[(2.04,7.241)],18.617,23.321,BRICK)
    prism(P,23.316,35.468,BRICK)
    prism(P,35.468,35.508,t.LEAD)
    for a,b in zip(P,P[1:]+P[:1]):
        v.line((*a,35.601),(*b,35.601),.152,.239,SAND)
        v.line((*a,35.749),(*b,35.749),.21,.071,t.LEAD)
    room=[(1.409,2.548),(8.798,2.548),(9.542,8.141),(7.24,8.379),
          (7.234,9.662),(5.764,9.948),(5.258,6.663),(2.016,7.172)]
    prism(room,35.377,37.763,t.M('6D6A64','slate'))
    prism(room,37.763,37.901,t.M('807E77','metal'))
    for j in range(14):
        x=1.735+j*.535;far=6.613 if x<5.14 else 8.008
        box(x,(2.562+far)/2,37.911,.031,far-2.562,.033,t.LEAD)
    for x in (2.371,4.152,5.916,7.75):
        t.panel(x,2.532,36.707,1.013,1.118,r.choice(t.GLAZES))
        for j in (-1,0,1):box(x+j*.509,2.514,36.706,.047,.101,1.178,t.LEAD)
        box(x,2.476,36.131,1.142,.228,.073,t.SILL)
    for x in (5.877,6.661):
        box(x,5.48,38.037,.636,.736,.281,t.LEAD)
        cyl(x,5.48,38.219,.261,.135,t.IRON,16)
        cyl(x,5.48,38.294,.293,.045,SAND,16)
    control('Frogmore roof',4.397,3.966,37.902)
    for k in [1,2,3]:
        p0,p1=P[k],P[k+1]
        a=atan2(p1[1]-p0[1],p1[0]-p0[0])
        w=dist(p0,p1)
        with frame(*p0,0,a):
            if k==1:
                upper(w,[w*.286,w*.761],r)
                box(w/2,.12,20.892,w,.293,4.944,RUSSET)
                c.stone_window(w*.439,22.117,.886,1.248,r,HONEY,False)
            else:
                cyl(.16,-.123,30.428,.066,11.399,t.COPPER,9)
                for u in range(5):cyl(.16,-.123,25.139+u*2.422,.085,.088,t.LEAD,10)
def build():
    pts=next(b['pts'] for b in city['buildings'] if b['id']==380874334)
    e,u=pts[6],pts[5]
    a=atan2(u[1]-e[1],u[0]-e[0])
    L=dist(e,u);r=Random(380874334)
    p=[((x-e[0])*cos(a)+(y-e[1])*sin(a),(y-e[1])*cos(a)-(x-e[0])*sin(a)) for x,y in pts]
    assert abs(L-9.764)<.018 and 4.018<p[7][1]<4.051
    v.palette()
    def group(name):setgroup('04 • Park Street | East','1 Frogmore  /  '+name)
    with frame(*e,0,a):
        group('Central Chambers • roofs')
        roofs(p,r)
        group('Central Chambers • brick and Bath stone')
        upper(L,[1.689,5.554,8.213],r)
        with frame(0,0,SILL):arcade(L,[(1.924,1.244),(4.926,1.267),(7.921,1.247)],r,False,1)
        with frame(*p[7],0,atan2(-p[7][1],-p[7][0])):
            side(dist(p[7],p[6]),r)
        with frame(*p[5],0,atan2(p[4][1]-p[5][1],p[4][0]-p[5][0])):
            lower_wing(dist(p[4],p[5]),r)
        group('Sergio’s • masonry and balcony')
        with frame(0,-.082,15.856):basement(L,r)
        group('Sergio’s • street and interior')
        with frame(0,0,13.016):restaurant(L,r)
