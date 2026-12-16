"""St George's, Great George Street. Geometric interpretation of HE 1202248.
Tetrastyle portico, circular ventilated lantern, seven-bay flank walls,
west entrance and the separate contemporary foyer. No photographic textures.
"""
from george_fabric import *
Z=gg.FLOOR
W=19.378
D=30.071
y0=31.746
y1=y0+D
cornice=m('St George / weathering at head','948673','stone.coping')
greygold=m('St George / damp Bath','AD9B7A','stone.soiled')
porch=m('St George / west front','BAA787','stone.ashlar')
pristine=m('St George / Portland repairs','CBBDA4','stone.bath')
rooflead=m('St George / worn lead','74756F','metal')
green=m('St George / salts','656B57','verdigris')
wood=m('St George / doors','7E8581','paint')
archstone=m('St George / hood','9E8C6D','stone.bath')
slate=m('St George / slate','595755','slate')
def doric(x,y,base,high,k):
    # Twenty arrises, a gently swelling shaft and a turned echinus.
    box(x,y,base+.109,1.453,1.428,.231,cut[(k+2)%5])
    box(x,y,base+.228,1.389,1.373,.078,cut[3])
    top=high-.583
    n=20;f=6
    pts=[];faces=[]
    for i in range(12):
        t=i/11
        rad=.615-.113*t+.016*sin(t*pi)
        for j in range(n*f):
            u=tau*j/(n*f);r=rad*(1-.052*sin(pi*(j%f)/f)**.78)
            pts.append((x+r*cos(u),y+r*sin(u),base+.256+(top-base-.256)*t))
            if i:
                j0=(i-1)*n*f+j
                j1=(i-1)*n*f+(j+1)%(n*f)
                faces.append((j0,j1,j1+n*f,j0+n*f))
    mesh(pts,faces,[walling[(k+3)%len(walling)] if j//(n*f)==0 else pristine for j in range(len(faces))])
    for a,b,r,s in [(0,.081,.507,.503),(.081,.131,.537,.536),(.131,.169,.546,.545),(.169,.213,.567,.554),(.213,.278,.56,.617),(.278,.357,.617,.661),(.357,.412,.661,.679)]:
        cyl(x,y,top+(a+b)*.5,r,b-a+.001,pristine,36,s)
    box(x,y,high-.087,1.39,1.39,.18,pristine)
def lantern():
    setgroup(VENUE,'Drum  /  blind lights, louvres and lead dome')
    # Four of eight openings are louvred. A square shoe spreads the load.
    with frame(.087,33.12,0.,0.):
        for z,w,h,M in [(53.057,5.366,2.791,porch),(54.415,5.598,.168,cornice),(54.544,5.587,.103,lead)]:
            box(0,0,z,w,w,h,M)
        for a,b,r,R,M in [(54.49,54.69,2.396,2.39,archstone),(54.69,54.88,2.424,2.35,freestone),
                          (54.86,59.801,2.195,2.19,pristine),(59.756,59.906,2.37,2.386,archstone),
                          (59.906,60.481,2.328,2.322,pristine),(60.481,60.643,2.35,2.472,archstone),
                          (60.643,60.821,2.478,2.479,pristine),(60.821,60.873,2.53,2.541,cornice)]:
            cyl(0,0,(a+b)*.5,r,b-a,M,64,R)
        for j in range(8):
            with frame(0,0,0,j*pi/4):
                # Stone piers are on the circular drum, not paper decorations.
                for s in (-1,1):
                    bar(s*.569,-2.187,57.886,.144,.214,2.803,pristine)
                bar(0,-2.161,57.887,1.044,.123,2.688,dark if j%2==0 else archstone)
                if j%2==0:
                    for n in range(16):
                        with frame(0,-2.25,56.646+.16*n,0,0,-.483):
                            box(0,0,0,1.,.143,.038,cream_louvre)
                    box(0,-2.279,57.874,.053,.117,2.6,cream_louvre)
                else:bar(0,-2.221,57.816,.971,.044,2.49,porch)
                for h,w,c in [(56.442,1.373,.118),(59.263,1.311,.163),(59.392,1.461,.099)]:
                    box(0,-2.153,h,w,.297,c,cornice if h<57 else pristine)
                with frame(0,0,0,pi/8):
                    pier(0,-2.19,54.88,4.948,.697,pristine,pristine)
                    box(0,-2.347,60.938,.438,.342,.308,archstone)
                    sphere(0,-2.35,61.154,.118,.122,.152,archstone)
        for i in range(12):
            a=i*pi/24;b=(i+1)*pi/24
            z0=60.86+1.337*sin(a);z1=60.86+1.337*sin(b)
            cyl(0.,0.,(z0+z1)/2,2.393*cos(a),z1-z0,rooflead,64,2.393*cos(b))
        for a in np.arange(0,tau,tau/16):
            p=None
            for t in np.linspace(0,pi/2,10):
                q=(2.411*cos(t)*cos(a),2.411*cos(t)*sin(a),60.86+1.366*sin(t))
                if p:beam(p,q,.023,green,6)
                p=q
        cyl(0,0,62.234,.194,.271,rooflead,16,.127)
        beam((0,0,62.243),(0,0,63.384),.041,bronze)
        beam((-.345,0,63.001),(.345,0,63.001),.043,bronze)
cream_louvre=m('St George / painted air grilles','A59E8F','paint')
def ribbon(x,y,base,h,w,order):
    """Original printed textile. A different phase of three coloured
    waveforms on each hanging. The narrow splits let daylight through."""
    ink=colours('Concert / cloth','D6CCB2 749D94 8C3759 326578 C08043 C66860 465075 BCCAC2 31635D','fabric')
    verts=[];faces=[];materials=[]
    n=33;v=82
    for j in range(v+1):
        for i in range(n+1):
            u=i/n-.5;t=j/v
            f=(.047*sin(2*pi*t+order)+.026*sin(6*pi*u+order*2)+.012*sin(2*pi*(t+u)))*sin(t*pi)
            verts.append((x+u*w,y+f,base+t*h))
            if not i or not j:continue
            k=j*(n+1)+i
            faces.append((k-n-2,k-n-1,k,k-1))
            a=u+.384*sin(t*8.44+order*1.43)+.12*cos(20*t+order)+.06*sin(t*30+2*order)
            M=7 if t<.36 else 0
            if abs(a)<.227:M=[3,2,6][order] if a<.06 else [1,5,1][order]
            if .24<a<.32:M=[2,4,3][order]
            if -.319<a<-.275:M=8
            if .082<hypot(u+.161-.31*order*.5,(t-.271-order*.192)*h/w)<.276:M=[5,3,4][order]
            materials.append(ink[M])
    mesh(verts,faces,materials)
    for z in (base,base+h):
        beam((x-w*.541,y,z),(x+w*.541,y,z),.024,zinc,7)
    for a in (-.39,.39):beam((x+a*w,y,base+h),(x+a*w,y,base+h+.453),.006,iron,5)
def portico():
    setgroup(VENUE,'Tetrastyle portico  /  weathered limestone')
    w=11.987;d=y0-27.078
    box(0,27.078+d*.5,Z-.166,w+.624,d+.12,.313,floorstone)
    box(0,27.078+d*.5,Z-1.842,w+.351,d+.048,3.092,basecourse)
    for j in range(3):
        for i in range(9):
            box((i-4)*1.388,27.044+(j+.5)*d/3,Z-.053,1.382,d/3-.008,.112,cut[(j+i*3)%5])
    col=3.531
    for j in range(4):doric((j-1.5)*col,27.873,Z,47.945,j)
    for q in (-1,0,1):ribbon(q*col,27.504,42.327,4.958,1.622,q+1)
    for h,dep,th,matl in [(48.373,.0,.868,pristine),(48.843,.098,.118,archstone),
                            (49.326,.03,.857,pristine),(49.833,.188,.16,archstone),
                            (49.994,.257,.177,pristine),(50.122,.362,.087,green)]:
        box(0,27.078+d/2-dep/2,h,w+dep*2,d+dep,th,matl)
    for i in range(7):
        X=col*.5*(i-3)
        box(X,27.012,49.331,.652,.163,.839,pristine)
        for offset in (-.217,0,.217):box(X+offset,26.891,49.315,.12,.158,.814,pristine)
        box(X,26.945,48.771,.734,.271,.086,pristine)
        for dx in np.linspace(-.273,.273,6):
            cyl(X+dx,26.943,48.685,.03,.103,pristine,8,.024)
    for s in [-1,1]:
        for i in range(3):
            with frame(s*5.93,28.471+i*1.414,0,s*pi/2):
                for k in (-1,0,1):box(k*.191,-.128,49.33,.11,.17,.789,pristine)
    pediment(0,26.971,50.158,w+.41,2.217,pristine)
    for s in (-1,1):
        for z,h,dep,matl in [(50.19,.15,.324,pristine),(50.326,.116,.443,cornice),(50.396,.048,.461,green)]:
            slope((0,26.788,z+2.223),(s*6.306,26.788,z),dep,h,matl)
        g=[(0,26.811,52.568),(s*6.332,26.811,50.321),(s*6.332,34.378,50.321),(0,34.378,52.568)]
        face(g[::s],slate)
        face([(s*6.034,27.076,49.927),(s*6.034,31.901,49.927),(s*6.034,31.901,50.378),(s*6.034,27.076,50.378)][::s],cornice)
        for j in range(10):
            X=s*(j+.5)*.586;K=52.598-abs(X)*.3549
            beam((X,26.838,K),(X,32.802,K),.022,rooflead,5)
    # Roof underside and shadowed inner structure of the colonnade.
    for i in range(4):box((i-1.5)*col,29.585,47.835,.468,4.291,.269,soffit)
    for j in range(3):
        for i in range(4):
            box((j-1)*col,28.+i*1.017,47.914,3.021,.936,.088,soffit)


def openings(W,x,z,t,w,r,mode=0):
    ar=w*.5 if mode else 0.
    W.open(x,w,z,t,r.choice(pane) if mode!=2 else washed,.204,ar,trim=archstone)
    if mode!=2:
        sash(x,w-.089,z+.059,t-.031,.196,r,cream_louvre,5 if mode else 4,7 if mode else 4,ar)
        if ar:harp(x,.122,t,w-.078,ar-.05,cream_louvre)
    else:
        bar(x,.183,(t+z)*.5,w-.036,.037,t-z,greygold)
    for s in (-1,1):bar(x+s*(w/2+.054),-.025,(z+t)*.5,.123,.091,t-z,pristine)
    if ar:
        mould(x,-.023,t,w*.5,ar,.102,.089,pristine,24)
        mould(x,-.072,t,w*.5+.088,ar+.088,.047,.132,archstone,24)
    else:bar(x,-.014,t+.048,w+.211,.108,.106,pristine)
    bar(x,-.077,z-.069,w+.364,.246,.138,cornice)

def entrance(W,x,z,w,S=False):
    t=z+(2.571 if S else 2.752)
    W.open(x,w,z,t,dark,.319)
    bar(x,.276,(z+t)/2,w,.112,t-z,wood)
    for s in (-1,1):
        u=x+s*w*.236
        for f,g in ([(.388,.916)] if S else [(.465,.826),(1.59,.832)]):
            bar(u,.181,z+f+g/2,w*.304,.138,g,glassdoor)
            bar(u,.112,z+f+g*.5,w*.313,.042,.034,cream_louvre)
        bar(x+s*.094,.117,z+1.12,.043,.141,.372,brass)
        bar(x+s*(w/2+.114),-.036,(z+t)/2,.246,.167,t-z+.071,soffit)
        bar(x+s*(w/2+.214),-.104,(z+t)/2,.084,.156,t-z+.052,pristine)
        if S:
            for h,a,b in ((0,.38,.251),(t-z-.146,.441,.295)):
                bar(x+s*(w/2+.297),-.051,z+h,a,.266,b,archstone)
            bar(x+s*(w/2+.307),-.12,(z+t)/2,.206,.228,t-z-.426,pristine)
    for h,w0,d,body in [(t+.102,w+.594,.204,archstone),(t+.276,w+.747,.419,pristine),
                       (t+.354,w+.819,.471,cornice)]:
        bar(x,.017-d*.5,h,w0,d,.14 if h<t+.326 else .07,body)
    box(x,-.056,z-.037,w+.39,.687,.078,cut[1])
    bar(x,.114,(z+t)/2,.067,.049,t-z,cream_louvre)

def bevels(w,r,foundation=39.426,base=34.11,wall=porch):
    # Outer faces wrap the four return corners; the shoulder below the
    # upper lights is continuous even where later additions meet the wall.
    bar(w/2,-.023,(base+foundation)/2,w,.081,foundation-base,basecourse)
    n=max(1,round((foundation-base)/.433))
    q=(foundation-base)/n
    for j in range(n):
        bar(w/2,-.053,base+q*(j+.5),w,.166,q-.019,walling[j%5] if j>=n-4 else scoria)
    for h,w0,d,H,M in [(foundation-.103,w+.291,.391,.268,archstone),
        (foundation+.038,w+.324,.453,.119,cornice),(43.252,w+.231,.274,.223,pristine),
        (43.376,w+.32,.372,.076,archstone),(49.61,w+.222,.25,.215,archstone),
        (49.829,w+.465,.474,.191,pristine),(49.987,w+.737,.751,.154,cornice)]:
        bar(w/2,-.011,h,w0,d,H,M)
    parapet_cap(w/2,w+.184,.07,50.015,.822,.391,greygold,cornice)
def side(k,r):
    W0=Ashlar(D,39.373,50.281,porch if k>0 else greygold)
    for i in range(7):
        x=2.91+(D-5.82)*i/6
        openings(W0,x,40.181,42.564,2.031,r)
        openings(W0,x,44.017,47.255,2.058,r,1)
        if i%2==0:
            outlet(x-1.449,-.257,37.751+(i*.347 if k>0 else (6-i)*.347),49.772)
    W0.finish()
    bevels(D,r)
    for x in [.381,D-.381]:bar(x,-.024,44.582,.689,.139,10.28,washed)
def front(r):
    with frame(-W/2,y0,0):
        A=Ashlar(W,39.403,50.115,porch)
        for i in (-1,0,1):
            x=W/2+3.531*i
            entrance(A,x,Z,1.859)
            openings(A,x,43.735,47.032,1.98,r,1)
        A.finish()
        bevels(W,r)
        for x in [W/2-6.442,W/2+6.442]:
            outlet(x,-.271,37.37,49.71)
        for x in [W/2-5.411,W/2+5.411]:
            bar(x,-.119,Z+4.089,.864,.371,8.285,washed)
    with frame(W/2,y0,0,pi/2):side(1,r)
    with frame(-W/2,y1,0,-pi/2):side(-1,r)
    box(0,y0+D/2,49.913,W-.533,D-.357,.63,soffit)
    with frame(0,y0+D/2,0,pi/2):
        hips(0,0,50.457,D-.017,W-.22,53.541,5.324,slate)
        for sign in [-1,1]:
            for i in range(-17,18):
                X=i*.534
                beam((X,0.,53.563),(X,sign*(W/2-.132),50.471),.026,rooflead,6)
        box(0,0,50.35,D-.25,W-.27,.274,dark)

def rear(r):
    setgroup(VENUE,'West end  /  flanking staircases and pilasters')
    # At Charlotte Street the ground is almost level with the doors.
    with frame(W/2,y1,0,pi):
        A=Ashlar(W,39.383,50.128,washed)
        for s in [-1,1]:
            x=W/2+s*6.32
            entrance(A,x,41.856,1.543)
            openings(A,x,45.686,48.044,1.706,r,2)
        A.finish()
        for h,w,m0 in [(45.334,.21,pristine),(49.909,.144,cornice)]:
            bar(W/2,-.023,h,W+.443,.46,w,m0)
        bar(W/2,-.026,37.142,W,.27,4.931,basecourse)
        parapet_cap(W/2,W,.074,50.046,.861,.392,greygold)
        for s in [-1,1]:
            x=W/2+s*6.361
            for j in range(5):
                a=41.856-.151*j
                box(x,-.276-j*.336,a-.575,2.027+.11*j,.693,1.153,scoria)
                box(x,-.275-j*.336,a-.046,2.125+.11*j,.697,.096,cut[(j+1)%6])
            outlet(x+s*2.84,-.204,40.438,49.886)
    with frame(3.762,y1+3.69,0,pi):
        A=Ashlar(7.524,38.12,50.824,porch)
        entrance(A,3.762,42.215,1.976,True)
        openings(A,3.762,46.002,48.132,2.276,r,1)
        A.finish()
        for x in [.488,7.036]:
            pier(x,-.094,42.084,7.828,.682,porch,pristine)
        for h,d,w in [(42.003,.278,.334),(45.819,.376,.14),(49.995,.488,.217),(50.776,.501,.196)]:
            bar(3.762,-.05,h,7.524+d,d,w,cornice)
        for x,s in [(0,-1),(7.524,1)]:
            with frame(x,0,0,pi/2 if s>0 else -pi/2):
                skin((0 if s>0 else -3.72),(3.72 if s>0 else 0),37.238,50.84,porch)
        box(3.762,1.832,50.799,7.644,3.757,.224,rooflead)
        box(3.762,-.738,41.173,3.268,1.652,2.073,archstone)
        for s in (-1,1):
            for i in range(6):
                X=3.762+s*(1.751+.335*i);H=42.216-.153*i
                box(X,-.824,H-.638,.371,1.605+.094*i,1.17,basecourse)
                box(X,-.824,H-.051,.371,1.66+.094*i,.106,cut[2+i%4])
            fence((3.762+s*1.59,-1.574,42.21),(3.762+s*3.739,-1.847,41.313),.913,.187,head=0)
        fence((2.133,-1.535,42.216),(5.382,-1.535,42.216),.928,.16,head=0)

def foyer():
    # The narrow return links the glazed foyer to the original crypt.
    setgroup(VENUE,'The extension  /  foyer, return and glazed courtyard')
    M=m('St George / ash screens','927455','paint')
    body=m('St George / extension','B69974','stone.ashlar')
    glass1=m('St George / foyer','4A5759','window')
    l=9.651;u=23.452
    plan=[(l,40.482),(12.17,40.482),(12.17,37.458),(u,37.458),(u,50.403),(l,50.403)]
    prism(plan,34.85,37.814,basecourse)
    prism(plan,44.312,44.696,body)
    prism(plan,44.696,44.72,lead)
    for (x,y),(X,Y) in zip(plan,plan[1:]+plan[:1]):
        w=hypot(X-x,Y-y);n=max(1,round(w/1.259))
        with frame(x,y,0,atan2(Y-y,X-x)):
            for j in range(n):
                a=(j+.5)*w/n
                if x==u and (j<=3 or j>8) or y>49 and j>3:
                    bar(a,.047,41.044,w/n,.247,6.604,body)
                    continue
                bar(a,.068,41.036,w/n,.052,6.597,glass1)
                for q in (37.941,40.531,44.219):bar(a,-.009,q,w/n,.195,.107,anthracite)
                bar(a-w/n/2,-.034,41.036,.061,.361,6.63,zincdark)
                if y>49 or x==u:
                    for k in range(6):
                        box(a+(k-2.5)*w/n/6,-.281,42.412,.057,.354,3.93,M,.17)
    box(17.373,45.02,45.192,8.058,4.713,.976,body)
    box(17.372,45.02,45.729,8.219,4.856,.141,lead)
    box(17.982,38.629,40.579,11.915,3.214,.18,anthracite)
    for i in range(5):
        box(17.723,37.118-i*.441,37.977-i*.154,10.32,.458,.692,cut[(i+1)%6])
def build():
    r=Random(1202248)
    with frame(*gg.xy(gg.T,0),0,gg.theta+pi):
        setgroup(VENUE,'St George’s  /  seven bays and gallery lights')
        control("St George's Bristol",0,27.13,Z)
        front(r)
        portico()
        lantern()
        rear(r)
        foyer()
