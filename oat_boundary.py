"""Stepped garden masonry, main access and the yard fence.
All low brickwork has physical beds on the road side and a second,
closed face on the uphill side. The two street entrances are distinct.
"""
from oat_entrance import *
from oat_axis import GARDEN as LINE
from lodge_axis import FENCE
from north_gardens import GARDEN
from oat_house import grey,peel,hpaint
from oat_service import nut

hedgefoot=colours('43 / damp foot','474335 45402B 4B4636 5A5045 41372F 3B392C','brick.oat.face')
brown=colours('43 / working wall','874D37 784034 7C4938 754333 774B3A 86543E 815146 8C4B3C 865445 824732','brick.oat.face')
washed=colours('43 / lime haze','B49987 977C6A 9C8472 A19287 B4A08B','brick.oat.face')
pale=colours('43 / new joint','AB9984 A29483 8D7B69','brick.oat.mortar')
down=colours('43 / runnel','50463C 656252 404134 4C4837 4B4B42','stone.coping')
wood=colours('43 / feather-edge boards','806751 795D43 796044 7B6855 83664F 675541 725A41 6D5944 806149 846B54','wood')
red=m('43 / header','9D2136','paint')
SIGN=m('43 / campus lettering','424746','iron')
NPIER=FENCE[1]
SPIER=pt(-34.887,11.341)
GATE43=Edge(NPIER,SPIER)
FRONT=[SPIER]+[pt(*p) for p in LINE[12:5:-1]]
def split(e,pitch=4.18):
    n=max(1,round(e.w/pitch))
    for i in range(n):
        yield Edge(e.point(e.w*i/n,0.),e.point(e.w*(i+1)/n,0.))
def mainwall():
    for a,b in zip(FRONT,FRONT[1:]):
        yield from split(Edge(a,b))
def fields(E):
    xx=[e*E.w/7 for e in range(8)]
    foot=[floor_z(*E.point(x,.561))for x in xx]
    high=[floor_z(*E.point(x,-.343))for x in xx]
    m=local(*E.point(E.w/2,0.))[0]
    cap=max(max(high)+(.182 if m<-16.2 else .162),max(foot)+(.412 if m<-8. else 1.738))
    if m>53.:cap=max(max(high)+.139,max(foot)+1.34)
    return min(foot)-.201,round(cap/.076)*.076,m
def relieving(x,h,r):
    bar(x,-.225,h,.123,.046,.087,void)
    for i in (-1,0,1):
        bar(x+.033*i,-.251,h,.009,.018,.081,iron)
    for t in (h-.043,h+.045):
        bar(x,-.249,t,.128,.016,.009,strap)
    for i in range(r.randint(4,10)):
        u=x+r.uniform(-.063,.063);z=h-.058
        face([(u,-.224,z),(u+.013,-.224,z),(u+.009,-.225,z-r.uniform(.065,.291))],r.choice(down))
def age(E,z,Z,r,boards=False):
    # Blanching builds horizontally at a bed and drops from only a
    # couple of open coping joints. Coursing continues through steps.
    w=E.w
    start=floor(z/.076)*.076
    spill=r.uniform(.36,w-.22)
    wide=r.uniform(.16,.67);bleach=r.randrange(5)
    offset=r.random()
    for j in range(round((Z-start)/.076)):
        h=start+j*.076
        if h>=Z-.012:break
        H=min(h+.076,Z)
        dx=.114 if j%8==4 or j==round((Z-start)/.076)-1 else .228
        x=-dx*((offset+(j%2)*.5)%1.)
        while x<w-.006:
            end=min(x+dx,w)
            if end-max(x,0)>.022:
                X=x+.5*dx
                foot=floor_z(*E.point(X,.504))
                level=h-foot
                q=abs(spill-X)+r.uniform(-.098,.089)
                colour=brown
                if r.random()<.132:colour=plums
                if r.random()<.056:colour=pales
                if h<foot+.098+r.uniform(-.028,.075) or h>Z-.212 and r.random()<.371:
                    colour=hedgefoot
                elif q<wide and h>Z-.121-.81*(wide-q) and r.random()<.62:colour=plums
                elif (abs(level-.59-.144*sin(X*2.4))<r.uniform(.09,.301)
                    and bleach<2 and abs(X-spill)<wide+.249 and r.random()<.7):
                    colour=washed if r.random()<.37 else salts
                elif sin(X*2+h*4.948)+cos(.696*X+2.34*h)>1.712+r.random()*.21:colour=salts
                if level>-.164:
                    unit(max(x,0.)+.0038,end-.0043,h+.0041,H-.0039,r,r.choice(colour),-.213,.0045)
            x+=dx
def coping(E,z,Z,r,boards):
    # Core with both faces and a slightly narrower back leaf. The
    # last few cm of the top bed protect against water tracking behind.
    w=E.w
    box(w*.5,.021,(z+Z)/2,w+.003,.411,Z-z,r.choice(bond))
    bar(w*.5,-.197,(z+Z)/2,w+.002,.032,Z-z,r.choice(lime))
    age(E,z,Z,r,boards)
    course_stone(-.011,w+.009,-.243,Z-.004,.056,r,down,.611,.241)
    course_stone(-.019,w+.018,-.283,Z+.046,.099,r,stock,.917,.266,.014)
    if boards:return
    for j in range(2):
        x=r.uniform(.101,w-.132);width=r.uniform(.011,.046)
        for i in range(14):
            u=x+r.uniform(-.024,.025)
            z1=Z-.045-r.random()*.023
            face([(u,-.226,z1),(u+width*r.uniform(.21,.78),-.226,z1),
                  (u+r.uniform(-.005,.005),-.226,z1-r.uniform(.045,.352))],r.choice(down))
def spindles(w,Z,r,h=.834):
    z=Z+.143
    n=ceil(w/1.645)
    for i in range(n):
        x=w*i/n;X=w*(i+1)/n
        for h1 in (.069,h-.156,h-.066):
            box((x+X)*.5,.024,z+h1,X-x,.033,.027,r.choice((strap,iron,iron)))
        k=max(3,round((X-x)/.11))
        for j in range(k):
            u=x+(X-x)*j/k;c=iron if j else strap
            if not j:
                cyl(u,.024,z+h*.5,.029,h+.12,c,8)
                cyl(u,.024,z+.057,.046,.113,c,8)
                sphere(u,.024,z+h+.064,.043,.043,.053,iron,8,4)
            else:
                box(u,.024,z+h*.5,.018,.019,h-.028,c)
                cyl(u,.024,z+h+.016,.023,.072,c,5,.005)
def fence(r):
    setgroup(GARDEN,'1 University Walk / timber yard enclosure')
    for a,b in zip(LINE[:2],LINE[1:3]):
        for E in split(edge(b,a),2.171):
            w=E.w
            t=[floor_z(*E.point(x,.44)) for x in (0,w*.5,w)]
            z=min(t)-1.173;Z=round((max(t)+.456)/.076)*.076
            with frame(*E.place()):
                coping(E,z,Z,r,True)
                for h in (.231,.93,1.532):
                    box(w*.5,.058,Z+h,w,.058,.094,r.choice(wood))
                for x in (.012,w-.01):
                    box(x,.054,Z+.836,.085,.144,1.611,r.choice(wood))
                    box(x,.061,Z+1.655,.107,.181,.046,r.choice(pearl))
                n=round(w/.131);pitch=w/n
                for i in range(n):
                    u=(i+.5)*pitch
                    h=r.uniform(1.588,1.626)
                    box(u,.004,Z+.066+h*.5,pitch-.002,.026,h,r.choice(wood),r.uniform(.021,.069))
                    for v in (.225,1.532):
                        sphere(u,-.012,Z+v,.005,.004,.005,strap,6,4)
                    for j in range(r.randint(2,7)):
                        x=u+r.uniform(-.048,.048)
                        face([(x,-.016,Z+.144),(x+.012,-.016,Z+.144),
                              (x+.005,-.016,Z+r.uniform(.211,.427))],r.choice(down))
                box(w*.5,.009,Z+1.692,w+.027,.109,.045,r.choice(nut))
                if r.random()<.31:relieving(w*.34,Z-.208,r)
def sign(x,y,z):
    box(x,y,z,.853,.046,.977,pearl[0])
    bar(x,y-.029,z+.379,.856,.019,.23,red)
    label('UNIVERSITY OF BRISTOL',x,y-.043,z+.392,.056,white,0.,.749,'Serif')
    label('43',x-.16,y-.028,z+.065,.262,SIGN,0.,.343,'Sans')
    label('Woodland Road',x,y-.028,z-.099,.089,SIGN,0.,.767,'Sans')
    label('Department of Archaeology',x,y-.028,z-.291,.047,SIGN,0.,.741,'Sans')
    label('and Anthropology',x-.095,y-.028,z-.355,.047,SIGN,0.,.533,'Sans')
    for a in (-.394,.394):
        for b in (-.457,.457):sphere(x+a,y-.04,z+b,.009,.007,.009,strap)
def pier(x,z,r,light=False):
    for i in range(4):
        with frame(x,0,0,i*pi*.5):
            with frame(-.35,-.35,0):
                wall(.701,z-.387,z+2.161,[],r,phys=z+2.161,pal=brown,deep=.357,weather=True)
    box(x,0.,z+.146,.771,.776,.311,r.choice(ash))
    box(x,0.,z+1.879,.787,.784,.086,r.choice(stock))
    box(x,0.,z+2.187,.834,.836,.121,r.choice(tooled))
    box(x,0.,z+2.28,.876,.874,.071,r.choice(stock))
    if light:
        for dz,w,t,c in [(2.322,.257,.069,iron),(2.441,.11,.182,strap),
                         (2.548,.314,.068,iron),(2.71,.247,.291,white),(2.903,.366,.053,iron)]:
            box(x,0,z+dz,w,w,t,c)
        for a in (-.131,.131):
            for b in (-.131,.131):
                box(x+a,b,z+2.737,.027,.027,.317,iron)
        cyl(x,0,z+3.003,.258,.16,iron,4,.058)
        sphere(x,0,z+3.124,.036,.036,.073,iron)
def gateway(r):
    setgroup(GARDEN,'43 Woodland Road / driveway and iron gates')
    E=GATE43;w=E.w
    with frame(*E.place()):
        for j,x in enumerate((0.,w)):
            z=floor_z(*E.point(x,.537))
            pier(x,z,r,j==0)
            side=1 if not j else -1
            with frame(x+side*.386,.279,0,radians(94 if not j else 86)):
                for h in (.224,.423,1.419,1.713):
                    box(.971,0,z+h,1.972,.056,.042,iron)
                for k in range(18):
                    t=1.948*k/17
                    box(t,0,z+.977,.024,.029,1.582,iron)
                    cyl(t,0,z+1.819,.027,.088,iron,5,.004)
                    if k in (0,17):box(t,.012,z+.951,.055,.069,1.722,strap)
                    if k%2:hoop(t-.059,0,z+1.572,.093,.115,.014,.034,iron,N=13)
                for h in (.363,1.668):
                    box(.018,-.077,z+h,.089,.211,.071,strap)
        sign(-.398,-.393,71.071)
        box(-.619,-.297,70.427,.047,.049,1.557,strap)
def build():
    r=Random(671399)
    setgroup(GARDEN,'43 Woodland Road / stepped brick garden wall')
    for i,E in enumerate(mainwall()):
        z,Z,s=fields(E)
        with frame(*E.place()):
            coping(E,z,Z,r,False)
            if s<21.866:spindles(E.w,Z,r,.986 if s<-11.714 else .688)
            if s>-18.61 and i%3!=2:
                x=E.w*r.uniform(.216,.86)
                relieving(x,floor_z(*E.point(x,.632))+.352,r)
    gateway(r)
    fence(r)
