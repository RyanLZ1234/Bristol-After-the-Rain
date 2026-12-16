"""Tyndall Avenue: seated rubble, coping bricks, hedge pockets and signs."""
from tyndall_ground import *
from north_gardens import hedge_piece,branch,leaves,plant,instance
from north_street import guard
def courses(w,h,H,y,r,style):
    # Header bricks follow the gradient. The lower course uses stretchers.
    count=max(1,round(w/.103))
    for j in range(count):
        a=w*j/count+.004;b=w*(j+1)/count-.004
        dz=r.uniform(-.004,.005)
        if r.random()<.031:dz-=.023
        u=h+(H-h)*a/w+dz;v=h+(H-h)*b/w+dz
        plate([(a,-.033,u),(b,-.033,v),(b,y+.031,v),(a,y+.031,u)],.107,r.choice(edge))
    if style!='bond':return
    for k in range(2):
        ct=max(1,round(w/.223))
        for j in range(ct+k):
            a=max(.0,w*(j-.5*k)/ct)+.004;b=min(w,w*(j+1-.5*k)/ct)-.004
            u=h+(H-h)*a/w-.116-k*.081;v=h+(H-h)*b/w-.116-k*.081
            plate([(a,-.009,u),(b,-.009,v),(b,.078,v),(a,.078,u)],.073,r.choice(edge))

def rag(first,last,crest,r,style='bond',width=.558,visible=True):
    # Left side of the directed line is inside the wall. All outer stone
    # returns stop below a mortar bed. Only one surveyed face gets relief.
    s,d=first;S,D=last
    n=max(1,ceil(hypot(S-s,D-d)/2.28))
    course=[]
    for j in range(n+1):
        u=s+(S-s)*j/n;v=d+(D-d)*j/n
        x,y=pos(u,v)
        z=level(u,v)
        h=crest(u,v) if callable(crest)else crest
        course.append((x,y,z-.198,h))
    for a,b in zip(course,course[1:]):
        x,y,z,h=a;X,Y,Z,H=b
        w=hypot(X-x,Y-y);ang=atan2(Y-y,X-x)
        if w<.035:continue
        gx=-sin(ang)*width*.5;gy=cos(ang)*width*.5
        height=.077 if style=='rim' else .051 if style=='round' else .112
        wetbase=floor_z(x+1.97*gx,y+1.97*gy)-.14
        wetend=floor_z(X+1.97*gx,Y+1.97*gy)-.14
        wall_run((x+gx,y+gy,min(z,wetbase),h-height),(X+gx,Y+gy,min(Z,wetend),H-height),
                 width,mortar,coping if style=='ashlar' else brickjoint,0.)
        with frame(x,y,0,ang):
            if visible and min(h-z,H-Z)>.278:
                drop=.266 if style=='bond' else .108
                wood_masonry.run(0,w,z,Z,h-drop,H-drop,-.003,r,1.174)
            if style=='round':wood_masonry.ridge(w,h,H,r,edge)
            elif style=='ashlar':
                nblk=max(1,round(w/.731))
                for j in range(nblk):
                    u=w*j/nblk+.004;v=w*(j+1)/nblk-.004
                    lo=h+(H-h)*u/w;hi=h+(H-h)*v/w
                    plate([(u,-.024,lo),(v,-.024,hi),(v,width+.028,hi),(u,width+.028,lo)],.154,r.choice(flags))
            else:courses(w,h,H,width,r,style)


def clipped(a,b,d,h,r,w=.913,base=None,dense=True,tip=branch):
    n=max(1,round((b-a)/1.84))
    def spot(s):
        z=base(s)if base is not None else level(s,d)-.053
        return U(s,d,z)
    for j in range(n):
        lo=a+(b-a)*j/n;hi=a+(b-a)*(j+1)/n
        hedge_piece(spot(lo),spot(hi),w,h*r.uniform(.933,1.086),r,dense,tip)
    # Shade mesh must not show a flat, bare end cap on an oblique view.
    tips=Random(round(a*6729.3))
    for s in (a,b):
        for row in range(6):
            for col in range(5):
                q=s+tips.uniform(-.087,.086)
                u=d+w*((col+tips.random())/5.-.5)*.74
                tip(*U(q,u,spot(s)[-1]+h*(row+tips.random())*.143),tips,leaves[:7],tips.uniform(.811,1.41))
def leaveset(pool,r,s,d,height,base=None):
    k=r.randrange(6)
    z=level(s,d)-.091 if base is None else base
    scale=(height*r.uniform(.843,1.294),height*r.uniform(.816,1.14),height)
    parent=kit._current
    instance(pool,k,'Tyndall / planted beds '+str(k),U(s,d,z),scale,r.random()*tau,
             lambda:plant(k,Random(9857+k)))
    setgroup(*parent)
def fascia(s,d,z,text,side,w=1.691):
    with planter_frame(s,d,side,0):
        for u in (-.417,.417):box(u*w,0,z-.621,.052,.052,1.423,zinc)
        box(0,0,z,w,.075,.702,paper)
        bar(0,-.045,z+.218,w+.005,.023,.256,blue)
        label('University of Bristol',0,-.065,z+.219,.118,paper,max_width=w-.17)
        label(text,0,-.064,z-.082,.131,anthracite,max_width=w-.141)

def library(r,pool):
    setgroup(KERB,'Tyndall / ASSL garden and light well')
    def cap(s,d):
        return max(level(s,6.435)+.734,level(s,7.561)+.205)
    # Rounded return of the retaining wall at St Michael’s Hill.
    rag((41.813,6.589),(7.197,6.589),cap,r,'bond',.676)
    rag((7.197,6.589),(6.662,6.924),cap,r,'bond',.676)
    rag((6.662,6.924),(6.512,7.406),cap,r,'bond',.676)
    rag((6.512,7.406),(6.51,11.383),lambda s,d:max(cap(s,d),level(s,d)+.31),r,'bond',.583)
    rag((41.834,10.822),(41.834,6.567),lambda s,d:max(cap(s,d),level(s,d)+.31),r,'bond',.581)
    rag((56.127,6.627),(50.532,6.627),cap,r,'bond',.461)
    rag((50.527,6.627),(50.527,10.273),lambda s,d:max(cap(s,d),level(s,d)+.14),r,'bond',.489)
    clipped(9.113,36.93,7.918,.913,r,1.271)
    # A few stray shoots in the thinning patch beside the stair.
    for j in range(56):
        s=r.uniform(8.56,40.985);d=r.uniform(7.774,10.917)
        leaveset(pool,r,s,d,r.uniform(.419,1.577))
    for j in range(21):
        leaveset(pool,r,r.uniform(38.517,41.319),r.uniform(7.361,9.717),r.uniform(.207,.654))
    clipped(51.063,56.095,7.777,.68,r,1.042)
    fascia(40.226,7.919,77.866,'Arts and Social Sciences Library',1,1.824)
def senate(r,pool):
    setgroup(KERB,'Tyndall / Senate House brick coping and ramp')
    def top(s,d):return level(s,6.426)+1.169+.056*sin(s*.359)
    rag((207.179,6.563),(173.298,6.563),top,r,'round',.491)
    rag((173.298,6.563),(173.298,11.994),lambda s,d:top(s,d)-.061*(d-6.563),r,'round',.483)
    rag((207.224,9.789),(207.224,6.559),lambda s,d:top(s,d)-.09*(d-6.56),r,'round',.49)
    rag((207.107,9.962),(173.436,9.541),lambda s,d:level(s,d)+.491,r,'ashlar',.322,False)
    # The lower strip lies behind the coping, with a distinct soil level.
    for s in np.arange(174.4,206.7,2.437):
        leaveset(pool,r,s+r.uniform(-.629,.629),r.uniform(7.643,8.953),r.uniform(.531,1.339))
    rag((164.424,9.239),(168.687,9.239),75.779,r,'rim',.281)
    fascia(167.532,9.054,75.934,'Senate House',1,1.36)

def sport(r,pool):
    setgroup(KERB,'Tyndall / Sports Centre gardens')
    for a,b in ((107.87,126.491),(129.74,147.553)):
        h=lambda s,d:level(s,6.48)+.536
        rag((b,6.572),(a,6.572),h,r,'rim',.43)
        rag((a,6.572),(a,10.69),h,r,'rim',.413)
        rag((b,10.69),(b,6.572),h,r,'rim',.413)
        clipped(a+.379,b-.368,7.586,.891,r,1.347,lambda s:h(s,0)-.184)
        for j in range(27):
            s=r.uniform(a+.59,b-.59);d=r.uniform(7.936,10.25)
            leaveset(pool,r,s,d,r.uniform(.681,1.452))
    # Seating end at the entrance is left clear. Sign letters are on the
    # wall and the transverse fascia, as seen from the opposite pavement.

def physics(r,pool):
    setgroup(KERB,'Tyndall / Physics laboratory beds')
    # Bench-height well wall with restored lengths of clipped hedge.
    for a,b in ((97.568,108.931),(112.25,122.031),(127.014,134.03),(138.074,154.466)):
        t=-6.544 if a<123 else -6.937
        u=-7.097 if a<123 else -7.879
        sag=.119 if a<123 else .161
        cap=lambda s,d:level(s,t)+sag
        rag((a,t),(b,t),cap,r,'ashlar',.351,False)
        clipped(a+.143,b-.148,u,.793,r,1.194,lambda s:level(s,t)+.043)
    rag((137.856,-6.873),(137.856,-13.089),lambda s,d:level(137.387,d)+.189,r,'ashlar',.403,False)
    post_rail((138.13,-8.021),(138.13,-12.971),level(137.99,-8.02)+.165,level(137.98,-12.964)+.191,.862,1.436,zinc,True)
    # Return from the low terrace at Physics to the stone planters
    # bracketing the NSQI podium. Keep the transverse access stairs open.
    for a,b in ((58.019,62.864),(67.922,72.611)):
        h=78.397
        rag((a,-6.642),(b,-6.642),h,r,'ashlar',.363)
        rag((a,-9.454),(a,-6.63),h,r,'ashlar',.336)
        rag((b,-6.63),(b,-9.28),h,r,'ashlar',.344)
        bed(a+.011,b-.011,-9.386,-6.89,78.239,1.551,wet[3],mortar)
        for j in range(15):
            leaveset(pool,r,r.uniform(a+.37,b-.37),r.uniform(-9.23,-7.022),r.uniform(.43,1.402),78.186)
    fascia(69.322,-6.913,78.795,'Bristol Centre for Nanoscience',-1,1.964)
def build():
    r=Random(598342);pool={}
    for entry in (library,senate,sport,physics,west_garden):
        entry(r,pool)
        kit.flush()


def west_garden(r,pool):
    """The low rubble and ivy wall follows way 1160637737 to the bend.
    Its open eastern end must remain separate from the ramp to Physics.
    """
    from walk_leaves import sprig,fine_plant
    setgroup(KERB,'Tyndall / west garden and ivy')
    def crest(s,d):
        return level(s,d)+.843+.032*sin(s*.643)
    path=[(164.825,-5.311),(181.326,-5.252),(200.17,-5.249),(208.876,-5.324),
          (210.685,-5.442),(211.477,-5.797),(211.923,-6.267),
          (212.189,-6.943),(212.177,-7.716),(211.673,-9.447),(210.391,-11.893)]
    for start,end in zip(path,path[1:]):
        rag(start,end,crest,r,'ashlar',.407)
    # Low clipped ivy in the gaps with a taller untrimmed thicket behind.
    for a,b in ((164.958,172.237),(173.173,180.46),(182.794,203.42),(204.748,210.304)):
        clipped(a,b,-5.991,.561,r,.791,lambda s:crest(s,-5.342)-.167,tip=sprig)
    for j in range(83):
        s=r.uniform(165.147,210.89)
        d=r.uniform(-8.616,-6.841)
        high=r.uniform(.89,1.82);k=r.randrange(6)
        size=(high*r.uniform(.78,1.061),high*r.uniform(.761,1.03),high)
        key=kit._current
        instance(pool,('trim',k),'Tyndall / evergreen '+str(k),U(s,d,level(s,d)-.116),size,
                 r.random()*tau,lambda:fine_plant(k,Random(65849+k)))
        setgroup(*key)
    for j in range(33):
        s=r.uniform(165.24,210.327);length=r.uniform(.179,.582)
        for k in range(6):
            sprig(*U(s+.046*sin(k),-5.077,crest(s,-5.35)-length*k/6),r,leaves[1:6],r.uniform(.547,.976))
