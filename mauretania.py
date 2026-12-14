"""Limestone, freestone carving and surviving liner sign. Park Street 7–11.
The corner elevation is set out on the south-east return from the bridge.
National Heritage List 1208102 and Bristol's 1 m elevation grids. All
measurements in metres. See mauretania_refs.txt for detailed assumptions.
"""
from kit import *
from terrace import panel, vpoly
from terrace_plan import TERRACE
from random import Random
import shaders
import kit,footing
import terrace as t
import university_gate as ug
from university_gate import flat,field,xz_block

def materials():
    global ash,basewash,ledge,capital,old,steel,bronze,spot,framew,glass,tile,black,gilt,red,letter,alum,foot,cream,cafe
    def m(n,c,k='trim'):return mat('Mauretania | '+n,c,k)
    global iron,rain,soot,carved,lead,soft,rolled,magenta,pink,brushed,rust,grain,blackout
    ug.paints()
    ash=m('Limestone','DECDAA','stone.ashlar')
    rain=m('Runoff at coping','CCBC9E','stone.leached')
    soot=m('Cornice streaks','3F433A','sootfall')
    carved=m('Scabbed relief','98876A','trim')
    lead=m('Plinth and lead drip','63625D','metal')
    soft=m('Worn stone patch','BFB392','stone.ashlar')
    rolled=m('Glazier’s roll','ABC7BF','plate.glass')
    magenta=m('Diner stripe','B51E66','paint')
    pink=m('Diner / light','FFB9E4','glow')
    brushed=m('Brushed aluminium','BDBCAF','metal')
    rust=m('Rain and rust','92563A','mineral')
    iron=m('Worn shutters','302F2C','iron')
    grain=m('Ironwork / matte','27231F','iron')
    blackout=m('Roller blinds','B6B2A4','fabric')
    basewash=m('Extension','B9AC92','stone.ashlar')
    ledge=m('Cornice','C8B796')
    capital=m('Carved ashlar','D0C09F')
    old=m('Recessed joints','5F5849')
    steel=m('Iron sign bracket','312F30','iron')
    bronze=m('Hollow pipe','705949','rust')
    spot=m('Soot on fascia','4F493E')
    framew=m('Aged sash','ECE7DB','paint')
    glass=[m('Plate '+str(j),k,'window') for j,k in enumerate(['453F34','4E4B41','3E4442','373737','5A6767'])]
    tile=[m('Broseley '+str(j),k) for j,k in enumerate(['905140','824534','814B36','9D6147','A8604C','734836','884F34'])]
    black=m('Old black','201E20','paint')
    gilt=m('Liner brass','B3923A','metal')
    red=m('Sign housing','981C21','paint')
    letter=m('Scarlet discharge tubes','A11B1B','glow')
    alum=m('Cloud tube','C6BCB1','paint')
    foot=m('Lower sandstone','BB9969')
    cream=m('Painted return','BDAE98','render')
    cafe=m('Painted diner','273738','paint')

def line(p,r,m,n=6):
    for a,b in zip(p,p[1:]):beam(a,b,r,m,n)

def flower(x,y,z,a,sc=1.,fret=False):
    # Three curled lobes, in relief and separately undercut at the head.
    for n in (-1,0,1):
        t=a+n*.48
        ln=(.119 if n else .181)*sc
        q=(x+cos(t)*ln,y-.024*sc,z+sin(t)*ln)
        beam((x,y,z),q,(.022 if fret else .034)*sc,capital,6,.009*sc)
        if not fret:sphere(*q,.019*sc,.025*sc,.027*sc,ledge,6,4)

def carving(x,z,w,scale):
    # Slight ogee freestone hood and a dropped central shell.
    ss=scale
    pts=[(-1,.315),(-.859,.415),(-.532,.453),(-.164,.609),(0,.635),(.164,.609),(.532,.453),(.859,.415),(1,.315)]
    crest=[(x+t*w*.628,z+u*ss) for t,u in pts]
    vpoly([(x-w*.553,z+.021),(x+w*.553,z+.021)]+crest[::-1],-.219,-.106,ledge)
    line([(u,-.238,v) for u,v in crest],.022,capital)
    for s in (-1,1):
        arc=[]
        for j in range(17):
            a=6.63*j/16-2.16
            t=.243*ss*(1-.819*j/16)
            arc.append((x+s*(.331*ss+t*cos(a)),-.265-.030*sin(a),z+.263*ss+t*sin(a)))
        line(arc,.027,old)
        line([(u,v-.023,t+.017) for u,v,t in arc],.018,capital)
        for j in range(3):
            flower(x+s*(.142+.133*j)*ss,-.254,z+(.102+.017*j)*ss,pi/2+s*(j*.27-.22),ss*.91)
        sphere(x+s*.312*ss,-.286,z+.239*ss,.066*ss,.059,.064*ss,capital,7,4)
    for j in range(-3,4):
        theta=j*.244
        beam((x+sin(theta)*.152*ss,-.29,z+.164*ss),(x+sin(theta)*.402*ss,-.352,z+(.115+.349*cos(theta))*ss),.015*ss,capital,6,.035*ss)
    sphere(x,-.308,z+.16*ss,.087*ss,.057,.091*ss,old,8,5)
    sphere(x,-.362,z+.16*ss,.047*ss,.037,.062*ss,capital,8,4)

def leaf(x,y,z,a,l,b,m=None):
    # A cupped leaf with a central rib. Near-edge vertices are stepped to
    # pick up a fine band of shadow when seen along the street.
    m=m or capital
    verts=[]
    for f,rise,d in [(0,.009,.012),(.33,.032,.036),(.74,.058,.073),(1.,.076,.022)]:
        for sign in [-1,0,1]:
            u=f*l;v=sign*b*d/.073
            verts.append((x+u*cos(a)-v*sin(a),y-rise-.029*(sign==0),z+u*sin(a)+v*cos(a)))
    mesh(verts,[(k,k+3,k+4,k+1) for k in (0,1,3,4,6,7)],m)

def medallion(x,z,row,idx):
    k=.745 if row==2 else .912 if row==1 else 1
    with frame(x,-.332,z+.266*k):
        sphere(0,.015,.021*k,.136*k,.094,.14*k,carved,10,5)
        if row==0:
            # Bearded masks below radiating acanthus on the piano nobile.
            sphere(0,-.068,.018,.086,.064,.124,ledge,10,6)
            for s in (-1,1):
                beam((s*.011,-.134,.063),(s*.068,-.124,.059),.021,capital,7,.013)
                sphere(s*.04,-.121,.036,.024,.011,.012,old,7,4)
                leaf(s*.083,-.073,.055,pi/2+s*.62,.123,.026,carved)
                sphere(s*.089,-.061,0,.024,.038,.036,carved,7,4)
            beam((0,-.137,.052),(0,-.154,-.012),.012,capital,6,.024)
            beam((-.042,-.135,-.047),(.042,-.135,-.047),.009,carved)
            for j in range(-2,3):
                leaf(.019*j,-.092,-.053,-pi/2+j*.137,.118-.022*abs(j),.019,capital)
        else:
            for j in range(7):
                leaf(0,-.083,.027,j*tau/7,.131*k,.034*k,ledge if j%2 else capital)
            sphere(0,-.161,.027,.042,.038,.053,carved,8,5)
        for s in (-1,1):
            for j in range(4):
                a=pi/2-s*(.521+.348*j)
                leaf(s*(.279+.029*j)*k,-.003,.036,a,.113*k,.035,ledge if j!=2 else carved)
            leaf(s*.456*k,.052,-.011,pi/2-s*.972,.198*k,.038,carved)

def drip(x,y,z,h,w,r):
    yr=y
    for j in range(4):
        a=x+r.uniform(-.46,.46)*w
        b=h*r.uniform(.336,1.15);q=w*r.uniform(.13,.521)
        face([(a-q*.5,yr,z),(a+r.uniform(-.047,.047),yr,z-b),(a+q*.5,yr,z)],soot)
        yr-=.00074

def sash(x,b,h,w,row,r,idx,side):
    t0=b+h;z=b+h*.5
    panel(x,-.022,z,w+.024,h+.023,black)
    for i in (-1,1):
        zz=z+i*(h-.075)*.25
        y=-.049 if i>0 else -.078
        g=glass[(2*row+3+round(4*x))%len(glass)]
        panel(x,y,zz,w-.072,(h-.065)*.5,g)
        for s in (-1,1):
            box(x+s*(w*.5-.042),y-.024,zz,.063,.054,h*.494,framew)
        if row==2:
            for s in (-1,1):box(x+s*w*.277,y-.018,zz,.018,.027,h*.5,alum)
    if side:
        # Photograph: end sashes have roller blinds, central top sash ajar.
        drop=[(.09,0,.181),(.572,.546,.51),(.239,.0,.037)][row][idx]
    else:drop=r.uniform(.07,.565) if r.random()<.397 else 0
    if drop:
        h1=h*drop
        panel(x,-.081,t0-h1*.5-.054,w-.139,h1,blackout)
        box(x,-.093,t0-h1-.054,w-.13,.04,.024,alum)
    if row==2 and side and idx<2:
        for j in range(2):
            field(x-.512,x+.512,b+.108+j*.382,b+.431+j*.382,-.089,cream if idx==0 else black)
        box(x,-.115,b+.453,1.074,.063,.072,alum)
    for v in [b+.034,z,t0-.036]:
        box(x,-.112,v,w-.051,.063,.056 if v==z else .066,framew)
    for sign in (-1,1):
        xx=x+sign*(w*.5+.048)
        box(xx,-.154,z,.116,.113,h+.039,carved if not side and row<2 else ledge)
        box(xx+sign*.037,-.217,z,.024,.026,h+.029,capital)
        box(xx-sign*.05,-.211,z,.017,.023,h+.029,capital)
        n=round(h/.126)
        if not side and row<2:
            for k in range(n):
                u=b+(k+.5)*h/n
                a=pi/2+sign*(.346 if k%2 else -.346)
                leaf(xx-sign*.004,-.176,u-.054,a,.109,.033,ledge if k%5 else carved)
                sphere(xx,-.249,u,.012,.012,.014,old,5,3)
    box(x,-.164,b-.063,w+.266,.316,.128,ledge)
    box(x,-.226,b-.007,w+.28,.214,.048,framew)
    box(x,-.138,b-.147,w+.188,.189,.052,old)
    box(x,-.145,t0+.017,w+.145,.219,.081,old)
    shaders.runoff(panel,x,b,w,0)
    carving(x,t0+.043,w,1 if row==0 else .891 if row==1 else .691)
    medallion(x,t0+.04,row,idx)

def elevation(w,n,top,r,side=False):
    centres=([w*.265,w*.506,w*.739] if side else [(j+.5)*w/n for j in range(n)])
    for j,(b,h,wid) in enumerate([(5.515,2.502,1.266),(9.312,2.085,1.205),(12.742,1.737,1.161)]):
        b-=.235
        if side and j==2:
            for idx,x in enumerate(centres):
                control('M top sash '+str(idx+1),x,-.074,b+h*.5)
        b0=[4.677,9.038,12.419][j]
        b1=[9.038,12.419,top-.946][j]
        box(w*.5,-.067,(b+b0)*.5,w,.158,b-b0,ash)
        box(w*.5,-.067,(b+h+b1)*.5,w,.158,b1-b-h,rain if j==2 else ash)
        prev=0.
        for idx,x in enumerate(centres):
            l=x-wid*.5
            box((prev+l)*.5,-.067,b+h*.5,l-prev,.158,h,rain if j==2 and not side else ash)
            sash(x,b,h,wid,j,r,idx,side)
            prev=x+wid*.5
            if j==2:
                for side0 in (-1,1):
                    if not side and r.random()<.35:drip(x+side0*.744,-.15,top-.916,r.uniform(.211,.682),.158,r)
                    if not side and r.random()<.26:drip(x+side0*.76,-.151,b-.202,r.uniform(.162,.625),.09,r)
        box((prev+w)*.5,-.067,b+h*.5,w-prev,.158,h,rain if j==2 else ash)
    for z,dep,h,m in [(4.714,.394,.096,ledge),(5.19,.316,.047,old),(5.25,.326,.078,capital),
           (top-.951,.349,.088,ledge),(top-.739,.253,.371,rain),(top-.55,.322,.083,spot),
           (top-.46,.51,.121,ledge),(top-.392,.546,.039,old),(top-.226,.303,.332,rain),
           (top-.044,.364,.068,carved),(top,.418,.044,lead)]:
        box(w*.5,-dep*.471,z,w+.221,dep,h,m)
    # Closely spaced anthemion frieze with alternating curls and cut leaves.
    nrep=round(w/.405)
    for j in range(nrep):
        x=(j+.5)*w/nrep
        box(x,-.254,top-.749,w/nrep-.007,.042,.337,carved if j%9 else ledge)
        for s in (-1,1):
            flower(x+s*.034,-.277,top-.85,pi*.5+s*.718,1.025,True)
            beam((x+s*.174,-.278,top-.869),(x+s*.053,-.303,top-.708),.018,ledge,6)
            leaf(x+s*.014,-.275,top-.844,pi*.5+s*.473,.199,.034,ledge)
        sphere(x,-.346,top-.799,.029,.029,.041,capital,6,4)
    if not side:
        for j in range(n):
            x=w*(j+.5)/n
            beam((x,-.182,4.84),(x,-.658,4.826),.023,steel)
            box(x,-.64,4.865,.354,.141,.127,grain)
            box(x,-.631,4.935,.296,.122,.023,alum)
            beam((x,-.209,4.706),(x,-.641,4.821),.012,steel)
            with frame(x,-.163,0):drip(0,-.014,4.702,.443,.16,r)

def neon(w):
    # Circular tube and backing channel. Original Park Street sign has ten serif capitals.
    strokes={'M': [[(0,0),(0,1),(.51,.046),(1,1),(1,0)]],
     'A': [[(0,0),(.49,1),(1,0)],[(.19,.378),(.795,.378)]],
     'U': [[(0,1),(0,.236),(.094,.099),(.261,.007),(.68,.007),(.892,.085),(1,.24),(1,1)]],
     'R': [[(0,0),(0,1),(.625,1),(.864,.906),(.937,.787),(.954,.663),(.859,.557),(.645,.459),(0,.459)],[(.449,.459),(1,0)]],
     'E': [[(1,1),(0,1),(0,0),(1,0)],[(0,.503),(.717,.503)]],
     'T': [[(0,1),(1,1)],[(.5,1),(.5,0)]],
     'N': [[(0,0),(0,1),(1,0),(1,1)]],
     'I': [[(.5,0),(.5,1)]]}
    for z in [8.777,9.299]:
        box(w*.5,-.835,z,w*.89,.061,.04,steel)
    for j in range(11):
        x=w*(.071+j*.0858)
        box(x,-.825,9.041,.023,.042,.584,steel)
        beam((x,-.16,8.43),(x,-.836,8.779),.022,steel,6)
        beam((x,-.16,8.779),(x,-.836,8.779),.026,steel,6)
        beam((x,-.16,9.26),(x,-.836,9.287),.015,steel,6)
        box(x,-.164,8.655,.061,.096,.524,bronze)
    advance=[.699,.567,.575,.555,.493,.576,.568,.594,.205,.565]
    dx=(w-sum(advance)-1.332)*.5
    for j,(lettername,a) in enumerate(zip('MAURETANIA',advance)):
        for pts in strokes[lettername]:
            serifs=[]
            for t,q in [pts[0],pts[-1]]:
                if q in (0,1) and lettername not in 'TE':serifs.append([(t-.048/a,q),(t+.048/a,q)])
            for stroke in [pts]+serifs:
                vals=[(dx+a*t,-.883,8.787+.579*q) for t,q in stroke]
                line(vals,.031,red)
                line([(u,v-.023,t) for u,v,t in vals],.014,letter)
        dx+=a+.148


def ship():
    # Curved tube paths are real linked tubes, in front of an angle-iron
    # frame, far enough from the first floor sill to clear the stonework.
    def wire(points,m=None,y=-.976,r=.016):
        line([(a,y,b) for a,b in points],r,m or gilt)
    def curl(points,m,y=-1.014,r=.017,steps=6):
        path=[]
        for i in range(0,len(points)-2,2):
            a,c,d=points[i:i+3]
            for j in range(steps):
                v=j/steps
                path.append(tuple((1-v)**2*x+2*v*(1-v)*u+v*v*w for x,u,w in zip(a,c,d)))
        wire(path+[points[-1]],m,y,r)
    for z in [-1.07,-.633,.098,.643]:
        wire([(-1.581,z),(1.638,z)],steel,-.817,.012)
    for x in [-1.557,-.744,.197,1.501]:
        wire([(x,-1.119),(x,.794)],steel,-.828,.014)
        for z in [-.883,.058]:
            beam((x,-.263,z+.267),(x,-.978,z),.018,steel)
    hull=[(-1.222,-.593),(-1.697,-.216),(-1.585,.259),(-1.514,.609),(-1.18,.606),(-.663,.49),(.042,.119),(1.078,-.334),(1.544,-.479),(1.464,-.809),(1.274,-.983)]
    curl(hull,gilt,-1.034,.023)
    wire([(-1.249,-.595),(-.842,-.571),(-.521,-.525),(.267,-.734),(1.297,-.991)],gilt)
    wire([(-1.278,-.526),(-1.324,.046),(-1.18,.606),(-.987,1.12),(-.953,.47)],gilt,r=.019)
    wire([(-1.519,.177),(-.771,.466),(-.661,.47),(.207,.203),(.926,-.137),(1.352,-.567)],gilt)
    wire([(-1.515,.626),(-1.029,1.186),(-.679,.889),(1.018,.171),(1.384,-.371)],steel,r=.011)
    for j in range(4):
        x=-.62+j*.465
        z=.515-.196*j
        wire([(x,z),(x-.057,z+.603),(x+.192,z+.526),(x+.242,z-.084)],gilt,-1.013,.02)
        curl([(x-.059,z+.621),(x+.055,z+.761),(x+.19,z+.542)],alum)
        ex=x-.047;ez=z+.604
        for l in range(2 if j<3 else 1):
            a=ex+l*.106;b=ez+l*.013
            p=[(a,b),(a-.042,b+.32),(a+.187,b+.363),(a+.367,b+.381),(a+.568,b+.057),(a+.804,b+.113),(a+.845,b-.157)]
            curl(p,alum,-1.007+.006*j,.016)
    curl([(-.683,1.183),(-.902,1.681),(-.421,1.686),(-.11,1.697),(.102,1.269),(.424,1.247),(.615,.943),(.945,.961),(1.044,.601),(1.494,.622),(1.541,.235),(1.777,.168),(1.674,-.138),(1.928,-.444),(1.643,-.706)],alum,r=.019)
    for k in range(3):
        wire([(-.671,.267-.113*k),(-.541,.339-.112*k),(-.121,.159-.112*k),(1.188,-.434-.115*k)],gilt,-1.038,.018)
    for i in range(10):
        x=-.82+i*.186
        wire([(x,-.011-.062*i),(x+.065,-.035-.062*i)],alum,r=.02)
    for k in range(4):
        wire([(x*.075,-1.143+k*.124+sin(x*.426+k*.833)*.09+cos(x*.276+k)*.049) for x in range(-22+k%2*4,24-k)],alum if k%2 else gilt,r=.014)
    for x in (-1.679,-1.181,.479,1.017):
        curl([(x,-1.06),(x-.136,-.873),(x+.144,-.788),(x+.326,-.692),(x+.29,-.949)],alum,r=.016)

def lower(w):
    # Original return. Rusticated pilasters frame the single unblinded sash.
    x=w*.5
    box(x,-.087,2.517,w,.185,4.59,basewash)
    for xx,bw in [(x-1.855,1.296),(x+1.855,1.296)]:
        box(xx,-.224,2.144,bw,.071,3.611,capital)
        box(xx,-.264,1.789,bw-.059,.024,2.89,foot)
    for xx in [.741,w-.741,x-1.006,x+1.006]:
        for j in range(2,10):
            box(xx,-.261,.134+j*.405,.663,.282,.387,ash)
    panel(x,-.218,2.337,1.31,2.889,glass[2])
    for side in (-1,1):
        box(x+.629*side,-.282,2.345,.064,.103,2.906,framew)
        box(x+.697*side,-.279,2.345,.088,.144,2.906,old)
    for z in [.92,2.304,3.764]:box(x,-.295,z,1.278,.087,.057,framew)
    for z,d in [(.538,.586),(.809,.541)]:
        box(x,-d*.5,z,w-.361,d,.103,ledge)
    box(x,-.317,4.295,w-1.172,.433,.715,black)
    for zz in [3.901,4.689]:box(x,-.372,zz,w-1.023,.375,.082,steel)
    for j in range(12):
        u=.758+j*(w-1.508)/11
        box(u,-.546,4.521,.035,.031,.033,old)
    with frame(.206,0,-.355):neon(w)
    with frame(x+.228,0,5.401):ship()
    with frame(w-.57,-.543,1.613):
        box(0,.031,0,.617,.165,.417,ledge)
        for zz,string in [(.087,'PARK'),(-.086,'STREET')]:
            label(string,0,-.059,zz,.164,grain,max_width=.564,font='Narrow')
    # The space below is a street in its own right. The road balustrade
    # belongs to the deck and must not pass in front of the lane windows.
    for xx in [.296,w-.296]:
        box(xx,-.284,2.059,.698,.445,2.972,ledge)
        for z,d,h in [(3.526,.811,.145),(3.635,.763,.095),(4.289,.844,.144),(4.528,.942,.34)]:
            box(xx,-.34,z,d,.516,h,capital)
        for i in range(-2,3):flower(xx+i*.111,-.57,3.73,pi*.5-i*.167,2.21)

def pier(x,w,b):
    # Dressed stone end piers carrying the old sign band.
    flat(x-w/2,x+w/2,b-.639,4.696,-.342,.592,ash)
    for z,extra,d,h,m in [(.138,.104,.451,.277,soft),(.358,.055,.437,.173,ledge),
       (3.503,.058,.429,.081,carved),(3.612,.102,.462,.078,ledge),
       (3.851,.113,.446,.413,carved),(4.079,.174,.487,.068,ledge),
       (4.189,.201,.556,.152,capital),(4.421,.123,.483,.344,ash)]:
        if z<1:z+=b
        flat(x-(w+extra)*.5,x+(w+extra)*.5,z-.5*h,z+.5*h,-d,d+.077,m)
    for j in range(-2,3):
        xx=x+j*w*.183
        leaf(xx,-.437,3.669,pi*.5-j*.193,.315,.069)
        sphere(xx,-.509,3.981,.046,.052,.058,ledge,6,4)
    for side in (-1,1):
        box(x+side*(w*.5-.041),-.353,1.984+b/2,.046,.064,3.091-b,ledge)
    drip(x,-.365,3.598,.456,w*.791,Random(round((x+20)*1337)))

def fascia(a,b,m,light=False):
    flat(a,b,3.654,4.562,-.447,.692,m)
    for z in (3.677,4.544):box((a+b)/2,-.441,z,b-a,.116,.057,steel)
    if light:
        n=round((b-a)/.864)
        for x in [a+.083+i*(b-a-.166)/n for i in range(n+1)]:
            for z in (3.761,4.471):
                beam((x,-.448,z),(x,-.506,z),.031,alum,9)
                beam((x,-.498,z),(x,-.531,z),.024,framew,9)

def curved_awning(x,b,w):
    for j in range(16):
        a=pi*j/16;c=pi*(j+1)/16
        face([(x+w*cos(u),y,b+.617*sin(u)) for u,y in [(c,-.231),(a,-.231),(a,-.917),(c,-.917)]],black)
        face([(x,-.917,b),(x+w*cos(a),-.917,b+.617*sin(a)),(x+w*cos(c),-.917,b+.617*sin(c))],black)
        if j%4==0:beam((x+w*cos(a),-.18,b+.617*sin(a)),(x+w*cos(a),-.929,b+.617*sin(a)),.012,grain,6)
    box(x,-.609,b-.049,w*2,.688,.104,grain)
    cyl(x,-.647,b-.113,.056,.033,framew,9)

def bar_door(x,w,b,h,y=-.08):
    l=x-w*.5;u=x+w*.5
    flat(l,u,b-.097,b+h,y,.202,grain)
    for v in (l,u):
        flat(v-.042,v+.042,b,b+h,y-.107,.153,black)
    flat(l,u,b+h-.077,b+h,y-.113,.14,black)
    flat(l+.097,u-.097,b+.147,b+h-.121,y-.029,.065,black)
    box(u-.107,y-.152,b+1.166,.038,.095,.539,gilt)
    box(x,y-.094,b+.099,w,.107,.154,bronze)
    flat(l-.036,u+.036,b-.235,b+.063,-.399,.711,old)

def first_unit(w):
    # No. 7 has a separate upper-floor entrance on the right.
    b=-.079
    flat(.201,w-.201,-.709,3.743,-.146,.466,ash)
    for x,wi in [(1.311,1.511),(3.947,1.523)]:
        flat(x-wi/2,x+wi/2,b+.688,b+2.278,-.24,.212,iron)
        field(x-wi/2+.057,x+wi/2-.057,b+.774,b+2.214,-.255,glass[2])
        for u in (-1,1):
            box(x+u*wi/2,-.234,b+1.475,.048,.159,1.617,steel)
        for v in (b+.691,b+2.266):
            box(x,-.266,v,wi+.083,.209,.058,steel)
    x=2.631
    bar_door(x,.987,b,2.532,-.149)
    curved_awning(x,b+2.443,.609)
    bar_door(5.909,1.01,.018,2.679,-.156)
    label('7',5.92,-.19,2.964,.279,steel,font='Roman')
    for xx in (5.114,6.57):
        box(xx,-.182,1.743,.191,.096,.481,grain)
        for j in range(6):box(xx,-.233,1.597+j*.057,.14,.015,.021,alum)
    fascia(.32,w-.271,black)
    label('I L L U M I N A T I',1.941,-.467,4.094,.303,gilt,max_width=2.565,font='Sans')
    label('B A R    &    N I G H T C L U B',5.522,-.469,4.084,.149,gilt,max_width=2.563,font='Narrow')
    for x in (.273,w-.22):pier(x,.389,b)
    for i in range(6):box(5.588+i*.131,-.209,.184,.098,.066,.177,old)

def second_unit(w):
    b=.194
    a=.229;c=w-.241
    flat(a,c,b-.563,b+.039,-.312,3.621,old)
    flat(a,c,3.519,3.832,-.367,3.952,grain)
    flat(a,c,b,3.781,.954,.261,burgundy())
    flat(a,c,b,3.736,-.031,.239,black)
    for j in range(3):
        l=a+(c-a)*j/3;u=a+(c-a)*(j+1)/3;x=(l+u)/2
        field(l+.057,u-.057,b+.069,2.486,-.056,glass[3])
        # Real open grille behind the roller guides; a second wire lies
        # obliquely to the first to catch the light in the closed shutters.
        for k in range(37):box(x,-.141,b+.127+k*.057,u-l-.094,.019,.017,iron)
        for k in range(15):
            xx=l+.085+(u-l-.17)*k/14
            box(xx,-.151,1.373,.017,.02,2.225,grain)
        box(x,-.166,.297,u-l-.061,.162,.102,iron)
        flat(l,u,2.504,3.629,-.165,.238,grain)
        for v in (l+.05,u-.05):
            flat(v-.054,v+.054,b,3.611,-.274,.518,black)
            box(v,-.285,1.835,.145,.121,3.304,steel)
            box(v,-.302,2.446,.195,.154,.146,black)
    box(w*.5,-.265,2.495,w-.457,.139,.119,steel)
    box(w*.5,-.274,3.514,w-.478,.234,.13,steel)
    fascia(a,c,grain)
    for n in range(3):
        d=.218+.072*n
        line([(w*.5-d,-.238,2.991),(w*.5,-.238,3.397),(w*.5+d,-.238,2.991),(w*.5-d,-.238,2.991)],.014,gilt)
    label('ILLUMINATI',w*.5,-.242,2.874,.173,gilt,font='Sans')
    label('B A R   &   N I G H T C L U B',w*.5,-.241,2.751,.079,alum,font='Narrow')
    for x in (.243,w-.236):pier(x,.421,.151)
    for x in (.303,w-.294):
        box(x,-.401,3.234,.219,.152,.279,iron)
        box(x,-.483,3.245,.191,.031,.211,alum)
        beam((x,-.498,3.244),(x,-.519,3.244),.068,black,11)
def burgundy():return t.M('251B22')

def diner_sign(x,angle=0):
    with frame(x,-.508,4.071,angle):
        for k in (-1,1):
            sphere(.415*k,-.025,.064,.562,.074,.469,magenta,14,9)
            sphere(.415*k,-.056,.064,.527,.073,.444,burgundy(),14,8)
        label('Dorothy’s',0,-.151,.251,.413,pink,max_width=1.834,font='Brush')
        for j,s in enumerate('DINER'):
            u=(j-2)*.336
            beam((u,-.105,-.116),(u,-.159,-.116),.151,framew,20)
            label(s,u,-.169,-.119,.206,magenta,font='Roman')
        for j in (-1,1):
            beam((j*.779,-.102,.467),(j*.691,-.102,.626),.018,magenta,7)
            sphere(j*.678,-.102,.625,.041,.032,.044,pink,7,4)

def diner_pane(a,b,z,door=False,side=False):
    x=(a+b)/2;w=b-a
    y=-.247
    flat(a,b,z-.542,z+(.068 if door else .407),y-.087,.552,old)
    field(a,b,z+.034 if door else z+.341,3.624,y,rolled)
    if not door:
        box(x,y-.033,z+.998,w,.022,.076,magenta)
        box(x,y-.039,z+1.058,w,.013,.011,pink)
        for j in range(3):
            for k in range(4):
                u=x+(j-1)*w*.273;v=z+1.363+.372*k
                if (j,k) in ((1,1),(1,2)):continue
                with frame(u,y-.009,v,0,pitch=.186):
                    for s in (-1,1):box(s*.071,0,0,.137,.008,.009,alum)
                    box(0,0,0,.009,.01,.114,alum)
        label('Dorothy’s',x,y-.024,z+1.973,.207,cream,max_width=.943,font='Brush')
        label('D I N E R',x,y-.025,z+1.785,.118,framew,max_width=.672,font='Sans')
    else:
        box(x,y-.018,z+.166,w,.117,.153,black)
        box(x,y-.023,z+2.38,w,.121,.103,black)
        for s in (-1,1):
            box(x+s*(w/2-.052),y-.034,z+1.209,.094,.086,2.394,black)
        box(a+.164,y-.123,z+1.15,.036,.102,.654,brushed)
        flat(a,b,z-.181,z+.03,-.569,.876,grey_step())
    box(x,y-.037,3.593,w,.164,.126,black)
    for u in (a,b):box(u,y-.036,(z+3.579)*.5,.071,.16,3.579-z,steel)
def grey_step():return t.M('838279','concrete')

def diner_fit(w,R,turn,b):
    # Tangent quarter-round shopfront and sign band on a slightly obtuse plot.
    run=R*tan(turn*.5)
    a=.326;c=w-run
    for j,(lo,hi) in enumerate(((a,2.338),(2.338,4.426),(4.426,5.879),(5.879,c))):
        diner_pane(lo,hi,b,j==2)
    fascia(a,c,black,True)
    diner_sign(3.169)
    pier(.229,.426,b)
    for u in (2.338,4.426):
        box(u,-.354,1.989,.121,.163,3.269,iron)
        box(u,-.374,b+.273,.198,.172,.497,black)
        box(u,-.353,3.447,.215,.182,.233,black)
    eye=(c,R)
    for j in range(20):
        v=j*turn/20;u=(j+1)*turn/20
        def at(t,y,z):return (eye[0]+(R-y)*sin(t),eye[1]-(R-y)*cos(t),z)
        def s(y,z,h,m):face([at(v,y,z),at(u,y,z),at(u,y,h),at(v,y,h)],m)
        s(-.247,b+.404,3.112,rolled);s(-.277,b+.96,b+1.036,magenta)
        s(-.286,b+1.047,b+1.061,pink)
        s(-.35,b-.646,b+.451,old);s(-.357,3.12,3.665,ash)
        s(-.447,3.653,4.567,black);s(-.339,4.56,4.687,ledge)
        for h,y in ((b+.417,-.335),(3.094,-.266),(3.663,-.444),(4.536,-.451)):
            beam(at(v,y,h),at(u,y,h),.044,iron,7)
        if j%10==0:beam(at(v,-.26,b+.346),at(v,-.26,3.62),.049,black,8)
        if j%7==2:
            for h in (3.76,4.462):sphere(*at(v,-.456,h),.021,.021,.023,framew,6,4)
        for h in (b+.417,3.099,3.666,4.539):
            face([(eye[0],eye[1],h),at(v,-.359,h),at(u,-.359,h)],black)
    # Corner seating, ceiling coves, booths and real strips of neon.
    flat(.172,c,b-.093,b,-.124,6.759,grey_step())
    flat(.172,c,3.567,3.893,-.114,6.995,grain)
    flat(a,c,3.624,3.71,-.245,.261,black)
    flat(.121,c,b,3.664,6.127,.249,burgundy())
    flat(.163,.324,b,3.664,.023,5.917,burgundy())
    for row in range(4):
        box(3.229,1.006+row*1.235,3.557,5.743,.153,.073,pink if row==3 else alum)
    for row in range(3):
        y=1.176+1.772*row
        for x in (1.38,5.603):
            box(x,y+.449,b+.364,1.512,.445,.531,burgundy())
            box(x,y+.427,b+.566,1.519,.454,.143,magenta)
            box(x,y+.644,b+.767,1.514,.163,.829,magenta)
            for j in range(9):box(x+(j-4)*.164,y+.558,b+.908,.013,.029,.442,black)
            box(x,y-.172,b+.768,1.302,.594,.073,cream)
            for sign in (-1,1):cyl(x+sign*.417,y-.172,b+.358,.046,.749,brushed,8)
            for j in range(3):
                cyl(x+.073*j,y-.188,b+.89,.031,.174,framew if j else magenta,9)
            box(x,y,3.227,.088,.088,.681,grain)
            cyl(x,y,2.89,.167,.191,magenta,14,.072)
            cyl(x,y,2.794,.142,.025,alum,12)
    for x in (1.571,5.997):shoplight(x,2.839,3.46,2.417,68,(1.,.63,.52),3.217)

def spout(x,h):
    y=-.265
    cyl(x,y,h*.49,.047,h*.986,steel,10)
    for i in range(8):
        box(x,-.184,i*2.01+.348,.171,.132,.047,bronze)
        cyl(x,y,i*2.01+.331,.063,.081,steel,10)
    cyl(x,y,h-.144,.071,.16,steel,9,.133)
    box(x,y,h-.01,.275,.247,.152,steel)
    beam((x,y,h),(x,-.38,h+.205),.044,steel)
    cyl(x,y,.429,.068,.877,bronze,10)


def hipped(cx,cy,b,w,d,h,r,front=False,ridge=0.):
    # Each pantile runs down the true slope. Clip the left/right columns
    # against the rising hips rather than mapping a shrinking row to its
    # fraction of the ridge; the visible ribs remain parallel.
    corners=[Vector((cx+.5*w*i,cy+.5*d*j,b)) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    tips=[Vector((cx,cy+ridge*s*.5,b+h)) for s in (-1,-1,1,1)]
    for j in range(4):
        a,c=corners[j],corners[(j+1)%4]
        m,v=tips[j],tips[(j+1)%4]
        face([a,c,v,m] if (m-v).length>.001 else [a,c,v],tile[5])
        W=(c-a).length;L=(m-v).length
        axis=(c-a).normalized()
        vert=(m+v-c-a)*.5
        outward=axis.cross(vert).normalized()
        cols=max(5,round(W/(.245 if front else .264)))
        width=W/cols;step=(W-L)*.5
        n=max(6,round(vert.length/(.317 if front else .364)))
        def tilepoint(u,t,d0):
            return tuple(a+axis*u+vert*t+outward*d0)
        for row in range(n):
            lo=row/n;hi=min(.9997,(row+1.063)/n)
            for i in range(cols):
                low=max(width*i+.005,step*lo)
                high=min(width*(i+1)-.005,W-step*lo)
                if high-low<.023:continue
                topL=max(low,step*hi)
                topR=min(high,W-step*hi)
                colour=r.choices(tile,[5,2,4,3,1,1,3])[0]
                lift=r.uniform(-.003,.006)
                if topR-topL<.019:
                    if step<.01:continue
                    t=min(.9965,high/step,(W-low)/step)
                    if t<=lo+.003:continue
                    u=high if low<W*.5 else low
                    face([tilepoint(low,lo,.041),tilepoint(high,lo,.041),tilepoint(u,t,.024)],colour)
                    continue
                vs=[]
                nn=5
                for t,pl,pr,d0 in [(lo,low,high,.044),(hi,topL,topR,.012)]:
                    for f,e in [(0,.011),(.246,.003),(.607,0),(.827,.043),(1,.032)]:
                        vs.append(tilepoint(pl+(pr-pl)*f,t,lift+d0+e))
                fs=[(k,k+1,k+nn+1,k+nn) for k in range(nn-1)]
                # The overlap lip casts a fine line on the tile below.
                vs.extend([tuple(Vector(u)-outward*.035) for u in vs[:nn]])
                fs.extend((k+2*nn,k+2*nn+1,k+1,k) for k in range(nn-1))
                fs.append((2*nn-1,nn-1,3*nn-1))
                mesh(vs,fs,colour)
        def hip(l,u):
            count=max(1,round((u-l).length/.298))
            for k in range(count):
                x=l.lerp(u,k/count);y=l.lerp(u,(k+.971)/count)
                beam(x,y,.106,r.choice(tile),9,.095)
        hip(a,m)
        if j==1 and ridge>.001:hip(m,v)
    sphere(cx,cy+ridge*.5,b+h+.052,.096,.097,.06,tile[3],8,4)

def chim(x,y,b,axis=0,pots=7):
    with frame(x,y,b,axis):
        length=.232+.384*pots
        box(0,0,.862,.773,length,2.398,ash)
        for z,w,h,m in [(1.67,.838,.099,ledge),(1.972,.88,.067,old),(2.092,.973,.155,rain)]:
            box(0,0,z,w,length-.795+w,h,m)
        for j in range(pots):
            yy=(j-(pots-1)/2)*.384
            cyl(0,yy,2.312,.139,.327,tile[1],12,.137)
            cyl(0,yy,2.459,.161,.067,tile[5],12)
            cyl(0,yy,2.493,.117,.013,black,12)
            for k in range(14):
                a=k*tau/14;d=(k+1)*tau/14
                ring=[(r*cos(t),yy+r*sin(t),h) for (r,h) in ((.159,2.483),(.16,2.541),(.112,2.54),(.113,2.495)) for t in (a,d)]
                mesh(ring,[(0,1,3,2),(2,3,5,4),(4,5,7,6)],[tile[5],tile[0],old])
        for side in (-1,1):
            box(side*.421,0,.109,.169,length+.135,.662,lead)
            box(0,side*(length/2+.036),.071,.944,.092,.531,lead)
            box(side*.421,0,.436,.192,length+.193,.054,metal_cap())
            box(side*.478,0,-.228,.296,length+.227,.053,lead)

def rear_roofs(z,r):
    # The two counter-hips run perpendicular to the extra flat service
    # wing. Two narrow lean-tos occupy the ends of the older block.
    def tower(a,b,c,d,top,m):
        flat(a,b,23.17-z,top-z,c,d-c,m)
        flat(a-.03,b+.035,top-z-.077,top-z+.071,c-.018,d-c+.039,lead)
    tower(5.497,13.943,7.899,14.107,31.502,basewash)
    tower(13.91,18.227,7.922,14.156,31.457,soft)
    # Localised high return in the two rows of 32.4 m DSM cells.
    # Keep the strip under the iron escape clear of the service housing.
    tower(.343,1.832,7.57,9.171,32.432,cream)
    with frame(.336,9.175,29.563-z,-pi/2):
        ug.grille(.777,2.056,.888,.392,-.059)
        flat(.032,1.633,2.333,2.917,-.026,.183,lead)
        flat(.012,1.677,2.891,2.952,-.106,.296,old)
        flat(.199,1.401,1.774,1.841,-.125,.326,ledge)
    with frame(1.824,9.196,29.55-z,pi):
        ug.grille(.765,1.988,.914,.372,-.037)
        flat(-.013,1.495,2.323,2.906,-.026,.183,lead)
    # Main valleys empty into a narrow gutter between projecting hips.
    hipped(8.678,10.982,31.468-z,6.006,5.968,2.363,r,ridge=1.426)
    hipped(14.369,10.96,31.432-z,5.014,6.029,2.479,r,ridge=1.587)
    box(11.739,10.847,31.611-z,.216,6.337,.219,lead)
    box(17.226,11.081,31.626-z,.184,6.214,.256,lead)
    for x,y,w,d,h in [(18.449,9.963,2.946,3.913,32.773)]:
        tower(x-w*.5,x+w*.5,y-d*.5,y+d*.5,h-.412,basewash)
        with frame(x,y,h-z,roll=-.224):
            box(0,0,0,w,d,.087,tile[2])
            for j in range(round(w/.206)):
                box((j+.5)*w/round(w/.206)-w*.5,0,.057,.05,d,.046,r.choice(tile))
            box(0,d/2,.01,w+.052,.164,.137,lead)
    with frame(13.938,14.553,-z,pi):
        for j in range(3):
            x=1.437+2.788*j
            for k in (24.13,27.719):
                import frog_lane as fl
                fl.room(x,-.051,k,1.13,1.814,r,2,3)
            if j<2:ug.grille(x,30.26,1.235,.513,-.097)
        for x in (.211,8.111):fl.drain(x,23.05,8.481)
        box(4.23,-.096,31.463,8.454,.213,.131,lead)
    with frame(18.24,14.809,-z,pi):
        for j in range(2):
            for k in (24.623,27.732):fl.room(1.162+j*1.96,-.06,k,1.119,1.792,r,2,3)
        ug.grille(2.224,30.113,1.218,.543,-.082)
    # Lower mineral felt roof, stains, vents and ductwork. The narrow
    # upper strip overlooks the real secondary street rather than a void.
    wet=t.M('4F4F50','concrete')
    prism([(-.073,7.58),(5.43,7.842),(5.52,14.131),(10.09,14.146),
            (10.078,17.643),(7.532,17.618),(7.363,28.701),(-.394,28.552)],29.529-z,29.571-z,wet)
    with frame(7.313,28.749,-z,pi):
        for x in (.931,2.667,4.354):
            box(x,.331,29.792,.813,.711,.438,lead)
            ug.grille(x,29.706,.388,.143,-.059)
    for x,y,h in [(5.311,18.203,.484),(5.317,21.157,.632),(4.741,24.209,.451)]:
        cyl(x,y,29.52+h*.5-z,.173,h,old)
        cyl(x,y,29.494+h-z,.269,.174,metal_cap(),12,.165)
    for x in (4.869,5.447,5.996,6.317):
        box(x,15.774,29.711-z,.111,2.831,.132,lead,.278)
    for y in (19.028,24.761):
        box(7.331,y,29.726-z,.186,5.754,.392,veil_cap())
        box(7.331,y,29.925-z,.214,5.751,.047,lead)
    for x in (7.488,10.256):
        for y in (14.48,17.209):
            cyl(x,y,26.169-z,.049,6.456,steel,9)
def metal_cap():return t.M('7E776C','metal')
def veil_cap():return t.M('B4AC93','stone.soiled')

def return_wing(w,b,r):
    import frog_lane
    frog_lane.moderne(w,29.53-b)
    # External stair passes over the recessed flat roof.
    x=w-4.342
    for j in range(13):
        box(x,2.451,b+.094+.17*j,.284,1.046,.083,old)
        x+=.233
    box(w-.939,3.862,b+2.207,1.067,3.871,.083,old)
    for y in [1.969,2.931]:
        for x1,z1 in [(w-4.337,b+.079),(w-2.932,b+1.119),(w-1.346,b+2.227)]:
            box(x1,y,z1+.468,.031,.032,.963,steel)
        for h in [-.096,.442,.942]:
            line([(w-4.337,y,b+.079+h),(w-1.346,y,b+2.227+h)],.018 if h>0 else .064,steel)
    for xx in (w-1.417,w-.466):
        for yy in [1.969,3.296,4.599,5.77]:
            box(xx,yy,b+1.06,.085,.071,2.134,steel)
            box(xx,yy,b+2.681,.031,.031,.958,steel)
        for h in [-.096,.442,.942]:
            start=2.938 if xx<w-1 else 1.97
            intervals=[(start,3.296),(4.599,5.791)] if xx>w-1 and h>0 else [(start,5.791)]
            for y1,y2 in intervals:
                beam((xx,y1,b+2.227+h),(xx,y2,b+2.227+h),.018 if h>0 else .065,steel)
            if xx>w-1:beam((w-1.417,1.969,b+2.227+h),(w-.466,1.969,b+2.227+h),.018,steel)
    for h in [-.051,.447,.947]:
        beam((w-1.417,5.768,b+2.207+h),(w-.467,5.768,b+2.207+h),.024,steel)
    # Inferred door on the landing. The co-ordinate frame follows the lane.
    box(w-.24,3.934,b+2.193,.913,1.294,.118,lead)
    for y in (3.291,4.604):
        for h in (.442,.942):
            beam((w-.466,y,b+2.227+h),(w+.121,y,b+2.227+h),.018,steel)
    for yy in (3.347,4.523):
        beam((w-1.439,yy,b+.081),(w-.483,yy,b+1.993),.031,steel)
        beam((w-1.439,yy,b+1.993),(w-.483,yy,b+.081),.031,steel)
    with frame(w-.062,3.934,b+2.264,-pi/2):
        flat(-.614,.614,-.018,2.231,-.076,.396,ledge)
        flat(-.532,.532,0,2.146,-.097,.261,grain)
        field(-.451,.451,.427,2.039,-.109,glass[2])
        for zz in (.415,1.264,2.045):flat(-.466,.466,zz-.027,zz+.027,-.143,.065,brushed)
        for xx in (-.461,-.151,.151,.461):flat(xx-.016,xx+.016,.424,2.053,-.135,.065,brushed)
        flat(-.465,.465,.041,.178,-.146,.073,metal_cap())
        flat(.217,.454,.891,.935,-.208,.097,brushed)
        flat(-.693,.693,2.222,2.31,-.267,.509,lead)
        frog_lane.porch_light(.824,1.798)

def north(w,start,b,top,r):
    # St George's Road. No rows of transparent windows on the end wall.
    # The sealed advertisement recess and its corbelled beam sit between
    # tall ribs. The glazed shop continues around the lower corner.
    a=start;c=min(w-.497,7.461)
    span=c-a
    for j in range(3):diner_pane(a+span*j/3,a+span*(j+1)/3,b,False,True)
    flat(start,w,3.131,3.666,-.361,.792,ash)
    flat(c,w,b-.649,3.666,-.351,.782,soft)
    fascia(start,w,black,True);diner_sign(2.667)
    flat(.007,w,4.541,top-.079,-.041,.739,cream)
    for x in (.371,w*.334,w*.608,w-.552):
        flat(x-.263,x+.263,4.562,11.988,-.226,.477,cream)
        box(x,-.09,12.018,.57,.372,.061,lead)
        shaders.runoff(panel,x,12.018,.489,1)
    for lo,hi in [(1.099,3.117),(3.117,5.697),(5.697,w-.918)]:
        middle=lo>2 and lo<4
        d=.853 if middle else .654
        flat(lo,hi,8.612,8.765,-d-.041,d+.241,ledge)
        flat(lo,hi,8.752,9.329,-d,d+.174,cream)
        flat(lo,hi,9.318,9.389,-d-.04,d+.216,lead)
        x=(lo+hi)*.5
        box(x,-.353,8.392,.148,.413,.439,old)
        beam((x,-.137,8.295),(x,-1.088,8.546),.046,bronze,6)
        box(x,-.15,8.226,.241,.091,.205,bronze)
    for l,u in [(3.313,3.724),(4.651,5.189)]:flat(l,u,9.373,10.986,-.148,.268,cream)
    flat(3.341,5.19,10.947,11.109,-.136,.215,cream)
    flat(-.046,w+.06,top-.091,top+.037,-.138,.329,lead)
    for j in range(4):
        box(7.067+.367*j,-.178,6.599,.036,.111,3.947,cream)
    # Interior return to close the far wall where the ground starts to fall.
    flat(.921,w,b-.099,b,-.082,1.952,grey_step())
    flat(.926,w,3.293,3.661,-.019,2.068,grain)
    flat(c,c+.173,b,3.648,-.063,3.722,burgundy())
    for x in (1.945,3.539,5.146):
        box(x,1.17,b+.477,1.133,.493,.518,black)
        box(x,1.17,b+.767,1.212,.548,.083,cream)
    shoplight(4.012,.664,3.269,4.879,61,(1.,.61,.522),1.045)

def linings(poly,b):
    # Lead gutters set below the cap and stepped up each party wall.
    prism(poly,b,b+.034,lead)
    for k,(a,d) in enumerate(zip(poly,poly[1:]+poly[:1])):
        with ug.elevation(a,d) as width:
            flat(.013,width-.013,b+.032,b+.054,.079,.18,iron)
            flat(.016,width-.016,b+.037,b+.091,.252,.025,lead)
            if k in (1,2):
                flat(0,width,b-.005,b+.134,-.021,.191,soft)
                n=round(width/.738)
                for j in range(n):
                    flat(j*width/n+.003,(j+1)*width/n-.003,b+.124,b+.186,-.047,.248,ledge)
                flat(.016,width-.016,b+.053,b+.125,.174,.032,lead)
            for j in range(1,round(width/1.316)):
                flat(1.316*j-.016,1.316*j+.016,b+.035,b+.061,.011,.624,lead)

def body(p,z,mini,w):
    # Recess only the retail units. The floor and party walls belong to the
    # individual plots; the Frog Lane level remains open to the street.
    core=[(0,0),(w,0),(14.23,8.1),(-.124,7.559)]
    prism(core,mini-z,-.297,soft)
    prism(core,3.636,34.917-z,ash)
    linings(core,34.916-z)
    prism([(.116,.275),(7.212,.275),(7.212,1.435),(14.33,1.435),(14.23,8.1),(-.124,7.559)],-.341,3.699,ash)
    prism([(-.124,7.559),(14.23,8.1),(14.21,14.516),(10.14,14.441),(10.099,17.714),
           (7.57,17.673),(7.398,28.754),(-.468,28.602)],mini-z,29.53-z,basewash)

def house11(q,z,top,r,dat):
    a1=atan2(q[1][1]-q[0][1],q[1][0]-q[0][0])
    a2=atan2(q[2][1]-q[1][1],q[2][0]-q[1][0])
    w1=dist(q[0],q[1]);w2=dist(q[1],q[2])
    turn=(a2-a1)%tau
    radius=1.064
    inset=radius*tan(turn*.5)
    setgroup(dat[0],'PS 11   /  Henry Masters 1870   ·   Dorothy’s')
    b=.427
    with frame(*q[0],z,a1):
        poly=t.local_coords(q)
        d,e=poly[2]
        front=[(0,0),(w1,0),(d,e),(-.628,8.139)]
        curved=[(0,0),(w1-inset,0)]
        for j in range(1,18):
            v=j*turn/17
            curved.append((w1-inset+radius*sin(v),radius-radius*cos(v)))
        curved.extend(poly[2:])
        prism(curved,12.355-z,b-.046,soft)
        prism([(-.4,6.064),(d-.353,6.141)]+poly[2:],b-.09,3.92,cream)
        prism(front,3.873,top-.09,ash)
        linings(front,top-.091)
        prism([(-.644,7.95),(d,8.129)]+poly[3:],3.812,31.411-z,cream)
        prism([(-.644,7.95),(d,8.129)]+poly[3:],31.409-z,31.51-z,lead)
        elevation(w1,3,top,r)
        diner_fit(w1,radius,turn,b)
        hipped(4.628,4.006,top-.265,7.003,7.121,2.536,r)
        chim(.453,4.675,top-.221)
    with frame(*q[1],z,a2):north(w2,inset,b,top,r)
    setgroup(*dat)

def mauretania(p,z,mini,r):
    materials()
    r=Random(7731228)
    dat=kit._current
    top=35.10-z
    a=atan2(p[1][1]-p[0][1],p[1][0]-p[0][0])
    w=dist(*p[:2]);sw=7.56
    with frame(*p[0],z,a):
        body(p,z,mini,w)
        elevation(w,6,top,r)
        first_unit(w*.5)
        with frame(w*.5,0,0):second_unit(w*.5)
        hipped(3.63,4.04,top-.476,6.616,6.035,2.906,r,True)
        control('M roof apex',3.63,4.04,top+2.492)
        hipped(10.977,3.89,top-.275,6.491,6.853,2.395,r,ridge=.442)
        chim(7.284,3.492,top+.077)
        for x,y,hg in [(2.122,1.131,4.061),(3.716,4.191,3.291)]:
            cyl(x,y,top+hg*.5,.016,hg,steel,6)
            beam((x-.453,y-.163,top+hg),(x+.453,y+.163,top+hg),.019,steel)
            for s in (-1,0,1):beam((x+s*.279-.105,y+s*.111+.198,top+hg),(x+s*.279+.105,y+s*.111-.198,top+hg),.011,bronze,5)
    angle=atan2(p[0][1]-p[-1][1],p[0][0]-p[-1][0])
    with frame(*p[0],z,angle):
        with frame(-sw,0,0):
            control('M parapet west',0,0,top)
            control('M parapet east',sw,0,top)
            box(sw/2,-.057,2.339,sw,.121,4.697,ash)
            elevation(sw,3,top,r,True)
            lower(sw)
            import frog_lane
            frog_lane.basement(sw,z)
        span=dist(p[0],p[-1])
        with frame(-span,0,0):return_wing(span-sw,29.53-z,r)
    house11(TERRACE[263601063][-1],z,top,r,dat)
    with frame(*p[0],z,a):
        setgroup(dat[0],'PS 9  ·  MAURETANIA  /  352139899  ·  rear service roofs')
        rear_roofs(z,r)
        setgroup(*dat)
