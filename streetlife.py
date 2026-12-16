"""Park Street cast-iron, street transport, street life. Local +X uphill, -Y outward.
Dimensions in metres. The people are original posed, dressed geometry, not cutouts.
"""
from kit import *
from math import *
from random import Random
from functools import lru_cache

@lru_cache(None)
def _m(h,k='matte'):
    return mat('Street | '+k+' | '+h,h,k)

def _init():
    global iron, edge, bare, rubber, black, cream, gold, glass, clear, roadblue, traffic, dark, chalk, wood, zinc, brass, signred, orange, led, lamp, fix, red, green, yellow, off, rust
    iron=_m('1B2329','iron'); edge=_m('313B40','metal'); bare=_m('909795','metal')
    rubber=_m('171A1C','rubber');black=_m('090E12');cream=_m('DFDFD3','paint')
    gold=_m('DBB551','paint');glass=_m('475560','glass');clear=_m('CDDFDF','clear')
    roadblue=_m('145792','paint');traffic=_m('E7B50B','paint');dark=_m('233037','paint');chalk=_m('D4D0C2')
    wood=_m('906445','paint');zinc=_m('B3B1A7','metal');brass=_m('B89550','metal')
    signred=_m('AA2032','paint');orange=_m('EA582B','paint')
    led=_m('FFA64C','glow');lamp=_m('FCE1B7','glow');fix=_m('5A5C54','metal')
    red=_m('FF2817','glow');green=_m('14F9C0','glow');yellow=_m('EBA515','glow')
    off=_m('1D1A1C','glass');rust=_m('99573F','rust')

def _lathe(x,y,p,m,n=12):
    # (z,radius) low to high; coloured sections allowed
    verts=[];fs=[];ms=[]
    for z,r in p:
        verts.extend([(x+r*cos(2*pi*i/n),y+r*sin(2*pi*i/n),z) for i in range(n)])
    for j in range(len(p)-1):
        for i in range(n):
            a=j*n+i; b=j*n+(i+1)%n
            fs.append((a,b,b+n,a+n));ms.append(m[j] if type(m)==list else m)
    fs.extend((tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))));ms.extend([ms[0],ms[-1]])
    mesh(verts,fs,ms)
def _chain(ps,r,m,n=6):
    for a,b in zip(ps[:-1],ps[1:]):beam(a,b,r,m,n)
def _arc(x,y,z,r,start,end,m,w,n=10,ax=0):
    ps=[(x+r*cos(start+i*(end-start)/n),y,z+r*sin(start+i*(end-start)/n)) for i in range(n+1)]
    if ax: ps=[(x,y+(a-x),c)for a,b,c in ps]
    _chain(ps,w,m)
def _plate(x,y,z,w,d,h,rad,m):
    pts=[]
    for cx,cz,i in [(w/2-rad,h/2-rad,0),(-w/2+rad,h/2-rad,1),(-w/2+rad,-h/2+rad,2),(w/2-rad,-h/2+rad,3)]:
        for j in range(4):
            a=pi*(i+j/3)*.5;pts.append((x+cx+rad*cos(a),z+cz+rad*sin(a)))
    vs=[(a,y+s*d*.5,b) for s in (-1,1) for a,b in pts]
    nn=len(pts);fs=[tuple(range(nn)),tuple(reversed(range(nn,2*nn)))]
    for i in range(nn):
        j=(i+1)%nn;fs.append((j,i,i+nn,j+nn))
    mesh(vs,fs,m)

def _lamp(i):
    # Park Street single pendant. Scroll below beam, turned shoes, opal dish.
    _lathe(0,0,[(-.18,.127),(.08,.127),(.103,.117),(.175,.113),(.196,.099),(1.43,.091),(1.46,.114),(1.51,.115),(1.57,.089),(1.62,.075),(5.9,.056),(5.92,.075),(5.99,.074),(6.02,.056),(7.96,.052),(8.01,.067),(8.09,.067),(8.11,.048),(8.28,.046),(8.31,.064),(8.35,.037),(8.49,.007)],iron,14)
    for z in [.10,.21,1.46,1.54,5.96,7.48,8.03,8.29]:cyl(0,0,z,.13 if z<1.55 else .08,.018,edge)
    box(0,-.095,.72,.112,.018,.5,edge)
    for z in [.51,.92]:sphere(0,-.109,z,.009,.005,.009,bare,6,3)
    _chain([(0,0,8.05),(0,-1.88,8.05)],.029,iron,10)
    _chain([(0,0,8.25),(0,-.94,7.67),(0,-1.44,8.045)],.015,iron)
    _chain([(0,0,7.48),(0,-.85,8.043)],.016,iron)
    for yy,zz,rad in [(-.76,7.94,.105),(-1.27,7.934,.11),(-.18,7.81,.113)]:
        _arc(0,yy,zz,rad,0,tau,iron,.009,12,1)
    y=-1.74
    _lathe(0,y,[(7.29,.035),(7.32,.11),(7.44,.21),(7.56,.255),(7.62,.26)],_m('BAB8A8','opal'),22)
    _lathe(0,y,[(7.57,.52),(7.597,.526),(7.615,.499),(7.71,.315),(7.76,.309),(7.805,.205),(7.82,.154),(7.873,.155),(7.9,.22),(7.95,.215),(7.98,.043),(8.139,.04),(8.19,.003)], [edge,iron,edge,iron,iron,edge,iron,iron,iron,edge,iron,iron],20)
    cyl(0,y,7.57,.493,.013,_m('C6BDA6','paint'),22)
    cyl(0,y,7.56,.273,.02,edge,22)
    for a in [pi/4,3*pi/4,-pi/4,-3*pi/4]:
        beam((.043*cos(a),y+.043*sin(a),7.301),(.242*cos(a),y+.242*sin(a),7.528),.0044,edge,4)
    # Small yellow and black serial sticker.
    box(.0,-.077,2.1,.074,.012,.097,traffic)
    box(0,-.084,2.1,.045,.005,.019,iron)
    if i%4==1:
        # Temporary busking notice taped to the pole.
        box(0,-.081,1.87,.156,.012,.228,_m('3D4876','paint'))
        for j in range(5):box(0,-.089,1.943-.019*j,.098-.016*(j%3),.003,.009,cream)
        box(0,-.089,1.806,.136,.003,.026,_m('C03B62','paint'))

def _council_pendant(landmark=True):
    """Single enamel repeater and open scroll bracket at the corner garden."""
    with frame(0,0,0,roll=.0118 if landmark else 0.):
        _lathe(0,0,[(-.141,.164),(.078,.164),(.097,.139),(.241,.134),(.274,.126),
            (1.511,.104),(1.567,.137),(1.618,.133),(1.693,.091),(2.667,.088),
            (2.673,.113),(2.729,.114),(2.756,.079),(5.783,.072),(5.828,.084),
            (5.882,.083),(5.922,.066),(8.856,.059),(8.889,.073),(8.929,.069),
            (8.943,.056),(9.851,.063),(9.864,.091),(9.921,.088),(9.941,.061),
            (10.049,.056),(10.067,.083),(10.111,.077),(10.129,.055),(10.275,.053),
            (10.31,.084),(10.388,.087),(10.434,.043),(10.648,.012)],iron,18)
        for h,r in [(.014,.181),(.168,.148),(.301,.144),(1.573,.146),(1.644,.14),
                   (1.884,.104),(2.739,.121),(3.285,.094),(3.409,.096),(5.844,.101),
                   (9.334,.075),(9.856,.094),(9.903,.094),(10.093,.091),(10.32,.102)]:
            cyl(0,0,h,r,.029,edge,16)
        for i in range(12):
            a=i*pi/6
            beam((.121*cos(a),.121*sin(a),.285),(.102*cos(a),.102*sin(a),1.514),.009,edge)
        _chain([(0,0,9.878),(0,-1.706,9.878)],.025,iron,12)
        _chain([(0,0,9.195),(0,-.815,9.873)],.019,iron,8)
        for y,z,rad in [(-.161,9.54,.118),(-.672,9.741,.122),(-1.222,9.759,.082),(-.126,9.217,.067)]:
            _arc(0,y,z,rad,-.36*pi,1.57*pi,iron,.012,16,1)
        for h in [9.814,9.928]:box(0,-.768,h,.038,.26,.019,edge)
        y=-1.549
        _lathe(0,y,[(8.921,.024),(8.963,.117),(9.037,.164),(9.179,.217),
                    (9.299,.223)],_m('C6BFA7','opal'),24)
        _lathe(0,y,[(9.233,.427),(9.259,.459),(9.278,.445),(9.311,.387),(9.394,.287),
                    (9.512,.244),(9.528,.164),(9.637,.169),(9.662,.218),(9.683,.206),
                    (9.729,.049),(9.943,.041),(9.998,.074),(10.094,.012)],
               [edge,iron,iron,edge,iron,iron,edge,iron,edge,iron,iron,iron,edge],24)
        cyl(0,y,9.23,.391,.018,_m('AAA38F','paint'),24)
        cyl(0,y,9.222,.231,.018,edge,24)
        for i in range(5):
            a=i*tau/5
            _chain([(.037*cos(a),y+.037*sin(a),8.923),(.173*cos(a),y+.173*sin(a),9.028),
                    (.216*cos(a),y+.216*sin(a),9.218)],.006,edge,6)
        for h in [5.937,6.144]:
            beam((0,0,h),(0,-.219,h),.022,edge)
        cyl(0,-.225,6.049,.103,.31,fix,12)
        cyl(0,-.225,6.228,.111,.062,_m('717478','paint'),12)
        if not landmark:return
        with frame(0,0,2.167,-pi/2+.157):
            for d,r,m in [(.096,.159,edge),(.114,.145,signred),(.125,.122,cream)]:
                beam((0,-d,0),(0,-d-.018,0),r,m,36)
            label('20',0,-.147,-.004,.161,black,max_width=.208,font='Narrow')
            control('College lamp roundel',0,-.147,0)
        control('College lamp crown',0,0,10.648)
        control('College lamp shade',0,y,9.253)

def festoon(a,b,index):
    _init()
    setgroup('Street | Park Street','Festoon line %02d'%index)
    L=sqrt(sum((x-y)**2 for x,y in zip(a,b)))
    n=max(5,round(L/.55));sag=min(L*.047,1.23)
    def loc(t):return tuple(a[i]+(b[i]-a[i])*t-(4*t*(1-t)*sag if i==2 else 0) for i in range(3))
    _chain([loc(j/14.) for j in range(15)],.009,iron,5)
    for j in range(1,n):
        x,y,z=loc(j/n)
        cyl(x,y,z-.042,.016,.086,rubber,7)
        sphere(x,y,z-.102,.024,.024,.034,lamp if j%9 else glass,7,4)

def _bollard(i):
    _lathe(0,0,[(-.12,.098),(.041,.097),(.06,.083),(.73,.066),(.754,.077),(.78,.075),(.797,.063),(.844,.063),(.87,.081),(.902,.076),(.929,.044),(.935,.009)],iron,12)
    cyl(0,0,.81,.067,.026,brass if i%4 else cream)
    cyl(0,0,.072,.091,.015,edge)

def _button(z=1.13):
    _plate(0,-.129,z,.173,.137,.337,.027,traffic)
    _plate(0,-.201,z,.144,.014,.305,.021,black)
    box(0,-.21,z+.083,.123,.006,.075,off)
    label('WAIT',0,-.215,z+.084,.041,led,0,.107)
    for t in [-.015,-.036]:box(0,-.21,z+t,.101,.005,.008,cream)
    for y,r,m in [(-.214,.04,zinc),(-.221,.029,edge),(-.23,.021,traffic)]:
        beam((0,y-.004,z-.09),(0,y+.004,z-.09),r,m,14)

def _signal(i,short=False):
    _lathe(0,0,[(-.09,.086),(.016,.086),(.035,.062),(2.34 if short else 4.32,.055)],iron)
    cyl(0,0,2.35 if short else 4.33,.064,.06,edge)
    active=0 if i%2 else 2
    if not short:
        # Modern Mellor-like signal black box, hood and white surround
        _plate(-.257,-.015,3.4,.539,.109,1.279,.091,black)
        _plate(-.257,-.079,3.4,.518,.024,1.249,.082,cream)
        _plate(-.257,-.096,3.4,.449,.016,1.177,.071,black)
        for z in [2.693,4.108]:
            box(-.134,.0,z,.342,.094,.077,iron)
            cyl(0,0,z,.074,.125,edge,10)
            box(-.263,0,z-.066*(1 if z>3 else -1),.058,.084,.097,iron)
        for j in range(3):
            z=3.4+(1-j)*.346
            x=-.257
            beam((x,-.109,z),(x,-.145,z),.138,edge,16)
            beam((x,-.145,z),(x,-.159,z),.111,[red,yellow,green][j] if j==active else off,20)
            arc=[pi*(-.15+i*.1) for i in range(14)]
            vv=[(x+.131*cos(a),-.129-f*(.19+.07*sin(a)),z+.131*sin(a))for f in [0,1] for a in arc]
            n=len(arc);mesh(vv,[(j,j+1,j+1+n,j+n) for j in range(n-1)],black)
        if i%3==0:
            box(0,0,4.415,.138,.111,.112,edge)
            with frame(0,0,4.498,roll=.2):box(0,-.053,0,.165,.217,.134,iron);box(0,-.167,0,.1,.016,.066,glass)
    with frame(0,0,0,0 if short else pi/2*(1 if i%2 else -1)):
        _button()
        _plate(0,-.119,1.57,.206,.126,.296,.032,traffic)
        _plate(0,-.189,1.57,.184,.034,.27,.028,black)
        for j in range(2):
            m=off if j!=i%2 else [red,green][j]
            z=1.65-j*.132
            sphere(0,-.208,z+.031,.011,.004,.011,m,7,4)
            box(0,-.208,z,.019,.006,.036,m)
            for s in [-1,1]:
                beam((0,-.208,z-.01),((.011+j*.025)*s,-.208,z-.055),.008,m,5)
                beam((0,-.208,z+.014),((.022+j*.012)*s,-.208,z-.013),.006,m,5)
    for z in [.32,2.06]:
        cyl(0,0,z,.069,.058,edge,10)
    box(0,-.068,1.79,.07,.008,.113,traffic)


def _timetable(w=.6,h=.92):
    box(0,0,0,w+.063,.055,h+.06,edge)
    box(0,-.033,0,w,.022,h,cream)
    box(0,-.046,h*.41,w,.006,.18*h,roadblue)
    label("BUS TIMES",0,-.051,h*.41,h*.086,cream,0,w*.82)
    for j in range(3):
        x=(-1+j)*w*.302
        for k in range(23):
            box(x,-.047,(.26-k*.031)*h,w*(.204 if k%4 else .25),.005,h*(.009 if k%6 else .018),bare if k%6 else roadblue)
        box(x,-.047,h*.30,.22*w,.005,.021*h,roadblue if j!=1 else signred)

def _shelter(code):
    # Perforated cantilevered canopy and warm amber stop display
    for x in [-2.055,-.692,.692,2.055]:
        box(x,.64,1.095,.08,.112,2.54,edge)
        box(x,.64,.05,.16,.172,.1,iron)
        box(x,.64,.29,.112,.138,.41,bare)
        _arc(x,-.02,1.846,.821,.175*pi,.825*pi,bare,.056,14,1)
        box(x,0,2.362,.089,1.518,.078,edge)
    for x in [-1.368,0,1.368]:
        box(x,.64,1.199,1.30,.014,2.04,clear)
        for z in [.181,2.22]:box(x,.64,z,1.36,.056,.056,bare)
        for j in range(14):
            for z in [1.02,1.55]:
                h=x-.61+.094*j
                beam((h,.622,z),(h,.633,z),.018,cream,8)
    for y in [-.724,.725]:
        box(0,y,2.423,4.366,.096,.151,dark)
        box(0,y,2.46,4.38,.103,.024,zinc)
        box(0,y,2.354,4.342,.114,.028,edge)
    for j in range(14):
        t=(-.5+(j+.5)/14)*1.42
        with frame(0,t,1.846+sqrt(.821**2-t**2),roll=-asin(t/.821)):
            box(0,0,0,4.33,.11/cos(asin(t/.821)),.042,edge)
    for x in [-1.37,0,1.37]:
        box(x,.018,2.32,1.19,.086,.019,cream)
        box(x,.018,2.305,1.136,.06,.011,lamp)
    # Distinctly bowed arched strip end trims
    for x in [-2.178,2.178]:
        _arc(x,0,1.846,.823,.157*pi,.843*pi,edge,.038,20,1)
    box(.0,-.78,2.421,1.77,.039,.138,roadblue)
    label('College Green   '+code,0,-.802,2.42,.126,cream,0,1.57)
    for x in [-1.63,-.45,.67,1.61]:
        box(x,.554,.501,.043,.103,.423,edge)
        box(x,.386,.421,.057,.397,.042,edge)
        beam((x,.57,.222),(x,.24,.425),.021,edge)
    for j in range(6):
        box(0,.22+j*.055,.469,3.485,.051,.045,_m('8F9794','metal'))
    for x in [-1.75,1.75]:
        box(x,.359,.467,.04,.33,.058,signred)
    with frame(.976,.584,1.428):
        _timetable(.79,1.091)
    with frame(-.297,.584,1.45):
        box(0,0,0,.848,.049,1.07,edge);box(0,-.032,0,.785,.035,1.012,cream)
        box(0,-.055,.414,.78,.017,.171,_m('328F83','paint'))
        label('travelwest',0,-.071,.417,.099,cream)
        rr=Random(328)
        for j in range(-1,2):
            p=[(-.32+k*.085,-.063-.003*j,-.031-.17*j+.051*rr.uniform(-1,1)+sin(k*.85+.2*j)*.063) for k in range(8)]
            _chain(p,.014,[roadblue,_m('388776'),signred][j],5)
            for x,y,z in p:sphere(x,y-.009,z,.019,.007,.019,cream,7,4)
    # Backlit poster, hand-composed geometric Clifton suspension bridge graphic
    bx=2.046
    box(bx,.0,1.179,.176,1.391,2.289,iron)
    for side in [-1,1]:
        with frame(bx+side*.099,-.005,1.232,pi/2*side):
            box(0,0,0,1.221,.028,1.953,black)
            box(0,-.02,.021,1.116,.019,1.757,_m('216867','paint'))
            box(0,-.034,-.703,1.107,.012,.313,_m('E3C392','paint'))
            beam((.187,-.05,.031),(.187,-.041,.031),.283,_m('E5A663','paint'),32)
            label('BRISTOL',0,-.051,.599,.211,cream,0,.976)
            label('A CITY TO EXPLORE',0,-.051,.389,.076,cream,0,.957)
            label('Visit Bristol',0,-.051,-.695,.112,dark,0,.91)
            for x in [-.369,.369]:
                box(x,-.057,-.246,.085,.012,.562,black)
                box(x,-.057,.034,.097,.012,.022,black)
            for j in range(13):
                x=j*.061-.366;z=-.215+1.79*x*x
                box(x,-.062,(z-.279)*.5,.006,.006,z+.279,black)
            _chain([(x,-.069,1.79*x*x-.215)for x in [j*.061-.366 for j in range(13)]],.01,black,5)
            box(0,-.068,-.279,1.11,.021,.036,black)
            box(0,-.07,-.493,1.11,.012,.139,black)
    box(-1.769,0,2.078,.137,1.27,.327,iron)
    for x in (-.44,.44):cyl(-1.769,x,2.302,.023,.119,edge)
    for s in [-1,1]:
        with frame(-1.769+s*.071,0,2.071,s*pi/2):
            box(0,0,0,1.199,.011,.272,black)
            for j,t in enumerate(['8    Temple Meads        2 min','1    Broomhill              8 min','        Bristol               08:17'] if code=='P2' else ['8    Clifton Village          3 min','72   Frenchay Campus    13 min','        Bristol                08:17']):
                label(t,0,-.009,.081-.082*j,.062,led,0,1.15)

def _busstop(code):
    cyl(0,0,1.585,.046,3.505,edge)
    cyl(0,0,.339,.072,.747,iron)
    for z in [.723,1.116,1.953,2.638,3.169,3.318]:cyl(0,0,z,.056,.031,bare)
    with frame(0,-.055,1.497):_timetable(.405,.712)
    with frame(0,0,2.923,pi/2):
        _plate(-.274,0,0,.582,.085,.725,.043,edge)
        for s in [1,-1]:
            with frame(-.274,-s*.047,0,0 if s==1 else pi):
                box(0,0,0,.548,.012,.687,cream)
                box(0,-.011,.205,.54,.011,.262,roadblue)
                box(-.129,-.018,.205,.199,.008,.172,cream)
                box(-.129,-.025,.224,.169,.006,.079,roadblue)
                for x in [-.182,-.073]:
                    sphere(x,-.021,.108,.019,.01,.016,cream,7,4)
                    sphere(x,-.026,.154,.013,.007,.013,roadblue,7,4)
                label(code,.113,-.022,.207,.15,cream,0,.214)
                label('Bus stop',0,-.017,.005,.078,black,0,.48)
                label('College Green' if code.startswith('P') else 'Park Street Top',0,-.017,-.085,.056,black,0,.474)
                box(0,-.014,-.166,.53,.012,.065,roadblue)
                label('BRISTOL',0,-.026,-.167,.047,cream,0,.441)
                label('1  2  3  4  8  72',0,-.017,-.267,.056,black,0,.47)

def _parking(i):
    cyl(0,0,1.489,.034,3.107,bare,10)
    cyl(0,0,.112,.057,.24,edge,10)
    for z in [2.311,2.818]:
        box(0,-.022,z,.392,.043,.023,edge)
        cyl(0,0,z,.044,.034,bare)
    _plate(0,-.061,2.531,.466,.036,.628,.031,bare)
    _plate(0,-.085,2.531,.45,.024,.61,.023,black)
    _plate(0,-.101,2.531,.428,.013,.592,.017,cream)
    box(-.12,-.114,2.735,.154,.01,.154,roadblue)
    label('P',-.121,-.12,2.733,.146,cream)
    label('Mon - Sat',.077,-.114,2.777,.048,black,0,.233)
    label('8 am - 6 pm',.077,-.114,2.714,.046,black,0,.234)
    label('Pay at machine',0,-.114,2.579,.056,black,0,.392)
    label('Display ticket',0,-.114,2.498,.055,black,0,.397)
    box(0,-.114,2.437,.412,.009,.008,black)
    label('Max stay 2 hours',0,-.119,2.381,.047,black,0,.395)
    label('No return within 1 hour',0,-.119,2.302,.034,black,0,.397)

def _phone():
    # Post-1985 aluminium kiosk, not the red K6
    box(0,0,.044,.953,.991,.09,dark)
    for s in [-1,1]:
        for t in [-1,1]:
            box(s*.443,t*.447,1.158,.084,.072,2.252,bare)
            box(s*.45,t*.461,.226,.08,.076,.281,fix)
        box(s*.443,0,1.208,.018,.84,1.757,clear)
        for y in [-.435,.435]:box(s*.443,y,1.22,.056,.043,1.92,edge)
        for z in [.203,.938,2.13]:box(s*.444,0,z,.087,.851,.091,bare)
    box(0,.461,1.161,.866,.038,2.207,edge)
    box(0,.409,1.223,.748,.061,1.6,bare)
    box(0,0,2.312,.992,.99,.164,bare);box(0,0,2.449,.903,.95,.107,fix)
    box(0,-.498,2.311,.924,.023,.151,_m('3A775F','paint'))
    label('Phonecard',0,-.516,2.313,.119,cream)
    box(0,.28,1.36,.548,.194,.633,bare)
    box(0,.161,1.541,.424,.052,.094,black)
    for j in range(4):
        for k in range(3):box(.067+k*.041,.153,1.379-j*.045,.031,.049,.032,dark)
    box(-.139,.113,1.362,.071,.108,.259,rubber)
    for z in (1.229,1.489):sphere(-.139,.105,z,.056,.072,.061,rubber)
    _chain([(-.125,.115,1.214),(-.154,.132,.869),(-.103,.152,.815),(.051,.187,.838),(.084,.166,1.106)],.011,iron)
    box(0,-.44,1.139,.816,.024,1.963,clear)
    for z in [.164,.889,2.121]:box(0,-.461,z,.856,.06,.08,bare)
    for x in [-.377,.377]:box(x,-.466,1.129,.074,.041,2.057,bare)
    box(.311,-.523,1.114,.051,.041,.386,edge)


def _bin(i):
    if i%4:
        _lathe(0,0,[(-.103,.278),(.065,.28),(.085,.264),(.67,.264),(.704,.28),(.75,.28),(.761,.259),(.943,.258),(.968,.296),(1.039,.298),(1.059,.256),(1.09,.232),(1.101,.09)],iron,20)
        for z in [.134,.727,.955,1.046]:
            cyl(0,0,z,.283 if z>.7 else .266,.013,brass,20)
        for j in range(4):
            with frame(0,0,0,j*pi*.5):
                _plate(0,-.24,.861,.309,.07,.144,.038,edge)
                _plate(0,-.278,.857,.285,.015,.12,.029,black)
                if j%2==0:
                    box(0,-.261,.571,.255,.031,.109,iron)
                    label('LITTER',0,-.28,.57,.065,brass,0,.22)
                for x in [-.148,-.098,-.049,0,.049,.098,.148]:
                    y=-sqrt(.263**2-x*x)
                    cyl(x,y,.327,.009,.365,edge,6)
        cyl(0,0,1.101,.091,.01,bare,16)
        cyl(0,0,1.11,.072,.011,black,16)
    else:
        box(0,0,.479,.647,.566,1.011,iron)
        box(0,0,1.051,.672,.584,.136,dark)
        for s in [-1,1]:
            with frame(0,0,0,0 if s>0 else pi):
                box(0,-.292,.844,.499,.031,.185,black)
                box(0,-.318,.744,.52,.088,.031,edge)
                box(0,-.29,.611,.362,.019,.071,_m('5B9D68'))
                label("RECYCLING",0,-.304,.612,.045,cream,0,.302)
        for s in [-1,1]:
            for t in [-1,1]:box(s*.311,t*.268,.526,.046,.046,1.098,edge)
def _bench():
    # Long dark slatted bench, twin black cast frames
    for x in [-.695,.695]:
        for y in [-.135,.17]:cyl(x,y,.168,.033,.508,iron);cyl(x,y,.017,.063,.046,edge)
        _chain([(x,-.237,.506),(x,-.212,.424),(x,.15,.374),(x,.23,.408),(x,.298,.816)],.035,iron)
        _chain([(x,-.173,.428),(x,-.173,.569),(x,-.142,.624),(x,.168,.624),(x,.248,.574)],.019,edge)
        box(x,.0,.405,.046,.412,.078,iron)
    for j in range(10):
        y=-.221+j*.046
        box(0,y,.451+.745*(y+.024)**2,1.874,.037,.031,edge)
    for j in range(8):
        box(0,.218+j*.008,.507+j*.044,1.879,.032,.033,iron)
def _ring(x,y,z,r,wire,m,n=26,k=7):
    vs=[];fs=[]
    for i in range(n):
        a=tau*i/n
        for j in range(k):
            b=tau*j/k
            q=r+wire*cos(b);vs.append((x+q*cos(a),y+wire*sin(b),z+q*sin(a)))
            p=i*k+j;pn=i*k+(j+1)%k
            fs.append((p,pn,(pn+k)%(k*n),(p+k)%(k*n)))
    mesh(vs,fs,m)
def _bike(i,stand=True):
    # Sheffield stand plus steel commuter bike. Down tube, mudguards and stays in 3D.
    if stand:
        for x in [-.39,.39]:
            cyl(x,.13,.281,.024,.82,bare,10)
            cyl(x,.13,.02,.069,.021,edge,10)
        _arc(-.299,.13,.69,.091,pi*.5,pi,bare,.024,6)
        _arc(.299,.13,.69,.091,0,pi*.5,bare,.024,6)
        beam((-.299,.13,.781),(.299,.13,.781),.024,bare)
    paint=_m(['935143','30466A','56888C','43735E','BE8A43','262E36','AFA795'][i%7],'carpaint')
    for x in [-.521,.521]:
        _ring(x,0,.339,.326,.021,rubber,32,8)
        _ring(x,0,.339,.302,.012,bare,30,5)
        beam((x,-.058,.339),(x,.058,.339),.029,edge,10)
        for j in range(20):
            a=j*pi/10
            beam((x,-.04 if j%2 else .04,.339),(x+.301*cos(a),0,.339+.301*sin(a)),.0021,bare,4)
        if i%2==1:
            _arc(x,0,.339,.361,0 if x<0 else pi*.367,.866*pi if x<0 else pi,edge,.017,14)
        beam((x+.173,-.022,.469),(x+.173,.022,.469),.023,orange,8)
    for sy in [-1,1]:
        _chain([(-.157,0,.757),(-.521,sy*.045,.339),(-.078,sy*.017,.294)],.011,paint)
        _chain([(.521,sy*.039,.339),(.42,sy*.041,.568),(.401,0,.645)],.018,paint)
    _chain([(-.154,0,.78),(-.078,0,.292),(.4,0,.645),(.365,0,.828),(-.148,0,.768 if i%2 else .474)],.022,paint,8)
    _chain([(-.154,0,.78),(-.191,0,.942)],.015,bare)
    sphere(-.2,0,.951,.127,.069,.037,rubber,10,4)
    _chain([(.382,0,.781),(.343,0,.974),(.453,0,1.012)],.015,bare)
    for sy in [-1,1]:
        _chain([(.45,0,1.011),(.436,sy*.152,1.041),(.40,sy*.287,1.028)],.012,bare)
        beam((.436,sy*.151,1.041),(.4,sy*.289,1.028),.018,rubber)
        _chain([(.446,sy*.151,1.025),(.548,sy*.074,.845),(.411,0,.69)],.004,black)
        _chain([(-.078,0,.294),(-.078,.073*sy,.294),(-.078+.117*sy,.073*sy,.294+.075*sy)],.015,bare)
        box(-.078+.117*sy,.103*sy,.294+.075*sy,.08,.095,.026,rubber)
    beam((-.078,-.064,.294),(-.078,-.045,.294),.094,edge,16)
    _ring(-.078,-.069,.294,.096,.009,iron,20,5)
    _chain([(-.078,-.068,.386),(-.52,-.064,.386),(-.571,-.064,.345),(-.524,-.064,.296),(-.078,-.068,.201)],.006,iron)
    if stand:
        # D-lock through the triangular frame and Sheffield stand.
        _chain([(-.09,-.06,.735),(-.108,-.051,.608),(-.097,.161,.604),(-.086,.177,.829),(-.086,.103,.868),(-.09,-.06,.735)],.014,rubber,7)
        beam((-.09,-.06,.731),(-.086,.101,.87),.021,edge,8)
    box(-.224,0,.881,.027,.047,.039,signred)

def _chest():
    box(0,0,.599,1.443,.461,1.272,_m('415149','paint'))
    box(0,0,.037,1.481,.485,.125,_m('626164','concrete'))
    box(0,0,1.245,1.467,.491,.062,_m('3D524A','metal'))
    for s in [-1,1]:
        x=s*.35
        box(x,-.237,.643,.677,.023,1.088,_m('47584F','metal'))
        for z in [.211,.939]:
            for j in range(6):
                box(x,-.257,z+.027*j,.414,.019,.012,edge)
        for z in [.299,.948]:box(s*.682,-.255,z,.035,.025,.112,edge)
        box(s*.05,-.261,.698,.025,.03,.095,iron)
    box(.46,-.257,.765,.146,.016,.112,traffic)
    label('415 V',.46,-.274,.765,.049,black)
    for j in range(4):
        box(-.426+.022*j,-.264,.853-.063*j,.057+j*.014,.009,.032,[cream,signred,dark,brass][j])

def _cone():
    box(0,0,.042,.464,.464,.081,rubber)
    _lathe(0,0,[(.072,.184),(.135,.162),(.323,.109),(.527,.057),(.648,.034),(.678,.041)], [orange,orange,cream,orange,orange],16)
    cyl(0,0,.679,.029,.005,black)

def _board(i):
    # Projecting A-boards face along the footway.
    a=_m(['A76B38','65493A','323430','98653A'][i%4],'paint')
    with frame(0,0,0,pi/2+.11):
        for s in [-1,1]:
            with frame(0,s*.147,.515,pi if s>0 else 0,roll=-.263):
                box(0,0,.083,.547,.041,.739,_m('1E2D2C','matte'))
                for x in [-.282,.282]:
                    box(x,0,-.005,.042,.053,1.045,a)
                    for z in [-.302,.46]:sphere(x,-.029,z,.009,.005,.009,brass,7,4)
                for z in [-.308,.47]:box(0,0,z,.541,.046,.042,a)
                label(['COFFEE','LUNCH','RECORDS','BRUNCH'][i%4],0,-.026,.325,.1,chalk,0,.434)
                label(['& CAKE','TO GO','ON VINYL','DAILY'][i%4],0,-.026,.191,.073,gold,0,.391)
                box(0,-.025,.089,.387,.009,.007,chalk)
                for j in range(4):
                    box(.016*(-1)**j,-.027,.031-j*.041,.263-.029*(j%3),.008,.009,chalk)
                label('OPEN',0,-.029,-.209,.065,chalk)
        for x in [-.245,.245]:beam((x,-.21,.328),(x,.21,.328),.008,bare)


# ----- People -----------------------------------------------------------
# Cross-sections describe the silhouette. Samples at the elbows, crotch, knees,
# cuff and ankles preserve the posture through the rainwear.
def _loft(rows,m,n=12,ripple=0,twist=0):
    vs=[];fs=[];ms=[]
    for j,(x,y,z,w,d) in enumerate(rows):
        for i in range(n):
            a=i*tau/n
            q=1+ripple*(.6*sin(5*a-j*.31+twist)+.25*cos(a*3+j*.91)+.35*sin(a*8-j*1.16))
            vs.append((x+cos(a)*w*q,y+sin(a)*d*q,z+(sin(a*3+j*.45+twist)*.008 if ripple else 0)))
            if j:
                l=(j-1)*n+i;r=(j-1)*n+(i+1)%n
                fs.append((l,r,r+n,l+n));ms.append(m[j-1] if isinstance(m,list) else m)
    fs.extend([tuple(reversed(range(n))),tuple(range(len(vs)-n,len(vs)))])
    ms.extend((ms[0],ms[-1]))
    mesh(vs,fs,ms)

@lru_cache(None)
def _shade(key,gain):
    # Cross-fibre shading and deeper, occluded areas. Keep the same BRDF.
    kind,hexcol=key.split(' | ')[-2:]
    return _m(''.join('%02X'%min(255,int(int(hexcol[j:j+2],16)*gain)) for j in [0,2,4]),kind)

def _linepart(a,b,radii,m,n=10,widen=.94):
    # Tailored sleeves with a cuff. Last two sections have a crease.
    A=Vector(a);v=Vector(b)-A;axis=v.normalized()
    u=axis.orthogonal().normalized();w=axis.cross(u)
    vs=[];fs=[];ms=[]
    wrinkles=len(radii)>5
    phase=sin(7*A.x+11*A.z+9*A.y+v.z*5)*tau
    if wrinkles:
        samples=[];tones=[]
        for j,(t,s) in enumerate(radii):
            if j:
                col=m[j-1] if isinstance(m,list) else m
                t0,s0=radii[j-1]
                if t-t0>.114:
                    samples.extend([(.70*t0+.30*t, (.7*s0+.3*s)*1.047),(.42*t0+.58*t,(.42*s0+.58*s)*.971)])
                    tones.extend([col,_shade(col,.87)])
                tones.append(col)
            samples.append((t,s))
        radii=samples;m=tones
    for j,(t,s) in enumerate(radii):
        for i in range(n):
            theta=tau*i/n
            q=s*(1+.04*sin(4*theta+.54*j)+.028*cos(3*theta-j))
            dep=0
            if wrinkles:
                dep=.008*sin(2*theta+.53*j+phase)+.004*sin(theta+phase+.22*j)
                q+=.0036*sin(2*theta+1.739*j+phase)+.0014*sin(5*theta-.21*j)
            vs.append(tuple(A+v*t+axis*dep+q*(u*cos(theta)+w*sin(theta)*widen)))
            if j:
                l=(j-1)*n+i;r=(j-1)*n+(i+1)%n
                fs.append((l,r,r+n,l+n));ms.append(m[j-1] if isinstance(m,list) else m)
    fs.extend([tuple(reversed(range(n))),tuple(range(len(vs)-n,len(vs)))])
    ms.extend((ms[0],ms[-1]))
    mesh(vs,fs,ms)

def _umbrella(x,y,z,i,colour,r,rr):
    # Steel ferrule, crook handle, individual gores, ribs and tensioners.
    stem=_m('51473E','metal'); hem=_m('282E33','fabric')
    with frame(x,y,z,rr.uniform(-.08,.08),-.096,-.035):
        cyl(0,0,.416,.008,1.041,stem,7)
        cyl(0,0,-.034,.014,.177,iron,8)
        _arc(-.032,0,-.113,.032,pi,2*pi,iron,.014,7)
        cyl(0,0,.501,.018,.045,edge,7)
        vs=[];fs=[];ms=[]
        lanes=8;K=4
        n=K*lanes
        for j,t in enumerate((.014,.267,.55,.779,.931,1)):
            for k in range(n):
                a=tau*k/n
                f=(k%K)/K
                seam=1-abs(2*f-1)**2
                radius=r*t*(1-.048*seam*t)
                h=.87-r*.531*t**1.67+r*.048*seam*(t**2)
                vs.append((radius*cos(a),radius*sin(a),h))
                if j:
                    a1=(j-1)*n+k;a2=(j-1)*n+(k+1)%n
                    fs.append((a1,a1+n,a2+n,a2))
                    ms.append(hem if i%6==0 and (k//K)%2 else colour)
        mesh(vs,fs,ms)
        cyl(0,0,.89,.013,.082,rubber)
        cyl(0,0,.874,.033,.011,hem)
        for k in range(0,n,K):
            _chain([(0,0,.499),vs[2*n+k],vs[3*n+k],vs[4*n+k],vs[5*n+k]],.0038,edge,4)
            _chain([(0,0,.869),vs[1*n+k],vs[2*n+k]],.0035,edge,4)
            xx,yy,zz=vs[5*n+k];sphere(xx,yy,zz,.009,.009,.009,black,5,3)
        _chain(vs[5*n:]+[vs[5*n]],.005,hem,4)

def _head(i,rr,s,tone,hair,trim,cap,female,umbrella):
    rng=Random(7391+i*297)
    def f(prof,m,n=14):
        _loft([(s*x,s*y,s*z,s*w,s*d)for x,y,z,w,d in prof],m,n)
    def ell(x,y,z,a,b,c,m,n=9,rg=5):sphere(x*s,y*s,z*s,s*a,s*b,s*c,m,n,rg)
    # Facial shell: narrow mandible, cheekbones and a reduced radius through
    # the eye sockets. A contrast step below the brow helps in long shots.
    beard=not female and i%5 in (1,3)
    shadow=_shade(tone,.87);socket=_shade(tone,.68)
    mouth=_m('723E38') if female else _m('62392F')
    brow=_shade(hair,.85);lash=_m('2C211D')
    chin=rng.uniform(.82,.98) if female else rng.uniform(.98,1.07)
    face_profile=[
        (.043,-.113,.029,.029*chin),(.043,-.107,.037,.037*chin),
        (.028,-.095,.055,.052*chin),(.023,-.084,.056,.059*chin),
        (.018,-.074,.065,.063*chin),(.015,-.063,.067,.065*chin),
        (.009,-.045,.073,.068),(.002,-.033,.079,.071),(-.003,-.022,.084,.074),
        (-.005,-.012,.082,.076),(-.006,.002,.082,.075),(-.004,.013,.092,.077),
        (-.005,.024,.091,.077),(-.008,.042,.09,.077),(-.012,.067,.083,.073),
        (-.015,.092,.071,.062),(-.022,.112,.052,.043),(-.027,.123,.022,.025)]
    vs=[];fs=[];ms=[];n=22
    for j,(x,z,a,b) in enumerate(face_profile):
        for k in range(n):
            theta=tau*k/n
            X=cos(theta);Y=sin(theta)
            fx=x+a*X
            if X>0:
                fx+=.005*X*sin(theta*2)**2
                if j in (7,8):fx+=.002*max(0.,1-abs(abs(Y)-.42))
            vs.append((fx*s,b*Y*s,z*s))
            if j:
                p=(j-1)*n+k;q=(j-1)*n+(k+1)%n
                fs.append((p,q,q+n,p+n))
                idx=min(k,n-k-1)
                colour=tone
                if j<3:colour=shadow
                if j in (10,11) and idx<=2:colour=socket if idx>0 else shadow
                if j==9 and idx==1:colour=shadow
                if j==5 and idx==0:colour=_shade(tone,.87)
                if beard and (j<4 or (idx>0 and j<=5+idx and idx<5)):colour=hair
                ms.append(colour)
    fs.extend([tuple(range(n-1,-1,-1)),tuple(range(len(vs)-n,len(vs)))]);ms.extend([shadow,tone])
    mesh(vs,fs,ms)
    # Bridge, alae and nostrils
    f([(.086,0,-.048,.008,.009),(.09,0,-.042,.014,.016),(.094,0,-.035,.016,.014),(.087,0,-.024,.014,.01),(.082,0,-.006,.011,.009),(.081,0,.014,.008,.012)],[shadow,shadow,tone,tone,tone],9)
    for k in [-1,1]:
        ell(-.003,.075*k,-.024,.015,.011,.029,tone)
        ell(.002,.085*k,-.023,.008,.003,.018,shadow,7,4)
        ell(.091,.011*k,-.041,.009,.008,.007,tone,7,4)
        ell(.096,.009*k,-.044,.006,.004,.003,lash,6,4)
        with frame(.075*s,.029*k*s,-.003*s,.362*k):
            ell(0,0,0,.007,.018,.008,socket)
            ell(.005,0,0,.003,.013,.005,_m('ADA18E'),7,4)
            ell(.009,.001,0,.003,.005,.005,lash,6,4)
            ell(.008,0,.004,.002,.015,.0021,lash,7,4)
        _chain([(.087*s,.012*k*s,.013*s),(.082*s,.033*k*s,.016*s),(.067*s,.055*k*s,.012*s)],.0031*s,brow,6)
        beam((.084*s,0,-.066*s),(.078*s,.022*k*s,-.067*s),.004*s,mouth,7,.0017*s)
        beam((.084*s,0,-.071*s),(.077*s,.019*k*s,-.068*s),.003*s,_shade(tone,.79),6,.002*s)
    if beard:
        f([(.036,0,-.125,.033,.032),(.026,0,-.115,.055,.045),(.024,0,-.096,.064,.054),(.026,0,-.083,.054,.058)],hair,13)
        for k in [-1,1]:
            beam((.085*s,.004*k*s,-.055*s),(.079*s,.025*k*s,-.065*s),.006*s,hair,7,.007*s)
    ell(-.055,0,.012,.063,.079,.109,hair,12,7)
    f([(-.028,0,.03,.103,.081),(-.023,0,.064,.106,.082),(-.022,0,.099,.089,.077),(-.027,0,.121,.071,.06),(-.032,.004,.132,.038,.034)],hair)
    if i%6 or umbrella:
        # Hairline crosses the back of the skull in overlapping locks.
        for j in range(-4,5):
            y=j*.015;top=rng.uniform(.047,.085);bot=rng.uniform(-.082,-.053)
            _linepart(((-.102+.002*j*j)*s,y*s,top*s),((-.078+.0012*j*j)*s,y*.86*s,bot*s),[(0,.011*s),(.38,.022*s),(.77,.017*s),(1,.008*s)],hair if j%3 else _shade(hair,.85),6,.74)
    # Broken fringe, temple curls and a sloping side part.
    for k in [-1,1]:
        ell(.014,.071*k,.033,.04,.017,.053,hair,8,5)
        if not female:
            ell(.021,.07*k,-.001,.011,.01,.033,hair,7,4)
    if i%6 not in (0,1,4) or umbrella:
        for j in range(-3,4):
            l=rng.uniform(.026,.044)
            with frame((.059-.006*abs(j))*s,j*.017*s,(.056+.005*(j+1))*s,-.63,-.47+j*.06):
                ell(0,0,0,l,.02,.021,hair if j%3 else _shade(hair,1.12),8,5)
    if female and i%4!=1 and (i%6 or umbrella):
        f([(-.106,0,-.211,.033,.071),(-.114,0,-.179,.044,.096),(-.096,0,-.081,.057,.092),(-.076,0,.041,.047,.076)],hair,12)
        for k in [-1,1]:
            f([(-.073,k*.095,-.178,.03,.019),(-.038,k*.083,-.096,.038,.017),(.005,k*.078,.009,.045,.02),(.02,k*.064,.06,.053,.021)],hair,8)
        for j in range(-3,4):
            py=.024*j
            pz=rng.uniform(-.29,-.208)
            _linepart((-.103*s,py*s,.024*s),(-.164*s,py*1.29*s,pz*s),[(0,.019*s),(.41,.031*s),(.77,.025*s),(1,.007*s)],hair if j%3 else _shade(hair,1.16),6,.85)
    elif female and i%4==1:
        ell(-.116,0,.063,.046,.046,.046,hair)
    if i%6 in (1,4) and not umbrella:
        f([(-.012,0,.025,.115,.091),(-.018,0,.065,.115,.093),(-.025,0,.123,.091,.082),(-.038,0,.149,.062,.061),(-.047,0,.159,.024,.027)],_shade(trim,.85) if i%4 else cap)
        f([(-.015,0,.024,.119,.096),(-.016,0,.056,.119,.098),(-.019,0,.063,.112,.095)],trim)
        for j in range(19):
            a=tau*j/19
            beam((s*(-.015+.118*cos(a)),s*.095*sin(a),s*.026),(s*(-.016+.118*cos(a)),s*.096*sin(a),s*.056),.0029*s,_shade(trim,.71),4)
        if i%5==0:ell(.09,0,.023,.091,.085,.013,trim)
    if i%6==0 and not umbrella:
        # Hood, open ellipse at the brow
        f([(-.089,0,-.189,.088,.105),(-.096,0,-.084,.067,.11),(-.076,0,.076,.082,.105),(-.039,0,.134,.094,.089),(-.031,0,.159,.057,.055)],cap)
        for k in [-1,1]:
            f([(-.019,k*.097,-.167,.109,.026),(.003,k*.09,-.057,.086,.018),(.004,k*.089,.039,.094,.02),(-.015,k*.074,.091,.11,.023),(-.023,k*.057,.129,.086,.02)],cap,9)
        ell(-.011,0,.118,.141,.084,.042,cap)
    if i%5==2:
        for k in [-1,1]:
            lens=[(.094*s,.009*k*s,.006*s),(.095*s,.058*k*s,.003*s),(.078*s,.062*k*s,-.018*s),(.092*s,.014*k*s,-.025*s)]
            _chain(lens+[lens[0]],.0025*s,black,4)
            face(lens if k<0 else lens[::-1],clear)
            beam((.09*s,k*.059*s,.0),(-.013*s,k*.077*s,-.006*s),.003*s,black,5)
        beam((.094*s,-.009*s,.004*s),(.094*s,.009*s,.004*s),.002*s,black,5)

def _jacket(rows,coat,cuff,lining,n,puffer,wind,side):
    """Drape a jacket around the torso. Creases follow the leading arm, while
    below the waist the opening swings towards the leading thigh."""
    randomize=Random(2719+wind*32)
    astride=randomize.uniform(.008,.017)*side
    phase=randomize.uniform(-pi,pi)
    accent=_shade(coat,.76);shade=_shade(coat,.93);light=_shade(coat,1.05)
    verts=[];fs=[];ms=[];rings=[]
    for j,(x,y,z,w,d) in enumerate(rows):
        if j:
            previous=rows[j-1]
            count=max(2,min(5,round((z-previous[2])/.022)))
            for k in range(1,count):
                rings.append(tuple(a+(b-a)*k/count for a,b in zip(previous,rows[j])))
        rings.append((x,y,z,w,d))
    nrows=len(rings);zipline=[]
    for j,(x,y,z,w,d) in enumerate(rings):
        r=j/(nrows-1)
        aphase=phase+sin(j*.13)
        fold=sin(j*1.71+phase)
        coatband=.992 if j==0 else 1.0
        for k in range(n):
            t=tau*k/n
            a=t+.081*side*(r-.4)+.038*sin(r*6+phase)
            back=max(0,-cos(t))
            belly=max(0,cos(t))
            low=max(0,1-r*2.8)
            # Shallow, broken creases and directional drape rather than
            # uniformly repeated corrugations.
            folds=sin(3*t+j*.17+aphase)*.027+sin(7*t+j*.21+aphase*.43)*.029
            diagonal=sin(1.74*j+sin(t*2+aphase)*1.7+cos(t)*1.4)
            folds+=diagonal*.036*(.47+.53*sin(t*2+j*.52)) +low*.049*sin(6*t+phase)
            seam=(j+1)%6==0 if puffer else False
            inflate=.125*sin(pi*((j+1)%6)/6) if puffer else 0
            value=coatband+folds+inflate-(.041 if seam else 0)
            X=x+w*cos(a)*value+side*low*belly*sin(t*2)*.028
            Y=y+d*sin(a)*value+astride*low
            Z=z+.011*sin(3*t+j*.16+phase)+.006*cos(t*5-j*.22)+.007*sin(t+phase)
            if low:Z+=.029*low*side*sin(t)+.031*low*belly*max(0,1-abs(cos(t)-1)*15)
            if r>.83:Z-=.033*(1-back*.52)*abs(sin(t))
            if k==0:zipline.append((X+.004,Y,Z))
            verts.append((X,Y,Z))
            if j:
                l=(j-1)*n+k;p=(j-1)*n+(k+1)%n
                fs.append((l,p,p+n,l+n))
                color=coat
                if seam or j==1:color=accent
                elif diagonal<-.51:color=shade
                elif diagonal>.61 and (j+k)%3==1:color=light
                if k in (n//4,3*n//4):color=shade
                ms.append(color)
    fs.extend([tuple(range(n-1,-1,-1)),tuple(range(len(verts)-n,len(verts)))]);ms.extend([accent,lining])
    mesh(verts,fs,ms)
    # Back-yoke seam, a zipped waist pocket and hem piping catch skylight.
    for sign in [-1,1]:
        def v(j,k):
            k=(sign*k)%n
            return verts[j*n+k]
        start=int(nrows*.14)
        end=int(nrows*.33)
        _chain([v(start,3),v((start+end)//2,3),v(end,4)],.009,accent,5)
        x,y,z=v(end,4)
        box(x+.003,y,z-.006,.009,.011,.036,fix if wind%2 else cuff)
        if not puffer:
            yy=int(nrows*.79)
            _chain([v(yy,6),v(yy,8),v(yy-1,10),v(yy-1,12)],.006,shade,4)
    return zipline[:-2]

def _resting_foot(ax,ay,h,yaw,level):
    """Fit the sole to both gradients at a ramp. Permit small changes in
    the pose where a neighbouring position rests more evenly."""
    cs=cos(yaw);sn=sin(yaw);best=None
    phi=np.arange(10)*tau/10
    u=h*(.055+.132*np.cos(phi));v=h*.052*np.sin(phi)
    basis=np.column_stack((u,v,np.ones_like(u)))
    for dx,dy in ((0.,0.),(-.049,0.),(.049,0.),(-.073,.025),(.016,-.037)):
        x=ax+dx;y=ay+dy
        values=np.array([level(x+a*cs-b*sn,y+a*sn+b*cs) for a,b in zip(u,v)])
        a,b,z=np.linalg.lstsq(basis,values,rcond=None)[0]
        score=np.ptp(values-(a*u+b*v))+.045*hypot(dx,dy)+.035*hypot(a,b)
        pitch=-atan(a)
        roll=atan(b*cos(pitch))
        # Include the short offset between ankle and sole centre.
        dz=max(values+u*sin(pitch)-v*sin(roll)*cos(pitch))+.084*h+.019*h*cos(pitch)*cos(roll)-.001
        if best is None or score<best[0]:
            best=(score,(x,y,dz),pitch,roll)
        if score<.0027:break
    return best[1:]

def _waiting(i,top,level):
    """Place the same clothed figure in a sitting pose, feet on the real pavement.
    top is the top of the seat. level() queries in the caller's local frame.
    """
    rr=Random(13829+i*571)
    h=rr.uniform(.909,1.022) if rr.random()<.47 else rr.uniform(.95,1.105)
    shift=top-.834*h
    with frame(0,0,shift):
        _person(i,False,0,lambda x,y:level(x,y))

def _person(i,rain,slope,seat=None):
    rr=Random(13829+i*571+(34 if rain else 0))
    female=rr.random()<.47
    h=rr.uniform(.909,1.022) if female else rr.uniform(.95,1.105)
    breadth=h*rr.uniform(.865,1.185)
    bulk=breadth*(.949 if female else 1.035)
    coat=_m(rr.choice(('1C2634','163D52','272D31','55413E','423F39','1F2226','1C2632','191C20','4F594B','3E473B','726255','91322C','876B40','253659','627E8D','392D46','B77A2C','41434C','30424E','958262','772739','A79E8C','253C2F')),'fabric')
    if i%11 in (2,5):coat=_m(('1A202A' if i%2 else '212322'),'fabric')
    if i%7 in (1,2,6) and coat.endswith('B77A2C'):coat=_m('57483D','fabric')
    cuff=_m(rr.choice(('252A30','22292F','1B272B','303034','403B37')),'fabric')
    scarf=_m(rr.choice(('543336','99694C','344351','C2AA8F','6C3F3B','476363','544950','32373D','33333A','665F5D')),'fabric')
    pants=_m(rr.choice(('2A3541','2C3A4B','3C5164','252932','37393F','535458','222328','29303B','41424C','4A433F','50554A')),'fabric')
    shoes=_m(rr.choice(('2B2824','242424','38302D','353942','BDBCB3','825B3C','3A3B3A')),'rubber')
    sole=_m(rr.choice(('7B776B','CCC6B9','2F302E','424448')),'rubber')
    umbrella=_m(rr.choice(('273240','252731','22292E','374048','344856','683846','623B4B','4C5772','753342','2D4B50','424146','97433B','4E3643')),'fabric')
    tone=_m(rr.choice(('AD7960','B07A60','D29F81','A57157','D0A48B','B78B75','AF7757','D8AA90','86573F','754A38','C6937D','C89673','6B473B','D5A38A')))
    hair=_m(rr.choice(('34261F','51382F','262220','362C29','695243','272328','7C6953','282224','402F27','41312B','272424','90755D','6D6660','5B4C3A')),'fabric')
    bagmat=_m(rr.choice(('233032','434949','473B37','364C56','A5926F','4F4136','36393C','313448')),'fabric')
    long=rr.random() < (.57 if female else .31)
    puff=rr.random()<.48 and not long
    paused=(i%9==0)
    pack=i%3!=0 and not long
    shopping=i%4==0 and not pack
    glance=i%7==3 and not rain
    gait=rr.uniform(.036,.108) if paused else rr.uniform(.151,.292)
    side=rr.choice((-1,1))
    b=rr.uniform(.014,.064)
    sway=rr.uniform(-.023,.023)
    heightadj=-.095*gait+.002
    posture=Random(i*268+974)
    loose=posture.choice([.91,.99,1.09,1.146,1.18])
    leaning=posture.uniform(-.027,.07)
    stride=posture.uniform(.041,.097)
    if seat is not None:
        long=pack=shopping=False
        paused=True
        gait=.018
        leaning=posture.uniform(.026,.147)
        heightadj=0.
        flex=posture.uniform(.357,.47)
        spread=posture.uniform(.076,.139)
    for k in [-1,1]:
        d=k*side
        hip=(.005*k,.085*bulk*k,.918*h)
        knee=(gait*(.604*d+.391),.078*bulk*k,(.511+.024*d-.095*gait)*h)
        ankle=(gait*d,bulk*k*(.116 if paused else stride),.099*h+gait*d*slope+(.032 if d<0 and not paused else 0))
        pitch=(.253 if d<0 and not paused else 0)-slope
        roll=0.
        if seat is not None:
            # Bend each leg separately. A toe may rest several centimetres
            # lower than the other foot on the bridge approaches.
            ax=(flex+.059*d)*h
            ay=k*(spread+.018)*bulk
            knee=((.392-.014*d)*h,spread*k*bulk,(.908+.014*d)*h)
            ankle,pitch,roll=_resting_foot(ax,ay,h,.145*k,seat)
        r=bulk*(.913 if female else 1)*loose
        _linepart(ankle,knee,[(-.02,.061*r),(.052,.065*r),(.085,.054*r),(.27,.059*r),(.543,.072*r),(.79,.064*r),(.846,.071*r),(.93,.063*r),(1.055,.068*r)],pants)
        _linepart(knee,hip,[(-.089,.056*r),(.04,.072*r),(.106,.069*r),(.175,.08*r),(.511,.089*r),(.817,.095*r),(1.092,.09*r)],pants)
        with frame(ankle[0],ankle[1],ankle[2]-.084*h,(.145 if paused else .073)*k,pitch,roll):
            _loft([(.055*h,0,-.019*h,.132*h,.052*h),(.055*h,0,-.008*h,.138*h,.055*h),(.055*h,0,.012*h,.139*h,.055*h),(.062*h,0,.044*h,.13*h,.055*h),(.034*h,0,.067*h,.105*h,.052*h),(-.002,0,.116*h,.067*h,.053*h)], [sole,sole,shoes,shoes,shoes],10)
            if d<0 and not paused:
                sphere(.179*h,0,.025*h,.02*h,.028*h,.02*h,sole,8,4)
            for lace in range(3):
                xx=.053+.019*lace
                zz=.097-.008*lace
                beam((xx*h,-.031*h,zz*h),((xx+.005)*h,.03*h,(zz-.002)*h),.0036*h,sole,4)
            if i%4 in (0,1):
                cyl(-.009,0,.13*h,.071*r,.104*h,shoes,10,.069*r)
                cyl(-.009,0,.186*h,.074*r,.018*h,_shade(shoes,.71),10)
            else:
                for sgn in [-1,1]:
                    beam((.021*h,.054*h*sgn,.032*h),(.099*h,.052*h*sgn,.061*h),.008*h,sole,5)
    def R(rows,m,n=14,noise=.04):
        _loft([(x*h,y*bulk,(z+heightadj)*h,r*bulk,s*bulk)for x,y,z,r,s in rows],m,n,noise,i)
    base=posture.uniform(.601,.731) if long else posture.uniform(.794,.876)
    if seat is not None:base=.838
    roll=rr.uniform(-.084,.084)
    chest=.151 if female else .142
    hem=[(.009,0,base,.211,.249),(.011,0,base+.019,.215,.246),(.012,0,.769,.179,.225)] if long else [(.008,0,min(.861,base),.162,.216),(.002,0,min(.885,base+.026),.159,.215)]
    torso=hem+[(.0,0,.9,.16,.21),(-.009,0,.983,.149,.19),(.004,sway*.24,1.079,.141,.169),(.018,sway*.4,1.144,.138,.174),(.022,sway*.56,1.202,.146,.181),(.031,sway*.6,1.267,chest,.192),(.04,sway*.89,1.35,.133,.199),(.048,sway,1.413,.116,.194),(.054,sway,1.462,.091,.15),(.059,sway,1.498,.074,.095)]
    torso=[(x+leaning*max(0,z-.898),y,z,r,d) for x,y,z,r,d in torso]
    zipline=_jacket([(x*h,y*bulk,(z+heightadj)*h,r*bulk,s*bulk) for x,y,z,r,s in torso],coat,cuff,scarf,24,puff,i,side)
    _chain(zipline,.005,cuff,5)
    for j in range(2,len(zipline)-2,2):
        v1=Vector(zipline[j]);v2=Vector(zipline[j+2])
        # Edge of the storm flap. Narrow reflective zip stops.
        beam(v1+Vector((.001,-.012,0)),v2+Vector((.001,-.012,0)),.003,coat,4)
    x,y,z=zipline[-2]
    box(x+.007,y,z-.01,.008,.014,.043,fix if i%2 else cuff)
    if long:
        for x,y,z in zipline[2::5]:sphere(x+.003,y+.022,z,.005,.009,.009,cuff,6,4)
        for k in [-1,1]:
            beam((.104*bulk,k*.112*bulk,.892*h),(.093*bulk,.145*k*bulk,.986*h),.009,cuff)
    for k in [-1,1]:
        # Lapels and collar edge
        A=(.135*h,(sway+k*.066)*bulk,1.468*h);B=(.119*h,(sway+k*.123)*bulk,1.435*h);C=(.167*h,(sway+k*.028)*bulk,1.281*h)
        face([A,B,C] if k<0 else [C,B,A],coat if puff else cuff)
    # Neck, head and wrapped scarf
    beam((.054*h,sway*bulk,1.454*h),((.079+b)*h,sway*bulk,1.585*h),.065*bulk,tone,9)
    cscarf=coat if i%3 else scarf
    R([(.047,sway,1.423,.113,.123),(.058,sway,1.467,.131,.119),(.068,sway,1.488,.117,.124),(.079,sway,1.52,.109,.112)],cscarf,12,.109)
    if i%3==0:
        _linepart((.145*h,(sway-.015)*bulk,1.448*h),(.178*h,-.063*bulk,1.101*h),[(0,.053),(.302,.05),(.644,.036),(1,.041)],scarf,8,.46)
    if not pack and (i%6 or rain) and (i%4 in (0,1,2) or puff):
        # Crumpled down hood with dark lining, back yoke and cord sliders.
        R([(-.099,0,1.218,.034,.071),(-.119,0,1.245,.049,.113),(-.137,0,1.309,.061,.141),
          (-.135,0,1.349,.053,.155),(-.131,0,1.373,.068,.149),
          (-.112,0,1.416,.059,.128),(-.077,0,1.469,.052,.115)],coat,14,.143)
        R([(-.072,0,1.411,.065,.116),(-.107,0,1.446,.052,.121),(-.079,0,1.467,.058,.109)],_shade(coat,.68),12,.097)
        for k in [-1,1]:
            _chain([(.149*h,(sway+k*.057)*bulk,1.471*h),(.183*h,k*.063*bulk,1.396*h),(.185*h,k*.056*bulk,(1.272+.012*k)*h)],.0036,cuff,5)
            box(.185*h,k*.056*bulk,(1.272+.012*k)*h,.009,.009,.023,fix)
    elif long and not pack and i%4==3:
        # Cross-body satchel across the back and one shoulder.
        _chain([(-.071*bulk,.151*bulk,1.406*h),(-.129*bulk,.088*bulk,1.284*h),(-.158*bulk,0,1.139*h),(-.143*bulk,-.105*bulk,1.049*h),(-.101*bulk,-.177*bulk,.946*h)],.021,bagmat,6)
        R([(-.097,-.172,.753,.08,.044),(-.105,-.175,.781,.122,.062),(-.099,-.186,.936,.125,.065),(-.103,-.168,.967,.089,.042)],bagmat,10,.058)
    tilt=.437 if glance else rr.uniform(.034,.276)
    with frame((.076+b+leaning*.46)*h,sway*bulk,(1.616+heightadj)*h,rr.uniform(-.51,.51),tilt,roll):
        _head(i,rr,h,tone,hair,scarf,coat,female,rain)
    for k in [-1,1]:
        d=k*side
        shoulder=((.025+leaning*.49-.07*gait*d)*h,bulk*(sway+.173*k),(1.376+heightadj+.018*d)*h)
        elbow=((-.035-.41*gait*d)*h,.232*bulk*k,1.103*h)
        palm=((.065-.93*gait*d)*h,.227*bulk*k,(.854+abs(gait)*.145)*h)
        if rain and k==1:
            elbow=(.027*h,.244*bulk,1.104*h)
            palm=(.267*h,.106*bulk,1.249*h)
        elif glance and k==1:
            elbow=(.064*h,.238*bulk,1.119*h)
            palm=(.339*h,.059*bulk,1.293*h)
            with frame(*palm,0,-.402):
                box(.016,0,.05,.014,.083,.146,black)
                box(.008,0,.062,.004,.071,.107,glass)
        elif seat is not None:
            elbow=((.096+leaning*.4)*h,.219*bulk*k,1.111*h)
            palm=((.331+.018*k)*h,(.124 if i%2 else .06)*bulk*k,(1.001+.027*k)*h)
        elif shopping and k==-1:
            elbow=(-.029*h,-.244*bulk,1.106*h)
            palm=(.028*h,-.286*bulk,.869*h)
        elif i%5 in (1,3) and (not rain or k<0):
            elbow=(-.086*h,.235*bulk*k,1.119*h)
            palm=(.069*h,.124*k*bulk,.982*h)
        _linepart(shoulder,elbow,[(-.236,.034*bulk),(-.131,.071*bulk),(0,.083*bulk),(.41,.082*bulk),(.661,.073*bulk),(.804,.079*bulk),(.874,.066*bulk),(1.092,.066*bulk)],coat)
        _linepart(elbow,palm,[(-.083,.055*bulk),(.017,.067*bulk),(.146,.065*bulk),(.317,.074*bulk),(.566,.061*bulk),(.7,.052*bulk),(.767,.061*bulk),(.832,.052*bulk),(.873,.047*bulk)], [coat]*7+[cuff])
        hand=tone if i%4 else cuff
        _linepart(palm,elbow,[(-.124,.022*h),(-.045,.042*h),(.053,.043*h),(.182,.035*h)],hand,9,.71)
        # Bent thumb and knuckles
        p=Vector(palm);r=(p-Vector(elbow)).normalized()
        axis=Vector((.0,k,.0)).cross(r).normalized()
        beam(p-r*.037-axis*.02,p+r*.013-axis*.038,.014*h,hand,7,.011*h)
        if (rain or glance) and k==1:
            for j in range(4):
                v=p+r*.025+Vector((.004,.013,(j-1.5)*.014))
                sphere(*v,.014,.025,.008,hand,6,4)
        if rain and k==1:
            _umbrella(*palm,i,umbrella,rr.uniform(.469,.591),rr)
        elif shopping and k==-1:
            x,y,z=palm
            for s in [-1,1]:
                _chain([(x-.102,y+s*.055,z-.171),(x-.036,y,z),(x+.037,y,z),(x+.097,y+s*.055,z-.171)],.005,bagmat,5)
            box(x,y,z-.345,.315,.139,.339,bagmat)
            box(x,y-.072,z-.319,.119,.007,.041,chalk)
    if pack:
        R([(-.163,0,.904,.056,.115),(-.201,0,.941,.091,.146),(-.209,0,1.022,.104,.152),(-.194,0,1.26,.092,.147),(-.132,0,1.376,.103,.146),(-.092,0,1.437,.069,.091)],bagmat,11,.026)
        R([(-.279,0,.952,.043,.12),(-.3,0,1.083,.046,.108),(-.279,0,1.12,.047,.112)],cuff,9,.051)
        box(-.341*bulk,0,1.078*h,.009,.102,.017,edge)
        # Grab loop, double zip, reflective tape and webbing pulls.
        _arc(-.098*h,0,1.418*h,.053*bulk,0,pi,bagmat,.011,7,1)
        for off in [-.044,.021]:
            path=[(-.237+off,-.146,1.104),(-.202+off,-.144,1.255),(-.171+off,-.118,1.352),(-.173+off,-.077,1.385),(-.167+off,0,1.398),(-.173+off,.084,1.385),(-.174+off,.114,1.352),(-.203+off,.142,1.242),(-.224+off,.146,1.112)]
            _chain([(x*bulk,y*bulk,z*h)for x,y,z in path],.006,_shade(bagmat,.68),5)
        for y,z in [(-.084,1.376),(-.055,1.386)]:
            beam((-.214*bulk,y*bulk,z*h),(-.242*bulk,y*bulk,(z-.062)*h),.007,fix,6)
        box(-.194*h-.079*bulk,0,1.234*h,.032,.082,.037,bagmat)
        box(-.194*h-.096*bulk,0,1.234*h,.009,.042,.019,brass if i%3 else zinc)
        for dz in range(2):
            _chain([(-.31*bulk,-.088*bulk,(1.068-.086*dz)*h),(-.344*bulk,.0,(1.071-.086*dz)*h),(-.321*bulk,.089*bulk,(1.068-.086*dz)*h)],.006,fix if dz else cuff,5)
        for k in [-1,1]:
            path=[(-.132,.109,1.347),(-.032,.139,1.448),(.044,.132,1.456),(.121,.118,1.389),(.101,.151,1.23),(.031,.165,1.101),(-.131,.142,1.014)]
            _chain([(x*bulk,y*bulk*k,z*h) for x,y,z in path],.023*bulk,bagmat,6)


def _direction(i):
    cyl(0,0,1.662,.042,3.495,edge)
    for z in [2.66,3.08,3.32]:cyl(0,0,z,.058,.062,bare)
    for j in range(2):
        z=3.228-j*.236
        with frame(0,-.053,z):
            _plate(0,0,0,1.418,.042,.228,.024,bare)
            _plate(0,-.027,0,1.4,.025,.213,.023,black)
            _plate(0,-.043,0,1.382,.019,.192,.017,cream if j==0 else _m('714636','paint'))
            col=black if j==0 else cream
            _chain([(-.57,-.058,.067),(-.626,-.058,0),(-.57,-.058,-.067)],.017,col,6)
            label((['Central Library','Bristol Cathedral'] if i%2==0 else ['City Centre','Museums'])[j],.05,-.061,0,.132,col,0,1.121,'Sans')
    box(0,-.034,2.684,.868,.044,.348,roadblue)
    box(0,-.061,2.639,.809,.013,.212,cream)
    label('Except for access',0,-.079,2.639,.07,black,0,.789)
    label('Ahead 100 yds',0,-.071,2.793,.087,cream,0,.789)

def _zone():
    cyl(0,0,1.566,.041,3.497,edge)
    _plate(0,-.066,2.915,.68,.071,1.06,.064,bare)
    _plate(0,-.109,2.915,.651,.039,1.042,.057,black)
    _plate(0,-.136,2.915,.617,.029,1.011,.049,cream)
    beam((0,-.155,3.14),(0,-.163,3.14),.241,_m('356344','paint'),24)
    beam((0,-.164,3.14),(0,-.17,3.14),.182,cream,24)
    label('CAZ',0,-.179,3.14,.104,black,0,.301)
    for t in [(-.171,-.182,.171,.182),(-.157,-.194,.181,.168)]:
        beam((t[0],-.191,3.14+t[1]),(t[2],-.191,3.14+t[3]),.009,black,6)
    label('Zone',0,-.159,2.812,.139,black,0,.565)
    label('ENDS',0,-.159,2.654,.163,black,0,.584)
    label('Thank you',0,-.159,2.51,.073,black,0,.563)

def prop(x,y,z,yaw,kind,index):
    """Locate a single prop. -Y faces the carriageway. Walkers head along +X.
    'signal' even = green, odd = red. P1 and P2 include roof-mounted flags."""
    _init()
    i=int(index)
    if kind in ('gull','flying'):
        group='Street | Urban gulls'
    elif kind in ('person','umbrella'):
        group='Street | Walkers'
    elif kind in ('shelter','busstop','signal','crossing','direction','zone','parking'):
        group='Street | Transport'
    else:group='Street | Furniture'
    name=kind.capitalize()+' %03d'%i
    setgroup(group,name)
    dx,dy=_grade(x,y,yaw) if kind in ('lamp','bin','bollard','bike','busstop','bench','parking','board','person','umbrella','cone') else (0.,0.)
    with frame(x,y,z,yaw):
        if kind=='lamp':_lamp(i)
        elif kind=='pendant':_council_pendant()
        elif kind=='signal':_signal(i)
        elif kind=='crossing':_signal(i,True)
        elif kind in ('shelter','busstop'):
            code=min([('P1',-156.04,-165.48),('P2',-186.1,-106.53),('U1',-474.02,169.53),('U6',-455.26,165.09)],key=lambda c: (x-c[1])**2+(y-c[2])**2)[0]
            if kind=='shelter' and code in ('P1','P2'):
                import college_stops
                college_stops.stand(code)
            elif kind=='shelter':_shelter(code)
            else:_busstop(code)
        elif kind=='parking':_parking(i)
        elif kind=='bin':_bin(i)
        elif kind=='bench':_bench()
        elif kind=='phone':_phone()
        elif kind=='bollard':_bollard(i)
        elif kind=='bike':
            with frame(0,0,0,pitch=-atan(dx)):_bike(i)
        elif kind in ('gull','flying'):_gull(i,kind=='flying')
        elif kind in ('person','umbrella'):
            _person(i,kind=='umbrella',max(-.131,min(dx,.131)))
        elif kind=='chest':_chest()
        elif kind=='cone':
            with frame(0,0,0,pitch=-atan(dx),roll=atan(dy)):_cone()
        elif kind=='board':
            with frame(0,0,0,pitch=-atan(dx),roll=atan(dy)):_board(i)
        elif kind=='direction':_direction(i)
        elif kind=='zone':_zone()
        else:raise ValueError('Unknown street prop '+str(kind))
        if kind in ('lamp','bin','bollard','bike','busstop','bench','parking'):
            _fallen_leaves(i,kind,dx,dy)
    if kind in ('person','umbrella','bike','lamp','bin','bollard','gull','flying'):
        obj=commit((group,name))
        obj.data.shade_smooth()
        obj.data.set_sharp_from_angle(angle=radians(77 if kind in ('person','umbrella') else 43))


def _grade(x,y,yaw):
    # Same longitudinal profile as the path, including the raised viaduct.
    try:
        gx=(roadheight(x+1,y)-roadheight(x-1,y))*.5
        gy=(roadheight(x,y+1)-roadheight(x,y-1))*.5
        if hypot(gx,gy)>.18:
            s=.114/hypot(gx,gy)
            gx*=s;gy*=s
        return gx*cos(yaw)+gy*sin(yaw),gy*cos(yaw)-gx*sin(yaw)
    except (KeyError,IndexError,NameError):
        return 0.,0.

def _fallen_leaves(index,kind,dx,dy):
    # Small cast-off plane leaves and beech litter. Keep debris within
    # pavement margins and follow the local grade, not the bare-earth DTM.
    seed={'lamp':17,'bin':41,'bollard':22,'bike':31,'busstop':29,'bench':95,'parking':13}
    rr=Random(index*395+seed[kind]*659)
    if rr.random()<.13:return
    border={'lamp':.142,'bin':.437,'bollard':.105,'bike':.186,
        'busstop':.091,'bench':.221,'parking':.077}[kind]
    hues=['715039','694B33','503729','67462D','995C33','A66F37','945022','AB7B42',
        'C09B4C','8E6634','A0864D','7B733F','574732','B27F38']
    pick=rr.choice([-1,1])
    # Asymmetric, folded blade with five principal lobes and a stem.
    outline=[(-.48,.025),(-.31,-.21),(-.391,-.414),(-.10,-.35),(.104,-.561),(.152,-.213),(.32,-.221),(.565,.012),(.269,.209),(.17,.167),(.087,.456),(-.112,.274),(-.234,.333),(-.401,.388),(-.26,.208)]
    verts=[];faces=[];ms=[]
    for j in range(rr.randint(6,19)):
        a=rr.uniform(-.15,1.53)
        d=border+rr.random()**2*.495
        x=pick*cos(a)*d;y=sin(a)*d
        if j%4==1:x*=-1
        z=dx*x+dy*y+rr.uniform(.004,.0085)
        size=rr.uniform(.056,.133);s=rr.uniform(.46,1.)
        t=rr.uniform(-pi,pi)
        matl=_m(rr.choice(hues),'matte')
        start=len(verts)
        verts.append((x,y,z+.0026))
        pts=outline if j%3 else [(-.48,0),(-.26,-.26),(.09,-.27),(.383,-.153),(.583,0),(.345,.148),(.028,.23),(-.37,.157)]
        for a,b in pts:
            aa=size*(cos(t)*a-sin(t)*b*s)
            bb=size*(sin(t)*a+cos(t)*b*s)
            verts.append((x+aa,y+bb,z+aa*dx+bb*dy+rr.uniform(-.002,.002)+abs(a*b)*.019))
        for k in range(len(pts)):
            faces.append((start,start+1+k,start+1+(k+1)%len(pts)))
            ms.append(matl)
        idx=len(verts)
        for a,b in [(-.724,.013),(-.728,-.016),(.387,.0)]:
            aa=size*(cos(t)*a-sin(t)*b)
            bb=size*(sin(t)*a+cos(t)*b)
            verts.append((x+aa,y+bb,z+.004+aa*dx+bb*dy))
        faces.append((idx,idx+1,idx+2));ms.append(_m('805F3F'))
    mesh(verts,faces,ms)

def _gull(i,flying):
    # Adult urban gull, 0.58 m bill to tail, about 1.4 m across the primaries.
    rr=Random(1231+i*867)
    white=_m('E1E1D8'); ivory=_m('CECFC9'); grey=_m('969FA7' if i%4 else '535D69')
    wing=_m('A5ADB4' if i%4 else '626D76'); tip=_m('272C32')
    ochre=_m('E5A93E'); feet=_m('C68977' if i%4 else 'E0A34B'); eye=_m('D6BB63')
    if not flying:
        for s in [-1,1]:
            off=.031 if s==1 else -.031
            p=(-.038+off,.038*s,.017)
            beam((-.028,.034*s,.178),(-.063+.56*off,.034*s,.126),.02,ivory,7,.012)
            beam((-.063+.56*off,.034*s,.126),p,.006,feet,7)
            for j in [-1,0,1]:
                a=(p[0]+.065-abs(j)*.01,.04*s+j*.029,.008)
                beam(p,a,.0055,feet,5,.003)
            face([p,(p[0]+.049,p[1]-.024,.01),(p[0]+.064,p[1],.009),(p[0]+.049,p[1]+.025,.01)],feet)
    with frame(0,0,0 if flying else .213,roll=rr.uniform(-.36,.36) if flying else 0):
        with frame(0,0,0,pitch=-.19 if not flying else -.051):
            sphere(-.025,0,0,.207,.084,.083,white,13,7)
            sphere(-.039,0,.043,.171,.082,.058,grey,12,6)
            for j in range(-3,4):
                with frame(-.163,j*.012,.013,yaw=-j*.104):
                    sphere(-.072,0,0,.096,.026,.01,white,7,4)
            for s in (-1,1):
                if flying:
                    beam((-.072,.036*s,-.039),(-.202,.058*s,-.044),.007,feet,6)
                else:
                    with frame(-.062,s*.048,.033,yaw=s*.064,pitch=-.149):
                        sphere(.011,0,.007,.169,.049,.068,grey,13,6)
                        sphere(-.137,0,.004,.131,.037,.032,tip,11,5)
                        for j in range(4):
                            sphere(-.119+.031*j,s*.028,.008-.009*j,.093,.012,.02,wing if j%2 else grey,8,4)
                        for j in range(3):
                            sphere(-.231+.02*j,s*.021,.016-.014*j,.012,.01,.008,white,7,4)
        if flying:
            # Bent wings: leading edge travels forward to the wrist, then
            # swept back primaries. Upper and lower skins show different tones.
            sweep=rr.uniform(-.058,.223)
            for s in [-1,1]:
                sections=[(.04,.105,-.137,.046),(.125,.089,-.145,.047+sweep*.19),
                    (.284,.089,-.101,.044+sweep*.53),(.394,.103,-.064,.027+sweep*.79),
                    (.476,.083,-.086,.015+sweep*.85),(.564,.029,-.108,-.004+sweep*.91),
                    (.659,-.069,-.139,-.027+sweep*.94),(.712,-.151,-.158,-.053+sweep*.96)]
                vs=[];fs=[];ms=[]
                for k,(y,a,b,z) in enumerate(sections):
                    h=.018*(1-k*.132)
                    vs.extend([(a,s*y,z),(.6*a+.4*b,s*y,z+h),(b,s*y,z-.005),(.64*a+.36*b,s*y,z-.009)])
                    if k:
                        for j in range(4):
                            p=(k-1)*4+j;q=(k-1)*4+(j+1)%4
                            f=(p,p+4,q+4,q)
                            fs.append(f if s==1 else tuple(reversed(f)))
                            ms.append((tip if k>4 else wing) if j in (0,1) else (ivory if k<6 else tip))
                mesh(vs,fs,ms)
                for j in range(6):
                    y=.474+j*.038
                    xx=-.074-j*.014
                    with frame(xx,s*y,.011+sweep*(.868+.012*j)-.01*j,yaw=-s*(.545+j*.098),pitch=-.115):
                        sphere(.011,0,0,.078,.023,.007,tip,8,4)
                        sphere(-.054,0,.002,.009,.013,.006,white,6,4)
        neckz=.031 if flying else .101
        neckx=.151 if flying else .11
        beam((.082,0,.016),(neckx+.021,0,neckz+.025),.076,white,10,.048)
        with frame(neckx+.027,0,neckz+.037,
            yaw=rr.uniform(-.23,.23) if flying else rr.uniform(-.79,.79),pitch=.21+rr.uniform(-.17,.22)):
            sphere(0,0,.003,.073,.053,.061,white,12,7)
            for s in [-1,1]:
                sphere(.024,s*.049,.014,.009,.005,.009,eye,7,4)
                sphere(.026,s*.053,.014,.005,.004,.005,black,7,4)
            beam((.052,0,-.011),(.127,0,-.01),.016,ochre,8,.009)
            beam((.118,0,-.01),(.129,0,-.024),.01,ochre,7,.004)
            sphere(.109,0,-.017,.009,.012,.006,signred,6,4)
