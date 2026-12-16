"""The 1904 corner pavilion. Floor plan from the map, external bays and
roof lights informed by Historic England 1423532, and the later cafe fascia.
"""
from north_fabric import *
from north_street import along
from triangle_joinery import here,strand
from campus_masonry import courses,soot,rainpipe,split,crust
ID=293911161
LIME=colours('Woodland / banded ashlar','C4B299 C7B79E C9B699 B5A38A BBA890 BFAE93 C8B8A4 CABBA3 BBAA94','stone.portland')
BASE=colours('Woodland / rustication','938775 978A74 A89A85 A49883 918573','stone.ashlar')
wash=m('Woodland / mouldings','C2B69F','stone.coping')
stone=m('Woodland / Portland cornice','D3C4AA','stone.portland')
lamp=m('Woodland / lantern','758986','window')
E=48.84
TOP=48.143
def pilaster(x,z,y,r):
    H=TOP-z
    colour=r.choice(LIME)
    bar(x,y,(z+TOP)*.5,.227,.172,H,colour)
    for u in (-.071,-.034,0,.034,.071):bar(x+u,y-.09,(z+TOP)*.5,.016,.013,H-.227,BASE[3])
    for dh,w,h,m0 in [(0,.292,.073,LIME[7]),(.092,.283,.103,stone),(.171,.241,.053,wash),
                       (H-.181,.261,.06,BASE[2]),(H-.123,.298,.079,stone),(H-.021,.341,.115,stone)]:
        bar(x,y-.021,z+dh,w,.224,h,m0)
    for sign in (-1,1):
        for t,s,p in [(.069,0,stone),(.041,-.023,wash),(.019,-.042,LIME[0])]:
            beam((x+.098*sign,y-.152,TOP-.132),(x+.098*sign,y-.189+s,TOP-.132),t,p,11)
def light(x,z,w,h,r,n):
    recess(x,w,z,z+h,.176,LIME[6],r.choice(pane))
    dw=w/n
    for j in range(n):
        X=x+dw*(j+.5-n*.5)
        if j:bar(X-dw/2,.057,z+h*.5,.067,.142,h,paper)
        bar(X,.082,z+h-.501,dw,.103,.069,paper)
        for S in (-1,1):bar(X+.165*S*dw,.081,z+h-.253,.018,.04,.437,paper)
        bar(X,.069,z+h-.247,dw,.047,.025,paper)
        if n==3:
            bar(X,.123,z+.615,dw-.042,.016,1.026,shelf[(j+5)%7])
            for k in range(5):bar(X,.102,z+.169+k*.196,dw,.035,.019,hue)
    for i in (-1,1):
        bar(x+i*w*.5,.066,z+h*.5,.086,.124,h+.053,white)
        bar(x,-.038,z+(i+1)*h*.5,w+.213,.176,.119,stone)
        bar(x,-.088,z+(i+1)*h*.5-.057,w+.272,.193,.056,wash)
    # Rusticated lead voussoirs radiating from the flat head.
    for j in range(7):
        y=z+h+.049
        a=x+w*(j/7-.5);b=x+w*((j+1)/7-.5)
        t=.28 if j!=3 else .37
        face([(a+.004,-.089,y),(b-.004,-.089,y),(x+(b-x)*1.182-.004,-.089,y+t),(x+(a-x)*1.182+.004,-.089,y+t)],r.choice(LIME))
    bar(x,-.081,z+h+.209,.187,.126,.355,stone)
hue=m('Woodland / cafe laths','CEC8BA','paint')
def pediment(w,g):
    b=w/2
    H=1.043
    face([(-.11,-.061,g),(w+.11,-.061,g),(b,-.061,g+H)],wash)
    face([(-.11,-.061,g),(b,-.061,g+H),(b,.245,g+H),(-.11,.245,g)],lead)
    face([(b,-.061,g+H),(w+.11,-.061,g),(w+.11,.245,g),(b,.245,g+H)],lead)
    face([(-.11,.245,g),(b,.245,g+H),(w+.11,.245,g)],LIME[5])
    for X in (-.199,w+.199):
        for y,h,t,col in [(-.086,.084,.147,stone),(-.123,.191,.057,wash),(-.152,.234,.097,stone),(-.093,.309,.033,lead)]:
            along((X,y,g+h),(b,y,g+H+h),.28,t,col)
    for rad,d,mat0 in [(.364,.144,BASE[3]),(.337,.181,stone),(.278,.204,wash),(.241,.217,LIME[6])]:
        beam((b,-d+.084,g+.456),(b,-d,g+.456),rad,mat0,24)
    label('1904',b,-.221,g+.459,.148,BASE[0],0,.403,'Sans')
    for j in (-1,1):
        strand([(b+j*(.337+.571*q),-.113,g+.198+.176*sin(q*pi))for q in np.linspace(0,1,13)],.038,stone)
def sillwork(w,z,ground,r,limit=TOP):
    # Articulated wall joints are cut off at real opening returns.
    n=max(1,round((limit-z)/.346))
    for k in range(n):
        H=z+k*(limit-z)/n;K=H+(limit-z)/n
        X=0.;q=0
        while X<w-.008:
            u=r.uniform(.698,1.183)
            if not q and k%2:u*=.51
            if w-X<u+.318:u=w-X
            split(X+.002,X+u-.002,.016,H+.008,K-.008,.023,r.choice(BASE if H<ground+.763 else LIME),r)
            X+=u;q+=1
def bay(k,w,low,grade,r):
    threshold=45.546 if k==1 else 45.138 if k in (2,3,4,5) else 44.905
    z=threshold+1.017
    bottom=min(low,grade-.987)
    w0=w*.5
    typ=k in (1,3,5,7,8)
    hs=[]
    if k==7:
        for j in range(3):hs.append((w*(j+.5)/3,1.583,z,1.801,3))
    if k==3:hs.append((w0,1.927,z+.019,1.816,4))
    if k==5:hs.append((w0,.556,z+.014,1.817,1))
    entry=k in (1,8)
    if entry:hs.append((w0,min(1.176,w-.193),threshold,min(2.612,TOP-threshold-.046),1))
    a=0
    for x,W,b,H,n in hs+[(w,0,TOP,0,1)]:
        if x-W*.5-a>.012:
            width=x-W*.5-a
            with frame(a,0,0):
                skin(0,width,bottom,TOP,BASE[0],.035)
                sillwork(width,bottom,threshold,r)
        if W:
            skin(x-W*.5,x+W*.5,bottom,b,BASE[0])
            skin(x-W*.5,x+W*.5,b+H,TOP,r.choice(LIME))
            if not entry:
                with frame(x-W/2,0,0):sillwork(W,bottom,b,r,b)
                light(x,b,W,H,r,n)
            else:
                recess(x,W,b,b+H,.225,stone,dark)
                for t in (-1,1):
                    bar(x+W*.25*t,.164,b+1.097,W*.466,.094,2.195,shop[7])
                    bar(x+W*.25*t,.094,b+1.303,W*.35,.046,1.366,pane[2])
                    bar(x+.107*t,.016,b+1.114,.03,.055,.351,brass)
                mould(x,-.121,b+2.16,W*.49,.446,.148,.201,stone,18)
                arch_fill(x,.066,b+2.16,W*.49,.451,pane[3],17)
                for theta in np.linspace(.067,pi-.067,9):
                    beam((x,.041,b+2.173),(x+.486*W*cos(theta),.041,b+2.169+.422*sin(theta)),.012,white,5)
                h=max(.051,b-here(x,-.856))
                for j in range(3):
                    t=b-j*h/3
                    box(x,-.18-j*.29,t-.371,w+.036,.337,.744,r.choice(courses))
        a=x+W*.5
    if k==7:
        for x in (w*.043,w/3,2*w/3,w*.957):pilaster(x,z-.025,-.092,r)
    elif typ and k!=5:
        for x in (.092,w-.092):pilaster(x,threshold+.038 if entry else z-.036,-.061,r)
    if not entry:
        for height,wid,H0,mat0 in ((threshold+.079,.248,.155,BASE[2]),(z-.137,.242,.144,stone),(z-.242,.182,.068,wash)):
            bar(w0,-.02,height,w+.032,wid,H0,mat0)
    for h,d,H,mat0 in ((TOP+.019,.233,.147,stone),(TOP+.106,.307,.037,wash),(TOP+.265,.243,.307,LIME[4]),
                       (TOP+.443,.316,.058,stone),(TOP+.518,.376,.092,wash),(TOP+.612,.412,.094,stone),(TOP+.682,.457,.046,lead)):
        bar(w0,-.029,h,w+.164,d,H,mat0)
    if k==7:
        pediment(w,E-.015)
        label('T H E   C L O A K R O O M',w0,-.154,TOP+.263,.209,iron,0,4.397,'Sans')
    if k==3:
        arch_fill(w0,-.096,E-.081,w*.515,.833,wash,22)
        for wid,H in ((.1,.831),(.12,.695)):mould(w0,-.141,E-.084,w*.497,H,wid,.176,stone,21)
    if k in (2,6,9):
        rainpipe(.243,-.269,grade-.21,E+.014,r,False)
def build(p,r):
    q=p['parts'][0]
    # The recorded paved floor is significantly higher along the back.
    for k,f in enumerate(q['walls']):
        a,b,x,y=f[:4];w=hypot(x-a,y-b)
        with frame(a,b,0,atan2(y-b,x-a)):bay(k,w,f[4],f[6],r)
    for f in q['roof']:face([(x,y,E-.008)for x,y,z in f],felt[1])
    for x,y,L,W in [(-198.77,116.334,4.8,1.456),(-198.929,120.481,3.061,1.377)]:
        with frame(x,y,E,-.664):
            box(0,0,.076,L+.077,W+.063,.261,lead)
            for sign in (-1,1):
                a=sign*W*.5
                face([(-L*.5,a,.189),(L*.5,a,.189),(L*.5,0,.798),(-L*.5,0,.798)],lamp)
                for X in np.linspace(-L*.5,L*.5,8):beam((X,a,.189),(X,0,.798),.017,FRAME0,6)
                A=sign*L*.5
                face([(A,-W*.5,.177),(A,W*.5,.177),(A,0,.795)],FRAME0)
            beam((-L*.5,0,.812),(L*.5,0,.812),.049,FRAME0)
FRAME0=m('Woodland / cafe roof lights','AAB1A9','metal')
