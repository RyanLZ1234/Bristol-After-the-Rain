"""Moving through Bristol • original parameterised vehicle library.
A Bristol Citylines decker, a blue hackney cab and general traffic.
All longitudinal measurements are in metres in a local forward, left, up frame.
"""
from kit import *
from kit import label as _kitlabel
def label(*args,**kwargs):
    if not "font" in kwargs:kwargs["font"]="Light" if args[0]=="citylines" else "Sans"
    return _kitlabel(*args,**kwargs)
from math import *
import random as _rng

def _mk(n,c,kind='paint'):return mat('Traffic • '+n,c,kind)
def _palette():
    global black,edge,tread,glass,glaze,chrome,silver,white,yellow,red,brake,orange,light,led,matte,denim,seat
    black=_mk('Black EPDM','121315','rubber')
    edge=_mk('Trim','292934','rubber')
    tread=_mk('Tyre','1F2020','rubber')
    matte=_mk('Soft touch','3F4247','matte')
    glass=_mk('Privacy glass','182433','glass')
    glaze=_mk('Glazing','172936','busglass')
    chrome=_mk('Highlights','AEB6BD','chrome')
    silver=_mk('Road dulled alloy','888C91','metal')
    white=_mk('Ivory white','EBE8DA')
    yellow=_mk('Amber numberplate','ECB82A')
    red=_mk('Rear lens','AE1820','carpaint')
    brake=_mk('Rear lamps','FB2923','glow')
    orange=_mk('Indicators','D96A10','carpaint')
    light=_mk('Dipped beams','FFEAC3','glow')
    led=_mk('Orange dot matrix','FF9521','glow')
    denim=_mk('Blue moquette','333248','fabric')
    seat=_mk('Seat trim','272738','fabric')

def _ruled(a,b,m,rev=False,closed=False):
    n=len(a)
    fs=[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n if closed else n-1)]
    mesh(a+b,[tuple(reversed(f)) for f in fs] if rev else fs,m)

_travel={}
def wheel_layout(k,i):
    if i==22:return (-1.224,1.285,.902,.333)
    if i==30 and k=='van':return (-1.459,1.389,.952,.331)
    if k=='bus':return (-2.996,2.899,1.266,.506)
    if k=='car' and i%5 in (0,2,4):return (-1.213,1.357,.89,.328)
    return {'taxi':(-1.3705,1.5145,.948,.35),'car':(-1.302,1.446,.917,.335),
            'suv':(-1.3155,1.4595,.964,.362),'van':(-1.666,1.596,1.015,.37)}[k]
def _tyre(x,s,w,r,bus=False,drive=False):
    with frame(0,0,_travel.get((int(x>0),s),0)):
        _make_tyre(x,s,w,r,bus,drive)
def _make_tyre(x,s,w,r,bus=False,drive=False):
    # A swept, profiled tyre surrounds the dished rim, hub, studs and spokes.
    n=32 if bus else 24; z=r-.014; y=w-.046
    def ring(q,d):
        return [(x+q*r*cos(i*tau/n),s*(y+d*r),z+q*r*sin(i*tau/n)) for i in range(n)]
    prof=[(.1,-.56,black),(.80,-.56,black),(.96,-.52,tread),(.997,-.44,tread),
          (1,-.17,tread),(.988,-.10,tread),(.93,-.036,tread),(.80,-.015,tread),
          (.785,-.022,black),(.778,-.012,tread),(.69,-.018,tread),(.63,-.061,tread),
          (.624,-.044,silver),(.60,-.025,chrome),(.55,-.066,silver),(.50,-.125,edge),(.09,-.134,black)]
    if bus:prof[11:]=[(k*.9,d,m) for k,d,m in prof[11:]]
    last=None
    for q,d,m in prof:
        pts=ring(q,d)
        if last:_ruled(last,pts,m,s>0,True)
        last=pts
    def ax(q,a,b,m,n=16):
        beam((x,y*s+s*r*a,z),(x,y*s+s*r*b,z),q*r,m,n)
    ax(.185,-.176,.012,silver)
    ax(.13,-.005,.03,edge if drive else chrome)
    if bus:
        ax(.328,-.17,-.052,silver,24)
        ax(.238,-.12,.007,chrome)
        ax(.167,.006,.035,edge if drive else silver)
        for i in range(10):
            a=i*tau/10
            for Q,rr,yy,c in [(.415,.059,-.101,black),(.274,.036,-.029,chrome)]:
                px=x+r*Q*cos(a); pz=z+r*Q*sin(a)
                beam((px,s*(y+r*(yy-.06)),pz),(px,s*(y+r*yy),pz),r*rr,c,7)
    else:
        for i in range(8):
            a=i*pi/4
            p=[(x+q*r*cos(a+b),s*(y+d*r),z+q*r*sin(a+b)) for q,b,d in [(.14,-.29,.008),(.56,-.035,-.046),(.58,.114,-.059),(.14,.29,.009)]]
            face(p[::-1] if s>0 else p,silver)
            face([p[0],p[1],(p[1][0],p[1][1]-.02*s,p[1][2]),(p[0][0],p[0][1]-.02*s,p[0][2])],matte)

def _plate(x,s,h,txt):
    box(x,0,h,.022,.54,.124,black)
    box(x+s*.015,0,h,.012,.515,.11,white if s>0 else yellow)
    label(txt,x+s*.025,0,h,.111,black,s*pi/2,.47)
    for i in [-1,1]:
        beam((x+s*.019,.239*i,h),(x+s*.023,.239*i,h),.005,black,5)

def _person(x,y,z,i,driver=False):
    coat=[_mk('Cab navy','172132','fabric'),_mk('Quilt','403C3B','fabric'),_mk('Pine','253934','fabric'),_mk('Maroon','602838','fabric')][0 if driver else i%4]
    skin=_mk('Cab • shade '+str(i%3),['AE7861','C49B80','6A4437'][i%3],'matte')
    sphere(x,y,z,.16,.203,.31,coat,9,6)
    sphere(x+.03,y,z+.355,.104,.097,.14,skin,9,6)
    sphere(x+.01,y,z+.418,.121,.101,.091,black,9,5)
    for a in (-1,1):
        beam((x,y+.176*a,z+.126),(x+.17,y+.238*a,z-.115),.071,coat,7)
        beam((x+.17,y+.238*a,z-.115),(x+.377,y+.138*a,z+(.056 if driver else -.147)),.058,coat,7,.041)

def _decker(index,heading):
    citybound=sin(heading)<0
    dest='City Centre' if citybound else 'Cribbs Causeway'
    num='3' if (index//2)%2==0 else '4'
    reg='WX58 JYG' if index%2==0 else 'WX58 JYC'
    plum=_mk('Citylines • metallic iris','633783','carpaint')
    trim=_mk('Citylines • nose moulding','48255E','carpaint')
    uv=_mk('Citylines • violet trim','976DB6','carpaint')
    turquoise=_mk('Seafoam handrail','62B7B5')
    luminous=_mk('Ceiling emitters','FCEACC','glow')
    cyan=_mk('Clean air bus','118464'); citron=_mk('Leaf','B5C734')
    if index==4:
        plum=_mk('Interurban indigo','213968','carpaint')
        trim=_mk('Interurban skirt','162237','carpaint')
        uv=_mk('Interurban gold','E8B86D','carpaint')
        num='X1';dest='Weston-super-Mare'
    # A continuous barrel roof and four formed alloy corner pillars
    w=1.266; front=5.28; back=-5.28; half=5.15
    under=.184; wt=1.136
    box(0,0,.35,10.4,1.88,.31,black)
    box(0,0,.554,10.26,2.31,.153,edge)
    box(0,0,2.396,10.245,2.48,.15,edge)
    box(-4.49,0,.959,1.28,2.44,.767,edge)
    box(-4.0,0,1.769,.06,2.445,.884,edge)
    box(4.972,0,2.7,.36,2.30,.46,black)
    for level in [2.289,4.123]:
        for s in (-1,1):
            box(0,s*.69,level,10.2,.07,.04,luminous)
            beam((-5.06,.55*s,level-.095),(4.69,.55*s,level-.095),.024,turquoise)
        for x in (-3.77,-2.16,-.64,.85,2.37,3.9):
            for s in (-1,1):
                beam((x,.56*s,level-1.63),(x,.56*s,level-.09),.021,turquoise)
    def roofz(y):return 4.434-.172*(y/w)**2
    def fro(y):return 5.283-.109*(y/wt)**2
    def bt(y):return -5.282+.104*(y/wt)**2
    for s in [-1,1]:
        for rear in (True,False):
            fp=bt if rear else fro; sign=-1 if rear else 1
            pts=[(sign*half+sign*.024*cos(t*pi/12),s*(wt+.13*sin(t*pi/12))) for t in range(7)]
            up=[(x,y,roofz(y)-.046*(j/6)**2) for j,(x,y) in enumerate(pts)]
            _ruled([(x,y,under) for x,y in pts],up,plum,sign*s<0)
            face(up+[(sign*half,s*wt,roofz(wt))],plum)
    ys=[-wt+i*wt/12 for i in range(25)]
    X=[(bt(y),y,roofz(y)) for y in ys];Y=[(fro(y),y,roofz(y)) for y in ys]
    _ruled(Y,X,plum)
    for s in (-1,1):
        pj=[(wt,roofz(wt)),(1.19,4.281),(1.238,4.258),(w,4.216)]
        a=[(-half,y*s,z) for y,z in pj];b=[(half,y*s,z) for y,z in pj]
        _ruled(b,a,plum,s<0)
        box(.02,s*w,4.158,10.30,.008,.117,plum)
    # Roof vents, saloon lights, insulated access covers
    for x in (-3.19,-.68,2.62):
        box(x,0,4.435,.73,.78,.076,edge)
        box(x,0,4.48,.70,.755,.031,matte)
        for j in range(7):
            box(x+.082*(j-3),0,4.50,.045,.65,.023,silver)
    # Bench and seat silhouettes behind a single pane of tinted glass
    for z0 in [0.641,2.471]:
        for i in range(13):
            x=-4.078+.693*i
            for s in (-1,1):
                if z0<1 and (x>2.8 or x<-3.65):continue
                y=.78*s
                box(x,y,z0+.384,.39,.825,.097,denim)
                for k in (-1,1):
                    cy=y+.207*k
                    box(x-.21,cy,z0+.66,.10,.397,.69,denim)
                    box(x-.21,cy,z0+.972,.121,.391,.061,uv)
                    if (i*29+k*9+s*4+index*29+int(z0))%7==1:
                        _person(x,cy,z0+.727,i)
                beam((x-.212,y+.335*s,z0+1.01),(x-.212,y-.335*s,z0+1.01),.015,turquoise)
    _person(4.337,-.712,1.444,index,True)
    box(4.787,-.592,1.094,.471,.981,.35,edge)
    beam((4.726,-.669,1.19),(4.62,-.67,1.409),.045,matte)
    for j in range(15):
        def pt(i):return (4.62+.15*cos(i*tau/15),-.67+.189*sin(i*tau/15),1.409+.095*cos(i*tau/15))
        beam(pt(j),pt(j+1),.014,black,6)
    for z0 in (1.002,3.376):
        beam((4.967,-1.13,z0),(4.967,1.13,z0),.023,turquoise)
    for y in [-.974,.978]:
        beam((4.965,y,2.463),(4.965,y,4.253),.023,turquoise)
    # Flanks, wheel cut-outs, side glazings and interior
    for s in [-1,1]:
        y=s*w
        def patch(x0,x1,z0,z1,m,off=0):
            p=[(x0,y+off*s,z0),(x1,y+off*s,z0),(x1,y+off*s,z1),(x0,y+off*s,z1)]
            face(p[::-1] if s>0 else p,m)
        cxs=(-2.996,2.899)
        edgeEnd=3.771 if s>0 else half
        start=-half
        for a in cxs:
            patch(start,a-.603,under,1.118,plum)
            arc=[(a+.603*cos(t*pi/20),y,.481+.61*sin(t*pi/20)) for t in range(21)]
            _ruled(arc,[(x,y0,1.118) for x,y0,z in arc],plum,s<0)
            _ruled(arc,[(x,y0-.203*s,z) for x,y0,z in arc],black)
            _ruled(arc,[(a+(x-a)*1.047,y0+s*.001,z+.023) for x,y0,z in arc],trim)
            start=a+.603
            _tyre(a,s,w,.506,True,a<0)
        patch(start,edgeEnd,under,1.118,plum)
        patch(-half,edgeEnd,1.118,1.19,plum)
        patch(-half,half,2.235,3.014,plum)
        patch(-half,half,2.98,3.007,trim,.005)
        patch(-half,half,2.954,2.971,uv,.005)
        patch(-half,half,2.24,2.262,uv,.005)
        patch(-half,-4.06,1.19,2.235,plum)
        patch(-half,-4.53,3.014,4.10,plum)
        def panes(xs,zlo,zhi):
            for j,(x0,x1) in enumerate(zip(xs[:-1],xs[1:])):
                rim=.029
                patch(x0,x0+rim,zlo,zhi,edge);patch(x1-rim,x1,zlo,zhi,black)
                patch(x0+rim,x1-rim,zlo,zlo+.033,edge);patch(x0+rim,x1-rim,zhi-.035,zhi,black)
                patch(x0+rim,x1-rim,zlo+.033,zhi-.035,glaze)
                if j%3==1 or (j==0 and zlo<2):
                    patch(x0+.033,x1-.033,zhi-.226,zhi-.029,black,.008)
                    patch(x0+.053,x1-.053,zhi-.194,zhi-.067,glass,.012)
                    patch(x0+.033,x1-.033,zhi-.23,zhi-.215,silver,.018)
        panes([-4.53,-3.43,-2.202,-.90,.34,1.584,2.804,4.001,5.15],3.014,4.10)
        panes([-4.06,-2.862,-1.681,-.503,.721,1.875],1.19,2.235)
        patch(1.875,3.771,1.19,2.235,plum)
        if s<0:
            panes([3.771,4.848,5.15],1.19,2.235)
            patch(3.88,4.818,1.485,1.507,silver,.006)
            for j in (0,1):
                patch(2.406+.564*j,2.757+.564*j,1.43,1.915,silver,.006)
                patch(2.471+.564*j,2.692+.564*j,1.566,1.847,black,.009)
            patch(3.733,5.143,.442,.465,trim,.005)
        else:
            panes([3.771,4.451,5.15],.214,2.235)
            patch(3.771,5.15,under,.214,edge)
            for x in (4.05,4.798):
                patch(x-.246,x+.234,1.147,1.206,edge,.009)
                beam((x,s*1.214,.43),(x,s*1.214,2.099),.021,turquoise)
            patch(2.159,3.639,1.739,2.021,black,.012)
            label(num+'  '+dest,2.90,y+s*.018,1.872,.177,led,pi,1.328)
        for x in (-4.88,-4.577,-2.144,-1.201,.01,1.373,2.202,3.637):
            patch(x,x+.009,under,1.183,trim,.007)
        for x in (-4.81,-2.21,.08,2.10,3.554):
            patch(x,x+.129,.518,.593,black,.008)
            patch(x+.012,x+.121,.532,.581,orange,.010)
        for k in range(22):
            patch(-5.032,-4.166,1.287+.036*k,1.303+.036*k,trim,.004)
        for k in range(14):
            patch(-5.076,-4.123,.673+.03*k,.686+.03*k,trim,.004)
        def decal(t,cx,cz,sz,lim,m=white):
            label(t,cx,y+s*.034,cz,sz,m,0 if s<0 else pi,lim)
        decal('express' if index==4 else 'citylines',-1.025,.761,.586,1.862)
        decal('X1' if index==4 else '3 / 4',1.007,.746,.823,1.686)
        decal('Bristol',4.092,2.685,.336,1.508)
        decal('FOR OUR CITY',4.092,2.399,.095,1.344)
        patch(-4.551,3.098,2.272,2.938,trim,.013)
        patch(-4.508,3.046,2.311,2.909,_mk('Theatre Midnight','182436'),.021)
        patch(-4.416,-2.96,2.313,2.899,_mk('Orpheus','AB3024'),.024)
        decal('BRISTOL',-3.698,2.742,.296,1.33)
        decal('OLD VIC',-3.698,2.501,.296,1.33)
        decal('A night at the theatre',-.115,2.665,.415,5.265)
        decal('KING STREET    •    BRISTOL     /     BRISTOLOLDVIC.ORG.UK',-.115,2.412,.115,4.597,_mk('Cream type','E6B468'))
        if s<0:
            patch(3.663,4.985,.615,.89,cyan,.009);patch(4.862,4.977,.615,.89,citron,.014)
            decal("I'm a clean bus",4.263,.766,.146,1.103)
    # Wraparound curved windscreen, masking borders cut from quartic arcs
    def frontrow(z,off=0):
        return [(fro(y)+off,y,z(y) if callable(z) else z) for y in ys]
    low=lambda y:.902+.398*(1-sqrt(max(0,1-(y/wt)**2)))
    high=lambda y:roofz(y)-.064-.179*(1-sqrt(max(0,1-(y/wt)**8)))
    rows=[(under,.0,None),(.235,.016,plum),(.396,.018,plum),(.422,.004,trim),(.643,.0,plum),(.662,-.007,trim),(low,-.002,plum),
          (lambda y:low(y)+.052,0,black),(2.385,.0,glaze),(2.451,0,black),(2.973,0,glass),(3.026,.0,black),(high,0,glaze),(lambda y:high(y)+.042,0,black),(roofz,0,plum)]
    base=None
    for z,off,m in rows:
        row=frontrow(z,off)
        if base:_ruled(base,row,m)
        base=row
    for y0 in [-1.033,-.261]:
        p1=(fro(y0)+.039,y0,2.403);p2=(5.336,y0+.395,2.205)
        beam(p1,p2,.018,black)
        beam((5.334,y0+.229,2.205),(5.334,y0+1.009,2.16),.013,edge)
        sphere(*p1,.031,.038,.031,matte,7,4)
    label('Bristol',5.297,0,4.235,.143,white,pi/2,.733)
    label('along Whiteladies Road',5.301,0,2.899,.077,white,pi/2,1.342)
    label(num,5.231,-.901,2.651,.422,led,pi/2,.335)
    label(dest,5.295,.176,2.661,.233,led,pi/2,1.784)
    label('express' if index==4 else 'citylines',5.292,0,.775,.234,white,pi/2,.886)
    label('37621' if index%2==0 else '37615',5.242,-.936,.903,.087,white,pi/2,.299)
    _plate(5.307,1,.307,reg)
    for side in (-1,1):
        A=[(.351,.257),(.522,.285),(.738,.477),(.832,.588),(.934,.611),(1.107,.632)]
        B=[(.053,.449),(.177,.508),(.242,.604),(.498,.604)]
        for arr in [A,B]:
            for (y1,z1),(y2,z2) in zip(arr,arr[1:]):
                beam((fro(y1)+.021,side*y1,z1),(fro(y2)+.021,side*y2,z2),.0075,trim,5)
        beam((5.146,side*1.278,3.212),(5.128,side*1.303,4.131),.015,chrome)
        beam((5.128,side*1.303,4.131),(5.116,side*1.254,4.156),.015,chrome)
        for h in [.614,1.079,2.42,3.004,4.143]:
            sphere(5.143,side*1.204,h,.018,.038,.015,white if h>2 else plum,8,4)
        for y in [.846,1.052]:
            beam((fro(y)+.012,side*y,.511),(fro(y)+.012,side*y,.588),.005,chrome)
    box(4.03,-.919,1.411,.164,.34,.519,matte)
    box(4.105,-.919,1.602,.12,.347,.094,uv)
    for s in [-1,1]:
        for yp,z,m,r in [(1.063,.775,orange,.072),(1.026,.539,light,.080),(.824,.539,chrome,.074)]:
            x0=fro(yp)
            beam((x0-.024,s*yp,z),(x0+.017,s*yp,z),r+.021,black,18)
            beam((x0+.021,s*yp,z),(x0+.029,s*yp,z),r,chrome,18)
            sphere(x0+.029,s*yp,z,.036,r*.72,r*.72,m,12,6)
        beam((5.086,s*1.245,2.353),(5.25,s*1.493,2.43),.023,black)
        beam((5.25,s*1.493,2.43),(5.29,s*1.495,2.10),.022,edge)
        sphere(5.287,s*1.493,2.003,.073,.093,.145,yellow if s<0 else black,10,6)
        box(5.227,s*1.493,2.003,.01,.141,.229,chrome)
    # Rear window, tail light towers, pool of vents and rear theatre poster
    base=None
    for z,m in [(under,None),(.526,plum),(.548,trim),(1.125,plum),(1.389,black),(1.535,plum),(1.612,black),(2.224,glaze),(2.258,black),(2.785,plum),(3.299,glass),(3.36,black),(4.04,glaze),(4.132,black),(roofz,plum)]:
        if index==4 and not callable(z) and z<3.36 and z>1.1:m=plum
        row=[(bt(y),y,z if not callable(z) else z(y)) for y in ys]
        if base:_ruled(base,row,m,True)
        base=row
    if index==4:
        # Blue interurban bus with deep scalloped louvres below the rear glazing.
        # Its shape is matched to the photograph. Advertising remains fictional.
        for i in range(38):
            z=2.247+i*.021
            a=.948*sqrt(max(.014,1-((z-3.019)/.795)**2))
            p=[(bt(y)-.015,y,z) for y in [a*k/9 for k in range(-9,10)]]
            _ruled(p,[(x,y,z+.025) for x,y,z in p],black if i%2 else edge,True)
        for i in range(11):
            a=.953-i*.004
            z=3.043+i*.024
            p=[(bt(y)-.018,y,z) for y in [a*k/8 for k in range(-8,9)]]
            _ruled(p,[(x,y,z+.026) for x,y,z in p],glass,True)
        sphere(-5.308,.257,2.542,.024,.126,.123,cyan,14,7)
        label('city   gold',-5.318,0,3.116,.259,uv,-pi/2,1.532,font='Italic')
        for n in range(7):
            box(-5.278,0,1.868+n*.027,.02,1.494,.014,trim)
        for sign in (-1,1):
            for k in range(5):
                z=.574+.343*k
                y=sign*1.081
                beam((bt(y),y,z),(bt(y)-.023,y,z),.078,silver,13)
                beam((bt(y)-.023,y,z),(bt(y)-.038,y,z),.056,red if k not in [0,3] else white,13)
        box(-5.295,0,1.328,.039,1.575,.731,trim)
        label('A journey   /   across the city',-5.32,0,1.487,.127,white,-pi/2,1.37)
        label('BRISTOL',-5.32,0,1.247,.284,white,-pi/2,1.255)
        label('express',-5.32,0,1.06,.105,uv,-pi/2,.583)
        _plate(-5.283,-1,.499,reg)
        return
    for k in range(8):box(-5.281,0,1.148+.029*k,.013,2.004,.009,edge)
    box(-5.281,0,.828,.058,1.64,.527,uv)
    label('37621' if index%2==0 else '37615',-5.233,.923,1.458,.080,white,-pi/2,.285)
    box(-5.288,0,3.592,.013,.233,.042,red)
    label('EMERGENCY EXIT',-5.303,0,3.658,.036,white,-pi/2,.276)
    box(-5.317,0,.828,.017,1.587,.483,_mk('Promotional card','2C454D'))
    for line,z,sz,m in [('Bristol   express' if index==4 else 'First   Bus',3.754,.218,white),(num,3.03,.339,led),('BRISTOL OLD VIC',.893,.190,white),('A  N I G H T  A T  T H E  T H E A T R E',.718,.067,yellow)]:
        label(line,-5.328,0,z,sz,m,-pi/2,1.474)
    _plate(-5.283,-1,.349,reg)
    for s in [-1,1]:
        for y,z,r,m in [(1.072,.399,.065,white),(1.073,.796,.079,brake),(1.073,.981,.067,orange),(.896,3.046,.058,brake)]:
            x=bt(y)
            beam((x+.061,s*y,z),(x-.013,s*y,z),r+.012,edge,16)
            sphere(x-.021,s*y,z,.027,r,r,m,12,6)
    beam((-5.293,-.284,4.176),(-5.293,.284,4.176),.017,red)


def _auto(kind,index):
    # Drivers in moving traffic. Unoccupied bays retain unlit red and
    # silver light clusters, including their wrapped and faceted surfaces.
    waiting=kind!='taxi' and index>=22
    if waiting:
        brake=_mk('Recessed tail reflectors','801B1D','carpaint')
        light=_mk('Dipped reflectors','A5B2B7','metal')
    else:
        brake=_mk('Rear lamps','FB2923','glow')
        light=_mk('Dipped beams','FFEAC3','glow')
    van=kind=='van';cab=kind=='taxi';suv=kind=='suv'
    hatch=kind=='car' and (index%5 in [0,2,4]); saloon=not (van or cab or suv or hatch)
    rng=_rng.Random(index+97)
    paint=[('Carbon','232635'),('Quartz','D3D3D0'),('Claret','842428'),('Pearl','DDDCD0'),('Slate','585E66'),('Black pearl','1E2228'),('Marine','314869'),('Silver','92999B'),('Pine','24403C'),('Blush','962921')]
    base,col=paint[(index*7+3)%len(paint)]
    if van:base,col=[('Porcelain','DCDAD1'),('Pewter','8C969A'),('French blue','45738B'),('Trade white','D3D3CB')][index%4 if index!=30 else 0]
    if index==26:base,col='Black pearl','1E2228'
    if index==27:base,col='Quartz','D3D3D0'
    if index==161:base,col='Silver','ACAFB2'
    if index==182:base,col='Signal red','B52C22'
    if index==172:base,col='Carbon','232635'
    if index==164:base,col='Pewter grey','777C7F'
    if index==171:base,col='Deep blue','1C2842'
    if index==178:base,col='Mars red','BB271F'
    if index==170:base,col='Limestone','E0DDD3'
    if index==284:base,col='Alloy','B7BBBE'
    if index==285:base,col='Sea foam','92B7AD'
    if index==286:base,col='Charcoal','181C22'
    if cab:base,col='Bristol blue','2561B4'
    body=_mk(base,col,'carpaint')
    # Parametric coachwork • longitudinal belt, break points and glazing.
    # half length, half width, roof height, belt line, outer tyre radius, wheelbase,
    # roof cap at rear, roof cap at front, glass heel rear, glass heel front
    if cab:L,w,H,b,r,B,u,v,t,q=2.345,.948,1.836,1.021,.35,2.885,-1.738,.642,-2.061,1.094
    elif van and index==30:L,w,H,b,r,B,u,v,t,q=2.279,.952,1.827,1.003,.331,2.848,-2.097,.652,-2.158,1.739
    elif van:L,w,H,b,r,B,u,v,t,q=2.608,1.015,2.208,1.069,.37,3.262,-2.409,.89,-2.502,1.967
    elif suv:L,w,H,b,r,B,u,v,t,q=2.345,.964,1.667,1.039,.362,2.775,-1.664,.407,-2.187,1.232
    elif hatch:L,w,H,b,r,B,u,v,t,q=2.082,.89,1.481,.913,.328,2.57,-1.408,.197,-1.947,1.137
    else:L,w,H,b,r,B,u,v,t,q=2.321,.917,1.423,.898,.335,2.748,-1.061,.255,-1.856,1.177
    center=.072 if not van else -.035
    backx=center-.5*B;forex=center+.5*B
    k=.044 if van else .035
    step=.182 if suv else .151
    def cutoff(x):return min(1,max(0,(abs(x)-(L-.328))/.328))
    def width(x):return w-(.122 if not van else .058)*(1-sqrt(max(0,1-cutoff(x)**2)))
    def belt(x):
        if x<t:return b-.098*((t-x)/(L+t))**1.2
        if x>q:return b-(.099 if cab else (.211 if van else .171))*((x-q)/(L-q))**1.57
        return b+.016*(x-q)/(t-q)
    def arch(x):
        f=min(abs(x-backx),abs(x-forex));R=r+.048
        if f<R+.00001:return r-.015+sqrt(max(0,R**2-f*f))
        return step
    def sidewidth(x):return width(x)-.044
    box(0,0,.249,2*L-.379,2*w-.421,.151,black)
    xs=[-L+i*.021 for i in range(5)]+[L-i*.021 for i in range(5)]+[-L+i*(2*L)/24 for i in range(25)]+[t,q,u,v,-L+.142,L-.142,-L+.228,L-.228]
    for x in [backx,forex]:
        xs.extend(x+(r+.048)*cos(i*pi/14) for i in range(15))
        xs.extend([x-r-.061,x+r+.061])
    xs=sorted(set(round(x,6) for x in xs))
    def cross(x,s):
        z=arch(x);y=width(x);p=belt(x);d=p-z
        # Use explicit creases only at the edges of sculpted panels.
        return [(x,s*(y-.114),z-.008),(x,s*(y-.022),z),(x,s*(y-.010),z+d*.089),(x,s*(y-.02),z+d*.135),
                (x,s*(y-.003),p-d*.284),(x,s*y,p-.090),(x,s*(y-.006),p-.061),(x,s*(y-.029),p-.013),(x,s*(y-.044),p)]
    for s in [-1,1]:
        rows=[cross(x,s) for x in xs]
        verts=[p for row in rows for p in row]; fs=[]; mats=[]
        for i in range(len(xs)-1):
            for j in range(8):
                a=i*9+j
                f=(a,a+9,a+10,a+1)
                fs.append(f if s<0 else f[::-1])
                mats.append((black if suv or j==0 else edge) if j<2 else body)
        mesh(verts,fs,mats)
        for a in [backx,forex]:
            arc=[(a+(r+.048)*cos(i*pi/16),s*(w-.011),r-.015+(r+.048)*sin(i*pi/16)) for i in range(17)]
            _ruled(arc,[(x,s*(w-.295),z) for x,y,z in arc],black)
            _ruled(arc,[(x+.019*cos(i*pi/16),s*(w+.002),z+.023*sin(i*pi/16)) for i,(x,y,z) in enumerate(arc)],edge if suv else body,s<0)
            _tyre(a,s,w,r,False,False)
        beam((backx+r+.072,s*(w-.004),step+.077),(forex-r-.072,s*(w-.004),step+.077),.011,chrome if cab or suv else matte,6)
    def glass_top(x):
        d=min(max(0,(x-t)/(u-t)),max(0,(q-x)/(q-v)),1)
        # rounded top of the window bow
        return belt(x)+d*(H-b-.062)-.011*d**3-.113*d*((x-(u+v)*.5)/((v-u)*.92))**2+.098*d*(1-d)
    def fender_top(x):
        z=glass_top(x);taper=(.068 if van else (.121 if cab else .169))
        return sidewidth(x)-taper*(z-belt(x))/(H-b-.052)
    def barpoint(x,s,lam):
        return (x,s*(sidewidth(x)*(1-lam)+lam*fender_top(x)),belt(x)*(1-lam)+glass_top(x)*lam)
    # four door panels, wing mirrors, glass panes and wheel arches
    mid=q-1.088 if not cab else q-1.02
    rear=mid-(1.423 if cab else 1.017) if not van else -1.871
    rear=max(rear,t+.212)
    front=q-.202 if not van else 1.423
    pillar=mid if not van else .214
    for s in [-1,1]:
        ys=s*(w+.006)
        cuts=[t,t+.106,u-.111,u,pillar-.074,pillar+.074,v,v+.084,q-.125,q]
        if not van:cuts.extend([rear-.07,rear+.067])
        cuts=sorted(set(max(t,min(q,round(x,5))) for x in cuts+[v+(q-v)*j/9 for j in range(1,9)]+[u+(t-u)*j/9 for j in range(1,9)]+[u+(v-u)*j/9 for j in range(1,9)]))
        for x0,x1 in zip(cuts,cuts[1:]):
            if x1-x0<.00001:continue
            full=((x0+x1)*.5<t+.105 or (x0+x1)*.5>q-.124 or ((x0+x1)*.5<pillar-.073 and van))
            pillarzone=(pillar-.075<.5*(x0+x1)<pillar+.075 or rear-.071<.5*(x0+x1)<rear+.071)
            m=body if full else edge if pillarzone else glaze
            def edge_profile(x):
                return [barpoint(x,s,h) for h in (0,.026,.066,.873,.915,1)]
            a,bx=edge_profile(x0),edge_profile(x1)
            for i,ma in enumerate([chrome if not van else body,black,m,edge,body] if not full else [body]*5):
                P=[a[i],bx[i],bx[i+1],a[i+1]]
                P=[p for ip,p in enumerate(P) if p!=P[ip-1]]
                if len(P)>=3:face(P if s<0 else P[::-1],ma)
        beam((rear,s*(w-.031),b-.004),(q-.105,s*(w-.031),b-.004),.009,chrome)
        for xx in [rear,pillar,front]:
            zmin=arch(xx)+.024
            yy=width(xx)
            beam((xx,s*(yy-.017),zmin),(xx,s*(yy+.001),b-.093),.005,edge,5)
            beam((xx,s*(yy+.001),b-.093),(xx,s*(yy-.033),belt(xx)),.005,edge,5)
        for xx in [rear+.187,pillar+.132]:
            box(xx,s*(width(xx)-.004),b-.125,.178,.028,.031,black)
            box(xx,s*(width(xx)+.003),b-.116,.175,.035,.018,chrome if cab else body)
        if van and index!=30:
            box(-1.201,.995*s,.802,2.338,.052,.047,edge)
            box(-1.103,.967*s,1.553,1.984,.04,.491,body)
        if suv:
            beam((u+.093,s*.579,H+.014),(v-.09,s*.579,H+.014),.024,silver)
            for xx in (u+.163,v-.164):box(xx,s*.579,H-.012,.173,.049,.069,black)
        beam((front-.069,s*(w-.079),b+.081),(front-.144,s*(w+.035),b+.077),.027,black)
        sphere(front-.153,s*(w+.077),b+.086,.084,.11,.062 if not van else .119,body if not van else black,10,6)
        box(front-.219,s*(w+.082),b+.084,.021,.142,.065 if not van else .171,chrome)
        box(front-.129,s*(w+.181),b+.074,.067,.014,.013,white)
    # windscreen, bonnet and shallow-curvature roof surface
    def upperrow(x):
        h=glass_top(x);sw=fender_top(x)
        return [(x,sw*j/8,h+(.054 if u<=x<=v else .046)*(1-(j/8)**4)) for j in range(-8,9)]
    us=sorted(set([x for x in xs if x<=t or x>=q]+[t,u,v,q,u-.064,t+.061,v+.048,q-.036,(v+u)*.5]+[v+(q-v)*j/9 for j in range(1,9)]+[u+(t-u)*j/9 for j in range(1,9)]+[u+(v-u)*j/9 for j in range(1,9)]))
    last=None
    for x in us:
        cur=upperrow(x)
        if last is not None:
            xm=.5*(last[0][0]+x)
            m=glaze if v+.04<xm<q-.03 or (not van and t+.059<xm<u-.062) else body
            if v<xm<v+.048 or q-.036<xm<q:m=edge
            _ruled(last,cur,m,True)
        last=cur
    for s in (-1,1):
        xm=forex-.545; x2=xm-.431
        for xm1,xm2 in [(v,q),(u,t)]:
            if van and xm2==t:continue
            xx=[xm1+j*(xm2-xm1)/10 for j in range(11)]
            def bc(x,off):
                X=upperrow(x)[-1 if s>0 else 0]
                return (X[0],X[1]-off*s,X[2]+.003+min(.040,off*.21))
            for a0,a1,m in [(-.009,.047,body),(.047,.065,edge)]:
                _ruled([bc(x,a0) for x in xx],[bc(x,a1) for x in xx],m,(xm2>xm1)==(s>0))
        beam((q,s*.136,b+.051),(q-.118,s*.666,b+.137),.008,matte,5)
        x0=-.151 if not van else .638
        for xx in ([x0] if van else [x0,x0-.925]):
            box(xx,.417*s,b-.243,.503,.435,.17,seat)
            box(xx-.214,.417*s,b,.116,.448,.521,seat)
            sphere(xx-.226,.417*s,b+.284,.08,.159,.12,edge,8,5)
        if s<0 and not waiting:
            _person(x0+.061,-.438,b+.024,index,True)
    # end caps, front intake, light nacelles and reflective plates
    for sign in [-1,1]:
        pos=sign*L
        Y=width(pos)
        points=cross(pos,-1)+upperrow(pos)[1:-1]+cross(pos,1)[::-1]
        face(points[::-1] if sign>0 else points,body)
        low=step+.045
        box(pos+.004*sign,0,low,.014,Y*1.825,.09,black)
        # A return at the edge of the valance gives a recognisable soft bumper silhouette.
        def contour(off,zz):
            return [((L+off+.018*(1-h*h)-max(0,abs(h)-.76)**2*3.14)*sign,h*Y*1.07,zz+.03*h*h) for h in [-1,-.987,-.959,-.90,-.83,-.76,-.56,0,.56,.76,.83,.90,.959,.987,1]]
        A=[(low-.051,.018,edge),(low+.029,.046,edge),(low+.053,.054,body),(low+.104,.061,body),(low+.129,.054,body),(low+.147,.028,body),(low+.166,-.002,body),(low+.177,-.015,edge)]
        if sign<0:A=[(h+.042,d,c) for h,d,c in A]
        for (h,d,_),(h2,d2,m) in zip(A,A[1:]):
            _ruled(contour(d,h),contour(d2,h2),m,sign<0)
        if sign<0:
            for s in (-1,1):
                box(pos-.064,s*Y*.702,low+.136,.02,.175,.021,red)
                beam((pos-.008,s*.471,low+.217),(pos-.009,s*.488,belt(pos)-.109),.006,matte,5)
            beam((pos-.014,-.502,low+.216),(pos-.014,.502,low+.216),.006,matte,5)
            if not van:
                box(pos-.049,0,low+.04,.05,1.05,.062,black)
                box(pos-.046,0,belt(pos)-.016,.099,1.206,.023,body)
        else:
            for s in (-1,1):
                box(pos+.051,s*Y*.767,low+.151,.065,.179,.11,edge)
                box(pos+.088,s*Y*.767,low+.175,.012,.144,.015,chrome)
        height=belt(pos)-.086
        if sign>0:
            box(pos+.047,0,low+.117,.071,1.07,.131,edge)
            for s in (-1,1):
                box(pos+.063,s*.513,low+.116,.068,.173,.091,black)
                box(pos+.094,s*.507,low+.116,.012,.119,.035,white)
            if cab:
                box(pos+.019,0,.642,.09,.752,.476,chrome)
                box(pos+.067,0,.634,.029,.699,.437,black)
                for k in range(19):
                    box(pos+.089,(k-9)*.035,.634,.027,.011,.425,chrome)
            else:
                box(pos+.023,0,height-.085,.049,.973,.173,black)
                for j in range(4):box(pos+.047,0,height-.022-.031*j,.013,.952,.012,silver if j==0 else matte)
                beam((pos+.044,0,height-.084),(pos+.059,0,height-.084),.051,chrome,12)
                beam((pos+.056,0,height-.084),(pos+.061,0,height-.084),.031,black,12)
        else:
            if van:
                box(pos-.006,0,1.179,.023,.019,.731,edge)
                for S in [-1,1]:
                    beam((-L+.12,.519*S,H-.64),(-L+.104,.677*S,H-.246),.013,black)
                    box(-L+.019,.426*S,H-.614,.097,.748,.659,body)
                    box(-L-.035,.427*S,H-.611,.026,.64,.564,body)
                    box(-L-.033,.717*S,H-.498,.034,.164,.031,silver)
                box(pos-.016,0,H-.34,.04,.439,.047,brake)
                box(pos-.023,.133,1.122,.079,.176,.046,black)
            else:
                box(pos-.006,0,height-.122,.021,Y*1.626,.019,chrome)
                beam((pos-.003,0,height-.029),(pos-.032,0,height-.029),.039,chrome,12)
                beam((pos-.007,-.501,low-.003),(pos-.07,-.501,low-.003),.042,chrome,10)
                beam((pos-.071,-.501,low-.003),(pos-.076,-.501,low-.003),.033,black,10)
        _plate(pos+(.091 if sign>0 else .043)*sign,sign,.371 if cab and sign>0 else height-.187 if sign<0 else height-.172,
               ['WN','WX','WR','YT','VK','GK','WP','WM','WV'][index%9]+str([18,66,71,16,19,22,64,20][index%8])+' '+''.join(_rng.Random(index*9+j).choice('ABCDEFGHJKLMNPRSTUVWXYZ') for j in range(3)))
        for s in [-1,1]:
            if cab and sign>0:
                beam((pos-.028,s*.658,.676),(pos+.044,s*.658,.676),.134,chrome,18)
                beam((pos+.042,s*.658,.676),(pos+.056,s*.658,.676),.109,edge,18)
                sphere(pos+.067,s*.658,.676,.043,.098,.098,light,12,7)
                sphere(pos+.04,s*.664,.469,.026,.067,.044,orange,10,6)
            elif van and sign<0:
                box(pos-.023,s*.804,1.071,.094,.129,.61,red)
                box(pos-.076,s*.804,1.201,.02,.113,.141,brake)
                box(pos-.074,s*.804,.996,.02,.118,.058,white)
            else:
                # Lamp slices wrap over the outer corners of each wing
                P=[(.0,.459,-.031,.042),(.0,Y*.788,-.067,.064),(-.014,Y-.011,-.055,.083),(-.159,w-.033,-.016,.13),(-.316,w-.004,.054,.16),(-.408,w-.009,.155,.161)]
                def strip(h,of=0):
                    return [((L+dx+of+.024)*sign,(dy+of)*s,height+a+(c-a)*h) for dx,dy,a,c in P]
                _ruled(strip(0),strip(1),glass if sign>0 else red,s*sign<0)
                _ruled(strip(.103,.004),strip(.284,.004),light if sign>0 else brake,s*sign<0)
                _ruled(strip(.732,.005),strip(.831,.006),chrome if sign>0 else white,s*sign<0)
                for j in range(2):
                    sphere(pos+.033*sign,s*(Y-.082-.124*j),height+.008,.019,.047,.035,light if sign>0 else brake,8,4)
    if cab:
        box(.234,0,H+.033,.209,.502,.144,black)
        box(.317,0,H+.046,.073,.449,.127,_mk('Cab sign','FFBA17','glow'))
        label('TAXI',.358,0,H+.051,.119,black,pi/2,.355)
        for s in [-1,1]:
            label('BRISTOL',.428,s*(w+.012),.755,.101,white,pi if s>0 else 0,.607)
            label('CITY COUNCIL',.428,s*(w+.012),.669,.059,white,pi if s>0 else 0,.604)
    if van and index!=30:
        for s in (-1,1):
            if index%3==2:continue
            label('WEST   &   AVON' if index%3 else 'TEMPLE  GLASS',-1.034,s*(w-.011),1.594,.233,_mk('Trade blue','19345A'),pi if s>0 else 0,1.766)
            label('PLUMBING    /    HEATING' if index%3 else 'GLAZING    /    JOINERY',-1.034,s*(w-.011),1.402,.103,_mk('Trade red','842C17'),pi if s>0 else 0,1.755)

def vehicle(x,y,z,yaw,kind,index,slope=0,roll=0,travel=None):
    """Single placed, grouped asset. slope is forward road gradient, e.g. 0.09."""
    _palette()
    global _travel
    _travel=travel or {}
    k={'bus':'First Bristol  /  Citylines','taxi':'Bristol  /  Hackney carriage','car':'Motor traffic','van':'Trades','suv':'Estate'}[kind]
    setgroup('Transport  |  Bristol',f'{k}  {index:03d}')
    with frame(x,y,z,yaw,-atan(slope),roll):
        if kind=='bus':_decker(int(index),yaw)
        elif kind=='car' and index==22:
            import roundback
            roundback.build()
        else:_auto(kind,int(index))
