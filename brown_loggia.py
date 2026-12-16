"""Seven glazed and open bays on Queen's Road.
The entrance is behind three full-depth open arches. Door transoms,
recessed returns and the opened leaves of the low gates can also be seen
from underneath, including while looking back out to the pavement.
"""
from brown_lane import *
hanging=colours('Library / charcoal linen','292A2D 383635 353639 303336 36363C','fabric')
ironwork=m('Library / rolled rail','272926','iron.forged')
wallpaint=m('Library / enclosed ceiling','D5CDB9','render')
soffit=m('Library / old polish','977F64','stone.soiled')
greymat=m('Library / edge runner','383933','rubber')
shadepot=m('Library / street pot','282C2D','paint')
decoration=m('Library / lantern glass','FED197','opal')
tablet=m('Library / sign cream','E6D7B1','paint')
BACK=3.224
HALF=1.5*FP
INNER=1.343

def grille_panel(x,y,z,w,h,r,tilt=0.,fixed=True):
    with frame(x,y,z,tilt):
        for a in (0.,.211,h-.203,h):box(0,0,a,w,.032,.031,ironwork)
        n=int(w/.198) if fixed else 15
        for i in range(n+1):
            u=(i/n-.5)*w
            box(u,0,h*.5,.021,.029,h+.023,ironwork)
            if i==n:continue
            if i%2:box(u,.0,h*.475,.03,.033,.042,r.choice([ironwork,slateiron]))
            xx=u+w*.5/n
            for t in (.104,h-.105):
                ring(xx,-.018,t,.075,.089,.035,[ironwork],r,12)
                if fixed:
                    for k in range(4):
                        u1=xx+.04*sin(k*pi*.5);v=t+.04*cos(k*pi*.5)
                        ring(u1,-.022,v,.027,.039,.041,[ironwork],r,8)
                    sphere(xx,-.021,t,.027,.021,.027,ironwork,7,4)
        for u in (-w*.5,w*.5):
            box(u,0,h*.5,.042,.043,h+.057,ironwork)
            sphere(u,0,h+.035,.039,.041,.045,slateiron,8,5)
def wind_flag(x,sign,r):
    top=61.382
    origin= -.184
    end= -1.976
    for t in (top,57.297):
        box(x,-.107,t,.151,.177,.194,bluegrey)
        beam((x,.021,t),(x,end-.093,t),.028,ironwork,9)
        sphere(x,end-.124,t,.047,.047,.049,brass0,7,5)
        beam((x-.469*sign,-.069,t-.578),(x,end-.032,t),.009,slateiron,6)
        box(x-.469*sign,-.118,t-.577,.193,.128,.111,ironwork)
    v=[];f=[]
    for j in range(25):
        b=j/24.
        for i in range(13):
            a=i/12.
            u=x+sign*(.051*sin(a*7.-4.3*b)-.035*sin(9*b)+.079*a)*sin(b*pi)
            t=top-.019-b*4.043-.027*sin(a*pi)
            v.append((u,origin+a*(end-origin),t))
            if i and j:
                k=len(v)-1
                f.append((k-14,k-13,k,k-1))
    mesh(v,f,hanging[2])
    # Lower register of the flags is tensioned along the bottom tie.
    for sg in (-1.,1.):
        a=sg*pi/2
        label('BROWNS',x+.087*sg+.014*sign,-1.16,58.033,.249,gold0,a,1.367,'Roman')
        label('ESTABLISHED   1973',x+.084*sg+.014*sign,-1.16,57.763,.073,brass0,a,1.231,'Sans')
        for z in (57.879,58.188):beam((x+.079*sg,-1.939,z),(x+.079*sg,-.343,z),.006,brass0,5)
def rear_light(x,r,i):
    y=BACK
    s=1.389
    box(x,y+.529,(POD+BAND)*.5,FP,1.04,BAND-POD,soffit)
    ashface(x-FP*.5,x+FP*.5,y-.039,POD,57.864,r,.337,buff,[(x-.925,.279,.33)])
    arch(x,y-.266,55.811,s,1.742,0,.109,.314,buff,r,12)
    arch(x,y-.287,55.811,s,1.742,.108,.176,.322,dol,r,12)
    tracery(x,y-.311,55.811,s,1.742,.13,r,r.choice(cast),.025)
    circlelight(x,y-.121,56.251,.726,r)
    w=1.878
    for sg in (-1,1):
        u=x+sg*(w*.5+.118)
        box(u,y-.149,POD+1.537,.297,.35,3.077,r.choice(dol))
        box(u-sg*.119,y-.192,POD+1.445,.094,.369,2.89,r.choice(buff))
    box(x,y-.145,55.24,2.441,.379,.262,r.choice(buff))
    box(x,y-.223,55.079,2.051,.277,.068,r.choice(dol))
    oak_doors(x,y-.153,POD+.014,w,2.304,r,True)
    for sg in (-1,1):
        box(x+.445*sg,y-.176,POD+2.701,.879,.071,.51,oldglass[3])
    for u in (x-.898,x,x+.898):box(u,y-.226,POD+2.709,.047,.077,.534,r.choice(oak))
    bar(x,y-.199,POD+2.963,1.933,.168,.081,oak[1])
    box(x,y-.298,POD+.019,2.147,.437,.052,r.choice(tread))
    if i==0:
        box(x,y-1.047,POD+.009,1.936,1.064,.018,greymat)
        entry(x,y)
    else:
        # The east end meets a deep stone reveal at x = 17.3985.
        trim=.228 if i==2 else .0
        grille_panel(x-.5*trim,y-.641,POD+.046,3.08-trim,.968,r,0.,False)
        # Dead leaves behind the rail. Short return straps tie the rail
        # to the masonry at both ends, with two sockets in the slab.
        for side in (-1.,1.):
            a=x+side*1.461-(trim if side>0 else .0)
            box(a,y-.641,POD+.075,.052,.06,.189,ironwork)
            box(a,y-.641,POD+.009,.122,.118,.024,slateiron)
            for v in (.269,.999):
                box(a,y-.471,POD+v,.038,.391,.041,ironwork)
                box(a,y-.479,POD+v,.066,.027,.068,slateiron)

def entry(x,y):
    # Small fitted pieces, inferred. Neither a floating decal nor a
    # directional sign is needed for the only usable pair of doors.
    mat=m('Library / runner inlay','AF996B','fabric')
    rubbed=m('Library / dark brass','887459','metal')
    studs=m('Library / warm fixings','AB915F','metal')
    hem=m('Library / binding','5E5A4D','fabric')
    with frame(x,y-1.047,POD):
        for d in range(46):
            a=-.45+.02*d
            for sg in (-1.,1.):
                width=.941 if abs(a)>.145 else .357
                box(sg*(.941-width*.5),a,.0183,width,.013,.0031,pepper)
        for sg in (-1.,1.):
            box(sg*.886,0,.019,.015,.823,.003,hem)
            box(0,sg*.411,.019,1.765,.015,.003,hem)
        with frame(0.,0.,.01873,roll=-pi*.5):
            label('B R O W N S',0,0.,0.,.191,mat,0,1.071,'Roman')
    # Offset the hardware towards the visitor. The hinge leaves share
    # fasteners with the upright and do not swing into the low gate.
    with frame(x,y-.153,POD+.014):
        for sg in (-1.,1.):
            a=sg*.4695
            u=a-sg*.316*.939
            box(a,-.079,.147,.799,.009,.187,rubbed)
            for j in range(6):
                for h in (.069,.225):
                    p=a+(j-2.5)*.15
                    sphere(p,-.084,h,.0045,.002,.0045,studs,7,4)
            for t in (.32,1.103,1.998):
                box(sg*.849,-.085,t,.103,.019,.121,rubbed)
                cyl(sg*.874,-.123,t,.013,.137,studs,9)
                for d in (-.042,.042):
                    sphere(sg*.816,-.096,t+d,.004,.003,.004,studs,7,4)
            box(u,-.108,1.095,.059,.015,.407,rubbed)
            for h in (.941,1.251):
                beam((u,-.109,h),(u,-.13,h),.027,studs,12)
            for h in (.911,1.279):
                sphere(u,-.116,h,.004,.003,.004,studs,7,4)
            beam((sg*.051,-.067,1.082),(sg*.051,-.09,1.082),.027,rubbed,14)
            box(sg*.051,-.091,1.08,.006,.002,.016,pepper)
            # A pair of small push plates on the outer glazing rails.
            box(sg*.052,-.075,1.421,.068,.015,.173,studs)
            with frame(sg*.052,-.085,1.421,pitch=-pi*.5):
                label('PULL',0,0,0,.042,pepper,0,.151,'Narrow')


def portico(r):
    batch('08 · Portico and doors')
    # Central elevated floor and soffit. Interior solid begins behind the
    # far doors, so the arcade has no impostor wall crossing its centre.
    a,b=CP-HALF,CP+HALF
    box(CP,(BACK-.786)*.5,50.936,2*HALF,BACK+.786,2.19,mosaic)
    box(CP,(BACK+.72)*.5,58.156,2*HALF,BACK-.494,.788,wallpaint)
    for t in (a,b):
        sg=1 if t==a else -1
        box(t-.103*sg,1.994,(POD+BAND)*.5,.428,2.899,BAND-POD,soffit)
        with frame(t+.141*sg,.657 if sg==1 else BACK,0,pi*.5*sg):
            # Local x runs from the front to the back on the left.
            box(1.223,.0,POD+1.723,2.474,.181,3.53,wallpaint)
            for j in range(4):
                u=.398+j*.529
                box(u,-.136,POD+1.555,.528,.044,2.623,oldglass[3])
                box(u,-.171,POD+1.555,.034,.032,2.675,bluegrey)
            box(1.184,-.178,POD+2.973,2.25,.168,.104,slateiron)
            box(1.186,-.178,POD+.118,2.288,.237,.19,r.choice(dol))
            box(1.186,-.169,POD+.014,2.28,.193,.037,mosaic)
    for j,x in enumerate(FRONT[2:5]):
        rear_light(x,r,j)
        # Two modest linear light fittings above the visitors, no billboard.
        box(x,1.073,57.723,.339,.377,.121,ironwork)
        box(x,1.073,57.649,.226,.283,.034,decoration)
        for k in (-1,1):
            box(x,1.091+k*.211,57.689,.308,.037,.129,slateiron)
        shoplight(x,1.088,57.579,.327,5.78,(1.,.772,.546),.218)
    for j in range(4):
        x=a+j*FP
        box(x,BACK-.173,53.962,.623,.341,3.74,r.choice(dol))
        box(x,BACK-.282,POD+.427,.656,.331,.878,r.choice(dol))
        for h in (.785,.871,.939,3.102):
            box(x,BACK-.257,POD+h,.707,.405,.062,r.choice(cast))
        capital(x,BACK-.104,CAP,r,.868)
        box(x,1.932,57.731,.18,2.48,.218,wallpaint)
        if j in (0,1):
            s=1 if j==0 else -1
            grille_panel(x+s*.482,.867,POD+.066,1.49,1.273,r,pi/2)
        if j:
            bar(x,BACK-.519,53.833,.377,.082,.471,brass0)
            label('BROWNS',x,BACK-.574,53.891,.067,pepper,0,.331,'Roman')
            for k in range(4):box(x,BACK-.568,53.828-k*.033,.271,.015,.009,slateiron)
    for j in range(8):
        lo=-.786+j*.491
        u=a
        while u<b-.004:
            d=r.uniform(.372,.951)
            if u+d+.135>b:d=b-u
            box(u+d*.5,lo+.2455,POD-.031,d-.004,.488,.061,r.choice(tread))
            u+=d
    # An outline frame below the soffit, held off the capitals. Separate
    # gold letters and backing create a legible sign from either side.
    batch('09 · Letters and flags')
    for x in (CP-.856,CP+.856):
        for t in (.167,1.666):
            beam((x,-.224,55.827),(x,t,56.498 if t<.8 else 55.99),.014,ironwork,6)
        box(x,.813,55.838,.029,2.168,.037,ironwork)
    for h in (55.604,55.839,56.018):box(CP,-.197,h,FP-.43,.042,.027,ironwork)
    for x in (CP-HALF+FP,CP-HALF+2*FP):
        box(x,-.173,55.844,.473,.137,.057,ironwork)
        box(x,.951,55.75,.038,2.283,.043,ironwork)
    # Use individual letters so that their thickness and mounting bars
    # cast shadows across the stone, even from a grazing viewpoint.
    for i,k in enumerate('BROWNS'):
        x=CP+(i-2.5)*.436
        for j,plate in enumerate((slateiron,brass0,gold0)):
            label(k,x,-.239-j*.016,55.664,.574,plate,0,.453,'Roman',.002)
        box(x,-.208,55.671,.026,.064,.21,ironwork)
    for sg in (-1,1):wind_flag(CP+sg*FP*2.482,sg,r)

def build():
    r=random.Random(519563)
    upper(r,False)
    arcade(r,False)
    batch('10 · Front metal windows and terrace walls')
    for i,x in enumerate(FRONT):
        if 2<=i<=4:continue
        l=x-FP*.5;h=x+FP*.5
        box(x,.737,(49.53+FLOOR)*.5,FP,1.563,FLOOR-49.53,mosaic)
        box(x+(.366 if i==0 else 0.),1.628,(FLOOR+BAND)*.5,FP-(.732 if i==0 else 0.),1.983,BAND-FLOOR,mortar)
        ashface(l,h,-.131,50.424,FLOOR-.176,r,.272,dol,[(l,.344,.307),(h,.369,.368)])
        ashface(l,h,-.168,FLOOR-.336,FLOOR,r,.331,faint)
        for k in range(4):
            u=l+FP*(k+.5)*.25
            box(u,.136,FLOOR-.058,FP*.25-.004,.692,.127,r.choice(tread))
        pane(x,.341,FLOOR,CAP,FR,RISE,6,4,r,True,False,frontglass)
        for u in (l,h):
            if i==0 and u==l:
                box(u+.14,.531,(CAP+FLOOR)*.5,.565,.421,CAP-FLOOR,r.choice(faint))
            else:
                box(u,.531,(CAP+FLOOR)*.5,.845,.421,CAP-FLOOR,r.choice(faint))
        for s in (-1,1):
            box(x+.775*s,.28,FLOOR+1.154,.052,.103,2.305,bluegrey)
            box(x+1.311*s,.258,FLOOR+1.154,.056,.173,2.305,bluegrey)
    portico(r)
