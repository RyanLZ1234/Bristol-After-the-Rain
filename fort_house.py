"""Former service range and the approach to Royal Fort House.
The projecting main block retains a separate limestone skin. The bow follows
the mapped arc. The short facets do not set the number of openings.
"""
from north_royal import *
from triangle_joinery import here
import north_gardens as flora
cream=m('Link / rubbed limewash','D4CDBA','render')
buff=m('Faded pale render','C7BDB0','render')
rust=m('Fort / rain wash','7B7264','stone.soiled')
shale=m('Fort / chapel stone','65594D','stone.pennant')
potting=m('Fort / humus','41372C','bark')
greens=colours('Fort / vine','35422B 425234 333C24 6A6939 505836 776631 635337 833F28','leaf')
def stile(W,x,w,h,H,n,r,door=False):
    georgian(W,x,w,h,H,n,r,cols=4 if door else 3)
    if door:
        bar(x,.073,(h+H)/2,.059,.166,H-h,sash)
        bar(x,.029,h+.139,w,.094,.282,sash)
        box(x-.077,-.007,h+1.056,.033,.054,.185,brass)
        box(x+.077,-.007,h+1.056,.033,.054,.185,brass)
        rise=h-here(x,-.326)
        steps(x,h-.012,w+.35,rise,max(1,round(rise/.153)),.39)
    else:
        bar(x,-.037,H+.101,w+.274,.179,.158,buff)
        for u in [-1,1]:
            bar(x+u*(w/2+.032),-.018,(H+h)/2,.084,.094,H-h+.084,cream)
def band(w,z,b,h,link=False):
    colours=[(b,.21,.284,rust),(h-.283,.116,.271,lintel),(h-.178,.077,.346,cream),(h-.066,.146,.401,buff),
             (82.058 if link else 81.504,.168,.214,lintel)]
    for Z,H,D,shade in colours:bar(w*.5,-D*.346,Z,w+.091,D,H,shade)
    if link:
        box(w/2,.071,h+.302,w+.066,.296,.674,cream)
        box(w/2,.067,h+.644,w+.083,.375,.117,soot)
        bar(w/2,-.109,h+.704,w+.147,.144,.074,lead)
    elif h>86:
        bar(w*.5,-.16,84.115,w+.038,.348,.072,stain)
        dentils(w,-.164,h-.254,bone,.214,.14,.095)
    n=max(2,int(w/.732))
    for i in range(n):
        X=(i+.5)*w/n
        bar(X,-.054,b-.134,w/n-.007,.141,.137,rust)
def trellis(x,y,z,Z,r,power=.79):
    # Root to leader to shoot. Avoid a flat alpha card over the windows.
    for j in range(5):
        sign,jj=(-1 if j%2 else 1),j+1
        H=Z-r.uniform(0,1.486)
        n=max(3,ceil((H-z)/.224))
        a=(x+r.uniform(-.09,.09),y,z-.107)
        for i,t in enumerate(np.linspace(.08,1,n)):
            X=x+sign*power*(.272*sin(.83*jj+9*t)+(.09+jj*.081)*t)
            b=(X,y-.032*sin(t*6+j),z+t*(H-z))
            beam(a,b,(.022-.016*t)*power,flora.bark,6)
            a=b
            if r.random()<.17 and t<.21:continue
            u=r.choice([-1,1])
            for k in range(1+r.randrange(3)):
                c=(X+u*r.uniform(.06,.367)*power,y-r.uniform(.036,.17),b[2]+r.uniform(-.12,.12))
                beam(b,c,.0068,flora.bark,5)
                flora.branch(*c,r,greens[:r.choice([4,5,6,8])],r.uniform(.56,.9))
def service(j,k,w,z,e,r):
    if j==0:
        W=Ashlar(w,z,e,cream)
        if k==1:
            for x in (.273*w,.727*w):
                stile(W,x,1.362,78.663,81.266,4,r,True)
                stile(W,x,1.344,82.684,84.937,4,r)
            pipe(w-.16,77.98,e-.11,.047,strap)
            trellis(.332,-.22,78.271,83.317,r,.818)
        elif k in (3,5):
            # The bowed end is faceted from the survey. Each leaf is
            # one true reveal, including two glazing bars on the wider side.
            x=w/2
            for h,H in ((78.591,81.24),(82.673,84.937)):
                georgian(W,x,w-.176,h,H,4,r,cols=3 if k==3 else 2)
            bar(x,.071,78.708,w-.184,.087,.203,sash)
            bar(x,.072,79.886,.048,.14,2.655,sash)
            steps(x,78.579,w+.01,.234,2,.45)
        elif k==4:
            for h,Z in ((78.591,81.24),(82.673,84.937)):
                georgian(W,w/2,w-.179,h,Z,4,r,cols=2)
            bar(w/2,.073,78.698,w-.18,.099,.19,sash)
        elif k in (2,6):
            pipe(w/2,78.11,e-.12,.041,strap)
            trellis(w*.68,-.16,78.22,84.899,r,.614)
        W.finish()
        band(w,z,78.411,e,True)
        return True
    if j!=1 or k not in (0,1,2,4,5):return False
    W=Ashlar(w,z,e,buff)
    X=[.116,.303,.486,.707,.891] if k==0 else [.102,.287,.494,.691,.894] if k==5 else [.5]
    for i,t in enumerate(X):
        x=w*t
        y=k==0 and i==3
        door=(k==5 and i==3)
        stile(W,x,1.275,78.561 if door else 78.887,81.031,4,r,door)
        if y:
            georgian(W,x,1.111,81.92,83.403,4,r,'fan',.493)
            for sign in (-1,1):
                georgian(W,x+.976*sign,.468,81.926,83.446,4,r,cols=1)
                bar(x+.682*sign,-.093,82.718,.117,.228,1.697,lintel)
                bar(x+.931*sign,-.052,83.493,.725,.257,.113,cream)
        else:stile(W,x,1.227,81.92,83.737,4,r)
        stile(W,x,1.176,84.459,85.967,3,r)
        if door:
            bar(x,-.239,81.248,1.97,.596,.162,cream)
            for u in (-1,1):
                bar(x+u*.762,-.106,79.849,.185,.31,2.676,cream)
    W.finish()
    band(w,z,78.53,e)
    if k in (0,5):
        for X in (.187,w-.167,.401*w):pipe(X,77.937,e-.053,.044,strap)
        for a,b in [(0.045,85.129),(.397,82.861),(.591,84.228),(.979,84.98)]:
            trellis(w*a,-.153,here(w*a),b,r,.893 if a<.19 or a>.9 else .557)
    return True


def tympanum():
    # Relief in the west pediment. Scrolls and leaf bosses only, the
    # carving is interpreted rather than a scan of a particular figure.
    a=90.716
    sphere(0,-.086,a,.318,.083,.397,shell,19,13)
    for sign in (-1,1):
        for i in range(4):
            q=.799+.844*i
            h=a-.16*i
            scroll(sign*q,-.091,h,.451-.039*i,.419-.064*i,sign,lintel,.048-.006*i)
            scroll(sign*(q-.074),-.146,h-.061,.271-.036*i,.178-.028*i,-sign,new,.042-i*.005,1.2,pi*.3)
            for j in range(5):
                t=.71*j
                with frame(sign*(q+.242*cos(t)),-.163,h+(.261-.037*i)*sin(t),0,sign*(1.575-t)):
                    sphere(0,0,0,.052,.043,.117-.012*i,freestone,8,4)
        for j in range(10):
            u=j/9
            sphere(sign*(.081+.537*u),-.181,90.561+u*(1.03-.52*u),.081,.087,.117,shell,9,5)
        for j in range(19):
            x=sign*(j+.5)*.237
            z=91.703-.418*abs(x)
            with frame(x,.024,z,0,sign*.397):
                box(0,0,0,.154,.232,.119,lintel)
    for i in range(11):
        a=tau*i/11
        sphere(.351*cos(a),-.126,90.76+.416*sin(a),.064,.063,.078,new,8,6)
    for i in range(-4,5):
        sphere(.098*i,-.136,91.289-.014*i*i,.074,.056,.129,lintel,10,6)

def panel(x,y,w,d,material,h=.008,thick=.086):
    q=[(x+w*t,y+d*u) for t,u in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]
    v=[(u,v,here(u,v)+h) for u,v in q]
    mesh(v+[(u,v,z-thick)for u,v,z in v],
         [(0,1,2),(0,2,3),(4,5,1,0),(5,6,2,1),(6,7,3,2),(7,4,0,3)],material)
def approach():
    # Corner heights are read from the final court, including its camber.
    r=Random(145643)
    flags=colours('Fort / limestone path','837663 8F836E 8E806C 938772 807564 7D735F','stone.tread')
    for j in range(7):
        y=11.426+.506*j;x=-12.343
        while x<-8.018:
            w=min(-8.018-x,r.choice((.6,.711,.749,.878,.876,.917)))
            if w<.073:break
            panel(x+w/2,y,w-.009,.494,r.choice(flags),r.uniform(.0082,.012))
            x+=w
    # Tree pit and the uneven slate drain tight to the north elevation.
    a,b=local(-226.24,379.43)
    panel(a,b,1.312,1.372,potting,.011)
    for sign in [-1,1]:
        panel(a+sign*.688,b,.079,1.474,shale,.036)
        panel(a,b+sign*.693,1.291,.066,shale,.037)
    for j in range(48):
        t=r.uniform(-.559,.559);u=r.uniform(-.583,.583)
        if hypot(t,u)<.331:continue
        flora.branch(a+t,b+u,here(a+t,b+u)+.042,r,greens[1:7],r.uniform(.268,.592))
    for x,y in [(-19.843,9.027),(-14.455,9.074),(-5.707,9.215),(-.884,9.063),(.129,8.581),(6.429,9.115)]:
        panel(x,y,.474,.35,rust,.012)
        panel(x,y,.377,.282,iron,.0171)
        for i in range(12):
            panel(x-.166+i*.03,y,.014,.256,lead,.026)
        for i in range(14):
            u=x+r.uniform(-.203,.213);v=y+r.uniform(-.418,-.161)
            h=here(u,v)
            flora.branch(u,v,h+.022,r,greens[3:],r.uniform(.171,.306),i%3==0)
    # Dwarf planting grows out of the edge of the lawn, away from the path.
    from north_street import through
    for a,b,R,n in [(-23.46,-8.616,1.162,43),(-2.11,-12.166,1.81,89),
                    (3.81,-11.49,1.38,73),(15.53,-10.927,2.034,128),(-22.75,6.871,1.42,49)]:
        for i in range(n):
            s=r.random()*tau;t=R*sqrt(r.random())
            x=a+t*cos(s);y=b+t*sin(s)
            z=through(*site(x,y),'grass')
            if z is None:continue
            d=r.uniform(.094,.322)*(1.-.433*t/R)
            for k in range(3):
                v=r.uniform(-.081,.081);u=r.uniform(-.076,.076)
                beam((x,y,z-.028),(x+u,y+v,z+d),.0049,flora.bark,4)
                flora.branch(x+u,y+v,z+d,r,greens[:r.randrange(3,8)],r.uniform(.37,.77))
