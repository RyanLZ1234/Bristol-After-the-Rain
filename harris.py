"""City Hall. The two gateways, lead roofs and Frog Lane loggias.

The axes use the OSM wall; courses use the change in level from the
EA composite surface. Openings and mouldings are reconstructed, not
measured stonework. HE list 1282341. See v2_refs.txt for viewpoints.
"""
from kit import *
import college as c
from harris_grade import SPAN as S, BACK as B, PORCH as P, GATE, LAND, pose
from college import bulk,slab,stroke,ring,panel

def palette():
    global clay,ash,cap,slate,carbon,pale,steel,glass,blue,lime,back,lip,cloud,wet,paint
    clay=mat('Harris / Thin russet stretchers','94715A','brick.harris')
    ash=mat('Harris / Open joint Portland','CDC3AF','stone.portland')
    cap=mat('Harris / Pale Portland drip edge','DAD4C7','stone.portland')
    carbon=mat('Harris / Blackened courses','958D7F','stone.portland')
    slate=mat('Harris / Lapped lead','676D70','metal')
    pale=mat('Harris / Ivory timber','E2E3D8','paint')
    steel=mat('Harris / Weathered steel','383932','iron')
    glass=mat('Harris / Office windows','536069','window')
    blue=mat('Harris / Deep blue oak','202537','paint')
    lime=mat('Harris / Lime joints','949082','trim')
    back=mat('Harris / Inner oak','362E29','paint')
    lip=mat('Harris / Worn brass','B29257','metal')
    cloud=mat('Harris / Drawn roller shade','ACA897','fabric')
    wet=mat('Harris / Flamed entrance flags','918878','paving')
    paint=mat('Harris / Riveted sash','464944','paint')
    c.brick=clay

def batch(side,name,area='Portico'):
    setgroup(c.HALL,'Harris  /  '+area+(' N  ·  ' if side>0 else ' S  ·  ')+name)

def block(a,b,y,Y,z,Z,m):
    if b-a>.00025 and Z-z>.00025 and Y-y>.00025:
        bulk(a,b,y,Y,z,Z,m)

def turn(x,y,rings,m,n=28):
    # A continuous profile instead of cylinders with coincident caps.
    V=[(x+r*cos(i*tau/n),y+r*sin(i*tau/n),z) for z,r in rings for i in range(n)]
    f=[tuple(reversed(range(n)))]
    for j in range(len(rings)-1):
        a=j*n
        for i in range(n):
            k=a+i;l=a+(i+1)%n
            f.append((k,l,l+n,k+n))
    f.append(tuple(range(len(V)-n,len(V))))
    mesh(V,f,m)

def cut(a,y,Y,m):
    # Extrude a simple XZ contour with its good face towards the street.
    if sum(x*Z-z*X for (x,z),(X,Z) in zip(a,a[1:]+a[:1]))<0:a=list(reversed(a))
    n=len(a)
    faces=[tuple(range(n)),tuple(reversed(range(n,2*n)))]
    for i in range(n):
        j=(i+1)%n
        faces.append((j,i,i+n,j+n))
    mesh([(x,d,z) for d in (y,Y) for x,z in a],faces,m)

def arch(r,h,n=28):
    return [(-r*cos(pi*i/n),h+r*sin(pi*i/n)) for i in range(n+1)]

def bridge(r,h,Z,y,Y,m,soffit):
    # Open semicircle. Share vertices between soffit and outer faces.
    points=arch(r,h,32);n=len(points);v=[];f=[];ms=[]
    for x,z in points:v.extend([(x,y,z),(x,Y,z),(x,y,Z),(x,Y,Z)])
    for i in range(n-1):
        j=i*4
        f.extend([(j,j+4,j+6,j+2),(j+1,j+3,j+7,j+5),(j+1,j+5,j+4,j),(j+2,j+6,j+7,j+3)])
        ms.extend([m,m,soffit,m])
    f.extend([(0,2,3,1),(4*n-3,4*n-1,4*n-2,4*n-4)])
    mesh(v,f,ms+[m,m])

def archivolt(r,h,y,Y,n,stone=True):
    # A full stone lining, two dark rolled fillets and a cut keystone.
    for depth,w,m in ((y,.118,ash),(Y,.099,carbon)):
        sign=-1 if depth==y else 1
        for off,extra,width,M in ((.006,.026,.109,m),(.112,.089,.074,cap),(.172,.118,.044,carbon),(.212,.086,.077,ash)):
            stroke(arch(r+off,h,40),depth+sign*extra,.103,width,M)
        w=.185 if r<2.5 else .243
        cut([(-w*.72,h+r-.094),(w*.72,h+r-.094),(w,h+r+.497),(-w,h+r+.497)],depth-.216,depth+.216,ash)
        box(0,depth+sign*.039,h+r+.489,w*2.07,.354,.048,cap)
    if stone:
        for a in (.307,.685):
            stroke(arch(r-.013,h,34),y+(Y-y)*a,.104,.076,carbon)
        for j in range(1,n):
            a=j*pi/n
            beam((r*cos(a),y,h+r*sin(a)),(r*cos(a),Y,h+r*sin(a)),.0065,lime,5)
    for s in (-1,1):
        x=s*(r+.45)
        for dz,w,d,H,m in ((-.143,.929,.137,.216,ash),(-.03,1.,.199,.088,carbon),(.043,1.048,.254,.058,cap)):
            box(x,(y+Y)*.5,h+dz,w,Y-y+d,H,m)

def casement(x,z,w,h,N,M,seed,base=.129,metal=False):
    # Two operable sashes over a shadowed box. Meeting rails lie on
    # different depth planes. A few individual blinds are part drawn.
    rr=random.Random(seed)
    wood=paint if metal else pale
    box(x,base+.143,z+h*.5,w+.04,.064,h+.015,back)
    box(x,base+.06,z+h*.5,w-.039,.019,h-.03,glass)
    if not metal and rr.random()<.32:
        t=rr.uniform(.12,.64)*h
        box(x,base+.044,z+h-t/2-.005,w-.062,.012,t,cloud)
        box(x,base+.033,z+h-t,w-.035,.017,.027,lime)
    for i in (-1,1):
        xx=x+i*(w/2-.046)
        box(xx,base-.002,z+h*.5,.092,.211,h,wood)
        box(xx-i*.043,base-.078,z+h*.5,.019,.075,h,wood)
        box(x,base-.015,z+h*(i+1)*.5-i*.043,w,.124,.086,wood)
    for j,t in enumerate((0.,.5)):
        y=base+.016-.038*j
        hh=h*.5-.049
        for k in range(1,N):box(x+(.5-k/N)*(w-.17),y,z+h*(t+.25),.027,.06,hh,wood)
        for k in range(1,M):box(x,y,z+h*(t+.25)+hh*(k/M-.5),w-.164,.059,.03,wood)
        box(x,y-.021,z+h*.5+(j-.5)*.053,w-.159,.086,.053,wood)
    box(x,base+.012,z+.03,w,.161,.055,wood)

def dress(x,z,w,h,base=False):
    if base:
        # The projecting stone surround has splayed sides and a real drip.
        for sign in (-1,1):
            for off,t,d,y,m in ((.064,.132,.224,-.046,ash),(.143,.056,.212,-.111,cap),(.215,.099,.166,-.034,carbon)):
                box(x+sign*(w/2+off),y,z+h*.5,t,d,h+.117,m)
        for dz,H,W,D,m in ((.06,.15,.48,.322,ash),(.162,.104,.59,.385,carbon),(.245,.077,.66,.44,cap),(.354,.116,.77,.56,ash),(.437,.076,.922,.64,carbon)):
            box(x,-.103,z+h+dz,w+W,D,H,m)
        box(x,-.128,z-.061,w+.46,.416,.127,ash)
    else:
        box(x,-.032,z-.034,w+.121,.246,.073,cap)

def bay(a,b,lo,hi,openings,material=0,seed=0,t=.497):
    # All apertures in this wall really cut its inner and outer skins.
    # Splitting by rows keeps uninterrupted plate and sill courses.
    m=material or clay
    for j,(z,h,width,xs,case,n,mull) in enumerate(openings):
        assert z>=lo-1.e-5 and z+h<=hi+1.e-5,(a,b,z,lo,hi)
        block(a,b,0,t,lo,z,m);left=a
        for k,x in enumerate(xs):
            block(left,x-width/2,0,t,z,z+h,m)
            left=x+width/2
            casement(x,z,width,h,n,mull,seed+j*21+k)
            dress(x,z,width,h,case)
        block(left,b,0,t,z,z+h,m);lo=z+h
    block(a,b,0,t,lo,hi,m)

def string(a,b,z,depth,h,m):
    if b>a:box(.5*(a+b),.059-depth*.5,z,b-a,depth+.118,h,m)

def bands(a,b,kind='upper'):
    if kind=='plinth':
        for zz,d,h,m in ((19.475,.147,.064,carbon),(19.81,.089,.612,ash),(20.239,.146,.218,cap),(20.411,.104,.109,ash)):
            string(a,b,zz,d,h,m)
    elif kind=='mid':
        for zz,d,h,m in ((24.317,.017,.262,ash),(25.068,.059,.057,carbon),(25.128,.076,.066,cap)):
            string(a,b,zz,d,h,m)
    else:
        for zz,d,h,m in ((32.953,.042,.114,ash),(33.032,.139,.088,carbon),(33.104,.188,.074,cap),(33.169,.055,.054,carbon)):
            string(a,b,zz,d,h,m)

def doorway():
    # Oak leaves and the fan above, inside the front arch.
    w=1.642;z=LAND;h=21.175
    cut([(-w,z),(w,z)]+arch(w,h)[::-1],-.114,.118,back)
    def latch(x,Z):
        beam((x,-.292,Z-.251),(x,-.292,Z+.251),.023,lip)
        for dz in (-.236,.236):
            beam((x,-.197,Z+dz),(x,-.292,Z+dz),.029,lip)
            box(x,-.221,Z+dz,.117,.046,.143,lip)
    for sign in (-1,1):
        for i in range(7):
            x=sign*(i+.5)*w/7
            top=h+.542*(1-cos(abs(x/w)*pi))+.316
            box(x,-.133,(z+top)*.5,w/7-.009,.066,top-z,c.oak)
        for j in range(2):
            x=sign*(.42+j*.791)
            for Z,H in ((z+.539,.658),(z+2.021,1.983)):
                box(x,-.188,Z,.66,.074,H,back)
                box(x,-.231,Z,.497,.066,H-.136,c.oak)
        latch(sign*.141,19.062)
        stroke([(sign*w*j/12,h+.536*(1-cos(j*pi/12))+.293) for j in range(13)],-.211,.111,.124,c.oak)
        box(sign*(w+.264),-.142,(h+z)/2,.518,.398,h-z,ash)
        box(sign*(w+.264),-.14,h-.162,.673,.582,.211,cap)
        box(sign*(w+.264),-.129,z+.366,.574,.672,.729,carbon)
    for r,y,d,m in ((w+.035,-.36,.127,cap),(w+.182,-.186,.245,ash),(w+.378,-.121,.164,carbon),(w+.482,-.204,.089,cap)):
        stroke(arch(r,h,28),y,.252,d,m)
    for i in range(1,12):
        a=i*pi/12
        beam((0,-.139,h+.31),(w*.99*cos(a),-.139,h+w*.99*sin(a)),.018,lip)
    # Stone balcony with turned balusters and corner returns.
    for Z,W,D,H,m in ((23.674,5.968,1.274,.224,ash),(23.817,6.172,1.487,.104,cap),(23.912,6.277,1.587,.102,carbon)):
        box(0,-D/2+.112,Z,W,D,H,m)
    for sign in (-1,1):
        box(sign*2.84,-.673,24.379,.526,1.302,.914,ash)
        box(sign*2.84,-.706,24.89,.631,1.409,.137,cap)
    for i in range(-9,10):
        turn(i*.267,-1.159,[(23.952,.092),(24.026,.095),(24.079,.059),(24.186,.064),(24.356,.107),(24.477,.102),(24.598,.074),(24.665,.088),(24.721,.091)],cap,10)
    box(0,-1.158,24.8,5.44,.305,.205,ash)
    c.sash(0,24.382,2.23,3.91,1,4,6)
    for sign in (-1,1):
        x=sign*1.62
        turn(x,-.435,[(24.093,.311),(24.217,.337),(24.365,.228),(24.532,.201),(27.88,.163),(27.96,.187),(28.17,.302),(28.271,.279)],ash,18)
        for j in range(9):
            a=j*tau/9
            sphere(x+.19*cos(a),-.435+.19*sin(a),28.107,.083,.071,.132,cap,6,4)
        box(x,-.435,28.318,.654,.593,.153,cap)
    box(0,-.329,28.58,4.43,.837,.447,ash)
    cut([(-2.22,28.76),(2.22,28.76),(0,29.861)],-.529,.017,ash)
    stroke([(-2.343,28.811),(0,29.966),(2.343,28.811)],-.524,.565,.134,cap)
    box(0,-.485,28.77,4.762,.595,.131,cap)

def carriage(side):
    batch(side,'three openings and stone quoins')
    r=2.826;h=29.912;j=1.086;depth=8.921
    # Two freestanding sides with short arches perpendicular to the tall one.
    w=2.006;u=25.171
    for i in (-1,1):
        with frame(i*S,GATE,0,i*pi/2):
            a,b=sorted([i*(-GATE),i*(depth-GATE)])
            for s,L,R in [(-1,a,-w),(1,w,b)]:
                block(L,R,0,j,11.5,20.4,ash)
                block(L,R,0,j,20.4,32.9,clay)
                bands(L,R,'plinth');bands(L,R,'mid')
                for dy,W,M in ((-.071,.936,clay),(-.112,.681,clay)):
                    box(s*(w+.468),dy,22.778,W,.174,4.82,M)
                box(s*(w+.47),-.083,18.665,.981,.301,1.532,ash)
                for z in (17.816,18.328,18.912,19.439):
                    box(s*(w+.47),-.236,z,.987,.009,.012,lime)
                box(s*(w+.471),-.104,19.502,1.031,.331,.134,ash)
            bridge(w,u,32.9,0,j,clay,ash)
            archivolt(w,u,0,j,14)
            if i==side:
                # Notice board and the street name plate keep the approach
                # human-scaled when looking through from Unity Street.
                x=-side*3.597
                box(x,-.221,19.089,1.355,.138,.994,c.oak)
                box(x,-.306,19.089,1.242,.059,.862,glass)
                for k in (-1,0,1):
                    box(x+.38*k,-.35,19.117,.323,.013,.559,cloud if k else c.patina)
                    for t in range(5):
                        box(x+.38*k,-.365,19.273-t*.048,.247,.005,.018,c.deep)
                box(x,-.161,20.812,1.346,.112,.308,cap)
                label('COLLEGE GREEN',x,-.226,20.813,.142,steel,0,1.264,'Roman')
            else:
                # The small side is visible against the crescent, even from
                # the other end of the driveway.
                for z in [18.301,18.837,19.363]:
                    for g in (-1,1):box(g*(w+.764),-.003,z,1.43,.019,.01,carbon)
    # Front returns with projected brick buttresses, not applied stone bands.
    for i in (-1,1):
        a,b=sorted([i*r,i*(S-j)])
        block(a,b,0,1.179,11.5,20.4,ash)
        block(a,b,0,1.179,20.4,32.9,clay)
        for lo,hi in [(r,S)] if i==1 else [(-S,-r)]:
            bands(lo,hi,'plinth')
        for y0,W,top in ((-.404,1.781,32.917),(-.493,1.589,32.839)):
            x=i*4.379
            block(x-W/2,x+W/2,y0,-.011,11.46,20.384,ash)
            block(x-W/2,x+W/2,y0,.01,20.384,top,clay)
        for z,d,H,W,m in ((19.515,.654,.079,1.972,carbon),(20.17,.563,.112,1.895,cap),(20.33,.598,.213,1.971,ash),(32.914,.623,.078,1.891,carbon),(32.988,.669,.081,1.993,cap)):
            box(i*4.379,-d*.5,z,W,d+.03,H,m)
    bridge(r,h,33.545,.0,1.179,clay,ash)
    archivolt(r,h,0,1.179,18)
    for i in (-1,1):
        x=i*(S+r)/2
        # Panel jointing to the inner brick returns.
        box(i*(S-j),4.91,29.882,.129,7.504,.108,ash)
    for i in (-1,1):
        a,b=sorted([i*r,i*S])
        block(a,b,0,depth,32.9,33.545,clay)
    block(-r,r,1.179,depth,32.9,33.545,clay)
    block(-S,S,0,depth,33.545,36.64,clay)
    # A stone-vaulted soffit and the doorway are well behind the arch.
    block(-S+j,S-j,depth-.28,depth+1.008,12.,32.95,clay)
    with frame(0,depth-.281,0):doorway()
    for z,h,d in ((30.283,.291,.127),(30.5,.103,.149)):
        box(0,depth-.299,z,2*S-2*j,d,h,ash)
    # Shallow barrel vault over the recessed porch, with two stone ribs.
    arc=arch(r,h,26)
    for (x,z),(X,Z) in zip(arc,arc[1:]):
        face([(x,1.178,z),(x,8.656,z),(X,8.656,Z),(X,1.178,Z)],ash)
    for i in (-1,1):
        block(*sorted([i*r,i*(S-j)]),1.174,8.651,h,h+.345,ash)
        for y in (1.181,8.551):
            box(i*(S-j),y,25.286,.242,.37,9.785,clay)
    for y in (1.336,8.432):
        stroke(arch(r-.065,h,28),y,.191,.143,ash)
    setgroup('City Hall  /  Walkable levels','Harris  /  Gate floor '+str(side))
    # Low threshold and individual edge flags, also included in walk grid.
    block(-S,S,.012,depth+.01,15.041,LAND,wet)
    for i in (-1,1):
        for j0 in range(11):
            box(i*4.01,(j0+.5)*.8,LAND+.003,2.361,.794,.015,c.grey)
        box(i*2.73,4.425,LAND+.02,.211,8.85,.07,ash)
    box(0,7.932,LAND+.073,5.034,1.441,.146,ash)
    batch(side,'pendant lantern')
    beam((0,4.61,30.755),(0,4.61,32.836),.026,steel)
    turn(0,4.61,[(29.521,.106),(29.609,.339),(30.434,.423),(30.523,.484),(30.731,.086)],c.light,8)
    for i in range(8):
        a=i*pi/4;beam((.339*cos(a),4.61+.339*sin(a),29.608),(.43*cos(a),4.61+.43*sin(a),30.475),.019,steel)
    cyl(0,4.61,30.586,.491,.321,steel,8,.114)
    shoplight(0,4.61,29.427,.73,51,(1,.78,.536),.73)
    control('Harris gateway '+str(side),0,GATE,LAND)

def cornice(a,b):
    for z,d,h,m in ((36.048,.075,.16,ash),(36.194,.139,.147,cap),(36.305,.19,.075,carbon),(36.382,.225,.088,ash),(36.476,.313,.111,cap),(36.591,.347,.125,ash),(36.66,.365,.042,slate)):
        string(a-d,b+d,z,d,h,m)

def endroof(side):
    batch(side,'four lead pitches','Roof')
    # Hip ends have a different run from the flank inclined over a full
    # half-span. Rolled seams on both hips terminate at the diagonal roll.
    y0=-.16;ym=5.491;yM=22.318;y1=B+.16
    W=S+.159;a=36.683;b=42.577
    A=(-W,y0,a);C=(W,y0,a);D=(W,y1,a);E=(-W,y1,a)
    F=(0,ym,b);G=(0,yM,b)
    for p in ((A,C,F),(C,D,G,F),(D,E,G),(E,A,F,G)):face(p,slate)
    for x,y in ((A,F),(C,F),(D,G),(E,G),(F,G)):beam(x,y,.075,c.leadseam,9)
    for i in range(1,46):
        y=y0+(y1-y0)*i/46
        t=min(1,(y-y0)/(ym-y0),(y1-y)/(y1-yM))
        for x in (-W,W):beam((x,y,a),(x*(1-t),y,a+t*(b-a)),.029,c.leadseam,6)
    for i in range(1,22):
        x=(i/11-1)*W;f=1-abs(x/W)
        for Y,y in ((y0,ym),(y1,yM)):beam((x,Y,a),(x,Y+(y-Y)*f,a+f*(b-a)),.026,c.leadseam,6)
    for v in (.066,.42,.765):
        for x,X in ((-W,-W*(1-v)),(W,W*(1-v))):
            z=a+v*(b-a)
            beam((X,y0+(ym-y0)*v,z),(X,y1+(yM-y1)*v,z),.016,c.leadseam,5)
    with frame(0,ym,42.577):
        box(0,.03,.043,.819,1.132,.191,slate)
        box(0,.03,.148,.927,1.197,.111,c.leadseam)
        with frame(0,0,.158,pi/2):c.horse(side)
        control('Harris gilded '+str(side),0,0,1.45)

def outer(side):
    batch(side,'five levels of joinery','End')
    # Wall starts behind the two end arches. The three principal axes
    # measure approximately 6.06 m apart in a rectified side elevation.
    X=(11.636,17.706,23.775)
    W=8.921;T=.55
    block(-S+T,S-T,W+.445,B-T,10.24,36.635,clay)
    for turnside in [-1,1]:
        with frame(turnside*S,0,0,turnside*pi/2):
            a,b=sorted((turnside*W,turnside*(B-T)))
            xs=sorted([x*turnside for x in X])
            if turnside==side:
                bay(a,b,10.24,20.395,[(17.685,1.845,1.183,xs,False,3,2)],ash,149,T)
                rows=[(20.492,3.131,1.604,xs,True,3,3),(25.279,2.724,1.545,xs,False,3,3),
                      (29.217,2.639,1.545,xs,False,3,3),(33.245,2.304,1.547,xs,False,3,3)]
                bay(a,b,20.395,36.684,rows,clay,113+side,T)
                bands(a,b,'plinth');bands(a,b,'mid')
                box((a+b)*.5,-.041,17.641,b-a,.212,.152,carbon)
                for k,x in enumerate(xs):
                    # Interrupted dark runoff under the thick projecting sills.
                    for sign in (-1,1):
                        box(x+sign*.89,-.152,19.928,.197,.172,1.08,carbon)
                        box(x+sign*1.088,-.068,19.924,.239,.169,1.132,ash)
                    box(x,-.105,19.527,1.833,.174,.136,ash)
            else:
                block(a,b,0,T,10.24,36.684,clay)
                bands(a,b,'mid')
            bands(*sorted((0,turnside*B)))
            cornice(*sorted((0,turnside*B)))
    bands(-S,S);cornice(-S,S)
    with frame(0,B,0,pi):
        xs=(-3.681,0,3.681)
        rows=[(21.553,2.481,1.604,xs,False,3,3),(25.279,2.724,1.545,xs,False,3,3),
              (29.217,2.639,1.545,xs,False,3,3),(33.245,2.304,1.547,xs,False,3,3)]
        bay(-S,S,20.391,36.684,rows,clay,501+side,.55)
        bands(-S,S);bands(-S,S,'mid')
        cornice(-S,S)
    endroof(side)

def drum(x,y):
    box(x,y,14.031,1.344,1.344,.191,ash)
    turn(x,y,[(14.123,.653),(14.151,.66),(14.208,.638),(14.236,.601),(14.257,.514),
              (14.323,.517),(14.371,.589),(14.417,.572),(14.46,.512),(14.534,.483)],ash,40)
    # The swelling of the shaft is shared by all of its stone drums.
    def radius(u):return .484-.075*u+.024*sin(u*pi)
    for i in range(8):
        a=i/8;b=(i+1)/8
        turn(x,y,[(14.534+4.714*a,radius(a)-.005),(14.542+4.714*a,radius(a)),
                  (14.526+4.714*b,radius(b)),(14.534+4.714*b,radius(b)-.005)],ash,40)
    turn(x,y,[(19.248,.407),(19.252,.435),(19.289,.45),(19.315,.431),(19.364,.441),(19.399,.475),
              (19.427,.515),(19.491,.562),(19.573,.597),(19.601,.628)],ash,40)
    box(x,y,19.669,1.284,1.283,.148,cap)
    box(x,y,19.771,1.34,1.34,.083,carbon)

def pilaster(x,front,width,d,lo=13.768,hi=19.804):
    y=front+d*.5
    box(x,y,(lo+hi)*.5,width,d,hi-lo,ash)
    for z,h,k,m in ((lo+.122,.245,.156,carbon),(lo+.27,.086,.12,ash),(lo+.372,.105,.057,cap),
                    (lo+.463,.067,.089,ash),(hi-.348,.122,.043,carbon),(hi-.24,.073,.071,cap),
                    (hi-.142,.121,.111,ash),(hi-.044,.089,.16,carbon)):
        box(x,y,z,width+k,d+k,h,m)

def parapet(a,b):
    for z,d,h,m in ((19.878,.066,.167,ash),(20.035,.128,.169,cap),(20.168,.155,.101,carbon),(20.272,.216,.11,ash),
                    (20.412,.266,.178,carbon),(20.754,.037,.539,ash),(21.077,.093,.119,carbon),(21.155,.162,.068,slate)):
        string(a-d,b+d,z,d,h,m)

def office(x,z,w,h,u,v,depth):
    # Industrial steel windows with a shallow putty bead and deep jambs.
    box(x,depth+.045,z+h*.5,w+.023,.075,h+.027,back)
    box(x,depth+.003,z+h*.5,w-.057,.033,h-.053,glass)
    for i in range(u+1):
        a=.055 if i in (0,u) else .023
        box(x+(i/u-.5)*(w-.054),depth-.023,z+h*.5,a,.062,h,paint)
    for i in range(v+1):
        a=.055 if i in (0,v) else .025
        box(x,depth-.024,z+(i/v)*(h-.051)+.025,w,.061,a,paint)

def entry(side):
    # The wall of the recessed entrance is next to the body of the wing.
    # A public footway passes through the small arch, behind a high plinth.
    with frame(0,B,0,pi):
        block(-S,S,.028,.557,10.24,20.391,ash)
        for x in (-4.881,-1.717,1.717,4.881):
            pilaster(x,-.386,.482,.492,13.202)
        for x in (-3.268,0,3.268):
            office(x,17.994,2.017,1.5,4,3,-.072)
            box(x,-.12,17.856,2.536,.297,.281,ash)
            for i in (-1,1):box(x+i*1.146,-.12,15.389,.23,.301,4.143,ash)
            box(x,-.103,16.88,2.61,.418,.245,ash)
            box(x,-.119,17.602,2.53,.342,.115,cap)
            box(x,-.083,17.258,2.511,.273,.602,ash)
            if x:
                office(x,13.826,2.07,2.899,4,6,-.088)
                box(x,-.086,13.726,2.338,.391,.206,carbon)
            else:
                box(0,-.073,14.972,2.108,.121,3.585,back)
                for s in (-1,1):
                    X=s*.49
                    box(X,-.157,14.994,.961,.065,3.472,blue)
                    for Z,H in ((13.789,.667),(14.832,1.199),(16.017,.935)):
                        box(X,-.194,Z,.728,.026,H,steel)
                        box(X,-.215,Z,.671,.026,H-.05,blue)
                    for z in (14.163,14.832):beam((s*.144,-.226,z),(s*.144,-.327,z),.026,lip)
                    beam((s*.144,-.327,14.135),(s*.144,-.327,14.845),.022,lip)
                    box(s*.147,-.199,14.519,.14,.06,.877,blue)
                box(0,-.379,13.212,2.326,.765,.117,carbon)
                box(0,-.311,13.298,2.182,.651,.058,ash)
                box(0,-.287,17.258,.267,.19,.327,steel)
                sphere(0,-.431,17.218,.17,.174,.149,c.light,16)
                cyl(0,-.419,17.309,.187,.179,steel,18,.129)
                shoplight(0,-.498,17.063,.332,14,(1.,.80,.522),.314)
        for z,w,d in ((19.684,.108,.333),(19.793,.118,.414),(19.867,.048,.504)):
            box(0,-d*.35,z,2*S-.14,d,w,ash)

def loggia(side):
    batch(side,'loggia, column drums and end screens','Lane')
    entry(side)
    setgroup('City Hall  /  Walkable levels','Harris  /  Rear floor '+str(side))
    block(-S,S,B-.623,P-.673,11.221,13.134,wet)
    batch(side,'loggia, column drums and end screens','Lane')
    block(-S,S,P-.678,P,11.109,13.929,ash)
    box(0,P-.326,13.923,2*S+.083,.802,.102,cap)
    box(0,P-.766,13.548,2*S,.214,.799,carbon)
    for j in range(15):
        X=(j-7)*.816
        box(X,P+.006,13.464,.81,.044,.774,ash)
    for s in (-1,1):
        x=s*1.576;y=P-.582
        drum(x,y)
        # Buttresses form the outer two supports. Keep the slot between
        # them, including the rectangular drain opening at pavement level.
        pilaster(s*5.942,P-.958,.764,.978,13.974)
        pilaster(s*4.614,P-.951,.766,.972,13.974)
        block(*sorted((s*4.888,s*5.747)),P-.586,P-.054,14.398,19.405,ash)
        lo=min(s*5.838,s*4.478)
        for i in range(9):
            box(lo+.677,P-.05,14.675+i*.528,1.357,.017,.504,ash)
        for i in range(2):
            box(s*(4.625+1.317*i),P-.5,13.929,1.04,1.186,.091,ash)
        # Through arch at the short end. The street side is open towards
        # the crescent. The opposite side meets the stair retaining wall.
        mid=(B+P-.719)*.5
        with frame(s*S,mid,0,s*pi/2):
            u=.977;h=16.538;d=.794;w=mid-B+.023
            for sign in (-1,1):
                x=sign*(u+w)*.5
                block(x-(w-u)*.5,x+(w-u)*.5,0,d,11.13,19.819,ash)
                for z,t,e,m in ((13.842,.071,.093,carbon),(13.973,.18,.156,ash),(14.171,.178,.223,cap),(14.322,.118,.149,ash)):
                    box(x,.5*d,z,w-u+e,d+e,t,m)
            bridge(u,h,19.822,0,d,ash,carbon)
            for t,R in [(-.025,u-.006),(.121,u-.018),(.659,u-.018)]:
                stroke(arch(R,h,26),t,.075,.068,carbon)
            box(0,.011,18.692,.965,.102,.951,carbon)
            beam((0,-.111,18.692),(0,.013,18.692),.479,cap,36)
            if s==side:
                block(-u,u,.287,.373,11.778,17.521,ash)
                for j in range(8):box(0,.292,13.76+j*.466,2*u,.046,.011,lime)
            parapet(-w-.392,w+.392)
    block(-S,S,B-.226,P,19.801,20.502,ash)
    block(-S,S,P-.329,P,20.495,21.132,ash)
    for x in (-1,1):
        box(x*(S-.136),(P+B)*.5,20.725,.29,P-B,.531,ash)
        for i in range(4):
            box(x*(i+.5)*1.561,29.023,19.796,.021,3.636,.018,carbon)
    for i in range(4):box(0,B+i*.933,19.797,12.34,.02,.019,carbon)
    with frame(0,P,0,pi):parapet(-S,S)
    control('Harris loggia '+str(side),0,(B+P-.73)*.5,13.134)

def wing(side):
    q,t=pose(side)
    with frame(*q,0,t):
        carriage(side)
        outer(side)
        loggia(side)
    valley(side)
    if side==1:
        import green_beds
        green_beds.build()

def pilastrade(w,i):
    # Curve divided at actual axes. A single pilaster bridges the joint
    # with the next bay. The wall under the sashes is a metre behind them.
    block(-w/2,w/2,-.074,1.056,10.548,13.726,ash)
    block(-w/2,w/2,-.165,.895,13.704,13.823,carbon)
    block(-w/2,w/2,-.006,.963,16.249,16.456,ash)
    block(-w/2,w/2,.117,.865,16.425,16.874,ash)
    block(-w/2,w/2,-.044,.791,16.802,16.922,cap)
    block(-w/2,w/2,-.086,.87,19.437,19.987,ash)
    block(-w/2,w/2,-.009,1.422,19.89,20.483,ash)
    block(-w/2,w/2,-.002,.279,20.441,21.125,ash)
    parapet(-w/2,w/2)
    pilaster(-w/2,-.304,.543,.864,13.087,19.795)
    box(-w/2,-.048,12.517,.637,.461,1.166,carbon)
    for j in (-1,0,1):
        x=j*1.223
        box(x,.131,15.048,.182,.648,2.517,ash)
        box(x,.079,16.613,.138,.328,.401,cap)
    for s in (-1,1):
        office(.613*s,13.801,1.063,2.484,3,5,.275)
        office(1.397*s,13.801,.295,2.49,1,5,.275)
    office(0,16.92,w-.467,2.527,7,5,.253)

def arc_bay(i,xy,a,b):
    # Harris's bow. A low flat roof and narrow strip of parapet follow
    # the high pitched roof to the rear, with separate runoff levels.
    theta=(a+b)/2
    p,q=xy(a),xy(b)
    W=dist(p,q)
    x,y=(p[0]+q[0])*.5,(p[1]+q[1])*.5
    R=111.89
    def v(u,d,z):return (*xy(u,d),z)
    def section(d,D,z,h,m):
        prism([xy(a,d),xy(b,d),xy(b,D),xy(a,D)],z,h,m)
    def width(d):return W*(1+d/R)
    def setwall(name):setgroup(c.HALL,'Harris  /  '+name+'  '+str(i//10+1))
    setwall('Concave wall')
    section(.49,13.815,10.521,32.465,clay)
    section(13.815,14.403,10.521,21.083,clay)
    section(.897,10.291,32.341,36.739,clay)
    section(10.207,10.515,32.417,36.73,slate)
    with frame(x,y,0,-theta):
        w=W*.5+.012
        if abs(x)>13.16:
            bay(-w,w,11.,20.403,[(17.607,1.838,1.289,[0],False,3,2)],ash,123+i,.54)
            bay(-w,w,20.403,32.456,[(20.493,3.13,1.589,[0],i%3==0,3,3),
                                    (25.279,2.711,1.522,[0],False,3,3),
                                    (29.217,2.639,1.522,[0],False,3,3)],clay,609+i,.546)
            bands(-w,w,'plinth')
            bands(-w,w,'mid')
        else:
            bay(-w,w,11.521,32.457,[(25.403,2.54,1.52,[0],False,3,3),(29.217,2.639,1.522,[0],False,3,3)],clay,808+i,.546)
        for z,d,h,m in ((32.062,.089,.143,ash),(32.185,.17,.145,carbon),(32.345,.287,.174,cap),(32.467,.346,.079,ash)):
            string(-w,w,z,d,h,m)
        with frame(0,.608,0):
            bay(-w-.011,w+.011,32.414,36.724,[(33.242,2.314,1.537,[0],False,3,3)],clay,710+i,.438)
            for z,d,h,m in ((36.092,.027,.162,ash),(36.213,.104,.117,cap),(36.346,.227,.165,ash),(36.543,.285,.225,cap)):
                string(-w-.035,w+.035,z,d,h,m)
        if i%3==1 and abs(x)>13.4:
            cyl(-1.399,-.142,25.432,.061,13.978,c.leadseam,10)
            for z in [19.646,22.656,25.211,28.352,31.248]:
                box(-1.399,-.133,z,.177,.244,.068,steel)
    setwall('Roof and clerestory')
    for d,z,D,Z in [(-.23,32.513,.633,32.546),(.318,36.663,5.142,42.178),
                     (5.142,42.178,10.538,36.704),(10.538,36.704,10.583,32.495),
                     (10.583,32.495,14.452,32.489)]:
        face([v(a,d,z),v(b,d,z),v(b,D,Z),v(a,D,Z)],slate)
        if D==.633:continue
        for j in range(6):
            u=a+(b-a)*j/6
            beam(v(u,d,z+.012),v(u,D,Z+.012),.022 if D<11 else .016,c.leadseam,5)
    beam(v(a,5.142,42.204),v(b,5.142,42.204),.084,c.leadseam,8)
    setwall('Lane curved return')
    with frame(x,y,0,-theta):
        with frame(0,14.434,0,pi):
            w=width(14.434)/2+.014
            upper=[(21.545,2.486,1.634,[0],False,3,3),(25.279,2.711,1.545,[0],False,3,3),(29.217,2.639,1.545,[0],False,3,3)]
            bay(-w,w,21.021,32.449,upper,clay,475+i,.663)
            bands(-w,w,'mid')
            string(-w,w,32.158,.153,.174,cap)
            string(-w,w,32.392,.246,.182,carbon)
        if abs(x)>24.3:
            with frame(0,15.683,0,pi):
                pilastrade(width(15.683)+.025,i)
    if abs(x)<=24.3:section(14.299,15.625,10.521,21.125,clay)

def valley(side):
    # Project the last rib of the bow across the inside pitch of the wing.
    # Both lead valleys follow the actual line of intersection. The edge
    # never ends as a free, vertical triangle in the middle of the roof.
    import harris_grade as g
    batch(side,'junction with curved roof','Roof')
    Q,a=pose(side)
    q=asin(59.1/111.89)*side
    W=S+.159
    def pair(t,z):
        center=g.ORIGIN+np.array([sin(q)*(111.89+t),-101+(111.89+t)*cos(q)])@g.axes(g.ANGLE)
        u,v=g.local(center,side)
        end=side*min(-.172,-W+(z-36.683)*W/5.894)
        return (u,v,z),(end,v,z)
    with frame(*Q,0,a):
        dims=[(.318,36.663),(5.142,42.178),(10.538,36.704)]
        for (d,z),(D,Z) in zip(dims,dims[1:]):
            p,q0=pair(d,z);r,s=pair(D,Z)
            if z>Z:p,r=r,p;q0,s=s,q0
            ratio=(p[0]-q0[0])/(s[0]-r[0]+p[0]-q0[0])
            t=tuple(x+(y-x)*ratio for x,y in zip(p,r))
            a0,b0=(s,r) if ((side==1)==(z<Z)) else (r,s)
            face([t,a0,b0],slate)
            beam(t,s,.113,c.leadseam,9)
            beam(r,s,.072,slate,7)
            for i in range(1,11):
                u=i/11
                l=tuple(x+(y-x)*u for x,y in zip(r,s))
                h=tuple(x+(y-x)*u for x,y in zip(t,s))
                beam(l,h,.025,c.leadseam,6)
