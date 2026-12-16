"""Browns. Stone outside both dining terraces and the two real flights.
Keep heights in ODN. The central path rises under the three open arches.
"""
from brown_loggia import *
flight=colours('Library / Portland steps','948C7D 91897F 887F76 857D72 918576 887F73 988F82 8D857C 999085 898978','stone.tread')
grime=colours('Library / heel marks','685E51 786D5B 695E54 706655 544E4A','stone.soiled')
course=colours('Library / terrace coping','908775 827A6D 89806F 9B8B77 968A75 81755F B2A18A 998B76','stone.coping')
lime0=m('Library / gritty joints','817866','concrete')
chalk0=m('Library / fretting','B8AA94','stone.split')
dark0=m('Library / open beds','554D41','stone.soiled')
bark0=m('Library / weeds','635A3A','bark')
ivory=m('Library / foot menu','E4DAC1','paint')
EDGE=4.236
HAND=1.462
TURN=3.922
UPPER=.786
DU=.304
DL=.333
DOWN=TURN+5*DL
LAND=UPPER+5*DU
SIDE=4.116
def lower(x,j):
    # Crossfall at the last nosing matches the measured public footway.
    return LIP-(.1809+.00374*(x-CP)+.00331*max(0.,x-CP-1.416))*j
def upperstep(x,j):return POD-(POD-LIP)*j/6.
def flightstone(a,b,front,back,fun,j,r,gaps0):
    """Single block. Eight profile points around the worn nosing.
    Remove a chip near some ends without losing the bearing below.
    """
    wide=b-a
    if wide<.028:return
    a+=.002;b-=.002
    surface=r.choice(flight)
    f=front
    B=back
    lo=fun(a,j)
    v=[];faces=[]
    notch=r.random()<.227
    x0=a+wide*r.uniform(.17,.739)
    width=min(wide*.115,r.uniform(.021,.096))
    bits=[a,a+.011,b-.013,b]
    if notch:bits+= [x0-width,x0-width*.411,x0,x0+width*.333,x0+width*.704,x0+width]
    bits.sort()
    def dent(u):return max(0.,min(1.,1.-abs(u-x0)/width))**r.uniform(.408,2.48)*r.uniform(.006,.032) if notch else 0.
    for k,u in enumerate(bits):
        z=fun(u,j)-r.uniform(.0002,.00129)
        c=dent(u)
        m1=r.uniform(.008,.019)+c
        profile=[(f+.005,z-.062-c*.8),(f-.009,z-.027-c),(f-.003+c*.333,z-.016-c*.57),
                 (f+m1,z-.002-c*.311),(f+.082,z),(B,z),(B,z-.094),(f+.021,z-.094)]
        n=len(profile)
        v.extend((u,d,t)for d,t in profile)
        if k:
            for i in range(n):
                l=(i+1)%n;g=k*n
                faces.append((i+g-n,i+g,l+g,l+g-n))
    mesh(v,faces+[tuple(range(n)),tuple(range(len(v)-1,len(v)-n-1,-1))],surface)
    # Each block has a separate riser and damp nose. A continuous bed
    # bears on the solid footing between the blocks.
    p=[]
    for u in (a,b):
        t=fun(u,j)
        p.extend(((u,f+.022,t-.073),(u,f+.022,t-.261),(u,B-.002,t-.257),(u,B-.002,t-.073)))
    mesh(p,[(4,5,1,0),(0,1,2,3),(7,6,5,4),(3,2,6,7),(2,1,5,6)],r.choice(flight))
    shade=r.choice(grime)
    q0=r.uniform(.066,.093)
    face([(u,f+.021,fun(u,j)+v0)for u,v0 in ((a,-.096),(b,-.096),(b,-q0),(a,-.086))],shade)
    if notch or r.random()<.329:gaps0.append((x0,f,fun(x0,j)-.012,width))

def run(r,top0):
    fun=upperstep if top0 else lower
    d=DU if top0 else DL
    start=UPPER if top0 else TURN
    wide=EDGE if not top0 else EDGE-.057
    a=CP-wide;b=CP+wide
    scars=[]
    for j in range(1,6):
        front=-start-j*d
        rear=front+d+.021
        p=[]
        for u in (a,b):
            z=fun(u,j)
            p.extend([(u,front+.029,z-.008),(u,front+.029,49.26),(u,rear,49.26),(u,rear,z-.008)])
        mesh(p,[(4,5,1,0),(0,1,2,3),(7,6,5,4),(3,2,6,7),(2,1,5,6),(0,3,7,4)],lime0)
        u=a
        while u<b-.021:
            v=u+r.uniform(.578,1.348)
            if v+.34>b:v=b
            flightstone(u,v,front,rear,fun,j,r,scars)
            u=v
    # Slightly wider wall treads up against the two abutments.
    for side in (-1,1):
        x=CP+side*(wide-.064)
        for j in range(1,6):
            y=-start-j*d+.17
            z=fun(x,j)
            for i in range(3):
                w=r.uniform(.004,.041)
                cyl(x+r.uniform(-.049,.047),y+r.uniform(-.131,.097),z+.001,w,.003,r.choice(grime),6)
def iron(r,sign):
    x=CP+sign*HAND
    z0=lower(x,5)
    y0=-DOWN+.041
    y1=-TURN+.208
    h=.886
    t0=z0+h
    t1=LIP+h
    # Cast centre divides end at the dining level, not at the back doors.
    for yy,zz,z in ((y0,t0,z0),(y1,t1,LIP)):
        box(x,yy,(z+zz)*.5,.043,.039,zz-z+.023,ironwork)
        box(x,yy,z+.012,.116,.116,.025,slateiron)
        for a0 in (-.039,.039):
            for b0 in (-.039,.039):cyl(x+a0,yy+b0,z+.029,.008,.013,ironwork,6)
    end=-TURN+.026
    for i in range(12):
        k=i/12
        y=y0+(end-y0)*k
        j=max(1,min(5,math.ceil((-y-TURN)/DL)))
        z=lower(x,j)
        zz=t0+(t1-t0)*k
        box(x,y,(zz+z)*.5,.021,.024,zz-z+.015,ironwork)
        box(x,y,z+.039,.035,.038,.079,ironwork)
        if i%2:box(x,y,zz-.21,.03,.032,.054,slateiron)
    for dh,rad in ((0.,.025),(-.137,.012),(-.699,.013)):
        beam((x,y0,t0+dh),(x,end,t1+dh),rad,ironwork,9)
        beam((x,end,t1+dh),(x,y1,t1+dh),rad,ironwork,9)
    # Wall handrails at the top flight and below the menu board.
    for top0 in (True,False):
        u=CP+sign*(EDGE-(.178 if top0 else .082))
        a=-LAND-.106 if top0 else -DOWN+.12
        b=-UPPER+.229 if top0 else -TURN+.018
        q=LIP+.844 if top0 else lower(u,5)+.843
        t=POD+.833 if top0 else LIP+.837
        beam((u,a,q),(u,b,t),.022,ironwork,9)
        for k in (0.,.51,1.):
            v=a+(b-a)*k
            z=q+(t-q)*k
            beam((u,v,z),(u+sign*.233,v,z-.091),.017,ironwork,8)
            beam((u+sign*.079,v,z-.091),(u+sign*.233,v,z-.091),.048,ironwork,9)

def stairs(r):
    batch('11 · Treads and landing')
    # A full-width landing with shorter flagged ends at the dining gates.
    box(CP,-(LAND+TURN)*.5,50.047,EDGE*2+.418,TURN-LAND+.036,2*(LIP-.008-50.047),lime0)
    for i in range(4):
        y=-TURN+(i+.5)*(TURN-LAND)/4
        x=CP-EDGE
        while x<CP+EDGE-.04:
            b=x+r.uniform(.413,.957)
            if b+.235>CP+EDGE:b=CP+EDGE
            box((x+b)*.5,y,LIP-.039,b-x-.005,(TURN-LAND)/4-.005,.078,r.choice(flight))
            x=b
    for y,z in ((-TURN,LIP),(-UPPER,POD)):
        a=CP-EDGE
        while a<CP+EDGE-.039:
            b=a+r.uniform(.629,1.38)
            if b+.11>CP+EDGE:b=CP+EDGE
            box((a+b)*.5,y-.015,z-.087,b-a-.004,.041,.172,r.choice(flight))
            split(a+.003,b-.003,y-.039,z-.184,z-.064,.007,r.choice(tread),r)
            box((a+b)*.5,y-.032,z-.019,b-a-.004,.055,.034,r.choice(tread))
            a=b
    run(r,True)
    run(r,False)
    for sign in (-1,1):iron(r,sign)

def spindles(a,b,r):
    import seam_growth as grow
    bits=round((b-a)/2.58)
    n=8 if bits==3 else 6
    rec=0
    # Backing runs down under the lowest point, then individual snubs and
    # open pointing form a battered limestone face against the pavement.
    toe=LIP+.017
    cap=toe+.978
    box((a+b)*.5,.131,(toe+48.902)*.5,b-a,.274,toe-48.902,mosaic)
    u=a;k=0
    weather=[(a+(b-a)*r.uniform(.06,.95),r.uniform(.25,.63),r.uniform(.124,.579)) for _ in range(bits+1)]
    while u<b-.01:
        v=min(u+r.uniform(.392,.809),b)
        if v+.196>b:v=b
        box((u+v)*.5,.145,cap,v-u-.005,.339,.156,r.choice(course))
        box((u+v)*.5,.132,cap+.067,v-u-.005,.36,.047,r.choice(course))
        bar((u+v)*.5,.119,cap-.093,v-u-.007,.3,.053,r.choice(damp))
        box((u+v)*.5,.149,toe+.028,v-u-.004,.319,.129,r.choice(faint))
        box((u+v)*.5,.135,toe+.113,v-u-.007,.281,.068,r.choice(course))
        u=v
    for j in range(bits+1):
        x=a+(b-a)*j/bits
        if j<bits:
            span=(b-a)/bits
            for k in range(n):
                u=x+.152+(k+.5)*(span-.304)/n
                q=r.uniform(.975,1.046)
                # Each turned baluster has a socket, torus, slight taper,
                # ring of leaf cups and square capital.
                box(u,.136,toe+.156,.156,.165,.057,r.choice(course))
                for t,T,R,S,pal in [( .178,.223,.096,.092,faint),(.22,.252,.097,.091,dol),
                                   (.25,.299,.079,.06,dol),(.293,.618,.058,.061,dol),
                                   (.614,.686,.064,.071,dol),(.685,.721,.079,.083,cast),
                                   (.719,.752,.072,.078,faint),(.751,.823,.078,.105,dol)]:
                    cyl(u,.137,toe+(t+T)*.5,R*q,T-t,r.choice(pal),10,S*q)
                box(u,.132,toe+.841,.208,.207,.058,r.choice(cast))
        box(x,.128,toe+.445,.339,.359,.938,r.choice(dol))
        box(x,.122,toe+.814,.357,.375,.179,r.choice(faint))
        box(x,.114,toe+.912,.394,.421,.095,r.choice(course))
    nrow=12
    for j in range(nrow):
        z=toe-.16*(j+1)
        u=a
        off=0
        while u<b-.013:
            t=r.uniform(.272,.683)
            v=min(u+t,b)
            if v+.179>b:v=b
            x=(u+v)*.5;g=here(x,-.042)
            if z+.21>g:
                p=max((w*math.exp(-((x-c)/e)**2) for c,w,e in weather),default=.0)
                c0=r.random()
                if z-g<.075:c=damp
                elif c0<p*.729:c=groundstone
                elif c0<.359 or j<2:c=faint
                elif r.random()<.068:c=buff
                else:c=sand
                split(u+.003,v-.003,-.013,z+.003,z+.157,r.uniform(.005,.021),r.choice(c),r)
                if (r.random()<(.16+.48*p) or (z-g<.05 and r.random()<.19)) and z>g-.076:
                    # Short strips of lost pointing and a small root at one
                    # end. Keep clear of the walking width beyond the wall.
                    u0=r.uniform(u+.045,v-.045)
                    w0=r.uniform(.019,.093)
                    bar(u0,-.02,z+.006,w0*2,.021,.012,dark0)
                    if r.random()<.863:
                        for t in range(r.randrange(2,6)):
                            sx=u0+r.uniform(-w0,w0)
                            grow.herb(r,(sx,-.021,z+.007),r.uniform(.819,2.12),.0,True,.64)
                if z<=g<z+.16 and r.random()<.37:
                    for k in range(r.randrange(3,10)):
                        u0=r.uniform(u,v)
                        y=-r.uniform(.03,.112)
                        g=here(u0,y)
                        grow.pebble(r,(u0,y,g+.007),r.uniform(.007,.032),.008,r.choice(grime),.89,r.uniform(-.37,.46))
            u=v
def flank(sign,r):
    batch('12 · Terrace walls and open balusters')
    cx=CP+sign*(EDGE+.226)
    wide=W/2-EDGE-.336
    left=.156 if sign<0 else cx
    right=cx if sign<0 else W-.137
    w=right-left
    mid=(right+left)*.5
    box(mid,-SIDE*.5,49.817,w,SIDE,2*(LIP-.009-49.817),lime0)
    for j in range(8):
        u=left
        while u<right-.02:
            v=min(right,u+r.uniform(.48,.817))
            if v+.21>right:v=right
            box((u+v)*.5,-SIDE+(j+.5)*SIDE/8,LIP-.042,v-u-.005,SIDE/8-.006,.083,r.choice(flight))
            u=v
    with frame(0,-SIDE,0):
        spindles(left,right,r)
    with frame(left if sign<0 else right,0. if sign<0 else -SIDE,0,sign*pi/2):
        spindles(0.,SIDE,r)
    # Two posts at the entrance to the terrace. The black gate only closes
    # the side path. The cut through to the arcade stays open at the centre.
    for y in (-SIDE+.204,-LAND+.071):
        box(cx,y,50.658,.441,.446,2.937,r.choice(faint))
        box(cx,y,52.062,.479,.511,.227,r.choice(damp))
        box(cx,y,52.206,.527,.55,.132,r.choice(course))
        z=52.272
        mesh([(cx+u,y+v,z) for u,v in [(-.269,-.265),(.269,-.265),(.269,.265),(-.269,.265)]]+
             [(cx,y,z+.106)],[(i,(i+1)%4,4)for i in range(4)],r.choice(course))
    grille_panel(cx,-(SIDE+LAND)*.5+.122,LIP+.03,SIDE-LAND-.312,.959,r,pi/2)
    box(cx,-SIDE-.049,51.728,.373,.062,.487,brass0)
    box(cx,-SIDE-.092,51.728,.314,.035,.428,ivory)
    label('BROWNS',cx,-SIDE-.119,51.874,.064,pepper,0,.268,'Roman')
    for k in range(16):
        bar(cx,-SIDE-.114,51.816-k*.018,r.uniform(.169,.243),.008,.004,soffit)
    # Raking stone cheeks fit the changing slope, not a single vertical
    # slab hiding the first and last half-risers. The cheeks carry the rails.
    for isup in (False,True):
        y0=-LAND+.12 if isup else -DOWN+.014
        y1=-UPPER+.082 if isup else -TURN+.019
        z0=LIP+.957 if isup else lower(cx,5)+.853
        z1=POD+.925 if isup else LIP+.937
        w=.445 if isup else .341
        xx=CP+sign*(EDGE+w*.442-.045 if isup else EDGE+w*.47)
        n=5
        for j in range(n):
            p=[]
            for z,t in ((-.117,-.012),(-.021,.019)):
                p=[]
                for k in (j+.004,j+.996):
                    t0=k/n
                    y=y0+t0*(y1-y0)
                    h=z0*(1-t0)+z1*t0
                    p.extend((xx+side*(w*.5+t),y,h+dz)for side,dz in [(-1.,z),(1.,z),(1.,-.019),(-1.,-.019)])
                if t>0:
                    p=[(u,g,h+(.077 if i%4 in (2,3)else -.092))for i,(u,g,h)in enumerate(p)]
                else:
                    p=[(u,g,h if i%4 in (2,3) else 49.18)for i,(u,g,h)in enumerate(p)]
                mesh(p,[(0,1,2,3),(7,6,5,4),(0,3,7,4),(1,5,6,2),(2,6,7,3),(0,4,5,1)],r.choice(course if t>0 else faint))
    box(CP+sign*(EDGE+.167),-DOWN+.117,50.212,.328,.341,1.463,r.choice(faint))
    box(CP+sign*(EDGE+.167),-DOWN+.117,50.946,.352,.371,.091,r.choice(course))
    # Land behind the upper flight is enclosed up to the high plinth.
    u=CP+sign*(EDGE+.466)
    box(u,-.416,51.854,.995,.924,1.773,r.choice(dol))
    box(u,-.476,52.737,.967,.841,.141,r.choice(faint))
def build():
    r=random.Random(90849)
    stairs(r)
    for sg in (-1.,1.):flank(sg,r)
