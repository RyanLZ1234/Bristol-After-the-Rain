"""Park Street, Bristol. Two signed iron fronts, abutments and lower road.
Origin and datum match the deck cut in land.npz. +x uphill, +y to City Hall.
The repeating openwork is geometry. The recording notes are in road_markings.txt.
"""
from kit import *
import kit
import bridge_grade as g
import streetlife as st
from random import Random
COLL='02  /  Frogmore crossing'
WALK='Frogmore  /  Walkable levels'
def group(name):setgroup(COLL,'Viaduct  /  '+name)
def M(n,c,k):return mat('Viaduct  /  '+n,c,k)
def palette():
    global iron,rib,rust,salt,ink,ash,slab,creme,rubble,joint,split,coping,moss,glass,ochre,white
    iron=M('black linseed paint','20272A','iron')
    rib=M('chilled grey edges','424744','metal')
    rust=M('water beneath flanges','683D2A','rust')
    salt=M('pale green ornaments','94A79A','paint')
    ink=M('dark reveals','1F2021','rubber')
    ash=M('darkened ashlar','998E77','stone.soiled')
    slab=M('cleaned Bath stone','B6AA93','stone.ashlar')
    creme=M('weathered ivory','D5CDB7','paint')
    rubble=M('Pennant rubble','928671','stone.pennant')
    joint=M('dark lime bed','827966','stone.pennant')
    split=[M('pennant '+str(i),c,'stone.split') for i,c in enumerate(['7E7260','776D5B','8F836F','726956','897C67','645C4E'])]
    coping=M('coped stone','887E6D','stone.leached')
    moss=M('green waterline','626444','stone.split')
    glass=M('basement glass','46514F','plate.glass')
    ochre=M('alloy collars','917241','metal')
    white=M('painted notices','D8D5C9','paint')
def line(a,b,w,h,m):
    x,y,z=[(u+v)*.5 for u,v in zip(a,b)]
    dx,dy,dz=[v-u for u,v in zip(a,b)]
    L=dist(a,b)
    if L>.001:
        with frame(x,y,z,atan2(dy,dx),-atan2(dz,hypot(dx,dy))):
            box(0,0,0,L,w,h,m)
def stone(x,y,z,w,d,h,m,chip=.014):
    """Eight small splayed faces around an unevenly dressed front."""
    a=w*.5;u=h*.5;v=d*.5
    c=min(chip,a*.24,u*.24,d*.45)
    def ring(g,t):
        b=a-g;r=u-g;e=c*.68
        return [(x+j,y+t,z+k) for j,k in ((-b,-r+e),(-b+e,-r),(b-e,-r),(b,-r+e),(b,r-e),(b-e,r),(-b+e,r),(-b,r-e))]
    vv=ring(c,-v)+ring(0,-v+c)+ring(0,v)
    mesh(vv,[tuple(range(8)),tuple(reversed(range(16,24)))]+[(i+o,i+8+o,(i+1)%8+8+o,(i+1)%8+o)for o in (0,8)for i in range(8)],m)
def masonry(x1,x2,y,z1,z2,n,seed,depth=.106,w=.57,stones=None):
    """Rubble skin with independent bond, recessed beds and occasional repairs."""
    rr=Random(seed);stones=stones or split
    h=(z2-z1)/n
    for j in range(n):
        a=x1
        while a<x2-.01:
            b=min(x2,a+w*(.55 if a==x1 and j%2 else rr.uniform(.664,1.324)))
            if x2-b<w*.39:b=x2
            dx=rr.uniform(.012,.029)
            stone((a+b)/2,y+depth*.5-dx,z1+(j+.5)*h,b-a-.012,depth,h-.013,
                  rr.choice(stones),rr.uniform(.008,.021))
            a=b
def hoop(cx,y,z,r,t,w,m,n=24):
    """Closed radiused annulus. +y is the depth of the moulding."""
    verts=[];faces=[]
    for ri,dy in ((r-t+.006,-w),(r+t-.006,-w),(r+t,-w+.009),
                  (r+t,w-.009),(r+t-.006,w),(r-t+.006,w),(r-t,w-.009),(r-t,-w+.009)):
        verts.extend((cx+ri*cos(tau*u/n),y+dy,z+ri*sin(tau*u/n)) for u in range(n))
    for j in range(8):
        a=j*n;b=((j+1)%8)*n
        for u in range(n):
            v=(u+1)%n
            faces.append((a+u,b+u,b+v,a+v))
    mesh(verts,faces,m)
def iron_panel(pitch):
    """Between two standards, four intersecting rings and two diamond bands."""
    box(0,0,.07,pitch,.165,.14,iron)
    for h,w,d,m in ((.154,.166,.035,rib),(.197,.119,.042,iron),(.316,.126,.054,iron),
                     (.346,.14,.025,rib),(.909,.132,.047,iron),(.941,.15,.027,rib),
                     (1.067,.131,.052,iron),(1.111,.16,.042,iron),(1.143,.145,.02,rib)):
        box(0,0,h,pitch,w,d,m)
    beam((-pitch*.5,0,1.162),(pitch*.5,0,1.162),.053,iron,12)
    R=.267;w=(pitch-.166-2*R)/3
    for j in range(4):
        x=(j-1.5)*w
        hoop(x,0,.625,R,.028,.043,iron)
        for s in (-1,1):
            box(x+.047*s,0,.625+.267*s,.129,.081,.032,iron)
    for h in (.251,1.004):
        n=13
        for k in range(n):
            x=(k+.5-n/2)*(pitch-.124)/n
            for j in (-1,1):
                a=.5*(pitch-.124)/n
                beam((x-a,0,h-.046*j),(x+a,0,h+.046*j),.0129,iron,5)
def standard(x):
    box(x,0,.583,.116,.156,1.166,iron)
    for z,h,w in ((.061,.122,.178),(.148,.031,.171),(.193,.041,.157),(.922,.046,.144),
                    (1.021,.063,.16),(1.132,.089,.172),(1.201,.033,.152)):
        box(x,0,z,w,w+.034,h,rib if z in (.148,1.201) else iron)
    sphere(x,0,1.209,.073,.083,.062,iron,12,6)
    # Two painted interlacing strands on both sides of the standard.
    for j in (-1,1):
        y=.083*j
        for i in (-1,1):
            pts=[(x+i*.024*cos(pi*k/2),y,.205+k*.0203) for k in range(37)]
            st._chain(pts,.0066,salt,5)
        for k in range(9):box(x,y,.246+k*.081,.013,.013,.017,creme)
        y=.107*j
        for k in range(6):
            a=tau*k/6
            sphere(x+.031*cos(a),y,1.055+.031*sin(a),.017,.009,.018,creme,7,4)
        sphere(x,y,1.055,.016,.013,.016,ochre,7,4)
def frontage(y,west):
    group(('City Hall' if west else 'Park House')+' • seven cast panels')
    a=g.lower(y)+.042;b=g.upper(y)-.113
    if west:b=min(35.263,b)
    pitch=(b-a)/7
    with frame((a+b)*.5,y,g.street((a+b)*.5)-.009,0,-atan(.027516)):
        box(0,0,-.028,b-a,.334,.105,rib)
        for i in range(7):
            with frame((i-3)*pitch,0,0):iron_panel(pitch+.002)
        for i in range(8):standard((i-3.5)*pitch)
    for x in ([a-.46] if west else [a-.34,b+.602]):
        w=.898 if west else (1.187 if x>b else .701)
        d=.803 if west else .848
        z=g.street(x)
        group(('Limestone' if west else 'Pennant')+' • terminal pier %.1f'%x)
        box(x,y,z+.49,w-.042,d-.039,1.407,slab if west else rubble)
        for j in (0,1):
            with frame(x,y,z,j*pi):
                masonry(-w/2,w/2,-d*.5,0,1.201,4 if west else 6,378+j,.078,.572 if not west else 1.81,[slab,ash,slab] if west else split)
        for h,t,extra in ((-.012,.166,.066),(.096,.045,.039),(1.121,.106,.041),(1.194,.06,.073),(1.275,.121,.142)):
            box(x,y,z+h,w+extra,d+extra,t,(slab if west else coping) if h>1 else (ash if west else rubble))
        if not west:box(x,y,z+1.341,w+.059,d+.052,.017,moss)
def pocket(x,w,floor,crown):
    # Segmental headings with true reveals. Interior skips a block course at
    # the impost and recedes to the blind back of the original abutment.
    spring=crown-.344
    box(x,.369,(floor+crown)*.5,w,.129,crown-floor,joint)
    r=w*.5
    for j in (-1,1):
        box(x+j*(r-.051),.167,(floor+spring)*.5,.111,.373,spring-floor,rubble)
        stone(x+j*(r-.042),-.009,spring-.028,.186,.152,.143,split[0],.011)
    n=11
    def pt(t,q=0):
        a=-1.122+2.244*t
        return x+(r/sin(1.122)+q)*sin(a),spring+(.615+q)*cos(a)-.615*cos(1.122)
    for i in range(n):
        a=i/n;b=(i+1)/n
        verts=[]
        for y in (-.057,.339):
            verts.extend((xx,y,zz) for xx,zz in (pt(a),pt(b),pt(b,.217),pt(a,.217)))
        # Both flanks and soffit remain visible at eye level.
        hull(verts,split[(i*5+int(x+22))%6])
        p,q=pt(a,.206),pt(b,.206)
        hull([(xx,y,zz) for y in (-.024,.348) for xx,zz in (p,q,(q[0],17.912),(p[0],17.912))],rubble)
def hull(v,m):
    mesh(v,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m)
def abutment(up):
    group(('North' if up else 'South')+' • blind arcades')
    x=g.upper(0) if up else g.lower(0)
    m=-.112 if up else -.078
    k=-1 if up else 1
    yaw=atan2(k,m*k)
    W=18.05*hypot(1,m)
    with frame(x,0,0,yaw):
        # The old block went across one pavement. Set back the core and
        # divide its street face into recessed bays.
        behind=6.94 if up else 10.21
        box(0,.49+behind*.5,14.548,W,behind,6.414,rubble)
        box(0,.42,14.636,W,.159,6.383,rubble)
        span=2.058
        for i in range(7):
            u=(i-3)*span
            h=g.lane(x+u*cos(yaw),u*sin(yaw))
            pocket(u,1.569,h+.743,16.878)
            # Continuous footing with a chamfered drip at the shoulder.
            box(u,.152,h+.139,span+.001,.495,1.224,rubble)
            stone(u,.014,h+.743,span-.004,.293,.176,split[i%6])
        for i in range(8):
            u=(i-3.5)*span
            h=g.lane(x+u*cos(yaw),u*sin(yaw))
            w=.559 if i in (0,7) else .522
            box(u,.148,(h+17.68)*.5,w,.356,17.68-h,rubble)
            masonry(u-w*.5,u+w*.5,-.051,h+.063,16.722,11,99+i,.154,.6)
        for j in (-1,1):
            L=W*.5-3.5*span
            xx=j*(W*.5-L*.5)
            box(xx,.149,14.628,L,.472,6.336,rubble)
            masonry(xx-L/2,xx+L/2,-.09,12.211,17.717,16,633+j,.114)
        box(0,.124,17.164,W,.526,.177,split[3])
        box(0,.162,17.532,W,.489,.625,rubble)
    for ysign in (-1,1):
        # Align the outside stone face with the pavement cut, not the
        # angle of the inset arcade. Wide header stones turn the corners.
        y=ysign*8.924
        X=(g.upper if up else g.lower)(y)
        if up and ysign>0:continue
        with frame(X,y,0,pi if ysign>0 else 0):
            L=1.346 if up else 1.992
            u=L*.5 if up else (L*.5 if ysign>0 else -L*.5)
            H=g.street(X)
            box(u,.203,(H+11.1)/2,L,.421,H-11.1,rubble)
            masonry(u-L*.5,u+L*.5,-.012,11.6,H-.036,20,122+ysign,.138,.57)
            box(u,0,H-.19,L+.048,.327,.169,split[0])
def bridge_sign(x,y,z):
    with frame(x,y,z,pi if y>0 else 0):
        for h in (-.189,.189):
            box(0,.045,h,.671,.096,.048,rib)
            for u in (-.233,.233):
                box(u,.258,h,.047,.451,.046,iron)
                box(u,.461,h,.108,.073,.115,iron)
                beam((u,-.086,h),(u,.008,h),.013,rib,6)
        for d,r,m in [(-.014,.412,rib),(-.042,.399,st.signred),(-.061,.318,white)]:
            beam((0,d+.018,0),(0,d-.013,0),r,m,48)
        label('4.1m',0,-.079,.102,.204,ink,0,.508,'Sans')
        label("13′ 6″",0,-.079,-.111,.189,ink,0,.478,'Sans')
        for j in (-1,1):
            xx=[(-.055,-.084,j*.297),(.055,-.084,j*.297),(0,-.084,j*.218)]
            face(xx if j>0 else xx[::-1],ink)
def deck():
    group('rivet beds and transverse girders')
    # Independent pavement and road levels. The lower flange is continuous
    # across the opening. Cover plates stop beneath the original road skin.
    with frame(29.747,0,g.street(29.747)-.41,0,-atan(.027516)):
        box(0,0,-.014,27.011,17.94,.514,iron)
        for i in range(17):
            t=(i-8)*1.057
            x=(g.upper(t)+g.lower(t))/2-29.747;length=g.upper(t)-g.lower(t)+.14
            box(x,t,-.371,length,.089,.32,rib)
            box(x,t,-.524,length,.297,.062,iron)
            box(x,t,-.232,length,.233,.058,iron)
            for j in range(32):
                u=x+(j-15.5)*(length-.279)/32
                for k in (-1,1):
                    cyl(u,t+.098*k,-.559,.016,.017,rust if j%7==0 else rib,7,.009)
        for j in range(8):
            line((g.lower(-8.65)+.067+(g.upper(-8.65)-g.lower(-8.65)-.13)*j/7-29.747,-8.65,-.421),
                 (g.lower(8.65)+.067+(g.upper(8.65)-g.lower(8.65)-.13)*j/7-29.747,8.65,-.421),.069,.28,iron)
    for k in (-1,1):
        group(('Frog Lane' if k>0 else 'Frogmore')+' • main web and curved brackets')
        y=k*8.63;a=g.lower(y);b=g.upper(y)
        x=(a+b)*.5
        L=b-a
        with frame(x,y,g.street(x),0,-atan(.027516)):
            # Used as a vertical scale only inside this web assembly.
            # The top of the plates stays fixed under the original kerb.
            kit._stack[-1]=kit._stack[-1]@Matrix.Diagonal((1.,1.,.733,1.))
            box(0,0,-.405,L+.117,.709,.811,iron)
            box(0,.123*k,-.928,L+.072,.189,.862,rib)
            for z,w,t in ((-.086,.69,.071),(-.272,.727,.058),(-.761,.645,.073),(-1.289,.538,.09),(-1.364,.489,.047)):
                box(0,.055*k,z,L+.175,w,t,iron)
                box(0,k*(w*.5+.054),z-.039,L+.177,.031,.028,rib)
            for i in range(8):
                u=(i-3.5)*L/7
                z=-.594
                box(u,k*.291,z,.181,.241,.114,rib)
                box(u,k*.303,z-.079,.152,.257,.055,iron)
                # Quarter circle, annular rib, rolled projecting arris.
                pts=[(u,k*(.288+.646*(1-sin(a))),-1.266+.628*(cos(a)))for a in np.linspace(0,pi/2,11)]
                for p,q in zip(pts,pts[1:]):
                    line(p,q,.071,.094,iron)
                    for s in (-1,1):
                        beam((p[0]+s*.032,p[1],p[2]),(q[0]+s*.032,q[1],q[2]),.014,rib,6)
                box(u,.426*k,-.595,.19,1.082,.067,iron)
            for i in range(65):
                u=(i-32)*L/66
                for z in (-.701,-1.196):
                    beam((u,.21*k,z),(u,.239*k,z),.021,rust if i%7<2 else iron,7)
            for i in range(5):box((i-2)*.149,k*.335,-1.311,.083,.129,.193,rust)
        bridge_sign(x,k*9.27,17.812 if k>0 else 17.657)
def lamps():
    import bpy
    group('soffit and cable runs')
    glow=M('opal diffuser','F2E4CE','glow')
    for i,x in enumerate([27.781,34.797]):
        for y in [-5.81,-.37,5.164]:
            u=x-.086*y
            h=g.street(u)-1.078
            for k in (-1,1):cyl(u+.092*k,y,h+.116,.018,.236,rib,8)
            box(u,y,h,.362,1.173,.104,iron)
            box(u,y,h-.068,.291,1.089,.061,glow)
            for k in range(6):box(u,y+(k-2.5)*.19,h-.1,.327,.017,.021,iron)
            data=bpy.data.lights.new('Viaduct • diffused strip','AREA')
            data.shape='RECTANGLE';data.size=.318;data.size_y=1.115
            data.energy=86;data.color=(1.,.917,.81)
            ob=bpy.data.objects.new('Frogmore | underpass lighting',data);coll(COLL).objects.link(ob)
            ob.location=g.world(u,y,h-.153)
        for k in (-1,1):
            beam((x+.766+k*.051,-8.935,17.54),(x-.761+k*.051,8.935,17.54),.018,iron,8)
def build():
    palette();st._init()
    with frame(*g.O,0,g.THETA):
        deck();lamps()
        for side in (True,False):abutment(side)
        frontage(8.423,True);frontage(-8.567,False)
        import bridge_stairs
        bridge_stairs.build()
        import bridge_edges
        bridge_edges.build()
    import lower_lane
    lower_lane.build()
