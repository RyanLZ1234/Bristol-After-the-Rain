"""Merchant Venturers Building | 75 Woodland Road.
Same OS datum and local axes as University Gate. OSM backs the envelope.
Plant pits, curved zinc shells and entry levels fit EA DSM, rather than
extruding the whole building to the survey median. See v2_refs.txt.
"""
from kit import *
import university_gate as ug, parkbed as geo, footing
from university_gate import flat,field,elevation,zinc,pipe,shade,grille
ID=483814489
C='Woodland Road  /  Merchant Venturers'
P=geo.local(next(q['pts'] for q in city['buildings'] if q['id']==ID)).tolist()
R=random.Random(ID)
def group(s):
    setgroup(C,'MVB  ·  '+s)
def paints():
    ug.paints()
    global stone,fire,edge,sand,lintel,windows,recess,grit,plate,shutter
    def m(t,c,k='trim'):return mat('MVB  /  '+t,c,k)
    stone=m('Pennant and red rubble','875343','stone.rubble')
    fire=m('Terracotta surrounds','A66550')
    lintel=m('Deep red voussoirs','874137')
    sand=m('Sheltered sandstone','CAA887','stone.ashlar')
    edge=m('Bullnose blocks','D7BC96')
    recess=m('Inside reveals','493E35','matte')
    grit=m('Weathered parapet','A8947D','stone.soiled')
    windows=[m('Screen '+str(i),c,'window') for i,c in enumerate(('203037','2C4341','384245','435254','696559'))]
    plate=m('Guard screen','779698','plate.glass')
    shutter=m('Dark anodised','394448','metal')
def edge_frame(i,j):
    return elevation(P[i],P[j])
def round_at(i,d,n=12):
    a,b,c=(np.asarray(P[j]) for j in [i-1,i,i+1])
    p=b+(a-b)*(d/np.linalg.norm(a-b));q=b+(c-b)*(d/np.linalg.norm(c-b))
    return [((1-t)**2*p+2*t*(1-t)*b+t*t*q).tolist() for t in np.linspace(0,1,n+1)]
def run(line):
    return zip(line,line[1:])
def cap(line,z,d=.246,m=None):
    for p,q in run(line):
        with elevation(p,q) as w:
            flat(-.022,w+.022,z-.103,z,-.094,d,m or edge)
            flat(-.029,w+.027,z,z+.023,-.102,d+.022,ug.lead)
def screen(line,z,h=.953):
    for p,q in run(line):
        with elevation(p,q) as w:
            n=ceil(w/1.47)
            for i in range(n):
                l=w*i/n;r=w*(i+1)/n
                field(l+.033,r-.033,z+.071,z+h-.052,.036,plate)
                for b in (z+.151,z+h-.165):
                    for x in [l+.043,r-.043]:
                        box(x,.034,b,.091,.041,.046,ug.steel)
                for k in (l,r) if i==n-1 else (l,):
                    cyl(k,.057,z+h*.5,.026,h,ug.steel,7)
                    cyl(k,.057,z+.047,.066,.098,ug.steel,8)
            beam((-.019,.057,z+h),(w+.024,.057,z+h),.034,ug.steel,8)
def window(x,z,w,h,n=1,transom=True,terracotta=False,blinded=False):
    """Recessed sash, paired beads, projecting stone or terracotta sill."""
    side=fire if terracotta else edge
    a=x-.5*w;b=x+.5*w;top=z+h
    field(a,b,z,top,-.019,ug.shadow)
    for j in range(n):
        l=a+j*w/n;r=l+w/n
        field(l+.021,r-.021,z+.019,top-.015,-.029,ug.blind if blinded else R.choice(windows))
        if not blinded and R.random()<.28:
            field(l+.034,r-.034,z+h*R.uniform(.37,.8),top-.051,-.034,R.choice([ug.blind,windows[-1]]))
    for j in range(n+1):
        X=a+j*w/n
        box(X,-.064,z+h/2,.062 if j in (0,n) else .083,.078,h+.042,ug.white)
    for cz in [z,top]+([top-min(.527,h*.327)] if transom else []):
        box(x,-.073,cz,w,.086,.071,ug.white)
    for X in (a-.081,b+.081):
        box(X,-.097,z+h/2,.162,.231,h+.066,side)
    box(x,-.105,top+.101,w+.322,.241,.196,side)
    if terracotta:
        n=ceil((w+.366)/.149)
        for j in range(n):
            box(a-.172+(j+.5)*(w+.344)/n,-.226,top+.14,(w+.344)/n-.004,.089,.276,R.choice([fire,fire,lintel]))
    box(x,-.119,z-.071,w+.418,.353,.139,side)
    box(x,-.202,z-.012,w+.341,.243,.028,ug.lead)
    with frame(0,.085,0):ug.shaders.runoff(None,x,z-.074,w+.37,1)
def stone_lower():
    group('01  /  Rubble drum · exits and coping')
    # The tall terrace wall does not continue up the upper floors.
    line=P[12:26]
    prism(line+[P[26],[-16.64,-53.011],[-43.25,-53.011]],43.672,57.068,stone)
    prism(line+[P[26],[-16.64,-53.011],[-43.25,-53.011]],57.057,57.178,ug.lead)
    cap(line,57.227,.351,fire)
    screen(line,57.253,.91)
    for i in (13,14,16,21,22,23,24):
        with edge_frame(i,i+1) as w:
            if i==13:
                for x in [1.12,3.681]:window(x,53.453,1.278,1.271,1,False,terracotta=True)
            elif i==14:
                with frame(0,-.091,0,.049):
                    window(1.373,53.453,1.299,1.271,1,False,terracotta=True)
            elif i==16:
                with frame(0,-.096,0,.047):
                    window(1.36,53.453,1.298,1.271,1,False,terracotta=True)
            elif i==23:
                window(w*.5,53.943,3.144,1.376,3,True,terracotta=True)
            elif i!=24:
                window(w*.524,53.968,1.24,1.27,1,False,terracotta=True)
            else:
                grille(w*.59,54.613,1.239,.536)
            if i in (13,16,21,24):
                x=w-.141
                box(x,-.056,56.071,.215,.124,.313,ug.iron)
                box(x,-.14,56.047,.163,.072,.18,ug.light)
    with edge_frame(19,20) as w:
        b=52.758;x=w/2
        window(x,b,2.062,2.732,2,True,terracotta=True)
        for i in (-1,1):
            u=x+i*.511
            box(u,-.104,b+1.065,.986,.111,2.084,ug.panel)
            box(u,-.167,b+1.659,.586,.028,.688,ug.white)
            box(u,-.188,b+1.662,.543,.015,.635,windows[2])
            box(u,-.184,b+.971,.91,.076,.046,ug.steel)
            box(u,-.158,b+.154,.931,.028,.236,ug.steel)
            box(u,-.167,b+1.921,.419,.048,.19,ug.green)
            label('Fire exit',u,-.195,b+1.918,.078,ug.white)
        # The 2024 downhill view shows the steps flaring on both sides.
        # Six risers, with the lowest return cut by the sloping footway.
        # Top landings remain square against the existing fire doors.
        h=.158
        nosing=mat('MVB  /  aged nosing','D1D0C4','trim')
        grey=mat('MVB  /  stair grit','898076','stone.tread')
        brushed=mat('MVB  /  guard tube','D6D5CA','metal')
        for i in range(7):
            front=-.823-i*.291
            half=w*.5+.092+i*.168
            r=.48+.07*i
            path=[(x-half,front),(x-half,-.143),(x-w*.5,-.004),(x+w*.5,-.004),(x+half,-.143),(x+half,front)]
            path.extend((x+half*cos(t),front-r*sin(t)) for t in np.linspace(0,pi,39)[1:-1])
            prism(path,50.942,b-i*h-.077,grey)
            prism(path,b-i*h-.081,b-i*h,grit)
            for p,q in run(path[5:]+path[:1]):
                beam((*p,b-i*h-.027),(*q,b-i*h-.027),.018,nosing,6)
        # Posts terminate in the tread or the curved plinth. The handrail
        # turns down beyond the last riser. Keep clear of the door handles.
        for sign in (-1,1):
            path=[]
            for j,y,delta in [(0,-.213,.0),(0,-1.038,.0),(2,-1.695,.137),(4,-2.361,.286),(5,-2.713,.38)]:
                u=x+sign*(1.123+delta)
                Z=b-j*h
                cyl(u,y,Z+.401,.024,.995,brushed,10)
                cyl(u,y,Z+.036,.071,.033,ug.steel,9)
                path.append((u,y,Z+.897))
            for a,c in run(path):beam(a,c,.03,brushed,10)
            for p in path:sphere(*p,.033,.033,.033,brushed,9,5)
            for a,c in run(path[1:]):beam((a[0],a[1],a[2]-.358),(c[0],c[1],c[2]-.358),.022,brushed,8)

def strip(a,b,z0,z1,columns=2,step=1.128,y=-.066,slats=False):
    field(a,b,z0,z1,y,ug.shadow)
    n=max(1,round((z1-z0)/step))
    for j in range(columns):
        l=a+(b-a)*j/columns;r=a+(b-a)*(j+1)/columns
        for k in range(n):
            u=z0+(z1-z0)*k/n;v=u+(z1-z0)/n
            field(l,r,u,v,y-.021,R.choice(windows[:4]))
        if slats:
            for k in range(1,n):
                box((l+r)/2,y-.155,z0+(z1-z0)*k/n,r-l-.04,.225,.061,ug.panel)
    for j in range(columns+1):
        box(a+j*(b-a)/columns,y-.109,(z1+z0)/2,.078,.198,z1-z0+.066,ug.white)
    for j in range(n+1):
        box((a+b)/2,y-.072,z0+(z1-z0)*j/n,b-a,.117,.067,ug.white)

def offices(a,b,zs):
    # Six bays with paired second and fifth lights.
    for j,(x,w) in enumerate(zip((1.01,3.242,5.412,7.364,9.696,11.981),(1.025,1.873,1.087,1.091,1.88,1.094))):
        for z in zs:
            window(a+x*(b-a)/13.014,z,w,2.235,2 if w>1.5 else 1)
    for x in [a+.157,b-.224]:
        pipe(x,-.126,57.216,max(zs)+2.661)
def east():
    group('02  /  Stepped east wing')
    corner=round_at(9,1.826,11)
    outline=P[8:9]+corner+P[10:13]+[[-43.242,-53.343],[-34.477,-53.343],[-34.477,-39.684]]
    prism(outline,41.668,51.779,stone)
    prism(outline,51.746,64.089,ug.ash)
    cap(outline[:-1],51.807,.22)
    # Façade to Woodland Road. The oblique faces meet above a rounded plinth.
    with elevation(corner[-1],P[10]) as w:
        for z in (52.829,57.951,61.817):
            window(.528*w,z,2.669,1.761,3)
        pipe(w-.306,-.134,50.187,64.223)
        grille(w-.867,51.002,1.112,.511)
    with elevation(P[11],P[12]) as w:
        for z in (53.057,57.949,61.873):
            for x in (1.294,3.65):window(x,z,1.323,1.904)
        grille(.602,51.06,.937,.464)
    with frame(0,-53.343,0):
        for x in (-41.815,-39.392,-37.24,-35.582):
            w=1.913 if x in (-41.815,-39.392) else 1.043
            for z in (57.94,61.858):window(x,z,w,1.932,2 if w>1.5 else 1)
    with elevation(P[8],corner[0]) as w:
        for z in (53.212,57.957,61.971):
            for x in (1.31,3.212):window(x,z,1.12,1.812)
        grille(2.314,50.123,2.87,.631)
        pipe(.282,-.135,47.869,64.882)
    # Above the low part of the terrace, the east gable of the stair tower
    # rises by a floor and a half.
    with elevation((-34.536,-39.721),(-34.536,-53.283)):
        for x in (1.547,4.078,7.086,10.057,12.294):
            window(x,67.566,1.134,1.995)
    group('03  /  Rounded end · swept roofs')
    path=[(-39.631-8.581*t,64.394+3.079*(1-(1-t)**1.965)) for t in np.linspace(0,1,10)]
    zinc(-56.901,-34.479,path,64.012,ends=.213)
    # Triangular plan over the oblique bay. Sloping eaves follow the cut.
    def left(y):
        return max(-57.19,-57.19+(-y-48.372)*1.523)
    def high(y):return 66.236+.354*(y+47.935)
    U=-34.467; ys=[-47.925,-48.372,-53.335,-54.128]
    for j in range(3):
        y,v=ys[j:j+2]
        a,b=left(y),left(v)
        z,k=high(y),high(v)
        arr=[(a,y,z),(b,v,k),(U,v,k),(U,y,z)]
        sub=[(u,t,h-.219) for u,t,h in arr]
        face(arr,ug.silver);face(sub[::-1],ug.panel)
        for h in range(4):
            if h==1 and j!=2:continue
            if h==3 and j:continue
            l=(h+1)%4
            face([arr[h],sub[h],sub[l],arr[l]],ug.steel)
            beam(arr[h],arr[l],.048,ug.steel)
        if j<2:
            arr=[(a+.424,y,z-.068),(b+.424,v,k-.069),(U,v,k-.064),(U,y,z-.065)]
            sub=[(u,t,63.952) for u,t,h in arr]
            face(arr,ug.ash)
            for h in (0,1,2):
                face([arr[h],sub[h],sub[h+1],arr[h+1]],ug.ash)
    for x in np.arange(-56.994,U,.597):
        y=max(-54.122,-48.372-(x+57.19)/1.523)
        beam((x,-47.925,high(-47.925)),(x,y,high(y)),.017,ug.steel,6)
    # Small gable fillers over the outer projection.
    prism(P[11:13]+[[-43.24,-53.119],[-48.373,-53.119]],64.045,64.102,ug.ash)

def portal():
    group('05  /  Level 2 · doors and transoms')
    a,b=P[26],P[28]
    with elevation(a,b) as w:
        z=52.814;t=57.304
        # Full-height hardwood doors. The front face is recessed under a lintel.
        flat(0,w,45.181,52.797,-.046,1.89,stone)
        flat(0,w,52.796,t,.36,1.438,recess)
        for x in (.072,w-.072):
            box(x,.097,(z+t)/2,.157,.549,t-z,ug.fine)
        box(w/2,.063,57.344,w+.246,.709,.212,ug.plinth)
        box(w/2,-.278,57.369,w+.231,.072,.158,ug.lead)
        box(w/2,-.001,z-.028,w,.814,.068,ug.steel)
        with frame(.176,.286,0):
            d=(w-.352)/5
            for j in range(5):
                x=(j+.5)*d
                if j==2:
                    strip(d*j,d*(j+1),z+.024,z+2.487,1,1.05)
                    box(x,-.17,z+1.196,.274,.081,.204,ug.lead)
                    box(x,-.221,z+1.218,.126,.038,.133,ug.blue)
                else:
                    box(x,-.046,z+1.224,d-.036,.145,2.448,ug.mahog)
                    for k in range(20):
                        box(x,-.128,z+.154+.113*k,d-.163,.054,.103,ug.timber)
                    post=x+(.389 if j in (0,3) else -.389)
                    for level in (.881,1.435):
                        beam((post,-.146,z+level),(post,-.241,z+level),.019,ug.steel)
                    beam((post,-.237,z+.881),(post,-.237,z+1.436),.022,ug.steel)
                    box(x,-.16,z+.079,d-.047,.028,.121,ug.steel)
                    box(x,-.153,z+2.407,d-.015,.139,.093,ug.mahog)
                box(x,-.128,z+2.481,d,.167,.152,ug.white)
            strip(.012,d*5-.012,z+2.565,t-.124,5,1.874)
            for x in (d,d*4):shoplight(x,-.447,57.175,1.42,31,(1,.854,.672))
            for j,txt in [(0,'MERCHANT\nVENTURERS\nBUILDING'),(3,'UNIVERSITY\nOF BRISTOL')]:
                x=(j+1)*d
                box(x,-.321,56.282,1.914,.089,1.189,ug.mahog)
                for i,l in enumerate(txt.splitlines()):
                    label(l,x,-.372,56.282+(.5*(len(txt.splitlines())-1)-i)*.263,.272,ug.white,max_width=1.754,font='Sans')
        cap([(0,-.146),(w,-.146)],57.538,.427)
        screen([(0,-.131),(w,-.131)],57.564,1.03)
    with edge_frame(29,0) as w:
        for j,t in enumerate(('University of Bristol','Merchant Venturers','Building')):
            if not j:
                box(1.088,-.114,54.585,1.697,.098,.925,ug.iron)
                box(1.088,-.165,54.408,1.698,.029,.018,ug.lead)
            label(t,1.086,-.167,54.794-j*.211,.143 if j else .172,ug.white,max_width=1.578)
        box(2.974,-.072,54.239,.598,.103,.916,ug.lead)
        box(2.974,-.13,54.274,.553,.011,.745,ug.white)
        for i in range(7):box(2.943,-.143,54.545-.065*i,.297 if not i else .439,.016,.023,ug.iron)
        box(.198,-.152,55.476,.316,.354,.12,ug.iron)
        box(.198,-.261,55.404,.264,.146,.09,ug.light)

def highrange():
    group('04  /  Upper range · sash rhythm and solar protection')
    # Workspaces and plant around a much lower open deck.
    flat(-34.528,-10.669,42.201,67.874,-53.328,13.623,ug.ash)
    flat(-34.519,-10.667,67.865,70.962,-53.316,5.455,ug.ash)
    with frame(0,-53.328,0):
        strip(-33.688,-30.582,57.167,69.937,3,1.354,slats=True)
        for x in (-33.797,-30.469):
            box(x,-.15,63.742,.174,.358,13.172,ug.panel)
        offices(-29.794,-16.612,[57.947,61.938,65.936])
        for x in (-26.821,-20.007):
            grille(x,68.705,5.398,1.441)
            for i in range(-2,3):box(x+i,-.127,69.412,.046,.169,1.534,ug.white)
        flat(-16.602,-10.709,57.266,71.077,-.067,.144,ug.panel)
        for i in range(6):
            x=-16.576+i*1.168
            box(x,-.094,64.164,.021,.064,13.789,ug.lead)
        for z in (57.933,61.912,65.921):
            for x,w,n in [(-15.851,.661,1),(-13.689,2.781,2),(-11.498,.662,1)]:
                ug.sash(x,z,w,2.383,n,3,-.135,.069)
            shade(-13.662,5.721,z+2.434,y=-.253)
            box(-13.659,-.172,z-.19,5.784,.165,.082,ug.white)
            for i in range(3):
                box(-13.648,-.102,z+2.798+i*.305,5.869,.032,.017,ug.lead)
        grille(-13.67,68.962,5.377,1.318,y=-.127)
        box(-13.674,-.144,70.537,5.865,.221,.184,ug.white)
    # Court return. The lower glass court already has two rows of sashes.
    with frame(-10.666,-39.705,0,pi):
        for j in range(10):
            for z in (57.964,61.942,65.921):
                if z>65 and 8.88<j*2.362<19.623:continue
                window(1.236+j*2.362,z,1.511,1.876,2)
    with frame(-34.572,-39.644,0,pi):
        for j in range(9):
            for z in (57.964,61.961):
                window(1.424+2.395*j,z,1.502,1.808,2)
    group('06  /  Sawtooth profiles and parapets')
    path=[(-47.652-6.032*t,73.222-1.158*t-.986*t*t) for t in np.linspace(0,1,9)]
    zinc(-34.573,-10.636,path,70.728,ends=.118)
    path=[(-39.661-8.27*t,70.366+2.942*(1-(1-t)**1.78)) for t in np.linspace(0,1,9)]
    zinc(-34.487,-30.934,path,67.821,ends=.134)
    path=[(-39.694-8.073*t,71.667+2.817*(1-(1-t)**1.842)) for t in np.linspace(0,1,8)]
    zinc(-20.326,-4.783,path,67.843,ends=.145)
    group('07  /  Open plant pit · condenser banks')
    flat(-30.972,-20.273,67.843,67.974,-47.814,8.109,ug.lead)
    flat(-30.986,-20.291,67.861,68.359,-39.924,.236,ug.ash)
    box(-25.574,-39.805,68.341,10.892,.284,.095,ug.steel)
    for x in (-30.33,-25.481,-20.861):
        for d in range(3):
            u=x+(d-1)*.171
            beam((u,-40.072,68.169),(u,-47.512,68.169),.074,ug.steel,8)
        for y in np.arange(-46.98,-40.193,1.45):
            box(x,y,68.042,.644,.072,.136,ug.iron)
    for ix,x in enumerate((-27.974,-23.46)):
        z=69.271+ix*.549
        for dx in (-.839,.839):
            box(x+dx,-44.095,68.16,.168,6.214,.393,ug.iron)
        box(x,-44.095,68.258,2.631,6.415,.264,ug.steel)
        for d in (-1,1):
            with frame(x+d*1.268,-44.095,0,d*pi/2):
                grille(0,68.415,6.101,z-68.506,-.103)
        for i in range(2):
            for j in range(5):
                u=x+(i-.5)*1.218;v=-44.095+1.253*(j-2)
                box(u,v,(68.354+z)/2,1.198,1.239,z-68.354,ug.panel)
                cyl(u,v,z+.023,.52,.092,ug.steel,20)
                cyl(u,v,z+.068,.461,.036,ug.shadow,20)
                for a in np.arange(8)*pi/4:
                    box(u+.271*cos(a),v+.271*sin(a),z+.096,.329,.104,.04,ug.lead,a+.37)
                cyl(u,v,z+.107,.137,.066,ug.steel,12)
                for a in np.arange(4)*pi/4:
                    box(u,v,z+.146,1.022,.014,.011,ug.iron,a)
    for y in (-40.598,-47.331):
        beam((-30.726,y,68.237),(-20.312,y,68.237),.098,ug.steel,9)
def west():
    group('08  /  Service tower · projecting landing')
    # Slender high core, low abutment and sky-lit slot each have their own front.
    flat(-10.735,-4.827,42.184,76.12,-52.967,6.196,ug.ash)
    flat(-10.674,-4.824,43.17,67.89,-46.778,7.067,ug.ash)
    with frame(0,-52.967,0):
        strip(-6.279,-5.317,62.264,75.649,1,1.612)
        for z in (64.966,69.106):window(-8.214,z,.911,.916,1,False)
        grille(-8.215,73.983,2.862,1.232)
        pipe(-10.456,-.102,62.611,76.025)
    low=P[29:]+P[0:1]+[[-4.851,-52.826],[-10.694,-52.828]]
    prism(low,43.813,62.509,ug.ash)
    prism(low,62.454,62.595,ug.lead)
    cap(P[29:]+P[0:1],62.734,.244)
    with edge_frame(29,0) as w:
        window(w*.5,58.229,3.825,2.615,4)
        ug.rack(w*.5,4.103,59.782,1.176,y=-.352,slats=4)
        pipe(w-.196,-.118,52.483,62.457)
    group('09  /  Curved west return · glass link')
    fillet=round_at(2,1.815,12)
    line=P[1:2]+fillet+P[3:7]
    # Tower beside the flights rests on a stepped red retaining wall.
    shell=line+[[-4.845,-39.763]]
    prism(shell,40.806,49.198,stone)
    prism(shell,49.181,71.019,ug.ash)
    cap(line,49.261,.311,edge)
    with elevation(P[1],fillet[0]) as w:
        strip(.093,2.362,51.471,71.84,2,1.424)
        for j,z in enumerate((53.446,57.74,61.876,65.952,70.023)):
            window(3.935,z,1.733 if j==0 else .925,1.068 if j==0 else 1.005,2 if j==0 else 1,False)
        pipe(2.524,-.109,50.114,71.723)
    with elevation(fillet[-1],P[3]) as w:
        for i,z in enumerate((50.577,54.655,58.637,62.647,66.625)):
            for x in (1.008,2.624):
                window(x,z,1.142,1.572,1)
        strip(w-.961,w-.165,49.447,71.701,1,1.146)
        pipe(w-1.32,-.131,47.561,71.611)
    with edge_frame(4,6) as w:
        strip(.146,1.314,45.906,70.365,1,1.664)
        for z in (46.114,50.313,54.398,58.498,62.599,66.675):
            window(5.849,z,1.278,1.748)
        pipe(1.531,-.132,44.308,71.068)
        strip(w-1.493,w-.007,43.37,70.339,2,1.82)
        for j in range(2):
            x=w-1.12+j*.731
            box(x,-.173,44.491,.712,.072,2.223,ug.mahog)
            box(x,-.212,44.686,.549,.035,1.446,ug.panes[1])
            box(x,-.249,44.435,.651,.084,.074,ug.steel)
        grille(3.865,44.767,2.344,1.053)
    group('10  /  Metal shells · core overrun')
    # Rotate X extrusion along the short plan direction for two roofs.
    with frame(0,0,0,pi*.5):
        path=[(10.941-7.564*t,76.297+2.643*t**1.464) for t in np.linspace(0,1,11)]
        zinc(-53.369,-46.749,path,75.922,ends=.223)
        path=[(4.877-9.667*t,75.632-4.825*(1-(1-t)**1.466)) for t in np.linspace(0,1,10)]
        zinc(-48.045,-39.778,path,70.594,ends=.311)
    path=[(-46.844-9.858*t,75.841-3.935*(1-(1-t)**1.394)) for t in np.linspace(0,1,13)]
    zinc(-4.873,2.66,path,70.819,ends=.326)
    # The overrun projects laterally over the curtain wall.
    flat(-4.923,-3.745,72.291,76.336,-52.891,6.059,ug.ash)
    with frame(0,-52.897,0):
        strip(-4.868,-3.76,73.427,76.271,1,.773,slats=True)
def build():
    R.seed(ID);ug.R.seed(ID);paints()
    with frame(*geo.origin,0,geo.angle):
        stone_lower()
        east()
        highrange()
        west()
        portal()
        import campus_steps
        campus_steps.build()
        control('Woodland Road, MVB',-13.658,-54.632,52.812)
