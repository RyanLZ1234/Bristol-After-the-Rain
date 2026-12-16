"""Edge of the Cantock's Close cutting and fillets on lower Woodland Road."""
from north_street import *
from north_course import Course,route
from campus_masonry import courses,ash,soot
from wood_side import at,section,pavement,slope,bank
from north_gardens import hedge_piece,instance,plant,leaves
from triangle_joinery import here
import wood_masonry as stone
import kit
def cap(a,b,r):
    x,y,t=a;X,Y,T=b;w=hypot(X-x,Y-y)
    with frame(x,y,0,atan2(Y-y,X-x)):
        g=here(0,-.056)-.189;G=here(w,-.056)-.189
        slope(-.019,w+.016,0,.487,g,G,t-.095,T-.095,r.choice(stone.lime))
        stone.run(.0,w,g,G,t-.093,T-.093,0,r)
        for j in range(ceil(w/.677)):
            h=ceil(w/.677)
            A=t+(T-t)*j/h;B=t+(T-t)*(j+1)/h
            slope(j*w/h+.002,(j+1)*w/h-.002,-.071,.518,A-.106,B-.106,A+.031,B+.031,r.choice(courses))
        # Fill the retained ground behind the free end of the old bank.
        slope(.0,w,.446,1.271,g,G,t-.117,T-.117,leaves[0])
        return t,T

def cutting(r):
    import north_furniture as nf
    from campus_gates import rack
    from wood_side import panel
    c=route('Woodland Road');v=Course([25632248])
    setgroup(TOWN,'Woodland / Cantocks Close boundary')
    # Horizontal bench in the higher terrace turns downslope where the
    # forecourt pinches. The second wall curves around the entrance.
    edge=[(-296.784,209.805,55.767),(-295.499,208.064,55.699),(-293.593,205.099,55.515),
          (-292.327,203.286,55.002),(-291.371,201.991,54.614),(-290.288,200.994,54.537),
          (-289.281,200.493,54.481),(-288.487,200.319,54.428),(-287.47,200.416,54.392),
          (-286.229,200.863,54.338),(-284.831,201.622,54.292),(-282.787,202.982,54.258),
          (-280.505,204.572,54.289),(-278.441,205.833,54.429),(-275.396,207.444,54.594),
          (-273.335,208.386,54.933),(-270.81,209.115,55.233),(-268.666,209.438,55.371)]
    for a,b in zip(edge,edge[1:]):cap(a,b,r)
    with frame(-290.787,201.426,54.138,-.765):
        box(0,-.124,0,1.334,.046,.158,iron)
        bar(0,-.159,0,1.319,.037,.142,white)
        label("CANTOCK'S CLOSE",0,-.181,.004,.098,iron,0,1.236,'Sans')
    with frame(-289.243,199.769,0,-.292):
        g=here(0,0)
        box(0,0,g+.444,1.394,.499,.147,ash[2])
        for x in (-.531,.531):box(x,0,g+.112,.231,.454,.591,ash[3])
        box(0,.211,g+.581,1.389,.115,.327,ash[1])
    # A slim campus map carries different blocks of colour. Only the
    # legible directions are set as text, with no image texture.
    with frame(-287.186,199.462,0,-.123):
        g=here(0,0)
        violet=m('Cantocks / violet','56355B','paint')
        box(0,0,g+1.572,.526,.128,3.206,POST)
        box(0,-.061,g+.224,.533,.074,.461,violet)
        bar(0,-.087,g+1.521,.484,.077,2.095,paper)
        bar(0,-.121,g+2.323,.503,.031,.248,violet)
        label('University of Bristol',0,-.142,g+2.332,.054,white,0,.469,'Sans')
        for t in range(32):
            bar(r.uniform(-.191,.191),-.131,g+r.uniform(1.199,2.10),r.uniform(.018,.096),.019,r.uniform(.037,.151),r.choice([rubble[1],METAL0,ash[3],shop[9]]))
        for j,text in enumerate(("Cantock's Close","Queen's Building",'Woodland Road')):
            with frame(.181,.004,g+2.702+j*.182,-.646 if j==2 else .123):
                box(0,0,0,.986,.127,.161,paper)
                label(text,0,-.072,.006,.069,iron,0,.853,'Sans')
    for s in (7.16,8.321,12.368,14.172,16.121,18.496,20.736,23.112,25.513):
        x,y,z=v.here(s,-3.138)
        if road(x,y):continue
        bollard(x,y,z)
    for s in (184.32,186.59,188.983,193.365,195.851):
        x,y,z=c.here(s,-4.866)
        if not road(x,y):bollard(x,y,z)
    # Rack and bicycle anchors alternate rather than intersect. Omit
    # OSM's dropped kerb and the turning space around the map pedestal.
    for s in (12.769,13.579,14.466,15.441,16.423,17.19):
        x,y,z=v.here(s,-5.424)
        rack(r,x,y,z,v.yaw(s)+pi*.574,False,0)
        if s in (13.579,14.466,16.423):
            x,y,z=v.here(s+.239,-5.361)
            rack(r,x,y,z,v.yaw(s)+pi*.561,True,int(s*21)%7)
    # A two-stage bank of greenery behind the wall.
    for j,(a,b) in enumerate(zip(edge,edge[1:])):
        dx,dy=b[0]-a[0],b[1]-a[1]
        h=hypot(dx,dy)
        hedge_piece((a[0]-.779*dy/h,a[1]+.779*dx/h,a[2]-.23),
                    (b[0]-.779*dy/h,b[1]+.779*dx/h,b[2]-.23),
                    1.019,r.uniform(.512,1.178),r)
    pool={}
    for j in range(68):
        x,y=r.uniform(-292.1,-269.7),r.uniform(201.52,210.21)
        if y<202+.638*(x+287) or x<-290-(y-201)*.547:continue
        w=r.uniform(.863,2.351);key=r.randrange(6)
        instance(pool,key,'Cantocks Close / sloping bed',(x,y,floor_z(x,y)-.081),
                 (w,w*.938,r.uniform(1.263,2.076)),r.uniform(0,tau),lambda:plant(key,r))

def bollard(x,y,z):
    cyl(x,y,z+.361,.062,.974,iron,10,.051)
    for t in (.037,.734,.812):cyl(x,y,z+t,.067,.035,strap if t<.8 else silver,10)
    sphere(x,y,z+.851,.063,.063,.037,iron,9,5)
POST=m('Cantocks / enamel','423C42','metal')
METAL0=m('Cantocks / blue enamel','516D82','metal')


def catchment(r):
    import seam_growth
    from channel_stone import fallen as deposit
    from hill_paving import FIELDS
    c=route('Woodland Road')
    setgroup(TOWN,'Woodland Road / earth at joints')
    for j in range(241):
        s=r.choice([r.uniform(218.,238.4),r.uniform(242.9,306.5),r.uniform(162.,182.3)])
        # Avoid the centre of the entrance openings and the door swing.
        if any(abs(s-X[-1])<.935 for X in __import__('wood_profile').HOUSES):continue
        xyz=at(c,s,r.uniform(6.372,6.447))
        if j%4==0:seam_growth.herb(r,xyz,r.uniform(.38,.966),c.yaw(s))
        seam_growth.drift(r,xyz,c.yaw(s),r.uniform(1.54,2.719),j%2==0)
    kit.flush()
    # Different deposits according to exposure. These are laid on the
    # final cooked flags and setts instead of the bulk terrain beneath.
    for tag,n in ((6,642),(5,262),(4,106)):
        keep=[]
        for j in range(n):
            side=r.choice((-1,1)) if tag==6 else -1 if tag==5 else 1
            s=r.choice((r.gauss(189.,7.636),r.gauss(227.78,6.713),r.gauss(293.,15.41),r.uniform(164.,311.)))
            if not 161<s<311 or 197<s<210 or 249.36<s<256.77 and side>0:continue
            d=4.43+(-r.uniform(.077,.243) if tag==6 else r.choice([r.uniform(.216,.473),r.uniform(.208,1.911),r.uniform(1.697,1.94)]))
            x,y,z=c.here(s,d*side)
            if road(x,y)!=(tag==6) or road(*c.world((s,side*4.571))[:2]):continue
            keep.append((x,y,z,r.random()*tau,r.uniform(.032,.086),r.random()<.532))
        deposit('University hill paving / '+FIELDS[tag][0],('asphalt',)if tag==6 else ('concrete','paving'),keep,1298+tag)
        kit.flush()
def build():
    cutting(Random(23429))
    catchment(Random(77689))
