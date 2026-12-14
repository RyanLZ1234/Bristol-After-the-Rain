"""College Green • 24–29. Horizontal dimensions in a single frontage frame.
The four OSM parcels are kept editable. They have one continuous stone order.
EA strip profiles determine heights in OD Newlyn. The shop interiors and
inaccessible faces of the court are reconstructions, see v2_refs.txt.
"""
from kit import *
from random import Random
import terrace as t
import footing,shaders,university_gate as ug
from university_gate import elevation,flat,field,xz_block

O=(-145.34,-150.086)
# Plan adjustment from the six capital/foot pairs. Span 25.52 m,
# endpoint correction under 0.09 m. Z shift is applied to the material
# courses and roof profiles only once, in the common frame.
A=atan2(-.75946884,.65054368)+.00345
DZ=-.056
P=(-6.11,-.826,5.91,10.405,14.91,19.41)
Y=-.335
L=(-7.36,1.199)
E=(-6.49,14.47)
F=(-6.33,Y)
H=(27.705,.391)
IDS=(724180495,295034133,1379193377,160205288)

def palette():
    global stone,fine,course,coping,grey,base,patch,zinc,grime,cream,iron,slate,back,white,glass,oak,lamp
    global mint,sage,berry,berry2,plum,ginger,creamery,oxide,mercury,chalk,black,red,clay,linen
    ug.paints()
    def m(n,c,k='paint'):return mat('College Green • '+n,c,k)
    stone=m('Bath stone / piers','D2BC91','stone.ashlar')
    fine=m('Fresh cut arris','D9C59E','trim')
    course=m('Spandrels','C7AE81','stone.ashlar')
    coping=m('Parapet staining','97876A','stone.soiled')
    grey=m('Granite facing','AA9F8D','concrete')
    base=m('Basement and plinth','736E63','concrete')
    patch=m('Replaced granite','B7AE9D','concrete')
    zinc=m('Lead cover','5A5955','metal')
    grime=m('Black crust','514D42','trim')
    cream=m('Casement / enamel','F1EBDD')
    iron=m('Forged steel','353933','iron')
    slate=m('Mansard / dry slate','514F50','slate')
    back=m('Court / English bond','8C4833','brick')
    white=m('Court / painted','C8C3B5','brick')
    glass=m('Shop / double glazing','ADBEBA','plate.glass')
    oak=m('Counter / fumed oak','82502E')
    lamp=m('Pendant bulb','F8C28B','glow')
    mint=m('Cafe / sign','AFDEC9')
    sage=m('Cafe / striped blinds','7CA28E')
    berry=m('Baker / canvas','AF1321')
    berry2=m('Baker / weathered cloth','951A22')
    plum=m('Cookie shop / paint','33233B')
    ginger=m('Counter / crust','C18143')
    creamery=m('Baker / cream','F5E6CE')
    oxide=m('Rust stains','733F22','mineral')
    mercury=m('Satin nickel','B5B5A9','metal')
    chalk=m('Sign paint','F8F5EF')
    black=m('Bronze / black','212323','iron')
    red=m('Handrails / red','922018','iron')
    clay=m('Tile garden','88523A','trim')
    linen=m('Lowered blind','8C897C','matte')

def spillage(x,b,w,y):
    with frame(0,y+.147,0):shaders.runoff(None,x,b,w,1)

def casement(x,b,w,h,y,n,rows,r,sill=True,blind=False):
    # Thin steel bars and an opening transom. Each pair of leaves has its
    # own glass, including the cut-off roller blind behind the head.
    a=x-w/2;c=x+w/2
    field(a-.029,c+.029,b-.023,b+h+.024,y+.012,grime)
    for j in range(n//2):
        u=a+2*j*w/n;v=u+2*w/n
        field(u,v,b,b+h,y,r.choice(t.GLAZES))
        if blind:
            height=r.uniform(.08,.74) if j==0 else height+r.uniform(-.05,.05)
            field(u,v,b+h-height,b+h,y-.006,linen)
            box((u+v)/2,y-.011,b+h-height,.98*(v-u),.023,.018,cream)
    for j in range(n+1):
        q=.056 if j in (0,n) else .041 if j%2==0 else .017
        box(a+j*w/n,y-.032,b+h*.5,q,.052 if j%2==0 else .025,h+.032,cream)
    for j in range(rows+1):
        z=b+h*j/rows
        box(x,y-.026,z,w+.032,.048,.052 if j in (0,rows) else .049 if j==rows-2 else .018,cream)
    if sill:
        box(x,y-.102,b-.052,w+.208,.329,.093,fine)
        box(x,y-.172,b-.009,w+.224,.219,.026,zinc)

def order_window(x,w,r):
    n=8 if w>2.15 else 4
    # The masonry plane is y=0. Return the stone to the metal frames.
    a=x-w*.5;c=x+w*.5
    for b,h in [(22.695,2.371),(25.704,2.273)]:
        flat(a,c,b-.073,b+h+.027,.167,.14,grime)
        casement(x,b,w,h,.151,n,5,r,True,r.random()<.29)
        for u,sign in ((a,-1),(c,1)):
            box(u+sign*.052,.069,b+h/2,.091,.268,h+.11,fine)
        flat(a-.08,c+.08,b+h,b+h+.066,-.053,.32,fine)
        flat(a-.14,c+.14,b+h+.065,b+h+.124,-.088,.33,course)
        flat(a-.16,c+.16,b+h+.121,b+h+.156,-.119,.34,fine)
    flat(a-.103,c+.103,25.221,25.63,-.023,.347,course)
    flat(a-.036,c+.036,25.298,25.577,-.055,.123,stone)
    flat(a-.121,c+.121,25.238,25.292,-.078,.103,fine)
    flat(a-.178,c+.178,25.615,25.666,-.15,.336,grime)
    spillage(x,25.645,w,-.055)
    for u,s in [(a,-1),(c,1)]:
        box(u+.115*s,-.055,25.319,.062,.106,5.448,fine)
        box(u+.174*s,-.02,25.355,.042,.122,5.525,stone)

def pier(x,w=.53,front=-.316):
    # Stepped pilaster, central fillet and curled leaf capitals below the
    # horizontal bed moulding. The scrolls have real projection in profile.
    for b,z,d,l,m in [(22.505,22.658,.393,.20,grime),(22.644,22.786,.37,.16,course),
            (22.782,22.936,.338,.112,stone),(22.931,22.986,.35,.144,fine),
            (22.98,23.065,.32,.037,course),(23.06,27.571,-front,0,stone),
            (27.569,27.632,.348,.056,fine),(27.623,27.907,.303,.054,course),
            (27.906,27.994,.411,.149,fine),(27.993,28.095,.441,.204,stone),
            (28.094,28.14,.475,.261,fine),(28.14,28.335,.326,.128,course)]:
        flat(x-(w+l)*.5,x+(w+l)*.5,b,z,-d,d+.039,m)
    for sign in (-1,1):
        box(x+sign*(w*.5-.041),front,25.331,.076,.083,4.519,fine)
        box(x+sign*(w*.5+.043),-.111,25.451,.115,.251,4.996,stone)
        box(x+sign*(w*.5+.075),-.223,25.324,.046,.074,4.492,course)
    for u in (-.326,0,.326):
        px=x+u*w
        X=[(px,-.313,27.616),(px,-.377,27.712),(px,-.41,27.84)]
        beam(X[0],X[1],.028,stone,7,.061)
        beam(X[1],X[2],.061,fine,8,.048)
        for s in (-1,1):
            beam((px,-.372,27.7),(px+s*.062,-.387,27.797),.035,stone,7,.011)
        beam((px-.058,-.38,27.859),(px+.058,-.38,27.859),.067,fine,10)
        beam((px-.063,-.38,27.859),(px+.063,-.38,27.859),.025,course,8)
    spillage(x,27.674,w-.15,front)

def frieze(w,r,side=False):
    # The string course also sets the common soffit, irrespective of grade.
    flat(0,w,21.786,22.544,-.168,.79,base)
    flat(0,w,22.541,22.717,-.061,.591,stone)
    flat(0,w,28.085,28.31,-.146,.587,stone)
    for b,z,d,m in [(21.819,21.883,.249,zinc),(21.878,21.927,.236,grey),
                   (22.408,22.49,.26,grey),(22.486,22.525,.31,grime),(22.515,22.553,.376,zinc),
                   (28.291,28.406,.274,course),(28.396,28.455,.327,fine),
                   (28.452,28.527,.362,grime),(28.523,28.629,.388,coping),
                   (28.626,28.762,.451,stone),(28.76,28.853,.52,course),
                   (28.841,28.887,.534,zinc),(28.88,29.027,.223,coping),(29.025,29.088,.26,zinc)]:
        flat(-.026,w+.026,b,z,-d,d+.215,m)
    n=max(2,round(w/.82))
    for j in range(n):
        x=(j+.5)*w/n
        box(x,-.183,22.169,w/n-.009,.074,.492,patch if r.random()<.155 else grey)
        if j%3==1:spillage(x,22.494,w/n-.26,-.22)

def post(x,w=.54):
    for b,z,d,l,m in [(28.866,29.174,.296,.681,coping),(29.17,29.251,.325,.73,zinc),
            (29.243,29.332,.302,.284,coping),(29.31,29.761,.352,.09,stone),
            (29.76,29.858,.396,.159,coping),(29.85,29.91,.433,.191,zinc)]:
        flat(x-(w+l)*.5,x+(w+l)*.5,b,z,-d,d+.398,m)
    spillage(x,29.843,w*.78,-.355)
def railing(a,b,m):
    if b-a<.22:return
    n=max(1,round((b-a)/1.15));step=(b-a)/n
    for z in [29.125,29.608]:box((a+b)/2,-.105,z,b-a,.049,.039,m)
    for j in range(n):
        x=a+j*step
        box(x,-.114,29.369,.034,.043,.516,m)
        beam((x,-.098,29.117),(x+step,-.098,29.603),.015,m,7)
        beam((x,-.127,29.603),(x+step,-.127,29.117),.015,m,7)
        beam((x+step/2,-.144,29.36),(x+step/2,-.071,29.36),.045,m,8)

def tier(a,b,count,broad,r,bal=None):
    # Clearances measured to the axes of the structural pilasters.
    step=(b-a)/count
    w=min(step-.51,2.75 if broad else 1.49)
    u=a
    for j in range(count):
        x=a+step*(j+.5)
        flat(u,x-w*.5,22.651,28.11,0,.465,stone)
        order_window(x,w,r)
        u=x+w*.5
    flat(u,b,22.651,28.11,0,.465,stone)
    railing(a+.245,b-.245,bal or iron)

def dormer(x,w,r,y=.58,top=31.011):
    # Vertical cheeks set back behind the ironwork; a flat lead roof with
    # a very slight raised drip and separate flashings at each junction.
    b=29.19;h=top-b-.205
    a=x-w/2;c=x+w/2
    flat(a,c,b-.094,top-.159,y+.092,1.169,zinc)
    for X in (a,c):
        box(X,y+.54,b+h*.5,.145,1.22,h+.13,cream)
        box(X,y-.04,b+h*.5,.083,.123,h+.024,chalk)
        box(X,y+.52,b-.03,.269,1.288,.087,zinc)
    casement(x,b+.083,w-.164,h-.119,y+.041,6 if w>2.21 else 4,3,r,False,r.random()<.34)
    if w>2.21:box(x,y-.029,b+.5*h,.119,.086,h+.106,cream)
    for z,d,l,m in [(b-.016,.104,.095,coping),(top-.214,.089,.113,cream),
                    (top-.158,.051,.162,chalk),(top-.108,.092,.232,fine),(top-.036,.042,.271,zinc)]:
        flat(a-l,c+l,z,z+d,y-l,1.264+l,m)

def crest(w):
    x=w/2
    # Relief at the chamfer, including a raised shield, leaf supporters,
    # helmet, folded ribbon and lead saddle. Heraldic detail is indicative.
    flat(.065,w-.065,28.829,29.399,-.197,.61,coping)
    for u in (-1,1):
        for j in range(7):
            a=(j-2.1)*.376
            px=x+u*(.242+.304*cos(a));z=29.38+.301*sin(a)
            sphere(px,-.252,z,.085+.043*cos(a),.112,.109,fine,8,5)
            beam((px,-.286,z),(px+.083*u,-.374,z+.092),.059,course,7,.012)
        box(x+u*.562,-.104,29.049,.218,.418,.417,stone)
        box(x+u*.562,-.13,29.263,.29,.486,.068,grime)
    hull=[(-.286,29.694),(-.146,29.61),(0,29.698),(.146,29.61),(.286,29.694),(.244,29.254),(.152,29.131),(0,29.026),(-.152,29.131),(-.244,29.254)]
    xz_block([(x+u,b) for u,b in reversed(hull)],-.457,.426,stone)
    for (u,b),(v,z) in zip(hull,hull[1:]+hull[:1]):beam((x+u,-.456,b),(x+v,-.456,z),.026,fine)
    box(x,-.469,29.382,.376,.065,.067,course)
    box(x,-.472,29.36,.076,.068,.436,course)
    sphere(x,-.192,29.711,.167,.239,.203,coping)
    for j in range(5):box(x+.066*(j-2),-.426,29.77,.037,.086,.161+.054*cos(j*pi),fine)
    for n in range(9):
        with frame(x+(n-4)*.101,-.381,29.015+.009*(n-4)**2,pitch=-(n-4)*.166):
            box(0,0,0,.139,.176,.096,fine)
    cyl(x,.097,31.251,.051,4.57,zinc,12,.023)
    cyl(x,.097,33.536,.111,.063,grime,12)
    control('CG finial',x,.097,33.536)
    for b in (29.561,30.232):
        beam((x,.097,b),(x,1.19,b),.032,iron)
        cyl(x,.097,b,.097,.114,iron)
    beam((x+.021,.065,33.501),(x+.072,-.018,29.139),.008,cream,5)

def shell(rows,baseZ,side=0):
    # Two points per profile, looking from the street to the ridge.
    # No infinitely thin eaves or free-floating caps when seen from above.
    for k,((a,b,z),(d,c,v)) in enumerate(zip(rows,rows[1:])):
        poly=[(*a,z),(*b,z),(*c,v),(*d,v)]
        face(poly,slate if abs(v-z)>.19 else zinc)
        for j in range(4):
            if j==0 and k or j==2 and k+2<len(rows):continue
            p=poly[j];q=poly[(j+1)%4]
            face([p,(*p[:2],baseZ),(*q[:2],baseZ),q],zinc if j==0 else side or back)
        if k:beam((*a,z+.022),(*b,z+.022),.051,zinc,8)
    a,b,_=rows[-1]
    box((a[0]+b[0])/2,(a[1]+b[1])/2,rows[-1][2],dist(a,b),.171,.095,zinc,atan2(b[1]-a[1],b[0]-a[0]))
def hood(x,y,z,w,d):
    box(x,y,z+.086,w,d,.181,iron)
    box(x,y,z+.242,w-.09,d-.09,.154,t.GLAZES[1])
    box(x,y,z+.332,w+.052,d+.062,.048,zinc)
    for j in (-1,1):
        box(x+j*.5*w,y,z+.204,.059,d,.196,mercury)
        box(x,y+j*.5*d,z+.204,w,.067,.196,mercury)
    cyl(x,y,z+.391,min(w,d)*.338,.113,iron,16)
    for j in range(-4,5):
        box(x+j*.068,y,z+.45,.021,min(w,d)*.642*sqrt(1-(j*.211)**2),.021,mercury)
def skylight(x,y,z,w,d):
    box(x,y,z,w+.14,d+.14,.219,iron)
    with frame(x,y,z+.169,roll=.096):
        box(0,0,0,w,d,.117,t.GLAZES[1])
        for s in (-1,1):
            box(s*w*.5,0,.042,.065,d+.09,.113,zinc)
            box(0,s*d*.5,.042,w,.073,.109,zinc)
        box(0,0,.058,.029,d,.093,mercury)

def roof(i,r):
    # Cross hipped cap at Unity, two rear lights on a low return beside it,
    # continuous long ridgeline over the bakery and the former doughnut shop.
    if i==0:
        shell([((-6.33,.04),(-.826,.04),29.205),
               ((-6.419,.73),(-.54,.73),31.174),
               ((-5.617,1.47),(-.454,1.47),32.042),
               ((-3.823,4.09),(-.251,4.09),33.396)],28.62,white)
        shell([((-6.981,14.422),(-7.062,1.189),29.224),
               ((-6.286,14.32),(-6.419,.73),31.174),
               ((-5.87,14.29),(-5.617,1.47),31.91),
               ((-3.758,14.189),(-3.823,4.09),32.865)],28.62,white)
        shell([((-.251,4.09),(.713,14.098),32.421),
               ((-1.142,4.09),(-.111,14.169),33.237),
               ((-3.823,4.09),(-3.758,14.189),33.34)],28.7,white)
        prism([(-6.33,.04),(-6.419,.73),(-7.062,1.189),(-6.98,.883)],28.718,30.1,zinc)
        for x,y,z in [(-1.689,7.4,33.316),(-1.777,9.17,33.296),(-2.541,12.51,33.346)]:hood(x,y,z,1.23,1.15)
        for y in (6.65,11.8):
            box(-3.442,y,33.51,.36,3.969,.36,zinc)
            box(-2.938,y-.534,33.55,1.08,.383,.288,zinc)
        for j in range(3):
            with frame(-1.349,.053,0):cyl(j*.273,11.371,33.649,.092,1.147,zinc,10)
        return
    def l(y):
        return (-.826+min(1,(y+.335)/14.565)*1.696) if i==1 else (5.91+2.25*(y+.335)/8.535) if i==2 else (14.91+2.37*(y+.335)/13.445)
    def u(y):
        return (5.91+2.25*(y+.335)/8.535) if i==1 else (14.91+2.37*(y+.335)/13.445) if i==2 else 27.749+y*.068
    def sec(y,z):
        t=.689*max(0,1-y/3.785) if i==3 else 0
        return ((l(y),y),(u(y),y+t),z)
    rows=[sec(.042,29.243),sec(.719,31.225),sec(1.468,32.081)]
    if i==1:
        rows.extend([sec(3.87,31.581),sec(4.163,31.26),sec(8.18,31.26)])
        prism([(.105,8.08),(8.172,8.08),(8.415,9.727),(.354,9.746)],30.775,31.25,zinc)
        for y in (5.824,7.47):skylight(4.94,y,31.33,1.193,1.074)
        for y in (5.326,6.381,7.436):hood(1.049,y,31.251,.881,.797)
        box(2.075,6.741,31.411,.32,5.374,.32,zinc)
        for y in (4.298,9.564):
            box(4.277,y,31.338,8.389,.163,.211,zinc)
    else:
        rows.extend([sec(4.08,33.404),sec(7.941,31.573)])
    shell(rows,28.614,white if i==1 else back)
    for j in (0,-1):
        if j==0 and i==3:continue
        for p,q in zip(rows,rows[1:]):
            a=(*p[j%2],p[2]+.047);b=(*q[j%2],q[2]+.047)
            beam(a,b,.084,zinc,6)

def pipe(x,b,z,y=-.096):
    cyl(x,y,(b+z)*.5,.052,z-b,iron,10)
    for j in range(max(1,ceil((z-b)/2.47))):
        v=b+.252+j*2.47
        cyl(x,y,v,.066,.078,iron)
        box(x,y*.5,v,.17,abs(y),.061,zinc)
        if j%2:field(x-.066,x+.061,v-.446,v,-.012,oxide)
    cyl(x,y,z-.067,.062,.238,iron,8,.118)

def return_wall(p,q,top,count,r,m=None,levels=(19.314,22.662,25.715,28.712),down=True,low=14.369,skip=None):
    with elevation(p,q) as w:
        flat(0,w,low,top,0,.194,m or back)
        flat(-.032,w+.032,top-.168,top+.023,-.068,.34,zinc)
        for j in range(count):
            x=w*(j+.5)/count;span=min(w/count*.638,1.674)
            for k,z in enumerate(levels):
                if z+1.39>top or z<low or skip and skip(j,z):continue
                casement(x,z,span,min(1.92,top-z-.273),-.029,4,4,r,True,r.random()<.414)
                spillage(x,z-.038,span,-.012)
                if r.random()<.338:ug.grille(x,z-.582,.359,.196)
        if down:pipe(.209,max(low,15.131),top-.061)

def courtyard(i,r):
    # Service volumes stop short of the outer polygon, leaving three light
    # courts. Rendered end walls, a clipped stair tower and lower green deck.
    if i==0:
        return_wall((.87,14.23),(-3.52,14.47),32.32,2,r,white)
        return_wall((-3.52,14.47),E,30.991,1,r)
        return_wall((.305,9.589),(.87,14.23),32.299,2,r,back)
        poly=[(-5.974,14.39),(-6.259,6.635),(-.28,6.473),(.81,14.185),(-3.52,14.405)]
        prism(poly,13.9,22.42,back)
        return
    if i==1:
        p=[(.103,7.972),(8.152,7.972),(8.708,14.018),(4.46,14.22),(.87,14.23)]
        prism(p,14.33,21.952,back)
        prism(p,21.939,22.031,zinc)
        return_wall((8.434,9.63),(.324,9.65),31.116,4,r,back,(22.621,26.231,28.751),skip=lambda j,z:j<2 and z<26)
        prism([(.022,7.92),(8.232,7.948),(8.439,9.63),(.323,9.656)],21.942,30.91,back)
        return_wall((8.396,9.612),(8.624,13.856),26.01,1,r,white,(22.809,))
        return_wall((8.624,13.856),(5.326,13.992),25.946,1,r,back,(22.817,))
        prism([(5.124,9.626),(8.37,9.626),(8.622,13.856),(5.326,13.992)],21.941,25.865,back)
        flat(5.333,8.431,25.842,25.948,9.63,4.285,zinc)
        skylight(6.749,11.441,25.957,1.547,1.053)
        for j in range(2):
            x=1.439+2.183*j
            box(x,12.643,22.156,1.74,.627,.287,clay)
            for k in range(17):
                sphere(x+r.uniform(-.798,.798),12.643+r.uniform(-.262,.262),22.37,.18,.181,r.uniform(.112,.31),r.choice([sage,t.STOCK[3],t.STOCK[4]]),6,4)
    elif i==2:
        # Light court between 25 and 27, clipped corners on the brick stair.
        return_wall((16.394,8.041),(8.16,8.2),31.495,4,r,back,skip=lambda j,z:j<2)
        p=[(12.333,7.978),(17.045,7.978),(17.277,13.107),(12.601,13.33)]
        prism(p,14.618,27.362,back)
        prism(p,27.362,27.421,zinc)
        return_wall((17.277,13.107),(12.601,13.33),27.567,2,r,white,(19.231,22.622,25.692))
        return_wall((12.601,13.33),(12.333,7.978),27.572,2,r,back,(19.231,22.622,25.692))
        p=[(13.049,7.864),(16.565,7.864),(16.714,10.252),(15.908,11.005),(13.8,11.061),(13.115,10.318)]
        prism(p,27.35,30.397,back)
        prism(p,30.39,30.571,zinc)
        for a,b in zip(p[1:],p[2:]):return_wall(a,b,30.552,1 if dist(a,b)>1.36 else 0,r,back,(28.412,),False,27.399)
        hood(14.066,9.052,30.573,1.14,.819)
    else:
        p=[(16.336,7.851),(26.266,7.851),(26.52,11.02),(25,11.08),(25.03,12.68),(22.5,12.93),(17.28,13.11)]
        prism(p,14.17,21.744,back)
        prism(p,21.744,21.871,zinc)
        return_wall((26.26,7.897),(16.376,8.04),31.331,5,r,back,skip=lambda j,z:j<=1 or j==4 and z<28)
        return_wall((28.198,6.837),(26.161,6.878),31.445,0,r,white,(),False)
        p=[(22.126,7.635),(24.884,7.635),(25.03,12.68),(22.5,12.93)]
        prism(p,21.811,31.04,back)
        prism(p,31.021,31.121,zinc)
        return_wall(p[2],p[3],31.194,1,r,back,(22.536,25.718,28.582))
        return_wall(p[3],p[0],31.132,1,r,white,(23.044,26.024,28.901))
        flat(22.186,24.619,31.101,33.608,8.43,2.352,back)
        flat(22.108,24.679,33.595,33.779,8.367,2.468,zinc)
        ug.grille(23.415,32.22,1.798,.481,8.395)
        for j in range(3):hood(17.943+1.383*j,9.519,21.868,1.118,1.446)
    for a,b in zip(p[2:],p[3:]):
        if i==2:break
        with elevation(a,b) as w:
            h=22.035 if i==1 else 21.881
            flat(0,w,h-.061,h+.59,0,.183,back)
            flat(-.031,w+.031,h+.576,h+.63,-.046,.259,zinc)

def core(i):
    polys=[
       [(-6.889,1.386),(-6.092,.089),(-.749,.089),(.872,14.224),(-3.52,14.47),(-6.026,14.47)],
       [(-.749,.089),(6.012,.089),(8.16,8.204),(.108,8.204)],
       [(6.012,.089),(14.985,.089),(16.387,8.04),(8.16,8.204)],
       [(14.985,.089),(19.39,.089),(27.684,.819),(28.232,6.83),(26.182,6.891),(26.256,7.92),(16.387,8.04)]]
    poly=polys[i]
    prism(poly,22.283,28.862,course)
    prism(poly,14.24,(18.038,18.112,18.218,18.419)[i],base)
    prism(poly,(17.99,18.074,18.17,18.399)[i],(18.047,18.125,18.226,18.427)[i],t.SILL)
    if i!=0:
        p=poly[1] if i<3 else poly[2]
        q=poly[2] if i<3 else poly[3]
        with elevation(p,q) as w:
            flat(0,w,14.342,22.436,0,.214,white)
            if i==3:
                flat(0,w,22.43,31.211,-.042,.256,white)
                flat(0,w,31.169,31.282,-.12,.321,zinc)
        if i==1:flat(.165,8.091,14.048,22.426,4.831,3.467,back)
        if i==2:flat(7.41,16.257,14.048,22.426,5.342,2.713,back)
        if i==3:flat(15.899,26.184,14.048,22.426,4.796,3.026,back)
    p=poly[-1];q=poly[0]
    with elevation(p,q) as w:
        if i:flat(0,w,14.263,22.418,0,.174,white)

def upper(i,r):
    a=(-6.33,P[1],P[2],P[4])[i];b=(P[1],P[2],P[4],P[5])[i]
    with frame(a,Y,0):
        frieze(b-a,r)
        for j in ((0,),(1,),(2,3),(4,5))[i]:
            x=P[j]-a
            pier(x,.446 if j==0 else .533)
            post(x)
            control('CG pier '+str(j+1)+' top',x,-.321,27.851)
            control('CG pier '+str(j+1)+' foot',x,-.319,22.529)
        control(str(IDS[i])+' cornice',0,-.51,28.856)
        control(str(IDS[i])+' shop',0,-.327,22.506)
        if i==0:
            flat(0,P[0]-a,22.642,28.165,0,.482,stone)
            tier(P[0]-a,b-a,3,False,r)
            dormer((b+P[0])/2-a,2.497,r)
        if i==1:
            tier(0,b-a,3,False,r)
            for j in range(3):dormer((j+.5)*(b-a)/3,1.415,r)
        if i==2:
            tier(0,P[3]-a,1,True,r)
            tier(P[3]-a,b-a,1,True,r)
            dormer((P[3]-a)*.5,1.762,r)
            dormer((P[3]+b)*.5-a,2.842,r)
        if i==3:
            tier(0,b-a,1,True,r,cream)
            dormer((b-a)*.5,1.775,r)
    if i==3:
        with elevation((P[5],Y),H) as w:
            frieze(w,r)
            tier(0,w-.34,3,False,r,cream)
            pier(w-.339)
            post(w-.339)
            flat(w-.34,w,22.644,28.192,0,.436,course)
            dormer(w*.5-.107,2.85,r)
    if i==0:
        with elevation(L,F) as w:
            frieze(w,r)
            tier(0,w,1,False,r)
            crest(w)
        with elevation(E,L) as w:
            frieze(w,r,True)
            for j in range(4):
                u=.271+(w-.547)*j/4;v=u+(w-.547)/4
                pier(u,.475);post(u,.484)
                tier(u,v,1,False,r)
                dormer((u+v)/2,1.422,r,.574)
            pier(v,.39);post(v,.428)
            flat(0,.272,22.63,28.138,0,.582,stone)
            flat(w-.279,w,22.63,28.138,0,.582,stone)
        for p,q in [(E,L),(L,F),(F,(P[1],Y))]:
            with elevation(p,q) as w:
                flat(0,w,28.845,29.147,.083,.559,grime)
        # Wrap the projecting strings cleanly around both bevels.
        for p,a0,a1 in [(L,atan2(L[1]-E[1],L[0]-E[0]),atan2(F[1]-L[1],F[0]-L[0])),
                         (F,atan2(F[1]-L[1],F[0]-L[0]),0)]:
            for b,z,d,m in [(21.776,22.424,.23,grey),(22.409,22.562,.37,zinc),
                       (22.52,28.293,.067,fine),(28.291,28.65,.399,course),
                       (28.642,28.767,.453,stone),(28.757,28.855,.521,course),
                       (28.845,28.888,.533,zinc),(28.887,29.088,.24,coping)]:
                with frame(*p,0):
                    prism([(0,0),(sin(a0)*d,-cos(a0)*d),(sin(a1)*d,-cos(a1)*d)],b,z,m)

def build(idx):
    palette()
    i=IDS.index(idx);r=Random(idx+4583193)
    with frame(*O,DZ,A):
        core(i)
        upper(i,r)
        roof(i,r)
        courtyard(i,r)
        if i==0:restore(r)
        else:other_shops(i,r)

def granite(x,w,b,r,y=-.174,lit=False):
    flat(x-w/2,x+w/2,14.381,21.831,y+.041,.659,base)
    n=max(4,ceil((21.821-b)/.748))
    for j in range(n):
        low=b+j*(21.845-b)/n
        flat(x-w/2,x+w/2,low,low+(21.845-b)/n-.008,y,.066,patch if r.random()<.123 else grey)
    flat(x-w/2-.019,x+w/2+.019,b-.284,b+.162,y-.034,.338,base)
    if lit:
        box(x,y-.066,21.669,.113,.124,.196,black)
        box(x,y-.061,21.762,.086,.091,.027,lamp)

def panes(a,b,lo,z,m,n,y=.018,trans=.702,bars=.068,doors=(),vinyl=False):
    step=(b-a)/n
    flat(a,b,lo-.133,lo+.024,y-.079,.27,base)
    flat(a,b,lo,lo+.097,y-.035,.192,m)
    for j in range(n):
        l=a+j*step;u=l+step
        field(l,u,lo+.051,z,y,glass)
        if j in doors:
            top=min(z-.169,lo+2.39)
            for t0 in (lo+.131,top-.047,top+.049):
                box(l+step/2,y-.012,t0,step-.04,.131,.081,m)
            for x in (l+.061,u-.061):box(x,y-.022,lo+1.242,.076,.138,2.29,m)
            hx=u-.162 if j==doors[0] else l+.162
            cyl(hx,y-.146,lo+1.236,.017,.749,mercury,9)
            for zz in (.929,1.562):
                beam((hx,y-.148,lo+zz),(hx,y+.016,lo+zz),.018,mercury)
        if vinyl:
            for k in range(1,9):
                beam((l+k*step/9,y-.016,lo+1.311),(l+k*step/9,y-.02,lo+1.311),.017,cream,7)
    for j in range(n+1):
        x=a+step*j
        flat(x-.5*bars,x+.5*bars,lo,z,y-.092,.17,m)
    for zz in ([z,z-trans] if trans>0 else [z]):
        box((a+b)/2,y-.016,zz,b-a,.15,.087,m)
def store(a,b,z,depth,m,walls=True):
    flat(a,b,z-.073,z,.015,depth,base if m==plum else t.SILL)
    flat(a,b,21.647,21.835,-.087,depth+.184,m)
    flat(a,b,z-.1,21.748,depth,.178,m)
    if walls:
        for x in (a,b):flat(x-.064,x+.064,z-.118,21.813,.159,depth,m)
    shoplight((a+b)/2,depth*.486,21.547,(b-a)*.753,(b-a)*21.6,depth=1.22)
    for j in range(max(2,round((b-a)/1.449))):
        x=a+(j+.5)*(b-a)/max(2,round((b-a)/1.449))
        cyl(x,1.363,21.073,.008,1.213,black,6)
        cyl(x,1.363,20.516,.163,.216,m if m==plum else iron,14,.059)
        cyl(x,1.363,20.398,.133,.021,lamp,14)
def bistro(x,y,z,r,s=0):
    cyl(x,y,z+.037,.189,.069,iron,14,.146)
    cyl(x,y,z+.382,.037,.695,black,10)
    cyl(x,y,z+.728,.314,.051,cream if not s else oak,22)
    cyl(x,y,z+.741,.319,.018,mercury if not s else black,22)
    if r.random()>.479:
        cyl(x+.063,y+.076,z+.824,.037,.139,cream,10,.051)
        cyl(x+.063,y+.076,z+.903,.055,.025,black,10)
    if s==2:return
    for k in (-1,1):
        u=x+k*.538
        zz=footing.here(u,y) if s==0 else z
        with frame(u,y+r.uniform(-.072,.069),zz,-k*pi/2+r.uniform(-.236,.231)):
            cyl(0,0,.444,.192,.042,cream if s==0 else oak,16)
            for j in (-1,1):
                for i in (-1,1):
                    beam((i*.162,j*.161,0),(i*.119,j*.113,.434),.015,mercury if not s else iron,7)
                beam((j*.145,.099,.442),(j*.165,.14,.805),.015,mercury if not s else iron,7)
            for j in range(3):
                box(0,.128+j*.01,.663+j*.06,.326,.038,.048,sage if not s else oak)
def canvas(a,b,top,run,drop,cafe=False,letters=''):
    n=2*round((b-a)/.365)+1 if cafe else 1
    length=hypot(run,drop)
    front=-.19-run
    low=top-drop
    box((a+b)/2,-.214,top,b-a,.167,.136,cream if cafe else berry2)
    for u in (a+.127,b-.127):
        for x in (u-.035,u+.035):
            beam((x,-.14,top-.253),(x,-.278,top-.242),.026,mercury)
        knee=u+(.48 if u<a+.14 else -.48)
        beam((u,-.195,top-.215),(knee,-.19-run*.57,low+.065),.03,iron)
        beam((knee,-.19-run*.57,low+.065),(u,front+.015,low-.044),.023,iron)
        beam((u,-.196,top-.033),(u,front+.031,low-.045),.021,mercury)
    for j in range(n):
        x=a+(b-a)*(j+.5)/n
        m=(sage if j%2==0 else cream) if cafe else berry
        with frame(x,-.19-run/2,top-drop/2,roll=atan2(drop,run)):
            box(0,0,0,(b-a)/n,length,.029,m)
        h=.149 if cafe else .215
        box(x,front,low-h/2,(b-a)/n,.037,h,m)
    box((a+b)/2,front+.03,low-.025,b-a,.068,.08,sage if cafe else berry2)
    if not cafe:
        box((a+b)*.5,front-.024,low-.183,b-a,.01,.018,creamery)
        for x in (a+.095,b-.095):
            with frame(x,-.19-run/2,top-drop/2,roll=atan2(drop,run)):
                box(0,0,.017,.029,length,.013,creamery)
        if letters:label(letters,(a+b)/2,front-.033,low-.083,.162,creamery,font='Roman')
def roundel(x,y,z,control_point=False):
    if control_point:control('Restore roundel',x,y,z)
    for k in (-1,1):
        beam((x,-.141,z+k*.227),(x,y,z+k*.227),.018,black)
        box(x,-.188,z+k*.227,.142,.074,.125,iron)
    beam((x-.061,y,z),(x+.061,y,z),.427,black,40)
    for s in (-1,1):
        with frame(x+s*.059,y,z,s*pi/2):
            beam((0,0,0),(0,-.02,0),.399,mint,40)
            label('restore',0,-.027,.018,.246,iron,max_width=.721,font='Roman')
            label('C A F É',0,-.027,-.167,.073,iron,max_width=.424,font='Narrow')
            box(0,-.023,-.074,.511,.006,.009,iron)
            for j in (-1,1):box(j*.171,-.025,.202,.086,.005,.008,iron)
def bakery_goods(x,y,b,w,r,bread=False):
    n=max(1,round(w/(.335 if bread else .178)))
    for j in range(n):
        u=x-w/2+(j+r.uniform(.47,.53))*w/n
        for k in (-1,1):
            with frame(u,y+k*.106,b,r.uniform(-.22,.22)):
                if bread:
                    if r.random()<.167:continue
                    d=r.uniform(.83,1.026)
                    sphere(0,0,.087*d,.144*d,.091*d,.088*d,r.choice((ginger,t.STOCK[0],t.STOCK[5],oak)),9,5)
                    for l in (-1,0,1):
                        box(l*.058,-.021,.167*d,.015,.068,.011,t.STOCK[5],.58)
                else:
                    cyl(0,0,.015,.068,.032,r.choice((ginger,oak,t.STOCK[7])),10)
                    for l in range(3):
                        box(r.uniform(-.035,.035),r.uniform(-.034,.034),.031,.017,.014,.009,oak)
def trade_case(x,y,b,w,r,bread=False):
    box(x,y,b+.376,w,.648,.743,oak if bread else plum)
    for j in range(3):
        v=b+.767+j*.264
        box(x,y,v,w+.03,.667,.045,creamery if j==0 else oak)
        bakery_goods(x,y,v+.022,w-.079,r,bread)
        box(x,y-.251,v+.028,.232,.012,.084,chalk)
    for u in (x-w/2,x+w/2):
        box(u,y-.31,b+1.143,.026,.026,.812,black)
    field(x-w/2,x+w/2,b+.779,b+1.522,y-.303,glass)
    box(x,y,b+1.536,w+.086,.653,.041,mercury)

def restore(r):
    z=18.089
    # Unobstructed café floor through the bevel and along the falling lane.
    prism([(-7.302,1.202),(-6.291,-.284),(-.838,-.285),(-.04,8.979),(-6.78,8.973)],17.82,z,grey)
    prism([(-7.3,1.202),(-6.294,-.285),(-.828,-.285),(-.04,9.091),(-6.777,9.091)],21.732,22.345,cream)
    flat(-6.754,-.376,17.23,21.819,6.162,.352,sage)
    flat(-.896,-.685,17.513,22.395,.036,6.775,cream)
    with frame(0,Y,0):
        a=P[0]+.219;b=P[1]-.26
        panes(a,b,z+.236,20.954,cream,4,trans=0,bars=.041)
        flat(a,b,17.386,z+.252,-.064,.29,sage)
        flat(a,b,20.961,21.831,-.071,.263,cream)
        for j,word in enumerate(('COFFEE','MATCHA','SHAKES')):
            label(word,-1.843,-.054,19.746-.184*j,.152,chalk,font='Sans')
        label('restore',-4.427,-.038,19.654,.402,chalk,font='Roman')
        canvas(a+.015,b-.425,21.071,1.219,.431,True)
        roundel(-1.14,-1.277-Y,21.044-DZ,True)
        granite(P[0],.51,z,r,lit=True)
        for u in (-5.015,-3.441,-1.859):bistro(u,-.859,footing.here(u,-.859),r)
    with elevation(L,F) as w:
        granite(.058,.292,z,r)
        granite(w-.062,.297,z,r)
        flat(.183,w-.189,17.31,z+.008,-.229,1.125,grey)
        for u in (.288,w-.293):flat(u-.097,u+.097,z,21.735,-.117,.76,cream)
        flat(.319,w-.32,20.568,21.812,-.116,.671,cream)
        panes(.341,w-.341,z,20.621,cream,1,.381,0,.077,(0,))
        label('restore',w*.5,-.133,21.097,.315,t.INK,max_width=w*.599,font='Roman')
        for j in range(21):
            box(.319+(w-.638)*j/20,-.122,21.546,.019,.035,.273,grey)
        label('C A F É',w*.5,-.137,20.861,.103,sage,font='Sans')
    with elevation(E,L) as w:
        step=(w-.547)/4
        for j in range(4):
            u=.271+step*j
            a=u+.215;b=u+step-.215
            granite(u,.441,footing.here(u,-.18),r,lit=True)
            flat(a,b,14.568,18.458,-.055,.571,grey)
            panes(a,b,18.462,21.057,cream,2,.073,.495,.071)
            flat(a,b,21.046,21.843,-.072,.382,cream)
            flat(a,b,17.917,18.492,-.133,.25,base)
            for k in (-1,1):ug.grille((a+b)*.5+k*.479,17.978,.803,.368,-.167)
            if j<2:
                flat(a,b,18.377,21.785,1.259,.237,sage)
                box((a+b)*.5,.591,19.285,b-a,.457,.136,oak)
                shoplight((a+b)*.5,.746,21.53,b-a,34.)
                for n in range(5):
                    cyl(a+.34+n*.454,.598,19.481,.095,.25,cream,10)
            if j==3:
                label('restore',(a+b)/2,.041,19.876,.402,chalk,font='Roman')
                roundel(b-.163,-.944,21.11)
        granite(w-.276,.438,z,r,lit=True)
        pipe(.424,16.016,22.37,-.251)
    box(-2.923,3.028,z+.523,3.645,.663,1.036,sage)
    box(-2.923,3.028,z+1.063,3.741,.71,.065,oak)
    for j in range(29):box(-4.635+j*.123,2.686,z+.547,.025,.051,.918,cream)
    for j in range(4):
        x=-4.552+.984*j
        cyl(x,2.98,20.916,.013,1.802,iron)
        sphere(x,2.98,20.145,.138,.137,.156,lamp)
        for s in range(6):cyl(x+.081*s,2.951,19.237,.043,.179,cream,10,.056)
    label('restore',-3.54,6.119,20.536,.813,cream,font='Roman')
    for j in range(3):
        bistro(-5.48,1.488+j*1.497,z,r,1)
    shoplight(-3.589,1.513,21.616,4.42,121,depth=2.991)

def letting(w,r):
    z=18.125
    blue=t.M('193856')
    a=.224;b=w-.263
    granite(0,.541,z,r,lit=True)
    store(a,b,z,4.673,cream)
    flat(a,b,20.984,21.806,-.138,.414,black)
    flat(a,b,20.959,21.014,-.173,.431,iron)
    for j in range(22):
        box(a+.096+j*.038,-.152,21.395,.017,.053,.59,iron)
    panes(a,1.69,z,20.966,black,1,.084,.437,.068,(0,))
    panes(1.697,b,z+.183,20.966,black,3,.007,.468,.053,(),True)
    flat(1.688,b,17.834,z+.211,-.057,.221,base)
    for j in range(3):
        u=1.698+(b-1.698)*(j+.5)/3
        box(u,-.024,z+.662,(b-1.698)/3-.094,.031,.867,blue)
        label(('R E N G E N','L E T T I N G S','B R I S T O L')[j],u,-.049,z+.683,.181 if j!=1 else .126,chalk,max_width=1.124,font='Sans')
        for l in range(2):
            box(u+.486*(l-.5),.331,z+1.562,.392,.032,.563,cream)
            box(u+.486*(l-.5),.305,z+1.657,.332,.011,.265,r.choice(t.STOCK))
            for k in (-1,1):box(u+.486*(l-.5),.31,z+1.411+k*.036,.26,.009,.018,blue)
    box(3.997,3.17,z+.467,3.177,1.013,.899,blue)
    box(3.997,3.17,z+.949,3.266,1.072,.118,oak)
    for x in (3.13,4.777):
        box(x,3.371,z+1.17,.098,.15,.401,black)
        box(x,3.375,z+1.43,.711,.078,.419,black)
    flat(.462,3.484,18.248,21.523,4.566,.096,blue)
    label('R E N G E N',1.99,4.55,20.381,.339,cream,font='Sans')
    label('24',1.316,-.016,20.697,.17,chalk,font='Roman')

def cookies(w,r):
    z=18.226
    a=.292;b=w-.303
    granite(0,.605,z,r,lit=True)
    # The centre mullion is a steel post within the continuous retail unit.
    store(a,b,z,5.26,plum)
    flat(a,b,20.972,21.851,-.137,.446,plum)
    for h in (21.763,21.026):box(w/2,-.157,h,b-a,.054,.033,black)
    label('Insomnia Cookies',w*.51,-.176,21.421,.692,creamery,max_width=5.264,font='Sans')
    x=w*.51-2.925
    beam((x,-.141,21.421),(x,-.179,21.421),.294,creamery,24)
    beam((x+.085,-.18,21.505),(x+.083,-.191,21.505),.217,plum,22)
    for j in range(5):
        angle=1.55+j*.804
        u=x+.203*cos(angle);h=21.421+.211*sin(angle)
        beam((u,-.18,h),(u,-.193,h),.022,plum,7)
    flat(a,P[3]-P[2],z-.298,z+.174,-.093,.285,base)
    d=P[3]-P[2]
    panes(a,d,z+.148,20.958,black,3,.015,0,.062)
    flat(d-.096,d+.096,z,21.063,-.084,.284,black)
    panes(d,b,z,20.958,black,4,.033,.422,.074,(1,2))
    flat(d+1.052,d+3.118,17.953,z+.012,-.314,.647,grey)
    for x in (1.537,3.473):trade_case(x,1.263,z,1.724,r)
    for j in range(4):
        x=1.163+1.636*j
        box(x,5.121,20.568,1.413,.082,.942,iron)
        for k in range(5):
            box(x,5.064,20.806-.137*k,1.014 if k else .622,.021,.026,creamery)
        box(x,3.896,z+.481,1.654,.643,.962,oak)
        box(x,3.896,z+1.002,1.659,.728,.095,grey)
    for j in range(5):box(8.347,1.869,z+.185+j*.298,.667,2.342,.08,oak)
    for j in range(14):
        x=8.101+r.uniform(-.036,.112);y=.833+.151*j
        for k in range(3):box(x,y,z+.304+k*.297,.24,.118,.158,r.choice((plum,sage,creamery)))
    label('OPEN LATE',d+.539,-.032,19.863,.154,creamery,max_width=.807,font='Sans')

def baker(w,r,door):
    a=.287;b=w-.309
    z=18.367 if door else 18.467
    granite(0,.593,z,r,lit=not door)
    if not door:granite(w-.301,.539,z,r)
    if not door:b=w-.535
    store(a,b,z,4.351,creamery,False)
    flat(a,b,20.947,21.852,-.117,.296,creamery)
    flat(a,b,20.957,21.011,-.158,.169,berry2)
    label('G A I L ’ s' if door else 'B A K E R Y',(a+b)/2,-.148,21.437,.524 if door else .296,berry,font='Roman',max_width=2.723)
    canvas(a-.006,b+.04,21.083,1.427,.41,False,'G A I L ’ s' if door else 'G A I L ’ S   B A K E R Y')
    if door:
        panes(a,b,z,20.936,black,4,.221,.286,.063,(1,2))
        flat(a,b,17.871,z+.007,-.19,.652,grey)
        label('28',w-.07,-.246,22.151,.242,iron,font='Narrow')
        for k in (-1,1):flat(w-.47,w-.423,21.131,21.764,-.944+.191*k,.05,iron)
        box(w-.447,-.621,21.712,.075,1.174,.056,iron)
        box(w-.447,-.897,21.311,.092,.651,.698,cream)
        for s in (-1,1):label('GAIL’s',w-.445+s*.051,-.897,21.277,.228,berry,s*pi/2,.554,'Roman')
        for x in (1.166,2.803):
            box(x,3.335,18.867,1.499,.764,1.103,berry2)
            box(x,3.335,19.461,1.551,.798,.067,cream)
        label('G A I L ’ s',w*.526,4.29,20.55,.448,berry,font='Roman')
    else:
        panes(a,b,z+.097,20.948,black,4,.023,0,.05)
        flat(a,b,17.862,z+.124,-.068,.163,base)
        for j in range(3):trade_case(1.709+2.19*j,2.388,z,1.991,r,True)
        for j in range(4):
            xx=a+.923+j*(b-a)/4
            bistro(xx,.658,z,r,2)
            bakery_goods(xx,.658,z+.763,.449,r,True)
        for k in range(5):
            box(4.114,4.066,18.839+k*.329,6.781,.393,.068,oak)
            bakery_goods(4.116,4.087,18.873+k*.329,6.577,r,True)
        for u in (1.836,5.654):
            z0=footing.here(u,-.733)
            for j in range(4):
                box(u,-.558-.118*j,z0+.463,2.231,.104,.059,berry)
            for j in range(3):
                box(u,-.448,z0+.578+.111*j,2.231,.082,.093,berry2)
            for sign in (-1,1):
                X=u+sign*.864
                for y in (-.532,-.89):
                    beam((X,y,footing.here(X,y)-.008),(X,y,z0+.432),.032,red)
                box(X,-.706,z0+.415,.068,.48,.061,red)
                box(X,-.449,z0+.615,.043,.047,.488,red)

def other_shops(i,r):
    if i==1:
        with frame(P[1],Y,0):letting(P[2]-P[1],r)
    if i==2:
        with frame(P[2],Y,0):cookies(P[4]-P[2],r)
    if i==3:
        with frame(P[4],Y,0):baker(P[5]-P[4],r,True)
        with elevation((P[5],Y),H) as w:baker(w,r,False)
