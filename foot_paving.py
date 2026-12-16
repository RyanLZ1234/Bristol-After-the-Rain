"""Hand-laid paving on the eastern side of the bridge.
Herringbone by the pizzeria, square setts by the ironwork and a brick
border on the P2 shelter. Every stone follows existing surface triangles.
"""
from kit import *
from road_skin import footway,edge,Inlay
from road_section import world
import bridge_grade as g
from random import Random
def material(c):return mat('Wet paving  /  '+c,c,'foot.block')
def build():
    s=footway();r=Random(4212)
    stones=[material(c) for c in ['8B7C6D','928474','7F766B','928678','81776D','8B8077','807865']]
    squares=[material(c) for c in ['998E7C','8B8275','968D82','999181','9B9486','81796C','A29A8D']]
    brick=[material(c) for c in ['914F40','7E4E43','98584B']]
    pale=[material(c) for c in ['A4A297','B1A898','ADA590','ABA093']]
    joint=material('474440')
    tiles=Inlay('Pavers • herringbone to the restaurant',s)
    lift=.00269
    def rect(a,b,c,d,m,off=lift):
        if b-a>.008 and d-c>.008:
            tiles.patch([(a,c),(b,c),(b,d),(a,d)],m,off)
    # Each lattice cell belongs to one horizontal (0,1) or one vertical
    # (3,2) pair. Trim both orientations at the edge of the field.
    x0=9.476;y0=4.569;n=93;k=50;h=.1095;gap=.0028
    x1=x0+n*h;y1=y0+k*h
    tiles.course(x0,x1,y0,y1,joint,.00108)
    for j in range(-1,k):
        for i in range(-1,n):
            orient=(i-j)%4
            if orient not in (0,3):continue
            a=max(x0,x0+i*h);b=min(x1,x0+(i+1+(orient==0))*h)
            c=max(y0,y0+j*h);d=min(y1,y0+(j+1+(orient==3))*h)
            rect(a+gap,b-gap,c+gap,d-gap,r.choice(stones))
    # Stone dividing course interrupted by the controlled-crossing tactile.
    for i in range(19):
        a=x0+i*.546
        rect(a+.002,min(x1,a+.543),7.785,7.893,r.choice(pale),.00372)
    for i in range(45):
        a=x0+.226*i
        rect(a+.002,a+.223,y1,y1+.112,r.choice(stones))
    # Two small access panels with inset paving. Keep their iron frames
    # clear of the tactile blister rows.
    for x,y,w,d in [(16.427,7.84,.529,.441),(18.994,9.238,.395,.313),(20.963,8.16,.41,.249)]:
        for j in [-1,1]:
            a=x+w*j*.5;b=y+d*j*.5
            rect(a-.011,a+.011,y-.5*d,y+.5*d,joint,.00413)
            rect(x-w*.5,x+w*.5,b-.011,b+.011,joint,.00413)
        rect(x-w*.5+.014,x+w*.5-.014,y-d*.5+.013,y+d*.5-.013,r.choice(squares),.00399)
    tiles.commit()
    tiles=Inlay('Pavers • bridge channels and shelter',s)
    # The first two courses are wide at the ribbed cast-iron railings,
    # tapering to the last pole. Local offsets use the real kerb tangent.
    for side,a,b,n in [(1,19.668,40.471,6),(-1,21.557,36.408,2)]:
        L=b-a
        num=round(L/.159);dd=.146
        tiles.course(a,b,lambda x:edge(x,side)+side*.105,lambda x:edge(x,side)+side*(.105+n*dd),joint,.00108)
        for i in range(num):
            for j in range(n):
                u=a+(i+.5*(j%2))*L/num
                for start,end in [(u,min(b,u+L/num))]+([(a,a+L/num*.5)]if i==0 and j%2 else []):
                    ss=start+.003;ee=end-.003
                    def point(x,k):
                        return (x,edge(x,side)+side*(.105+k*dd))
                    tiles.patch([point(ss,j+.022),point(ee,j+.022),point(ee,j+.977),point(ss,j+.977)],
                                r.choice(squares),lift)
    for i in range(122):
        x=40.411+i*.207
        rect(x,x+.202,7.072,7.184,r.choice(brick))
        rect(x,x+.202,7.191,7.301,r.choice(brick))
    for i in range(11):
        a=39.626+i*.226
        for j in (0,1):
            rect(a+.002,a+.224,5.721+j*.114,5.828+j*.114,r.choice(stones))
    tiles.commit()


    unity()
    import corner_blocks
    corner_blocks.build()
    import junction
    junction.pavement()

def unity():
    """Two sizes of concrete flag separated by the school carriage drive."""
    import unity_lane as u
    from unity_grade import grade
    s=footway();r=Random(211071)
    from paving_stone import Course,stone,sand
    from seam_growth import Colony
    flag=[stone(c) for c in ('ACA695','A8A18F','ADA596','A29A8A','B3AA97','AAA392','A8A08F')]
    block=[stone(c) for c in ('7C6F5C','7B7366','7B7162','7F7769','776E5D')]
    mortar=sand('736959')
    course=Course('Flags • Unity Street',547181)
    def exposure(X,Y):
        x,y=g.local((X,Y));a=abs(x)
        j=-1 if x<0. else 1
        border=a-abs(rim(round(-y,1),j))
        if j<0:
            limit=5.981 if -y<52.102 or 56.294<-y<65.041 else 6.017 if -y<69.834 else 7.751
            if 52.102<-y<56.294:
                limit=8.227
                if a>5.883:
                    return max(.046,.996-2.32*min(abs(52.657+y),abs(55.943+y),abs(limit-a)))
        else:limit=6.965 if -y<37.926 else 6.063 if -y<55.167 else 6.494 if -y<70.627 else 8.451
        return max(.043,.987-1.564*max(0.,limit-a),1.002-1.928*max(0.,border))
    import utility_paving
    course.wet=exposure
    plates=utility_paving.unity()
    from unity_grade import crossings
    changes=crossings()
    seeds=Colony('Unity Street',757049,exposure=exposure)
    tiles=Inlay('Pavers • Unity Street and service entrance',s)
    def place(d,x):return g.world(x,-d,grade(d)+.126)
    def cover(a,b,left,right,m,z=.00321,gap=None):
        if gap is None:gap=r.uniform(.00184,.00274) if m in flag else r.uniform(.00094,.00186)
        if b-a<gap*2.5:return
        p=a+gap;q=b-gap
        t=[]
        for d in (p,q):
            x=left(d)+gap;X=right(d)-gap
            if x+.002>=X:return
            t.extend([place(d,x),place(d,X)])
        p=[t[0],t[2],t[3],t[1]]
        if m==mortar:
            tiles.patch(p,m,z,lambda p:p)
            return
        big=m in flag
        lift=(.00747 if big else .00617)+.00215*sin(a*.864+t[0][0]*.731)*cos(a*1.43-t[0][1])
        for P in plates.pieces([q[:2] for q in p]):
            Q=[P]
            if a>77.5:Q=utility_paving.splays(P,changes[1])
            if 51.81<a<56.591:Q=utility_paving.splays(P,changes[0])
            for part in Q:
                course.put(part,t[0][2],m,lift,.187 if big else .136,
                           .047 if big else .017,seeds.look,big)
    # Preserve the same seams across successive edge cuts on the ramps.
    # Each band stops at the area plinth, not on the floor of the well.
    from functools import lru_cache
    @lru_cache(None)
    def rim(d,j):return u.edge(d,j)+j*.086
    def interval(a,b,j,limit,c,offset,colour,fill=.00337):
        one=lambda d:rim(d,j)+offset*j
        two=lambda d:rim(d,j)+(offset+c)*j
        # The foot of the area wall is at -5.981. Stop inside its front
        # face, before the surveyed pavement falls into the open basement.
        if j<0:cover(a,b,lambda d:max(limit,two(d)),one,colour,fill)
        else:cover(a,b,one,lambda d:min(limit,two(d)),colour,fill)
    def landing(start):
        # Set out the last flags in the axes of the slope. The kerb
        # drops across two half-width stones. The inner edge of the
        # tactile paving and the top of the ramp each have a full bed.
        end=changes[1]
        def at(i,j):
            if i==0:return start,min(8.066,-rim(start,-1)+j*.443)
            return utility_paving.slope_node(end,i,j)
        for i in range(7):
            for j in range(10):
                if i>=3 and j<2:continue # two blister rows
                p=[at(i,j+1),at(i+1,j+1),at(i+1,j),at(i,j)]
                d=sum(v[0] for v in p)/4.;q=sum(v[1] for v in p)/4.
                k=r.uniform(.0086,.0131)
                P=[place(u+(d-u)*k,-(v+(q-v)*k))[:2] for u,v in p]
                for t in (utility_paving.slope_pieces(P,end) if i in (1,2) and j<4 else [P]):
                    course.put(t,grade(d)+.114,r.choice(flag),.00729,.17,.028,seeds.look,True)
    for j,a,b,limit,size in [(-1,23.891,52.102,-6.021,.439),(-1,56.294,64.933,-6.021,.436),
                (-1,64.933,81.264,-8.066,.443),(1,19.911,37.926,6.965,.441),
                (1,37.926,55.167,6.063,.473),(1,55.167,70.627,6.494,.478),(1,70.627,79.143,8.451,.478)]:
        n=round((b-a)/size);dd=(b-a)/n
        for i in range(n):
            k=a+dd*i
            interval(k,k+dd,j,limit,4.754,0.,mortar,.0011)
            if j<0 and k>=78.:
                if k-dd<78.:landing(k)
                continue
            for t in range(12):
                interval(k,k+dd,j,limit,size,t*size,r.choice(flag))
    # Below the western flight the paving carries on to the stair.
    for i in range(7):
        d=36.504+i*.449
        for j in range(5):
            cover(d,d+.449,lambda t:-6.021-(j+1)*.44,lambda t:-6.021-j*.44,r.choice(flag))
    # A header course at the kerb. A 90 degree herringbone field behind
    # it carries on under the projecting side railings, as on the street.
    a,b=52.102,56.294
    h=(b-a)/40
    for i in range(40):
        k=a+i*h
        interval(k,k+h,-1,-8.585,4.91,0.,mortar,.00124)
        interval(k,k+h,-1,-8.585,2*h,.0,r.choice(block))
    for i in range(-1,40):
        for j in range(-1,52):
            mode=(i-j)%4
            if mode not in (0,3):continue
            k=a+max(0,i)*h;K=a+min(40,i+1+(mode==0))*h
            t=2+max(0,j);width=2+j+1+(mode==3)-t
            if width<=0 or K-k<=.038:continue
            # The opening starts at the front of the return brickwork,
            # not at its centreline. Keep the first transverse header out
            # of the abrupt basement drop behind the 240 mm wall.
            for lo,hi,f in [(a,a+6*h,-5.994),(a+6*h,b-3*h,-8.585),(b-3*h,b,-5.994)]:
                L=max(k,lo);U=min(K,hi)
                if U-L>.009:interval(L,U,-1,f,width*h,t*h,r.choice(block))
    course.finish()
    plates.make(tiles)
    tiles.commit()
    seeds.build()
