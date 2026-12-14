"""Small silver two-door at the near end of College Green's loading bay.
A separate coach-built mesh, symmetric in y, nose at +x. No logo or real
numberplate is reproduced. Dimensions and panel breaks from appearance.
"""
from kit import *
from math import *
import vehicles as v

def loft(rows,paint,flip=False):
    n=len(rows[0]);verts=[a for row in rows for a in row]
    faces=[];ms=[]
    for i in range(len(rows)-1):
        for j in range(n-1):
            k=i*n+j
            f=(k,k+n,k+n+1,k+1)
            faces.append(f[::-1] if flip else f)
            ms.append(paint(i,j) if callable(paint) else paint)
    mesh(verts,faces,ms)

def outline(pts,r,m,steps=7):
    for a,b in zip(pts,pts[1:]):
        if dist(a,b)>.0001:beam(a,b,r,m,steps)

def build():
    body=v._mk('Pearl grey metallic','A3AAA9','carpaint')
    grey=v._mk('Reflector gasket','37393B','rubber')
    nickel=v._mk('Rain-polished brightwork','ADAFAC','chrome')
    tail=v._mk('Round tail lenses','B8262F','carpaint')
    pearl=v._mk('Light diffusers','DFDFCE','carpaint')
    b=v.black;tyre=v.tread
    # Lower monocoque. The outer wings cover the wheel cutouts independently.
    def side(x):
        return .749-.059*(abs(x)/2)**2-.147*max(0,(abs(x)-1.575)/.438)**2.43
    def waist(x):
        return .942-.048*x-.211*(max(0,x-1.074)/.946)**1.61-.146*(max(0,-x-1.406)/.614)**1.39
    def low(x):
        d=min(abs(x-1.285),abs(x+1.224))
        return .159 if d>.381 else .318+sqrt(max(0,.381**2-d*d))
    stations=[-2.013+4.026*i/60 for i in range(61)]
    for x0 in [-1.224,1.285]:
        stations.extend(x0+.381*cos(i*pi/18) for i in range(19))
        stations.extend([x0-.385,x0+.385])
    stations=sorted(set(stations))
    box(.03,0,.176,3.49,1.22,.105,b)
    for s in (-1,1):
        def lower(x):
            y=side(x);h=waist(x);d=low(x)
            return [(x,s*(y+j),d+(h-d)*t) for t,j in [(0,-.142),(.041,-.024),(.184,.003),(.415,.021),(.76,.019),(.92,.013),(1,0)]]
        loft([lower(x) for x in stations],lambda i,j:b if j==0 else body,s>0)
        outline([(x,s*(side(x)+.003),.209) for x in [-.813,-.66,.28,.861]],.035,body,9)
        outline([(x,s*(side(x)+.029),waist(x)-.136) for x in [-.721,-.283,.25,.706]],.009,grey)
        # The wheel housing carries a rounded fender, a returned lip and dark liner.
        for ax in [-1.224,1.285]:
            v._tyre(ax,s,.902,.333)
            def lip(t):
                r=.381
                a=ax+r*cos(t);z=.321+r*sin(t)
                return [(a,s*.652,z),(a,s*.862,z),(a+.014*cos(t),s*.884,z+.021*sin(t)),
                    (ax+.44*cos(t),s*.902,.325+.447*sin(t)),
                    (ax+.548*cos(t),s*.894,.366+.498*sin(t)),
                    (ax+.653*cos(t),s*.844,.433+.484*sin(t)),
                    (ax+.707*cos(t),s*.751,.519+.393*sin(t)),
                    (ax+.722*cos(t),s*.579,.593+.319*sin(t))]
            arcs=[lip(i*pi/34) for i in range(35)]
            for j in [0,-1]:
                row=arcs[j]
                bottom=[(x,y,.196+.013*(k>2)) for k,(x,y,z) in enumerate(row)]
                if not j:arcs.insert(0,bottom)
                else:arcs.append(bottom)
            loft(arcs,lambda i,j:b if j==0 else grey if j==1 else body,s<0)
            edge=[(ax+.39*cos(i*pi/29),s*.881,.321+.398*sin(i*pi/29)) for i in range(30)]
            outline(edge,.009,body)
        for x in [-.678,.731]:
            zp=waist(x)
            outline([(x,s*(side(x)+d+.002),h) for d,h in [(.006,.225),(.022,.51),(.019,zp-.123),(0,zp)]],.0047,grey,5)
        sphere(-.457,s*.778,.827,.118,.013,.033,grey,16,6)
        sphere(-.447,s*.793,.834,.104,.014,.024,nickel,16,7)
    # Arched greenhouse. Bands meet at the top of the quarterlight and follow
    # the shell curvature around the front and rear windscreen shoulders.
    def arc(x):
        t=(x+.104)/1.506
        return max(0.,1-t*t)
    def inner(x,s,t):
        f=arc(x)
        return (x,s*(side(x)-.172*t*(f**.656)),waist(x)+.528*f*t)
    def crown(x,q):
        a,y,z=inner(x,1,1)
        return x,y*q,z+(.069+.053*arc(x))*(1-q*q)
    xs=sorted(set(stations+[-1.61,-1.449,-1.389,-1.352,-1.291,-1.166,-.823,-.721,-.69,-.372,-.298,.421,.462,.577,1.008,1.279,1.325,1.402]))
    for s in [-1,1]:
        def sash(i,j):
            x=(xs[i]+xs[i+1])*.5
            if not (-1.389<x<1.279):return body
            if -.372<x<-.298:return b
            if j in (0,5):return body
            if j in (1,4) or x<-1.352 or x>1.234:return grey
            return v.glaze
        loft([[inner(x,s,t) for t in [0,.066,.106,.503,.859,.916,1.]] for x in xs],sash,s>0)
        outline([inner(x,s,.069) for x in xs if -1.389<=x<=1.279],.009,grey)
        outline([inner(x,s,.927) for x in xs if -1.352<=x<=1.279],.011,body)
        beam((.677,s*.692,1.041),(.601,s*.839,1.019),.021,b)
        sphere(.595,s*.906,1.033,.086,.128,.065,body,17,8)
        sphere(.533,s*.903,1.033,.021,.104,.052,nickel,14,7)
        # Two seats, stitched head restraints, back bench and dark fascia.
        box(-.061,s*.332,.614,.481,.459,.117,v.seat)
        with frame(-.294,s*.332,.848,0,-.228):
            sphere(0,0,0,.092,.241,.326,v.matte,13,7)
            for k in (-1,1):beam((0,k*.065,.223),(0,k*.065,.354),.009,nickel)
            sphere(0,0,.354,.074,.157,.105,v.matte,13,7)
    box(-.807,0,.824,.257,1.056,.261,v.seat)
    sphere(.721,0,.828,.322,.639,.121,v.matte,14,8)
    qs=[-1+2*k/24 for k in range(25)]
    def topmat(i,j):
        x=(xs[i]+xs[i+1])*.5;q=abs(.5*(qs[j]+qs[j+1]))
        if -1.389<x<-.69 or .421<x<1.325:
            if q>.894:return body
            if q>.811 or x<-1.352 or -.721<x<-.69 or .421<x<.462 or x>1.279:return grey
            return v.glaze
        return body
    loft([[crown(x,q) for q in qs] for x in xs],topmat)
    for s in (-1,1):
        outline([crown(x,s*.89) for x in xs if -1.449<=x<=1.402],.012,body)
        outline([crown(x,s*.803) for x in xs if 1.402<=x or x<=-1.449],.004,grey)
        for x in [-1.29,-1.19,-1.09,-.99,-.89,-.79]:
            outline([crown(x,s*k/10) for k in range(9)],.0017,v.silver,4)
    for i in [0,1]:
        outline([crown(1.27-j*.016,(-.725+i*.69)+j*.061) for j in range(10)],.009,b)
    # Tailgate, valances, rounded lamp housings and number plates.
    for s in [-1,1]:
        x=2.013*s;H=waist(x)
        def cap(q,f,dx=0):
            a,y,z=crown(x,q)
            return x+s*((.037*(1-f**6)+.043*sin(f*pi))*(1-q*q)+dx),y,.157+(z-.157)*f
        loft([[cap(q,f) for f in [0,.21,.358,.57,.765,.936,1]] for q in qs],body,s<0)
        # Rolled vertical strip closing off the waist-to-tail return, behind lenses.
        for a in (-1,1):
            ys=side(x)
            loft([[(x,a*(ys+j),.157+(H-.157)*t) for t,j in [(0,-.142),(.041,-.024),(.184,.003),(.415,.021),(.76,.019),(.92,.013),(1,0)]],
                  [(x+s*.002,a*(ys-.061),.157+(H-.157)*t) for t in (0,.041,.184,.415,.76,.92,1)]],body,s*a<0)
        def bumper(t,h,o):
            return (s*(2.032+o-.263*t**4),.832*t,h+.042*t*t)
        loft([[bumper(t,h,o) for h,o in [(.162,-.169),(.221,-.024),(.245,.018),(.33,.047),(.416,.034),(.449,-.019),(.47,-.104)]] for t in qs],lambda i,j:grey if j<2 else body,s<0)
        if s<0:
            v._plate(-2.104,-1,.525,'WX04 GAR')
            outline([cap(q,.225+.369*q*q,.02) for q in qs],.012,grey)
            beam((-2.112,0,.727),(-2.127,0,.727),.05,nickel,18)
            beam((-2.132,0,.727),(-2.133,0,.727),.033,grey,18)
            outline([crown(-.676,j*.08) for j in range(-4,5)],.014,tail)
        else:
            box(2.103,0,.339,.037,1.023,.14,grey)
            for j in range(3):box(2.126,0,.296+j*.036,.015,.966,.009,v.silver)
            v._plate(2.141,1,.402,'WX04 GAR')
            beam((2.063,0,.634),(2.084,0,.634),.049,nickel,16)
        for sideSign in (-1,1):
            # Quarter caps join the arched wing to the central bonnet.
            sphere(s*1.826,sideSign*.564,.544,.222,.242,.288,body,20,11)
            with frame(s*1.974,sideSign*.592,.689 if s<0 else .673,s*sideSign*.27,-s*.248):
                sphere(0,0,0,.061,.168,.118 if s<0 else .149,nickel,22,11)
                sphere(s*.019,0,0,.067,.151,.101 if s<0 else .136,tail if s<0 else pearl,22,11)
                if s<0:
                    sphere(-.074,0,-.022,.016,.106,.012,v.white,15,6)
                    sphere(-.079,0,.023,.013,.057,.018,v.brake,14,6)
                else:sphere(.079,0,.017,.019,.071,.058,v.light,13,7)
            sphere(s*2.035,sideSign*.483,.283,.021,.044,.04,tail if s<0 else v.orange,14,7)
    beam((-1.881,-.472,.167),(-2.066,-.472,.167),.047,nickel,12)
    beam((-2.072,-.472,.167),(-2.079,-.472,.167),.037,b,12)
    beam((-.366,0,1.572),(-.588,0,1.886),.0064,grey,6)
