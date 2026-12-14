"""Queen's Road • Sir George Oatley's memorial and the Edwardian museum.
Local frame centred in Wills tower, +X towards Park Row, +Y towards the Great Hall.
Geometric interpretation from NHLE 1218203 / 1202478, OSM and photo study.
Heights of ornamental sections inferred by proportion from telephoto references.
"""
from kit import *
import math,random
BASE=(-413.26,186.84)
A=math.radians(-18.895)
RAND=random.Random(1904)
def group(s):
    setgroup("Queen's Road • University & Museum",s)
def paints():
    global lime, light, ash, soot, grey, warm, iron, lead, oak, oak2, glass, glass2, black, clear, gold, red, blue, enamel, tiles, marble, rusty, marble2, copper, dark, br, tgl, patina
    global darkwash, newlycut, stained
    darkwash=mat('Wills sheltered mouldings','665D53','stone')
    newlycut=mat('Wills restored arrises','CCBB9B','trim')
    stained=mat('Wills exposed parapet','958673','stone')
    lime=mat('Wills ashlar','C6B599','stone.repointed')
    light=mat('Wills dressed limestone','DBC9A9','trim')
    ash=mat('Wills weathered sandstone','AD9F88','trim')
    soot=mat('Wills recessed stone','746655','trim')
    grey=mat('Wills basalt','635B55','trim')
    dark=mat('Wills recessed shadow','3C3833','matte')
    warm=mat('Wills opal lantern','ECD8AB','glow')
    iron=mat('Wills wrought iron','313234','iron')
    lead=mat('Wills came','535556','metal')
    oak=mat('Wills oak doors','63402F','paint')
    oak2=mat('Wills oak facets','43271C','paint')
    glass=mat('Wills leaded glass','2E3A46','glass')
    glass2=mat('Wills green antique glass','445253','glass')
    tgl=mat('Wills interior','3B4447','window')
    black=mat('Wills belfry shade','10100F','matte')
    clear=mat('Wills plaque','DACFBC','paint')
    gold=mat('Wills gilding','D3A655','metal')
    red=mat('Wills enamel vermilion','A72B32','paint')
    blue=mat('Wills enamel azure','2C5081','paint')
    enamel=mat('Wills enamel ivory','EDE2CD','paint')
    tiles=mat('Wills Welsh slate','56595C','slate')
    marble=mat('Gallery Portland stone','BCAD9C','stone')
    marble2=mat('Gallery Portland trim','CABEA9','trim')
    br=[mat('Gallery drafted edge %d'%i,col,'trim') for i,col in enumerate(['AA9C88','B7AA9B','978B7D','AD9E8A'])]
    copper=mat('Wills verdigris roof','617570','metal')
    rusty=mat('Wills downpipe','544A45','rust')
    patina=mat('Gallery sculpture','7D7D74','trim')
def W(x,y):
    return BASE[0]+x*cos(A)-y*sin(A),BASE[1]+x*sin(A)+y*cos(A)
def G(x,y):
    return ground(*W(x,y))
def rim(x,y,z,w,d,r,h,m):
    box(x,y,z,w+2*r,d+2*r,h,m)
def segment(x1,y1,x2,y2,z,h,t,m):
    box((x1+x2)*.5,(y1+y2)*.5,z,hypot(y2-y1,x2-x1),t,h,m,atan2(y2-y1,x2-x1))
def front(l,m,y):
    face([(x,y,z) for x,z in l],m)
def arch(x,w,b,t,rise,sharp=.35,n=16):
    # Clockwise in local XZ. A Tudor/pointed arch interpolates elliptical shoulders and a cusp.
    a=w*.5
    return [(x-a,b)]+[(x-a*cos(pi*i/n),t-rise+rise*sin(pi*i/n)*(1-sharp*abs(cos(pi*i/n)))) for i in range(n+1)]+[(x+a,b)]
def outline(path,y,thick,depth,m):
    # solid ribbon, mitred joints, outward normals on both reveals
    V=[];F=[]
    for i,(x,z) in enumerate(path):
        x0,z0=path[max(0,i-1)];x1,z1=path[min(i+1,len(path)-1)]
        L=hypot(z1-z0,x1-x0)
        if L<1e-7:L=.01
        u=(z1-z0)*thick*.5/L;v=(x0-x1)*thick*.5/L
        j=len(V)
        V.extend([(x-u,y,z-v),(x+u,y,z+v),(x+u,y+depth,z+v),(x-u,y+depth,z-v)])
        if j:
            for a in range(4):
                b=(a+1)%4
                F.append((j-4+a,j-4+b,j+b,j+a))
    F.extend([(3,2,1,0),tuple(range(len(V)-4,len(V)))])
    mesh(V,F,m)
def cut(x,w,b,t,rise,sharp,y,m,n=16):
    p=arch(x,w,b,t,rise,sharp,n)
    front(p[::-1],m,y)
def opening(x,w,b,t,rise,y=0,sharp=.25,fill=None,s=.1,d=.12,m=None,n=16):
    p=arch(x,w,b,t,rise,sharp,n)
    if fill: front(p[::-1],fill,y-.008)
    outline(p,y-d,s,d+.02,m or light)
def trill(x,y,z,w,h,t=.044,m=None):
    # small blind tracery on the tower buttresses
    pts=[(-.5,0),(-.48,.37),(-.38,.53),(-.22,.58),(-.20,.77),(0,1),(.2,.77),(.22,.58),(.38,.53),(.48,.37),(.5,0)]
    outline([(x+w*u,z+v*h) for u,v in pts],y,t,t*1.12,m or light)
def dot(x,y,z,r,m=None):
    sphere(x,y,z,r,r*.88,r,m or ash,6,4)
def crest(x,y,z,r,m):
    # small carved four-petal rosette
    for i in range(4):
        u,v=cos(i*pi/2),sin(i*pi/2)
        dot(x+u*r*.64,y,z+v*r*.64,r*.38,m)
    dot(x,y-r*.34,z,r*.42,light)
def diamond(x,y,z,w,h,r=.045,m=None):
    outline([(x+w*i,y0*h+z) for i,y0 in [(0,-.5),(-.5,0),(0,.5),(.5,0),(0,-.5)]],y,r,r*1.05,m or light)
def line(x,y,b,t,w,d,m):
    box(x,y,(b+t)*.5,w,d,t-b,m)
def frieze(x,y,b,t,w,n,m=None):
    d=w/n
    for i in range(n):
        a=x-w/2+(i+.5)*d
        line(a-d/2,y+.026,b,t,.066,.082,m or light)
        trill(a,y,b+.48*(t-b),d*.96,.5*(t-b),min(.057,d*.13),m)
        diamond(a,y-.02,b+.36*(t-b),d*.87,.48*(t-b),min(.045,d*.11),m)
    line(x+w/2,y+.026,b,t,.066,.082,m or light)
def course(x,y,z,w,d,m=None):
    box(x,y,z,w,d,.17,m or ash)
    box(x,y-.028,z+.105,w+.088,d+.084,.085,light)
    box(x,y-.014,z-.121,w+.04,d+.05,.045,soot)
def fan(x,w,b,t,s,fill=None,mull=.115,heavy=False):
    # Large continuous nave windows with contrasting lead cames and nested stone tracery.
    n,h=s
    rise=min(w*.58 if heavy else w*.255,(t-b)*.34); sh=.34 if heavy else .115
    opening(x,w+.44,b-.08,t+.28,rise+.16,-.018,sh,soot,.15,.19,ash,24)
    opening(x,w+.22,b,t+.15,rise+.09,-.056,sh,grey,.105,.125,light,24)
    opening(x,w,b,t,rise,-.086,sh,fill or glass,.095,.104,ash,24)
    dz=(t-rise-b)/h; dx=w/n
    for i in range(n):
        a=x-w*.5+(i+.5)*dx
        for j in range(h):
            z=b+j*dz
            if i and not j:
                line(a-dx*.5,-.204,z,t-rise,mull*(1.5 if i%3==0 else 1),.188,light)
            # leaded glass retained as opaque panes to keep viewport performance
            for k in ([-.25,0,.25] if heavy else [0]):
                line(a+k*dx,-.116,z,z+dz,.021,.026,lead)
            reps=max(2,int(dz/.29))
            for k in range(1,reps):
                box(a,-.121,z+dz*k/reps,dx,.02,.019 if k%3 else .039,lead)
            trill(a,-.251,z+dz-dx*.63,dx*.92,dx*.62,.046 if heavy else .038)
    for i in range(h+1):
        box(x,-.206,b+i*dz,w,.2,.136 if heavy else .105,light)
        box(x,-.231,b+i*dz-.085,w,.1,.034,ash)
    den=n//3 if n%3==0 else (2 if n%2==0 else 1)
    for i in range(0,n,den):
        a=x-w/2+(i+.5*den)*dx
        c=abs(a-x)/(w/2)
        top=t-rise+rise*sqrt(max(0,1-c*c))*(1-sh*c)-.09
        hgt=top-t+rise
        if hgt<.23: continue
        if den>1:
            opening(a,dx*den-.08,t-rise,top,min(hgt*.87,dx*den*.63),-.176,.4,None,.089,.086,light,12)
        for j in range(den):
            xx=a+dx*(j+.5-.5*den)
            ht=top-(abs(j+.5-.5*den)+.5)*min(hgt*.34,.57)
            if ht>t-rise+.1:
                opening(xx,dx-.086,t-rise,ht,min(ht-t+rise-.02,.43),-.161,.29,None,.052,.075,light,8)
                if heavy and ht>t-rise+.8:
                    trill(xx,-.237,ht-.64,dx*.92,.39,.036)
                    line(xx,-.129,t-rise,ht-.193,.028,.044,lead)
                    for k in range(1,ceil((ht-t+rise-.328)/.341)):
                        box(xx,-.138,t-rise+.341*k,dx*.88,.033,.028,lead)
                    if ht>t-rise+1.435:
                        box(xx,-.211,t-rise+.955,dx,.137,.084,light)
                        trill(xx,-.255,t-rise+.499,dx*.87,.417,.042)
        if heavy and den>=2:
            diamond(a,-.26,top-.42,.54,.68,.052)
    course(x,-.131,b-.17,w+.42,.43)
def pinnacle(x,y,z,r,h):
    for scale, ht, off in [(1,.13,.0),(.83,.16,.12),(.64,.2,.25)]:
        cyl(x,y,z+off*r,r*scale,ht*r,ash,8)
    cyl(x,y,z+h*.5,r*.59,h,light,8,.047)
    for i in range(2,6):
        j=i/7
        rr=.6*r*(1-j)
        for q in range(4):
            a=q*pi/2;dot(x+rr*cos(a),y+rr*sin(a),z+h*j,r*(.27-.023*i))
    dot(x,y,z+h,.074)
def merlons(x,y,b,w,n,ht=.98,th=.49):
    box(x,y,b+.42,w,th,.84,lime)
    dx=w/n
    for j in range(n):
        a=x-.5*w+dx*(j+.5)
        span=dx*.56
        box(a,y,b+.79+.5*ht,span,th,ht,lime)
        box(a,y,b+.82+ht,span+.06,th+.1,.12,light)
        box(a+dx*.5,y,b+.828,dx-span,th+.06,.096,ash)
def carved_post(x,y,b,t,w,rep=5):
    # raised paired panel ribs with cusp heads repeated vertically
    for dx in [-w*.5,0,w*.5]:line(x+dx,y+.012,b,t,.067,.08,light)
    for i in range(rep):
        z=b+(i+1)*(t-b)/rep
        for j in [-1,1]:
            a=x+j*w*.25
            front([(a-.19*w,z-.035),(a,z-.47*w),(a+.19*w,z-.035)],soot,y-.015)
            trill(a,y-.069,z-.56*w,w*.47,.48*w,.045)
        box(x,y,z,w,.12,.046,light)
def shields(x,y,z,number):
    w=1.49;h=1.71
    def shape(x,y,z,w,h,m):
        front([(x+w*u,y0*h+z) for u,y0 in [(-.5,.5),(-.5,-.25),(-.36,-.4),(0,-.5),(.36,-.4),(.5,-.25),(.5,.5)]],m,y)
    shape(x,y+.06,z,w+.12,h+.11,grey)
    shape(x,y+.05,z,w+.075,h+.08,gold)
    shape(x,y+.035,z,w,h,[red,enamel,red,red,gold,blue][number])
    if number in [0,2]:
        for k in range(3):
            for j in range(3):
                a=x+(j-1)*.45; zz=z+(k-1)*.45
                if j==1 or k==1:
                    front([(a-.206,zz),(a,zz-.208),(a+.206,zz),(a,zz+.208)],gold,y+.02)
                else: crest(a,y+.02,zz,.139,gold)
        box(x,y-.035,z,1.27,.052,.153,gold)
    if number==1:
        box(x,y,z,w,.068,.27,red);box(x,y,z,.251,.074,1.51,red)
        box(x,y-.052,z,.707,.076,.53,clear)
        box(x,y-.099,z,.022,.021,.525,gold)
        for dx in [-.17,.17]:
            for k in [-.12,0,.12]:box(x+dx,y-.11,z+k,.212,.035,.039,grey)
        for dx in [-1,1]:
            for k in [-1,1]:
                crest(x+dx*.4,y-.028,z+k*.421,.187,red if k==1 else gold)
    if number==3:
        for k,m in enumerate([blue,clear,blue,clear,blue]):box(x,y,z+.765-k*.147,w,.06,.149,m)
        box(x,y-.036,z,.07,.045,1.61,enamel)
        box(x,y-.085,z-.25,.465,.08,.084,gold)
    if number==4:
        for u,v,sz in [(0,0,.27),(.14,.29,.27),(.11,-.27,.161),(-.25,-.14,.19),(.36,.5,.14)]:sphere(x+u,y,z+v,sz,.078,sz*1.31,red,8,4)
        for k in [-1,1]:
            beam((x,y,z+.03),(x-.54,y,z+.25+k*.22),.085,red,5,.035)
            beam((x,y,z-.22),(x+k*.41,y,z-.56),.096,red,5,.045)
    if number==5:
        for i in range(4):box(x,y,z+.591-.369*i,w,.072,.182,gold)
def figure(x,y,z,h,m):
    with frame(x,y,z):
        cyl(0,0,.32*h,h*.176,h*.64,m,9,h*.113)
        sphere(0,0,.624*h,h*.161,.113*h,.184*h,m,8,5)
        sphere(0,-.044*h,.859*h,h*.109,.115*h,.142*h,m,9,6)
        sphere(0,-.051*h,.907*h,h*.126,.118*h,.088*h,m,7,5)
        for sign in [-1,1]:
            beam((.14*sign*h,0,h*.698),(.15*sign*h,-.077*h,.472*h),h*.066,m,7)
            beam((.15*sign*h,-.077*h,.472*h),(.039*sign*h,-.149*h,.591*h),h*.053,m,7,.032*h)
            beam((.084*sign*h,-.1*h,.593*h),(.102*sign*h,-.145*h,.04*h),h*.013,m,5,.023*h)


def muse(j):
    # Five full-height figures alternating with four demi-figures.
    short=j%2
    torso=.47 if short else 1.097
    head=torso+.229
    m=(light,ash,light,light,ash,light,light,ash,ash)[j]
    tilt=(.22,-.29,.18,-.14,-.167,.224,-.485,.05,-.43)[j]
    sphere(0,0,torso-.132,.189,.119,.261,m,11,7)
    sphere(0,.003,torso-.033,.215,.103,.124,m,12,5)
    cyl(0,0,torso+.093,.066,.145,m,9)
    with frame(.022*sin(tilt),-.019,head,tilt,0,.071*(j%3-1)):
        sphere(0,0,0,.104,.118,.142,m,12,7)
        sphere(0,.019,.051,.113,.126,.111,ash,11,6)
        for s in (-1,1):
            sphere(.042*s,-.111,.019,.034,.012,.014,soot,6,3)
            beam((s*.013,-.107,.047),(s*.076,-.088,.034),.012,m,6)
            sphere(.098*s,-.021,-.017,.024,.035,.047,ash,7,4)
            for k in range(5):
                a=k*pi/9
                sphere(s*.094*cos(a),-.101*sin(a),.067+.039*sin(a),.031,.031,.046,ash,7,4)
            if j in [0,1,2,3,5,7]:
                beam((s*.086,.008,.042),(s*.15,.041,-.277),.042,ash,8,.057)
        beam((0,-.116,.034),(0,-.146,-.033),.009,m,7,.019)
        sphere(0,-.105,-.067,.033,.012,.009,soot,6,3)
        sphere(0,.105,.028,.082,.064,.078,ash,8,5)
    p=1 if j in [0,3,6,7] else -1
    if not short:
        sphere(-p*.035,0,.751,.189,.134,.217,m,10,5)
        cyl(-p*.021,.008,.403,.169,.722,m,11,.172)
        for i in range(8):
            a=(i-3.5)*.043
            beam((a,-.083,.929+.08*cos(i*.6)),(a-p*.044,-.115,.469),.016,m,5,.021)
            beam((a-p*.044,-.115,.471),(a+.077*p,-.113,.076),.022,m,5,.027)
        for s in [-1,1]: sphere(s*.085,-.047,.045,.053,.114,.042,m,8,5)
    else:
        cyl(0,0,.069,.201,.131,ash,9,.177)
        for i in range(6):
            beam((-.151,-.043,.169+.092*i),(.166,-.12,.112+.066*i),.021,m,6)
    for s in [-1,1]:
        rest=s==p or short or j==2
        e=(s*.201,-.061,torso-.254)
        h=(s*.035,-.197,torso+(-.219 if j in [4,5,2] else -.327)) if rest else (s*.213,-.139,torso-.516)
        if j in [8,6] and rest:h=(s*.107,-.154,torso-.103)
        beam((s*.154,0,torso-.033),e,.062,m,8,.051)
        beam(e,h,.049,m,8,.033)
        sphere(*h,.037,.043,.053,m,7,4)
    for k in range(4):
        outline([(-.128,torso-.04-.035*k),(0,torso-.151-.035*k),(.094,torso-.104-.035*k)],-.137,.018,.037,m)
    if j==2:
        sphere(.088,-.183,torso-.309,.101,.102,.102,ash,11,6)
    elif j in [1,7]:
        sphere(.086,-.168,.159,.093,.073,.124,m,9,6)
        for s in [-1,1]:dot(.088+s*.042,-.241,.18,.018,soot)
    elif j==5:
        for k in range(-3,4):line(.016+.021*k,-.161,.139,.447,.008,.015,m)
        for k in [.141,.453]:box(0,-.164,k,.228,.078,.038,m)
    else:
        with frame(p*.076,-.142,torso-(.213 if j in [6,8] else .345),0,.289*p):
            box(0,0,0,.215,.072,.141,ash)
            for s in [-1,1]:box(0,0,s*.066,.23,.084,.017,m)
def doorway():
    # Façade origin at -7.41 from centre. Dark rear recess with five distinct concentric reveals.
    cut(0,5.9,-.18,4.76,1.43,.13,-.018,dark,24)
    opening(0,4.11,.25,4.28,1.22,-.041,.14,oak2,.115,.103,oak,24)
    for s in (-1,1):
        x=s*1.005
        box(x,-.112,1.485,1.966,.13,2.545,oak)
        for i in range(5):
            xx=x+.385*(i-2)
            box(xx,-.187,1.354,.287,.026,1.756,oak2)
            box(xx,-.217,1.354,.225,.047,1.631,oak)
            box(xx,-.201,1.396,.049,.048,1.781,oak2)
            top=3.99-.167*abs(xx)-.152*xx*xx
            opening(xx,.309,2.387,top,.193,-.179,.3,glass,.051,.052,oak,8)
            line(xx,-.215,2.436,top-.147,.019,.022,lead)
            for v in range(1,6):
                if (2.399+.203*v)<top-.083:box(xx,-.215,2.399+.203*v,.267,.03,.021,lead)
        for z in [.405,1.255,2.345]:
            box(x,-.237,z,1.973,.046,.131,oak)
            for i in range(5):dot(x+.382*(i-2),-.267,z,.028,iron)
        line(s*.127,-.301,1.075,1.743,.06,.069,gold)
        for zz in [1.077,1.714]:dot(s*.127,-.298,zz,.058,gold)
        box(s*1.385,-.253,1.831,.287,.013,.415,clear)
        for j,txt in enumerate(('University of Bristol','WILLS MEMORIAL','BUILDING','Queen’s Road','Bristol BS8 1RJ')):
            label(txt,s*1.385,-.268,1.976-j*.06,.025 if j!=1 else .031,iron,max_width=.254,font='Roman')
        box(s*1.385,-.268,1.659,.197,.013,.014,red)
    for i in range(5):
        m=(soot,ash,soot,light,ash)[i]
        opening(0,4.2+.388*i,.062,4.321+.119*i,1.201+.05*i,-.109-i*.152,.152,None,.209,.219,m,24)
    box(0,-.688,-.036,5.877,1.69,.445,grey); box(0,-.687,.249,5.708,1.235,.131,ash)
    box(0,-1.669,-.093,5.917,.454,.373,ash)
    box(0,-1.976,-.287,5.931,.343,.514,soot)
    for z in [.088,.282]:
        box(0,-1.637+z,.102 if z<.109 else .322,5.498,.061,.015,light)
    # Frieze of nine niches and figures below the monumental window.
    course(0,-.742,4.997,6.394,.834)
    box(0,-.472,5.969,6.342,.776,1.817,lime)
    course(0,-.799,5.465,6.378,.424)
    for j in range(18):
        crest((j-8.5)*.34,-1.041,5.494,.103,ash)
    names=['CALLIOPE','THALIA','URANIA','POLYHYMNIA','CLIO','ERATO','EUTERPE','MELPOMENE','TERPSICHORE']
    for j in range(9):
        u=(j-4)*.675
        box(u,-.994,5.216,.554,.298,.282,soot)
        label(names[j],u,-1.164,5.213,.118,light,max_width=.511,font='Roman')
        top=6.924 if j%2 else 7.809
        opening(u,.572,6.019,top-.041,.219,-.883,.385,soot,.055,.263,light,12)
        with frame(u,-1.059,6.093):
            muse(j)
        trill(u,-1.219,top-.218,.568,.355,.047)
        if j%2==0:
            cyl(u,-.974,5.851,.245,.494,ash,8)
            cyl(u,-.979,6.017,.296,.113,light,8)
            pinnacle(u,-1.106,top+.054,.115,.535)
        else:
            cyl(u,-.986,6.01,.139,.143,ash,8,.261)
            pinnacle(u,-1.091,top+.052,.109,.761)
        if j<8:
            line(u+.337,-.981,5.617,7.767,.081,.213,light)
            cyl(u+.337,-1.031,7.829,.099,.194,ash,8,.03)
    for sign in (-1,1):
        x=sign*3.155
        for z0,z1,r,m in [(-.21,.97,.44,grey),(.97,4.85,.344,light),(4.91,6.811,.297,ash)]:
            cyl(x,-.889,(z0+z1)/2,r,z1-z0,m,8)
        for z,r in [(.578,.478),(.855,.468),(.988,.427),(4.947,.445),(6.475,.441),(6.712,.395)]:
            cyl(x,-.889,z,r,.146,light,8)
        pinnacle(x,-.889,6.803,.349,1.375)
        # modest brass wayfinding plaques
        box(sign*4.163,-1.466,1.694,.584,.09,.431,iron)
        box(sign*4.163,-1.531,1.694,.547,.037,.396,gold)
        for j,txt in enumerate(['UNIVERSITY','OF BRISTOL','WILLS MEMORIAL','BUILDING']):
            label(txt,sign*4.163,-1.563,1.812-.078*j,.068,oak2,max_width=.478,font='Roman')
        for a in [-1,1]:
            for q in [-1,1]:dot(sign*4.163+a*.235,-1.565,1.695+q*.157,.012,grey)
def finial():
    # Oatley’s four corner pinnacles terminate in a knopped, foliate stone staff.
    # They are substantially higher than the small simulated crockets on the ribs.
    cyl(0,0,54.71,.198,2.38,stained,8,.108)
    for z,r in [(53.69,.332),(53.87,.214),(54.22,.336),(54.63,.184),(54.95,.288),(55.41,.154),(55.62,.24)]:
        cyl(0,0,z,r,.165,darkwash,8,.803*r)
        cyl(0,0,z+.091,r*.825,.048,ash,8)
    for j in range(4):
        with frame(0,0,0,j*pi/2):
            for z,r in [(54.04,.335),(54.76,.293),(55.47,.245)]:
                beam((0,-.09,z),(0,-r,z+.303),.104,stained,6,.145)
                dot(0,-r,z+.33,.126,stained)
    cyl(0,0,56.08,.174,.6,stained,8,.031)
    dot(0,0,56.273,.087,grey)
def grotesque(x,y,z,scale=1):
    # Corbel heads on the relieving arches and the base of the belfry.
    r=.214*scale
    box(x,y,z,2*r,r*2.1,r*1.65,stained)
    sphere(x,y-r*.93,z,r,r*.77,r*.92,ash,7,4)
    box(x,y-r*1.64,z-.254*r,1.32*r,.34*r,.466*r,darkwash)
    for u in [-.42,.42]:
        dot(x+u*r,y-r*1.57,z+.23*r,r*.21,darkwash)
    beam((x,y-r*1.38,z+.59*r),(x,y-r*1.99,z+.032*r),.17*r,ash,5,.31*r)
    box(x,y-r*1.515,z-.65*r,r*1.54,r*.89,r*.373,ash)
def lancet_hood(x,y,z0,z1,w):
    # Concave gable over the narrow corner panels with a projecting weathering.
    for q in [-1,1]:
        P=[(x+q*w*d,z0+(z1-z0)*v) for d,v in [(.50,0),(.38,.15),(.235,.358),(.101,.662),(0,1)]]
        outline(P,y,.172,.38,stained)
        outline(P,y-.038,.098,.177,light)
        dot(x+q*w*.5,y,z0,.143,stained)
    dot(x,y,z1,.126,stained)
def lower_elevation(side):
    group('WMB 01 • '+('Queen’s Road portal','Park Row face','North return','Museum face')[side])
    if side==0:doorway()
    elif side!=2:
        for k,m in enumerate([ash,light,ash,soot]):
            opening(0,4.561+.26*k,-.69,4.63+.134*k,1.374,-.033-.11*k,.15,oak if not k else None,.154,.161,m,16)
        line(0,-.148,-.64,4.427,.115,.117,oak2)
        for j in range(9):
            line((j-4)*.477,-.091,-.644,4.295-.047*j,.074,.153,oak2)
        course(0,-.433,5.774,6.252,.604)
    if side!=2:
        fan(0,5.693,6.974,21.487,(9,3),glass,.1,True)
        for j in range(3):
            x=(j-1)*2.241
            frieze(x,-.301,21.821,24.711,1.843,4)
            shields(x,-.462,23.014+.137*(j==1),j+(side!=0)*3)
    course(0,-.411,24.809,6.616,1.062)
    for j in range(4):
        x=(j-1.5)*2.147
        grotesque(x,-.948,24.764,.862)
        line(x,-.242,25.074,35.232,.221,.352,ash)
        line(x,-.47,25.074,35.232,.087,.124,light)
        for z in [25.526,29.75,34.561]:
            box(x,-.404,z,.297,.366,.147,light)
            box(x,-.407,z+.146,.214,.298,.081,light)
        pinnacle(x,-.371,34.969,.204,1.287)
    for j in [-1,0,1]:
        x=j*2.147
        ht=36.169-.276*abs(j)
        fan(x,1.512,25.667,ht-.523,(2,2),glass2,.113)
        # Stone stools fall forward to shed water above the shields.
        with frame(x,-.432,25.256,0,0,.526):
            box(0,0,0,1.713,1.01,.232,ash)
        for q in [-1,1]:
            line(x+q*.835,-.281,25.567,ht-1.06,.126,.271,newlycut)
            line(x+q*.968,-.271,25.174,ht-.341,.082,.243,ash)
            trill(x+q*.37,-.337,ht-1.451,.712,.693,.072)
            for a in [.365,.71]:
                diamond(x+q*a,-.471,ht+.39-a*.56,.301,.496,.05)
                line(x+q*a,-.276,ht+.33-a*.72,37.555-abs(x)*.16,.058,.497,newlycut)
        opening(x,1.928,25.323,ht+.019,1.004,-.109,.45,None,.117,.218,light,14)
        for s in [-1,1]:
            for j0 in range(4):
                t=j0*.239
                dot(x+s*(.895-.824*t),-.391,ht-.654+.875*t,.103,ash)
        dot(x,-.373,ht+.094,.161,light)
    # Recessed arch over the three ogees
    for j,m in enumerate([darkwash,stained,light,ash]):
        p=arch(0,6.745+.19*j,34.03,37.719+.129*j,1.515,.23,24)
        outline(p[1:-1],-.632-.144*j,.214,.287,m)
    # Recess infill beneath the upper wall. The pointed rib projects over the three lights.
    for k in range(12):
        a=-3.511+k*.585
        b=a+.587
        def edge(q):
            c=min(abs(q)/3.553,1.0)
            return 36.436+1.707*sqrt(1-c*c)*(1-.217*c)
        front([(a,edge(a)),(b,edge(b)),(b,39.961),(a,39.961)],ash,-.894)
    for q in [-1,1]:
        grotesque(q*1.568,-1.057,38.238,.944)
    grotesque(0,-1.057,38.395)
    for k in range(11):
        x=(k-5)*.596;z=38.048-.802*(abs(x)/3)**1.53
        line(x,-.793,z,39.881,.116,.455,ash)
        trill(x+.279,-1.035,38.958,.55,.614,.059)
        diamond(x+.279,-1.039,38.758,.554,.447,.047)
        if not k%2:crest(x,-1.024,39.713,.185,ash)
    course(0,-.566,40.033,8.023,1.165)
    # Three stepped panels, taller central one below each belfry light.
    box(0,-.831,40.263,7.52,.566,.198,darkwash)
    for k in range(-2,3):
        x=k*1.49
        u=[43.016,42.12,42.592][abs(k)]
        line(x,-.798,40.219,u,1.491,.589,lime)
        frieze(x,-1.162,40.44,u-.159,1.453,3,newlycut)
        box(x,-.828,u,1.604,.738,.108,ash)
        box(x,-.829,u+.083,1.538,.635,.067,light)
        grotesque(x,-1.192,40.048,.976)
        for i in (-1,1):
            diamond(x+i*.526,-1.267,40.097,.35,.261,.075,stained)
    # blind spandrels under the shallow relieving arch
    for k in [-2,-1,0,1,2]:
        x=k*1.066
        h=36.752-.175*abs(k)
        diamond(x,-.477,h-.341,.541,.591,.062)
        crest(x,-.506,h-.345,.139,ash)
def corner(s,t):
    # Large clasping piers, then transition from square to octagonal turret.
    x=s*5.973;y=t*5.656
    group('WMB 02 • Clasping buttresses')
    for b,u,w,d in [(-3.51,24.874,5.622,5.501),(24.873,36.189,5.419,5.303),(36.118,39.746,5.209,5.189)]:
        box(x,y,.5*(b+u),w,d,u-b,lime)
    for z,d,t1,m in [(.531,.222,.953,ash),(1.109,.167,.181,soot),(1.267,.1,.177,light),(2.213,.065,.102,soot),(2.39,.042,.251,ash),(4.215,.074,.263,light),(4.427,.045,.103,soot),(24.561,.069,.113,ash),(24.745,.199,.186,light),(24.876,.151,.104,ash),(36.006,.02,.153,light)]:
        rim(x,y,z,5.65,5.51,d,t1,m)
    for angle,width,depth in [(0 if t<0 else pi,5.62,5.5),(pi/2 if s>0 else -pi/2,5.5,5.62)]:
        with frame(x,y,0,angle):
            for b,u,y0 in [(4.365,24.711,-depth/2-.026),(24.809,35.846,-depth/2+.083)]:
                line(0,y0-.076,b,u,1.528,.184,ash)
                carved_post(0,y0-.217,b,u,1.209,6 if b<10 else 3)
                lancet_hood(0,y0-.345,u-.081,u+1.69,1.773)
                for i in range(3):
                    diamond((i-1)*.397,y0-.288,u+.144,.397,.596,.045)
                    trill((i-1)*.397,y0-.335,u-.292,.401,.377,.048)
                diamond(0,y0-.338,u+.665,.436,.721,.069,ash)
                for q in [-1,1]:
                    line(q*.77,y0-.156,b,u,.088,.14,stained)
                    line(q*.82,y0-.299,b,u,.108,.193,newlycut)
            for sign in [-1,1]:
                line(sign*width*.473,-depth/2-.017,4.431,24.56,.126,.104,ash)
                line(sign*width*.473,-depth/2+.067,24.868,35.992,.118,.099,light)
            box(0,-depth/2+.093,37.451,1.666,.342,3.04,lime)
            for q in [-1,1]:
                line(q*width*.413,-depth/2+.083,36.062,39.46,.094,.244,ash)
                line(q*width*.435,-depth/2+.031,36.062,39.46,.106,.127,newlycut)
            box(0,-depth/2+.044,35.89,width-.182,.258,.121,ash)
            box(0,-depth/2+.071,35.776,width-.247,.142,.052,soot)
            frieze(0,-depth/2-.131,36.989,39.194,1.481,3)
            course(0,-depth/2+.123,39.482,2.13,.473)
    x=s*6.359; y=t*6.204
    with frame(x,y,0):
        if not (s==-1 and t==1):
            control('Wills finial %d %d'%(s,t),0,0,57.335)
        octa(2.475,38.992,39.421,soot)
        octa(2.423,39.155,47.699,lime)
        for z,r,h,m in [(39.267,2.476,.161,ash),(40.035,2.501,.157,light),(44.246,2.457,.197,ash),(47.077,2.511,.155,light),(47.578,2.588,.171,ash),(48.811,2.342,.151,light)]:
            octa(r,z,z+h,m)
        octa(2.175,47.64,48.845,stained)
        octa(2.569,47.266,47.435,darkwash)
        octa(2.649,47.435,47.563,ash)
        for k in range(8):
            with frame(0,0,0,k*pi/4):
                line(.935,-2.231,39.228,47.938,.184,.246,ash)
                carved_post(0,-2.281,39.538,47.226,1.365,3)
                for j in (0,1,2,3,4,5,6,7):
                    if j>2 and j<5:continue
                    dot(.926,-2.451,39.946+j*.948,.159,ash)
                box(0,-2.098,48.202,1.064,.268,1.027,ash)
                cut(0,.737,47.784,48.651,.278,.32,-2.242,darkwash,8)
                trill(0,-2.364,47.951,.722,.728,.081)
                box(0,-2.146,48.778,1.152,.414,.145,newlycut)
                line(-.88,-2.107,47.535,49.12,.155,.184,light)
                line(.91,-2.245,40.014,46.248,.242,.186,stained)
                lancet_hood(.903,-2.351,45.654,47.257,.743)
                for j in range(5):
                    a=43.368+j*.697
                    beam((.919,-2.29,a),(1.029,-2.537,a+.236),.072,ash,6,.164)
                dot(.911,-2.468,47.388,.184,darkwash)
        # The swept caps darken above the band and read in silhouette from the Green.
        capstone=mat('Wills soot crust on swept caps','726451','stone')
        for j,(r1,r2,b,u) in enumerate([(2.216,1.307,48.74,50.51),(1.307,.638,50.51,52.41),(.638,.305,52.41,53.78),(.305,.162,53.78,54.942)]):
            with frame(0,0,0,pi/8):cyl(0,0,(b+u)/2,r1,u-b,capstone,8,r2)
            for k in range(8):
                a=k*pi/4+pi/8
                beam((r1*cos(a),r1*sin(a),b),(r2*cos(a),r2*sin(a),u),.085,stained,6)
        with frame(0,0,.955):finial()
def octa(r,b,t,m):
    prism([(r*cos(pi/8+i*pi/4),r*sin(pi/8+i*pi/4)) for i in range(8)],b,t,m)
def ring8(r,b,t,m,inside=6.816):
    # Do not cap the full polygon above the roof walk. Each piece is an
    # annular wedge so that the hatch is accessible from inside the parapet.
    for k in range(8):
        a=pi/8+k*pi/4
        prism([(d*cos(phi),d*sin(phi)) for d,phi in [(r,a),(r,a+pi/4),(inside,a+pi/4),(inside,a)]],b,t,m)
def bell():
    group('WMB 03 • Great George lantern')
    R=7.288
    octa(R,39.813,61.661,lime)
    for z,r,h,m in [(43.84,7.372,.156,ash),(51.872,7.413,.137,ash),(61.893,7.392,.191,ash),(62.301,7.512,.311,light),(62.638,7.521,.183,soot),(62.861,7.531,.162,light)]:
        (ring8 if z>61.7 else octa)(r,z,z+h,m)
    # The light-coloured flat deck is recessed from the parapet. The EA DSM
    # over the central field contains returns at approximately 107 m AOD.
    deck=mat('Wills pale terrace slabs','A58C77','concrete')
    octa(7.113,61.593,61.735,deck)
    # Cut-back cornice below the open crenellated balustrade.
    ring8(7.652,61.716,61.899,darkwash)
    ring8(7.736,61.899,62.115,stained)
    ring8(7.625,62.098,62.247,ash)
    ring8(7.442,62.205,62.344,darkwash)
    # Each of eight faces has a central pair of dark belfry openings and blind side lights.
    for k in range(8):
        with frame(0,0,0,k*pi/4):
            with frame(0,-R*cos(pi/8),0):
                for j in (-1,0,1):
                    w=1.9 if j==0 else 1.231;x=1.842*j
                    top=59.436-.926*abs(j)
                    opening(x,w+.278,46.728,top+.336,1.496,-.044,.355,soot,.153,.312,ash,16)
                    opening(x,w,46.997,top,1.49,-.083,.424,black if not j else stained,.139,.32,newlycut,16)
                    if j==0:
                        # Dark treads in the recessed paired lights, with the
                        # hood and tracery standing proud of the louvres.
                        for l in range(35):
                            zz=47.153+l*.299
                            box(x,-.109,zz,w-.239,.053,.029,grey)
                    line(x,-.211,46.97,top-.738,.191,.274,light)
                    course(x,-.158,46.876,w+.272,.456,newlycut)
                    box(x,-.202,46.628,w+.132,.307,.198,stained)
                    if j==0:
                        for q in [-1,1]:
                            line(q*.894,-.349,47.044,57.946,.114,.422,light)
                            trill(q*.46,-.421,57.376,.817,1.012,.124)
                            for j0 in range(3):
                                diamond(q*.357,-.412,58.673+.327*j0,.301,.541,.056,ash)
                        for i,m in enumerate([darkwash,light,ash]):
                            path=arch(0,2.37+.137*i,57.927,59.792+.154*i,1.765,.39,14)
                            outline(path[1:-1],-.51-i*.048,.159,.325,m)
                        for q in [-1,1]:
                            for v in [.18,.42,.63,.84]:
                                a=1.312*cos(v*pi/2)
                                h=58.296+1.77*sin(pi*v/2)*(1-.39*abs(cos(pi*v/2)))
                                dot(q*a,-.634,h,.148,ash)
                    for q in [-1,1]:
                        a=x+q*.235*w
                        trill(a,-.26,51.78,.424*w,.702,.109)
                        trill(a,-.279,top-1.732,.437*w,.829,.086)
                    course(x,-.164,52.512,w+.134,.42,ash)
                    diamond(x,-.274,top-.658,.411,.728,.072)
                for q in [-1,1]:
                    line(q*1.098,-.187,42.205,58.078,.277,.377,ash)
                    line(q*1.098,-.402,43.733,58.114,.094,.096,light)
                    for z in [46.792,52.417,57.994]:box(q*1.098,-.227,z,.408,.549,.178,light)
                    line(q*2.69,-.204,42.194,61.691,.29,.493,ash)
                    line(q*2.51,-.37,43.306,61.599,.084,.19,stained)
                    line(q*2.635,-.457,46.924,61.444,.109,.138,newlycut)
                    for i in range(8):
                        z=i*.662+56.548
                        beam((q*2.723,-.377,z),(q*2.897,-.748,z+.24),.113,ash,6,.187)
                        dot(q*2.911,-.749,z+.307,.128,stained)
                    pinnacle(q*1.218,-.413,58.196,.436,2.945)
                    for t in [46.53,52.218,57.81]:
                        box(q*1.119,-.26,t,.412,.539,.112,stained)
                        box(q*1.125,-.35,t+.163,.412,.481,.114,light)
                frieze(0,-.27,59.932,61.836,5.482,10)
                for i in [-2,-1,0,1,2]:
                    grotesque(i*1.174,-.595,61.935,.764 if abs(i)==1 else 1.056)
                    box(i*1.174,-.483,61.63,.246,.411,.19,stained)
                box(0,-.107,62.093,5.762,.511,.144,light)
                box(0,.176,62.438,5.816,.543,1.414,stained)
                box(0,.172,63.134,5.833,.501,.377,ash)
                box(0,.194,63.876,5.621,.219,1.169,darkwash)
                for i in range(12):
                    x=(i-5.5)*.479
                    line(x-.24,.044,63.103,64.342,.093,.367,light)
                    cut(x,.323,63.388,64.067,.207,.274,.037,dark,6)
                    trill(x,-.121,63.768,.408,.493,.074)
                box(0,.156,64.269,5.78,.502,.167,light)
                for idx in (-1,0,1):
                    # Pairs of blind panels on each merlon. Notches are open to sky.
                    x=idx*2.143
                    z=65.458-abs(idx)*.104
                    line(x,.159,64.217,z,1.155,.453,stained)
                    box(x,.154,z,1.224,.562,.144,ash)
                    for j in [-.271,.271]:
                        cut(x+j,.416,64.397,z-.164,.181,.34,-.093,darkwash,8)
                        trill(x+j,-.177,64.409,.451,z-64.537,.072)
                        line(x+j,-.137,64.454,z-.316,.042,.078,light)
                    for q in [-1,1]:
                        line(x+q*.541,-.097,64.259,z-.089,.081,.127,newlycut)
                    diamond(x,-.147,64.306,.475,.633,.092,light)
                if k in (0,1):control('Wills merlon %d'%k,0,.154,65.53)
    # Guard rails protecting the viewing terrace, lightning hardware.
    for k in range(8):
        with frame(0,0,0,k*pi/4):
            for x in [-2.55,-1.285,0,1.285,2.55]:cyl(x,-6.173,63.21,.026,3.004,iron,6)
            box(0,-6.173,64.704,5.17,.044,.052,iron)
    cyl(3.646,5.567,64.431,.029,5.811,iron,7)
    group('WMB 03b • Tower walk and roof hatch')
    # Rectangular hatch, adjacent smaller cover and masonry upstand. The
    # fittings are inferred by shape, without asserting their function.
    cap=mat('Wills hatch curb','777671','metal')
    for j in range(-8,9):
        y=j*.719
        w=min(6.421,9.187-abs(y))
        box(0,y,61.739,2*w,.017,.008,soot)
        for x in range(-4,5):
            a=x*1.454+.716*(j%2)
            if abs(a)<w-.747:box(a,y+.349,61.739,.016,.702,.009,soot)
    box(.001,.714,61.886,1.936,3.283,.306,darkwash)
    for sign in [-1,1]:
        box(.915*sign,.714,62.16,.136,3.326,.438,light)
        box(0,.714+1.561*sign,62.16,1.891,.173,.428,ash)
    box(0,.727,62.109,1.741,3.038,.136,cap)
    for k in range(4):box(0,-.605+.682*k,62.19,1.677,.042,.044,iron)
    box(.651,-1.672,61.901,1.12,1.02,.341,ash)
    box(.651,-1.672,62.095,.941,.894,.054,cap)
    for j in range(3):
        box(1.28,-.447+.636*j,61.966,.582,.496,.477,darkwash)
        box(1.28,-.447+.636*j,62.224,.619,.549,.077,ash)
def tower():
    group('WMB 00 • Tower core')
    box(0,0,17.888,15.316,14.82,43.988,lime)
    for s in [-1,1]:
        for t in [-1,1]:corner(s,t)
    for side in range(4):
        with frame(0,0,0,side*pi/2):
            with frame(0,-(7.41 if side%2==0 else 7.658),0):lower_elevation(side)
    bell()


def roof(x,y,b,t,w,d,axis=1,m=None,hip=False):
    with frame(x,y,b,0 if axis==1 else pi/2):
        a=w*.5; q=d*.5
        if axis!=1:a,q=q,a
        u=q-a*.58 if hip else q
        u=max(u,.24)
        mesh([(-a,-q,0),(a,-q,0),(a,q,0),(-a,q,0),(0,-u,t-b),(0,u,t-b)],[(0,4,5,3),(1,2,5,4),(0,1,4),(3,5,2),(3,2,1,0)],[m or tiles,m or tiles,m or lime,m or lime,m or tiles])
        beam((0,-u,t-b),(0,u,t-b),.097,ash,7)
        for sign in (-1,1):
            beam((a*sign,-q,0),(a*sign,q,0),.133,lead,8)
            if m not in [glass,glass2]:
                for j in range(1,round(a/.384)):
                    f=j/round(a/.384)
                    beam((a*sign*f,-q+.018,(1-f)*(t-b)+.014),(a*sign*f,q-.018,(1-f)*(t-b)+.014),.022,lead,5)
            for end in (-1,1):
                beam((a*sign,q*end,0),(0,u*end,t-b),.135,ash,6)
def chimney(x,y,b,t,n=2):
    for k in range(n):
        a=x+.64*(k-(n-1)*.5)
        box(a,y,(b+t)*.5,.593,1.157,t-b,lime)
        for z,w,h in [(t-.844,.64,.165),(t-.131,.761,.19),(t+.049,.714,.124)]:
            box(a,y,z,w,w+.591,h,ash if z<t else light)
        box(a,y,t+.101,.486,.961,.026,grey)
def rectwin(x,w,b,t,n=3,m=None):
    line(x,-.034,b,t,w,.088,m or tgl)
    for i in range(n+1):
        a=x+w*(i/n-.5)
        line(a,-.134,b,t,.119,.189,light)
        if i<n:
            for j in range(1,6):
                box(a+.5*w/n,-.108,b+(t-b)*j/6,w/n,.042,.082 if j==3 else .032,ash if j==3 else lead)
            line(a+.5*w/n,-.107,b,t,.031,.034,lead)
    box(x,-.128,t,w+.174,.247,.179,ash)
    box(x,-.167,b,w+.194,.361,.157,light)
def butt(x,y,b,t,r=1):
    line(x,y-.23*r,b,t,.916*r,.801*r,lime)
    line(x,y-.583*r,b,t-.361,.562*r,.388*r,ash)
    for z in (b+.81,b+(t-b)*.33,b+.68*(t-b),t-.273):
        box(x,y-.426*r,z,.992*r,.88*r,.179,light)
        box(x,y-.429*r,z-.117,.976*r,.829*r,.058,soot)
    for dx in [-.292*r,.292*r]:
        line(x+dx,y-.709*r,b+.88,t-.311,.061,.136,light)
    dot(x,y-.839*r,t-.578,.147,ash)
def libraryspan(w,n,t,b,skip=(),style=0):
    # Tower's east wing. Large two-storey window over the basement with stone spandrel.
    dx=w/n
    for j in range(n):
        if j in skip:continue
        a=(j+.5)*dx
        if style==1:
            rectwin(a,dx*.67,b+.932,b+3.325,3)
            rectwin(a,dx*.67,b+4.15,b+7.484,3)
            fan(a,dx*.65,b+8.781,t-1.101,(3,2),tgl,.104)
        else:
            rectwin(a,dx*.666,b+.544,b+3.656,4)
            fan(a,dx*.651,b+4.921,t-1.447,(4,4),RAND.choice([glass2,glass,tgl]),.116)
            box(a,-.264,b+4.292,dx*.696,.23,.673,ash)
            for k in range(3):
                diamond(a+dx*(k-1)*.162,-.429,b+4.285,.441,.481,.051,light)
        if j+1<n and j+1 not in skip:
            butt(a+dx*.5,0,b-1.47,t-.054,.91)
            if j%3==0:
                px=a+dx*.5+.519
                cyl(px,-.259,(b+t)*.5,.074,t-b+.044,rusty,9)
                for k in range(8):
                    cyl(px,-.259,b+(t-b)*k/8,.091,.09,iron,9)
    box(w*.5,.208,t-.371,w,.452,1.134,lime)
    course(w*.5,-.142,t,w,.424)
    course(w*.5,-.185,b+3.832,w,.466,ash)
    merlons(w*.5,.032,t+.166,w,n*2,.698,.446)
def angwin(x,y,d,yaw,w,b,t,n=3):
    with frame(x,y,0,yaw):
        rectwin(0,w*.731,b+.996,b+4.217,n)
        fan(0,w*.818,b+5.108,t-1.482,(n,3),glass2,.104)
        course(0,-.086,t-.432,w,.341)
        course(0,-.094,b+4.464,w,.347)
def bay(x,y,w,d,b,t):
    # projecting canted bay with three traceried windows on the quad and gable-end wing
    s=.198*w
    p=[(x-w*.5,y),(x-w*.5+s,y-d),(x+w*.5-s,y-d),(x+w*.5,y)]
    prism(p,b-1.109,t,lime)
    for i,((x0,y0),(x1,y1)) in enumerate(zip(p,p[1:])):
        a=atan2(y1-y0,x1-x0);l=hypot(x1-x0,y1-y0)
        angwin((x0+x1)*.5,(y0+y1)*.5,d,a,l,b,t,3 if i==1 else 2)
        if i!=0:
            with frame(x0,y0,0,.416*(i*2-3)):
                butt(0,0,b-.119,t+.718,.526)
        with frame(x0,y0,0,a):
            merlons(l*.5,0,t,l,2,.412,.382)
def turret(x,y,b,t,r):
    octshape=[(x+r*cos(pi/8+i*pi/4),y+r*sin(pi/8+i*pi/4)) for i in range(8)]
    prism(octshape,b-2,t,lime)
    for z,h,rr,m in [(b+.571,.457,r+.115,ash),(b+4.178,.268,r+.132,ash),(t-1.184,.211,r+.091,ash),(t-.973,.133,r+.151,light),(t,.117,r+.165,light)]:
        prism([(x+rr*cos(pi/8+i*pi/4),y+rr*sin(pi/8+i*pi/4)) for i in range(8)],z,z+h,m)
    for i in range(8):
        with frame(x,y,0,i*pi/4):
            a=-r*cos(pi/8)
            box(0,a,t+.273,r*.416,.379,.473,ash)
            box(0,a,t+.519,r*.446,.406,.075,light)
            line(r*.365,a,b+.397,t-1.211,.093,.141,ash)
            if i%2==0:
                for z in [t-9.987,t-4.731]:
                    opening(0,r*.26,z,z+2.04,.42,a,.255,glass,.129,.127,ash,8)
def build_quad():
    group('WMB 05 • East quadrangle and library')
    box(24.193,21.395,6.824,30.927,16.217,23.171,lime)
    roof(24.322,21.4,17.985,21.5,30.7,15.18,0)
    with frame(8.731,13.279,0):
        libraryspan(30.899,7,18.75,-.958,(3,))
    bay(24.101,13.19,5.702,2.467,-.992,19.128)
    for x in [13.78,34.792]:chimney(x,19.481,19.349,26.413,3)
    # Main five-bay side and east elevation
    box(45.778,11.609,5.525,12.407,35.68,22.689,lime)
    roof(45.778,11.62,16.462,20.439,12.407,35.694)
    with frame(39.562,13.361,0,-pi/2):
        libraryspan(18.295,5,16.82,-3.084)
    with frame(51.994,-4.991,0,pi/2):
        libraryspan(29.408,8,16.857,-3.547,style=1)
    for x in [39.835,51.582]:
        turret(x,-5.739,-3.047,18.451,2.463)
    bay(45.81,-6.198,5.371,2.016,-3.098,16.774)
    with frame(45.781,-6.298,0):
        for sign in [-1,1]:
            outline([(0,20.584),(sign*6.266,16.76)],-.291,.379,.413,ash)
        diamond(0,-.177,19.037,1.168,1.227,.137)
    for j in [4.068,17.162]:chimney(45.78,j,19.616,23.397,3)
    # Smaller tower projecting from rear and link to the mid-century return
    box(45.312,28.951,8.365,15.26,11.16,25.142,lime)
    for x in [38.684,52.93]:
        turret(x,24.57,-.5,22.033,1.981)
    turrety=23.347
    with frame(37.791,turrety,0):
        libraryspan(15.171,3,20.579,-1.055)
    for x in [40.424,48.913]:chimney(x,27.184,20.915,24.619,2)
    # The Council Room's semi-polygonal end and buttresses
    p=[(24.07+7.18*cos(j*pi/8),29.363+6.808*sin(j*pi/8)) for j in range(9)]
    prism(p,-4.62,18.131,lime)
    cyl(24.112,29.476,18.997,7.231,1.808,tiles,16,.842)
    for j,(a,c) in enumerate(zip(p[1:],p)):
        x1,y1=a;x2,y2=c
        with frame(x1,y1,0,atan2(y2-y1,x2-x1)):
            w=hypot(x2-x1,y2-y1)
            butt(0,0,-2.993,18.194,.807)
            rectwin(w/2,w*.59,-1.213,4.109)
            fan(w/2,w*.592,5.465,16.941,(3,3),glass,.107)
            course(w/2,-.111,18.108,w,.386)
            merlons(w/2,0,18.287,w,2,.323,.41)
    group('WMB 06 • North library and east extension')
    box(62.771,40.303,6.558,48.028,14.183,23.478,lime)
    roof(62.766,40.306,17.834,22.746,48.027,14.231,0)
    box(45.299,41.742,7.013,15.298,17.869,23.802,lime)
    with frame(52.964,33.172,0):
        libraryspan(33.867,8,18.15,-2.517,style=1)
    with frame(86.798,47.427,0,pi):
        libraryspan(34.238,8,18.266,.252,style=1)
    for x in [60.051,77.759]:chimney(x,40.297,21.121,24.172,2)
    with frame(86.789,40.228,0,pi/2):
        bay(0,0,11.488,4.251,-2.55,19.314)
    with frame(45.282,50.684,0,pi):
        for x in [-4.81,4.8]:
            for j in [1.025,6.189,11.353]:rectwin(x,2.377,j,j+3.353,3)
        bay(0,0,5.146,1.354,.54,18.905)
def build_hall():
    group('WMB 04 • Stair hall and west screen')
    # Stair hall and lofty central crossing at 76 m AOD
    box(-.031,19.153,10.392,18.197,22.496,29.529,lime)
    roof(-.031,19.212,24.875,31.203,18.191,22.517)
    for s in [-1,1]:
        with frame(9.101*s,19.122,0,pi*.5*s):
            for x in [-8.307,-4.936,-1.564,1.807,5.178,8.547]:
                fan(x,2.096,20.284,24.179,(2,1),glass2,.119)
            for x in [-10.198,-3.256,3.686,10.297]:
                butt(x,0,16.764,25.723,.967)
                box(x,-.211,25.918,1.174,.984,1.419,lime)
                box(x,-.232,26.714,1.261,1.076,.197,light)
            merlons(0,-.065,25.147,22.382,12,.687)
        for y in [13.254,25.695]:chimney(s*5.136,y,24.748,29.682,2)
    box(-15.611,15.637,7.489,14.669,30.722,23.583,lime)
    roof(-15.67,15.652,18.695,21.442,14.64,30.726)
    with frame(-15.685,.201,0):
        for x in [-5.615,5.615]:
            butt(x,0,.298,18.985,1.212)
            chimney(x,-.11,18.767,21.073,1)
        fan(0,8.955,8.261,18.061,(7,2),glass2,.124)
        bay(0,-.106,8.656,1.639,.481,11.446)
        merlons(0,-.154,19.232,14.392,8,.787)
        course(0,-.204,19.112,14.398,.427)
    box(-15.513,-.75,.989,14.828,2.671,5.754,lime)
    with frame(-15.39,-2.105,0):
        for x in [-6.159,2.069,5.021]:fan(x,2.183,1.251,3.723,(3,1),glass,.081)
        box(-1.821,-.681,2.047,4.204,1.627,4.464,lime)
        opening(-1.821,2.689,.442,3.77,.916,-1.496,.133,oak2,.265,.294,ash)
        line(-1.821,-1.569,.562,3.458,.088,.147,oak)
        for x in [-3.141,-.497]:dot(x,-1.76,2.246,.069,gold)
        merlons(-1.821,-1.371,4.038,4.492,3,.268)
        course(0,-.136,3.947,14.898,.398)
        merlons(0,.043,4.109,14.775,9,.22,.369)
    group('WMB 07 • Great Hall, flying buttresses')
    # Great Hall roof ridge ~71 m AOD. Stepped transepts and flying buttresses.
    box(1.615,47.042,8.163,16.048,34.059,24.286,lime)
    roof(1.602,47.061,19.997,25.617,16.083,34.075)
    box(1.591,47.048,4.071,21.668,34.112,15.324,lime)
    for sign in [-1,1]:
        with frame(1.589+10.846*sign,47.046,0,pi/2*sign):
            for i in range(6):
                x=4.998*(i-2.5)
                fan(x,3.251,2.431,10.687,(5,3),tgl,.077)
                with frame(0,2.811,0): fan(x,3.31,12.413,18.995,(4,2),glass,.104)
            course(0,-.132,11.793,34.651,.479)
            merlons(0,.023,11.955,34.041,16,.513)
            merlons(0,2.799,20.011,34.031,16,.402)
            box(0,1.317,11.767,33.882,3.375,.159,tiles)
            for i in range(7):
                x=4.998*(i-3)
                butt(x,-.967,.21,13.831,1.278)
                box(x,-.504,6.626,1.093,1.634,15.641,lime)
                for z,t,m in [(13.718,.956,ash),(14.388,1.069,light)]:
                    with frame(x,.427,z,0,0,atan2(1,1.123)):
                        box(0,0,0,t,6.707,.887 if z<14 else .209,m)
                butt(x,2.872,11.981,20.388,.92)
                pinnacle(x,-1.263,13.984,.486,2.605)
    box(-14.258,47.828,4.603,5.413,28.617,9.568,soot)
    box(-15.599,69.275,9.175,14.835,15.931,16.98,lime)
    box(2.134,70.872,7.901,20.863,14.31,14.373,lime)
    roof(-15.605,69.271,17.283,18.617,14.879,15.993)
    with frame(-15.551,77.315,0,pi):
        for x in [-5.278,-1.704,1.704,5.278]:rectwin(x,2.278,12.891,16.665)
    with frame(2.018,78.015,0,pi):
        for x in [-7.742,-3.986,0,3.986,7.742]:rectwin(x,2.278,11.798,14.028)
        merlons(0,0,15.069,20.853,12,.423)
    with frame(12.554,70.714,0,pi/2):
        for x in [-5.712,-2.212,1.288,4.788]:
            rectwin(x,2.36,7.828,10.461,3)
            rectwin(x,2.36,11.751,13.741,3)
        course(0,-.117,14.619,14.361,.342)
        merlons(0,0,15.049,14.328,8,.416)
    roof(2.071,70.786,15.062,16.107,20.873,14.292,0,tiles)
    roof(45.406,29.046,20.971,22.573,15.151,11.236,0,tiles)


def build():
    global z0
    RAND.seed(1904)
    paints()
    z0=G(0,-8.831)+.056
    with frame(*BASE,z0,A):
        tower()
        build_quad()
        build_hall()
        museum()
        frontage()
    import university_gate
    university_gate.build()
    import merchant
    merchant.build()


def museum_bands(w,t,bal=False):
    for z,h,d,m in [(t-1.127,.827,.114,marble2),(t-1.567,.118,.202,ash),(t-.575,.094,.363,light),(t-.225,.231,.575,ash),(t,.205,.765,marble2),(t+.123,.067,.882,soot)]:
        box(0,-d*.5,z,w+.139,d,h,m)
    n=round(w/.424)
    for j in range(n):box(w*((j+.5)/n-.5),-.339,t-.407,.171,.373,.236,light)
    if bal:
        for ax in [-.445*w,0,.445*w]:
            box(ax,.084,t+.89,1.495,.892,1.348,marble)
            box(ax,.044,t+1.61,1.584,.946,.171,light)
        for i in range(n):
            x=w*((i+.5)/n-.5)
            cyl(x,.109,t+.661,.147,.674,marble2,7,.083)
            cyl(x,.109,t+1.067,.086,.399,ash,7,.149)
        box(0,.109,t+1.316,w,.583,.239,marble2)
    else:
        box(0,.067,t+.716,w,.683,1.163,marble)
        box(0,.065,t+1.362,w,.771,.143,marble2)
def ionic(x,y,b,t,r=.433):
    # paired tapering Ionic columns
    cyl(x,y,(t+b)/2,r*1.21,t-b,marble2,20,r*.989)
    for z,r2,h,m in [(b,.759,.188,ash),(b+.171,.721,.169,light),(b+.341,.594,.189,marble2),(t-.348,.463,.166,ash),(t-.184,.53,.094,ash)]:
        cyl(x,y,z,r2,h,m,20)
    for s in [-1,1]:
        a=x+s*.389
        beam((a,y-.663,t),(a,y+.563,t),.193,marble2,16)
        with frame(a,y-.697,t):
            u=[(cos(i*.462)*(.211-i*.009),sin(i*.462)*(.211-i*.009)) for i in range(21)]
            outline(u,-.053,.042,.079,light)
    box(x,y,t+.242,1.219,1.241,.167,light)
    box(x,y,t+.355,1.391,1.349,.12,ash)
    box(x,y,t+.714,1.207,1.214,.651,marble)
def vault(w,b,t,cap,d,n=19):
    # Genuine pedestrian passage through the porte-cochère
    a=w*.5; h=t-b
    for i in range(n):
        l,r=i*pi/n,(i+1)*pi/n
        xy=[(-a*cos(q),b+h*sin(q)) for q in (l,r)]
        (u,z),(v,p)=xy
        verts=[(x,y,zz) for y in (0,d) for x,zz in [(u,z),(v,p),(v,cap),(u,cap)]]
        mesh(verts,[(0,1,2,3),(4,7,6,5),(4,5,1,0),(2,6,7,3)],[marble,marble,soot,marble])
        de=.774 if i!=n//2 else 1.089
        yy=-.19 if i!=n//2 else -.351
        front([(-a*cos(l+.003),b+h*sin(l+.003)),(-a*cos(r-.003),b+h*sin(r-.003)),(-(a+de)*cos(r-.003),b+(h+de)*sin(r-.003)),(-(a+de)*cos(l+.003),b+(h+de)*sin(l+.003))],RAND.choice(br),yy)
        beam((u,-.066,z),(u,d-.084,z),.036,ash,6)
    for ys in (0,d*.45,d-.149):
        p=arch(0,w,0,t,h,0,22)
        outline(p[1:-1],ys-.192,.135,.26,ash)
    for sign in [-1,1]:
        for z in (.72,1.37,2.092):box(sign*a,d/2,z,.138,d,.089,marble2)
def rust(x,y,w,rows=10):
    for k in range(rows):
        z=.214+.662*k
        n=max(1,round(w/1.046)+k%2)
        for i in range(n):
            dx=w/n
            box(x+dx*(i+.5-n*.5),y,z,dx-.033,.177,.621,RAND.choice(br))
        if k<4:
            box(x,y-.113,z,w-.017,.213,.515,br[1])
def bow():
    for i in range(5):
        a=pi*(i-2)/5
        with frame(1.842*sin(a),-.051-1.842*cos(a),0,a):
            rectwin(0,.892,6.881,9.652,1,glass)
            for k in [0,1,2]:
                box(0,-.142,7.528+k*.654,.839,.067,.073,lead)
            cyl(-.536,-.047,8.288,.129,2.941,marble2,10)
    for z,r,h in [(6.651,2.043,.174),(6.786,1.987,.125),(9.707,2.004,.145),(9.92,2.065,.197)]:
        cyl(0,-.051,z,r,h,marble2,20)
    for i in range(7):
        a=i*pi/14;b=(i+1)*pi/14
        cyl(0,-.054,10+.49*(sin(a)+sin(b)),1.933*cos(a),.98*(sin(b)-sin(a)),ash if i%3 else marble2,24,1.933*cos(b))
    dot(0,-.232,11.209,.187)
def garland(x,y,z,w,h):
    for i in range(21):
        t=i/20
        a=x+w*(t-.5);b=z-h*sin(pi*t)
        dot(a,y,b,.144,ash)
        if i%3==0:crest(a,y-.068,b-.111,.177,marble2)
    for s in [-1,1]:
        crest(x+s*w*.5,y-.034,z,.309,marble2)
        for i in range(4):dot(x+s*w*.5,y,z-.287*i,.115)
def museum():
    group('Museum 01 • Classical entrance portico')
    fz=G(-42.608,-13.158)-z0
    with frame(-42.608,-12.251,fz,A*.014):
        # Broad classical flanks. The entrance carriageway is hollow and open to both sides.
        box(0,27.453,7.151,34.517,40.594,18.201,marble)
        box(0,7.331,5.571,5.531,.508,11.796,dark)
        opening(0,4.849,.224,5.667,2.347,7.053,.024,glass,.117,.159,lead)
        for j in range(6):
            a=(j-2.5)*.765
            line(a,6.979,.221,3.918,.073,.149,lead)
        box(0,6.944,3.237,4.746,.197,.113,iron)
        box(0,3.524,.128,16.317,7.233,.229,grey)
        box(0,-.316,.063,5.784,.827,.139,ash)
        for sign in [-1,1]:
            box(sign*5.448,1.287,-.39,5.347,1.192,1.193,marble)
            box(sign*3.577,.797,-.39,1.611,1.811,1.193,marble)
            box(sign*5.448,6.291,-.39,5.347,1.813,1.193,marble)
            for y,d in [(1.336,1.109),(6.291,1.811)]:
                box(sign*5.448,y,3.031,5.321,d,6.811,marble)
            box(sign*3.557,.841,3.021,1.578,1.693,6.823,marble)
            rust(sign*3.566,-.032,1.479)
            rust(sign*6.206,.772,3.761)
            with frame(8.112*sign,3.574,0,sign*pi/2):
                vault(3.631,2.688,4.765,6.449,5.364,15)
                rust(-.086+2.402*sign,-.031,1.165)
                rust(-.086-2.249*sign,-.032,.783)
        vault(5.563,2.831,5.565,6.454,1.768,21)
        box(0,4.027,10.871,16.241,6.471,9.081,marble)
        box(0,.563,10.983,8.603,1.364,9.253,marble)
        for z,w,h,d,m in [(6.497,16.711,.251,6.909,ash),(6.725,16.477,.192,6.859,light),(15.32,16.752,.214,6.905,light)]:
            box(0,3.898,z,w,d,h,m);box(0,1.557,z,8.828,4.105,h,m)
        for s in [-1,1]:
            for x in [2.77,4.214]:ionic(s*x,-.883,6.836,14.078,.407)
            for x in [6.159,7.35]:
                line(s*x,.544,6.718,14.374,.919,.771,marble2)
                box(s*x,.532,14.342,1.19,1.004,.266,light)
                for dx in [-.334,.334]:dot(s*x+dx,.128,14.122,.152,ash)
            garland(s*5.358,.167,13.759,.977,.506)
            with frame(s*8.128,4.047,0,s*pi/2):
                rectwin(0,2.225,7.784,10.132,2,glass)
                outline([(-1.413,10.363),(0,10.918),(1.413,10.363)],-.162,.219,.272,light)
                garland(0,-.119,13.745,3.046,1.098)
                museum_bands(6.512,16.594,True)
        bow()
        box(0,-.172,11.868,4.779,.208,1.435,marble2)
        lines=('THE GIFT OF','SIR HENRY WILLIAM WILLS BART','TO HIS FELLOW CITIZENS','1904')
        for i,t in enumerate(lines):label(t,0,-.298,12.283-.293*i,.299,grey,max_width=4.558,font='Roman')
        course(0,-.229,12.722,4.863,.379)
        for s in [-1,1]:
            for i in range(3):
                sphere(s*(.811+.246*i),-.318,13.937+i*.112,.222,.171,.558,ash,9,5)
            figure(s*1.557,-.346,12.955,1.697,ash)
        crest(0,-.371,14.817,.571,ash)
        front([(-.621,14.431),(-.537,13.479),(0,13.092),(.527,13.479),(.621,14.431)],soot,-.572)
        for i in range(5):line((i-2)*.195,-.617,13.552,13.93+(i%2)*.279,.112,.133,marble2)
        with frame(0,.769,0):museum_bands(16.298,16.585,True)
        # Open pediment and seated arts figures
        for s in [-1,1]:
            box(3.727*s,-.81,15.559,2.825,1.995,.387,ash)
            outline([(0,17.892),(s*5.483,15.679)],-1.871,.322,2.018,marble2)
            outline([(0,18.114),(s*5.516,15.892)],-1.947,.157,2.158,ash)
            for j in range(8):box(s*(2.569+j*.342),-1.434,15.351,.167,.869,.197,light)
        box(0,1.699,17.386,7.754,3.741,1.511,ash)
        box(0,1.661,18.135,8.093,4.231,.213,marble2)
        for j in [-1,0,1]:
            with frame(j*1.862,.038,18.234,pi*.25*j):
                box(0,0,.129,1.542,1.217,.247,marble2)
                figure(0,0,.155,2.387 if j else 2.979,patina)
                for q in [-1,1]:sphere(q*.313,-.454,1.037,.21,.411,.208,patina,9,6)
        cyl(0,1.124,21.351,.057,4.482,marble2,8)
        group('Museum 02 • Gallery range')
        for side in [-1,1]:
            with frame(side*12.607,7.129,0):
                museum_bands(9.331,15.693)
                opening(0,6.279,1.769,8.881,3.073,-.015,0,glass,.255,.258,ash,24)
                opening(0,6.872,1.746,9.179,3.367,-.012,0,None,.221,.296,light,24)
                for i in range(-2,3):
                    line(1.045*i,-.181,1.776,5.808+sqrt(3.07**2-(i*1.045)**2),.108,.226,ash)
                for j in range(6):box(0,-.122,2.416+j*.624,6.199,.115,.074,lead)
                for j in range(9):
                    a=j*pi/8;beam((0,-.139,5.811),(3.079*cos(a),-.139,5.811+3.079*sin(a)),.057,lead,6)
                garland(0,-.162,12.746,3.054,1.012)
                course(0,-.105,1.583,9.195,.417)
                for j in range(22):
                    box(side*4.206,-.061,.211+j*.647,1.119 if j%2 else .743,.198,.619,br[j%3])
            # banner against each flank
            x=side*8.984
            cyl(x,.52,4.552,.072,9.341,iron,8)
            box(x,.462,6.949,1.13,.081,4.448,clear)
            box(x,.427,5.038,1.127,.101,.751,red)
            for i,t in enumerate(['BRISTOL','MUSEUM','& ART','GALLERY']):label(t,x,.371,7.408-.228*i,.235,iron,max_width=1.051,font='Sans')
            for z in [4.639,9.259]:box(x,.46,z,1.365,.144,.088,iron)
            box(5.751*side,.54,1.735,1.871,.292,.991,iron); box(5.751*side,.385,1.742,1.755,.068,.867,clear)
            label('BRISTOL',5.751*side,.303,1.881,.329,iron,max_width=1.602,font='Sans')
            label('MUSEUM',5.751*side,.303,1.602,.335,iron,max_width=1.602,font='Sans')
        # Short return on the east gallery, visible beyond the tower over Park St.
        # The long wall is largely blind above small arched basement windows.
        group('Museum 03 · East return and roof lanterns')
        with frame(17.263,7.161,0,pi/2):
            with frame(1.747,0,0):
                museum_bands(3.492,15.693)
            box(1.769,-.053,8.229,3.461,.179,13.397,marble2)
            for i in range(21):
                z=6.817+i*.333
                box(.469,-.175,z,.817+.303*(i%2),.179,.318,br[(i+1)%4])
            rust(.628,-.127,1.22)
            course(1.741,-.264,6.744,3.477,.44,marble2)
            course(1.741,-.256,6.364,3.491,.426,ash)
            course(10.611,-.063,2.319,21.178,.178,ash)
            for z,h,d,m in [(15.786,.175,.131,ash),(16.512,1.31,.193,marble),(17.24,.161,.339,ash),(17.367,.076,.417,grey)]:
                box(20.361,0,z,40.707,d,h,m)
            for i in range(6):
                x=5.572+3.318*i
                opening(x,1.759,4.267,7.927,.881,-.012,.008,glass,.229,.199,ash,14)
                opening(x,1.462,4.373,7.722,.743,-.055,.011,None,.094,.218,marble2,14)
                line(x,-.183,4.359,7.666,.168,.186,marble2)
                for z,h,m in [(5.696,.074,lead),(6.854,.177,marble2),(4.309,.186,ash)]:
                    box(x,-.179,z,1.607,.214,h,m)
                box(x,-.142,7.943,.291,.383,.313,light)
                if i<4:rectwin(x,1.457,.434,1.855,2,glass2)
            for x in [3.341,11.318,18.026]:
                cyl(x,-.207,7.927,.068,15.684,rusty,9)
                for j in range(6):
                    cyl(x,-.207,1.129+j*2.391,.092,.109,iron,9)
                box(x,-.199,15.452,.293,.223,.413,stained)
            # Short setback between the retaining wall and the museum.
            box(3.387,-1.598,2.174,.571,3.195,5.066,marble)
            box(3.387,-1.598,4.817,.672,3.274,.229,marble2)
            box(3.387,-1.598,4.663,.619,3.277,.091,ash)
        # Twin rooflights and museum storage volume
        for x in [-7.811,7.811]:
            roof(x,27.573,16.254,20.254,11.867,37.841,1,glass2)
            for s in [-1,1]:
                for k in range(29):
                    beam((x+s*5.949,8.647+1.347*k,16.316),(x,8.647+1.347*k,20.315),.074,lead,6)
        box(1.396,57.369,7.55,36.548,20.846,18.796,marble)
        box(4.387,78.147,11.977,30.946,20.45,19.029,marble)
        roof(4.387,82.117,21.536,24.317,30.931,12.258,0,tiles)
        for x in [-8.113,5.052,15.247]:roof(x,57.418,16.781,19.161,6.786,18.761,1,glass)
        with frame(-17.204,27.53,0,-pi/2):
            museum_bands(40.629,15.693)
            for i in range(8):
                x=(i-3.5)*4.78
                rectwin(x,2.851,6.434,10.613,4)
                rectwin(x,2.623,2.017,4.127,4)
        p=[(-42.634,50.213),(-35.91,77.628),(-17.56,73.848),(-16.657,46.641),(-25.722,46.659)]
        prism(p,-.193,21.283,marble)
        for j in [0,1,3,4]:
            a,b=p[j];c,d=p[(j+1)%len(p)];L=hypot(c-a,d-b)
            with frame(c,d,0,atan2(b-d,a-c)):
                course(L/2,-.171,20.967,L,.454)
                for k in range(int(L/4)):
                    rectwin((k+.5)*L/int(L/4),2.36,12.812,17.345,3)
def lamp(x,y,b):
    for z,h,r,r2 in [(.137,.274,.223,.224),(.561,.679,.162,.134),(.972,.169,.193,.167),(2.816,3.577,.079,.057),(4.513,.255,.174,.159)]:
        cyl(x,y,b+z,r,h,iron,10,r2)
    cyl(x,y,b+4.874,.217,.582,warm,6,.329)
    cyl(x,y,b+5.192,.386,.148,iron,6,.215)
    cyl(x,y,b+5.302,.215,.171,iron,6,.021)
    for i in range(6):
        a=i*pi/3;beam((x+.226*cos(a),y+.226*sin(a),b+4.576),(x+.335*cos(a),y+.335*sin(a),b+5.174),.022,iron,6)
    dot(x,y,b+5.447,.056,iron)
def frontage():
    group('Queen’s Road • Forecourt walls and lamps')
    # Sloped, capped walls are split into stepped lengths at changes of grade.
    for x0,x1,y in [(-25.259,-20.363,-8.136),(-14.287,-8.554,-8.136),(8.744,20.211,-10.758),(25.092,36.142,-10.758),(39.11,48.948,-9.747)]:
        n=ceil((x1-x0)/2.777)
        for j in range(n):
            w=(x1-x0)/n;x=x0+w*(j+.5);b=G(x,y)-z0
            box(x,y,b+.167,w,.551,1.326,lime)
            box(x,y,b+.821,w,.663,.143,ash)
            box(x,y,b+.922,w,.727,.099,light)
            box(x-w*.5,y,b+.55,.446,.617,1.223,lime)
            box(x-w*.5,y,b+1.116,.497,.71,.069,light)
        for x in (x0,x1):
            b=G(x,y)-z0
            box(x,y,b+.416,.654,.738,1.547,lime)
            box(x,y,b+1.201,.784,.827,.131,ash)
    for x,y in [(-20.351,-8.126),(-14.282,-8.126),(20.212,-10.783),(25.092,-10.761)]:
        lamp(x,y,G(x,y)-z0+1.236)
    for x,y in [(17.73,2.31),(17.39,-3.77),(30.04,3.08),(29.8,-4.44)]:
        b=G(x,y)-z0
        for dy in [-.696,.696]:box(x,y+dy,b+.189,.376,.264,.588,grey)
        for dx in [-.219,-.073,.073,.219]:box(x+dx,y,b+.503,.135,2.061,.088,ash)
    for x,y in [(37.706,-8.388),(-11.628,-7.726)]:
        b=G(x,y)-z0
        box(x,y,b+1.103,1.556,.297,2.303,iron)
        box(x,y-.166,b+1.744,1.525,.077,.913,red)
        label('University of',x,y-.211,b+1.973,.159,clear,max_width=1.305,font='Roman')
        label('BRISTOL',x,y-.213,b+1.759,.274,clear,max_width=1.286,font='Roman')
        label('Wills Memorial Building',x,y-.215,b+1.469,.145,clear,max_width=1.381,font='Narrow')
