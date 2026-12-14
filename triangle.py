"""The wedge at 90 Park Street. A continuous floor runs from the corner door
under the display islands. The secondary door on Park Row has its own steps.
All three elevations are visible, including the two wall returns at the top.
"""
from parkrow import *
import streetlife as life
BATH=t.M('C7AF87','stone.parade'); COPING=t.M('D2BB90','trim')
SIDE=t.M('D0C2A4','render'); END=t.M('C0AE8E','stone')
TEA=t.M('243C30');SAGE=t.M('758776');TEAK=t.M('955E37')
def pane(x,z0,z1,w,shelf=True):
    t.panel(x,-.081,(z0+z1)*.5,w-.034,z1-z0-.036,GLASS)
    sc.trim(x,-.135,(z0+z1)*.5,w+.023,z1-z0+.031,GREEN,.076)
    box(x,-.143,z0-.033,w+.094,.233,.073,GREEN)
    box(x,-.127,z1-.123,w,.079,.042,GREEN)
    for j in range(1,round(w/.183)):
        box(x-w*.5+j*w/round(w/.183),-.106,z1-.071,.023,.061,.11,GREEN)
    if shelf:
        with frame(x-.376*w,.143,0):eyewear(w*.753,z1-.246,z0+.451,CLOUD,Random(round(927*x)),5)
def fashion(x,y,b,w,h):
    # A small original window display print in enamel and ochre, drawn with
    # separate inlay shapes. A repeated circle is echoed in the frame stock.
    box(x,y,b+.5*h,w,.036,h,t.M('E7E2CB','glow'))
    ochre=t.M('BF8A4C');stone=t.M('B9BBB2')
    with frame(x,y-.024,b):
        def ellipse(u,v,rx,rz,depth,c,angle):
            with frame(u*w,-depth,v*h,0,angle):
                face([(rx*w*cos(j*pi/20),0,rz*h*sin(j*pi/20)) for j in range(40)],c)
        ellipse(-.048,.747,.231,.229,.01,stone,-.301)
        ellipse(.009,.778,.194,.161,.015,ochre,-.241)
        ellipse(.017,.757,.137,.152,.023,CREAM,-.247)
        for j in [-1,1]:
            gg.ring((.066+j*.089)*w,-.043,h*.823,.083*w,.011,TEAK)
        ellipse(.07,.29,.237,.284,.021,WHITE,-.344)
        ellipse(.135,.427,.079,.228,.03,ochre,-.224)
        t.vpoly([(-.5*w,.033),(-.5*w,.31*h),(.26*w,.043)],-.032,-.024,ochre)
def brand(x,z,size=.212,width=1.966):
    label('J I M M Y   F A I R L Y',x,-.477,z,size,t.M('181617'),font='Sans',max_width=width)
def store(w,h,front,r):
    top=h-.844
    bay=[(.072,.383),(.451,.594),(.661,.937)] if front else [(.064,.223),(.254,.403),(.479,.701),(.772,.964)]
    s=.818 if front else .573
    left=0
    for j,(start,end) in enumerate(bay):
        p,q=start*w,end*w
        mid=(p+q)*.5
        box((p+left)*.5,-.077,(h-.651)*.5,p-left,.397,h+.67,PAPER)
        for dz in (.655,1.053):
            box((p+left)*.5,-.273,dz,p-left,.019,.012,t.SILL)
        left=q
        if front or j:
            base=s+(.167 if not front and j==3 else 0)
            box(mid,-.058,(base-.677)*.5,q-p,.364,base+.689,PAPER)
            box(mid,-.069,top+.284,q-p,.431,.627,PAPER)
            pane(mid,base,top-.007,q-p,j>1 if front else j>=2)
            if front and j==1:
                fashion(mid,.035,base+.059,q-p-.105,top-base-.216)
            elif (front and not j) or not front and j==1:
                fit.olive_tree(mid-.323,.708,.504,r)
                box(mid+.567,.654,.714,1.046,.615,.501,OAK)
                box(mid+.567,.664,.986,1.189,.741,.05,LIME)
            else:
                box(mid,.876,.729,(q-p)*.846,.633,.465,OAK)
                box(mid,.876,.997,(q-p)*.899,.683,.087,CREAM)
                for k in range(3):
                    glasses(mid-.494+.503*k,.611,1.091,BLACK)
        else:
            height=footing.here(mid,-.613)+.057
            # Side lobby separated from the sales area, with a real flight.
            for x in (p-.04,q+.04):box(x,.665,1.653,.121,1.597,3.649,PAPER)
            box(mid,1.254,(top+height)*.5,q-p,.151,top-height,BLACK)
            for k in range(3):
                box(mid,.167+.297*k,height-.14+k*.168,q-p,.312,.302,END)
                box(mid,.021+.297*k,height-.019+k*.168,q-p,.055,.047,t.SILL)
            for k in (-1,1):
                sc.panel_door(mid+k*(q-p)*.226,.987,height+.336,(q-p)*.444,2.389,INK)
            box(mid,.543,top+.297,q-p,1.527,.623,PAPER)
            av.steps(mid,height,q-p,-.228)
    box((left+w)*.5,-.098,(h-.643)*.5,w-left,.367,h+.669,PAPER)
    box(w*.5,-.141,h-.421,w,.626,.844,PAPER)
    for a in (h-.032,top-.008):box(w*.5,-.353,a,w,.244,.068,WARM)
    if front:
        brand(w*.219,h-.404,.221,1.957);brand(w*.817,h-.404,.221,1.957)
    else:
        brand(w*.556,h-.405,.216,1.915);brand(w*.863,h-.405,.216,1.915)
        lane.louvre(w*.319,h-.412,1.742,.712,.476)
    for j in range(int(w/.534)):
        t.panel((j+.5)*.534,-.277,.357,.012,.376,t.M('B5AA9A','trim'))
def canopy(x,z,w):
    # Arched sheet with folded seams and a true underside looking down
    # towards the park. Recess at both ends, forward projecting barrel.
    with frame(x,0,z):
        R=w*.5
        for k in range(21):
            a=k*pi/21;c=(k+1)*pi/21
            A=(R*cos(a),R*.735*sin(a));B=(R*cos(c),R*.735*sin(c))
            face([(A[0],-.161,A[1]),(A[0],-1.142,A[1]),(B[0],-1.142,B[1]),(B[0],-.161,B[1])],TEA)
            for y in (-1.129,-.686,-.282):
                beam((A[0],y,A[1]),(B[0],y,B[1]),.024,GREEN,7)
            if not k%5:beam((A[0],-.161,A[1]),(A[0],-1.117,A[1]),.013,t.LEAD,6)
        for s in (-1,1):
            box(s*R,-.61,-.067,.231,1.103,.134,GREEN)
            beam((s*R,-.249,-.582),(s*R,-.962,-.039),.034,IRON,7)
        beam((-R,-1.077,-.051),(R,-1.077,-.051),.021,BLACK,7)
        box(0,-.768,.632,.515,.075,.056,SHINE)
def end(w,b,e,r):
    x=w*.5
    low=footing.here(x,-.316)+.061
    # Shallow rustication on the projecting piers. The main doorway turns on
    # the short edge of the plot and the triangular pediment faces the tower.
    for i in (-1,1):
        xx=x+i*(x-.224)
        box(xx,-.063,1.914,.464,.509,4.586,BATH)
        for j in range(1,10):
            zz=.271+j*.387
            box(xx,-.217,zz,.516,.369,.372,COPING)
        box(xx,-.047,low+.166,.577,.711,.344,END)
        for dz,ww in ((.031,.581),(-.066,.613),(-.124,.513)):
            box(xx,-.158,3.071+dz,ww,.528,.086,BATH)
    box(x,-.052,b-.541,w,.434,1.146,BATH)
    ms.opening(.446,w-.446,3.162,GREEN,2,(0,1),0,2.727,low)
    for s in (-1,1):
        beam((x+s*.137,-.282,low+.687),(x+s*.137,-.282,low+1.457),.022,GOLD,10)
    av.steps(x,low,w-.757,-.282)
    canopy(x,3.228,1.941)
    y1=b+.322;y2=e-2.866
    gg.reveal(w,b,y2-.733,[(x,1.209,y1,y1+2.411)],BATH)
    gg.reveal(w,y2-.733,e,[(x,1.112,y2,y2+1.428)],BATH)
    for y,ht,width in [(y1,2.411,1.209),(y2,1.428,1.112)]:
        t.sash(x,y,width,ht,r,W,rows=1)
        box(x,-.092,y+ht*.5,.038,.079,ht-.105,W)
        box(x,-.146,y-.056,width+.278,.305,.126,COPING)
        box(x,-.159,y+ht+.094,width+.305,.335,.172,COPING)
        for s in (-1,1):box(x+s*(width*.5+.114),-.175,y+ht*.5,.194,.191,ht+.093,COPING)
    ch.head(x,y1+2.525,1.519,1)
    ms.railcap(w,e,BATH)
    ch.head(x,e-.434,w-.21,1)
    box(x,-.19,b+.09,w,.459,.133,t.LEAD)
    for n in range(17):
        for xx in (.153,w-.159):box(xx,-.133,b+.309+n*.419,.379,.383,.404,COPING)
def parapet(w,b,e):
    for j in range(30):
        z=.188+j*(e-.817)/30
        box(.229,-.125,z,.474,.362,(e-.817)/30-.019,END if j<10 else COPING)
    # The parapet eases down over the first bay only.
    pts=[(0,e-.127),(1.872,e-.127),(1.872,e+.017)]
    for j in range(15):
        a=j*pi/28
        pts.append((1.689-.874*sin(a),e+.508-.483*cos(a)))
    pts.append((0,e+.512))
    t.vpoly(pts,-.251,.126,COPING)
    for (x0,z0),(x1,z1) in zip(pts[2:-1],pts[3:]):
        beam((x0,-.092,z0+.039),(x1,-.092,z1+.039),.081,t.SILL,8)
    box(.317,-.083,e+.289,.259,.292,1.017,END)
    sphere(.317,-.082,e+.793,.121,.124,.141,COPING,10,5)
    box(.437,-.323,b+.547,.641,.057,.443,t.M('57616A','metal'))
    for j in range(6):box(.458,-.358,b+.677-j*.056,.431,.016,.019,IVORY)
def rear(w,b,e,r):
    # A stepped, partly blind elevation against Park Row, with a painted
    # gulley, vertical soil stacks and a low semicircular landing window.
    box(w*.5,-.043,b+.252,w,.363,.433,SIDE)
    box(w*.5,-.181,b+.476,w,.363,.14,t.LEAD)
    windows=[(.168*w,b+.562,1.039,1.908),(.225*w,b+3.431,.994,1.134),
             (.426*w,b+2.497,1.012,1.79),(.362*w,e-1.329,1.052,.836),
             (.644*w,e-3.417,.947,.741)]
    for x,zz,ww,hh in windows:
        with frame(0,-.133,0):t.sash(x,zz,ww,hh,r,t.IVORY,rows=2)
    x=w*.394
    with frame(0,-.138,0):
        av.semicircle(x,b+.613,-.081,.557,.525,WARM)
    q=w*.554
    z0=e-4.49;z1=e-.913
    # Sloping cap and three blank window recesses in the built-out wall.
    t.vpoly([(q,b+.527),(w,b+.527),(w,z1),(q,z0)],-.174,.129,SIDE)
    for x,y,wx,hh in [(w*.625,b+.529,1.071,1.634),(w*.904,b+.516,.823,1.541),
                      (w*.905,e-3.024,.859,1.052)]:
        h=min(hh,z0+(z1-z0)*(x-wx*.5-q)/(w-q)-y-.071)
        if h<.168:continue
        box(x,-.177,y+.5*h,wx,.082,h,t.M('AC9F8C','render'))
        for s in (-1,1):box(x+s*(wx*.5+.054),-.199,y+.5*h,.101,.146,h+.067,SIDE)
        box(x,-.227,y+h+.034,wx+.21,.171,.097,SIDE)
        box(x,-.209,y-.044,wx+.111,.128,.091,cl.DARK)
    beam((q,-.201,z0),(w,-.201,z1),.066,t.SILL,6)
    for x in (w*.514,w*.577):
        with frame(x,-.143,b+.203):t.pipe(0,e-b-.119,r,-.194)
    # Dog-leg the smaller outlets below the sills, with a continuous fall to
    # the painted soil pipe and collars where the branches meet.
    for path in [[(.301,2.674),(.301,2.384),(.312,2.316),(.506,2.187),(.514,2.064)],
                 [(.418,5.316),(.418,5.021),(.427,4.967),(.505,4.896),(.514,4.771)],
                 [(.239,2.952),(.239,2.748),(.247,2.687),(.294,2.564),(.301,2.464)]]:
        pts=[(w*x,-.337,b+z) for x,z in path]
        beam((pts[0][0],-.098,pts[0][2]),pts[0],.051,t.SILL)
        for a,c in zip(pts,pts[1:]):
            beam(a,c,.054,t.SILL,9)
            sphere(*a,.055,.055,.055,t.SILL,9,5)
        cyl(*pts[-1],.076,.123,LEAD,9)
        for j in (.21,.81):
            a,c=pts[2:4]
            x,_,zz=[s+j*(t0-s) for s,t0 in zip(a,c)]
            beam((x-.023,-.337,zz),(x+.023,-.337,zz),.066,t.COPPER)
            box(x,-.239,zz,.036,.183,.08,t.IRON)
    for x in (w*.514,w*.577):
        cyl(x,-.337,b+.655,.091,.142,IRON)
        beam((x,-.337,b+.672),(x,-.469,b+.461),.067,IRON)
        box(x,-.385,b+.424,.325,.23,.145,LEAD)
    for j in range(10):
        with frame(0,.095,0):av.rain_marks(w*(j+.37)*.1,b+.391,e-.577,r,2.142)
    for j in range(21):
        z=b+.478+j*.337
        box(w-.153,-.166,z,.383,.361,.325,COPING)
    # Low road-name sign on two metal posts outside the door.
    x=w-1.394
    low=footing.here(x,-.557)
    for s in (-1,1):cyl(x+s*.735,-.569,low+.596,.039,1.283,BLACK,8)
    box(x,-.569,low+1.133,1.524,.072,.228,BLACK)
    label('PARK  ROW',x,-.613,low+1.128,.161,W,font='Roman')

def triangle_roof(L,r):
    # Two slate hip tiles run into a box gutter. The valley roofs behind
    # them rise at right angles to one another on the tapering plot.
    a,b,c,d,e=L
    clay=t.M('9B5039','slate');light=t.M('B06A49','slate');late=t.M('744637','slate')
    def zpt(p,h):return (*p,h)
    def east(y):return lane.mix(b,c,y/c[1])
    def south(x):return lane.mix(e,d,(x-e[0])/(d[0]-e[0]))
    def patch(nodes,col,rows=0):
        lane.deck([p[:2] for p in nodes],[p[2] for p in nodes],col,SIDE,54.641)
        if rows:
            def blend(u,v,t0):
                t2=Vector(u).lerp(Vector(v),t0)
                return tuple(t2+Vector((0,0,.008)))
            for k in range(1,rows):
                beam(blend(nodes[0],nodes[-1],k/rows),blend(nodes[1],nodes[-2],k/rows),.012,cl.DARK if col!=SLATE else LEAD,5)
    A=(.017,.136,54.852);B=zpt(east(.136),54.852);C=zpt(c,55.218)
    E=zpt(e,55.342);F=zpt(south(2.486),55.369)
    P=(2.603,2.944,57.592);Q=zpt(east(2.944),57.592)
    V=(3.376,4.718,56.673);T=zpt(east(4.718),56.673)
    D=zpt(d,55.927);R=(5.021,4.772,57.527);S=zpt(south(5.021),57.313)
    K=(6.842,4.718,56.546);U=(6.791,6.219,56.516)
    J=(9.651,6.626,57.616);I=zpt(east(6.626),57.588)
    G=(8.824,9.363,56.631)
    patch([A,B,Q,P],SLATE,14)
    patch([A,P,E],SLATE)
    patch([E,P,V,F],SLATE)
    patch([P,Q,T,V],t.M('544E49','slate'),9)
    patch([F,V,R,S],clay,7)
    patch([R,K,D,S],light,7)
    patch([K,U,D],late)
    patch([K,T,I,J,U],late)
    patch([U,J,G,D],clay,8)
    patch([J,I,C,G],late,10)
    for u,v in ((P,Q),(A,P),(P,E),(Q,B),(P,V),(V,T),(R,S),(I,J),(J,U),(J,G),(C,I)):
        beam(u,v,.067,LEAD if u in (P,A,Q,V) else t.M('A4664C','trim'),9)
    for u,v in ((E,F),(F,S),(S,D),(D,G),(G,C)):
        beam(u,v,.114,t.SILL,7)
    for x in (4.476,9.467):
        with frame(x,1.556,56.305,roll=.766):
            box(0,0,.065,1.176,1.518,.188,t.LEAD)
            box(0,0,.171,.963,1.314,.048,t.GLAZES[1])
            box(0,0,.197,.053,1.331,.037,W)
    for x,y,h in [(11.062,3.161,3.517),(6.968,6.599,2.679)]:
        with frame(x,y,55.117):
            rt.stack(0,0,h,r,t.M('97523E','brick'),True,False)
def build(L,z,r):
    w=L[1][0]
    b=47.969-z;e=55.892-z
    d=dist(L[2],L[4]);x=w*.5
    # A single chamfer at the entry. The residual bend at the blind return
    # is within the depth of the masonry. No stock shell behind the windows.
    prism(L,-.654,.451,END)
    prism(L,.45,.476,t.M('A8845C'))
    prism(L,b-.934,b+.036,WARM)
    prism(L,b-.016,e-1.023,SIDE)
    box(x,.04,e-.575,w,.232,1.17,BATH)
    box(w-.238,5.424,b*.414,.291,10.998,b+.414,PAPER,.036)
    gg.reveal(w,b,b+.331,[],PAPER)
    cornice(w,e,b+.285,BATH,[w*q for q in (.228,.486,.682,.863)],(2,2),1.042,
              [(b+.833,2.412),(e-2.941,1.453)],r,False)
    box(w*.5,-.166,b+.226,w,.279,.146,WARM)
    store(w,b,True,r)
    parapet(w,b,e)
    with at(L[2],L[4]):
        store(d,b,False,r)
        rear(d,b,e,r)
    with at(L[4],L[0]):end(dist(L[4],L[0]),b,e,r)
    for x,y in [(4.477,1.993),(8.582,2.057),(6.168,3.815),(8.778,5.576)]:
        ch.lamp(x,y,b-.941,.416)
        shoplight(x,y,b-1.122,1.793,99,(1,.809,.632))
        box(x,y,.768,1.444,.443,.598,fit.RAW)
        box(x,y,1.077,1.476,.524,.068,CREAM)
        for k in range(4):
            glasses(x-.493+k*.324,y-.053,1.148,r.choice([BLACK,GOLD,TEAK]))
    with frame(0,0,-z):triangle_roof(L,r)
