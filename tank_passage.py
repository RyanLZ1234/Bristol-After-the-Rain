"""Street-level work around the two entrances to Tankard's Close.
The three dropped kerbs, individual Sheffield stands and cars use
actual installed surfaces. They don't depend on the render cameras.
"""
from tank_landing import *
from tank_wall import placard
from walk_objects import stand,streetlamp,stopred,grit
from walk_axis import HALL
from north_street import road_z
from north_domain import street
from mathutils import Euler,Vector
from math import atan,atan2,copysign,sqrt
import kit,streetlife

mats=colours('Tankard / buff tactile','AF966F B49871 B49B7A A9906B B49B74','concrete')
rustred=colours('Tankard / red warning','9B5542 934E3E 985241 914F43 944D39','concrete')
skip=colours('Tankard / mixed recycling','2C5C42 345A46 365C46 316343 346445','paint')
darklid=m('Tankard / worn plastic','282D2A','rubber')
roller=m('Tankard / rolling stock','3B3C37','metal')
depot=m('Tankard / container label','45774E','paint')
scar=m('Tankard / ding','735846','metal')
topcoat=colours('Tankard / black epoxy','2E322E 353A34 393D35 40403B','paint')
coords=[(i*.874+326.91,-3.673 if i<5 else -3.778,.993+i*.069,col) for i,col in enumerate([2,None,4,1,None,3,None,6])]
# Compact cars clear of the western kerb. Keep the U bays and access
# strip empty when the painted space is shorter than the vehicle body.
cars=[(297.417,-3.757,1.087,857),
      (305.89,-3.528,.982,865)]

def landings():
    r=Random(19631)
    setgroup(KERB,'Tankard / tactile inserts')
    for x,y,u,v,side,k in street()['ramps']:
        if k!='tankard':continue
        def position(a,b):
            X=x+a*u-b*side*v;Y=y+a*v+b*side*u
            return X,Y,floor_z(X,Y)
        # Set 24 tiles with 36 domes each. Use four quarter-plates
        # across changes of slope to maintain the clear height of studs.
        for i in range(-2,2):
            for j in (0,1):
                c=(i+.5)*.403;d=.39+j*.403;mat=r.choice(rustred if side>0 else mats)
                for a in (-.199,0.):
                    for b in (-.199,0.):
                        face_pts=[position(c+a+X,d+b+Y) for X,Y in [(0.,0.),(.199,0.),(.199,.199),(0.,.199)]]
                        plate([(X,Y,z+.0095)for X,Y,z in face_pts],.039,mat)
                for da in (-.165,-.099,-.033,.033,.099,.165):
                    for db in (-.165,-.099,-.033,.033,.099,.165):
                        X,Y,z=position(c+da,d+db)
                        cyl(X,Y,z+.0106,.014,.011,mat,8,.011)
def furniture(r):
    streetlife._init()
    c=route('Walk')
    setgroup(KERB,'Tankard / roadside cycle bay  ·  8 stands')
    for s,d,a,col in coords:
        x,y,z=c.here(s,d)
        # The upper yard is paved. This row is on the road and needs
        # none of the extra flag thickness used by the generic stand.
        with frame(0.,0.,-.0077):
            stand(*HALL.local(x,y),c.yaw(s)+a-HALL.a,col)
    setgroup(KERB,'Tankard / lamp columns and sign')
    for s,d in [(310.871,-6.145),(381.839,-5.993)]:
        x,y,z=c.here(s,d)
        with frame(x,y,z,c.yaw(s)):
            streetlamp()
            for h in (2.161,2.509):
                cyl(0,0,h,.069,.037,zincdark,11)
                box(0,-.056,h,.27,.098,.028,steel)
            with frame(0,-.117,0.,-.069):placard(2.337)
    x,y,z=c.here(395.419,-6.038)
    with frame(x,y,z,c.yaw(395.419)+pi/2+.178):
        cyl(0,0,1.358,.036,3.027,tarnished,12)
        cyl(0,0,.076,.065,.259,lead,12)
        beam((0.,.031,2.74),(0.,-.047,2.74),.322,steel,32)
        beam((0.,-.041,2.74),(0.,-.07,2.74),.314,paper,36)
        beam((0.,-.069,2.74),(0.,-.074,2.74),.293,stopred,36)
        bar(0.,-.081,2.74,.446,.013,.1,paper)
        box(0.,-.071,2.266,.588,.069,.184,paper)
        label('No entry',0.,-.119,2.266,.093,iron,0,.533,'Sans')
        for z in (2.23,2.869,2.631):box(0.,.057,z,.387,.051,.034,lead)

def bin_bay(r):
    # One covered green waste container at the end of the box; keep the
    # red drop to the shutter clear. The top falls toward the road.
    setgroup(KERB,'Tankard / mixed recycling')
    c=route('Walk');s=346.43;d=-4.087
    x,y,z=c.here(s,d);a=c.yaw(s)
    A=Edge((x,y),(x+cos(a),y+sin(a)))
    with frame(x,y,z,a):
        for u in (-.931,.93):
            for v in (-.526,.526):
                q=road_z(*A.point(u,-v))
                if q is None:raise ValueError(('skip',u,v))
                box(u,v,.214,.131,.129,.269,lead)
                beam((u,v-.053,q-z+.088),(u,v+.053,q-z+.088),.094,darklid,14)
                beam((u,v-.056,q-z+.088),(u,v+.056,q-z+.088),.04,steel,11)
                box(u,v,.183,.218,.171,.043,tarnished)
        box(0.,0.,.826,2.183,1.444,1.163,skip[0])
        for v in (-1.,1.):
            y=v*.712
            for h in (.319,1.337):box(0,y,h,2.244,.153,.113,skip[2])
            for k in range(5):
                u=-1.036+k*.515
                bar(u,y,.793,.093,.121,1.03,r.choice(skip))
            for i in range(72):
                u=r.uniform(-1.064,1.081);h=r.choice([.35,1.382])+r.uniform(-.062,.017)
                bar(u,v*.788,h,r.uniform(.013,.081),.009,r.uniform(.005,.022),scar if i%3 else lead)
            box(0.,y*1.096,.913,.887,.087,.493,paper)
            with frame(0.,y*1.161,.913,pi if v>0. else 0.):
                box(0.,-.008,.114,.856,.009,.199,depot)
                label('MIXED RECYCLING',0,-.018,.108,.089,paper,0,.763,'Sans')
                label('Paper   Card   Plastics',0.,-.014,-.053,.056,iron,0,.728,'Sans')
                label('Cans   Tins   Foil',0.,-.014,-.141,.049,iron,0,.603,'Sans')
        for u in (-1.,1.):
            box(u*1.117,0.,.831,.107,1.494,1.164,skip[2])
            box(u*1.175,-.011,.838,.104,.659,.221,skip[0])
            box(u*1.181,-.011,.838,.112,.539,.124,darklid)
            face([(u*1.159,y,h) for y,h in [(-.738,1.392),(.737,1.39),(.75,1.742),(-.344,1.553)]],skip[3])
        for i in (-1.,1.):
            with frame(i*.569,0.,1.543,0.,0.,.181):
                box(0.,0.,.048,1.138,1.616,.094,darklid)
                for u in np.arange(-.432,.479,.188):
                    box(u,0.,.088,.101,1.528,.072,r.choice(topcoat))
                box(0.,-.763,.076,.688,.089,.078,roller)
                for v in (-.46,.46):box(v,.776,.036,.14,.214,.143,lead)
        beam((-1.217,.776,1.721),(1.222,.776,1.721),.035,steel,10)


def flyparking(placements=cars,site="Tankard",axis=None):
    # Station along a curved bay is measured on the road centre. Tyre
    # heights are solved after the vehicle has been rotated into its bay.
    from vehicles import wheel_layout,vehicle
    c=axis if axis is not None else route('Walk')
    for s,d,a,index in placements:
        x,y,_=c.world((s,d))
        yaw=c.yaw(s)+a
        l,h,w,t=wheel_layout('car',index)
        track=w-.046-.295*t
        contact=[(q,side*track)for q in [l,h]for side in (-1.,1.)]
        slope=roll=0.
        for k in range(4):
            basis=Euler((roll,-atan(slope),yaw),'XYZ').to_matrix()
            probes=[basis@Vector((q,v,0)) for q,v in contact]
            hs=[road_z(x+q.x,y+q.y) for q in probes]
            if any(u is None for u in hs):raise ValueError(('tyre off road',s,hs))
            M=np.array([[1.,q.x,q.y]for q in probes])
            z,dx,dy=np.linalg.lstsq(M,np.array(hs),rcond=None)[0]
            slope=dx*cos(yaw)+dy*sin(yaw)
            roll=atan((dy*cos(yaw)-dx*sin(yaw))/sqrt(1.+slope*slope))
        travel={(int(q>0),int(copysign(1,v))):float(H-z-p.z)for (q,v),p,H in zip(contact,probes,hs)}
        if max(map(abs,travel.values()))>.06:raise ValueError(('camber',s,travel))
        vehicle(x,y,z+.009,yaw,'car',index,float(slope),roll,travel)
        print(site+' car',index,round(slope,4),round(roll,4),round(max(map(abs,travel.values())),4))
def litter(r):
    setgroup(KERB,'Tankard / gutter leaves and sediment')
    c=route('Walk')
    for side in (-1,1):
        for j in range(129):
            hub=r.uniform(251.9,399.52)
            if abs(hub-CROSS)<.953 or abs(hub-336.)<1.271:continue
            for i in range(r.randrange(9,37)):
                s=hub+r.gauss(.0,.583)
                d=side*(offset(s,side)-.055-r.random()**2*(.472 if side<0 else .356))
                x,y,h=c.world((s,d));z=road_z(x,y)
                if z is None:continue
                z+=.009 if offset(s,side)-abs(d)<.276 else .002
                if i%5 in (0,1,2):leaf(x,y,z,r,length=r.uniform(.032,.123))
                else:sphere(x,y,z-.002,r.uniform(.004,.016),r.uniform(.006,.028),r.uniform(.003,.009),r.choice(grit),5,3)
    # Dark flecks, wrappers and short tufts collect at the outer end of
    # the ramp. The slatted bridge and the red tactile queue stay clear.
    for j in range(742):
        s=r.uniform(311.677,396.83)
        if 333.46<s<346.67 or 355.611<s<375.52:continue
        d=offset(s,1)+1.512+r.random()*.181
        x,y,t=c.world((s,d))
        z=floor_z(x,y)
        if abs(z-t)>.316:continue
        if r.random()<.72:leaf(x,y,z+.01,r)
        else:
            for k in range(6):
                a=r.uniform(-.076,.067)
                face([(x,y,z-.017),(x+.006,y,z-.018),(x+a,y+.664*a,z+r.uniform(.037,.137))],r.choice(grit))

def castings(r):
    # Gully lids observed at bays 18 and U46. Each frame follows its
    # own four corners even on the transition between the two cambers.
    setgroup(KERB,'Tankard / set-in covers')
    c=route('Walk')
    for s,d,a,l,w in [(302.33,-3.416,.517,.698,.701),(376.55,-3.841,-.183,.652,.691),
                        (284.558,-3.162,.122,.447,.556),(330.831,.641,.097,.482,.638)]:
        x,y,t=c.world((s,d));angle=c.yaw(s)+a
        e=Edge((x,y),(x+cos(angle),y+sin(angle)))
        def level(u,v):return road_z(*e.point(u,v))+.006
        with frame(*e.place()):
            rect(-l*.5,l*.5,-w*.5,w*.5,level,.044,pitch)
            for q in (-1,1):
                for sign in (-1,1):
                    i=q*(l*.5-.035);j=sign*(w*.5-.035)
                    cyl(i,-j,level(i,j)+.002,.012,.011,tarnished,7)
                for k in range(3):
                    t=(k-1)*.054
                    i=q*(l*.5-.044)
                    box(i,-t,level(i,t)+.002,.016,.033,.008,iron)
            for side in (-1,1):
                a,b=(-.5*l+.059,-.006) if side<0 else (.006,.5*l-.059)
                rect(a,b,-.5*w+.054,.5*w-.054,lambda i,j:level(i,j)+.001,.042,roller)
                for dx in np.linspace(a+.028,b-.028,5):
                    for j,u in enumerate(np.linspace(-.5*w+.068,.5*w-.068,12)):
                        if j in (5,6) and abs(dx)<.124:continue
                        dy=.014 if j%2 else -.014
                        beam((dx-.014,-u+dy,level(dx-.014,u-dy)+.001),
                             (dx+.014,-u-dy,level(dx+.014,u+dy)+.001),.0043,lead,6)
def streets():
    r=Random(81947)
    landings();furniture(r);bin_bay(r);castings(r);litter(r)
    flyparking()
def build():
    import tank_stairs,tank_green,tank_court,tank_wall
    tank_stairs.build()
    tank_green.build()
    tank_court.build()
    tank_wall.build()
    streets()
