"""Foot of Park Street • external faces of the 1938 return and service block.
Set out in metres in the 7 Park Street frame, z absolute unless noted.
The structures behind and underneath the old bridge use the lower street datum.
"""
from kit import *
from random import Random
import kit,footing
import terrace as t
import university_gate as ug
from university_gate import elevation,field,flat,xz_block
from terrace_plan import TERRACE
import shaders

def palette():
    global ash,veil,dirt,cap,old,grey,metal,iron,pipe,glass,dirty,glazing,cream,paint,scar,burgundy,pink,fret,rubble,brick,wood
    ug.paints()
    def m(n,c,k='paint'):return mat('Frog Lane  ·  '+n,c,k)
    ash=m('Pale limestone','C9BA9C','stone.ashlar')
    veil=m('Water-stained limestone','B9AD94','stone.soiled')
    dirt=m('Black crust','4F483E','trim')
    cap=m('Limestone arris','CDBC9E','trim')
    old=m('Scuffed base','A89C83','stone.ashlar')
    grey=m('Cement patch','878173','concrete')
    metal=m('Zinc','636461','metal')
    iron=m('Window iron','433F3A','iron')
    pipe=m('Black iron','262627','iron')
    glass=[m('Steel lights / '+str(n),c,'window') for n,c in enumerate(('383A36','262C2C','474E4F','2E3031','464B4A'))]
    dirty=m('Frosted lights','757567','glass')
    glazing=m('Storefront','77928D','plate.glass')
    cream=m('Painted frames','E8E2D9')
    paint=m('Flaking lime','C2BBAE','flaking')
    scar=m('Cement render','ADA185','render')
    burgundy=m('Service doors','2B2029')
    pink=m('Fuchsia','BE4A86')
    fret=m('Stained metal','59402D','rust')
    rubble=m('Stone basement','A19580','stone.rubble')
    brick=m('Rear brickwork','81543E','brick')
    wood=m('Oak','876146')
def strip(a,b,z,w,h,m):
    flat(a,b,z-h/2,z+h/2,-w,w+.063,m)
def chain(pts,m,r=.011):
    for a,b in zip(pts,pts[1:]):beam(a,b,r,m,6)
def drain(x,b,h,y=-.142):
    cyl(x,y,b+h*.5,.052,h,pipe,10)
    for j in range(max(1,int(h/2.65))):
        z=b+.342+j*2.65
        cyl(x,y,z,.071,.108,iron,10)
        box(x,y*.55,z,.211,abs(y),.027,pipe)
        for s in (-1,1):sphere(x+.086*s,y,z,.016,.015,.016,fret,6,4)
    cyl(x,y,b+h-.087,.052,.184,iron,8,.135)
    beam((x,y,b+.326),(x,y-.179,b+.113),.058,pipe)
def room(x,y,b,w,h,r,n=2,rows=2,bar=None,opaque=False,capstone=True,mt=.044):
    a=x-w/2;c=x+w/2;m=bar or iron
    field(a-.044,c+.044,b-.042,b+h+.04,y,dirt)
    for j in range(n):
        field(a+w*j/n,a+w*(j+1)/n,b,b+h,y-.01,dirty if opaque else r.choice(glass))
    for u in (a,c):
        box(u,y-.024,b+h*.5,.078,.114,h+.049,m)
    for k in range(1,n):
        box(a+w*k/n,y-.049,b+h*.5,mt,.075,h,m)
    for v in [b,b+h]:
        box(x,y-.041,v,w+.018,.091,.067,m)
    for k in range(1,rows):
        box(x,y-.061,b+k*h/rows,w,.07,mt,m)
    if capstone:
        for u in (a-.055,c+.055):box(u,y-.037,b+h*.5,.057,.218,h+.148,old)
        box(x,y-.129,b-.048,w+.225,.314,.101,cap)
        box(x,y-.125,b-.011,w+.241,.326,.032,metal)
        with frame(0,y+.14,0):shaders.runoff(None,x,b,w,1)

def basement(w,z):
    """In the south-east bevel frame, x=0 at junction with lower wing."""
    palette()
    r=Random(1208102)
    with frame(0,0,-z):
        # A live window below each former street opening. The stones
        # between the windows reach an open segmental relieving arch.
        flat(0,w,11.103,15.709,-.201,.451,rubble)
        flat(0,w,15.648,19.385,-.106,.436,ash)
        a=.446;c=w-.633
        lo=15.831;hi=18.254
        for j in range(3):
            x=a+(j+.5)*(c-a)/3
            room(x,-.14,lo,1.371,hi-lo,r,2,2,cream,j==2,True,.089)
            box(x,-.231,hi+.076,1.641,.136,.096,old)
            box(x,-.258,lo+1.259,1.411,.082,.068,cream)
            for k in (-1,1):
                field(x+k*.355-.291,x+k*.355+.291,lo+1.353,hi-.05,-.165,scar if j else wood)
        for l,u in [(0,a),(c,w)]:flat(l,u,15.632,19.49,-.266,.689,cap)
        def arch(x):
            return 19.278-.641*((x-(a+c)/2)/((c-a)/2))**2
        pts=[(a+(c-a)*j/22,arch(a+(c-a)*j/22)) for j in range(23)]
        xz_block([*pts,(c,19.601),(a,19.601)],-.414,.768,cap)
        for p,q in zip(pts,pts[1:]):
            beam((p[0],-.417,p[1]),(q[0],-.417,q[1]),.021,dirt,6)
        # Keyed stone at the abutment, drain, inset grilles and service line.
        for j in range(12):
            box(w-.197,-.246,13.292+.423*j,.417+.093*(j%2),.239,.403,rubble)
        for x,b,ww,h in [(3.223,13.629,.765,.728),(3.773,15.118,.512,.397)]:
            flat(x-ww*.5-.098,x+ww*.5+.098,b-.079,b+h+.085,-.241,.162,grey if b<14 else paint)
            ug.grille(x,b,ww,h,-.253)
        strip(0,w,13.403,.272,.116,old)
        strip(0,w,15.622,.273,.097,ash)
        drain(.152,13.037,6.472,-.36)
        chain([(.17,-.388,19.428),(.237,-.378,18.662),(.637,-.377,15.598),
               (3.73,-.372,15.499),(6.469,-.357,15.64),(6.871,-.36,16.011),(6.823,-.361,17.621)],pipe)
        flat(.78,1.011,14.271,14.494,-.263,.132,t.M('E7B63A'))
        label('H',.891,-.278,14.381,.202,pipe,font='Sans')
def hinged(x,b,w,h,m):
    # Solid stone threshold down to the low edge of a sloping pavement.
    flat(x-w/2-.036,x+w/2+.036,b-.471,b+.018,-.413,.462,old)
    box(x,-.117,b+h/2,w,.172,h,pipe)
    for k in (-1,1):
        u=x+k*w*.242
        box(u,-.211,b+h*.5,w*.462,.054,h-.063,m)
        for j in range(3):
            box(u,-.251,b+(j+.5)*h/3,w*.381,.029,h*.305-.033,iron)
            box(u,-.272,b+(j+.5)*h/3,w*.381-.055,.028,h*.305-.078,m)
        box(x+k*.092,-.313,b+h*.458,.034,.078,.257,metal)
    flat(x-w/2-.021,x+w/2+.021,b-.107,b+.036,-.387,.461,grey)
def porch_light(x,z):
    box(x,-.12,z,.22,.215,.264,pipe)
    beam((x,-.129,z-.089),(x,-.41,z-.09),.027,iron)
    cyl(x,-.397,z+.067,.094,.284,cream,6,.141)
    for k in range(6):
        a=k*tau/6
        beam((x+.09*cos(a),-.397+.09*sin(a),z-.082),(x+.139*cos(a),-.397+.139*sin(a),z+.191),.012,pipe,5)
    cyl(x,-.397,z+.254,.182,.136,pipe,6,.042)
    cyl(x,-.397,z-.096,.122,.06,pipe,6)
    sphere(x,-.397,z+.336,.039,.037,.05,pipe)

def moderne(w,z):
    palette()
    r=Random(1938)
    with frame(0,0,-z):
        # Nine bays share a cornice but are detailed for a different
        # floor system from the old commercial block on the bridge.
        flat(0,w,11.62,15.091,-.123,.421,old)
        flat(0,w,15.031,19.478,-.054,.48,ash)
        flat(0,w,19.422,28.968,-.033,.491,ash)
        flat(0,w,28.931,30.019,-.087,.591,veil)
        for h,d,hh,m in [(13.344,.139,.081,dirt),(13.406,.168,.075,old),
                  (14.13,.163,.043,dirt),(14.161,.169,.071,old),
                  (14.902,.211,.088,cap),(14.972,.247,.042,dirt),
                  (15.058,.246,.128,veil),(15.113,.252,.046,metal),
                  (29.554,.156,.119,cap),(30.049,.127,.077,metal)]:
            if h<15.126:
                strip(0,3.367,h,d,hh,m)
                strip(4.131,w-4.647,h,d,hh,m)
                strip(w-2.743,w,h,d,hh,m)
            else:strip(0,w,h,d,hh,m)
        for x in (.218,w-.214):box(x,-.077,21.585,.433,.19,16.837,ash)
        drain(w-.123,13.114,8.425,-.281)
        step=(w-1.285)/9
        centres=[.642+step*(j+.5) for j in range(9)]
        for j,x in enumerate(centres):
            for k,(b,h) in enumerate(((19.663,2.746),(23.603,1.932),(26.975,1.811))):
                room(x,-.073,b,1.119,h,r,2,1,iron,j in (0,2) and k==0,True,.031)
                box(x,-.136,b+.758*h,1.151,.11,.057,iron)
                box(x,-.143,b+.771*h,1.151,.071,.016,metal)
                if k==0 and j in (0,1,4):
                    beam((x,-.106,b+3.232),(x,-.24,b+3.232),.151,iron,16)
                    for n in (-2,-1,0,1,2):
                        box(x,-.246,b+3.232+n*.043,.248,.026,.018,metal)
            if j!=7:
                if j==8:
                    room(x,-.068,15.68,.577,2.203,r,1,2,iron,True)
                elif j==2:
                    for s in (-1,1):room(x+s*.416,-.071,15.71,.311,2.344,r,1,3,iron,False,False)
                    strip(x-.664,x+.664,15.656,.256,.082,cap)
                else:
                    room(x,-.076,15.697,1.074,2.281,r,2,1,iron,j<2)
                    for h in (16.276,17.417):box(x,-.149,h,1.059,.115,.046,iron)
                    if j<2:ug.grille(x,17.481,1.063,.494,-.18)
                if 3<=j<=6:
                    panel_y=-.177
                    ug.grille(x-.486,15.264,.196,.248,panel_y)
                    box(x+.193,panel_y,15.395,.313,.014,.548,cream)
                    field(x+.041,x+.343,15.172,15.631,panel_y-.015,burgundy if j%2 else pink)
                    label('omg',x+.191,panel_y-.031,15.496,.124,cream,font='Sans')
            if j<2:ug.grille(x,18.566,1.121,.402,-.094)
            elif j!=7:room(x,-.086,18.574,1.077,.395,r,2,1,iron,False,False)
            else:ug.grille(x,18.513,.811,.436,-.132)
        # Set service door and event entrance on the lower pavement.
        x=3.742
        b=max(12.9,footing.here(x,-.334)+.048)
        flat(x-.442,x+.442,b,15.472,-.168,.407,dirt)
        flat(x-.379,x+.379,b,15.406,-.185,.122,burgundy)
        box(x+.251,-.263,b+.91,.227,.088,.13,iron)
        box(x,-.221,15.384,1.08,.272,.107,cap)
        x=w-3.691
        b=max(12.83,footing.here(x,-.526)+.017)
        for u in (x-1.03,x+1.03):flat(u-.11,u+.11,b,15.631,-.257,.389,cap)
        box(x,-.148,15.697,2.237,.581,.175,cap)
        hinged(x,b,1.846,15.561-b,burgundy)
        beam((x,-.063,16.967),(x,-.199,16.967),.927,pipe,40)
        label('omg',x,-.218,16.954,.727,pink,max_width=1.692,font='Sans')
        for j in (-1,0,1):
            box(x+j*.229,-.215,16.619,.117,.025,.031,pink)
        porch_light(x+1.481,16.254)
        # Slim cantilever balcony, front edge, pier fixings and perimeter.
        a=1.052;c=w-1.04;f=-.937
        flat(a,c,19.334,19.557,f,-f+.141,veil)
        flat(a-.021,c+.021,19.429,19.519,f-.048,.177,dirt)
        flat(a-.027,c+.027,19.548,19.581,f-.068,1.021,metal)
        for j in range(8):
            u=(centres[j]+centres[j+1])/2
            box(u,-.164,19.123,.209,.263,.449,iron)
            beam((u,-.22,18.991),(u,-.904,19.319),.056,iron,7)
            beam((u,-.19,19.331),(u,-.935,19.331),.034,iron,7)
            cyl(u,-.338,19.182,.147,.131,pipe)
            for k in (-1,1):box(u+k*.091,-.309,19.064,.031,.042,.057,metal)
        def grille(p,q):
            with elevation(p,q) as l:
                n=max(1,round(l/.142))
                for j in range(n+1):
                    bar=.043 if j in (0,n) or j%9==0 else .022
                    box(j*l/n,0,20.038,bar,bar,1.036,pipe)
                for v in (19.604,20.463,20.554):box(l*.5,0,v,l,.046,.043,pipe)
        for p,q in [((a,-.073),(a,f+.051)),((a,f+.051),(c,f+.051)),((c,f+.051),(c,-.061))]:grille(p,q)
        # Narrow service raceway with supports running in the bed joint.
        for j in range(5):
            u=w*j/5
            chain([(u+w/5*k/9,-.19,18.294-.061*sin(k*pi/9)) for k in range(10)],pipe,.012)
            box(u,-.143,18.294,.053,.164,.024,iron)
        chain([(centres[2]-.726,-.143,18.296),(centres[2]-.726,-.151,15.932)],pipe)
        box(centres[2]-.725,-.157,15.929,.119,.067,.135,iron)
        # Thin double return on the south-west party face, above the hall.
        flat(-.097,.036,22.693,29.971,.052,7.873,veil)
        flat(-.174,.172,29.938,30.054,-.047,7.94,metal)
        end_sign(r)
        for j in (1,5.193):
            flat(-.248,-.114,23.242,28.982,j,.282,old)
        for u in (.542,w-.543):
            flat(u-.193,u+.193,19.266,29.79,-.125,.179,ash)
            box(u,-.129,29.737,.483,.273,.102,cap)

def lane_front(w):
    # The separate low parcel closes the west end of the long balcony.
    r=Random(193801)
    flat(0,w,11.72,22.769,-.058,.449,veil)
    flat(0,w,22.624,22.996,-.143,.45,veil)
    strip(-.022,w+.029,22.994,.178,.067,metal)
    for u in (.239,w-.216):flat(u-.209,u+.209,12.798,22.853,-.157,.461,old)
    for h in (13.168,13.863,14.481):
        for a,b in [(0,.699),(w-.692,w)]:strip(a,b,h,.218,.084,cap)
    x=w*.5;b=max(12.968,footing.here(x,-.343)+.086)
    hinged(x,b,w-1.209,3.276,burgundy)
    for u in (.566,w-.566):box(u,-.232,b+1.659,.11,.343,3.462,cap)
    box(x,-.24,b+3.401,w-.827,.513,.18,veil)
    porch_light(w-.453,15.826)
    box(.875,-.229,16.874,.243,.259,.241,iron)
    room(x,-.098,17.809,w-.978,1.158,r,4,3,iron,True)
    room(x,-.098,20.568,w-1.002,1.219,r,4,1,iron,True)
    ug.grille(x,19.766,.361,.288,-.074)
    for s in (-1,1):
        q=x+s*(w/2-.25)
        for j in range(3):box(q,-.238,16.416+j*.137,.143,.133,.088,t.M('99382F','iron'))

def end_sign(r):
    # Seen over the lower rectangular annex from the car park.
    with frame(0,7.887,0,-pi/2):
        w=7.886
        for x in (1.611,w-1.61):
            room(x,-.171,23.182,1.26,2.003,r,2,2,iron)
            room(x,-.171,26.286,1.26,1.973,r,2,2,iron)
            drain(.453 if x<2 else w-.456,23.009,6.675,-.293)
        flat(0,w,28.461,29.901,-.163,.318,veil)
        for z in [28.769,29.23]:box(w*.5,-.274,z,5.69,.085,.064,iron)
        for j in range(8):
            box(1.108+j*.804,-.202,28.993,.038,.233,.526,fret)
        label('Mauretania',w*.5,-.339,29.01,.899,t.M('B35443'),max_width=5.46,font='Brush')
        flat(3.071,4.835,29.891,30.697,.478,1.328,veil)
        flat(2.99,4.914,30.639,30.731,.394,1.472,metal)
        for x in (3.38,3.96,4.52):ug.grille(x,30.127,.344,.352,.448)

def service_face(w,r):
    # The rear is measured along the two nearly collinear boundary segments.
    # The first six-axis storey runs continuously behind the service steps.
    flat(0,w,11.111,22.934,-.034,.516,ash)
    flat(0,w,20.974,22.971,-.076,.45,veil)
    flat(0,w,12.163,14.045,-.117,.332,old)
    for b,h,d,m in [(13.249,.061,.151,dirt),(13.301,.087,.157,old),(13.959,.056,.192,cap),(14.02,.063,.207,old),
                (14.083,.041,.219,dirt),(14.168,.106,.211,old),(22.991,.048,.169,metal)]:
        strip(0,w,b,d,h,m)
    # The wide upper lights have grouped mullions and fluted piers.
    for j in range(6):
        x=(j+.5)*w/6
        room(x,-.113,16.491,1.061,1.714,r,2,3,iron)
        box(x,-.223,17.146,1.082,.063,.041,metal)
        u=x+.634 if j==0 else x-.533 if j==5 else x
        ww=2.18 if j in (0,5) else 3.049
        room(u,-.135,19.647,ww,1.633,r,3,1,iron,j in (0,1,5),False)
        for side in (-1,1):
            X=u+side*(ww/2+.139)
            box(X,-.139,20.424,.278,.259,1.837,cap)
            for k in (-1,0,1):box(X+.07*k,-.276,20.433,.023,.031,1.652,old)
        box(u,-.152,21.406,ww+.521,.357,.16,veil)
        box(u,-.124,19.581,ww+.322,.287,.093,dirt)
        if j<=3:
            for z in (19.819,20.076):
                beam((u-ww*.51,-.376,z),(u+ww*.51,-.376,z),.018,metal)
        if j==3:
            hinged(x,13.766,1.987,2.415,burgundy)
            box(x,-.246,16.274,2.131,.282,.174,veil)
        elif j in (4,5):
            # Translucent block infill, cement joints sit proud of the glass.
            for xi in range(5):
                for zi in range(8):
                    box(x+(xi-2)*.189,-.157,14.338+.19*zi,.182,.086,.182,dirty)
            box(x,-.169,14.209,1.138,.374,.13,old)
            ug.grille(x-.927,14.56,.337,.473,-.12)
        elif j==2:
            hinged(x,13.427,.931,2.271,burgundy)
        else:room(x,-.184,13.505,1.084,1.85,r,2,3,iron,True)
    for u in (w/6+.075,w*5/6-.06):
        drain(u,12.956,9.656,-.24)
        box(u,-.168,22.461,.299,.314,.303,metal)
    for u in (.139,w-.196):
        flat(u-.121,u+.121,12.887,22.933,-.116,.196,old)

def crossing(w,r):
    # Last bay meets the upper road. Panels either side of the central
    # delivery doors are covered, with a separate rebate behind each panel.
    flat(0,w,12.011,23.377,-.069,.587,veil)
    strip(-.018,w+.026,23.368,.183,.118,metal)
    strip(0,w,21.584,.14,.154,old)
    for j in range(3):
        x=(j+.5)*w/3
        ww=w/3-.451
        flat(x-ww/2,x+ww/2,18.881,21.542,-.159,.171,iron)
        for side in (-1,1):
            u=x+side*(ww/2+.127)
            box(u,-.148,20.239,.259,.271,2.71,cap)
            for k in (-1,0,1):box(u+k*.066,-.282,20.241,.02,.026,2.665,old)
        if j==1:
            b=max(footing.here(x+s*.79,-.299) for s in (-1,1))+.041
            hinged(x,b,1.527,2.48,pipe)
            for side in (-1,1):
                label('FIRE',x+side*.308,-.325,b+1.51,.126,cream,font='Sans')
                label('EXIT',x+side*.308,-.325,b+1.371,.126,cream,font='Sans')
            box(x,-.247,b+2.608,1.685,.157,.167,pipe)
        else:
            for h in (18.895,21.508):box(x,-.191,h,ww,.163,.111,dirt)
            for k in range(3):
                for l in (-1,1):box(x+l*ww*.25,-.18,19.354+k*.814,ww*.46,.063,.753,pipe)
            ug.grille(x,max(18.239,footing.here(x,-.266)+.149),.321,.188,-.114)
    # Ghost of the removed long fascia, distressed bordering stones.
    flat(1.288,w-1.192,21.821,22.138,-.093,.082,old)
    for j in range(12):
        x=1.292+j*.622
        box(x,-.151,21.941,.079,.044,.059,fret)
        with frame(0,.039,0):shaders.runoff(None,x,21.944,.137,1)

def side_low(w,r,end=False):
    flat(0,w,11.217,19.991 if end else 22.87,-.079,.396,veil)
    flat(0,w,12.51,18.229,-.132,.422,old)
    for z,d,h,m in [(18.229,.188,.117,cap),(22.942,.171,.148,metal)]:strip(0,w,z,d,h,m)
    if not end:
        for j in range(3):
            x=1.298+1.468*j
            room(x,-.141,19.797,1.073,1.411,r,2,2,iron,False,True)
            for k in range(7):
                box(x+(k-3)*.147,-.249,20.498,.021,.017,1.406,metal)
            for k in range(10):
                box(x,-.244,19.87+k*.141,1.092,.017,.022,metal)
            ug.grille(x,17.531,.824,.47,-.172)
            box(x,-.193,17.471,1.026,.16,.098,cap)
        box(2.757,-.188,21.323,4.391,.372,.172,cap)
        for j in (0,1):
            u=6.654+.667*j
            room(u,-.149,17.39,.544,4.019,r,1,5,iron)
            for i in (-1,0,1):box(u+i*.137,-.227,19.403,.016,.073,3.937,metal)
        drain(w-.248,16.011,6.613,-.204)
    else:
        last=0
        for x in (w*.279,w*.726):
            flat(last,x-.627,19.99,21.811,-.079,.396,veil)
            flat(x-.627,x+.627,19.99,21.811,-.009,.321,old)
            flat(x-.626,x+.626,19.996,21.797,-.013,.074,soft_ash())
            for v in range(5):box(x,-.017,20.078+v*.381,1.21,.012,.012,dirt)
            last=x+.627
        flat(last,w,19.99,21.811,-.079,.396,veil)
        flat(0,w,21.809,22.87,-.079,.396,veil)
        x=w*.717
        b=max(footing.here(1.528+s*.641,-.299) for s in (-1,1))+.014
        hinged(1.528,b,1.261,2.425,pipe)
        room(x,-.16,16.956,1.074,1.793,r,3,3,iron,True)
        ug.grille(x,15.082,.947,.369,-.174)
        for s in (-1,1):box(x+.326*s,-.253,16.711,.045,.069,.438,fret)
        drain(w-.123,13.55,9.022,-.184)
        box(2.98,-.206,18.387,.187,.122,.193,t.M('8E4228'))
def soft_ash():return mat('Frog Lane  ·  Repairs','C8B69A','stone.ashlar')

def hall(p):
    palette()
    r=Random(264390893)
    # The low rear hall is a separate OSM parcel. Do not replace its
    # footprint/tie points with the outline of the taller public house.
    with elevation(p[6],p[7]) as w:lane_front(w)
    with elevation(p[4],p[6]) as w:
        service_face(w,r)
        # Narrow loading platform against the lane, level before descending
        # in six solid treads to the lower car park. Grade surveyed locally.
        a=8.167;b=w-3.329
        flat(a,b,11.754,13.686,-2.029,2.082,brick)
        flat(a,b,13.684,13.792,-2.089,2.13,grey)
        h0=footing.here(b+1.975,-1.061)
        for j in range(6):
            x=b+j*.323
            h=13.799-(13.799-h0)*(j+1)/7
            flat(x,x+.325,12.119,h,-2.052,1.433,grey)
            box(x+.309,-1.352,h,.035,1.41,.035,cap)
        for y in (-1.969,-.69):
            for j in range(4):
                x=b+j*.633;z=13.753-(13.732-h0)*j/3
                cyl(x,y,z+.456,.019,1.026,fret,8)
            beam((b,y,14.691),(b+1.915,y,h0+.957),.027,iron)
            if y<-1.91:
                beam((a,y,14.691),(b,y,14.691),.029,iron)
                for j in range(9):cyl(a+(b-a)*j/8,y,14.215,.021,.943,iron,8)
        for j in (0,1):
            u=16.3+j*1.17
            box(u,-1.28,14.336,.978,.605,1.03,pipe)
            box(u,-1.28,14.896,1.041,.68,.137,iron)
            for s in (-1,1):beam((u+.329*s,-1.529,13.903),(u+.329*s,-1.59,13.903),.098,pipe,9)
    with elevation(p[1],p[2]) as w:crossing(w,r)
    with elevation(p[2],p[3]) as w:side_low(w,r)
    with elevation(p[3],p[4]) as w:side_low(w,r,True)
    with elevation(p[2],p[3]) as w:
        for j in range(6):
            x=.203+j*1.764
            box(x,-.097,22.905,.082,.132,.15,metal)
    for a,b in zip(p[1:7],p[2:8]):
        with elevation(a,b) as w:
            for x in (.178,w-.178):flat(x-.161,x+.161,12.321,22.989,-.174,.372,old)
            flat(-.042,w+.042,22.986,23.048,-.19,.468,metal)
def plant(L):
    """Flat roof of 264390893. Use the short edge at St George's Road.
    Isolated roof echoes inform the height of the two solid enclosures.
    Fans, rainwater heads and duct joints are interpretations.
    """
    r=Random(1747115)
    zinc=t.M('8C8E88','metal');lead=t.M('525456','metal');mastic=t.M('4C443B','rubber')
    for start,end in ((L[9],L[8]),(L[11],L[10])):
        with elevation(start,end) as w:
            flat(-.031,w+.014,22.758,23.109,-.238,.311,lead)
            flat(.063,w-.026,23.093,23.152,-.199,.275,metal)
            strip(.007,w-.073,29.282,.094,.078,old)
            for x in (.243,w-.332):
                drain(x,23.124,6.287,-.148)
                box(x,-.184,23.079,.273,.374,.542,iron)
            if w>5:
                for x in (1.789,4.567,7.617):
                    room(x,-.048,26.673,1.657,1.177,r,3,2,iron,True)
                    ug.grille(x,24.614,1.178,.562,-.048)
                    for sign in (-1,1):box(x+sign*.604,-.097,24.594,.061,.174,.685,old)
                x=w-1.623
                flat(x-.504,x+.531,22.912,24.989,-.124,.161,pipe)
                flat(x-.425,x+.458,22.983,24.923,-.161,.113,iron)
                ug.grille(x,24.388,.68,.61,-.18)
                box(x,-.421,22.866,1.297,.604,.214,grey)
                box(x,-.173,24.021,.484,.027,.037,fret)
                beam((x-.347,-.169,24.021),(x-.347,-.304,24.021),.025,zinc)
                beam((x-.347,-.304,24.021),(x-.347,-.304,23.777),.025,zinc)
                porch_light(x,25.446)
                chain([(.043,-.179,25.981),(3.931,-.17,25.826),(8.641,-.155,25.865),(w-.191,-.168,25.977)],pipe,.019)
            else:
                room(w*.517,-.067,25.379,1.611,1.583,r,3,2,iron,True)
                ug.grille(w*.517,28.374,.937,.608,-.063)
    # Mid-roof plant room at 24.5 m AOD.
    with frame(-4.923,12.461,22.722):
        box(0,0,.847,5.862,4.54,1.704,scar)
        box(0,0,1.697,6.04,4.67,.141,zinc)
        box(0,0,1.771,5.913,4.52,.037,lead)
        for k in range(6):box(-2.54+1.016*k,0,1.798,.029,4.562,.042,metal)
        for side in (-1,1):
            with frame(0,2.279*side,0,pi if side==1 else 0):
                for x in (-1.744,-.488,.773):
                    ug.grille(x,.849,1.053,.993,-.046)
                    flat(x-.596,x+.596,1.364,1.457,-.188,.254,zinc)
                drain(2.709,.013,1.613)
                flat(-2.939,2.936,.066,.245,-.046,.089,metal)
                flat(1.459,2.403,.116,1.587,-.036,.103,iron)
                box(1.69,-.111,.839,.183,.055,.027,zinc)
        for s in (-1,1):
            with frame(s*2.939,0,0,s*pi/2):
                for x in (-1.27,0.,1.27):ug.grille(x,.843,1.136,1.209,-.044)
    # Second 25.5 m shoulder just inside the rear corner. Short return
    # and offset duct, kept clear of the external coping.
    with frame(-2.077,20.986,22.731,.109):
        box(0,0,.587,3.134,2.172,1.213,old)
        box(0,0,1.176,3.249,2.282,.151,lead)
        box(-.722,-.05,1.888,1.354,1.497,1.436,zinc)
        for k in range(12):
            box(-.722,-.829,1.391+.091*k,1.122,.134,.052,lead)
        for x in (-1.36,-.078):box(x,-.853,1.929,.057,.178,1.34,iron)
        for x in (.253,.785,1.327):
            cyl(x,.011,1.848,.223,1.309,metal,14)
            cyl(x,.011,2.56,.298,.155,zinc,14,.131)
            cyl(x,.011,2.657,.13,.043,pipe,12)
        box(-.726,-.042,2.641,1.504,1.667,.087,metal)
        ug.grille(.352,.597,1.54,.803,-1.116)
        for i in (-1,1):box(i*1.479,-1.143,.598,.079,.123,1.04,fret)
    # Parapet at the north end of the hall abuts no.11.
    with frame(1.172,4.667,22.695,-.063):
        box(0,0,.711,1.734,3.24,1.487,veil)
        box(0,0,1.427,1.927,3.437,.129,lead)
        with frame(.014,1.639,0,pi):ug.grille(0,.803,1.262,.774,-.051)
    for x,y,a,b in [(-1.98,19.558,-3.094,15.127),(-3.094,15.127,-3.094,14.344),(-9.286,11.973,-7.747,11.973)]:
        with elevation((x,y),(a,b)) as w:
            box(w*.5,0,23.228,w+.332,.614,.539,zinc)
            for j in range(round(w/.711)+1):
                h=w*j/max(1,round(w/.711))
                box(h,0,23.227,.036,.663,.561,lead)
                if not j%2:box(h,0,22.857,.203,.483,.309,metal)
    # Shallow lights on the lower roof face towards the rear. Small ridges
    # and upstands catch a highlight in the lower sightlines.
    for j in range(3):
        x=-10.221+j*3.01
        with frame(x,17.615,22.741):
            box(0,0,.124,1.206,1.706,.266,lead)
            for s in (-1,1):
                with frame(.277*s,0,.319,pitch=.226*s):
                    box(0,0,0,.565,1.668,.046,dirty)
                    for k in range(4):box(0,-.816+.544*k,.037,.582,.043,.064,zinc)
                    for u in (-.279,.279):box(u,0,.044,.035,1.683,.061,zinc)
    for x in (-13.699,-12.643,-11.813):
        cyl(x,13.299,23.19,.083,.875,metal,10)
        cyl(x,13.299,23.622,.151,.137,lead,10,.057)
    # Wrapped insulation and valves beside the taller block.
    for j in range(2):
        x=-13.494+.579*j
        for i in range(6):
            cyl(x,11.291,23.113+i*.692,.217,.701,zinc,14)
            cyl(x,11.291,23.381+i*.692,.245,.067,metal,14)
        beam((x,11.291,26.924),(x-.493,11.293,27.381),.217,zinc,12)
        beam((x-.493,11.293,27.381),(-14.749,11.294,27.381),.217,zinc,12)
    for i in range(7):
        x=-14.93+2.078*i
        box(x,22.644,22.802,1.954,.552,.066,grey)
