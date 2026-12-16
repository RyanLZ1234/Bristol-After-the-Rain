"""North gate and grille at the downhill end of the Medical School."""
from lecture_fabric import *
from north_street import along
from school_area import coal,footscrape

def boards(x,d,b,w,h,r,turn):
    with frame(x,d,b,turn):
        sign=1 if x<2 else -1
        x=w*.5*sign
        box(x,.022,h*.5,w,.122,h,oak)
        n=10
        for i in range(n):
            X=(i+.5)*sign*w/n
            box(X,-.053,h*.5,w/n-.005,.044,h-.018,r.choice(timber))
            box(X,.117,h*.5,w/n-.006,.114,h-.094,r.choice(timber))
            if i%2==0:bar(X,-.086,h*.49,.013,.021,h-.103,bronce)
        for t in (.29,1.776,2.93):
            for u in (-.099,.186):
                bar(x,u,t,w+.01,.058,.112,cooper)
                for k in range(6):
                    sphere(x+(k-2.5)*w/6,u-.043,t,.02,.022,.022,footscrape,6,5)
            cyl(0,-.14,t,.049,.298,poles,9)
        for i in range(4):
            a=(i+.5)*sign*w/4
            strap=.16
            mould(a,-.16,.391,.114,.126,.014,.034,coal,9,.237)
            for side in (-1,1):
                box(a+.114*side,-.163,.342,.015,.033,.114,coal)
                beam((a,-.163,.398),(a+.08*side,-.163,.461),.009,coal,6)
        latch(sign*(w-.091),-.127,1.343)

def crest_gate(x,y,z,r):
    with frame(x,y,z):
        pts=[(-.915,0),(.915,0),(.915,.666),(0,.983),(-.915,.666)]
        v=[(x,d,h)for d in (-.086,.326)for x,h in pts]
        mesh(v,[(0,1,2,3,4),(9,8,7,6,5)]+[(j,(j+1)%5,(j+1)%5+5,j+5)for j in range(5)],sand[3])
        for side in (-1,1):
            with frame(.468*side,.103,.807,0,side*.331):
                box(0,0,.031,1.078,.575,.154,shade)
                box(0,-.04,.113,1.119,.594,.046,darklime[1])
        for i in (-2,-1,0,1,2):
            t=.792-.123*abs(i)
            box(i*.361,-.143,t/2,.088,.176,t,r.choice(quarry))
        with frame(0,-.224,.457):
            pts=[(-.112,.103),(-.097,-.031),(.0,-.131),(.097,-.031),(.112,.103)]
            face([(a,-.022,b)for a,b in pts],sill)
            strand([(a,-.033,b)for a,b in pts+pts[:1]],.012,light)
def arch_leaf(x,y,z,m0):
    with frame(x,y,z):
        for side in (-1,1):
            with frame(0,0,0,0,.622*side):
                bar(side*.11,-.016,0,.185,.079,.048,m0)
            sphere(.116*side,-.051,.112,.102,.063,.056,m0,10,5)
            sphere(.083*side,-.047,-.047,.067,.047,.079,m0,8,5)
        sphere(0,-.083,.137,.042,.045,.128,m0,9,5)
def gate(r):
    batch('01 · North gate')
    x=2.082
    width=2.319
    a=x-width/2;b=x+width/2
    base=56.365
    spring=59.152
    for s,e in [(-.009,a),(b,4.231)]:
        box((s+e)*.5,.812,57.849,e-s,1.588,6.028,course_dark)
        dyed(r,s,e,-.007,56.156,60.823)
    # Close the sliver behind the left stone pier against the angled
    # buttress. In side view this is a narrow Pennant return, not sky.
    prism([(-.531,1.673),(.038,.947),(.131,3.114),(-.537,2.899)],55.591,60.156,course_dark)
    with frame(-.541,1.661,0,-.889):
        dyed(r,.0,.89,-.02,56.206,60.184)
        water(r,-.014,.931,0.,60.228,.135,.281)
    # The gate gives a view into a covered entry before the rear door.
    bar(x,2.887,58.016,2.666,.222,5.477,shade)
    bar(x,2.71,57.817,1.712,.236,2.892,oak)
    for i in (-1,1):
        for h0 in (56.986,57.969,58.764):bar(x+i*.399,2.576,h0,.642,.055,.699,timber[1] if h0<58 else glasswall)
        latch(x+i*.071,2.557,57.448)
    box(x,1.276,60.494,2.463,2.812,.162,deck)
    box(x,1.435,base-.205,2.694,2.889,.415,shade)
    for j in range(6):
        for i in (-1,1):
            box(x+.581*i,.245+j*.451,base-.01,1.157,.443,.036,r.choice(courses))
    for side in (-1,1):
        # Lower public edge rises to the north. Taper the rolled apron
        # to the actual pavement and leave a continuous brass threshold.
        u=x+side*width/2
        box(u+.111*side,1.263,58.276,.22,2.833,4.321,groundstone[1])
        bar(u+.127*side,-.072,(base+spring)*.5,.266,.273,spring-base+.018,r.choice(quarry))
        cyl(u+.033*side,-.21,(base+spring)*.5,.066,spring-base,r.choice(quarry),9)
        bar(u+.123*side,-.142,base+.021,.329,.298,.763,r.choice(quarry))
        course(u+.101*side,-.146,spring,.294,.291,.142,capstone)
        ped=2.081+1.849*side
        pillar(r,ped,-.066,side)
        t=u+.058*side
        for zz in [base+.569,spring-.413]:bar(t,-.197,zz,.145,.071,.063,groundstone[3])
    spandrel(x,.0,spring,width*.5,1.092,60.971,sand[1],.375,1.967)
    crown_arc(x,-.171,spring,width,1.092,.316,quarry,r,.375,26,.179)
    mould(x,-.21,spring,width*.5+.023,1.113,.048,.089,light,30,.375)
    mould(x,-.235,spring,width*.5+.151,1.245,.052,.136,sandstone,30,.375)
    # Rectangular hood and carved corner spandrels.
    for side in (-1,1):
        bar(x+side*1.356,-.194,spring+.773,.107,.179,1.701,brown)
        for i in range(3):
            arch_leaf(x+side*(1.142-i*.245),-.18,spring+1.172-i*.051,r.choice(flint))
        cusp(x+side*.961,-.268,spring+1.11,.141,.018)
    course(x,-.148,60.688,2.826,.279,.105,sandstone)
    # A straight door head backed by the curved stationary transom.
    for j in range(20):
        u=x+((j+.5)/20-.5)*width
        h=math.sqrt(max(0,1-((u-x)/1.154)**2))*(1-.366*abs(u-x)/1.154)*1.08
        if u<x+.055:box(u,.728,59.068+h*.5,.113,.147,h+.213,timber[j%5])
    boards(a+.022,.718,base+.033,1.111,2.766,r,-.021)
    boards(b-.023,.715,base+.034,1.116,2.762,r,-1.249)
    # Stone merlons and coping round the short covered entry.
    box(2.126,1.491,60.921,4.227,3.01,.286,bed)
    for i in (0.,4.142):
        box(i,1.723,61.099,.175,3.493,.511,groundstone[1])
        box(i,1.722,61.351,.253,3.521,.079,darklime[5])
    water(r,0.,4.192,-.041,61.017,.135,.469)
    for d in (.592,3.572):
        bar(d,.015,61.306,.462,.369,.568,r.choice(sand))
        bar(d,-.016,61.629,.524,.471,.107,darklime[3])
    for t in (.874,3.291):box(t,.032,61.22,.399,.369,.31,sand[4])
    crest_gate(x,.011,61.036,r)
    box(x,-.167,60.937,.283,.172,.157,blue)
    sphere(x,-.237,61.018,.056,.063,.068,blue,7,5)
    bar(.868,-.293,58.021,.321,.027,.433,signWhite)
    for i in range(4):bar(.864,-.309,58.131-i*.069,.248-.032*(i%2),.009,.012,shade)
    box(3.362,-.229,57.846,.129,.102,.247,brass)
    bar(3.362,-.29,57.853,.099,.019,.193,cooper)
    for i in range(4):
        for j in range(3):bar(3.337+j*.024,-.302,57.903-i*.03,.014,.012,.018,distemper)
    # A sloping asphalt fillet, with a broad, rounded toe and a short,
    # solid cheek on the lower side. Individual stations meet actual grade.
    paving=m('Colman / rolled apron','544F4C','asphalt')
    n=24
    m1=9
    vv=[];faces=[]
    for i in range(n+1):
        u=i/n
        for j in range(m1+1):
            k=j/m1
            p=a-.035+(width+.07)*u+(.612*u-.151)*(1.-k)**1.23
            d=.027-(1.-k)*(.813+.19*u+.087*sin(pi*u))
            z=here(p,d)
            h=z-.0017+(base+.033-z+.0017)*k**1.118
            # Flare into the footway outside the return of the downhill
            # pier. The foot of the fillet runs beneath the lower jamb.
            fade=min(1.,(1.-u)*5.1+k**10*1.1)
            vv.append((p,d,z-.0017+(h-z+.0017)*fade))
            if i and j:
                t=i*(m1+1)+j
                faces.extend([(t-m1-2,t-1,t),(t-m1-2,t,t-m1-1)])
    mesh(vv,faces,paving)
    for start,end in [(0,m1),(n*(m1+1),(n+1)*(m1+1)-1)]:
        for i in range(start,end):
            v,w=vv[i:i+2]
            face([v,w,(w[0],w[1],55.868),(v[0],v[1],55.868)],paving)
    # Solid backing extends below the underlying terrain at the reveal.
    box(x,.187,base-.143,width+.087,.371,.296,crust)
    for side in (-1,1):
        box(2.082+side*.581,.062,base+.016,1.153,.152,.047,r.choice(courses))

def pillar(r,x,y,side):
    with frame(x,y,0):
        b=here(0,-.271)-.133
        box(0,.053,(61.248+b)*.5,.461,.608,61.248-b,bed)
        broken(r,-.23,.23,-.261,b,61.283,.312,'cut')
        for u in range(4):
            t=b+.113+u*.117
            bar(0,-.092,t,.631-.035*u,.597-.044*u,.135,r.choice(groundstone))
        for z in (58.948,59.064,61.169,61.345):
            course(0,-.081,z,.463,.57,.109,r.choice(quarry))
        bar(0,-.043,61.671,.361,.421,.639,groundstone[2])
        for j in (-1,1):mould(.078*j,-.257,61.697,.057,.159,.028,.046,sandstone,8,.394)
        cyl(0,.0,62.231,.346,.613,shade,4,.026)
        for i in (.92,1.571,2.19,3.141):
            u=.251*cos(i);v=.251*sin(i)
            beam((u,v,61.992),(0,0,62.532),.021,groundstone[1],5)

def store(r):
    batch('02 · Store and sunken yard')
    box(6.447,.937,57.031,4.574,1.835,4.772,course_dark)
    dyed(r,4.103,8.775,.001,55.052,58.711)
    broken(r,4.056,8.809,-.009,58.597,59.429,.182,'ash',[(4.26,1.41),(6.736,1.06),(7.615,.802)])
    water(r,4.01,8.876,-.023,59.484,.146,.292)
    for x in (4.213,8.591):
        dressed(x,-.036,55.687,58.488,1 if x<5 else -1,r,.169)
        box(x,.759,59.276,.206,1.791,.477,sand[1])
        box(x,.771,59.548,.302,1.864,.083,darklime[2])
    for u in (5.93,7.216):
        grille(u,-.105,55.827,58.087,1.287,r,.082)
        for k in range(-8,9):
            # Diagonal security lattice between cast perimeter uprights.
            for side in (-1,1):
                a=max(-.635,(k*.184-1.098));b=min(.635,k*.184+1.098)
                if b>a:beam((u+a,-.184,56.957+side*(a-k*.184)),(u+b,-.184,56.957+side*(b-k*.184)),.007,footscrape,5)
        for j in (-1,0,1):box(u+j*.625,-.182,56.957,.042,.048,2.292,cooper)
        for z in (55.817,56.608,57.437,58.092):box(u,-.188,z,1.312,.05,.043,cooper)
    course(6.566,-.107,58.171,2.911,.245,.127,brown)
    for x in (5.195,7.942):bar(x,-.069,56.934,.148,.226,2.422,quarry[3])
    with frame(8.264,-.348,0):
        b=here(0,0)
        bar(0,-.009,b+.797,.499,.349,1.601,coal)
        bar(0,-.031,b+1.613,.522,.369,.077,cooper)
        bar(0,-.192,b+1.227,.389,.045,.489,footscrape)
        bar(0,-.224,b+1.321,.307,.038,.106,glasswall)
        bar(.102,-.212,b+.574,.168,.056,.099,blue)
        for u in (-.088,-.022,.047,.116):
            for h in (1.088,1.13,1.172):bar(u,-.245,b+h,.035,.017,.024,sandstone)
    # Lower parapet in front of the folded elevation.
    box(12.411,.141,54.516,7.371,.281,3.994,crust)
    broken(r,8.699,16.064,-.021,54.525,56.681,.231,'wet')
    water(r,8.695,16.068,.127,56.693,.155,.47)
    # Discontinuous vegetation rooted on the hidden bed, behind the coping.
    from school_apron import yard
    yard()
    box(8.732,.892,56.102,.243,1.839,1.186,sand[7])
    box(8.743,.932,56.74,.315,1.901,.129,capstone)
    with frame(11.558,-.457,0,-.159):
        z=here(0,0)
        cyl(0,0,z+1.537,.036,3.279,zincgrey,12)
        box(0,-.035,z+2.767,.475,.044,.508,blue)
        bar(0,-.068,z+2.707,.053,.022,.262,paper)
        bar(0,-.068,z+2.859,.285,.023,.052,paper)
        bar(0,-.09,z+2.852,.267,.023,.035,tagRed)
        bar(0,-.041,z+2.361,.476,.041,.216,paper)
        for i,q in enumerate(('Except','cycles')):label(q,0,-.072,z+2.413-i*.093,.083,cooper,0,.386,'Sans')
