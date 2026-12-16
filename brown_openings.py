"""Two storeys against Queen's Road and University Road, old museum.
Cut the lights out of each masonry layer. Hold a separate glazing rebate
at the back so an oblique sightline passes through several mouldings.
"""
from brown_stone import *
BIG=.938
R1=1.454
Z1=62.118
SILL=BELT+.035
FR=1.343
SR=1.306
RISE=1.823
WEST=[WC+(i-4)*SP for i in range(9)]
FRONT=[CP+(i-3)*FP for i in range(7)]

def tracery(x,y,z,s,h,t,r,ma,rad=.036,n=18):
    for sign in (-1.,1.):
        p=None
        for k in range(n+1):
            u,v=point(s,h,t,k/n)
            q=(x+u*sign,y,z+v)
            if p:beam(p,q,rad,ma,7)
            p=q

def pane(x,y,b,z,s,h,nx,ny,r,big=False,solid=False,glass=oldglass):
    """An iron arch with glazing bars ending on the intrados.
    The narrow canted toplight is behind a wide transom at the ground floor.
    """
    back=y+.063
    skin(x-s-.031,x+s+.031,b,z+.004,glasswall,back)
    crown(x,back,z,s+.03,h+.04,glasswall)
    mat=r.choice(glass)
    c=z-.055 if big else z-.25
    if solid:c=z
    for j in range(ny):
        ll=b+(z-b)*j/ny
        hh=b+(z-b)*(j+1)/ny
        for i in range(nx):
            a=x-s+2*s*i/nx
            u=a+2*s/nx
            v=r.choice(glass) if r.random()<.435 else mat
            skin(a-.002,u+.002,ll,hh+.001,v,y+.028+r.uniform(-.002,.002))
        bar(x,y-.002,ll,2*s,.047,.025 if j else .083,pepper)
    crown(x,y+.027,z,s,h,r.choice(glass))
    for k in range(nx+1):
        u=(2*k/nx-1)*s
        t=z+curve(u,0,s,h)
        width=.061 if k in (0,nx) else .026 if k==nx/2 or big else .02
        box(x+u,y,(t+b)*.5,width,.048,t-b,pepper)
    for j in range(max(1,round(h/((z-b)/ny)))):
        t=j*(z-b)/ny
        w=cutout(s,h,t)
        if w>.039:box(x,y-.006,z+t,2*w,.041,.028,pepper)
    if not solid:
        box(x,y-.042,c,2*s,.146,.154 if big else .069,bluegrey if big else pepper)
        if big:
            for t in (-.087,.089):
                box(x,y-.087,c+t,2*s,.107,.023,slateiron)
        elif r.random()<.36:
            a=x+r.choice([-1,0,1])*s*.5
            w=s*.478
            box(a,y-.037,c-.306,w,.088,.04,pepper)
            for u in (a-w*.5,a+w*.5):
                box(u,y-.04,c-.149,.026,.073,.305,pepper)
    tracery(x,y-.011,z,s,h,.005,r,pepper,.041)
    box(x,y-.018,b+.018,2*s,.092,.07,bluegrey)

def scallop(x,y,z,s,h,r):
    # Inner trefoil fitted to a single centred light, with pointed central
    # lobe. The cusp springs from the reveal, leaving the top open.
    for sign in (-1,1):
        pp=None
        for t in np.linspace(0.,1.,23):
            if t<=.5:
                k=t*2
                X=.992-.511*(1-cos(k*pi*.5))
                H=.06+.442*sin(k*pi*.5)
            else:
                k=(t-.5)*2
                X=.481*cos(k*pi*.5)
                H=.502+.425*sin(k*pi*.5)**1.19
            v=z+h*H
            u=x+s*sign*X
            edge=cutout(s+.038,h+.046,H*h)
            pt=(u,v,x+sign*edge)
            if pp:
                a,b,c=pp
                seg=[(a,b),(c,b),(pt[2],v),(u,v)]
                extrude(seg if sign>0 else seg[::-1],y,y+.18,r.choice(dol))
                beam((a,y-.003,b),(u,y-.003,v),.019,r.choice(cast),6)
            pp=pt

def tall(x,r,west):
    pane(x,.448,SILL,Z1,BIG,R1,4,5,r,glass=oldglass if west else frontglass)
    scallop(x,.263,Z1,BIG,R1,r)
    for start,end,y,depth,col in ((-.005,.091,.147,.36,cast),(.082,.187,.071,.251,dol),
                                   (.168,.211,.013,.33,faint),(.209,.335,-.039,.21,dol)):
        arch(x,y,Z1,BIG,R1,start,end,depth,col,r,11)
    for t,y,ma,h in ((.017,.156,cast,.026),(.139,.037,dol,.054),(.21,.004,cast,.022),(.31,-.043,dol,.017)):
        tracery(x,y,Z1,BIG,R1,t,r,r.choice(ma),h)
    for s in (-1.,1.):
        box(x+s*(BIG+.112),.337,(SILL+Z1)*.5,.239,.406,Z1-SILL,r.choice(dol))
        for d,a,rad in ((.043,.162,.075),(.214,.045,.089)):
            ribbon(x+s*(BIG+d),a,SILL-.071,Z1-.125,rad,r)
        box(x+s*(BIG+.139),.081,Z1-.021,.406,.424,.053,r.choice(cast))

def blind(x,r):
    s,h=.354,.796
    ashface(x-s-.005,x+s+.005,.259,SILL,Z1,r,.174,dol)
    crown(x,.258,Z1,s,h,r.choice(dol))
    for a in (.154,.309,.524):
        w=cutout(s,h,a)
        bar(x,.25,Z1+a,2*w,.027,.009,mosaic)
    arch(x,.054,Z1,s,h,0,.074,.297,cast,r,6)
    arch(x,-.025,Z1,s,h,.067,.159,.326,dol,r,7)
    tracery(x,.006,Z1,s,h,.064,r,r.choice(cast),.017)
    for sg in (-1.,1.):
        ribbon(x+sg*(s+.057),.039,SILL-.037,Z1-.127,.075,r)
        box(x+sg*(s+.064),.271,(SILL+Z1)*.5,.145,.315,Z1-SILL,r.choice(faint))
def upper(r,west):
    w=D if west else W
    batch('01 · University upper arcade' if west else '02 · Queen’s upper arcade')
    belt(w,45 if west else 36,r)
    cx=w*.5
    pitch=3.579 if west else UP
    mains=[cx+(j-3)*pitch for j in range(7)]
    small=[cx+(j-2.5)*pitch for j in range(6)]
    op=[(x,BIG,R1,.329)for x in mains]+[(x,.354,.796,.157)for x in small]
    box((w-.948)*.5 if west else (w+.948)*.5,1.022,(TOP+BELT)*.5,w-.948,.974,TOP-BELT,mortar)
    spandrels(0,w,.007,Z1,COVE,[(x,s,h)for x,s,h,d in op],.551,mortar)
    for a,b in gaps(0,w,[(x-s,x+s)for x,s,h,d in op]):
        box((a+b)*.5,.311,(Z1+BELT)*.5,b-a,.572,Z1-BELT,mortar)
        if b-a>.016:
            ashface(a,b,.019,BELT,Z1,r,.328,dol,[(a+.133,.165,.141)])
    box(cx,-.025,SILL-.032,w,.397,.106,slateiron)
    for x in mains:tall(x,r,west)
    for x in small:blind(x,r)
    # Vertical ashlar stops to the brick at the corners.
    bricks(.162,w-.162,.008,Z1,COVE-.233,op,r)
    for a in (.0,w-.148):ashface(a,a+.151,.001,Z1,COVE-.2,r,.407,faint)
    dentil_frieze(w,r)

def arcade(r,west):
    batch('03 · University nine orders' if west else '04 · Queen’s seven orders')
    w=D if west else W
    row=WEST if west else FRONT
    s=SR if west else FR
    op=[(x,s,RISE)for x in row]
    spandrels(.002,w-.001,.004,CAP,BAND,op,.762,mortar)
    bricks(.151,w-.151,.001,CAP,BAND,[(x,s,h,.379)for x,s,h in op],r)
    for a in (0,w-.165):ashface(a,a+.166,-.017,CAP,BAND,r,.427,dol)
    for i,x in enumerate(row):
        for t,T,y,d,col in ((-.007,.115,.129,.654,cast),(.112,.188,.046,.352,dol),
                            (.173,.229,.012,.223,faint),(.222,.271,-.079,.187,cast),
                            (.258,.388,-.104,.222,dol)):
            arch(x,y,CAP,s,RISE,t,T,d,col,r,13)
        for t,y,ma,rad in ((.019,.107,cast,.034),(.141,.048,cast,.039),(.229,-.087,faint,.03),(.36,-.101,dol,.021)):
            tracery(x,y,CAP,s,RISE,t,r,r.choice(ma),rad)
        for side in (1.,-1.):
            box(x+side*(s+.19),.36,CAP-.021,.39,.855,.058,r.choice(dol))
    batch('05 · Side capitals' if west else '06 · Open capitals')
    for j in range(len(row)+1):
        if west and j==9:continue
        if west:
            x=WC+(j-4.5)*SP
            g=min(53.036,here(x,-.11))-.37
            pier(x,.281,g,r,'corner' if j==0 else 'oct')
        else:
            x=CP+(j-3.5)*FP
            pier(x,.333,POD-.168 if 2<=j<=5 else 50.314,r,'front' if 2<=j<=5 else 'corner')
