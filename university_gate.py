"""University Gate and the old Coliseum building, Park Row / Woodland Road.
Local X increases uphill towards the Wills tower, Y faces the opposite shops.
Heights are OS datum. See v2_refs.txt for photographs, age and measurement.
All solids are editable mesh batches, without view-dependent backgrounds.
"""
from kit import *
from royal import arch
import parkbed as geo,footing,shaders
ID=175420187
C='Park Row  /  University Gate'
P=geo.local(next(q['pts'] for q in city['buildings'] if q['id']==ID)).tolist()
R=random.Random(ID)
def group(s):
    setgroup(C,'UG  ·  '+s)
def paints():
    global ash,fine,white,silver,panel,lead,steel,iron,timber,mahog,redrock,soot,scar,plinth
    global rough,web,old,carve,shadow,panes,blind,roofglass,light,blue,patina,green,bronze,washed
    def m(t,c,k='trim'):return mat('UG  /  '+t,c,k)
    ash=m('Buff ashlar','D9C2A5','stone.ashlar')
    washed=m('Sheltered wall head','CCB699','stone.soiled')
    old=m('Edwardian stone','CDAD86','stone.ashlar')
    fine=m('Dressed reveals','D8BE97')
    carve=m('Capitals','DDC49C')
    plinth=m('Scuffed base','B09A7E')
    scar=m('Soot heel','726356')
    white=m('Aluminium sashes','E6E8DC','paint')
    panel=m('Pale cladding','D6D7D6','paint')
    silver=m('Raised seam roof','ADB6BD','metal')
    steel=m('Brushed rail','ACB4B4','metal')
    lead=m('Coping','5A6060','metal')
    iron=m('Cast and etched','323538','iron')
    shadow=m('Open joints','1E2428','matte')
    rough=[m('Rock face '+str(j),t,'stone.split') for j,t in enumerate(('AB9375','B09978','A18A70','B29B7B','B8A284'))]
    web=m('Vermiculated base','D2B996','stone.vermiculated')
    redrock=m('Woodland retaining stone','86513E','stone')
    timber=m('Hardwood panels','814637','paint')
    mahog=m('Hardwood stiles','62352D','paint')
    bronze=m('Entrance legend','561615','matte')
    panes=[m('Office glass '+str(j),t,'window') for j,t in enumerate(('343F44','3A4B50','494C46','27343D','344442'))]
    blind=m('Blue grey film','56766E','paint')
    roofglass=m('Atrium · roof','475B67','plate.glass')
    soot=mat('Park Street • condensed soot','3F3C35','sootfall')
    patina=mat('Park Street • dissolved iron','704D32','mineral')
    light=m('Round wall lamp','D0C7AD','opal')
    blue=m('Safety plates','215585','paint')
    green=m('Exit plates','296749','paint')

@contextlib.contextmanager
def elevation(start,end):
    """Walk start to end with the outside on the right."""
    with frame(*start,0,atan2(end[1]-start[1],end[0]-start[0])):
        yield dist(start,end)
def edge(i,j):return elevation(P[i],P[j])
def flat(a,b,z0,z1,y,d,m):
    if b-a>.0009 and z1-z0>.0009:box((a+b)*.5,y+d*.5,(z0+z1)*.5,b-a,d,z1-z0,m)
def field(a,b,z0,z1,y,m):
    if b>a and z1>z0:face([(a,y,z0),(b,y,z0),(b,y,z1),(a,y,z1)],m)

def sash(x,b,w,h,n=2,rows=4,y=-.051,trim=.116,cap=False,matte=False,film=0):
    """Individual frame members, recessed reveals and pitched projecting sill."""
    a=x-w/2;c=x+w/2
    field(a-.011,c+.011,b-.018,b+h+.012,y-.001,shadow)
    for j in range(n):
        l=a+j*w/n;r=l+w/n
        field(l,r,b,b+h,y-.008,blind if matte else R.choice(panes))
        if not matte and film>0:
            field(l,r,b,b+h*film,y-.013,blind)
    if trim:
        for X in (a-.5*trim,c+.5*trim):box(X,y-.029,b+.5*h,trim,.175,h+.027,fine)
        box(x,y-.027,b+h+trim*.5,w+2*trim,.163,trim,fine)
    for i in range(n+1):
        t=.073 if i==0 or i==n else .086
        box(a+w*i/n,y-.042,b+.5*h,t,.081,h+.028,white)
    for j in range(rows+1):
        box(x,y-.036,b+j*h/rows,w,.069,.063 if j in (0,rows) else .044,white)
    box(x,y-.062,b-.059,w+2*trim+.061,.267,.106,fine)
    box(x,y-.119,b-.007,w+2*trim+.073,.187,.027,lead if not cap else plinth)
    with frame(0,y+.144,0):shaders.runoff(None,x,b-.06,w+2*trim,1)
def grille(x,b,w,h,y=-.061):
    flat(x-w*.5,x+w*.5,b,b+h,y,.063,shadow)
    for s in (-1,1):box(x+s*w/2,y-.031,b+h/2,.051,.092,h+.088,lead)
    n=max(2,round(h/.083))
    for j in range(n+1):
        with frame(x,y-.062,b+j*h/n,roll=.357):box(0,0,0,w,.115,.029,iron)
def rack(x,w,b,h,y=-.311,n=4,slats=4):
    for j in range(n+1):
        u=x-w/2+w*j/n
        for s in (-1,1):
            box(u+s*.044,y,b+h*.5,.036,.104,h+.154,steel)
        for z in (b+.04,b+h-.032):
            flat(u-.03,u+.03,z-.03,z+.03,y,-y+.042,steel)
    for j in range(slats):
        box(x,y-.06,b+(j+.5)*h/slats,w+.186,.085,.032,panel)
def shade(x,w,b,y=-.163):
    for j in range(5):
        with frame(x,y-.124*j,b+.031*j,roll=-.283):box(0,0,0,w,.112,.029,panel)
    for u in np.linspace(x-w/2+.093,x+w/2-.093,4):
        beam((u,y,b-.018),(u,y-.617,b+.139),.023,steel)
        beam((u,y-.577,b+.135),(u,y,b+.685),.014,steel)
def pipe(x,y,b,t,w=.057):
    cyl(x,y,(b+t)/2,w,t-b,panel,10)
    for z in np.arange(b+.582,t,1.8):
        cyl(x,y,z,w+.012,.038,steel,10)
        beam((x,y,z),(x,.022,z),.022,steel)
def rough_face(w,b,t,cut,y=-.177):
    # Each rusticated block has a drafted margin and individual uneven return.
    # Cut openings by course, also clipping the first/last course to the opening.
    n=round((t-b)/.219)
    for row in range(n):
        az=b+row*(t-b)/n+.002;cz=b+(row+1)*(t-b)/n-.002
        l=-.226*(row%2)
        while l<w:
            r=l+R.choice((.438,.438,.438,.473,.549))
            bits=[(max(0,l+.002),min(w,r-.002),az,cz)]
            for ia,ic,ib,it in cut:
                if ic<=l or ia>=r or it<=az or ib>=cz:continue
                bits2=[]
                for a,c,low,high in bits:
                    if ic<=a or ia>=c or it<=low or ib>=high:bits2.append((a,c,low,high));continue
                    bits2.extend([(a,ia,low,high),(ic,c,low,high),(max(a,ia),min(c,ic),low,ib),(max(a,ia),min(c,ic),it,high)])
                bits=bits2
            for a,c,lo,hi in bits:
                if c-a<.016 or hi-lo<.016:continue
                inset=min((c-a)*.17,(hi-lo)*.156,.013)
                front=y+R.uniform(-.012,.013)
                v=[(u,v,z) for v,e in ((-.017,0),(front+.014,0),(front,inset)) for u,z in ((a+e,lo+e),(c-e,lo+e),(c-e,hi-e),(a+e,hi-e))]
                fs=[(3,2,1,0),(8,9,10,11)]+[(k+i,k+(i+1)%4,k+(i+1)%4+4,k+i+4) for i in range(4) for k in (0,4)]
                mesh(v,fs,R.choice(rough))
            l=r

def lobby(x,w,top,principal=True):
    b=footing.here(x,-.237)+.021
    left=x-w/2;right=x+w/2
    door=1.927 if principal else 2.026
    trans=b+2.458
    field(left,right,b,top,-.067,R.choice(panes))
    box(x,-.281,b-.112,w+.051,.622,.226,plinth)
    for s in (-1,1):
        for u in (x+s*w/2,x+s*door/2):
            box(u,-.142,(b+top)/2,.135,.164,top-b,white)
        l=x+s*(door+w)/4
        for j in range(1,6):
            box(l,-.148,b+(trans-b)*j/5,(w-door)/2,.095,.057,white)
        for j in range(1,4):
            box(l,-.148,trans+(top-trans)*j/4,(w-door)/2,.095,.057,white)
        u=x+s*door*.25
        box(u,-.161,(trans+b)/2,door/2-.026,.107,trans-b,mahog)
        for j in range(6):
            z=trans-.207-j*.394
            box(u,-.222,z,door/2-.039,.033,.373,timber)
            box(u-s*.296,-.244,z,.119,.022,.326,shadow)
            box(u,-.262,z-.053,door/2-.057,.044,.211,mahog if j%3==0 else timber)
        box(u+s*.316,-.251,b+1.153,.071,.079,.236,bronze)
        beam((u+s*.324,-.295,b+1.212),(u+s*.143,-.291,b+1.212),.019,steel)
        box(l,-.202,b+1.453,(w-door)/2-.083,.021,.411,white if s<0 else bronze)
    for z in (trans,top):box(x,-.144,z,w,.147,.131,white)
    for z in (b+.842,b+1.471):box(x,-.259,z,.071,.074,.109,steel)
    if principal:
        field(x-door/2+.063,x+door/2-.063,trans+.061,top-.049,-.086,blind)
        for z,t in [(trans+.967,'UNIVERSITY'),(trans+.583,'GATE')]:
            label(t,x,-.189,z,.348,bronze,max_width=door-.291,font='Carved')
        for d in (-.677,.677):
            box(x+d,-.198,top+.338,.157,.277,.273,steel)
            box(x+d,-.207,top+.198,.136,.221,.037,light)
    return b
def arched_lower(x,b,w=2.588,tall=False,vent=True):
    z=b+2.522;h=.148;r=w*.5
    sash(x,b,w,z-b,2,4,y=-.057,trim=.162,cap=True,matte=R.random()<.35,film=R.choice((.26,.46,.74)))
    face([(x+r*cos(pi*j/16),-.069,z+h*sin(pi*j/16)) for j in range(17)],blind)
    arch(x,z,r-.027,h-.025,.067,-.118,.061,white,14)
    arch(x,z,r+.039,h+.042,.158,-.217,.236,fine,16)
    box(x,-.116,z+h/2,.072,.059,h,white)
    if vent:grille(x,z+.391,w,.889)
    else:
        flat(x-r-.121,x+r+.121,z+.314,z+1.393,-.112,.173,ash)
        for u in (x-.427,x+.427):box(u,-.121,z+.87,.011,.025,1.03,plinth)
    # Curved glass rain protection on two suspended cantilevers.
    for j in range(12):
        def p(k,y):return x+(k/12-.5)*(w+.361),y,z+.336+.087*(1-((k-6)/6)**2)
        face([p(j,-1.063),p(j+1,-1.063),p(j+1,-.195),p(j,-.195)],roofglass)
        beam(p(j,-1.069),p(j+1,-1.069),.036,steel)
    for s in (-1,1):
        u=x+s*(r-.139)
        beam((u,-.201,z+.211),(u,-1.086,z+.269),.039,steel)
        beam((u,-.204,z+1.334),(u,-1.036,z+.317),.016,steel)
        for y,v in [(-1.046,.32),(-.224,1.314)]:
            sphere(u,y,z+v,.052,.047,.052,steel,7,4)
    if tall:box(x,-.13,b-.424,w+.203,.236,.723,ash)

def stringer(w,z):
    for o,d,h,m in ((-.148,.225,.161,fine),(-.04,.318,.064,plinth),(.016,.343,.036,scar)):
        flat(-.057,w+.057,z+o-h/2,z+o+h/2,-d,.132+d,m)
def modern(w,high):
    """Two differently stepped ranges either side of the recessed main door."""
    b=43.221
    n=3 if high else 4
    d=w/n
    mix=48.877
    top=53.31 if high else mix
    eave=60.693 if high else 56.415
    direction=1 if high else -1
    smooth=w-4.44 if high else .0
    width=4.44
    flat(.0,w,42.401,eave,-.024,.323,ash)
    holes=[(smooth,smooth+width,41,mix+.017)]
    flat(smooth,smooth+width,42.667,mix,-.165,.212,ash)
    narrow=smooth+width*.484
    sash(narrow,44.287,1.887,2.108,trim=.069,y=-.178,film=.53)
    grille(narrow,46.964,2.024,1.164,y=-.179)
    u=w-.473 if high else .473
    for z,d0,d1,h0,m in ((44.035,.457,.457,2.063,plinth),(45.063,.521,.493,.166,fine),(46.84,.399,.392,3.447,fine),(48.598,.457,.474,.199,plinth)):
        if z<45.:box(u,-.236,z,.917,.496,h0,m)
        else:cyl(u,-.12,z,d0,h0,m,17,d1)
    xplate=narrow-direction*1.394
    box(xplate,-.206,47.084,.513,.026,.288,steel)
    box(xplate,-.224,47.094,.409,.014,.031,white)
    for j in range(n):
        x=(j+.5)*d
        if j!=(n-1 if high else 0):
            arched_lower(x,44.287,vent=(high or j!=3),tall=True)
            holes.append((x-1.462,x+1.462,42.348,48.493))
        if high:
            grille(x,52.259,1.245,.349)
            holes.append((x-.672,x+.672,52.203,52.669))
        for z in ([49.854,54.292] if high else [49.854]):
            slots=[(x,2)]
            if j<n-1:slots.extend([(x+d*.351,1),(x+d*.649,1)])
            if j==0 and not high:slots[0]=(x+.142,2)
            for u,l in slots:
                a=.884*l
                if z<top:
                    holes.append((u-a/2-.142,u+a/2+.142,z-.107,z+2.254))
                sash(u,z,a,2.086,l,4,y=-.062,trim=.11 if z<top else .057)
        if high and j<n-1:
            box(x+d*.5,-.157,52.017,d*.561,.156,.147,fine)
    rough_face(w,42.888,top,holes)
    stringer(w,mix)
    if high:flat(-.012,w+.012,top-.088,top+.037,-.206,.244,fine)
    s=eave-2.713
    a=.964
    flat(a-.15,w-a+.15,s-.139,eave+.068,-.152,.174,plinth)
    sash(w*.5,s,w-2*a,eave-s-.121,round((w-2*a)/1.016),3,y=-.166,trim=.045)
    rack(w*.5,w-2*a-1.568,s-.331 if high else s-.824,1.842,-.689,round((w-2*a)/1.972),4)
    for x in (.367,w-.367):flat(x-.344,x+.344,s-.666,eave+.044,-.316,.461,ash)
    # Dark rebate followed by a projecting ventilated soffit.
    flat(-.067,w+.067,eave-.13,eave+.112,-.472,.619,lead)

def link(w,kind):
    principal=kind==1
    ztop=(60.593,60.499,56.347)[kind]
    flat(0,w,42.763,ztop,-.029,.223,panel)
    m=round(w/1.147)
    for j in range(1,m):box(w*j/m,-.04,(ztop+43.204)/2,.012,.022,ztop-43.204,lead)
    for z in np.arange(43.327,ztop,.984):
        box(w*.5,-.039,z,w,.022,.015,lead)
    if principal:lobby(w*.5,w-.422,48.258)
    elif kind==0:
        with frame(1.061,0,0):rough_face(w-2.122,42.882,49.771,[])
        for u in (.536,w-.536):
            flat(u-.442,u+.442,42.768,49.784,-.071,.063,panel)
            for z,m in ((45.089,blue),(45.183,green)):box(u,-.104,z,.507,.026,.095,m)
            beam((u,-.077,46.284),(u,-.197,46.284),.154,iron,16)
            beam((u,-.196,46.284),(u,-.218,46.284),.118,light,16)
            box(u,-.221,46.311,.266,.048,.029,iron)
    else:
        with frame(1.093,0,0):rough_face(w-2.186,42.882,51.926,[])
        for u in (.631,w-.631):
            sash(u,44.205,.763,2.208,1,4,y=-.065,trim=.052)
            sash(u,49.802,.763,2.115,1,4,y=-.065,trim=.052)
    if kind<2:
        for z in (49.803,54.252):
            for j in range(3):
                u=w*(.152+.348*j)
                if kind==0 and j==2:grille(u,z,.811,2.075)
                else:sash(u,z,.776,2.071,1,1,y=-.054,trim=.037)
            shade(w*.5,w-.193,z+2.191)
    u=w*.5
    if not principal:
        sash(u,ztop-2.302,.961,1.672,2,2,y=-.055,trim=.038)
        rack(u,1.575,ztop-2.292,1.578,-.644,2,6)
    for x in (.159,w-.159):pipe(x,-.133,43.285,ztop+.029)
    shade(u,w-.334,ztop-.484)
    flat(-.027,w+.027,ztop-.076,ztop+.085,-.24,.452,steel)

def modern_front():
    for i,j,high in [(66,65,True),(61,60,False)]:
        group('01  /  Main range' if high else '02  /  East offices')
        with edge(i,j) as w:modern(w,high)
    group('03  /  Entrance and metal links')
    for kind,(i,j) in enumerate(((68,67),(64,62),(59,58))):
        with edge(i,j) as w:link(w,kind)
    group('04  /  Projecting west gable')
    with edge(70,69) as w:
        x=w*.492
        void=[(x-1.459,x+1.459,42.645,47.29)]
        arched_lower(x,44.283,tall=True,vent=False)
        flat(x-1.49,x+1.49,47.079,48.513,-.153,.193,ash)
        void[0]=(x-1.459,x+1.459,42.645,47.308)
        for z in (49.854,54.292):
            void.append((x-1.648,x+1.648,z-.105,z+2.259))
            sash(x,z,2.971,2.139,3,y=-.08,trim=.146,matte=True)
        grille(x,58.945,3.162,.764,-.097)
        void.append((x-1.676,x+1.676,58.894,59.774))
        rough_face(w,42.905,60.378,void)
        stringer(w,48.877)
        flat(-.016,w+.043,60.255,60.385,-.231,.384,lead)
        rack(x,3.481,58.873,1.329,-.686,3,4)
        cyl(.529,-.053,62.646,.095,4.591,fine,14)
        flat(w-.377,w,60.302,66.68,-.164,.49,fine)
        for z in np.arange(60.421,66.652,.218):box(w-.187,-.183,z,.402,.091,.191,rough[1])
        for z in np.arange(60.437,66.863,.411):
            left=.526+max(0,z-65.19)*3.983
            flat(left,w-.364,z-.009,z+.009,-.049,.023,lead)
    with edge(72,71) as w:
        for z in (44.302,49.844,54.292,58.761):
            sash(w*.548,z,1.034,2.193 if z!=58.761 else 1.096,1,4 if z!=58.761 else 2,trim=.055)
        sash(.449,43.773,.636,13.028,1,22,y=-.077,trim=.065)
        flat(-.067,w+.043,60.237,60.433,-.141,.363,lead)
    with edge(71,70) as w:
        sash(w*.44,43.788,.744,14.316,1,24,trim=.087)
        for z in (44.174,44.568):beam((w*.444,-.174,z),(w*.444,-.246,z),.104,iron)
    with edge(75,74) as w:
        x=w*.502
        void=[]
        for z in (44.287,49.854,54.292):
            void.append((x-1.646,x+1.646,z-.11,z+2.814))
            sash(x,z,2.973,2.703 if z<48 else 2.235,3,y=-.098,trim=.143)
        rough_face(w,42.786,60.234,void)
        sash(x,58.648,3.104,1.371,3,2,y=-.208,trim=.063)
        rack(x,3.495,58.162,1.794,-.683,3,4)
        pipe(w-.327,-.304,43.338,60.283)
        flat(-.123,w+.127,60.226,60.355,-.21,.41,lead)
    with edge(77,76) as w:
        with frame(1.781,0,0):rough_face(w-1.781,42.941,48.832,[(3.004,4.944,44.18,46.779)])
        sash(1.076,43.994,1.765,15.781,2,23,trim=.076)
        sash(5.777,44.263,1.756,2.209,2,4,y=-.133)
        for z in (49.892,54.207,58.579):
            for u in (5.026,6.468):sash(u,z,.893,.856,1,1,y=-.098,trim=.053)
        pipe(w-.422,-.226,43.436,48.875)
        flat(1.817,w,48.762,48.896,-.25,.29,lead)

# The Coliseum frontage. The bases form the chords of the bend, with a pair
# of engaged shafts set on each projecting OSM pier. East of the wide opening
# each bay becomes a biforium under a single relieving arch.
def cornice(w,pier=False):
    d=.317 if pier else .0
    for z,h,t,m in ((49.746,.061,.23,carve),(49.808,.069,.285,plinth),(49.892,.087,.313,carve),
        (50.146,.437,.213,fine),(50.323,.089,.301,carve),(50.416,.07,.373,plinth),
        (50.447,.043,.401,carve),(50.791,.116,.496,plinth),(50.865,.055,.563,carve),
        (50.976,.166,.643,carve),(51.09,.056,.697,scar)):
        box(w*.5,-(t+d)/2+.031,z,w+.056,t+d+.102,h,m)
    for n,z,dy,hh,ww in ((max(2,round(w/.552)),50.599,.531,.232,.196),(max(2,round(w/.162)),50.363,.346,.121,.094)):
        for j in range(n):
            x=(j+.5)*w/n
            box(x,-(dy+d)*.5,z,ww,dy+d,hh,fine)
            if hh>.19:
                for zp,dx in ((-.108,.045),(.083,.064)):
                    box(x,-dy-d+.028,z+zp,ww+dx,.207,.065,carve)
    if not pier:
        flat(-.016,w+.017,51.034,52.528,-.037,.486,washed)
        flat(-.041,w+.045,52.495,52.585,-.141,.604,lead)
    else:
        box(w*.5,-.148,51.839,.502,.597,1.577,fine)
        box(w*.5,-.177,52.612,.574,.676,.078,scar)
        box(w*.5,-.177,52.679,.643,.725,.061,lead)
def engaged(x,z,top,r,y,rich):
    # Taper, lower collar, abacus and two staggered rings of carved leaves.
    h=top-z
    a=1.22 if rich else 1.115
    for t,d,r1,r2,m in ((0,.39,1.39,1.39,plinth),(.39,.29,1.296,1.084,fine),(.68,.282,1.182,1.169,carve),(.962,.22,1.016,.984,plinth)):
        cyl(x,y,z+(t+d*.5)*r,r*r1,r*d,m,14,r*r2)
    k=2.046 if rich else 1.436
    u=top-k*r;l=z+1.177*r
    cyl(x,y,(l+u)*.5,r,u-l,fine,16,r*.909)
    for t,d,r1,r2,m in ((0,.17,.971,1.039,plinth),(.17,.156,1.128,1.074,carve),(.329,k-.603,.956,1.402,fine),(k-.28,.229,1.462,1.448,carve)):
        cyl(x,y,u+(t+d*.5)*r,r*r1,r*d,m,14,r*r2)
    box(x,y,top-.015,r*3.272,r*2.914,r*.29,carve)
    if not rich:return
    for ring in (0,1):
        for j in range(7):
            phi=(j+ring*.417)*pi/6
            with frame(x,y,u,phi):
                v=1.032+ring*.361;h=.618+.706*ring
                a=(r*(v-.291),0,r*(h-.319))
                b=(r*(v+.211),0,r*(h+.234))
                beam(a,b,.249*r,carve,6,.178*r)
                sphere(*b,.189*r,.166*r,.143*r,carve,6,4)
    for s in (-1,1):
        beam((x+s*r*1.212,y-.727*r,top-.489*r),(x+s*r*1.212,y-1.29*r,top-.489*r),r*.277,plinth,10)
        sphere(x+s*r*1.212,y-1.316*r,top-.489*r,.185*r,.078*r,.186*r,carve,6,4)
def pier(double=True):
    w=1.183
    flat(-w/2,w/2,42.204,45.907,-.497,.611,plinth)
    flat(-.436,.436,44.002,45.601,-.515,.061,fine)
    for u in (-.445,.445):box(u,-.519,44.851,.036,.052,1.607,carve)
    for z,h,v,d,m in [(43.689,.258,1.246,.553,scar),(43.882,.127,1.287,.585,plinth),
        (45.726,.091,1.223,.534,plinth),(45.799,.074,1.308,.583,fine),(45.901,.104,1.396,.623,carve)]:
        box(0,-d/2,z,v,d,h,m)
    flat(-.397,.397,45.916,49.961,-.282,.377,old)
    for u in ((-.263,.263) if double else (0,)):engaged(u,45.946,49.872,.203,-.382,True)
    with frame(-.713,0,0):cornice(1.426,True)
def baserelief(left,right):
    if right-left<.04:return
    flat(left,right,42.461,45.822,-.145,.238,plinth)
    flat(left,right,42.921,43.781,-.237,.296,scar)
    flat(left,right,43.824,44.006,-.208,.276,old)
    flat(left,right,45.717,45.908,-.228,.286,carve)
    for j in range(3):
        z=44.008+j*.568
        w=1.047
        a=left-w*.5*(j%2)
        while a<right-.046:
            l=max(left,a);r=min(a+w,right)
            if r-l>.053:
                flat(l+.011,r-.011,z+.011,z+.561,-.176,.138,carve)
                if r-l>.168:flat(l+.052,r-.052,z+.053,z+.518,-.187,.045,web)
            a+=w
def xz_block(p,y,d,m):
    n=len(p)
    mesh([(x,v,z) for v in (y,y+d) for x,z in p],
         [tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,(i+n),(i+1)%n+n,(i+1)%n) for i in range(n)],m)
def radial(w,x,r,z,rise,fancy):
    # Terminate every drafted bed on the outer face of the radial stones.
    b=45.851;top=49.766;t=.415 if not fancy else .509
    h=(top-b)/10
    def arc(v):
        k=(v-z)/(rise+t)
        return (r+t)*sqrt(max(0,1-max(0,k)**2))
    for j in range(10):
        l=b+j*h+.011;v=l+h-.021
        e=arc(l);f=arc(v)
        d=-.134+R.uniform(-.008,.007)
        if e<.001:
            if j%2:
                for a,c in ((-.052,x-.008),(x+.008,w+.049)):flat(a,c,l,v,d,.18,fine)
            else:flat(-.052,w+.052,l,v,d,.18,fine)
        else:
            xz_block([(-.028,l),(x-e,l),(x-f,v),(-.028,v)],d,.19,fine)
            xz_block([(x+e,l),(w+.028,l),(w+.028,v),(x+f,v)],d,.19,fine)
    if z>b:
        for s in (-1,1):
            a=x+s*r;u=a+s*t
            n=max(1,round((z-b)/h))
            for j in range(n):flat(min(a,u),max(a,u),b+(z-b)*j/n+.01,b+(z-b)*(j+1)/n-.01,-.145,.236,fine)
    n=15 if fancy else 11
    for j in range(n):
        u=pi*j/n+.006;v=pi*(j+1)/n-.006
        def point(a,q):return x+(r+q)*cos(a),z+(rise+q)*sin(a)
        zt=.133 if j==n//2 else 0
        xz_block([point(u,0),point(u,t+zt),point(v,t+zt),point(v,0)],-.161-zt,.358,carve if zt else fine)
    base=z+rise
    xz_block([(x-.182,base-.033),(x+.182,base-.033),(x+.335,base+.598),(x-.335,base+.598)],-.419,.363,carve)
    for j in range(-2,3):
        beam((x+j*.061,-.413,base+.042),(x+j*.114,-.432,base+.491),.024,plinth,6,.046)
    box(x,-.311,base+.608,.733,.402,.109,carve)
    box(x,-.317,base+.676,.844,.443,.069,plinth)

def arc_light(x,z,r,h,y,m):
    face([(x+r*cos(pi*i/20),y,z+h*sin(pi*i/20)) for i in range(21)],m)
def cinema_bay(w,mode):
    x=w*.5
    wide=mode=='door';twin=mode=='pair'
    r=2.075 if wide else (1.082 if twin else 1.154)
    z=47.794 if wide else 47.926 if twin else 47.829
    rise=1.028 if wide else .894 if twin else 1.151
    cornice(w)
    if twin:baserelief(-.017,w+.017)
    else:
        baserelief(-.021,x-r-.023);baserelief(x+r+.023,w+.021)
    radial(w,x,r,z,rise,wide)
    if twin:
        arc_light(x,z,r,rise,-.028,fine)
        arch(x,z,r-.095,rise-.097,.101,-.203,.223,carve,15)
        a=r*.442;b=45.941
        for s in (-1,1):
            u=x+s*(a+.065)
            sash(u,b,2*a,z-b,1,6,y=-.05,trim=.032,matte=False)
            arc_light(u,z,a,a*.958,-.073,panes[3])
            arch(u,z,a-.038,a*.958-.041,.059,-.151,.111,white,9)
            arch(u,z,a+.021,a*.958+.023,.121,-.203,.211,carve,9)
            box(x+s*(r-.019),-.145,(b+z)*.5,.138,.176,z-b+.028,fine)
        engaged(x,b,z+.056,.079,-.151,False)
        box(x,-.137,b-.063,2*r+.416,.429,.122,plinth)
        with frame(0,-.062,0):shaders.runoff(None,x,b,2*r,1)
    else:
        arc_light(x,z,r,rise,-.061,blind)
        arch(x,z,r-.064,rise-.064,.066,-.133,.122,white,21)
        if wide:
            lobby(x,2*r-.122,z,False)
            for frac in (.324,.646):arch(x,z,(r-.043)*frac,(rise-.042)*frac,.039,-.128,.112,white,17)
            for i in range(1,8):
                a=pi*i/8
                beam((x+.659*cos(a),-.124,z+.303*sin(a)),(x+(r-.031)*cos(a),-.124,z+(rise-.021)*sin(a)),.023,white,6)
            box(x,-.187,47.184,1.945,.078,.061,white)
        else:
            box(x,-.087,z+rise*.5,.061,.058,rise,white)
            b=44.118
            sash(x,b,r*2,z-b-1.504,2,5,y=-.071,trim=.053,cap=True,film=.756)
            field(x-r,x+r,z-1.505,z,-.065,panes[3])
            for s in (-1,1):box(x+s*(r-.031),-.106,z-.755,.065,.103,1.527,white)
            box(x,-.118,z,2*r,.07,.082,white)
            flat(x-r-.017,x+r+.017,42.722,b-.08,-.118,.188,plinth)
            box(x,-.191,44.046,r*2+.307,.264,.133,carve)
def midpoint(i,j):return [(a+b)/2 for a,b in zip(P[i],P[j])]
def cinema():
    group('05  /  Colonnade · plinths and paired shafts')
    bays=[midpoint(i,j) for i,j in ((13,16),(18,21),(22,25),(26,29),(31,34),(35,38),(41,44),(45,48),(49,52),(53,55))]
    bays[-1]=[bays[-1][0],bays[-1][1]-.139]
    for j,(a,b) in enumerate(zip(bays,bays[1:])):
        mode='pair' if j<5 else ('door' if j==5 else 'single')
        group('06  /  Paired arches' if j<5 else '07  /  Fanlight' if j==5 else '08  /  Tall arches')
        with elevation(b,a) as w:
            # Walk the curved centre of the nine-metre entrance bay as
            # well as the measured ends. Keep the glass outside point 40.
            with frame(0,-(.109 if j==5 else .029),0):cinema_bay(w,mode)
        group('05  /  Colonnade · plinths and paired shafts')
        phi=atan2(a[1]-b[1],a[0]-b[0])
        with frame(*b,0,phi):pier()
        if not j:
            with frame(*a,0,phi+.131):pier()
        if j==5:
            with frame((a[0]+b[0])/2,(a[1]+b[1])/2,0,phi):
                box(0,-.324,50.05,.983,.548,.453,old)
                for z,dz,t in [(50.291,.077,1.127),(50.351,.051,1.243),(50.499,.223,1.371)]:
                    box(0,-.428,z,t,.711,dz,carve)
    group('09  /  Woodland Road · curved corner')
    with edge(13,8) as w:
        x=w/2
        b=footing.here(x,-.395)
        flat(.0,w,b,47.292,-.068,.169,panel)
        arc_light(x,47.292,w*.499,.55,-.079,panes[2])
        arch(x,47.292,w*.496,.55,.246,-.312,.366,carve,13,True)
        for a in np.linspace(0,pi,6):
            beam((x,-.092,47.274),(x+w*.493*cos(a),-.099,47.293+.552*sin(a)),.026,white)
        for u in (.057,w-.057):
            box(u,-.096,45.474,.141,.136,3.766,fine)
            box(u,-.105,47.321,.313,.261,.108,carve)
        box(x,-.163,47.252,w,.233,.126,white)
        box(x,-.123,45.928,.022,.091,2.649,white)
        box(x,-.216,47.082,.352,.261,.133,light)
        xz_block([(x-.163,47.806),(x+.163,47.806),(x+.365,48.646),(x-.365,48.646)],-.764,.828,carve)
        beam((x,-.736,48.523),(x,-.858,48.523),.212,carve,14)
        beam((x,-.842,48.523),(x,-.901,48.523),.117,plinth,14)
        for j in range(7):
            x=.19+(w-.38)*j/6
            z=footing.here(x,-1.24)
            cyl(x,-1.24,z+.417,.018,.841,iron,7)
            if j:cyl(x,-1.24,z+.873,.028,.123,iron,6,.005)
            if j>0:beam((x,-1.24,z+.771),a,.026,iron)
            a=(x,-1.24,z+.771)
    for j in range(13,8,-1):
        with edge(j,j-1) as w:
            cornice(w)
            for k in range(6):
                z=48.31+k*.237
                flat(-.031,w+.031,z,z+.225,-.104,.326,fine)
    prism(P[8:14],48.121,52.496,old)
    with edge(7,4) as w:
        cornice(w)
        with frame(w*.492,0,0):pier()
    with edge(4,0) as w:
        cornice(w)
        flat(.0,w,43.266,50.252,-.21,.374,old)
    with edge(56,55) as w:
        flat(-.08,w+.072,42.945,52.424,-.059,.371,ash)
        flat(-.086,w+.124,52.421,52.54,-.154,.572,lead)

def ribbon(a,b,c,d,mat):
    """Quad skin with thickness from outer to inner along local vertical."""
    face([a,b,c,d],mat)
def zinc(a,b,path,base=None,over=.0,ends=.046,wall=None,glass=False,edge=True,step=.615):
    """Extrude a measured y,z profile in x, highest y first.
    Roof ribbing follows the curvature and continues over the drip.
    The volume inside the wall line stops short of the overhang."""
    assert a<b and all(q[0]<p[0] for p,q in zip(path,path[1:])),path
    depth=.116 if glass else .191
    x0=a-ends;x1=b+ends
    sill=path[0][0]-over
    if base is not None:
        # Trim the gable at the real wall line, not at the leading edge.
        shape=[]
        for ((y,z),(v,h)) in zip(path,path[1:]):
            if v>=sill:continue
            u=min(y,sill)
            k=z+(h-z)*(u-y)/(v-y)
            if not shape:shape.append((u,k-.107))
            shape.append((v,h-.107))
        assert all(h>base for y,h in shape)
        arr=shape+[(shape[-1][0],base),(shape[0][0],base)]
        n=len(arr)
        mesh([(x,y,z) for x in (a,b) for y,z in arr],
             [tuple(reversed(range(n))),tuple(range(n,n*2))]+[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)],wall or ash)
    n=round((b-a)/step)
    for i,((y,z),(v,h)) in enumerate(zip(path,path[1:])):
        p=(x0,y,z);q=(x1,y,z);r=(x1,v,h);s=(x0,v,h)
        sub=lambda pt:(pt[0],pt[1],pt[2]-depth)
        ribbon(p,s,r,q,roofglass if glass else silver)
        if not glass:
            ribbon(sub(p),sub(q),sub(r),sub(s),panel if y>=sill-.148 else lead)
            for l,u in ((p,s),(r,q)):ribbon(l,sub(l),sub(u),u,steel)
            if i==0:ribbon(q,sub(q),sub(p),p,steel)
            if i==len(path)-2:ribbon(s,sub(s),sub(r),r,steel)
        for j in range(n+1):
            x=x0+(x1-x0)*j/n
            rr=(.057 if j%4==0 else .037) if glass else .016
            beam((x,y+.012,z+.004),(x,v-.012,h+.004),rr,white if glass else steel,5)
        if edge:
            for x in (x0,x1):
                beam((x,y,z+.011),(x,v,h+.011),.062,steel,7)
        if glass:
            beam((x0,y,z+.012),(x1,y,z+.012),.037,white,6)
            if i==len(path)-2:beam((x0,v,h),(x1,v,h),.056,white,6)
    for j,(y,z) in enumerate((path[0],path[-1])):
        if not glass:
            box((x0+x1)/2,y,z-.123,x1-x0+.083,.117,.317,steel)
            box((x0+x1)/2,y,z-.273,x1-x0+.098,.182,.059,lead)
            if not j and over>.15:
                box((x0+x1)/2,y,z-.332,x1-x0+.091,.078,.067,silver)
                for xx in np.linspace(a+.081,b-.081,max(3,int((b-a)/1.967))):
                    beam((xx,sill-.05,z-.221),(xx,y-.032,z-.214),.052,lead,6)
                for yy in np.arange(y-.119,sill,-.097):
                    h0=float(np.interp(yy,*zip(*path[::-1])))
                    box((a+b)/2,yy,h0-depth-.005,b-a,.027,.017,steel)
def skin_loft(lines):
    """A series of longitudinal sections, stepped into the old shell.
    Each section is x, front y, back y, eave and crown. No arithmetic
    assumption of a flat or rectilinear footprint around the bend."""
    def strip(x,y,v,z,h):
        return [(x,y+(v-y)*j/8,z+(h-z)*(1-(1-j/8)**1.47)) for j in range(9)]
    def down(p,d):return (*p[:2],p[2]-d)
    for j,(a,b) in enumerate(zip(lines,lines[1:])):
        p=strip(*a);q=strip(*b)
        for i,(l,r,c,d) in enumerate(zip(p,p[1:],q,q[1:])):
            ribbon(l,r,d,c,silver)
            ribbon(down(c,.221),down(d,.221),down(r,.221),down(l,.221),panel)
            if i==0:
                ribbon(c,down(c,.221),down(l,.221),l,steel)
                beam(down(c,.229),down(l,.229),.06,lead)
                beam(down(c,.019),down(l,.019),.044,steel)
            if i==7:
                ribbon(r,down(r,.227),down(d,.227),d,steel)
                beam(d,r,.067,steel)
            if j==0 or j==len(lines)-2:
                u,v=(l,r) if j==0 else (d,c)
                ribbon(u,down(u,.226),down(v,.226),v,steel)
                beam(u,v,.047,steel)
            n=max(1,round((b[0]-a[0])/.606))
            for k in range(n):
                f=k/n
                beam(tuple(np.array(l)*(1-f)+np.array(c)*f),tuple(np.array(r)*(1-f)+np.array(d)*f),.016,steel,5)
        # Glazed clerestory set back beneath the soffit.
        e,f=p[2],q[2]
        x,y=e[:2];u,v=f[:2]
        with elevation((u,v),(x,y)) as w:
            sill=53.498
            h=min(e[2],f[2])-.346
            flat(-.016,w+.016,51.523,h+.074,-.023,.529,ash)
            sash(w/2,sill,w-.167,h-sill,round(w/.981),3,y=-.067,trim=.045)
        base=[(x,y),(u,v),q[-1][:2],p[-1][:2]]
        prism(base,51.369,min(e[2],f[2])-.301,ash)
        for i,(l,r,c,d) in enumerate(zip(p[2:],p[3:],q[2:],q[3:])):
            if j==0:
                ribbon((l[0],l[1],54.2),down(l,.16),down(r,.16),(r[0],r[1],54.2),ash)
            if j==len(lines)-2:
                ribbon((c[0],c[1],54.2),(d[0],d[1],54.2),down(d,.16),down(c,.16),ash)
        ribbon((*p[-1][:2],54.),down(p[-1],.16),down(q[-1],.16),(*q[-1][:2],54.),ash)
        ribbon((*q[2][:2],h-.014),down(q[2],.143),down(p[2],.143),(*p[2][:2],h-.014),lead)

def atrium():
    group('12  /  Glazed court · purlins and galleries')
    a=-41.957;b=-11.124
    # The glass has mixed returns (down to the court floor). Interpolate the
    # curved section from opaque sheets at the east and west bearings.
    path=[(-31.456-8.287*t,57.272+4.109*(1-t)**1.776) for t in np.arange(9)/8]
    zinc(a,b,path,glass=True,step=.992)
    z0=48.314
    box((a+b)/2,-35.716,z0-.209,b-a,8.967,.418,plinth)
    for i in range(2):
        y=-31.292 if not i else -39.667
        h=61.512 if not i else 57.516
        with frame(b if not i else a,y,0,pi if not i else 0):
            w=b-a
            # Local negative y must face the court.
            with frame(w,0,0,pi):
                flat(-.021,w+.021,46.105,h,-.02,.419,ash)
                for z in ([49.27,53.852,58.187] if not i else [49.27,53.852]):
                    sash(w*.5,z,w-.388,2.573,round(w/1.367),3)
                for z in (48.269,52.654):
                    box(w/2,-.807,z,w,1.656,.198,plinth)
                    for t in (z+.349,z+1.173):box(w/2,-1.565,t,w,.057,.067,steel)
                    for x in np.linspace(.1,w-.1,21):box(x,-1.563,z+.602,.059,.055,1.196,steel)
                for x in np.linspace(.516,w-.53,9):cyl(x,-.735,(z0+h-.319)*.5,.14,h-z0-.319,white)
        # Low strips under the galleries and fittings on the upper parapet.
                for x in np.arange(2.571,w,5.1):
                    for z in (52.519,56.672):
                        box(x,-.907,z,1.791,.212,.048,white)
                        box(x,-.907,z-.039,1.743,.166,.043,light)
                        if z>54:
                            for u in (x-.744,x+.744):
                                beam((u,-.907,z+.017),(u,0,z+.215),.016,steel)
                        shoplight(x,-.912,z-.074,1.65,56,(1,.891,.789))
    for j,x in enumerate(np.linspace(a+.043,b-.043,9)):
        for (v,z),(r,h) in zip(path,path[1:]):
            beam((x,v,z-.161),(x,r,h-.161),.121,panel,6)
            beam((x,v,z-.17),(x,r,h-.613),.034,steel,6)
            beam((x,v,z-.635),(x,r,h-.635),.047,steel,6)
        if j in (3,6):
            box(x,-35.649,52.713,1.564,8.61,.279,plinth)
            for s in (-1,1):
                for y in np.arange(-38.139,-32.54,1.066):box(x+s*.731,y,53.345,.061,.052,1.159,steel)
                box(x+s*.731,-35.56,53.873,.078,5.747,.064,white)
    for x in (a,b):
        box(x,-35.682,52.423,.142,8.506,9.883,ash)
        for (v,z),(r,h) in zip(path,path[1:]):
            ribbon((x,v,57.21),(x,r,57.21),(x,r,h),(x,v,z),panel)

def curved_roofs():
    group('13  /  Zinc · stepped street eaves')
    for i,j,t in ((66,65,60.812),(61,60,56.483),(68,67,60.46),(64,62,60.451),(59,58,56.426)):
        with edge(i,j) as w:flat(.006,w-.006,51.549,t,.001,3.616,ash if i in (61,66) else panel)
    zinc(-35.16,-15.977,[(-17.127,60.852),(-18.203,60.964),(-19.32,61.286),(-20.27,61.712),(-21.49,62.219),
        (-22.58,62.625),(-23.65,62.983),(-24.84,63.229),(-25.19,63.321)],51.735,1.983,.217)
    zinc(-65.026,-40.576,[(-17.651,56.592),(-18.539,56.746),(-19.415,56.919),(-20.523,57.287),(-21.681,57.831),
        (-22.783,58.273),(-23.977,58.756),(-24.825,59.027),(-25.684,59.237)],51.669,1.958,.21)
    for a,b,y,t,v,u in ((-15.943,-10.926,-19.429,60.754,-25.212,61.396),(-40.57,-35.154,-19.821,60.511,-25.073,61.209),
                      (-69.876,-65.011,-20.143,56.558,-25.787,56.841)):
        zinc(a,b,[(y,t),((v+y)*.5,t+.149),(v,u)],51.647,.283,.008,panel)
    group('14  /  Zinc · high curved range')
    zinc(-40.276,-10.477,[(-24.914,65.121),(-25.637,65.087),(-26.765,64.879),
        (-27.946,64.456),(-29.29,63.981),(-30.085,63.525),(-31.023,62.91),(-31.953,62.161)],51.398,.104,.081,panel)
    # Front face of the raised seam. Cap over the glazed atrium.
    for u in np.arange(-40.198,-10.596,.588):
        box(u,-24.971,63.626,.026,.091,2.728,silver)
    box(-25.499,-31.741,61.539,29.648,.481,.347,lead)
    group('15  /  Projecting gable and west wall')
    with frame(0,0,0,-pi/2):
        zinc(17.512,25.681,[(-3.07,65.538),(-4.547,66.041),(-6.079,66.441),(-7.856,66.818),(-9.581,67.022),(-11.028,67.081)],51.721,.387,.512,panel)
        zinc(18.926,39.621,[(2.746,62.276),(1.863,62.792),(.346,63.619),(-1.332,64.491),(-2.813,65.075),(-4.393,65.477)],51.641,.332,.353,panel)
        zinc(20.466,29.439,[(4.958,60.597),(4.029,60.873),(3.082,61.331),(2.108,61.971),(1.712,62.379)],51.66,.746,.262)
        zinc(25.705,39.636,[(-3.515,64.892),(-5.248,64.972),(-6.621,64.815),(-7.942,64.43),(-9.386,63.782),(-11.156,62.966)],51.731,.122,.208,panel)
    # Wall returns follow the 1:90 skew in the OSM line. Keep metal infill
    # behind the raised cap of the split-stone gable.
    for i,j,z in [(70,69,60.229),(72,71,60.284),(75,74,60.288),(77,76,60.012),(71,70,60.193),(69,68,61.093),
                  (74,73,60.299),(73,72,60.3),(76,75,60.012),(78,77,59.939),(79,78,59.96)]:
        with edge(i,j) as w:flat(-.001,w+.001,51.62,z,-.026,.642,ash)
    with edge(70,69) as w:flat(.025,w-.255,60.263,65.075,.009,.414,panel)
    with edge(72,71) as w:flat(.026,w+.012,60.229,62.289,.083,.212,panel)
    group('16  /  Sloping sheets over Park Row')
    # The sheet over the retained frontage continues along a series of
    # diminishing chords rather than a pitched prism or a flat roof.
    skin_loft([(-106.244,-25.878,-33.389,56.407,59.316),(-100.026,-24.136,-31.924,56.448,59.239),
      (-94.061,-22.711,-30.328,56.466,59.262),(-88.907,-21.771,-28.861,56.453,59.233),
      (-83.454,-20.734,-27.225,56.501,59.277),(-78.433,-20.013,-26.567,56.436,59.181),
      (-73.487,-19.614,-25.641,56.524,59.255),(-69.543,-19.515,-25.39,56.552,59.267)])
    group('17  /  Eastern ridge and rear falls')
    zinc(-83.484,-40.299,[(-25.32,60.619),(-26.202,60.722),(-27.6,61.141),(-28.997,61.716),
       (-30.109,62.287),(-31.217,62.846)],51.714,.191,.081,panel)
    for x in np.arange(-82.315,-40.72,.551):box(x,-25.305,59.112,.025,.064,2.904,steel)
    # No infill across the re-entrant service court in plan.
    d=[(-31.137,61.442),(-31.954,60.604),(-33.096,59.73),(-34.215,59.043),(-35.639,58.371),
       (-36.933,57.839),(-38.279,57.48),(-39.828,57.237)]
    zinc(-58.373,-41.924,d,51.441,0,.039)
    zinc(-82.306,-76.403,d[:-1]+[(-39.451,57.333)],51.766,0,.08)
    # A tapered final bay closes the changing angle of Woodland Road.
    def stop(y):return min(-82.334,-83.533-.17*(y+31.204))
    for (y,z),(v,h) in zip(d,d[1:]):
        x=stop(y);u=stop(v)
        ribbon((x,y,z),(u,v,h),(-82.255,v,h),(-82.255,y,z),silver)
        ribbon((x,y,56.485),(u,v,56.485),(u,v,h),(x,y,z),ash)
        beam((x,y,z),(u,v,h),.066,steel,6)
    prism([(-83.479,-26.53),(-83.532,-31.137),P[91],P[90],(-82.14,-39.467),(-82.152,-26.552)],51.84,56.526,ash)
    zinc(-76.463,-69.015,d+[(-40.979,57.196),(-41.581,57.087)],51.733,0,.054)
    zinc(-69.006,-63.545,d[:5]+[(-35.866,58.252)],51.697,.0,.043)
    for x in np.linspace(-69.178,-58.167,9):
        for (v,z),(r,h) in zip(d[1:],d[2:]):
            beam((x,v,z-.103),(x,r,h-.103),.084,steel,6)
        beam((x,-35.647,58.131),(x,-39.543,57.107),.031,white,6)
        beam((x,-35.665,57.114),(x,-39.539,57.109),.039,white,6)
    for z,y in ((57.127,-39.568),(57.023,-35.711)):box(-63.635,y,z,11.362,.154,.167,white)

def woodland():
    group('10  /  Woodland · red retaining wall and service windows')
    with edge(0,97) as w:
        flat(.0,w,43.687,47.275,-.079,.352,redrock)
        flat(.0,w,47.28,52.491,-.062,.289,washed)
        flat(.0,w,47.211,47.348,-.219,.368,plinth)
        flat(-.079,w+.079,52.412,52.573,-.156,.477,lead)
        x=2.667
        sash(x,45.406,1.022,5.581,1,12,y=-.089,trim=.063)
        for u in (6.774,9.083,11.063):sash(u,45.988,1.061,.977,2,1,y=-.117,trim=.128)
        sash(10.869,48.696,1.688,1.958,2,4,y=-.076,trim=.067)
        pipe(.747,-.166,footing.here(.747,-.166)-.051,52.501)
        box(.132,-.238,48.394,.307,.556,8.633,fine)
    with edge(96,94) as w:
        flat(-.094,w+.014,44.207,47.409,-.115,.326,redrock)
        flat(-.142,w+.017,47.354,52.513,-.048,.322,ash)
        flat(.0,w,47.319,47.467,-.184,.427,scar)
        for u in (1.313,3.587):sash(u,46.361,.952,.791,2,1,y=-.157)
        for u in (1.638,5.017):sash(u,48.912,1.688,2.161,2,4,y=-.109)
        sash(w*.477,53.67,3.156,1.935,3,4,y=-.073,trim=.041)
        rack(w*.483,5.384,52.341,1.735,-.591,5,4)
        flat(-.049,w+.052,52.424,52.553,-.114,.261,lead)
    group('11  /  Woodland · lower east wing')
    # Low east return follows the southwest edge of the delivery court.
    base=[P[94],P[93],P[92],P[91],[-82.912,-26.886],[-88.907,-28.65]]
    prism(base,51.511,57.57,ash)
    prism(base,57.549,57.706,lead)
    for i,j,n,t in [(94,93,1,57.604),(93,91,3,57.579),(91,90,2,58.762),(90,89,2,57.28),(89,88,1,57.063),(88,87,2,57.004)]:
        with edge(i,j) as w:
            b=47.533 if i in (94,93) else 48.911
            flat(-.038,w+.043,44.084,b,-.107,.46,redrock)
            flat(-.069,w+.033,b-.033,t-.11,-.062,.363,washed)
            flat(-.008,w+.061,b-.082,b+.102,-.206,.363,plinth)
            flat(-.057,w+.067,t-.123,t+.048,-.185,.452,lead)
            for k in range(n):
                x=(k+.5)*w/n
                if i!=88:sash(x,48.982,1.525,2.015,2,y=-.106,trim=.062)
                sash(x,53.204,2.527 if i==93 else 1.961,2.089,3 if i==93 else 2,y=-.115,trim=.063)
                if i==88:
                    flat(-.021,w+.019,47.341,52.537,-.211,.523,redrock)
                    flat(-.066,w+.033,52.517,52.624,-.343,.638,plinth)
                    rack(w/2,w-.101,52.627,1.0,-.531,6,4)
                    pipe(.411,-.355,47.335,52.544)
            if i in (91,93):pipe(w-.232,-.237,footing.here(w-.232,-.237)-.035,t-.073)
    # Facades behind the white canopy. No permanent construction equipment.
    for i,j,n in ((87,86,1),(86,85,2),(85,84,1),(84,83,1),(83,81,2)):
        with edge(i,j) as w:
            flat(.014,w+.032,47.079,58.025,-.046,.297,ash)
            for k in range(n):
                u=w*(k+.5)/n
                sash(u,49.002,1.347,1.775,2,3,y=-.072,trim=.069)
                sash(u,53.486,1.449,1.846,2,3,y=-.072,trim=.064)
            if i in (87,83):
                pipe(w-.175,-.221,48.024,57.061)
                grille(1.212,48.283,1.867,2.761,-.122)
    for x in (-68.742,-63.754,-58.794):
        z=footing.here(x,-39.264)
        cyl(x,-39.264,(z+57.115)/2,.128,57.115-z,white,10)
        for u in (-1.147,1.147):
            beam((x,-39.264,55.724),(x+u,-39.264,57.142),.058,white)
    for x0,x1 in ((-69.007,-66.804),(-62.269,-58.391)):
        for x in np.linspace(x0,x1,max(2,round((x1-x0)/.127))):
            b=footing.here(x,-38.315)
            box(x,-38.315,b+1.216,.022,.059,2.436,white)
        for z in (48.384,49.207,50.745):box((x0+x1)/2,-38.315,z,x1-x0,.085,.082,white)
    # Old flat corner beyond the end of the rolled sheet.
    for j,(x,y) in enumerate([(-108.026,-30.402),(-110.628,-29.403),(-113.691,-28.717)]):
        with frame(x,y,52.438,-.263):
            box(0,0,.148,1.624,1.302,.213,lead)
            box(0,0,.468,1.457,1.122,.578,steel)
            cyl(0,0,.778,.397,.076,iron,14)
            for u in np.arange(-.326,.359,.08):box(u,0,.828,.023,2*sqrt(.152-u*u),.025,steel)
def base_volume():
    group('00  /  Building below parapet')
    # The rounded east entrance and atrium are modelled independently.
    shape=P[:9]+P[13:80]+[[-11.123,-39.764],[-11.124,-31.416],[-41.957,-31.416],[-41.957,-39.677]]+P[80:]
    prism(shape,40.06,51.846,ash)
    prism(shape,51.817,51.926,lead)
    # West half of the flat roof sits above the Edwardian portico.
    east=P[:9]+P[13:23]+[[-105.597,-23.301],[-105.642,-33.177]]+P[97:]
    prism(east,51.918,52.329,plinth)
    prism(east,52.309,52.477,lead)
def build():
    R.seed(ID);paints()
    with frame(*geo.origin,0,geo.angle):
        base_volume()
        modern_front()
        cinema()
        woodland()
        curved_roofs()
        atrium()
