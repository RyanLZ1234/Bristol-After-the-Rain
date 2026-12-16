"""Outside the abutments of Park Street viaduct. All coordinates are in
the same east-west section as the stairs. The camera is never consulted.
"""
from kit import *
import kit,viaduct as v,bridge_grade as g,streetlife as st,terrace as t
from random import Random

def vine(x,y,z,drop,r,a=0.,size=1.):
    # Individual stems, petals, and folded, alternate ivy leaves. The light
    # and dark faces catch light from both the open sky and the undercroft.
    import frogmore_front as fg
    with frame(x,y,z,a):
        X,Y,Z=0.,0.,0.
        q=r.uniform(.5,3.1)
        n=max(4,round(drop/.057))
        for u in range(1,n+1):
            f=u/n
            A=.078*sin(q+u*.42)+.072*f;B=-.091*f-.061*sin(f*pi);C=-drop*f
            beam((X,Y,Z),(A,B,C),.0032*size,r.choice([v.moss,fg.GREEN]),4)
            X,Y,Z=A,B,C
            for j in [-1,1]:
                P=(A+j*r.uniform(.014,.059),B+r.uniform(-.016,.016),C+.02)
                beam((A,B,C),P,.0019*size,fg.GREEN,3)
                with frame(*P,
                       r.uniform(-.746,.676),j*r.uniform(.517,1.372),r.uniform(-.63,.58)):
                    w=r.uniform(.034,.069)*size
                    mesh([(0,0,0),(-.55*w,-.13*w,.06*w),(-w,0,-.568*w),
                          (-.61*w,-.12*w,-.552*w),(-.702*w,0,-1.025*w),
                          (0,-.189*w,-1.65*w),(.72*w,0,-.823*w),(.562*w,-.08*w,-.48*w),
                          (1.02*w,0,-.591*w),(.487*w,-.075*w,.083*w),(0.,-.303*w,-.7*w)],
                           [(k,(k+1)%10,10)for k in range(10)],r.choice(fg.LEAF[:7]))
def cabinet(x,y,z,a,W):
    with frame(x,y,z,a):
        h=W*1.91
        st._plate(0,0,h*.491,W,.347,h,.017,v.iron)
        st._plate(0,-.185,h*.493,W*.867,.041,h*.919,.022,v.ink)
        st._plate(0,-.213,h*.489,W*.815,.035,h*.894,.017,v.iron)
        for k in (-1,1):box(-.421*W,-.228,h*.49+k*h*.238,.023,.035,.073,v.rib)
        box(.293*W,-.237,h*.563,.044,.019,.107,v.rib)
        box(0,-.234,h*.211,W*.443,.01,.109,v.coping)
        for j in range(5):box(0,-.235,h*.768+j*.014,W*.63,.016,.009,v.ink)
def east():
    v.group('Pizzarova • rough parapet, rail and iron chests')
    r=Random(44)
    # Tapered stop on the restaurant wall. Keep the rough parapet hidden
    # against the shop at the downhill end. The far side is fully modelled.
    a,b=20.763,26.611
    y=-8.91
    with frame((a+b)/2,y,g.street((a+b)*.5),0,-atan(.027516)):
        L=b-a
        box(0,0,.291,L,.46,.937,v.rubble)
        box(0,0,-2.96,L,.498,6.029,v.rubble)
        for j in [0,1]:
            with frame(0,0,0,pi*j):
                v.masonry(-L/2,L/2,-.226,-.035,.828,5,118+j,.144,.418)
        box(0,0,.843,L+.04,.542,.105,v.coping)
        for k in (-1,1):
            X=k*(L/2-.118)
            box(X,0,.587,.491,.519,1.301,v.rubble)
            box(X,0,1.242,.52,.553,.114,v.coping)
            box(X,0,1.337,.411,.456,.086,v.split[2])
            cyl(X,0,1.438,.246,.161,v.split[4],4,.056)
        for x in np.linspace(-L/2+.39,L/2-.34,6):
            cyl(x,0,1.059,.027,.511,v.iron,9)
            for z in [.895,1.046,1.264]:cyl(x,0,z,.041,.049,v.ochre,9)
            sphere(x,0,1.357,.047,.047,.049,v.ochre,8,4)
        for h in (1.041,1.268):beam((-L*.49,0,h),(L*.49,0,h),.021,v.iron,9)
    cabinet(22.021,-8.425,g.street(22.021),pi,.558)
    cabinet(22.63,-8.487,g.street(22.63)+.42,pi,.315)
    cyl(22.634,-8.48,g.street(22.63)+.197,.046,.545,v.rib,8)
    for u in [20.792,21.707,24.103,24.618,25.272,25.515,26.426]:
        for k in range(8):
            vine(u+r.uniform(-.148,.138),-9.147,g.street(u)+r.uniform(-3.114,.177),r.uniform(.372,1.512),r,0,r.uniform(.74,1.1))
    # The outer stair's canted skin and a loose patch of plants at the edge.
    v.group('Frogmore • lime beds and cap growth')
    with frame(35.962,-10.438,0,-pi/2):
        raked_beds(6.31,lambda x:g.EAST+.142+min(1,(x-.021)/4.359)*(g.EAST_MID-g.EAST),
                   12.547,g.EAST_MID+.207,21,.39,v.split,978,.018)
    for i in range(38):
        f=r.uniform(.044,.686);y=-8.991-f*5.878
        h=g.EAST_TOP+f*(g.EAST_MID-g.EAST_TOP)
        vine(37.946,y,h+.244,r.uniform(.184,.792)*max(.363,1.16-f),r,-pi/2,r.uniform(.68,1.14))
    for y in [-11.818,-12.035,-14.98,-15.129]:
        z=g.EAST+.235+min(1,(-y-10.459)/4.359)*(g.EAST_MID-g.EAST)
        vine(35.938,y,z,.261,r,-pi/2,.748)
    with frame(35.889,-15.641,14.036,-pi/2):
        box(0,0,0,.196,.053,.226,st.traffic)
        label('H',0,-.035,.0,.198,v.iron,0,.169,'Sans')
    # Small rainhead, unions, and rainwater shoe at the turn of the wall.
    cyl(37.666,-9.187,16.694,.071,2.984,v.iron,12)
    cyl(37.666,-9.187,18.228,.083,.127,v.iron,10,.149)
    for i in range(5):
        beam((37.71,-9.286,13.058+i*.984),(37.81,-9.302,13.058+i*.984),.024,v.iron,7)
    for j in range(8):
        t=j/8
        beam((36.107+(37.656-36.107)*t,-10.367+1.137*t,16.50+.933*t-.148*sin(pi*t)),
             (36.107+(37.656-36.107)*(t+.125),-10.367+1.137*(t+.125),16.50+.933*(t+.125)-.148*sin(pi*(t+.125))),.006,v.iron,5)
def lantern(x,y,z,theta):
    # Flat-headed six-metre local lamp, not the tall decorative posts
    # on the main shopping street.
    with frame(x,y,z,theta):
        st._lathe(0,0,[(-.111,.079),(.131,.079),(.178,.071),(1.211,.068),(1.341,.047),
              (5.858,.041),(5.907,.051),(5.946,.041),(5.986,.033)],v.iron,12)
        for h in [.147,1.221,2.293,5.902]:cyl(0,0,h,.072 if h<2 else .049,.049,v.rib,10)
        beam((0,0,5.871),(0,-.569,6.021),.031,v.iron,8)
        with frame(0,-.821,6.026,0,0,-.036):
            st._plate(0,0,0,.269,.616,.078,.028,v.rib)
            st._plate(0,-.059,-.051,.247,.397,.041,.017,v.iron)
            box(0,-.062,-.074,.191,.301,.013,v.white)
            for j in range(8):box(0,-.106+j*.034,.041,.204,.017,.019,v.iron)
        box(0,-.072,.608,.086,.019,.394,v.rib)
        for h in [.546,.727]:cyl(0,0,h,.075,.021,v.rust,10)
def raked_beds(L,grade,z0,z1,n,width,palette,seed,project=.023):
    """Lay horizontal beds with individually cut skewbacks under a sloping
    cap. Keep a narrow recessed lime joint visible in the side light."""
    from bridge_stairs import profile
    rng=Random(seed)
    for j in range(n):
        low=z0+j*(z1-z0)/n+.005
        high=low+(z1-z0)/n-.011
        x=0.
        while x<L-.012:
            b=min(L,x+width*(.55 if x==0 and j%2 else rng.uniform(.63,1.318)))
            if L-b<width*.32:b=L
            a=x+.006;end=b-.006;x=b
            if grade(end)<low+.011:continue
            if grade(a)<low:
                a+=(end-a)*(low-grade(a))/(grade(end)-grade(a))
            if end-a<.018:continue
            p=[(a,low),(end,low),(end,min(grade(end),high))]
            if grade(a)<high<grade(end):
                p.append((a+(end-a)*(high-grade(a))/(grade(end)-grade(a)),high))
            if grade(a)>low+.001:p.append((a,min(grade(a),high)))
            depth=rng.uniform(project-.004,project+.006)
            # A few millimetres of relief, not proud detached panels.
            profile(p,.024-depth,.048,rng.choice(palette))
def west():
    v.group('Frog Lane • side walls and service landings')
    r=Random(731)
    # The lower entry is lined in jointed Bath limestone, with a low
    # plinth and deeper single-piece wedges below the rake.
    shell=[v.ash,v.slab,v.slab,v.coping,v.ash]
    with frame(25.782,9.852,0,pi):
        v.masonry(-.039,4.565,.044,13.746,18.737,15,796,.148,.654,shell)
        for z,ht,depth in [(13.827,.071,.211),(18.711,.141,.211),(18.804,.101,.289)]:
            box(2.227,.012,z,4.514,depth,ht,v.slab)
        box(.407,-.076,16.719,.401,.126,.309,v.rubble)
    # The seated iron pipe turns into a rounded shoe and hopper.
    for x,y in [(25.3,9.943)]:
        cyl(x,y,17.004,.061,.214,v.iron,9,.136)
        cyl(x,y,17.122,.145,.048,v.rib,12)
        beam((x,y,13.579),(x,y+.114,13.497),.065,v.iron,12)
    with frame(24.18,11.921,0,pi/2):
        from bridge_stairs import profile
        z0=g.WEST_LOW+.686;z1=g.WEST_MID+.686
        slope=(z1-z0)/4.388
        # Fill the thickened lower section right up to the coping.
        profile([(0,13.572),(6.112,13.572),(6.112,z1),(4.388,z1),(0,z0)],.106,.212,v.ash)
        raked_beds(6.11,lambda x:min(z1,z0+x*slope)-.026,13.624,z1,11,.637,
                   [v.slab,v.slab,v.slab,v.ash,v.slab,v.ash],876,.013)
        for j in range(6):
            a=j*4.388/6;b=a+4.381/6
            v.line((a,.038,z0+a*slope+.039),(b,.038,z0+b*slope+.039),.203,.116,v.coping)
        box(5.252,.038,z1+.041,1.73,.203,.119,v.coping)
        x=3.713
        box(x,-.03,15.369,.216,.214,.399,v.iron)
        cyl(x,-.049,14.505,.021,1.757,v.rib,8)
        for h in np.arange(13.811,15.122,.293):box(x,-.021,h,.071,.095,.02,v.rib)
        for z in (14.797,15.02,15.226):
            vine(.192+(z-14.797)/slope,-.012,z-.20,.309,r,0,.389)
    cabinet(22.083,8.263,g.street(22.083),.013,.536)
    # Short advance warning of the roundabout as seen from the stair.
    with frame(26.833,15.077,13.347,pi):
        cyl(0,0,1.366,.036,2.891,st.bare,10)
        cyl(0,0,2.795,.063,.101,v.rib,10)
        st._plate(0,-.041,2.131,.34,.041,.071,.016,v.rib)
        st._plate(0,-.041,2.471,.34,.041,.071,.016,v.rib)
        with frame(0,-.076,2.283):
            for f,y,m in [(1.02,.004,v.rib),(.997,-.017,st.signred),(.765,-.032,v.white)]:
                t.vpoly([(0,.473*f),(-.41*f,-.236*f),(.41*f,-.236*f)],y-.013,y,m)
            for j in range(3):
                with frame(0,-.054,0,0,j*tau/3):
                    aa=np.linspace(.436,1.897,11)
                    st._chain([(.126*cos(a),0,.126*sin(a)) for a in aa],.021,v.ink,7)
                    face([(.156,-.004,.089),(.143,-.004,.007),(.071,-.004,.041)],v.ink)
def build():
    east();west()
    v.group('Frogmore Street and Frog Lane • six metre lamps')
    lantern(35.914,-10.651,12.691,-pi/2)
    lantern(35.497,14.739,13.556,-pi/2)
