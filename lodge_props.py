"""University Walk west entrance: the old slatted lamp, map, cycle
stands, planted-side signs and the low white lodge notice. The miniature
plan is made from the local survey, with no downloaded map tiles.
"""
from math import sin,cos,pi,tau,ceil,hypot,atan2
from random import Random
from lodge_axis import *
from north_fabric import *
from north_street import floor_z,road
from north_course import route
from walk_axis import HALL
from walk_objects import stand,streetlamp
from tyndall_ground import KERB
import streetlife

silver=m('Lodge / stainless straps','8D8B85','zinc')
peel=m('Lodge / lamp enamel','4D5653','iron')
pale=m('Lodge / old reflectors','DDDAD0','paint')
dirt=m('Lodge / bollard foot','38342E','iron')
oxide=m('Lodge / oxidised foot','6A402E','iron')
blue=m('Lodge / notice','293750','paint')
ink=m('Lodge / charcoal','202629','paint')
white=m('Lodge / light face','F3F1E9','paint')
ruddy=m('Lodge / warning','A52B25','paint')
pine=m('Lodge / estate','176148','paint')
teal=m('Lodge / map rail','13835B','paint')
green=m('Lodge / green areas','88985C','paint')
dull=m('Lodge / envelope','BBB7A7','paint')
yellow=m('Lodge / warm','D6B569','paint')
turq=m('Lodge / campus block','728A88','paint')
violet=m('Lodge / campus violet','705875','paint')
arrow=m('Lodge / one-way','164B88','paint')

def roundel(n,dia,colour):
    with frame(0.,0.,0.,0.,0.,pi*.5):
        for z,h,r,col in ((0.,.047,.5,peel),(.024,.026,.481,ruddy),(.041,.009,.383,white)):
            cyl(0,0,z,r*dia,h,col,42)
    label(n,0,-.048,0.,dia*.588,colour,0,dia*.649,'Sans')

def notice(w,r):
    box(0.,0.,0.,w,.038,w*1.571,silver)
    bar(0.,-.019,0.,w*.978,.009,w*1.54,pale)
    bar(0.,-.031,.609*w,w*.961,.014,.293*w,blue)
    label('University of Bristol',0.,-.042,.613*w,.068*w,white,0,.91*w,'Sans')
    for j in range(12):
        bar(0.,-.031,w*(.363-.085*j),w*r.uniform(.443,.881),.008,.014*w,peel if j!=6 else ruddy)
    for x in (-.29,.29):box(x*w,-.03,-w*.653,.177*w,.012,.059*w,blue)

def lodge():
    setgroup(KERB,'Royal Fort / white lodge panel, inner warning and posts')
    t=route('Fort Lodge')
    p=GATE.point(11.597,4.984)
    a=GATE.a-.232
    with frame(*p,floor_z(*p),a):
        for x in (-.888,.888):
            box(x,0,.381,.066,.081,1.364,pine)
            box(x,-.039,.085,.078,.019,.157,peel)
        box(0,0,.821,1.866,.092,.668,pine)
        bar(0,-.054,.826,1.817,.018,.617,white)
        box(0,-.069,.633,1.814,.012,.049,pine)
        box(0,-.069,1.009,1.814,.012,.131,pine)
        label('University of Bristol',-.24,-.079,1.009,.109,white,0,1.107,'Roman')
        label('Royal Fort Lodge',0,-.075,.81,.196,ink,0,1.677,'Sans')
        for u in (-.87,.871):
            for v in (.579,1.104):sphere(u,-.068,v,.011,.009,.011,silver,6,4)
    for j,(s,side) in enumerate([(81.159,-1),(82.854,-1),(84.63,-1),
                                 (81.208,1),(83.227,1),(85.768,1)]):
        d=side*(2.247 if side>0 else west(s)+.393)
        x,y,z=t.here(s,d)
        with frame(x,y,z,t.yaw(s),.009*cos(j*4.761),.018*sin(j)):
            cyl(0,0,.346,.069,.913,ink,14)
            cyl(0,0,.735,.071,.102,pale,14)
            cyl(0,0,.81,.071,.04,peel,14,.053)
            cyl(0,0,.158,.071,.067,dirt,12)
            cyl(0,0,.022,.087,.041,oxide if j%3 else ink,10)
            sphere(0,0,.829,.058,.058,.017,ink)
    p=GATE.point(10.329,-6.626)
    with frame(*p,floor_z(*p),GATE.a-1.806):
        box(0.,0.,.407,.046,.067,1.071,peel)
        box(0.,-.045,.864,.376,.046,.427,pale)
        box(0.,-.074,1.019,.372,.019,.116,ruddy)
        label('CAUTION',0,-.086,1.019,.073,white,0,.32,'Sans')
        box(.031,-.079,.887,.103,.019,.051,ink)
        face([(-.127,-.087,.889),(-.016,-.087,.96),(-.016,-.087,.828)],ink)
        label('Vehicles',0,-.083,.743,.052,ink,0,.311,'Sans')
    # Cast iron alarm box and vertical cable on the back section.
    f=Edge(OUTLINE[1],OUTLINE[2])
    x,y=f.point(f.w-3.662,.102)
    with frame(x,y,0,f.a):
        box(0,0,75.239,.133,.086,.204,silver)
        bar(0,-.053,75.243,.101,.013,.144,ruddy)
        for u in (-.023,.016):beam((u,.009,74.479),(u,.009,75.182),.012,peel,6)
        box(0.,.008,74.671,.089,.057,.029,oxide)
    # Aerial over the service wing. All points attach to the same mast.
    x,y=GATE.point(24.179,-2.896)
    with frame(x,y,77.044,FRONT.a):
        beam((0,0,-.146),(0,0,2.039),.019,peel,8)
        for j in range(2):
            with frame(0,0,1.952-.627*j,.593*j):
                beam((-.291,0,0),(.975,0,0),.012,silver,6)
                for i in range(10):
                    u=-.218+i*.127
                    beam((u,-.214,.026),(u,.214,.026),.0068,peel,5)
        beam((0,0,.183),(.619,.353,.008),.013,peel,6)
        box(0.,0.,.041,.184,.231,.078,dirt)

def signpost(e):
    setgroup(KERB,'University Walk / campus plan, blades and raised lettering')
    x,y=e.point(13.721,1.917)
    z=floor_z(x,y)
    with frame(x,y,z,e.a-.112):
        w=.913
        for u in [-.451,.451]:
            box(u,0,1.101,.077,.122,2.641,peel)
            box(u,0,.093,.102,.143,.206,dirt)
        box(0.,0.,1.209,w,.089,2.252,teal)
        for j in (0,1):
            with frame(0.,0.,0.,pi*j):
                bar(0,-.051,1.318,.825,.023,1.977,pale)
                bar(0,-.068,2.069,.81,.017,.433,pine)
                label('University Walk',-.029,-.083,2.044,.096,white,0,.723,'Sans')
                bar(.0,-.069,1.359,.79,.011,.902,dull)
                # Printed map. Use the same OSM footprints and centre lines
                # as the buildings, with one scale on both axes. Trim paths
                # to the panel, and put the nearby destinations on the key.
                from north_domain import inventory
                def uv(a,b,k):return ((a+327.)*.00407,-k,1.362+(b-394.)*.00407)
                def inside(p):
                    return -420.3<p[0]<-233.7 and 285.<p[1]<500.
                park=[*BOUNDARY,(-247.,292.3),(-235.2,469.),(-282.1,489.),(-319.,469.)]
                face([uv(*p,.078)for p in park],green)
                dye=[turq,violet,blue,peel]
                for plot in inventory()['plots']:
                    if not inside(plot['ctr']):continue
                    for part in plot['parts']:
                        pts=[a[:2] for a in part['walls']]
                        if len(pts)<3 or not all(map(inside,pts)):continue
                        face([uv(*p,.083) for p in pts],dye[plot['i']%4])
                for title in ('Walk','Fort Lodge','Woodland North','Tyndall','Woodland Road'):
                    c=route(title)
                    link=None
                    for ix in range(0,int(c.size)+2,2):
                        p=c.world((min(ix,c.size),0.))[:2]
                        if not inside(p):
                            link=None;continue
                        b=uv(*p,.089)
                        if link and hypot(link[0]-b[0],link[2]-b[2])>.0001:
                            beam(link,b,.007 if title!='Fort Lodge' else .0045,white,5)
                        link=b
                X,Y,Z=uv(x,y,.115)
                box(X,Y,Z,.019,.009,.019,ruddy)
                label('You are here',X+.096,Y-.01,Z+.009,.022,ink,0,.16,'Sans')
                label('N',.332,-.111,1.713,.024,ink,0,.042,'Sans')
                face([(.319,-.111,1.741),(.342,-.111,1.741),(.332,-.111,1.779)],ink)
                for ix,(a,b) in enumerate([('Royal Fort Lodge','Woodland Road'),('Fry Building','University Walk'),
                        ('Principal’s House','Tyndall Avenue'),('Student Centre','Royal Fort Gardens')]):
                    for side,name in enumerate([a,b]):
                        t=-.211+.404*side
                        box(t-.146,-.085,.817-ix*.106,.023,.009,.024,dye[ix] if not side else pine)
                        label(name,t+.039,-.099,.817-ix*.106,.031,ink,0,.272,'Sans')
                        box(t,-.081,.769-ix*.106,.367,.009,.004,peel)
        cyl(0.,0.,2.547,.068,.667,silver,10)
        cyl(0.,0.,2.89,.076,.041,peel,10)
        for j,(a,name) in enumerate(((.121,'University Walk'),(pi+.031,'Tyndall Avenue'),(-1.441,'Woodland Road'),(1.223,'Royal Fort'))):
            h=2.541+(j//2)*.192
            with frame(0.,0.,h,a):
                box(.561,0.,0.,1.039,.057,.163,white)
                box(1.018,0.,0.,.119,.068,.168,pine)
                for yaw in (0.,pi):
                    with frame(.504,0.,0.,yaw):
                        label(name,0.,-.037,0.,.084,peel,0,.789,'Sans')
                for sign in (-1.,1.):
                    beam((.998,.038*sign,.039),(1.036,.038*sign,0.),.009,white,6)
                    beam((1.036,.038*sign,0.),(.998,.038*sign,-.039),.009,white,6)
def street(r):
    setgroup(KERB,'University Walk / gateway and cycle row')
    e=Edge(BOUNDARY[12],BOUNDARY[13])
    streetlife._init()
    for j,col in enumerate([None,None,None,3,6]):
        p=e.point(8.163+1.021*j,1.626+.039*cos(j))
        stand(*HALL.local(*p),e.a-pi*.5-HALL.a+r.uniform(-.034,.053),col)
    signpost(e)
    setgroup(KERB,'University Walk / original lantern, notices and posts')
    x,y=e.point(7.361,.679)
    with frame(x,y,floor_z(x,y),e.a):
        streetlamp()
        with frame(0.,-.097,2.539):roundel('20',.467,ink)
    c=route('Walk')
    for j,s in enumerate((29.359,58.842,89.536,118.879)):
        x,y,z=c.here(s,lane(s,-1)-.398)
        with frame(x,y,z,c.yaw(s)+pi*.18):
            if j==0:
                cyl(0.,0.,2.147,.054,4.645,peel,12)
                cyl(0.,0.,.632,.084,1.572,silver,12,.062)
                for h,w in ((.14,.127),(1.254,.077),(3.96,.091),(4.17,.093)):
                    cyl(0.,0.,h,w,.068,dirt,10)
                for i in range(4):
                    with frame(0,0,4.371,i*pi*.5):
                        beam((.043,.043,-.233),(.176,.176,.241),.013,peel,6)
                box(0,0,4.495,.247,.247,.184,dull)
                cyl(0.,0.,4.704,.388,.211,peel,6,.079)
                cyl(0.,0.,4.846,.078,.123,dirt,9,.042)
                box(0,-.063,1.111,.111,.013,.148,ruddy)
                with frame(0.,-.106,2.761):notice(.635,r)
            else:streetlamp()
    for s in [42.74,67.17,86.74,112.61]:
        d0=profile(s,BANK)
        p=c.world((s,-d0+.303))
        with frame(p[0],p[1],floor_z(*p[:2])+1.694,c.yaw(s)):notice(.463,r)
    for s in (14.805,53.829):
        x,y,z=c.here(s,lane(s,1)+.427)
        with frame(x,y,z,c.yaw(s)-pi/2+.121):
            cyl(0,0,1.393,.044,3.027,silver,9)
            if s>20:
                with frame(0,-.079,2.754):roundel('10',.528,ink)
                box(0,-.087,2.309,.288,.047,.317,arrow)
                box(0,-.121,2.266,.044,.013,.124,pale)
                face([(-.069,-.127,2.317),(0,-.127,2.403),(.069,-.127,2.317)],white)
            else:
                with frame(0.,-.094,2.399):notice(.512,r)
def build():
    lodge()
    street(Random(132415))
    import lodge_weather
    lodge_weather.build()
