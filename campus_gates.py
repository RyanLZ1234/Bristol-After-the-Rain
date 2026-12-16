"""Two wrought-iron piers and open gates in the University's west court.
The central road and post pair share an axis. Curved approach walls turn
away from the road so that neither traffic nor the footway is obstructed.
"""
from campus_masonry import *
from north_course import route
from north_street import road_z,along,TOWN
import streetlife
import kit
patina=m('Brass / old gate medallion','608579','metal')
lantern=m('Lantern / verdigris','334944','metal')
opal=m('Lantern / warm opal','D7CDB5','window')
band=m('Campus / ivory painted rings','D7D7CA','paint')
warn=m('Campus / bollard reflectors','DDA131','paint')
ferrous=m('Campus / gate bolt','493F39','rust')

def post(z,h=.968,colour=warn):
    cyl(0,0,z+h*.42,.045,h*1.201,edge,12)
    for t,w,r in [(.043,.109,.072),(.127,.046,.059),(.819,.073,.047),(.917,.081,.048),(.977,.047,.054)]:
        cyl(0,0,z+h*t,r,w*h,colour if .8<t<.95 else iron,12)
    sphere(0,0,z+h,.052,.052,.046,edge,10,5)

def scroll(x,y,z,w,h,thickness=.013,twist=1.):
    p=[]
    for t in np.linspace(0,.99,19):
        a=t*pi*2.54+.53
        run=(1.-.79*t)
        p.append((x+w*cos(a)*run*twist,y,z+h*sin(a)*run))
    strand(p,thickness,edge)

def lamp_pier():
    for j in range(4):
        a=j*pi/2
        with frame(0,0,0,a):
            for x in (-.165,0,.165):
                box(x,-.171,1.445,.028,.041,2.921,edge)
                for h in (.074,.214,1.305,1.827,2.743):
                    box(x,-.186,h,.055,.064,.048,ferrous if h<.23 else iron)
            for k in range(6):
                h=.352+.412*k
                for sign in [-1,1]:
                    scroll(sign*.088,-.185,h,.082,.183,.012,sign)
                for zz in (h-.186,h+.188):box(0,-.175,zz,.32,.041,.026,edge)
            for sign in (-1,1):
                scroll(.088*sign,-.096,3.057,.109,.205,.019,sign)
                beam((sign*.192,-.169,2.82),(0,-.028,3.317),.018,edge,6)
    for t,r,h in ((.078,.324,.207),(.201,.289,.074),(2.639,.279,.072),(2.786,.321,.087),(2.837,.329,.025),(3.257,.175,.089)):
        cyl(0,0,t,r,h,edge,8)
    cyl(0,0,3.413,.082,.272,edge,10)
    cyl(0,0,3.466,.085,.048,brass,10)
    cyl(0,0,3.545,.206,.087,lantern,6)
    cyl(0,0,3.846,.174,.533,opal,6,.231)
    for i in range(6):
        a=i*pi/3
        beam((.182*cos(a),.182*sin(a),3.568),(.243*cos(a),.243*sin(a),4.116),.018,edge,7)
    cyl(0,0,4.119,.274,.059,lantern,6)
    cyl(0,0,4.227,.282,.179,lantern,6,.054)
    cyl(0,0,4.343,.044,.131,edge,7,.022)
    sphere(0,0,4.439,.051,.051,.062,edge,8,4)

def portal_post(r):
    pier(0,0,-.235,3.43,.676,chalkstone,sill)
    for i in range(4):
        with frame(0,0,0,i*pi/2):
            bar(0,-.269,1.701,.485,.096,2.288,r.choice(ash))
            for sign in (-1,1):
                bar(sign*.261,-.296,1.615,.053,.099,2.417,sill)
                cusp(sign*.184,-.376,2.817,.101,.027,light)
            for j in range(-2,3):
                bar(j*.14,-.339,3.108,.107,.119,.208,r.choice(ash))
            bar(0,-.337,2.598,.411,.084,.471,brown)
            cusp(0,-.408,2.594,.144,.037,sill)
            tooth(0,-.35,2.793,.031)
    box(0,0,3.324,.937,.858,.21,sill)
    box(0,0,3.451,.989,.911,.108,crust)
    with frame(0,0,0,pi/4):cyl(0,0,3.615,.679,.24,sill,4,.328)

def leaf(w,side,door):
    # The central double gate turns back into the forecourt. Both leaves
    # have a high arched top rail with scrolled leaves and a central boss.
    h=2.135 if door else 1.866
    n=round(w/.127)
    for i in range(n+1):
        x=w*i/n
        z=h+.191*sin(i*pi/n)
        thick=.029 if i in (0,n) else .013
        box(x,0,z*.5+.112,2*thick,2*thick,z-.071,edge)
        cyl(x,0,z+.173,.04,.139,iron,6,.004)
        if i%2==1:
            scroll(x-.012,0,z-.029,.108,.109,.009,side)
        if i%4==0:
            box(x,0,.218,.071,.078,.069,ferrous)
    for t in (.181,.258,.967,1.07,h-.134):
        box(w*.5,0,t,w+.061,.061,.041,edge)
    strand([(w*i/n,0,h+.19*sin(i*pi/n)+.084)for i in range(n+1)],.024)
    for z in (.314,1.721):
        box(.068,-.023,z,.29,.094,.044,iron)
        cyl(-.032,.008,z,.041,.211,edge,8)
    if not door:
        beam((.48*w,-.072,1.31),(.48*w,.074,1.31),.247,patina,16)
        for y in (-.08,.08):cusp(.48*w,y,1.326,.14,.021,edge)

def gate():
    c=route('University Road');r=Random(811104)
    setgroup(TOWN,'Fry & Geography / wrought lamp gates')
    x,y,_=c.world((139.994,8.201))
    with frame(x,y,0,c.yaw(139.994)+pi):
        for sign in (-1,1):
            xo=sign*4.114;xi=sign*2.327
            h=here(xo,0)
            z=here(xi,0)
            with frame(xo,0,h-.055):portal_post(r)
            with frame(xi,0,z-.042):lamp_pier()
            with frame(xi+.14*sign,0,max(z,h)+.012,0 if sign==1 else pi):
                leaf(1.338,sign,False)
            with frame(xi,.193,z+.094,1.493 if sign>0 else pi-1.5):leaf(2.065,sign,True)
            for xx in (xi*.806,xi*1.391):
                with frame(xx,-.903,0):post(here(0,0),.935)
        # High and low ends of the same crossfall meet different courses.
        for sign in (-1.,1.):
            xy=[(4.115*sign,0)]
            for j in range(1,13):
                a=j*pi/24
                xy.append((sign*(4.115+1.978*(1-cos(a))),-1.923*sin(a)))
            # Turn back to the turret, following the inside face of the walk.
            if sign>0:xy.extend([(7.706,-1.949),(10.024,-1.969),(12.638,-2.24)])
            else:xy.extend([(-7.631,-1.848),(-9.104,-1.634)])
            def course_z(v):
                a,b=v;t=here(a,b)
                return (a,b,t-.842,t+.678)
            for p,q in zip(xy,xy[1:]):
                A=course_z(p);B=course_z(q)
                wall_run(A,B,.435,crust,sill,.166)
                wall_run((*A[:2],A[3]+.103,A[3]+.174),(*B[:2],B[3]+.103,B[3]+.174),.577,brown,None,0)
                # Narrow slab joints on the curved coping, block returns below.
                if abs(p[0])<6.06:
                    dx,dy=q[0]-p[0],q[1]-p[1]
                    d=hypot(dx,dy)
                    beam((p[0]+dy/d*.283,p[1]-dx/d*.283,A[3]+.172),
                         (p[0]-dy/d*.283,p[1]+dx/d*.283,A[3]+.172),.004,pennant,4)
                else:
                    ang=atan2(q[1]-p[1],q[0]-p[0])
                    w=dist(p,q)
                    with frame(*p,0,ang):
                        # Along the road the outside is to -Y on the south return.
                        for j in range(max(1,round(w/.428))):
                            l=w/max(1,round(w/.428));u=(j+.5)*l
                            z=A[3]+(B[3]-A[3])*u/w
                            for k in range(4):
                                box(u,-.21*sign,z-.108-k*.189,l-.009,.044,.181,r.choice(darkstone))
        with frame(-5.823,.604,0,pi*.04):
            school_board(0,0,here(0,0)+.334,'Fry Building','School of Mathematics',False)
    print('Albert Fry gate on court axis',round(x,3),round(y,3),flush=True)

def markings(p):
    # In September 2025 the cycle stand sits in a rounded inset surrounded
    # by the interrupted parking line. The gate crossing is single yellow.
    p.line(92.516,119.215,1.956,.068,p.c.white,.614,.585)
    for s in (92.524,119.173):
        p.draw([(s,1.949),(s,2.682)],.074)
        p.draw([(s,3.219),(s,3.88)],.074)
    p.line(135.217,144.278,3.844,.065,p.c.ochre)
    from math import radians
    # Regulator lines are projected back onto the actual asphalt, through
    # the change of direction of the centreline inside the entrance.
    c0=cos(radians(-18.4));s0=sin(radians(-18.4))
    def point(pt):
        u,v=pt
        x=-434.289+u*c0-v*s0;y=318.927+u*s0+v*c0
        return x,y,road_z(x,y) or 62.
    for j in range(7):
        u=3.667+j*2.475
        p.mark.stroke([(u,2.211),(u,7.351)],.081,p.c.white,transform=point)
    p.mark.stroke([(3.659,2.211),(18.551,2.211)],.088,p.c.white,transform=point)
    for j in range(7):
        u=3.633+j*2.331
        p.mark.stroke([(u,2.581),(u+.396,2.581)],.089,p.c.ochre,transform=point)

def rack(r,x,y,z,ang,bike,seed):
    with frame(x,y,z,ang):
        if bike:
            streetlife._init()
            streetlife._bike(seed)
        else:
            for sign in [-1,1]:
                cyl(.391*sign,0,.286,.023,.84,zinc,11)
                cyl(.391*sign,0,.013,.057,.034,strap,10)
                pts=[(sign*(.301+.09*cos(a)),0,.698+.09*sin(a))for a in np.linspace(0,pi/2,7)]
                strand(pts,.023,zinc)
            beam((-.303,0,.788),(.303,0,.788),.023,zinc,10)
            if r.random()<.13:box(.212,0,.791,.087,.048,.048,warn)

def island():
    # Surveyed stand has capacity twelve. Six Sheffield hoops, at right
    # angles to the road. Align each stone independently with the grade.
    r=Random(221903)
    c=route('University Road')
    setgroup(TOWN,'South Block / cycle stand and end setts')
    X=105.483;Y=3.027;H=3.857;W=.814
    def xy(s,d):return c.world((X+s,Y-d))[:2]
    def point(s,d,lift=0):
        a,b=xy(s,d)
        z=road_z(a,b)
        if z==None:raise ValueError(('stand on path',s,d))
        return (a,b,z+.108+lift)
    def tier(poly,mt,lo=-.135,hi=-.01):
        v=[point(x,y,z)for z in (lo,hi)for x,y in poly]
        n=len(poly)
        mesh(v,[tuple(range(n,2*n))]+[(j,(j+1)%n,(j+1)%n+n,j+n)for j in range(n)],mt)
    def unit(az):return np.array([cos(az),sin(az)])
    def arc(a,b,t,f,w):
        return [tuple(unit(v)*q+[t*H,0])for v,q in ((a,f),(a,w),(b,w),(b,f))]
    for j in range(20):
        a=-H+2*H*j/20;b=-H+2*H*(j+1)/20
        tier([(a,-W),(b,-W),(b,W),(a,W)],jointer)
        for sign in (-1,1):
            d0,d1=sorted([sign*(W-.124),W*sign])
            tier([(a+.004,d0),(b-.004,d0),(b-.004,d1),(a+.004,d1)],r.choice(courses),-.144,.004)
        for k in range(3):
            d0=(k-1)*.449-.219;d1=d0+.436
            tier([(a+.005,d0),(b-.005,d0),(b-.005,d1),(a+.005,d1)],r.choice(courses),-.027,r.uniform(-.002,.003))
    for sign in (-1,1):
        theta=-pi*.5 if sign==1 else pi*.5
        for j in range(10):
            a=theta+pi*j/10;b=a+pi/10
            q=[(sign*H,0),*arc(a,b,sign,.0,W)[1:3]]
            tier(q,jointer)
            tier(arc(a+.004,b-.004,sign,W-.124,W),r.choice(courses),-.14,.006)
        for k in range(1,6):
            n=2*k+1
            for j in range(n):
                a=theta+j*pi/n;b=a+pi/n
                tier(arc(a+.008,b-.008,sign,(k-1)*.136+.005,k*.136-.005),r.choice(darkstone),-.029,r.uniform(-.002,.006))
        # End posts sit in a small fan of setts extending onto the straight.
        for j in range(5):
            for k in range(9):
                x0=sign*(H-.07-.148*j);y0=(k-4)*.149
                tier([(x0-.069,y0-.069),(x0+.069,y0-.069),(x0+.069,y0+.069),(x0-.069,y0+.069)],r.choice(darkstone),-.025,r.uniform(.009,.017))
        a,b,z=point(sign*(H-.343),0,.012)
        with frame(a,b,z):post(0,.879,band)
    for j in range(6):
        x=(j-2.5)*1.01
        a,b,z=point(x,0,.003)
        rack(r,a,b,z,c.yaw(X+x)+pi/2+(pi if j==4 else 0),j in (1,4),[2134,1063,672,477,652,552][j])
    # Second, unraised bank within the court. No granite island here.
    setgroup(TOWN,'Grace Reeves / court stands')
    for j in range(10):
        a,b=-430.441+1.008*j,312.103-.333*j
        rack(r,a,b,floor_z(a,b),1.25,j in (1,5,6,8),711+j)
