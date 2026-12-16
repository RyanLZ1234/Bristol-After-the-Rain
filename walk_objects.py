"""Street hardware outside the Engineering ranges. Sympathetic winter
condition. Tree pits and physical joints share the same axes in walk_prep.
"""
from walk_axis import *
from tyndall_ground import *
from walk_leaves import sprig,stems,frost
from north_course import route
from north_gardens import bark,fallen
from north_street import road_z
import streetlife
metalgreen=m('University / iron guard','284031','iron')
deep=m('University / ash','5B4F3E','soil')
slateblue=m('University / blue route','224E8A','paint')
stopred=m('University / rim','A23332','paint')
scraps=colours('University / decaying leaves','684428 67452B 70412A 8F512E 966438 61532B 785830 BE8D46 94734C','windfall')
grit=colours('University / grit','6A5A49 7C684A 806851 735B3A 504232 645643','concrete')
conduit=m('University / drawn conduit','70685C','metal')
ironmat=m('University / steel fence','484B4A','iron')
skipred=m('University / skip','8E3430','paint')
token=m('University / worn black','252622','paint')
def streetlamp():
    for z,h,s in [(.537,1.337,.086),(2.779,3.364,.057),(4.371,.217,.099),(.093,.224,.127)]:
        cyl(0,0,z,s,h,lead,12)
    for side in (-1,1):
        beam((0,0,4.34),(side*.238,0,4.849),.032,lead)
        beam((side*.238,0,4.849),(side*.247,0,5.051),.03,lead)
    for z,r,h,col in [(4.944,.226,.091,paper),(5.039,.321,.103,zincdark),(5.134,.089,.061,midnight)]:
        cyl(0,0,z,r,h,col,12,r*.72)
    bar(0,-.063,1.571,.087,.009,.184,white)

def leaf(x,y,z,r,shades=scraps,length=None):
    a=r.random()*tau
    u=cos(a);v=sin(a);l=length or r.uniform(.039,.129);w=l*r.uniform(.227,.462)
    bend=r.uniform(-.18,.21)
    pts=[]
    for t,q,g in [(0,0,.044),(.27,-.49,.031),(.47,-1,.077),(.577,-.614,.053),(.823,-.742,.095),
                  (.731,-.281,.024),(1,0,.083),(.744,.261,.071),(.769,.588,.069),(.565,.683,.037),
                  (.468,.961,.057),(.322,.332,.033),(.5,0,.012)]:
        pts.append((x+u*t*l-v*w*q,y+v*t*l+u*w*q,z+l*g+w*q*bend))
    mesh(pts,[(i,(i+1)%12,12) for i in range(12)],r.choice(shades))
def pit(a,b,w,r):
    x,y=HALL.point(a,b);z=floor_z(x,y)
    h=w*.5
    def bed(s,d):return floor_z(*HALL.point(a+s,b+d))
    with frame(x,y,0,HALL.a):
        # Each fan is seated independently on the slope under the tree.
        p0=(0,0,z+.021)
        for sign in [-1,1]:
            for k in (0,1):
                def edgept(u,v):return (u,v) if k else (v,u)
                for j in range(4):
                    p=sign*h
                    l=(-.5+j*.25)*w;u=l+w*.25
                    c,d=edgept(l,p);e,f=edgept(u,p)
                    plate([p0,(c,-d,bed(c,d)+.018),(e,-f,bed(e,f)+.018)],.039,deep)
                    pts=[edgept(m,n) for m,n in ((l,p),(u,p),(u,p-.061*sign),(l,p-.061*sign))]
                    plate([(s,-v,bed(s,v)+.031)for s,v in pts],.098,r.choice(wet))
        for j in range(470):
            dx=r.uniform(-h+.05,h-.05);dy=r.uniform(-h+.05,h-.05)
            level=bed(dx,dy)
            if j%6==0:leaf(dx,-dy,level+.029,r)
            elif j%5==0:
                for k in range(4):
                    v=r.uniform(-.03,.03)
                    face([(dx,-dy,level+.016),(dx+.005,-dy+.004,level+.012),(dx+v,-dy-.019,level+r.uniform(.049,.136))],r.choice(frost))
            else:
                box(dx,-dy,level+.023,r.uniform(.015,.071),r.uniform(.012,.043),r.uniform(.005,.027),r.choice(grit),r.random()*pi)
        if a>0:
            for j in range(12):
                t=j*tau/12;x=.254*cos(t);y=.254*sin(t)
                cyl(x,y,z+.883,.0085,2.04,metalgreen,6)
                if j%3==0:box(x,y,z+.853,.039,.035,2.119,metalgreen)
                for dz in (.127,.716,1.566,1.894):
                    beam((x,y,z+dz),(.254*cos(t+tau/12),.254*sin(t+tau/12),z+dz),.013,metalgreen,6)
            for i in [-1,1]:
                cyl(i*.201,.045,z+.81,.037,1.814,bark,7)
                beam((0,.045,z+1.62),(i*.201,.045,z+1.62),.027,strap)
def stand(u,v,a,colour):
    # Pitch the entire cycle and stand together about the two tyre contacts.
    yaw=HALL.a+a
    x,y=HALL.point(u,v)
    if colour is not None:
        l=.521
        h1,h2=[floor_z(x+t*cos(yaw),y+t*sin(yaw))+.0077 for t in (-l,l)]
        angle=atan2(h1-h2,l*2)
        z=(h1+h2)*.5+.008
        with frame(x,y,z,yaw,angle):streetlife._bike(colour)
    else:
        z=floor_z(x,y)+.007
        with frame(x,y,z,yaw):
            for s in (-1,1):
                cyl(s*.384,0,.313,.025,.756,stainless,10)
                beam((s*.384,0,.678),(s*.298,0,.771),.027,stainless)
                h=floor_z(x+s*.384*cos(yaw),y+s*.384*sin(yaw))
                cyl(s*.384,0,h-z+.014,.058,.042,iron,10)
            beam((-.301,0,.771),(.301,0,.771),.026,stainless)

def bicycle_stands():
    streetlife._init()
    for u,v,angle,c in ((4.845,1.058,1.519,1),(5.824,1.078,1.61,6),(6.791,1.094,1.566,None),
                        (21.757,2.956,1.603,None),(22.722,2.982,1.503,4),(23.684,2.953,1.542,None),
                        (-25.961,2.99,1.507,None),(-26.935,2.994,1.653,3)):
        stand(u,v,angle,c)
    setgroup(KERB,'University Walk / west well cycle line')
    # Six places centred on the surveyed stand. A tyre must be on the
    # pedestrian side of the coping even when the handlebars are turned.
    for t in [(16.063,2.473,-.229,2),(17.956,2.509,-.264,4),(19.91,2.572,-.381,0)]:
        stand(*t)

def posts(s,d,r):
    c=route('Walk');x,y,z=c.here(s,d)
    with frame(x,y,z,c.yaw(s)):
        box(0,0,.028,.187,.182,.066,pewter)
        box(.013,0,.073,.146,.134,.101,lead)
        cyl(0,0,.549,.051,1.06,midnight,12)
        for h in (.257,.831):cyl(0,0,h,.052,.197,paper,12)
        cyl(0,0,1.084,.055,.054,token,12,.033)
        for k in range(11):
            t=r.random()*tau;v=r.uniform(.077,.156)
            leaf(v*cos(t),v*sin(t),.012,r)
def signs():
    # Position upstream of Source, facing one-way traffic.
    s=222.434;d=3.183;c=route('Walk')
    x,y,z=c.here(s,d)
    with frame(x,y,z,c.yaw(s)-pi/2):
        cyl(0,0,1.499,.037,3.282,zinc,10)
        cyl(0,0,.069,.061,.238,lead,8)
        for h,rad,off,metal in [(2.873,.338,0,lead),(2.873,.323,-.044,stopred),(2.873,.244,-.064,paper)]:
            beam((0,off,h),(0,off-.039,h),rad,metal,36)
        label('10',0,-.129,2.857,.379,midnight,0,.426,'Sans')
        box(0,-.041,2.237,.519,.053,.514,paper)
        box(0,-.074,2.237,.479,.026,.473,slateblue)
        bar(0,-.092,2.183,.064,.024,.252,paper)
        face([(-.108,-.111,2.281),(.103,-.111,2.281),(0,-.111,2.406)],paper)
        for sign in [-1,1]:
            for h in (2.173,2.843):box(0,.023,h,.413,.041,.037,lead)
    # Engineering society board attached to the railing, not across a pane.
    with frame(*HALL.place()):
        x=10.137;z=floor_z(*HALL.point(x,2.181))+.771
        bar(x,-1.917,z,1.899,.019,.569,wine)
        label('QUEEN’S BUILDING',x,-1.942,z+.131,.078,paper,0,1.571,'Sans')
        label('F.101',x,-1.942,z-.046,.182,paper,0,1.311,'Sans')
        for dx in (-.904,.904):
            for v in (-.227,.227):
                beam((x+dx,-1.96,z+v),(x+dx,-1.862,z+v),.012,iron)
        # Extra slender campus lamps on this side of the carriageway.
        for xx,dd in [(20.857,4.721),(-27.276,7.168)]:
            with frame(xx,-dd,floor_z(*HALL.point(xx,dd))):streetlamp()


def gutters(r):
    c=route('Walk')
    # Sediment gathers on the low side of drains, with occasional clean kerbs.
    for side in [-1,1]:
        for j in range(86):
            s0=r.uniform(129.83,262.172)
            if 128<s0<152 and side>0:continue
            for k in range(r.randrange(3,34)):
                s=s0+r.gauss(0,.63)
                width=c.at(s)[5]-(setback(s) if side>0 else 0)
                d=side*(width-r.uniform(.057,.194)-abs(r.gauss(0,.092)))
                x,y,z=c.world((s,d));z=road_z(x,y)
                if z is None:continue
                if k%6==0:
                    box(x,y,z+.001,.036,.018,.012,r.choice(grit),r.random()*pi)
                else:
                    leaf(x,y,z+r.uniform(.004,.01),r)
def build():
    r=Random(57312)
    setgroup(KERB,'University Walk / square pits on the side slopes')
    for a,b,w in PITS:pit(a,b,w,r)
    setgroup(KERB,'University Walk / stands on the plinth')
    bicycle_stands()
    setgroup(KERB,'University Walk / lamps and traffic signs')
    signs()
    setgroup(KERB,'University Walk / delivery yard')
    loading()
    for s,d in [(137.8,2.688),(140.6,2.67),(143.59,2.687),(146.31,2.684),(140.638,5.3)]:
        posts(s,d,r)
    setgroup(KERB,'University Walk / litter against the kerbs')
    gutters(r)
    plinths()


def loading():
    """Open builder's container and a smaller wheeled bin. Estimate the
    two local falls from the apron instead of sitting them on a level box.
    """
    r=Random(8472)
    def support(x,d,rot):
        a,b=RIGHT_FRONT.point(x,d)
        yaw=RIGHT_FRONT.a+rot
        u,v=cos(yaw),sin(yaw)
        def q(t,n):return floor_z(a+t*u-n*v,b+t*v+n*u)
        pitch=atan2(q(-.71,0)-q(.71,0),1.42)
        roll=atan2(q(0,.484)-q(0,-.484),.968)
        return frame(a,b,q(0,0)-.005,yaw,pitch,roll)
    with support(27.892,-1.712,1.559):
        ore=colours('University / skip sides','9D3929 962F2B 93302D 8E3A2F 8E3629','paint')
        patina=colours('University / bare metal','74432F 67452F 532E21 814231','metal')
        corners=[(-1.533,.831),(-.884,.071),(.956,.071),(1.238,1.137),(-.899,1.137)]
        for s in [-1,1]:
            y=.748*s
            face([(x,y,z) for x,z in corners],skipred)
            face([(x,y*.982,z)for x,z in corners],patina[2])
            for (x,z),(X,Z) in zip(corners,corners[1:]+corners[:1]):
                beam((x,y,z),(X,y,Z),.039,r.choice(ore),6)
            for x in (-.712,.733):
                bar(x,.761*s,.604,.084,.087,1.039,ore[2])
                beam((x,.738*s,.68),(x,.842*s,.68),.064,patina[1],10)
                beam((x,.813*s,.68),(x,.853*s,.68),.078,zinc,10)
                box(x,.816*s,.858,.082,.009,.198,white)
            for i in range(21):
                x=r.uniform(-.847,.807)
                z=r.uniform(.084,1.063)
                bar(x,.751*s,z,r.uniform(.011,.068),.009,r.uniform(.006,.019),r.choice(patina))
            box(0,.751*s,.611,.793,.023,.32,ore[1])
            for j in range(3):bar(0,.765*s,.697-j*.089,.466-.058*j,.021,.032,white)
            box(0,.442*s,.053,1.914,.114,.118,patina[1])
        for j in (0,1,2):
            x,z=corners[j];X,Z=corners[j+1]
            face([(x,-.75,z),(x,.75,z),(X,.75,Z),(X,-.75,Z)],skipred)
            for sign in (-1,1):
                beam((x,.541*sign,z),(X,.541*sign,Z),.031,ore[2],6)
        for x,z in [corners[0],corners[3]]:
            beam((x,-.761,z),(x,.761,z),.053,ore[3],6)
            for y in (.585,-.585):bar(x-.043,y,z,.046,.186,.099,paper)
        for i in range(29):
            x=r.uniform(-.8,.591);y=r.uniform(-.546,.535)
            box(x,y,r.uniform(.177,.684),r.uniform(.102,.434),.299,r.uniform(.133,.311),r.choice(grit),r.random()*1.73)
    with support(27.716,-4.173,1.689):
        box(0,0,.629,1.131,.824,.907,metalgreen)
        for s in [-1,1]:
            for t in (-1,1):
                beam((s*.411,t*.297,.09),(s*.411,t*.374,.09),.095,midnight,10)
                bar(s*.415,t*.329,.169,.062,.059,.173,lead)
            bar(.561*s,0,.591,.046,.843,.766,metalgreen)
            beam((s*.616,-.351,.771),(s*.616,.341,.771),.029,lead)
        bar(0,0,1.091,1.257,.911,.134,metalgreen)
        bar(0,0,1.159,1.073,.741,.049,metalgreen)
        bar(0,-.419,.767,.51,.043,.256,paper)
        for k in range(4):bar(0,-.449,.833-k*.043,.345,.018,.017,metalgreen)
    # Linear canopy lamp with two wire drops, seated under the lip.
    with frame(*WORKS.place()):
        x=WORKS.w*.5
        for s in [-1,1]:
            bar(x+s*.876,-1.517,73.137,.304,.158,.098,lead)
            beam((x+s*.822,-1.557,73.08),(x+s*.822,-1.647,72.873),.009,strap,6)
        bar(x,-1.637,72.867,2.054,.169,.095,silver)
        bar(x,-1.644,72.804,1.972,.138,.046,paper)


jointstone=colours('University / joint at the foot','544D42 726553 66594B 615346 6F6359','concrete')
shaded=colours('University / splashback','765845 745646 705842 72513E 735540','brick.walk')
patch=colours('University / local replacement','8D6550 886551 754F3C 876045','brick.walk')
def toe_line(axis,a,b,r,d=0,brick=True):
    """Separate the thin repair fillet from the rising splash zone. The
    upper edge follows the paving rather than one AOD across both wings.
    """
    if b<=a:return
    def base(x):return floor_z(*axis.point(x,d+.047))
    with frame(*axis.place()):
        n=ceil((b-a)/.264)
        top=.18
        for j in range(n):
            x=a+(b-a)*j/n;X=a+(b-a)*(j+1)/n
            lo=base(x);hi=base(X)
            width=r.uniform(.025,.076)
            if brick:
                tip=.164+.093*sin(.89*X)+.027*cos(X*3.14)+r.uniform(-.027,.069)
                # Shallow stepped tide line breaks on bed joints.
                end=lo+top;new=hi+tip
                face([(x,-d-.003,lo-.081),(X,-d-.003,hi-.081),(X,-d-.003,new),
                     (x+.143,-d-.003,new-.013),(x+.126,-d-.003,end),(x,-d-.003,end)],
                     r.choice(shaded))
                top=tip
                if r.random()<.112:
                    z=lo+r.uniform(.18,.278)
                    bar(x+.115,-d-.008,z,.198,.019,.06,r.choice(patch))
            # Mortar repair against the wall, pitted asphalt against the edge.
            if r.random()<.072:continue
            plate([(x,-d,lo+.042),(X,-d,hi+.036),(X,-d-width,hi+.012),
                   (x,-d-width*.886,lo+.012)],.049,r.choice(jointstone))
            if r.random()>.316:continue
            for k in range(r.randint(2,9)):
                xx=x+r.random()*.178;vv=d+r.uniform(.039,.211)
                level=floor_z(*axis.point(xx,vv))
                if r.random()<.34:
                    leaf(xx,-vv,level+.013,r,length=r.uniform(.034,.094))
                else:box(xx,-vv,level+.011,.014,.011,.009,r.choice(grit),r.random()*pi)
                if k==0 and r.random()<.341:
                    for turn in range(11):
                        yaw=r.random()*tau
                        l=r.uniform(.024,.09);w=.003
                        bend=l*r.uniform(.316,.806)
                        face([(xx,-vv,level+.005),(xx+w,-vv+.006,level+.004),
                              (xx+l*sin(yaw),-vv+l*cos(yaw),level+bend)],r.choice(frost))
def plinths():
    r=Random(9412)
    setgroup(KERB,'University Walk / patched wall beds')
    west=Edge((-268.475,295.849),(-280.107,287.414))
    for axis,a,b in [(LEFT_FRONT,.012,LEFT_FRONT.w), (west,.016,west.w-.01),
                     (RIGHT_FRONT,.086,.817),(RIGHT_FRONT,25.419,RIGHT_FRONT.w-.005),
                     (Edge((-195.797,269.37),(-190.824,264.09)),.002,5.161)]:
        toe_line(axis,a,b,r)
    for axis,a,b,d in [(RIGHT_FRONT,.822,25.34,.842),
                        (HALL,-29.3,-8.09,2.019),(HALL,7.773,28.299,2.019)]:
        toe_line(axis,a,b,r,d,False)
    for axis,a in [(LEFT_FRONT,5.273),(LEFT_FRONT,15.94),(LEFT_FRONT,21.056),(west,6.798)]:
        h=floor_z(*axis.point(a,.065))+.373
        with frame(*axis.place()):
            bar(a,-.028,h,.317,.078,.192,jointstone[1])
            bar(a,-.069,h,.283,.036,.158,midnight)
            for j in range(6):bar(a,-.091,h-.058+.023*j,.281,.029,.009,strap)
            for sign in (-1,1):bar(a+sign*.119,-.093,h,.013,.026,.154,lead)
