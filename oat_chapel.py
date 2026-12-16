"""North chapel and crenellated stair. The east (University Walk) wall
has seven tall groups, the opposite side four. The niches are empty.
"""
from oat_fabric import *
from oat_roof import hip,deck,roofclay
from oat_entrance import tower_entry
def merlons(w,z,r,count,depth=.365,notch=.187,raised=.366,tone=None,phys=False):
    course_stone(-.042,w+.042,-.06,z,.059,r,stock,.739,depth)
    for j in range(count):
        a=w*j/count+(notch/2 if j else 0)
        b=w*(j+1)/count-(notch/2 if j<count-1 else 0)
        with frame(a,0,0):
            wall(b-a,z+.045,z+raised,[],r,base=tone or bond[1],deep=depth)
        course_stone(a-.052,b+.052,-.069,z+raised,.083,r,ash,.928,depth+.063)
def stone_niche(x,z,r):
    # A tapered stone corbel, empty alcove, gothic cusps and a small canopy.
    box(x,-.064,z+1.28,.707,.134,2.56,r.choice(ash))
    box(x,-.141,z+1.204,.413,.037,2.224,r.choice(stock))
    for i in (-1,1):
        u=x+i*.302
        box(u,-.189,z+1.175,.097,.204,2.306,r.choice(tooled))
        cyl(u,-.294,z+1.195,.043,2.255,honey[1],9)
        cyl(u,-.294,z+2.285,.075,.21,r.choice(ash),10)
    cyl(x,-.197,z-.47,.043,.836,r.choice(ash),8,.341)
    for i in range(5):
        t=pi*(i+.5)/5
        beam((x+.068*cos(t),-.19-.068*sin(t),z-.842),(x+.286*cos(t),-.187-.314*sin(t),z-.092),.043,tooled[1],9)
    for i,h in enumerate((z-.131,z+.037,z+2.759)):
        piece(x-.409,x+.409,-.635,.009,h,h+.134,r.choice(tooled),r)
        piece(x-.45,x+.45,-.657,.026,h+.121,h+.196,r.choice(honey),r)
    for j in range(6):box(x+(j-2.5)*.137,-.601,z-.055,.064,.142,.243,r.choice(stock))
    for a in (-pi/2,0.,pi/2):
        with frame(x,-.22,z+2.329,a):
            mould(0,-.336,0,.258,.341,.079,.121,r.choice(honey),16,.27)
            for i in (-1,1):
                cyl(.297*i,-.341,.217,.051,.582,r.choice(tooled),7)
                cyl(.297*i,-.341,-.088,.001,.211,r.choice(stock),7,.062)
    cyl(x,-.231,z+3.143,.441,.4,r.choice(stock),8,.085)
    sphere(x,-.231,z+3.382,.089,.092,.102,r.choice(tooled))
def spout(x,z,r):
    with frame(x,0,z):
        box(0,-.171,.028,.143,.443,.128,r.choice(ash))
        for k in (-1,1):
            box(.076*k,-.272,.093,.036,.462,.102,r.choice(stock))
            sphere(k*.064,-.409,.041,.061,.106,.096,r.choice(ash),7,4)
        bar(0,-.493,.068,.071,.019,.042,dark)
        beam((0,-.103,-.16),(0,-.338,.024),.071,r.choice(ash),7)
def pier_end(s,d,r):
    with frame(*course(s,d)):
        box(0,0,(68.114+80.241)/2,1.263,1.263,80.241-68.114,lime[1])
        for turn in (0,pi/2,pi,-pi/2):
            with frame(0,0,0,turn):
                with frame(-.638,-.638,0):
                    wall(1.276,69.77,80.241,[],r,phys=80.241,pal=aged,weather=True)
        for h,w,H in [(70.441,1.329,.156),(74.19,1.361,.107),(79.028,1.377,.14),
                     (79.146,1.493,.091),(80.201,1.366,.113),(80.316,1.433,.05)]:
            box(0,0,h,w,w,H,r.choice(stock if h<76 else ash))
        for t in (0,pi/2,pi,3*pi/2):
            with frame(0,0,0,t):
                with frame(0,-.651,0):
                    spout(.174,79.097,r)
def chapel_sides(r):
    for front in (True,False):
        if front:E=east(-16.197,.046,.0)
        else:E=west(-16.213,-6.719,SIDE)
        count=7 if front else 4
        # Rhythm and the blocked window follow the upper chapel.
        with frame(*E.place()):
            panes=[]
            for j in range(count):
                x=E.w*(j+.5)/count
                panes.extend(((x,1.084,70.993,73.971,2,
                               'sealed' if front and j==2 else 'round'),
                            (x,1.095,75.088,78.573,2,'chapel')))
            slots(E.w,68.225,CHURCH_F,panes,r,phys=CHURCH_F,weather=True)
            cornice(E.w,74.118,r,.753)
            cornice(E.w,78.807,r,1.112,tones=ash)
            course_stone(0,E.w,-.1,70.462,.112,r,ash,.894)
            merlons(E.w,CHURCH_F,r,count,.381,.208,.393)
            for j in range(1,count,2):grate((j+.5)*E.w/count,74.636,.442,.248,r)
            for j in ([2,5] if front else [2]):
                rain(j*E.w/count,70.193,79.329,r,y=-.169)
            if front:
                lamp(.47,77.022,r)
                lamp(6.921,72.977,r)
                lamp(6.56,72.94,r)
def chapel_end(r,main=True):
    s=END if main else CHURCH_END
    e=north(s,0,SIDE) if main else south(s,0,SIDE)
    W=e.w;M=W/2
    with frame(*e.place()):
        # Recess the backing to let the angled reveal continue into the room.
        blocks=[(M-1.655,M+1.655,70.938,78.819)]
        panes=[(x,1.037,70.901,73.936,2,'round') for x in (1.453,W-1.453)]
        slots(W,68.09,79.451,panes,r,gaps=blocks,phys=79.451,weather=True)
        for a,b in [(0.,M-1.623),(M+1.623,W)]:
            course_stone(a,b,-.131,74.113,.155,r,honey)
        cour=[(M-1.659,0.),(M-1.04,-.682),(M+1.04,-.682),(M+1.659,0.)]
        for j,(a,b) in enumerate(zip(cour,cour[1:])):
            e=Edge(a,b);width=e.w-(.166 if j!=1 else .216)
            ns=1 if j!=1 else 3
            with frame(*e.place()):
                slots(e.w,68.14,79.141,[(e.w*.5,width,70.975,73.937,ns,'niche' if main and j==1 else 'round'),
                      (e.w*.5,width,75.043,78.69,ns,'chapel')],r)
                course_stone(-.04,e.w+.04,-.103,74.116,.146,r)
                cornice(e.w,78.883,r,.903,.04,ash)
                box(.0,.041,74.687,.118,.19,8.008,r.choice(tooled))
        plate([(x,y,79.09)for x,y in cour],.078,lead)
        if main:
            for side in (-1,1):stone_niche(M+side*2.657,75.196,r)
        cornice(W,78.84,r,1.081,.059,ash)
        # Brick gable rises out of a stepped parapet. Similar outline
        # Front and rear, the pilasters stop just shy of the ridge.
        box(M,.125,79.517,W-.022,.275,.347,bond[2])
        for sign in (-1,1):
            for j in range(4):
                a=M+sign*(.56+j*1.027)
                course_stone(a-.568,a+.561,-.073,79.693,.078,r,ash,1.218)
            beam((M+sign*4.384,-.014,79.697),(M,-.016,82.156),.084,r.choice(ash),8)
        face([(M-4.413,-.009,79.677),(M+4.413,-.009,79.677),(M,-.009,82.137)],bond[1])
        for h,w in ((79.83,3.533),(80.18,1.761),(80.525,.726)):
            box(M,-.033,h,w,.065,.074,r.choice(ash))
        box(M,-.053,80.924,.132,.121,.324,r.choice(honey))
def build(group,r):
    setgroup(group,'43 Woodland · chapel / high lights, corbels and vents')
    chapel_sides(r)
    chapel_end(r);chapel_end(r,False)
    for s in (-16.796,.659):
        for d in (.262,9.23):pier_end(s,d,r)
    setgroup(group,'43 Woodland · chapel / steep court roof')
    hip(END+.104,CHURCH_END-.11,.372,9.242,79.005,CHURCH_R,r,depth=0.,nose=(0.,0.),goods=False)
    # Lead-lined valley gutters join the higher tower wall and the
    # parapets. The upper east and west brick leaves are thinner than
    # the space left between the clay eaves.
    with frame(*course()):
        a=END+.046;b=CHURCH_END-.035
        for u,v in [(.227,.47),(9.131,9.567)]:
            box((a+b)*.5,-(u+v)*.5,78.934,b-a,v-u,.119,lead)
            for j in range(14):
                box(a+.258+1.318*j,-(u+v)*.5,78.996,.032,v-u,.021,zincdark)
        box(-3.364,-9.458,79.113,6.656,.082,.291,lead)
        box(-3.364,-9.422,79.262,6.656,.172,.046,patina[1])
    tower(group,r)
def tower(group,r):
    setgroup(group,'43 Woodland · stair tower / FOUNDED 1679')
    a=STAIR_N;b=.124;c=9.489;d=STAIR_W
    for j,E in enumerate((north(a,c,d),west(a,b,d),east(a,b,c),south(b,c,d))):
        w=E.w;x=w*.5
        with frame(*E.place()):
            panes=[]
            if j==0:
                panes.extend([(x,2.51,74.263,80.746,3,'stair'),(x,1.616,82.016,82.995,3,'crest')])
                gaps=[(x-.972,x+.972,70.188,72.827)]
                slots(w,67.577,83.657,panes,r,gaps=gaps,phys=83.657)
                tower_entry(E,x,70.255,r)
                for side in (-1,1):
                    piece(x+side*.955-.056,x+side*.955+.056,.236,.39,70.24,72.318,ash[1],r)
                for u in (x-.794,x+.794):
                    box(u,-.026,76.756,.132,.231,5.993,r.choice(tooled))
                for u in (x-1.017,x-.343,x+.343,x+1.017):
                    piece(u-.304,u+.304,-.071,.122,76.938,77.618,r.choice(honey),r)
                    bar(u,-.084,77.286,.384,.037,.429,r.choice(stock))
                    box(u,-.124,77.271,.137,.092,.168,r.choice(tooled),pi/4)
            elif j==1:
                panes=[(x,2.473,71.306,79.965,3,'stair'),(x,1.612,82.032,82.992,3,'crest')]
                slots(w,67.42,83.657,panes,r,phys=83.657)
                for u in (x-.848,x,x+.848):piece(u-.386,u+.386,-.063,.087,74.898,75.697,r.choice(tooled),r)
            elif j==2:
                wall(w,78.781,83.657,[],r)
            else:wall(w,79.23,83.657,[],r)
            cornice(w,83.206,r,1.057,.115,ash)
            merlons(w,83.657,r,5,.436,.549,.586)
            for u in (.207,w-.207):
                bar(u,-.018,81.964,.46,.131,3.404,bond[1])
                box(u,-.034,80.263,.591,.202,.101,r.choice(tooled))
                spout(u,83.333,r)
    deck(a,b,c,d,83.55,r)
    with frame(*course((a+b)*.5,(c+d)*.5)):
        cyl(0.,0.,85.28,.027,4.75,pearl[2],8)
        cyl(0.,0.,87.69,.049,.091,lead,8)
