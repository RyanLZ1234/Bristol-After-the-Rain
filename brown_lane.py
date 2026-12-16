"""University Road return. Nine arches share the springing line and the
height of the west sill. The splash courses follow the pavement instead.
"""
from brown_openings import *
R0=.791
roundlight=colours('Library / reflected street','4E565C 44494A 55595E 4B5457 454747 474949 536163','glass')
oak=colours('Library / restaurant oak','69503D 69513C 755845 6E5242 604735 5E4C3D','paint')
pine=m('Library / scratched oak','99684F','paint')
tread=colours('Library / return ledge','918578 887F71 887D6D 91897E 9E9287 928576 A49C8B 9B9285','stone.tread')
def ring(x,y,z,s,t,deep,ma,r,n=32):
    for i in range(n):
        a=i*tau/n;b=(i+1)*tau/n
        path=[(x+cos(u)*v,z+sin(u)*v)for u,v in ((a,s),(a,t),(b,t),(b,s))]
        extrude(path,y,y+deep,r.choice(ma))
def emblem(x,y,z,s,ma,n=40):
    face([(x+s*cos(t*tau/n),y,z+s*sin(t*tau/n))for t in range(n)],ma)
def circlelight(x,y,z,s,r,rose=False,plain=False):
    # Two hoops of black iron and ten expanding lights. A few tilted panes
    # pick up other elevations. Build the northern stone petals separately.
    n=10 if not rose else 8
    emblem(x,y+.071,z,s*1.026,glasswall)
    prism0=r.choice(roundlight)
    for j in range(n):
        ang0=pi*.5+j*tau/n
        a=[ang0+tau/n*k/5 for k in range(6)]
        q=[(x,y+.032,z)]+[(x+s*cos(t),y+.032,z+s*sin(t))for t in a]
        face(q,r.choice(roundlight) if r.random()<.648 else prism0)
        beam((x+.261*s*cos(ang0),y,z+.261*s*sin(ang0)),(x+s*cos(ang0),y,z+s*sin(ang0)),
             .012 if rose else .016,pepper,6)
    for a,b in ((.241,.276),(.611,.639),(.967,1.008)):
        ring(x,y-.017,z,s*a,s*b,.047,[pepper],r,40)
    for inner,outer,yy,d,pal in [(1.005,1.056,-.047,.131,dol),(1.049,1.111,-.093,.177,cast),
                                (1.111,1.147,-.073,.214,faint),(1.147,1.196,-.156,.274,dol)]:
        ring(x,y+yy,z,s*inner,s*outer,d,pal,r,40)
    if rose:
        for j in range(8):
            a=(j+.5)*pi/4+.279
            p=None
            ma=r.choice(cast)
            for k in range(17):
                t=(k/16.-.5)*pi*1.16
                u=.652+.297*cos(t);h=.241*sin(t)
                q=(x+s*(u*cos(a)-h*sin(a)),y-.117,z+s*(u*sin(a)+h*cos(a)))
                if k:beam(p,q,.028,ma,9)
                else:head=q
                p=q
            beam(head,(x+s*1.095*cos(a-pi/8),y-.097,z+s*1.095*sin(a-pi/8)),.033,ma,9)
            beam(p,(x+s*1.095*cos(a+pi/8),y-.097,z+s*1.095*sin(a+pi/8)),.033,ma,9)
    if plain:
        box(x,y-.045,z,2*s,.091,.063,bluegrey)
        box(x,y-.285,z+.012,2*s-.034,.411,.076,slateiron)

def oak_doors(x,y,b,w,h,r,upper=False):
    for sign in (-1,1):
        a=x+sign*w*.25
        k=w*.5
        box(a,y+.023,b+h*.5,k,.112,h,oak[3])
        box(a,y-.067,b+.148,k-.059,.018,.212,slateiron)
        for t in (-1,1):
            u=a+t*(k*.5-.058)
            bar(u,y-.041,b+h*.5,.103,.063,h-.009,r.choice(oak))
        for lo,hi in ((.313,1.014),(1.183,h-.125)):
            for j in (-1,1):
                u=a+j*(k-.221)*.25
                bar(u,y-.059,b+(lo+hi)*.5,(k-.221)*.499,.046,hi-lo,r.choice(oldglass))
            for u in (a-(k-.194)*.5,a+(k-.194)*.5,a):
                bar(u,y-.091,b+(lo+hi)*.5,.032,.04,hi-lo,r.choice(oak))
            for t in (lo,hi):bar(a,y-.077,b+t,k-.2,.044,.02,pine)
        u=a-.316*k*sign
        cyl(u,y-.146,b+1.096,.016,.347,brass0,9)
        for h0 in (1.251,.94):beam((u,y-.078,b+h0),(u,y-.151,b+h0),.017,brass0,8)
        for u in (a+.177*k,a-.163*k):
            if r.random()<.456:
                bar(u,y-.104,b+1.541,.123,.009,.148,r.choice([slateiron,signWhite,bluegrey]))
    for u in (x-w*.5,x+w*.5):box(u,y+.007,b+h*.5,.13,.243,h+.18,r.choice(oak))
    box(x,y+.007,b+h+.041,w+.14,.229,.138,oak[1])
    box(x,y+.041,b+h+.173,w+.185,.251,.114,oak[2])
def ledge(x,r,idx):
    a=x-SP*.5;b=x+SP*.5
    z=min(here(b,-.171),here(a,-.171))-.246
    bottom=FLOOR-.285
    box(x,.618,(z+bottom)*.5,SP,.947,bottom-z,mosaic)
    ashface(a,b,.109,z,bottom,r,.312,faint,[(a,.61,.57),(b,.57,.32)])
    # Drip break in the deep splayed base, a narrow worn slope above.
    top0=52.962
    if z<top0:
        nn=4
        for k in range(nn):
            lo=a+SP*k/nn;hi=lo+SP/nn
            g0=min(top0-.01,z)
            if g0<top0-.07:
                ashface(lo,hi,-.048,g0,top0,r,.304,damp)
            box((lo+hi)*.5,.137,top0-.034,hi-lo-.003,.379,.063,r.choice(damp))
            s0=top0-.013
            v=[(u,yy,t) for u in (lo+.002,hi-.002)
               for yy,t in ((-.054,s0),(.126,s0+.147),(.194,s0+.147),(.194,s0))]
            mesh(v,[(1,0,4,5),(2,1,5,6),(7,4,0,3),(0,1,2,3),(7,6,5,4)],r.choice(tread))
    for k in range(3):
        u=a+SP*(k+.5)/3
        box(u,.296,bottom+.093,SP/3-.004,.439,.191,r.choice(faint))
        if idx in (0,2,5,7) and k==2:
            g=here(u,-.078)
            if g<52.667:
                grille(u,-.054,g+.068,g+.228,.259,r,.035)
    box(x,.352,FLOOR-.041,SP,.579,.088,r.choice(tread))
    if idx==8:
        box(x+.383,-.087,52.081,1.732,.092,.292,bluegrey)
        box(x+.383,-.143,52.081,1.683,.029,.253,signWhite)
        label('UNIVERSITY ROAD',x+.383,-.164,52.08,.147,pepper,0,1.547,'Narrow')
        for u in (x-.4,x+1.16):sphere(u,-.159,52.076,.013,.015,.017,slateiron,6,4)
def lancet(x,y,b,z,s,h,r,small=False):
    pane(x,y,b,z,s,h,2,4 if small else 6,r,solid=True)
    for sg in (-1,1):
        box(x+sg*(s+.047),y-.079,(z+b)*.5,.102,.247,z-b+.072,r.choice(dol))
    arch(x,y-.194,z,s,h,-.007,.092,.233,dol,r,6)
    tracery(x,y-.172,z,s,h,.009,r,r.choice(cast),.021,10)
    for sg in (-1,1):
        u=x+sg*(s+.021)
        beam((u,y-.188,b),(u,y-.188,z),.027,r.choice(cast),8)
    box(x,y-.025,b-.017,s*2+.111,.439,.076,r.choice(tread))
def plumage(x,r):
    ledge(x,r,0)
    # The uncovered northern bay has a full-height light behind an iron guard.
    y=.446
    pane(x,y,FLOOR,CAP,SR,RISE,6,6,r,True,True)
    for j in (-1,0,1):
        u=x+j*.847
        z=55.874+(.42 if not j else .0)
        lancet(u,.336,FLOOR,z,.359,.396 if j else .412,r)
        if j:
            # Short cusps and deep pointed intersection against the central rose.
            for sg in (1,-1):
                strand([(u+sg*.298,.122,z+.202),(u+sg*.139,.12,z+.244),
                    (u,.114,z+.369)],.035,r.choice(cast))
                strand([(x+j*.423,.143,z+.072),(x+j*.519,.128,z+.547),
                        (x+j*.773,.163,z+1.135)],.04,r.choice(dol))
            tracery(u,.145,z+.415,.174,.593,.003,r,r.choice(dol),.039,12)
    circlelight(x,.238,56.941,.506,r,True)
    for j in range(-7,8):
        u=x+j*.172
        box(u,.005,FLOOR+.703,.019,.026,1.412,pepper)
    for j in range(10):bar(x,-.012,FLOOR+.115+.143*j,2.63,.024,.016,pepper)
    for u in (x-1.216,x+1.216):
        for t in range(3):beam((u,-.064,FLOOR+.223+.498*t),(u,.295,FLOOR+.223+.498*t),.025,pepper,7)
def window(x,r,idx):
    # Jointed infill carries the roundels. The outer volume remains open
    # to the full depth of the arch. The pane faces sit in front of the back wall.
    y=.344
    a=x-SP*.5;b=x+SP*.5
    z=51.896 if idx==4 else FLOOR
    box(x,.743,(CAP+z)*.5,SP,.426,CAP-z+.029,mortar)
    crown(x,.561,CAP-.015,SR+.039,RISE+.072,mortar)
    for j in range(10):
        t=CAP+j*.189
        w=cutout(SR+.027,RISE+.059,j*.189)
        if w<.02:continue
        ashface(x-w,x+w,y,t,t+.187,r,.213,dol,support=False)
    if idx==4:
        b0=51.981
        for sg in (-1.,1.):
            p=x+1.28*sg
            box(p,.352,(CAP+b0)*.5,.652,.518,CAP-b0+.128,r.choice(faint))
            ashface(p-.35,p+.35,.081,b0-.322,CAP,r,.313,dol)
        ashface(a,b,.352,55.027,CAP,r,.218,dol)
        box(x,.348,55.182,SP,.5,.274,r.choice(dol))
        oak_doors(x,.258,b0,1.671,2.167,r)
        crown(x,.231,54.331,.825,.657,oldglass[2])
        # Low fanlight with two angled glazing bars.
        for sg in (-1,1):beam((x,.123,54.331),(x+.51*sg,.123,54.862),.048,r.choice(oak),8)
        arch(x,.125,54.331,.825,.657,.0,.087,.174,oak,r,6)
        box(x,.369,54.714,1.966,.129,.744,oak[2])
        box(x,.151,b0-.158,2.124,.934,.318,r.choice(tread))
        box(x,-.177,b0-.025,1.982,.341,.054,r.choice(damp))
        bar(x+.548,.105,b0+1.444,.18,.027,.211,signWhite)
        label('EXIT',x+.548,.079,b0+1.458,.061,bluegrey,0,.157,'Narrow')
    else:
        ledge(x,r,idx)
        # Between the three narrow lancets, keep a continuous lower stone
        # sill and a band of deeply splayed reveals.
        lz=54.939
        ashface(a,b,.311,lz+.47,CAP,r,.183,dol)
        spandrels(a,b,.306,lz,lz+.486,[(x+j*.786,.284,.403)for j in (-1,0,1)],.269,mortar)
        for j in (-1,0,1):
            u=x+j*.786
            lancet(u,.289,FLOOR,lz,.284,.403,r,True)
        for u,w in ((x-.393,.121),(x+.393,.121),(x-1.392,.566),(x+1.392,.566)):
            box(u,.341,(lz+FLOOR)*.5,w,.471,lz-FLOOR,r.choice(dol))
            ashface(u-w*.5,u+w*.5,.103,FLOOR,lz,r,.31,dol)
    circlelight(x,.208,OC,R0,r,plain=idx==4)

def west():
    r=random.Random(442881)
    upper(r,True)
    arcade(r,True)
    batch('07 · Side fenestration')
    box((D-.935)*.5,1.427,(50.2+BAND)*.5,D-.935,1.02,BAND-50.2,mortar)
    for idx,x in enumerate(WEST):
        if idx==0:plumage(x,r)
        elif idx<8:window(x,r,idx)
        else:
            ledge(x,r,8)
            pane(x,.379,FLOOR,CAP,SR,RISE,6,5,r,True,False,frontglass)
        # Recessed vertical masonry at the rear of every applied column
        for u in (x-SP*.5,x+SP*.5):
            box(u,.624,(CAP+FLOOR)*.5,.778,.328,CAP-FLOOR+.059,r.choice(faint))
    box(.376,.473,(50.2+BAND)*.5,.771,.862,BAND-50.2,r.choice(faint))
    # The southwest pier turns the corner. Behind its carved drum the
    # squared return stops at the two inner reveals, with full masonry
    # only below the base and above the cap.
    q=r.choice(faint)
    for b,t in [(50.2,53.387),(CAP-.032,BAND)]:
        box(D-.321,.493,(b+t)*.5,.679,.909,t-b,q)
    box(D-.532,.642,(53.362+CAP)*.5,.355,.607,CAP-53.362,q)
