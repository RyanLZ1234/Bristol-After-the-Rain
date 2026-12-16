"""Winter planting around the west gate of Royal Fort Gardens.
The route stations and the hedge centre line are tied to lodge_axis.
Crown heights follow the local bands in the EA surface minus terrain.
Individual stems are an interpretation, not a tree inventory.
"""
from math import sin,cos,atan2,tau,pi,hypot,dist
from random import Random
from kit import setgroup,frame,mesh,face,beam
from lodge_axis import YEW,BANK,GATE,profile,west
from north_course import route
from north_fabric import colours
from north_street import floor_z,road,through
from north_gardens import GARDEN,instance
from walk_leaves import sprig,stems,frost,bud

gold=colours('Fort Lodge / cypress tips','766F33 817936 868333 A09435 A79742 727630 989436 6A6E38','leaf')
yew=colours('Fort Lodge / clipped hedge','203223 2D3D28 425132 33442B 2B3A22 374832 444B27','leaf')
plum=colours('Fort Lodge / winter plum','583336 3C292F 463236 552D3D 5C4040 402B36 3B2825','leaf')
sedge=colours('Fort Lodge / foliage stripes','859056 586C42 657944 77844C 697844 8D854F 6F8146','leaf')
sleeve=colours('Fort Lodge / straw','9E8D52 A29158 907645 957948 9F975E 8E824D','leaf')
bark=colours('Fort Lodge / soil line','493E2F 3B3328 40352E 504138 40392F','bark')
winter=colours('Fort Lodge / winter jasmine','DFC876 CAA647 E6D490 E2D7B9 D6B864','leaf')

def replaced(x,y):
    # The dense mixed bank, gardens behind the lodge and its access
    # path. Retain the older planting on the other side of the Walk.
    i,d=GATE.local(x,y)
    return (8.7<i<30.6 and -11.4<d<6.78 or
            25.9<i<44.1 and -27.4<d<9.23 and x>-336.2)

def bank(t,s,d):
    return t.world((s,-profile(s,BANK)-d))[:2]

def crowns():
    t=route('Walk')
    # Multi-stemmed thickets below two mature trees. The open interval
    # around 80 m is kept low as indicated by both surface and views.
    stems_at=[(51.81,2.51,4.347,1,1.081),(56.73,2.786,6.508,0,.991),
              (60.247,1.513,6.143,1,.881),(64.596,1.841,12.618,2,.979),
              (67.389,3.257,8.435,0,.913),(71.092,2.631,5.925,1,1.147),
              (97.676,1.462,4.74,1,.997),(101.88,2.084,10.822,0,.876),
              (104.18,1.78,16.318,2,.916),(108.27,2.782,11.59,1,.862),
              (113.41,2.175,7.169,0,.952),(119.02,3.123,8.502,2,.929),
              (124.119,1.706,6.552,1,.968)]
    roots=[(*bank(t,s,d),h,k,w) for s,d,h,k,w in stems_at]
    return roots+[(*GATE.point(x,d),h,k,w) for x,d,h,k,w in [
        (.789,7.317,9.355,2,1.016),(2.251,13.189,10.958,0,.904),
        (-3.193,-6.224,7.814,1,.982),(14.418,9.393,12.452,2,.967)]]

def cypress(r):
    # Closely spaced ascending fans on several leaders. The low
    # growing tips spread out. The apex has separate narrow spires.
    for j in range(9):
        a=j*2.3998
        radius=.273*(j/9.)**.62
        h=2.429-radius*1.943+r.uniform(-.115,.029)
        u=cos(a)*radius;v=sin(a)*radius
        beam((u*.218,v*.218,-.18),(u,v,h),.038,stems,7,.007)
        for k in range(21):
            t=.117+k*.041
            z=h*t;b=a+(k%3-1)*.752+r.uniform(-.286,.252)
            if j==0:b=k*2.399
            l=.079+.422*(1-t)**.894
            end=(u*t+cos(b)*l,v*t+sin(b)*l,z+.214-.142*t)
            beam((u*t,v*t,z-.052),end,.011,bud,5,.0031)
            for m in range(3):
                x,y,z0=end
                off=(m-1)*.088
                P=x-off*sin(b),y+off*cos(b),z0+r.uniform(.042,.18)
                beam(end,P,.0043,stems,4,.0012)
                sprig(*P,r,gold,r.uniform(.62,.883),True)

def blade_clump(r,rigid=False):
    for j in range(72 if rigid else 106):
        a=j*2.397+r.uniform(-.128,.137)
        u,v=cos(a),sin(a)
        t=(j/(72 if rigid else 106))**.714
        w=(.032 if rigid else .009)*r.uniform(.638,1.211)
        l=r.uniform(.79,1.137)*(1.16-.212*t)
        tip=r.uniform(.447,.821)*t
        verts=[];fs=[]
        for i in range(7):
            b=i/6.
            f=.021+.196*t+tip*b**1.84
            x=f*u;y=f*v
            h=l*(b-t*(.471 if rigid else .94)*b**2.73)-.084
            k=w*(.618+.56*sin(b*3.511))*(1-b**4)
            if i==6:k=.00046
            verts.extend([(x-v*k,y+u*k,h),(x+u*k*.27,y+v*k*.27,h+k*.437),(x+v*k,y-u*k,h)])
            if i:
                m=i*3
                fs.extend([(m-3,m,m+1,m-2),(m-2,m+1,m+2,m-1)])
        mesh(verts,fs,r.choice(sleeve if j%9==0 or t>.918 else sedge))

def bush(k,r):
    if k<7:
        from tank_green import shrub
        return shrub(k,r)
    if k in (7,8):return blade_clump(r,k==8)
    # Several erect leaders and paired decumbent shoots on each.
    col=plum if k==9 else yew
    for j in range(21):
        a=2.415*j+r.uniform(-.221,.178)
        l=r.uniform(.098,.386)
        u=l*cos(a);v=l*sin(a)
        h=r.uniform(.736,1.248)*(1.139-.718*l) if k==9 else r.uniform(.858,1.031)
        start=(u*.167,v*.167,-.097)
        for t in (.178,.317,.466,.607,.749,.886,1.):
            span=t**.317*(1.218-.206*t) if k==9 else t**.662
            end=(u*span,v*span,h*t)
            beam(start,end,.011*(1.1-.747*t),stems,5)
            start=end
            b=a+r.uniform(-1.43,1.326)
            side=(end[0]+cos(b)*.094,end[1]+sin(b)*.094,end[2]-.057)
            beam(end,side,.003,stems,4)
            sprig(*side,r,col,r.uniform(.619,.898),True)
            if t>.886:sprig(*end,r,col,.676,True)


def ivy(r):
    # One run from below the sill, another dropping off the cap. Do
    # not cover the moving hardware, the sign or the opposite pier.
    setgroup(GARDEN,'Fort Lodge / ivy against west return')
    with frame(*GATE.place()):
        for i in range(12):
            a=.527+.077*i
            b=.61+r.uniform(-.159,.017)
            P=(a,b*.35,74.004)
            n=r.randrange(10,21)
            for j in range(n):
                u=j/n
                z=74.083+.162*j
                q=min(2.18,max(.459,a+.371*u+.143*sin(9*u+i*1.346)))
                y=b+.035*sin(j*.882+i)-.055
                if z>76.746:y+=.115
                Q=(q,-y,z)
                beam(P,Q,.016*(1-.732*u),stems,6)
                sprig(*Q,r,frost,r.uniform(.619,.992))
                if j%3:
                    end=(q+.142*cos(j),-y-.071,z-.087)
                    beam(Q,end,.005,stems,4)
                    sprig(*end,r,yew,r.uniform(.751,.981),True)
                P=Q
        for i in range(6):
            x=.291-.38*i
            P=(x,.067-.45*min(0.,x),74.091)
            for j in range(11-i):
                Q=(x+.071*sin(.67*j),-.061-.451*min(x,0.),74.118+.141*j)
                beam(P,Q,.009,stems,5);P=Q
                sprig(*Q,r,frost,.711)

def flowers(x,y,z,r):
    for k in range(9):
        a=k*2.381
        u=.128*cos(a);v=.128*sin(a)
        t=(x+u,y+v,z+r.uniform(.149,.461))
        beam((x,y,z-.092),t,.002,stems,4)
        if k%5==1:continue
        col=r.choice(winter)
        for i in range(5):
            angle=a+i*1.2566
            U,V=cos(angle)*.022,sin(angle)*.022
            X,Y,Z=t
            face([t,(X+.551*U+V*.421,Y+.551*V-U*.421,Z+.005),
                  (X+U,Y+V,Z+.01),(X+.551*U-V*.421,Y+.551*V+U*.421,Z+.008)],col)

def build():
    pool={};r=Random(847349)
    t=route('Walk');g=route('Fort Lodge')
    def mass(p,k,h,w=1.,strict=True):
        x,y=p
        if road(x,y) or strict and through(x,y,'grass') is None:return
        z=floor_z(x,y)
        s=(w*r.uniform(.916,1.093),w*r.uniform(.879,1.02),h)
        instance(pool,k,'Fort Lodge / bank '+str(k),(x,y,z-.041),s,r.random()*tau,
                 lambda:bush(k,Random(65405+k)))
    # Side clipping and slight steps in the top. The first corner
    # turns in behind the wayfinding plate rather than across it.
    for a,b in zip(YEW,YEW[1:]):
        n=max(1,round(dist(a,b)/.379))
        for j in range(n):
            u=j/n
            x,y=(p+(q-p)*u for p,q in zip(a,b))
            i,d=GATE.local(x,y)
            if i<13.265:d-=.284
            elif i>30. and d<3.173:continue
            p=GATE.point(i+r.uniform(-.038,.031),d+r.uniform(-.055,.04))
            mass(p,10,.915+r.uniform(-.03,.047)+.038*sin(i*1.352),.85,False)
    # Mahonia island above the caution plate and narrow sword-leaved
    # plants beside the slightly rising service strip to the blue door.
    for x,d,k,h,w in [(11.873,-4.981,8,1.269,.831),(11.793,-5.79,8,.844,.541),
                      (11.43,-5.291,7,.768,.636),(10.984,-5.795,7,.863,.696),
                      (11.813,-6.715,2,1.042,.833),(10.073,-1.737,7,.486,.429),
                      (10.18,-1.114,8,.69,.36),(9.756,-2.442,7,.661,.443)]:
        mass(GATE.point(x,d),k,h,w,False)
    for x,d,H,w,n,k in [(11.973,-8.361,1.643,1.322,23,2),(10.661,-7.782,1.158,.922,12,3),
                        (11.715,-10.311,.926,1.212,13,0),(.676,3.481,1.18,1.383,14,2),
                        (-.491,1.047,1.691,1.328,18,3),(-1.346,-1.235,2.039,1.511,16,10),
                        (1.626,6.371,1.537,2.256,22,3),(2.331,12.54,1.34,2.53,22,2)]:
        for j in range(n):
            a=2.412*j;l=(j/n)**.611
            i=x+w*l*cos(a);v=d+w*l*sin(a)
            if i>9. and (i<9.92 or v>-6.492):continue
            if i<8. and i>3.016:continue
            mass(GATE.point(i,v),k if j%5 else 10,H*r.uniform(.812,1.132)*(1-.445*l),
                 r.uniform(.729,1.286),False)
    ivy(r)
    # Low patchy flowers, in sheltered pockets. Leave bare ground
    # between groups, especially above the parking belled end.
    setgroup(GARDEN,'Fort Lodge / winter flowers')
    for j in range(161):
        s=r.uniform(88.76,102.18)
        if .367+sin(s*1.51)+.417*cos(s*3.383)<r.uniform(-.742,.476):continue
        x,y=g.world((s,-west(s)-r.uniform(.438,1.731)))[:2]
        if through(x,y,'grass') is None:continue
        z=floor_z(x,y)
        flowers(x,y,z,r)
        if j%2:sprig(x,y,z+.142,r,frost,.978)
    # Mature specimen in the hollow beneath the two chamfered lodge
    # windows. Several patches of plum, yellow, green and straw.
    setgroup(GARDEN,'Fort Lodge / gold cypress')
    X,Y=bank(t,13.192,1.492)
    with frame(X,Y,floor_z(X,Y)-.036):cypress(r)
    for s0,s1,h,k,w in [
        (9.094,11.681,1.61,9,2.373),(10.861,12.792,1.368,2,3.075),
        (12.016,14.695,1.071,0,2.531),(14.7,16.798,.82,7,2.921),
        (15.981,18.066,1.34,9,3.171),(17.751,21.632,1.737,3,2.582),
        (21.411,23.147,1.986,9,1.939),(22.575,24.329,1.134,0,1.431),
        (25.373,27.177,.495,7,1.127),(27.311,29.91,2.358,3,3.594),
        (29.785,33.278,1.676,4,2.596),(33.178,39.41,1.853,2,2.316),
        (39.2,46.438,1.651,3,1.852),(46.62,55.79,2.174,2,2.693),
        (55.14,65.457,1.613,0,2.043),(65.23,74.836,1.88,3,2.423),
        (74.412,82.536,1.918,2,1.467),(82.917,91.196,1.453,3,1.776),
        (91.672,99.621,1.621,2,1.498),(99.713,108.519,1.22,0,1.713),
        (108.981,118.962,1.696,3,2.614),(119.194,128.631,1.169,2,1.517)]:
        n=round((s1-s0)*w*(3.416 if s0<28 else 1.061))
        for j in range(n):
            s=r.uniform(s0,s1);d=r.uniform(.548,w)
            b=k if j%9 else r.choice([7,3,5])
            a=.72+.256*sin((s-s0)*pi/(s1-s0))+.091*cos(1.281*s)
            H=h*a*r.uniform(.661,1.361)*(.573+.452*min(1.,d))
            mass(bank(t,s,d),b,H,r.uniform(.736,1.091)*min(1.328,.412+.696*H))
    for j in range(176):
        s=r.uniform(9.874,27.952)
        if .291+sin(1.513*s)<r.uniform(-.548,.487):continue
        d=r.uniform(.398,1.284)
        mass(bank(t,s,d),7,r.uniform(.312,.784),r.uniform(.181,.492))
    # Lower skirts on the outer edge of the mixed bed. Pair uncut
    # shrubs with several low plants to break the narrow stem line.
    from lodge_axis import BOUNDARY,Edge
    e=Edge(BOUNDARY[12],BOUNDARY[13])
    for j in range(184):
        u=r.uniform(4.361,e.w+.91)
        d=r.uniform(.413,1.989)
        if cos(u*.877)*.638+.671*sin(u*2.083)<r.uniform(-1.211,.227):continue
        h=max(.273,.897+.317*cos(u*1.173)+r.uniform(-.328,.331))
        mass(e.point(u,-d),r.choice([0,2,7,7,9]),h,r.uniform(.618,1.286))
    for j in range(103):
        s=r.uniform(9.873,19.482)
        d=r.uniform(.462,1.251)
        mass(bank(t,s,d),7 if j%4 else 0,r.uniform(.29,.711),r.uniform(.22,.547))
    setgroup(GARDEN,'Fort Lodge / buttress roots')
    for X,Y,h,k,w in crowns():
        z=floor_z(X,Y)
        for j in range(9):
            a=j*.691+r.uniform(-.269,.299)
            l=r.uniform(.271,.63)*w*(h/9.61)**.247
            x=X+cos(a)*l;y=Y+sin(a)*l
            z1=floor_z(x,y)
            if abs(z1-z)>.315:continue
            beam((X,Y,z+.116),(x,y,z1-.026),.057*w,r.choice(bark),7,.014)
    print('Fort Lodge / mixed banks, mature crowns',len(pool),len(crowns()),flush=True)
