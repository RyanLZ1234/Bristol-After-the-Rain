"""University Walk No 1. The shorter street-front extension, a bracketed
stone gate, and the older hipped rear ranges are distinct. The arch
is a through opening, not a plane carrying the appearance of an entrance.
"""
from oat_entrance import *
from oat_roof import hip,deck,flue,dormer
from oat_chapel import merlons
from oat_hall import projection,top
from oat_service import green,nut
soft=colours('1 / dry red','995F46 9D604D 93513E 935744 945741 915545 985744 935943 87503D 955742','brick.oat.face')
grey=colours('1 / washhouse paint','828380 818385 7E817F 84867F 81817C 838583','paint')
panelcol=m('1 / college plaque','1D4052','paint')
hpaint=m('1 / hydrant','E7BA35','paint')
rubber=m('1 / hinges','292826','rubber')
peel=m('1 / weather-grey','78685A','wood')
def gate_axis():return edge((38.598,-4.232),(29.513,-4.028))
def gate_centre():return gate_axis().local(*pt(DOOR,-4.202))[0]
def gate(r):
    E=gate_axis();x=gate_centre()
    a=x-.593;b=x+.593;z=70.302;Z=72.312
    with frame(*E.place()):
        wall(E.w,69.072,Z,[(a,b,69.,74.)],r,phys=Z,weather=True,deep=.381)
        for p,q in ((0.,a),(b,E.w)):
            box((p+q)/2,.376,70.728,q-p,.045,3.166,bond[0])
        for u,v in ((0.,a-.068),(b+.096,E.w)):
            course_stone(u,v,-.062,Z,.084,r,ash,.79,.44)
            course_stone(u,v,-.102,Z+.08,.099,r,stock,1.184,.482)
        archway(x,z,1.175,1.812,.557,r,y=-.028,t=.451,lip=.199)
        # The floor underneath is street bitmac through the whole arch.
        for p in (a,b):
            piece(p-.119,p+.125,-.149,.474,70.032,z+.219,r.choice(stock),r)
        box(x,.181,72.768,1.752,.401,.084,r.choice(tooled))
        for u in (x-.819,x+.819):
            box(u,.191,72.617,.154,.521,.51,r.choice(tooled))
            box(u,.19,72.821,.269,.641,.093,r.choice(stock))
        # Brick tympanum, sloping stone front, alternating pierced strapwork.
        wall_top=73.137
        for i in range(7):
            u=x+(i-3)*.214
            if i%2:
                for sign in (-1,1):
                    beam((u+.079*sign,-.023,72.818),(u-.079*sign,-.023,72.994),.024,tooled[1],7)
                box(u,.031,72.914,.029,.106,.19,r.choice(ash))
            else:
                hoop(u,-.034,72.927,.069,.072,.033,.127,r.choice(honey),N=14)
            box(u,.36,72.927,.192,.131,.055,r.choice(ash))
        for u in (x-1.012,x-.738,x+.738,x+1.012):
            piece(u-.072,u+.072,-.142,.554,72.399,73.174,r.choice(tooled),r)
        course_stone(x-1.184,x+1.184,-.237,73.003,.136,r,stock,.872,.61)
        for sig in (-1,1):
            u=x+1.003*sig
            box(u,.153,73.208,.182,.389,.153,r.choice(ash))
            cyl(u,.143,73.422,.113,.398,r.choice(tooled),5,.022)
            cyl(u,.142,73.267,.133,.061,r.choice(ash),7)
        v=[(s,y,h)for y in (-.052,.464) for s,h in [(x-.81,wall_top),(x+.81,wall_top),(x,74.106)]]
        mesh(v,[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)],bond[0])
        for sig in (-1,1):
            with frame(x+sig*.416,.093,73.596,0,sig*.89):
                box(0,0,0,1.411,.691,.117,r.choice(ash))
                box(0,.0,.076,1.442,.723,.05,r.choice(stock))
        sphere(x,.129,74.216,.086,.077,.124,ash[2])
        # Swing out of the footpath, tight against the south jamb.
        with frame(x-.527,.448,0,radians(82.5)):
            grille(.538,0,z+.049,1.067,1.671)
            for t in (.0,1.061):cyl(t,0.,z+.967,.023,1.937,iron,8)
            beam((0.,0,z+1.956),(.529,.0,z+1.849),.026,strap)
            beam((.529,0.,z+1.849),(1.068,.0,z+1.956),.026,strap)
        for p in (a,b):
            bar(p,.34,71.199,.049,.069,1.859,iron)
            for h in (70.789,71.751):
                box(p,.268,h,.081,.217,.086,iron)
        control('1 / arch',x,-.026,z+.005)
def board(x,z):
    bar(x,-.041,z,.576,.064,.611,panelcol)
    bar(x,-.079,z+.258,.585,.024,.088,blue)
    bar(x,-.081,z+.201,.553,.009,.011,pearl[1])
    label('UNIVERSITY WALK',x,-.095,z+.256,.038,paper,0.,.532,'Sans')
    label('1',x-.196,-.09,z+.099,.162,white,0.,.143,'Serif')
    label('Advanced Studies',x-.025,-.088,z-.044,.053,paper,0,.472,'Sans')
    label('University of Bristol',x-.043,-.087,z-.183,.032,pearl[1],0,.402,'Serif')
    for u in (x-.249,x+.249):
        for v in (z+.179,z-.24):sphere(u,-.083,v,.007,.007,.007,zinc)
def annex_front(E,r):
    a,b,c,d=NO1
    w=E.w
    with frame(*E.place()):
        door=w-3.424
        panes=[(w-1.714,1.082,71.738,72.297,1,'small'),(w-5.217,1.001,71.732,72.29,1,'small'),
               (4.712,1.535,73.724,74.995,3,'new')]
        h1=1.927
        slots(w,68.917,PAVILION,panes,r,gaps=[(door-.401,door+.401,70.233,72.39),
                (h1-.334,h1+.334,71.169,72.165)],phys=PAVILION,weather=True,pal=soft,back=repoint)
        for u,v in [(0.,h1-.38),(h1+.38,door-.519),(door+.519,w)]:
            course_stone(u,v,-.026,72.283,.112,r,honey,1.249,.032)
        merlons(w,PAVILION,r,5,.337,.193,.238,tone=bond[2])
        for h,t,dz in [(70.224,door,2.143),(71.156,h1,1.011)]:
            width=.807 if h<71. else .672
            recess(t,width,h,h+dz,.259,r.choice(ash),void)
            piece(t-width/2-.108,t+width/2+.108,-.068,.19,h+dz-.05,h+dz+.088,r.choice(after if h<71 else ash),r)
            piece(t-width/2-.041,t+width/2+.041,-.074,.197,h-.08,h+.04,r.choice(stock),r)
            n=7
            for i in range(n):
                x=t+(i-3)*width/n
                bar(x,.165,h+dz/2,width/n-.005,.066,dz-.033,r.choice(grey if h<71 else shutters))
                bar(x,.118,h+.103,width/n-.007,.012,.028,r.choice(shutters))
        piece(door-.452,door+.452,-.176,.226,70.12,70.288,r.choice(stock),r,.015)
        bar(door+.303,.105,71.239,.048,.049,.141,rubber)
        sphere(door+.303,.053,71.257,.027,.057,.027,brass)
        with frame(0,.127,0):grate(h1,71.659,.211,.209,r,True)
        board(.612,71.882)
        bar(2.934,-.035,70.909,.157,.046,.197,hpaint)
        label('H',2.934,-.063,70.923,.159,iron,0.,.147,'Sans')
        grate(w-1.835,74.589,.269,.174,r)
        lamp(3.721,74.793,r)
        for i in (.372,1.214,1.773,w-.441):
            grate(i,70.443,.163,.062,r)
        control('1 / washroom',door,-.139,70.291)
def later(r):
    a,b,c,d=NO1
    annex_front(east(a,b,c),r)
    for j,e in enumerate((north(a,c,d),south(b,c,d))):
        w=e.w
        with frame(*e.place()):
            slots(w,68.925,PAVILION,[(2.539,1.521,73.612,74.986,3,'new'),
                    (w/2,1.146,71.556,72.38,2,'new')],r,phys=PAVILION,pal=soft)
            merlons(w,PAVILION,r,3,.339,.188,.238)
            course_stone(0,w,-.045,72.32,.121,r,honey)
            if j:
                rain(1.457,69.566,75.931,r,paint=strap,head=False)
                beam((1.455,-.121,73.113),(1.455,-.121,76.252),.049,iron)
                beam((1.455,-.14,72.312),(3.441,-.14,72.312),.033,strap)
            else:
                rain(w-.199,69.647,75.681,r,paint=strap)
                box(.813,-.203,72.051,.247,.239,.218,zincdark)
                sphere(.813,-.336,72.157,.198,.198,.198,white,32,19)
    deck(a,b,c,d,75.485,r)

def end_return(r):
    # Transition between the old three-storey range and the house.
    # The extra room projects less than the seven-bay west front.
    E=east(29.392,32.899,10.174)
    with frame(*E.place()):
        slots(E.w,67.3,79.918,[(1.621,1.182,71.109,72.886,2,'plain'),
                (1.621,1.395,74.405,76.491,2,'casement'),(1.61,1.04,78.111,79.65,2,'cross')],r,phys=74.061)
        rain(.151,69.306,79.762,r,y=-.144)
        cornice(E.w,77.457,r,.85)
        box(E.w/2,1.32,79.891,E.w,2.918,.278,bond[2])
        with frame(0,-.164,0):
            from oat_roof import pitch
            pitch(Edge((0.,0.),(E.w,0.)),3.344,.527,.0,79.798,81.145,r)
    E=west(29.945,32.936,18.538)
    with frame(*E.place()):
        slots(E.w,67.67,79.897,[(1.647,1.382,z,z+1.672,2,'cross')for z in (70.545,74.053,77.71)],r)
        cornice(E.w,77.53,r)
    E=south(32.897,9.,18.658)
    with frame(*E.place()):
        slots(E.w,67.1,79.898,[(2.816,1.152,77.618,79.211,2,'cross'),
               (7.371,.604,77.956,79.183,1,'casement')],r)
        box(E.w*.5,.11,79.941,E.w,.224,.226,bond[1])
    # Visible brick gable of the southern return above the lower residence.
    E=west(30.021,32.925,18.579)
    with frame(*E.place()):
        top(E.w,79.757,81.896,r,False)
        box(E.w*.5,1.512,79.828,E.w,2.797,.173,bond[1])
    hip(30.018,32.911,12.498,18.564,79.87,81.863,r,depth=.0,cross=True,nose=(.411,0.),goods=False)

def residence(r):
    a=38.086;b=48.789;c=1.144;d=18.287
    E=east(a,b,c)
    with frame(*E.place()):
        slots(E.w,67.012,76.813,[(x,1.176,74.021,76.23,2,'plain')for x in (1.48,4.949,8.756)],r)
        box(E.w/2,.076,76.734,E.w,.377,.333,bond[1])
        cornice(E.w,76.341,r,.684)
    E=south(b,c,d)
    with frame(*E.place()):
        holes=[]
        for i,x in enumerate((2.398,6.013,9.579,13.252,15.882)):
            w=1.099 if i==4 else 1.811
            for h in (70.254,73.659):holes.append((x,w,h,h+2.257,2 if i==4 else 3,'plain'))
        slots(E.w,67.679,76.912,holes,r,phys=73.05)
        cornice(E.w,73.079,r,.736)
        for u in (4.065,10.91,15.013):
            rain(u,68.985,76.736,r,y=-.192)
    E=north(a,c,9.071)
    with frame(*E.place()):
        w=E.w
        slots(w,67.117,76.911,[(5.821,1.886,70.32,72.465,3,'plain'),
                (2.187,1.631,73.785,75.934,3,'casement'),(5.863,1.817,73.785,75.934,3,'plain')],r,
                gaps=[(1.379,2.605,69.504,72.019)],phys=76.911)
        archway(1.991,69.697,1.219,1.994,.239,r,lip=.171,plain=True)
        leafgate(1.991,69.69,1.211,1.987,.253,r,y=.176)
        piece(1.177,2.819,-.601,.301,69.28,69.704,r.choice(honey),r)
        piece(1.149,2.849,-.754,.08,69.204,69.596,r.choice(stock),r)
        lamp(3.042,71.474,r)
        cornice(w,73.057,r,.718)
        rain(.357,69.514,76.811,r,-.242);rain(3.471,69.443,76.751,r,-.168)
        for t in (3.262,3.662):
            beam((t,-.064,69.493),(t,-.064,76.211),.034,pearl[3],10)
    E=east(32.883,38.108,8.994)
    with frame(*E.place()):
        slots(E.w,67.423,76.921,[(u,w,h,h+2.219,n,'plain')for u,w,n in [(1.431,1.575,3),(3.819,1.322,2)] for h in (70.31,73.724)],r,
              phys=76.921,pal=aged)
        cornice(E.w,73.088,r,.796)
        rain(2.675,69.344,76.797,r,-.144)
    E=west(32.853,40.789,19.004)
    with frame(*E.place()):
        slots(E.w,67.247,76.821,[(u,w,z,z+2.181,2,'plain')for u,w in [(1.07,1.247),(3.944,1.907),(6.99,1.227)]for z in [69.925,73.678]],r)
        cornice(E.w,73.052,r,.972)
        rain(.154,68.641,76.721,r,-.151)
        rain(E.w-.172,68.746,76.779,r,-.164)
    projection(((35.121,19.003),(35.456,19.739),(38.218,19.747),(38.583,19.003)),69.953,72.713,r,(1,4,1),73.14)
    bare(south(40.789,18.246,19.01),67.46,76.863,r)
    E=west(40.709,48.815,d)
    with frame(*E.place()):
        slots(E.w,67.764,76.956,[(1.047,1.221,74.067,76.117,2,'casement')],r)
    # Older lead-covered returns stay clear of the post-war extension.
    hip(32.839,44.169,9.003,18.992,76.833,79.931,r,nose=(0.,.848))
    hip(a,b,c,18.372,76.764,79.978,r,cross=True,nose=(.951,.49))
    flue(39.131,8.231,76.814,81.109,2,r,pi/2)
    flue(38.491,3.046,76.976,81.074,1,r)
    flue(33.265,10.872,76.893,81.211,2,r)
    flue(47.257,12.65,77.067,81.73,2,r,pi/2)
    flue(48.001,16.139,77.093,80.967,1,r)
def build(group,r):
    setgroup(group,'1 University Walk · old service yard')
    end_return(r)
    residence(r)
    setgroup(group,'1 University Walk · later brick extension')
    later(r)
    setgroup(group,'1 University Walk · arch and gate')
    gate(r)
