"""Oatley's seven western bays. Two pairs of gables flank the three
eaves windows. The small canted oriel is a single storey, as is the much
larger projection to the south. West and east have different eaves."""
from oat_roof import *
from oat_entrance import medallion,leafgate
def top(w,z,Z,r,eye=True):
    # Brick triangle, a thin lead weather, keyed oculus and finial.
    v=[(s,y,h)for y in (-.007,.323)for s,h in [(0.,z),(w,z),(w/2,Z)]]
    mesh(v,[(0,1,2),(5,4,3),(0,3,4,1),(4,5,2,1),(5,3,0,2)],r.choice(bond))
    if eye:medallion(w*.5,-.022,z+.401,.206,r)
    for side in (-1,1):
        theta=atan2(Z-z,w/2)
        L=hypot(w/2,Z-z)
        with frame((2+side)*w/4,.11,(z+Z)/2,0,side*theta):
            box(0,.0,.014,L+.108,.385,.091,lead)
            box(0,-.042,.055,L+.036,.322,.071,r.choice(roofclay))
            for j in range(1,round(L/.495)):
                box(j*L/round(L/.495)-L/2,-.05,.094,.052,.362,.043,r.choice(patina))
    cyl(w/2,.091,Z+.117,.059,.325,strap,10)
    sphere(w/2,.091,Z+.269,.086,.086,.117,r.choice(stock))
    cyl(w/2,.091,Z+.432,.052,.196,strap,10,.004)
def projection(plan,z,Z,r,lights,high,style='nave',floor=67.279):
    for (a,b),num in zip(zip(plan,plan[1:]),lights):
        e=edge(a,b)
        with frame(*e.place()):
            # The stone wraps the angle between lights. The crest is
            # slightly proud of the head and sheds rain onto the jamb.
            span=e.w
            ar=[]
            if num:
                ar.append((span*.5,span-.245,z,Z,num,style))
            slots(span,floor,high,ar,r,phys=high,weather=True)
            course_stone(-.064,span+.064,-.149,z-.204,.161,r,honey,.903)
            cornice(span,Z+.059,r,.814,.082)
            course_stone(-.059,span+.058,-.097,high,.076,r,stock)
            bar(0.,-.036,(z+Z)*.5,.131,.216,Z-z+.26,r.choice(tooled))
            if span>1.4:
                for u in (.22,span-.22):
                    box(u,-.052,high-.069,.158,.184,.271,r.choice(stock))
                    box(u,-.153,high-.036,.089,.073,.092,r.choice(ash))
    plate([(*pt(*p),high+.004) for p in plan],.126,lead)
def west_facade(r,group):
    setgroup(group,'43 Woodland · hall / 2 + 3 + 2')
    a=-.298;b=30.052;z=79.698;Z=83.403
    wing=(a,3.917,8.144,20.601,25.084,b)
    spans=[(a,3.917),(3.917,8.144),(8.144,20.601),(20.601,25.084),(25.084,b)]
    for j,(u,v) in enumerate(spans):
        E=west(u,v,WEST)
        W=E.w;c=W*.5
        with frame(*E.place()):
            panes=[];holes=[]
            centres=[c] if j!=2 else [W/6,W/2,W*5/6]
            for k,x in enumerate(centres):
                if j==0:
                    holes.append((.231,W-.498,69.787,74.097))
                elif j in (3,4):
                    holes.append((.301 if j==3 else .0,W if j==3 else W-.674,69.287,73.811))
                else:
                    panes.append((x,2.884,70.839,73.649,4,'nave'))
                panes.append((x,2.316,74.676,77.114,3,'high'))
                if j!=2:panes.append((x,2.291,78.114,80.647,3,'plain'))
                else:holes.append((x-.934,x+.934,77.905,80.607))
            slots(W,67.202,79.926 if j==2 else 81.151,panes,r,gaps=holes,phys=77.451,weather=True)
            if j in (1,2):
                course_stone(-.002,W+.002,-.116,70.464,.146,r,stock)
            cornice(W,77.557,r,.698)
            if j!=2:
                top(W,81.132,Z,r)
                # Each gable has an actual cross ridge running back into
                # the main ridge, with no horizontal eaves through a window.
                L=WEST-16.452
                for ax in (Edge((W,.135),(W,L)),Edge((.0,L),(.0,.135))):
                    pitch(ax,W/2,0.,0.,81.108,Z-.067,r,goods=False)
                beam((c,.228,Z-.032),(c,L,Z-.032),.084,r.choice(roofclay),11)
                for sign in (0.,W-.062):
                    bar(sign+.029,.279,80.382,.064,.555,1.535,r.choice(bond))
            else:
                # Short cornice segments below the hipped dormers.
                for i in range(4):
                    q=i*W/3
                    x0=max(.0,q-.887);x1=min(W,q+.887)
                    box((x0+x1)/2,-.097,79.594,x1-x0,.405,.254,purlin)
                    beam((x0,-.312,79.686),(x1,-.312,79.686),.063,strap,12)
            if j in (0,2,4):
                for x in ((W-.103,) if j!=2 else (.092,W-.091)):
                    if j in (0,4):
                        # Bath string and copper hopper on the gable joints.
                        rain(x,74.51,80.406,r,-.212)
                        if j==0:
                            beam((x,-.212,74.51),(x+.258,-.213,74.137),.042,pearl[2],12)
                            rain(x+.258,69.712,74.137,r,-.213,head=False)
                        else:
                            beam((x,-.212,74.51),(x,-.278,74.151),.044,pearl[1],10)
                            beam((x,-.278,74.151),(x,-.631,74.151),.044,pearl[1],10)
                    else:
                        rain(x,69.546,79.383,r,-.178)
        if j==2:
            for x in centres:
                dormer(E,x,2.284,77.783,80.637,r)
    projection([(-.107,WEST),(.425,20.939),(3.054,20.951),(3.484,WEST)],70.935,73.673,r,(1,4,1),74.348)
    projection(PARLOUR,70.411,73.544,r,(3,3,5,3,3),74.208)
    # Roof against the east flank of the tower.
    for j,E in enumerate((north(a,16.275,WEST),south(b,18.462,WEST))):
        with frame(*E.place()):
            wall(E.w,67.513,81.165,[],r)
            cornice(E.w,77.557,r,.683)
            if not j:lamp(E.w*.46,74.132,r)
def court_face(group,r):
    setgroup(group,'43 Woodland · upper court, projecting stair and link')
    # Rear-facing court. Setback between the chapel and short service wing.
    for u,v in [(-.438,7.06),(13.912,18.625)]:
        E=east(u,v,12.979);w=E.w
        with frame(*E.place()):
            panes=[]
            for j in range(3 if w>7 else 2):
                x=w*(j+.5)/(3 if w>7 else 2)
                panes.extend(((x,.716,71.236,73.676,1,'casement'),(x,.792,74.713,76.998,1,'plain'),
                              (x,.879,78.197,79.947,2,'cross')))
            slots(w,67.181,80.072,panes,r,phys=74.16)
            cornice(w,77.514,r,.781)
            rain(w-.122,69.906,79.936,r)
    for u,v in ((-.35,7.06),):
        # The low roof behind the green store.
        E=east(u,v,11.014)
        with frame(*E.place()):
            slots(E.w,68.529,73.974,[(2.271,1.443,71.692,73.498,2,'cross'),
                  (5.983,1.146,71.681,73.512,2,'cross')],r,phys=73.974)
            pitch(E,2.372,.191,.167,73.852,75.384,r)
            for x in (.361,5.031):rain(x,70.12,73.72,r)
        e=south(v,11.,13.1)
        with frame(*e.place()):
            wall(e.w,68.49,73.986,[],r)
            face([(0.,0,73.965),(e.w,.0,73.965),(.0,.0,75.454)],r.choice(bond))
    # Main return sits over a stair enclosure with front and side windows.
    E=east(7.042,13.941,9.144)
    with frame(*E.place()):
        slots(E.w,68.63,80.191,[(3.479,2.492,71.509,73.493,4,'casement'),
          (3.479,2.612,74.776,76.994,4,'casement'),],r,gaps=[(2.44,4.53,78.208,80.31)],phys=74.021)
        cornice(E.w,77.58,r,.705)
        rain(.133,70.073,80.04,r);rain(E.w-.248,70.012,80.046,r)
    for side in [0,1]:
        E=south(13.93,9.142,13.099) if side else north(7.053,9.142,13.098)
        with frame(*E.place()):
            slots(E.w,67.95,80.162,[(1.933,.934,74.865,76.766,2,'plain'),(1.933,.954,78.13,79.938,2,'plain')],r)
    # The return beside the chapel is visible through the low yard.
    E=south(-.331,9.53,13.014)
    with frame(*E.place()):
        slots(E.w,68.105,83.346,[(1.809,1.062,71.235,72.737,2,'casement'),
                               (1.809,1.062,74.516,76.091,2,'casement'),
                               (1.809,1.063,77.646,79.316,2,'casement'),
                               (1.809,.638,80.482,81.803,1,'plain')],r,phys=74.232)
        cornice(E.w,80.432,r,.672)
    E=east(-6.717,-.365,10.927)
    with frame(*E.place()):
        panes=[(x,1.164,z,z+1.712,2,'casement')for x in (1.09,4.751)for z in (71.16,74.939,78.254)]
        slots(E.w,68.201,83.292,panes,r,phys=74.201)
        cornice(E.w,80.618,r,.852)
    hip(7.062,13.922,9.152,16.218,80.048,83.084,r,cross=True,nose=(.935,.0),cuts={1:[(2.536,4.898)]})
    dormer(east(7.061,13.924,9.133),3.48,2.478,78.051,80.41,r,3)
def covers(group,r):
    setgroup(group,'43 Woodland · ridges and flues')
    # Width measured across Woodland Road gables, clipped into the hip
    # of the southern return and the two service roofs on the east.
    A=-.279;B=30.163;C=12.984;D=20.026
    hip(A,B,C,D,79.82,83.281,r,depth=0.,nose=(.0,.588),goods=False)
    E=east(A,B,C)
    with frame(*E.place()):
        for u,v in [(11.776,16.271),(23.192,30.207)]:
            box((u+v)/2,-.103,79.714,v-u,.434,.227,purlin)
            beam((u,-.35,79.762),(v,-.35,79.762),.062,strap,12)
    for x,d,lo,Z,n,yaw in [(1.221,13.881,80.486,87.045,3,-.13),(6.042,15.976,81.93,85.289,2,.11),
                   (14.886,17.311,81.863,86.198,4,.032),(20.48,17.014,81.994,85.913,2,.041),
                   (29.182,16.394,82.11,85.329,3,.015),(31.901,11.381,77.511,83.061,1,.10)]:
        flue(x,d,lo,Z,n,r,yaw)
def build(group,r):
    west_facade(r,group)
    court_face(group,r)
    covers(group,r)
