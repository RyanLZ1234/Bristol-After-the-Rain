"""Bristol Marriott Royal Hotel, College Green.
Original block and the 1990s east extension. Front elevations in local metres
with z in OS datum. See royal_refs.txt for architectural references.
"""
from kit import *
from math import *
from random import Random

C='College Green | Royal Hotel'
def palette():
    global ash,pale,fine,tarn,lead,slate,iron,pearl,light,gold,panes,red,blue,rng
    rng=Random(1868)
    def m(name,c,k='trim'):return mat('Royal / '+name,c,k)
    ash=m('Honey limestone','B5A183','stone')
    pale=m('Bath limestone','CBB797','stone')
    fine=m('Carved mouldings','D6C5A5')
    tarn=m('Water staining','968468')
    lead=m('Valleys','53534F','metal')
    slate=m('West slate','46494E','slate')
    iron=m('Blackened steel','181D23','iron')
    pearl=m('Painted sash','DAD7C9','paint')
    gold=m('Old brass','B58C48','metal')
    light=m('Gaslight','FFD395','glow')
    panes=[m('Glazing '+str(i),c,'window') for i,c in enumerate(['323E42','454846','323332','2A3031','454139'])]
    red=m('Scarlet','AB322C','fabric')
    blue=m('Royal blue','1D2C48','fabric')

def panel(x,y,b,w,h,m):
    a=x-w*.5;c=x+w*.5
    face([(a,y,b),(c,y,b),(c,y,b+h),(a,y,b+h)],m)

def arch(x,z,r,h,t,y,d,m,n=13,key=False):
    for i in range(n):
        a=pi*i/n;b=pi*(i+1)/n
        K=key and (i==n//2)
        def p(u,q):return x+(r+q)*cos(u),z+(h+q)*sin(u)
        v=t+(.105 if K else 0)
        pts=[p(a,0),p(a,v),p(b,v),p(b,0)]
        mesh([(X,Y,Z) for Y in (y-(.08 if K else 0),y+d) for X,Z in pts],
             [(0,1,2,3),(4,7,6,5),(0,4,5,1),(2,6,7,3),(1,5,6,2),(3,7,4,0)],m)

def window(x,b,w,h,rise=0,style=1):
    # All lights are set back behind their masonry returns.
    m=rng.choice(panes);r=w*.5;z=b+h-rise
    panel(x,-.016,b,w,z-b+.01,m)
    if rise:
        face([(x+r*cos(pi*i/14),-.016,z+rise*sin(pi*i/14)) for i in range(15)],m)
        arch(x,z,r,rise,.137,-.194,.21,fine,key=True)
        arch(x,z,r-.037,rise-.037,.045,-.061,.057,pearl,10)
        box(x,-.083,z,w,.087,.074,pearl)
    else:
        box(x,-.12,z+.083,w+.32,.23,.173,fine)
    for s in (-1,1):
        box(x+s*(r-.029),-.054,(z+b)*.5,.064,.097,z-b,pearl)
        if style:
            box(x+s*(r+.073),-.089,(z+b)*.5,.149,.195,z-b,fine)
            if rise:box(x+s*(r+.073),-.121,z-.031,.248,.27,.13,tarn)
    box(x,-.072,b+h*.43,w,.109,.073,pearl)
    box(x,-.141,b-.067,w+.39,.321,.143,fine)
    if rng.random()<.32:
        panel(x,-.021,z-rng.uniform(.11,.27),w-.078,.104,tarn)
    if style==2:
        box(x,-.18,b+h+.203,w+.58,.397,.117,fine)
        box(x,-.172,b+h+.108,w+.45,.33,.112,tarn)
        for s in (-1,1):box(x+s*(r+.071),-.174,z-.07,.181,.335,.27,fine)

def pole(x,y,b,h,r=.154,metal=False):
    m=iron if metal else fine
    for z,a,c,t in [(0,1.54,1.54,.16),(.16,1.37,1.16,.13),(.29,1.22,1.22,.081),(.37,1.04,.94,h-.82),(h-.45,1.12,1.12,.067),(h-.39,.98,1.52,.238),(h-.15,1.5,1.6,.102)]:
        cyl(x,y,b+z+t/2,r*a,t,m,10,r*c)
    box(x,y,b+h-.036,r*3.27,r*3.27,.082,m)
    for i in range(5):
        a=tau*i/5
        cyl(x+r*1.06*sin(a),y+r*1.06*cos(a),b+h-.26,.044,.227,gold if metal else tarn,6,.069)

def balustrade(x,y,b,w):
    box(x,y,b+.04,w,.351,.13,tarn)
    box(x,y,b+.784,w,.32,.117,fine)
    n=max(2,round(w/.301))
    for j in range(n):
        X=x-w/2+(j+.5)*w/n
        if j%9==0 or j==n-1:
            box(X,y,b+.4,.332,.36,.83,fine)
            box(X,y,b+.84,.431,.411,.122,fine)
        else:
            for z,t,r,r2 in [(.1,.16,.067,.061),(.26,.15,.061,.117),(.41,.155,.117,.052),(.565,.181,.052,.082)]:
                cyl(X,y,b+z+t/2,r,t,fine,7,r2)

def cornice(x,w,b,top=False):
    for z,d,t,m in [(-.39,.29,.12,fine),(-.18,.34,.334,tarn),(-.02,.59,.123,fine),(.115,.71,.128,fine),(.193,.763,.045,lead)]:
        box(x,-d/2,b+z,w+.03,d,t,m)
    n=round(w/.26)
    for i in range(n):
        X=x+((i+.5)/n-.5)*w
        box(X,-.39,b-.122,.147,.18,.17,fine)
        if i%3==0:
            box(X,-.32,b-.367,.175,.371,.356,fine)
            beam((X-.097,-.43,b-.29),(X+.097,-.43,b-.29),.112,tarn)
    if top:balustrade(x,-.288,b+.186,w)

def pediment(x,z,w,curve=False):
    box(x,-.18,z,w,.427,.156,fine)
    box(x,-.169,z-.125,w-.174,.331,.112,tarn)
    if curve:
        # Shallow curved pediment above first-floor oriel centre.
        arch(x,z,w*.494,.358,.106,-.386,.34,fine,15)
    else:
        face([(x-w/2,-.217,z),(x+w/2,-.217,z),(x,-.217,z+.49)],tarn)
        for s in (-1,1):
            with frame(x+s*w/4,-.256,z+.273,0,s*atan2(.494,w*.5)):
                box(0,0,0,hypot(.494,w*.5)+.13,.36,.137,fine)

def bandedPier(x):
    box(x,-.059,25.54,.549,.208,17.17,tarn)
    for i in range(46):
        z=17.2+.363*i
        box(x,-.109,z,.561,.257,.327,fine if i%7 else pale)
        box(x,-.249,z,.484,.058,.25,pale)
    box(x,-.075,36.324,.526,.178,3.75,fine)
    box(x,-.172,36.319,.371,.06,2.986,tarn)
    box(x,-.207,36.319,.284,.057,2.88,pale)
    for z,d,t in [(34.57,.702,.163),(34.73,.61,.154),(37.34,.621,.169),(37.54,.732,.224)]:
        box(x,-.123,z,d,.63,t,fine)

def upper(w,xx,pier=True):
    # Upper sash-ranges above the canted bays.
    for x in xx:
        window(x,27.81,1.368,2.712,0,2)
        window(x,31.591,1.321,1.823,.095)
        window(x,35.111,1.291,2.135,.626)
    for z,d,t in [(31.375,.25,.181),(34,.281,.092),(34.66,.237,.139)]:
        box(0,-d/2,z,w,d,t,fine)
    cornice(0,w,34.336)
    cornice(0,w,37.823,True)
    if pier:
        for s in (-1,1):bandedPier(s*(w*.5-.29))

def bay(x,w):
    with frame(x,-1.73,0):
        upper(w,[-2.55,0,2.55])
        for k in range(12):
            box(0,-.043,17.46+.427*k,w-.951,.144,.397,ash if k%4==0 else pale)
        pts=[(-2.52,.04),(-1.075,-1.457),(1.075,-1.457),(2.52,.04)]
        prism(pts,12,26.75,pale)
        for j,(a,b) in enumerate(zip(pts,pts[1:])):
            with frame((a[0]+b[0])/2,(a[1]+b[1])/2,0,atan2(b[1]-a[1],b[0]-a[0])):
                L=dist(a,b)
                window(0,18.482,1.495,3.24,.742)
                window(0,23.095,1.455,2.938,.712)
                for z,d,t,m in [(18.127,.28,.244,fine),(22.171,.246,.261,tarn),(22.373,.363,.178,fine),(22.557,.46,.082,lead),(26.36,.256,.177,tarn),(26.54,.351,.201,fine),(26.735,.421,.112,fine)]:
                    box(0,-d*.5,z,L+.78*d,d,t,m)
                balustrade(0,-.203,26.809,L+.171)
                if j==1:
                    with frame(0,-.308,-.011):pediment(0,26.67,2.351,True)
        for X,Y in pts:
            for z,h in [(18.228,3.92),(22.539,3.736)]:
                pole(X,Y-.1,z,h,.158)
        for s in (-1,1):
            box(s*(w*.5-.75),-.243,22.453,1.688,.594,.285,fine)
            box(s*(w*.5-.75),-.138,26.755,1.661,.399,.158,fine)
        pediment(0,30.755,2.241,True)

def flags(x,s):
    p=(x,-2.73,26.94);q=(x+s*.45,-4.39,30.3)
    beam(p,q,.034,pearl);sphere(*q,.072,.072,.072,gold)
    # Flags draped from inclined poles.
    for i in range(10):
        def P(k,t):
            u=k*.1
            return (q[0]-.212*s*u-1.191*t,q[1]+.793*u-.197*sin(t*pi*3+u)+.18*u*t,q[2]-1.594*u-t*1.693)
        for j in range(10):
            face([P(i,j*.1),P(i+1,j*.1),P(i+1,(j+1)*.1),P(i,(j+1)*.1)],red if (i in (4,5) or j in (4,5)) else (pearl if s==1 or i in (3,6) or j in (3,6) or i==j or i==9-j else blue))

def entrance():
    setgroup(C,'Hawtin | Venetian entrance and porte-cochere')
    for s in (-1,1):
        window(5.315*s,18.47,1.74,3.14,.864)
        window(5.315*s,23.05,1.694,2.785,.814)
        pediment(5.315*s,26.299,2.467)
        window(1.82*s,18.527,1.148,2.821,.58)
        pole(2.622*s,-.174,17.981,4.119)
    window(0,17.711,2.025,3.848,.958)
    for x in (-1.989,0,1.989):
        window(x,23.034,1.505,2.798,.724)
        pediment(x,26.237,1.861,not x)
    for x in (-2.915,-.999,.999,2.915):
        pole(x,-.173,22.79,3.144,.128)
    box(0,-.149,22.464,14.329,.339,.258,fine)
    box(0,-1.328,16.375,12.776,2.64,3.359,pale)
    for i in range(7):
        z=18.076-i*.156
        box(0,-2.768-.335*i,(z+16.61)/2,4.736,.399,z-16.61,tarn)
        box(0,-2.96-.335*i,z-.012,4.755,.051,.029,fine)
        for sign in (-1,1):box(sign*2.386,-2.768-.335*i,(z+16.61)/2,.206,.399,z-16.451,pale)
    for s in (-1,1):
        box(4.419*s,-2.608,17.275,3.845,.368,2.89,pale)
        balustrade(4.419*s,-2.608,18.39,3.845)
        for x in (2.32,3.979):
            pole(s*x,-3.943,17.095,5.038,.108,True)
            cyl(s*x,-3.943,19.983,.092,4.475,iron)
        for j in range(10):
            p=(2.42*s,-2.542-j*.255,18.115-j*.109)
            beam(p,(p[0],p[1],p[2]+.86),.023,iron,6)
        beam((2.42*s,-2.542,18.989),(2.42*s,-4.875,18.001),.055,iron)
    for x in (-.61,.61):box(x,-.092,19.445,.055,.108,2.919,gold)
    box(0,-2.155,22.46,8.783,4.45,.659,iron)
    for z in (22.067,22.811):
        box(0,-2.16,z,8.941,4.54,.091,iron)
        box(0,-4.432,z,8.771,.045,.017,gold)
    label('MARRIOTT',-1.84,-4.398,22.427,.435,light,0,3.734,'Carved')
    label('BRISTOL ROYAL',1.871,-4.398,22.427,.347,light,0,3.675,'Roman')
    for x in (-3.91,-1.981,0,1.981,3.91):
        for y in (-1.057,-3.629):
            cyl(x,y,22.014,.079,.053,light)
    for s in (-1,1):
        with frame(1.478*s,-4.371,23.253,0,s*.264):box(0,0,0,2.89,.162,.16,iron)
        X=3.948*s
        for i in range(10):
            a=pi*i/20
            b=a+pi/20
            beam((X-s*.794*(1-cos(a)),-3.952,21.244+.794*sin(a)),(X-s*.794*(1-cos(b)),-3.952,21.244+.794*sin(b)),.057,iron,7)
        for j in range(9):
            beam((s*2.333,-3.93+j*.424,21.902),(s*3.99,-3.93+j*.424,21.902),.036,iron)
    face([(-2.91,-4.326,22.825),(2.91,-4.326,22.825),(0,-4.326,23.627)],iron)
    sphere(0,-4.313,22.849,.502,.12,.479,iron)
    sphere(0,-4.414,22.85,.386,.053,.372,gold)
    label("M",0,-4.484,22.904,.664,iron,0,.54,"Carved")
    box(0,-4.36,22.874,2.69,.106,.215,iron)

def roof():
    setgroup(C,'Hawtin | balustrade, dormers and ridge stacks')
    F=[(-15.502,-.81,38.04),(15.724,-.81,38.04),(15.724,14.61,38.04),(-15.502,14.61,38.04)]
    R=[(-10.842,4.96,41.972),(11.03,4.96,41.972),(11.03,10.24,41.972),(-10.842,10.24,41.972)]
    face(R,lead)
    for i in range(4):
        face([F[i-1],F[i],R[i],R[i-1]],slate)
        beam(F[i],R[i],.076,lead)
    for x in (-11.47,-5.11,0,5.11,11.47):
        with frame(x,.697,38.334):
            box(0,1.22,.961,1.731,2.5,1.893,tarn)
            with frame(0,-.03,0):window(0,.279,1.25,1.422)
            pediment(0,1.99,2.037)
            box(0,1.012,2,2.037,2.375,.156,slate)
    for x,y in [(-14.465,7.3),(-7.194,3.297),(.123,6.08),(7.252,3.297),(14.667,11.97)]:
        box(x,y,40.695,.766,2.644,4.689,ash)
        for z,w,h in [(42.32,.855,.176),(42.79,.909,.223),(43.051,1.068,.141)]:
            box(x,y,z,w,2.763,h,tarn)
        for j in range(4):
            cyl(x,y+(j-1.5)*.583,43.253,.145,.364,lead,9)

def gallery(P):
    setgroup(C,'Denny and Bryan | College Green eastern extension')
    for i in range(len(P)):
        if 3<=i<=19:continue
        a=P[(i+1)%len(P)]
        b=P[i]
        w=dist(a,b)
        if w<1.817:continue
        tower=46<=i<=50
        show=39<=i<=55 or i<4 or 20<=i<24
        with frame((a[0]+b[0])/2,(a[1]+b[1])/2,0,atan2(b[1]-a[1],b[0]-a[0])):
            for z,d,h,m in [(15.381,.141,.306,tarn),(21.17,.231,.19,fine),(30.87,.182,.179,fine),(34.062,.337,.334,tarn),(34.312,.463,.151,fine),(34.461,.475,.051,lead)]:
                box(0,-d/2,z,w+d*.601,d,h,m)
            count=round(w/3.18) if w>5 else 1
            if tower:count=2
            for j in range(count):
                x=((j+.5)/count-.5)*w
                for k in range(6):
                    z=15.689+3.112*k
                    if k==0 and i<25:continue
                    rise=.581 if show and k in [0,5] else 0
                    if k==0 and show:
                        z=16.021
                        rise=.564
                        if 40<=i<=46:
                            z=16.376
                    if k==1 and show:z=18.941
                    ww=min(1.35,w/count*.672)
                    if show:
                        window(x,z,ww,2.166,rise,1)
                    else:
                        panel(x,-.029,z,ww,2.066,rng.choice(panes))
                        panel(x,-.044,z+1.017,ww,.076,pearl)
                        box(x,-.068,z-.031,ww+.22,.171,.14,fine)
            if show:
                for s in (-1,1):
                    x=s*(w/2-.153)
                    box(x,-.069,24.74,.293,.164,18.557,pale)
                    box(x,-.167,33.645,.414,.331,.382,fine)
                if w>=5:
                    for j in range(round(w/.488)):
                        box(((j+.5)/round(w/.488)-.5)*w,-.291,33.837,.144,.314,.251,fine)
    # Roof platforms are set behind the cornice rather than over the octagon.
    R=[(-28.325,-258.94),(-8.245,-253.926),(-7.06,-258.703),(2.665,-267.312),(-9.71,-310.506),(-22.253,-304.522),(-11.819,-272.574),(-24.403,-274.4)]
    prism(R,34.267,37.389,slate)
    face([(x,y,37.401) for x,y in R],lead)
    for a,b in zip(R,R[1:]+R[:1]):
        w=dist(a,b)
        with frame((a[0]+b[0])/2,(a[1]+b[1])/2,0,atan2(a[1]-b[1],a[0]-b[0])):
            box(0,-.077,37.371,w,.228,.203,lead)
            for j in range(round(w/3.22)):
                x=w*((j+.5)/round(w/3.22)-.5)
                box(x,-.172,35.972,1.584,.739,2.07,lead)
                with frame(x,-.551,0):
                    window(0,35.197,1.192,1.617)
                    box(0,-.169,37.008,1.776,.39,.085,lead)
    setgroup(C,'Eastern turret | lead dome and ribs')
    with frame(-1.784,-259.913,0,-.033):
        with frame(0,0,0,pi/8):
            cyl(0,0,35.289,5.105,1.956,pale,8)
            cyl(0,0,36.251,5.329,.265,fine,8)
            cyl(0,0,36.476,5.588,.21,lead,8)
        for j in range(8):
            with frame(0,0,0,j*pi/4):
                for x in (-.941,.941):
                    panel(x,-4.732,34.819,1.391,1.183,rng.choice(panes))
                    panel(x,-4.748,35.516,1.392,.052,pearl)
        # Eight sided lead roof with a low lantern.
        for j in range(8):
            a=pi/8+j*pi/4
            b=a+pi/4
            def P(t,u):return (5.495*cos(t)*cos(u),5.495*sin(t)*cos(u),36.58+4.346*sin(u))
            for k in range(9):
                u=1.411*k/9;v=1.411*(k+1)/9
                face([P(a,u),P(b,u),P(b,v),P(a,v)],slate)
                beam(P(a,u),P(a,v),.057,lead)
        cyl(0,0,40.965,.998,.268,lead,8)
        cyl(0,0,41.207,.922,.271,slate,8,.245)
        cyl(0,0,41.587,.066,.689,lead)
        sphere(0,0,41.933,.123,.123,.132,gold)

def build():
    palette()
    P=next(b['pts'] for b in city['buildings'] if b['id']==22751061)
    setgroup(C,'Hotel | envelope and service courts')
    # Canted bays stop at the first floor. Omit their footprint in the upper massing.
    poly=P[:4]+P[20:]
    prism(poly,6,34.409,ash)
    face([(x,y,34.412) for x,y in reversed(poly)],lead)
    gallery(P)
    with frame(-51.877,-265.675,0,atan2(-.2555,-.9666)):
        setgroup(C,'Hawtin | principal block and upper sashes')
        # Wing offsets, canted bays and centre axis from the surveyed footprint.
        prism([(-15.639,0),(15.997,0),(15.997,13.236),(-15.639,13.236)],12,38.084,pale)
        prism([(-14.161,12.096),(15.992,12.096),(15.992,22.412),(-14.161,22.412)],33,37.555,ash)
        for x,w in [(-11.36,8.562),(11.551,8.909)]:
            box(x,-.798,25.022,w,1.864,26.126,pale)
        upper(14.19,[-5.332,-2.072,0,2.072,5.332],False)
        for x in (-3.16,3.16):
            box(x,-.045,29.255,.265,.172,3.611,pale)
        pediment(0,30.735,2.132,True)
        for x,a,y in [(-15.639,-pi/2,5.745),(16.009,pi/2,5.74)]:
            # Three-window returns. The 1991 service court is recessed here.
            with frame(x,y,0,a):
                upper(14.838,[-4.472,0,4.472],False)
                for X in (-4.472,0,4.472):
                    window(X,18.551,1.645,3.039,.81)
                    window(X,23.061,1.622,2.779,.761)
                    pediment(X,26.372,2.182,X==0)
                for X in (-7.141,7.141):bandedPier(X)
        setgroup(C,'Hawtin | canted wings and Corinthian columns')
        bay(-11.36,8.562)
        bay(11.551,8.909)
        for s in (-1,1):flags(10.14*s,s)
        entrance()
        roof()
        setgroup(C,'Hotel | forecourt and baluster wall')
        box(0,-2.462,15.288,32.466,4.924,3.606,tarn)
        for s in (-1,1):
            for y in (-4.11,-3.43):
                box(s*6.377,y,17.395,.802,.83,.732,tarn)
                box(s*6.377,y,17.761,.995,.986,.116,fine)
                box(s*6.377,y,17.953,.557,.553,.277,pale)
        for xx in (-5.36,5.36):
            cyl(xx,-1.89,18.351,.303,.571,iron,12,.456)
            cyl(xx,-1.89,18.647,.481,.097,iron,12)
            sphere(xx,-1.89,19.117,.493,.493,.591,mat('Royal / Yew','263A26','leaf'))
        for s in (-1,1):
            box(11.579*s,-3.435,17.419,8.686,.45,1.021,pale)
            balustrade(11.579*s,-3.435,17.887,8.755)
            for x in (7.489,15.673):
                box(x*s,-3.434,17.781,.562,.563,1.557,pale)
                box(x*s,-3.434,18.581,.687,.696,.118,fine)
                with frame(x*s,-3.434,18.65):
                    cyl(0,0,.098,.186,.187,iron)
                    cyl(0,0,.312,.044,.311,iron)
                    cyl(0,0,.63,.137,.329,light,6,.209)
                    cyl(0,0,.852,.262,.132,iron,6,.054)
        # Sloped threshold for the lower driveway.
        for j in range(32):
            x=-16.233+32.466*j/32
            X=x+32.466/32
            def A(u):return u,-4.924,17.091
            def B(u):
                px=-51.877-.9666*u-.2555*8.21;py=-265.675-.2555*u+.9666*8.21
                return u,-8.21,ground(px,py)-.054
            face([A(x),B(x),B(X),A(X)],tarn)
            if j in [0,31]:
                u=x if j==0 else X
                face([A(u),B(u),(u,-8.21,13.673),(u,-4.924,13.673)],ash)
        # Between the 19th century wing and the Denny/Bryan extension.
        box(-19.926,.054,17.324,8.702,1.376,4.049,pale)
        with frame(-19.926,-.638,0):
            window(0,15.487,3.853,3.489,1.007)
            box(0,-.139,19.318,9.15,.699,.192,fine)
            for i in range(34):box(-4.17+i*.251,-.017,19.862,.037,.037,1.052,iron)
            box(0,0,20.432,8.656,.074,.072,iron)
