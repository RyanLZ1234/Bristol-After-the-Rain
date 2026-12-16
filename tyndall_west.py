"""Senate House and the Indoor Sports Centre, Tyndall-facing ranges."""
from tyndall_fabric import *
def senate(j,k,w,base,e,r):
    if j!=1 or k not in (12,13,14,15):return False
    if k==15:
        skin(0,w,base,75.602,freestone)
        framed(.0,w,75.602,e-75.602,r,3,pewter,.208,belts=tuple(i/13 for i in range(1,13)),weight=.076)
        for i in range(1,7):
            bar(w*.5,-.008,75.627+i*3.528,w+.041,.215,.143,pewter)
        return True
    n={12:2,13:9,14:3}[k]
    corner=k==14
    street=k==13
    pad=.223 if corner else 2.197 if street else .375
    pitch=(w-2.*pad)/n
    # The broad stone returns at the end of the office bays are solid on
    # the upper two storeys. The adjacent staircase is glazed independently.
    start=base
    if base<72.03:skin(0,w,base,72.03,freestone);start=72.03
    for l,(lo,h) in enumerate([(72.811,2.14),(76.267,2.946),(80.124,2.84),
            (83.883,2.872),(87.642,2.854),(91.379,2.828),(95.181,2.588)]):
        if lo+h<base:continue
        rowlo=75.704 if l==1 and (street or corner) else lo
        high=lo+h
        if corner and l>=4:rowlo=lo+1.147;high=lo+2.121
        cassette(0,w,start,rowlo,r,silicate,1.12,.467)
        x0=0.
        for j0 in range(n):
            mid=pad+(j0+.5)*pitch
            gap=.411 if l not in (0,6) else .525 if l==0 else .631
            door=l==1 and ((street and j0==n-1) or (corner and j0==0))
            a=mid-.5*(pitch-gap);b=2*mid-a
            if street and l==1 and j0==n-1:b=w-.31
            if street and l==6 and (j0==0 or j0==n-1):continue
            end=high
            low=rowlo if door or rowlo>=lo else lo
            if street and l==1 and j0==n-1:low=75.704
            cassette(x0,a,rowlo,end,r,silicate,1.12,.48)
            if low>rowlo:cassette(a,b,rowlo,low,r,silicate,1.12,.481)
            col=pewter if l>=2 else stainless
            framed(a,b,low,end-low,r,3 if not door else 4,col,.154 if not door else .38,
                   belts=(.153,.801) if l in (0,1) and not door else (.772,) if not (corner and l>=4) else (),
                   sill=not door,metal=lead,masonry=lintel,vent=l<2 and not door,door=door,weight=.064)
            if l in (0,1) and not door:
                for xx in (a+(b-a)/6,b-(b-a)/6):
                    bar(xx,.042,low+.217,(b-a)*.258,.029,.206,silver)
            if l>0 and not door:
                for xx in (a+.05,b-.04):
                    runnels(r,xx,-.009,low-.067,.147,min(.91,low-start-.073),[freestone,stain,wet[3]],4)
            if l in (2,3,4,5,6) and not corner:
                for sub in (1,2):
                    bar(a+(b-a)*sub/3.,.021,(low+end)*.5,.102,.121,end-low,silver)
            x0=b
        cassette(x0,w,rowlo,high,r,silicate,1.12,.487)
        start=high
    cassette(0,w,start,e,r,silicate,1.12,.48)
    for z in (75.536,79.536,90.892,94.562):
        bar(w/2,-.061,z,w+.109,.233,.16,lintel)
        bar(w/2,-.15,z+.097,w+.145,.12,.048,lead)
    if street:
        line_rain(pad-.188,-.086,72.836,90.92)
    if corner:
        line_rain(w-.083,-.145,73.984,94.66)
    return True

def vault(w,r):
    # The existing roof runs into the upper surface 4.5 m behind the
    # cladding. Sweep a real turned lip, close both ends and return below.
    profile=[(0.,89.813),(-1.683,89.813)]
    for t in np.linspace(-.341,pi/2,28):
        profile.append((1.32-3.223*cos(t),91.122+3.751*sin(t)))
    profile.extend([(3.144,94.935),(5.672,94.803),(5.672,92.14),(0.,92.14)])
    a=-.105;b=w+.104;n=max(1,round((b-a)/.664));pitch=(b-a)/n
    for q in (a,b):
        v=[(q,y,z)for y,z in profile]
        face(v if q==a else v[::-1],copper[1])
    for col in range(n):
        x=a+col*pitch;X=x+pitch
        surface=r.choice(copper);bandmat=r.choice([strap,runoff[0],copper[2]])
        ring=profile+[profile[0]]
        for j,((y,z),(Y,Z)) in enumerate(zip(ring,ring[1:])):
            face([(x,y,z),(X,y,z),(X,Y,Z),(x,Y,Z)],surface if j else cavity)
            if 0<j<31:
                u,v=Z-z,y-Y;h=hypot(u,v);dy=-.034*u/h;dz=-.034*v/h
                for A in (x,x+.023):
                    face([(A,y,z),(A,y+dy,z+dz),(A,Y+dy,Z+dz),(A,Y,Z)],bandmat)
                face([(x,y+dy,z+dz),(x+.023,y+dy,z+dz),(x+.023,Y+dy,Z+dz),(x,Y+dy,Z+dz)],bandmat)
    bar(w/2,-1.627,89.831,w+.264,.176,.126,strap)

def hall(k,w,base,e,r):
    if k==19:
        throat=w/6
        skin(0,throat,base,76.126,wet[0])
        skin(throat,w,base,76.247,red[1])
        framed(throat,w,76.247,5.747,r,20,zincdark,.229,belts=(.43,.773,),weight=.091)
        # The outermost structural bay contains two sets of entrance
        # leaves, a deep blue fascia and a high fanlight. The threshold
        # corresponds to the landing by the bus stop, not the plinth.
        framed(0,throat,76.126,2.555,r,4,zincdark,.242,belts=(.783,),sill=False,door=True,weight=.093)
        framed(0,throat,79.381,2.612,r,4,zincdark,.229,belts=(.671,),weight=.085)
        skin(0,throat,78.671,79.387,matt,.193)
        for u in (.911,2.813,4.838):bar(u,-.032,78.928,.073,.413,.411,stainless)
        bar(throat*.5,-.246,78.901,throat,.197,.272,midnight)
        label('Indoor Sports Centre',throat*.5,-.364,78.899,.144,paper,max_width=throat-.632)
        for u in range(32):
            bar(.351+.161*u,.073,77.383,.061,.021,.048,paper)
        bar(w*.5,-.133,79.297,w,.38,.284,matt)
        # Upper hall: sloping vertical brise-soleil. Each silver strut
        # continues down behind the frame, not across a false window.
        skin(0,w,81.994,e,cavity)
        n=6;span=w/n
        for j in range(n+1):
            x=j*span
            beam((x,-.197,75.64),(x,-.464,81.937),.169,silver,16)
            beam((x,-.464,81.903),(x,-1.411,90.041),.161,silver,16)
            cyl(x,-.23,76.23,.216,.428,zincdark)
        for j in range(n):
            with frame(.416+j*span,-.414,81.607,0,0,.1182):
                u=span-.831
                bar(u/2,.073,4.195,u,.176,8.456,cavity)
                for z in (0.,3.979,8.249):
                    bar(u/2,-.055,z,u+.08,.137,.089,chase[3])
                for b in range(46):
                    x=(b+.5)*u/46
                    bar(x,-.078,4.172,.043 if b%9 else .081,.182,8.266,r.choice(chase))
        box(w*.5,-.319,81.574,w,.651,.167,matt)
        vault(w,r)
        return True
    if k==15:
        # A vertical brick strip carrying the stacked lettering beside
        # the entrance. Red returns to the back of the silver jambs.
        skin(0,w,base,e,red[2])
        for j,line in enumerate(('Indoor','Sports','Centre')):
            label(line,w*.49,-.066,80.623-j*.603,.462,paper,max_width=w-.591)
        for h in (81.124,78.367):
            box(w*.48,-.197,h,.178,.456,.069,midnight)
        bar(.094,-.034,(e+base)*.5,.164,.122,e-base,red[0])
        return True
    if k in (13,25):
        edge=k==25
        apron=1.022 if edge else (w-1.146) if k==13 else w*.34
        swap=k==13
        skin(0,w,base,76.123,red[2])
        start=76.123
        for stop in (79.62,83.08,86.487,89.826,e):
            x0=0. if swap else w-apron;x1=w-apron if swap else w
            if x1-x0<.302:x1=x0+1.06
            if swap:cassette(x1,w,start,stop,r,tile,.395,.397,-.034,.024,False)
            else:cassette(0,x0,start,stop,r,tile,.395,.397,-.034,.024,False)
            framed(x0,x1,start,stop-start,r,1 if x1-x0<1.892 else 2,silver,.193,belts=(.221,.65),metal=zincdark,weight=.071)
            bar(w*.5,-.036,start,w+.12,.261,.167,strap)
            start=stop
        return True
    if k in (14,16,17,18,20,21,22,23,24,26,27):
        skin(0,w,base,e,red[3])
        if k in (18,20):
            x=.053 if k==18 else w-.053
            box(x,-.035,(94.973+base)*.5,.473,.591,94.973-base,red[1])
            box(x,-.035,95.01,.512,.642,.079,lead)
        return True
    return False


def corner_hood(q):
    # OSM 1177096465. One concave L-shaped metal canopy. The measured
    # roof runs up the side passage just 1.34 m, away from the door.
    z=79.513
    for tri in q['roof']:
        face([(x,y,z)for x,y,h in tri],lead)
        face([(x,y,z-.164)for x,y,h in tri[::-1]],cavity)
    for k,p in enumerate(q['walls']):
        x,y,X,Y=p[:4]
        w=hypot(Y-y,X-x)
        with frame(x,y,z,atan2(Y-y,X-x)):
            box(w*.5,0,-.099,w+.071,.118,.289,midnight)
            box(w*.5,-.036,.034,w+.097,.084,.031,strap)
            if k==4:
                for i in range(5):
                    xx=w*(i+.5)/5
                    box(xx,1.521,-.182,1.181,2.986,.045,cavity)
                    for y0 in (.676,2.354):
                        cyl(xx,y0,-.216,.069,.019,iron,12)
                        cyl(xx,y0,-.228,.055,.012,paper,12)
                for a in (.179,w-.213):
                    box(a,1.61,-.253,.111,3.23,.169,zincdark)
                # The way up is open in front. Both stanchions are well
                # back from the initial step.
                for xx,yy in ((.304,2.493),(w-.491,2.417)):
                    cyl(xx,yy,-2.137,.069,4.066,iron,12)
