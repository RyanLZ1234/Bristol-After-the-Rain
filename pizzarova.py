"""Bristol 2–4 Park Street, including the canted entrance. All shop details
are modelled, with estimated fitting-out behind the shop glass. The painted
pizza roundel is separately calibrated in corner.py to the portrait.
"""
from kit import *
import kit,terrace as t,streetlife as st
from random import Random
from college_stops import relative_level
FRAME=t.M('21262A')
PLATE=t.M('96A8AA','plate.glass')
TIMBER=t.M('A9653D')
PAD=t.M('EBE5CE')
RED=t.M('B71F28')
LAMP=t.M('FFC176','glow')
def shell(p,mini,z):
    # Real plan behind the chamfer. The old rectangular fit-out protruded
    # beyond the cant, and a solid party wall crossed the Unity window.
    a,b=p[:2]
    with frame(*a,z,atan2(b[1]-a[1],b[0]-a[0])):
        q=t.local_coords(p)
        prism(q,min(mini-z,-3.51),-.124,t.KERB)
        prism(q,-.125,-.054,t.M('82593D'))
        prism(q,2.983,3.097,t.M('CAB999'))
        for i in range(3,len(q)):
            (x,y),(u,v)=q[i],q[(i+1)%len(q)]
            L=hypot(u-x,v-y)
            with frame(x,y,0,atan2(v-y,u-x)):
                box(.5*L,.073,1.467,L+.037,.16,3.167,t.M('A28B71','stone'))
        for x in [.119,4.842,6.335,9.678]:
            box(x,.26,1.424,.376,.651,3.243,t.M('BCAC8B','stone'))
        box(5.451,2.849,1.451,10.76,.181,3.104,t.M('926345','render'))
        interior()
        kitchen()
def interior():
    # Shared interior visible from the entrance bevel and the main return.
    r=Random(217)
    for x in [2.912,7.924,11.376]:
        shoplight(x,.882,2.871,2.117,29.4,(1.,.745,.555),.666)
        for k in (-1,0,1):
            xx=x+k*.603
            cyl(xx,1.014,2.579,.009,.838,t.IRON,6)
            cyl(xx,1.014,2.152,.131,.121,FRAME,16,.068)
            sphere(xx,1.014,2.061,.067,.067,.06,LAMP,10,5)
    for a,b in [(.3,1.22),(2.23,4.472),(6.55,9.424),(10.117,12.315)]:
        w=b-a;x=(a+b)*.5
        box(x,1.107,.486,w,.717,1.03,t.M('754632'))
        box(x,1.058,1.021,w+.072,.803,.069,t.M('B37643'))
        for j in range(round(w/.073)):
            box(a+.034+j*.073,.743,.509,.068,.065,.917,r.choice([TIMBER,t.M('954F32'),t.M('C58E52')]))
        for k in range(4):
            xx=a+.12+.117*k
            for m in range(3):cyl(xx,.917,1.079+.026*m,.067,.025,PAD,12)
            cyl(xx,1.112,1.206,.044,.31,r.choice([t.BRASS,t.COPPER,t.M('324532')]),10,.033)
        if w>1.4:
            box(b-.323,1.003,1.117,.431,.351,.147,FRAME)
            with frame(b-.323,1.132,1.274,0,0,-.35):box(0,0,0,.408,.074,.269,t.INK)
        if x>10.:continue
        box(x,2.609,1.922,w*.829,.155,1.222,FRAME)
        label('P I Z Z A',x,2.519,2.277,.196,PAD,0,w*.61,'Sans')
        for j in range(9):
            box(x,2.519,2.113-.078*j,w*r.uniform(.49,.722),.013,.015,PAD)
    for j in range(3):box(5.407,1.672,.372+j*.416,1.031,2.267,.372,t.M('675950'))
    # Curved red sign tube hung within the left bay.
    with frame(2.856,.362,2.043,0,-.261):
        neon=t.M('FD4D29','glow')
        pts=[(-.413,.301),(.0,-.456),(.412,.299)]+[(.412*cos(a),.301+.223*sin(a))for a in np.linspace(0.,pi,14)]
        st._chain([(u,0,w)for u,w in pts],.022,neon,7)
        for x,z in [(-.14,.173),(.091,.066),(.073,.287),(-.063,-.097)]:st._arc(x,-.013,z,.063,0,tau,neon,.011,14)
        for x in [-.318,.318]:cyl(x,0,.686,.008,.571,FRAME,6)
        shoplight(0,.056,.351,.356,6.73,(1.,.096,.039),.231)
def pane(a,b,door=False,base=.519):
    x=(a+b)*.5;w=b-a;h=2.985;y=-.164 if not door else .016
    q=.092 if door else base
    t.panel(x,y,(h+q)*.5,w,h-q,PLATE)
    for X in [a,b]:box(X,y-.016,1.506,.063,.149,3.167,FRAME)
    for z in [h,2.452,q]:box(x,y-.016,z,w,.133,.064,FRAME)
    if door:
        box(x,-.133,.047,w,.562,.229,t.SILL)
        box(x,-.317,.149,w,.244,.042,t.KERB)
        box(x,.046,.141,w,.294,.048,t.WOOD)
        box(x,y-.007,.19,w,.106,.094,FRAME)
        for s in [-1,1]:box(x+s*(w*.5-.078),y,1.302,.056,.082,2.298,FRAME)
        cyl(b-.193,y-.138,1.281,.019,.562,t.LEAD,10)
        for z in [1.044,1.531]:beam((b-.193,y-.14,z),(b-.193,y,z),.013,t.LEAD,7)
    else:
        tiles(a,b,q)
def tiles(a,b,q):
    # Two alternating four-petal ceramic patterns set out from one grid.
    n=max(1,round((b-a)/.188));w=(b-a)/n
    box((a+b)/2,-.105,(q-.47)/2,b-a,.301,q+.47,t.M('8D8071','concrete'))
    for i in range(n):
        x=a+w*(i+.5)
        for j in range(3):
            z=q-.103-.181*j
            m=(t.M('843F32'),t.M('29716E'),t.M('A57B47'),t.M('3F5955'))[(i+j)%4]
            t.panel(x,-.261,z,w-.005,.176,PAD)
            for k in range(4):
                with frame(x,-.266,z,0,k*pi/2):
                    face([(-.027,0,.041),(0,0,.014),(.027,0,.041),(0,0,.083)],m)
                    face([(.067,0,.036),(.088,0,.081),(.037,0,.071)],t.INK)
            box(x,-.268,z,.025,.008,.025,t.BRASS)
    box((a+b)*.5,-.18,q-.008,b-a,.338,.038,t.LEAD)
def shop(w):
    for j,(a,b,word) in enumerate([(0,.369,'PIZZAROVA'),(.369,.49,''),(.49,.742,'PIZZA'),(.742,1.,'EAT IN &')]):
        left=a*w+.267;right=b*w-.267;d=right-left;x=(left+right)*.5
        if not word:
            box(x,.032,1.531,d,.378,3.111,t.INK)
            for k in range(8):box(left+d*(k+.5)/8,-.205,1.415,.021,.042,2.783,t.LEAD)
            for z in [.243,1.356,2.731]:box(x,-.221,z,d,.052,.03,FRAME)
            box(x-.246,-.233,1.226,.067,.036,.273,t.BRASS)
            beam((x,-.064,2.944),(x,-.399,2.944),.131,t.LEAD,14)
            beam((x,-.401,2.944),(x,-.416,2.944),.113,t.INK,14)
            continue
        if j==0:
            X=[left,left+.809,left+1.796,left+2.975,right]
            for i,(p,q) in enumerate(zip(X,X[1:])):pane(p,q,i==1,.625)
            for i,k in enumerate(('HAND','MADE','SOUR','DOUGH','PIZZA')):
                label(k,left+.394,-.203,2.154-.259*i,.226,PAD,0,.683,'Narrow')
            # Single set of type metrics for the face and the painted rim.
            # Enlarging the whole name made the two ends drift off-register.
            label(word,x,-.059,3.55,.71,RED,0,None,'Narrow',outline=.024)
            label(word,x,-.071,3.55,.71,t.WHITE,0,None,'Narrow')
        else:
            if j==2:
                pane(left,x,False,.536);pane(x,right,False,.536)
                label(word,x,-.068,3.548,.647,RED,0,d*.926,'Sans')
            else:
                sections=np.linspace(left,right,4)
                for m,n in zip(sections,sections[1:]):pane(m,n,False,.491)
                for h,k in [(3.713,word),(3.423,'TAKEAWAY')]:
                    label(k,x,-.053,h,.332,RED,0,d*.788,'Sans')
        box(x,-.127,3.115,d,.248,.187,FRAME)
        box(x,-.249,3.124,d-.153,.253,.093,t.WHITE)
        with frame(x,-.343,3.064,0,0,.221):
            box(0,0,0,d-.064,.377,.041,FRAME)
            box(0,-.166,-.063,d-.071,.043,.117,t.M('292F30','fabric'))
        for X in (left+.025,right-.025):box(X,-.213,3.124,.064,.436,.181,FRAME)
def table(n,L,guests=False):
    # Slatted spruce benches and folding galvanised-steel frames. Each foot
    # lands separately. Keep the tables level on the shallow street slope.
    alloy=st.zinc;recess=st.edge
    r=Random(884+n)
    colours=[t.M(c,'paint')for c in ('A67448','B77546','95623D','BD8850','A97543','985832')]
    owner=kit._current
    for x,w,h in [(0,.593,.761),(-.609,.255,.461),(.609,.255,.461)]:
        N=5 if x==0 else 2
        for j in range(N):
            u=x+(j+.5-N*.5)*w/N
            box(u,0,h-.015,w/N-.004,L,.03,r.choice(colours))
            for k in (-1,1):
                cyl(u,L*.362*k,h+.001,.0062,.004,recess,7)
        for k in [-1,1]:
            v=L*.362*k
            box(x,v,h-.045,w-.066,.051,.034,st.bare)
            j=.36*w
            def foot(s):
                X=x+s*(j+.026);Y=v+.044*k
                Z=relative_level(X,Y)+.0019
                control('Pizzarova foot %d %.3f %.3f'%(n,X,Y),X,Y,Z)
                box(X,Y,Z+.009,.043,.056,.024,recess)
                beam((X,Y,Z+.116),(X,Y,Z+.013),.017,alloy,8)
                beam((X,Y,Z+.113),(x+s*j,v,h-.047),.017,alloy,8)
                beam((X,Y,Z+.19),(x-s*j,v,h-.129),.0083,st.bare,7)
                return (X,Y,Z+.084)
            beam(foot(-1),foot(1),.017,alloy,8)
            beam((x,v,h-.063),(x,v*.21,h-.206),.012,st.bare,7)
        if guests and x:
            i=301 if x<0 else 314
            key=('Street | Walkers','Dining  /  table %d %d'%(n,i))
            setgroup(*key)
            with frame(x,-.064 if x<0 else .117,h,-.064 if x<0 else pi+.047):
                st._waiting(i,0,relative_level)
            commit(key);setgroup(*owner)
    if not guests and n!=1:return
    tray=t.M('BA9562');crust=t.M('C28B4E')
    box(0,-.207,.771,.372,.384,.021,tray)
    cyl(0,-.207,.793,.157,.028,crust,22)
    cyl(0,-.207,.808,.139,.011,t.M('E5B362'),22)
    for k in range(8):
        a=k*tau/8
        cyl(.097*cos(a),-.207+.101*sin(a),.821,.023,.009,RED,9)
    for x in (-.178,.181):
        cyl(x,.151,.847,.047,.172,st.cream,10,.059)
        cyl(x,.151,.932,.059,.018,FRAME,10)
        cyl(x,.151,.941,.053,.008,st.cream,10)
def binbox():
    for x in [-.281,.281]:
        for y in [-.237,.237]:box(x,y,.037,.068,.063,.134,st.iron)
    st._plate(0,0,.606,.686,.562,1.153,.032,st.iron)
    for j in (0,pi):
        with frame(0,0,0,j):
            st._plate(0,-.295,.624,.627,.058,1.118,.021,st.edge)
            st._plate(0,-.329,.588,.547,.018,.991,.016,st.black)
            box(0,-.342,.598,.507,.01,.922,t.M('273039'))
            for i,k in enumerate(('BIN','YOUR','BUTT','HERE')):
                label(k,0,-.355,.919-.083*i,.093,st.cream,0,.437,'Sans')
            with frame(0,-.351,.321,0,-.091):
                box(0,0,.042,.043,.017,.163,st.cream)
                box(0,0,-.073,.044,.018,.082,st.orange)
                box(0,0,.142,.043,.015,.032,st.rust)
            with frame(0,0,0,pi/2):
                st._plate(0,-.353,.912,.473,.026,.245,.041,st.edge)
                st._plate(0,-.376,.931,.426,.024,.193,.037,st.black)
                for i,k in enumerate(('Keep Bristol','Clean & Green')):
                    label(k,0,-.346,.251-.073*i,.058,st.cream,0,.509,'Sans')
    for i in range(11):
        a=(i-5)*.076
        with frame(.801*sin(a),0,.418+.801*cos(a),0,a):
            box(0,0,0,.063,.651,.044,st.edge)
    box(0,0,1.245,.318,.372,.013,st.iron)
    for i in range(7):box((i-3)*.039,0,1.254,.003,.328,.004,st.bare)
def wheelie():
    # Recessed handles and red plastic lid with captive axle.
    m=t.M('BA2833','paint')
    for j in [-1,1]:
        beam((j*.236,.174,.121),(j*.309,.174,.121),.121,st.rubber,14)
        beam((j*.309,.174,.121),(j*.317,.174,.121),.057,st.bare,10)
        box(j*.231,.0,.563,.046,.449,.766,m)
    box(0,0,.521,.511,.453,.829,m)
    box(0,0,.955,.597,.534,.056,m)
    box(0,0,.989,.631,.554,.049,t.M('8F1D26'))
    box(0,0,1.033,.586,.517,.061,m)
    st._plate(0,-.238,.636,.262,.011,.243,.036,st.cream)
    label('TRADE',0,-.254,.641,.056,m,0,.244,'Sans')
    beam((-.291,.303,1.053),(.291,.303,1.053),.026,m,10)
    for x in [-.201,.201]:box(x,.268,1.017,.056,.121,.103,m)
def street(occ):
    from street_assets import fix,edge
    st._init()
    for i,(s,d,a) in enumerate([(8.954,8.756,-.022),(10.879,8.794,.026),(12.967,8.941,-.017),(15.981,8.764,-.049)]):
        with fix(s,d,'Pizzarova • courtyard table %d'%(i+1),occ,1.216,a,'Street | Furniture'):
            table(i+1,1.681 if i<3 else 1.72,i==3)
    with fix(20.172,5.504,'Bristol • litter and recycling',occ,.539,pi/2-.088,'Street | Furniture'):
        binbox()
    with fix(58.226,-5.293,'St George’s • red bin',occ,.429,.052,'Street | Furniture'):
        wheelie()
    for sign,row in [(1,[20.183,24.144,28.612,32.496,36.387,38.961]),
                     (-1,[26.539,29.831,32.971,35.925])]:
        for i,s in enumerate(row):
            d=edge(s,sign)+sign*(.328 if i%2 else .369)
            with fix(s,d,'Viaduct • bollard %+.3f'%(s*sign),occ,.237,0,'Street | Furniture'):
                st._lathe(0,0,[(-.07,.111),(.027,.109),(.047,.122),(.083,.115),(.102,.085),
                        (.704,.067),(.716,.078),(.751,.078),(.764,.063),(.861,.064),
                        (.868,.099),(.883,.103),(.894,.093),(.942,.018)],st.iron,14)
                cyl(0,0,.843,.067,.017,st.edge,14)
                cyl(0,0,.745,.081,.013,st.brass if i in (1,4) else st.edge,14)
def kitchen():
    # The oven, stools and worktop can be seen from both streets. The
    # open lane between the service counter and the bar is 1.3 m wide.
    brick=t.M('965441','brick');chalk=t.M('D2C9AB','trim')
    steel=t.M('737775','metal');oak=t.M('BA8055')
    box(9.224,4.877,.419,1.677,2.784,1.011,FRAME)
    box(9.233,4.828,.946,1.832,2.881,.122,steel)
    sphere(9.174,4.826,1.031,.876,1.173,.913,brick,24,10)
    cyl(9.178,4.869,2.366,.244,1.419,steel,24)
    cyl(9.178,4.869,1.91,.334,.111,t.LEAD,24)
    with frame(10.006,4.826,1.003,pi/2):
        arc=[(.51*cos(a),.448*sin(a)) for a in np.linspace(0,pi,21)]
        face([(x,-.021,z) for x,z in arc],t.INK)
        for p,q in zip(arc,arc[1:]):beam((p[0],-.04,p[1]),(q[0],-.04,q[1]),.076,brick,8)
        box(0,-.041,.043,.726,.077,.068,t.M('FA7A32','glow'))
        box(0,.02,-.015,1.291,.518,.064,steel)
    box(12.023,5.928,1.441,3.415,.134,3.147,chalk)
    for j in range(6):
        X=10.881+j*.456
        box(X,5.681,.406,.411,.591,.814,oak)
        box(X,5.38,.407,.373,.047,.743,TIMBER)
        box(X,5.348,.682,.108,.039,.022,t.BRASS)
        for h in (.936,1.339,1.702):
            for i in range(3):cyl(X-.101+i*.109,5.663,h+.106,.04,.223,RED if i==1 else t.M('4B492F'),9,.031)
    for h in (.877,1.32,1.685):box(12.022,5.616,h,2.841,.545,.071,steel)
    for k in range(4):
        X=12.394;Y=2.102+.666*k
        cyl(X,Y,.302,.022,.673,t.IRON,9)
        cyl(X,Y,.01,.189,.044,t.IRON,12)
        cyl(X,Y,.651,.195,.074,oak,18)
        with frame(13.766,Y,0):
            cyl(0,0,2.545,.009,.889,t.IRON,6)
            cyl(0,0,2.11,.118,.139,FRAME,12,.061)
            sphere(0,0,2.033,.059,.061,.056,LAMP)
    box(13.721,3.464,.979,.729,2.886,.097,oak)
    for y in (2.264,4.69):
        for x in (13.55,13.993):box(x,y,.452,.049,.073,.992,FRAME)
    for x in (11.39,13.613):shoplight(x,3.476,2.816,1.391,37,(1.,.807,.559),1.992)

def turn(w,j,stone):
    def quoins(x,b,base=-1.154):
        box(x,.018,(base+3.977)*.5,b,.358,3.977-base,t.SILL)
        for k in range(14):
            z=3.808-k*.347
            box(x,-.128,z,b+.026,.282,.312,stone)
            box(x,-.101,z-.147,b+.028,.306,.033,t.SILL)
    def trim(x,b):
        box(x,-.071,3.05,b,.211,.113,t.INK)
        box(x,-.093,3.102,b,.181,.023,t.LEAD)
    if j==1:
        x=w/2;a=.337;b=w-.337;W=b-a
        for X in (.156,w-.156):quoins(X,.329)
        label('2 - 4',x,-.063,3.545,.393,t.INK,0,W*.726,'Sans')
        trim(x,W)
        # Inward-opening glazed leaf, modelled shut in the wet scene. The
        # roundel on the glass keeps the surveyed portrait centre. Raising
        # the transom clears the whole door swing.
        box(x,-.018,-.161,W+.083,.644,.232,t.KERB)
        box(x,-.121,-.067,W+.079,.547,.05,t.SILL)
        box(x,-.282,-.034,W,.061,.013,t.LEAD)
        for X in (a,b):box(X,-.076,1.437,.075,.158,3.062,FRAME)
        for z in (2.371,2.988):box(x,-.086,z,W,.153,.074,FRAME)
        t.panel(x,-.088,2.682,W-.026,.561,PLATE)
        with frame(b-.029,-.115,0):
            xx=-W/2+.051
            t.panel(xx,0,1.146,W-.151,2.279,PLATE)
            for X in (-.029,-W+.117):box(X,0,1.138,.065,.064,2.351,FRAME)
            for z in (2.286,.023):box(xx,0,z,W-.121,.071,.096,FRAME)
            box(xx,-.041,.112,W-.156,.018,.137,t.LEAD)
            for z in (.221,1.189,2.082):cyl(-.006,-.036,z,.021,.116,t.LEAD,10)
            for z in (.746,1.241):beam((-W+.221,.01,z),(-W+.221,-.116,z),.016,t.BRASS)
            cyl(-W+.221,-.119,.993,.019,.525,t.BRASS,9)
        control('2-4 door disc',x,-.215,1.997)
        beam((x,-.119,1.997),(x,-.216,1.997),.288,t.M('AB0A14','glow'),48)
        # Cream spiral of dough and a tail, drawn as a continuous bead.
        with frame(x,-.219,1.997,0,.53):
            pts=[(.045*cos(u)*(.42+u/4),0,.071*sin(u)*(.31+u/5)+.063) for u in np.linspace(0,3.61*pi,41)]
            pts.extend([(-.11,0,-.105),(-.071,0,-.169),(-.012,0,-.237)])
            st._chain(pts,.0063,t.WHITE,6)
        return
    a=.274;b=.685*w;X=(a+b)/2;W=b-a
    for u,d in ((a/2,a),(b+.161,.336),(w-.167,.359)):quoins(u,d)
    box(.701,-.158,4.633,1.306,.061,.219,t.INK)
    box(.701,-.198,4.633,1.271,.025,.191,t.WHITE)
    label('UNITY  ST.',.701,-.218,4.633,.187,t.INK,0,1.209,'Sans')
    trim(X,W)
    for y,m,o in ((-.055,RED,.022),(-.069,t.WHITE,0)):
        label('PIZZAROVA',X,y,3.559,.643,m,0,W*.966,'Sans',outline=o)
    # Fixed transom above four separate sheets of glass.
    t.panel(X,-.139,2.64,W,.701,PLATE)
    for z in (2.266,2.994,.55):box(X,-.148,z,W,.158,.064,FRAME)
    for k in range(5):
        x=a+W*k/4
        box(x,-.143,1.4,.056,.141,1.768 if k not in (0,4) else 3.147,FRAME)
        if k<4:t.panel(x+W/8,-.139,1.413,W/4-.04,1.709,PLATE)
    for x in (a,b):box(x,-.143,2.618,.054,.15,.783,FRAME)
    for x,word,z,limit in ((a+.911,'HANDMADE',2.816,1.704),(a+1.493,'SOURDOUGH PIZZA',2.485,2.917)):
        label(word,x,-.169,z,.351,PAD,0,limit,'Sans')
    tiles(a,b,.55)
    # The slope exposes a fourth, plain course below the patterned skirt.
    box(X,-.108,-.646,W,.277,1.222,t.M('82786E','concrete'))
    box(X,-.214,-.133,W,.131,.131,t.SILL)
    with frame(a+W*.624,.033,1.779,0,-.323):
        neon=t.M('FA3922','glow')
        points=[(-.248,.157),(.0,-.397),(.254,.158)]+[(.25*cos(v),.167+.096*sin(v))for v in np.linspace(.01,pi,13)]
        st._chain([(u,0,v)for u,v in points],.016,neon,6)
        for u,v in [(-.099,.112),(.061,-.036),(.066,.145)]:st._arc(u,-.012,v,.036,0,tau,neon,.009,11)
        for xx in (-.181,.181):cyl(xx,0,.389,.005,.393,t.IRON,5)
        shoplight(0,.094,.256,.27,5.35,(1.,.066,.021),.193)
    # True recessed return with side walls, meter and a barred gate.
    a=b+.312;b=w-.302;X=(a+b)*.5;W=b-a
    box(X,.617,1.383,W+.17,.141,3.444,t.INK)
    for x in (a,b):box(x,.21,1.31,.122,.809,3.506,t.SILL)
    box(X,.11,2.923,W,.494,.208,t.SILL)
    box(X,.107,3.434,W,.201,.872,stone)
    for i in range(3):box(X,-.21+i*.212,-.836+.164*i,W+.051,.373,.344,t.KERB)
    for i in range(8):box(a+i*W/7,.017,.581,.026,.029,1.994,t.WHITE)
    for z in (-.407,.439,1.533):box(X,.006,z,W,.042,.039,t.WHITE)
    box(X,.149,2.12,W,.102,1.138,t.M('55514F','metal'))
    box(X,-.092,3.445,.355,.174,.174,t.IVORY)
    box(X,-.19,3.395,.223,.056,.117,FRAME)
    box(a-.137,-.344,.472,.171,.171,.241,RED)
    box(a-.137,-.441,.525,.12,.034,.083,t.WHITE)
    box(a-.16,-.304,1.639,.121,.084,.185,t.INK)
    box(a-.16,-.352,1.682,.074,.022,.061,t.BRASS)
