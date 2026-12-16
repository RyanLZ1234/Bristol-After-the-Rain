"""Thin wrought scrolls and leaded sockets at Unity Street, Bristol.
Forge lines and the individual castings share actual square/circular
sections. The variations are fixed to the ironwork, not to the view."""
from math import pi,tau,sin,cos,hypot
from random import Random
from kit import frame,mesh,cyl,sphere,beam,box,label
from harris import turn
from college import stroke
from terrace import M
COLD=M('262627','iron.forged')
STEEL=M('323334','iron.forged')
EDGE=M('343330','iron.forged')
RUST=M('643B28','rust')
LEAD=M('64615A','metal')
NOTICE=M('E2DFD3','paint')
INK=M('292426','paint')

def curl(x,y,z,r,side=1,up=1,tint=COLD,turns=1.227,w=.0068,h=1.,join=()):
    # Starts on the post or vertical stave, curls towards the centre.
    current=Random(round((x*313.19+z*107.369+side*.354+up*.192)*25531))
    N=42 if turns>1.11 else 35
    turns+=current.uniform(-.025,.031)
    w*=current.uniform(.91,1.138)
    h*=current.uniform(.952,1.059)
    y+=current.uniform(-.00196,.00205)
    path=list(join)
    for i in range(N+1):
        f=i/N
        a=tau*turns*f
        R=r*(1-.858*f)
        path.append((x-side*R*cos(a),z+up*h*R*sin(a)))
    # Forged flat bar retains two broad faces but rolls over at the
    # four narrow edges. A small twist catches light along the curve.
    if join:
        q,F=[],[]
        profile=[(-.76,-1),(.76,-1),(1.,-.79),(1.,.8),(.76,1.),(-.76,1.),(-1.,.8),(-1.,-.79)]
        phase=current.random()*tau
        for i,(a,b) in enumerate(path):
            u,v=path[max(0,i-1)];U,V=path[min(len(path)-1,i+1)]
            l=max(.00001,hypot(U-u,V-v))
            H=(v-V)*w*.5/l;K=(U-u)*w*.5/l
            twist=.0012*sin(phase+i*.128)
            for j,(p,t) in enumerate(profile):
                q.append((a+p*H,y+.00694*t+twist*p,b+p*K))
                if i:
                    A=(i-1)*8+j;B=(i-1)*8+(j+1)%8
                    F.append((A,B,B+8,A+8))
        F.extend([tuple(range(7,-1,-1)),tuple(range(len(q)-8,len(q)))])
        mesh(q,F,tint)
    else:stroke(path,y,.0147,w,tint)
    X,H=path[-1]
    sphere(X,y,H,w*.793,.0093,w*.718,tint,6,4)

def notice(x,y,h):
    with frame(x,y,h,.026,-.027):
        box(0,0,0,.241,.004,.196,NOTICE)
        for i,ln in enumerate(('NO BIKES','TO BE CHAINED','TO THESE','RAILINGS')):
            label(ln,0,-.00251,.063-i*.034,.028,INK,0,.209,'Narrow')
        label('Thank you',0,-.00268,-.078,.014,INK,0,.133,'Narrow')
        for j in (-1,1):
            for k in (-1,1):
                beam((j*.102,-.002,k*.084),(j*.102,-.004,k*.084),.0034,LEAD,7)

def grille(x,y,a,b,z,Z,full=True,*,start=True,end=True,lower=False,board=None,lock=False):
    if b-a<.011:return
    N=max(1,round((b-a)/.1392))
    step=(b-a)/N
    r=Random(round((x+z*91.+a+b*3.4)*537.))
    for k in range(N+1):
        u=x+a+k*step
        big=(k==0 and start) or (k==N and end) or (N>22 and k==N//2)
        width=.0139 if big else r.uniform(.00737,.00902)
        m=r.choice([STEEL,COLD,COLD,COLD,EDGE])
        drift=r.uniform(-.004,.004)
        if big:drift=0.
        high=Z+r.uniform(-.006,.006)
        beam((u,y,z-.016),(u+drift,y,high-.026),width,m,18)
        seed=Random(round(42819*(u+z*3.789+y)))
        lead=seed.choice([LEAD,EDGE,COLD,RUST,EDGE])
        h=seed.uniform(.0047,.0091)
        a0=width+seed.uniform(.0051,.0132)
        turn(u,y,[(z-.026,a0),(z-.0019,a0+.0036),(z+h*.419,a0),
                  (z+h,width+.0028),(z+h+.0009,width)],lead,17)
        if seed.random()<.31:
            turn(u,y,[(z-.009,a0+.0067),(z+.0017,a0+.0057),(z+.0039,a0-.0001)],RUST,15)
        if seed.random()<.74:
            for i in range(seed.randrange(2,6)):
                q=seed.random()*tau
                t=seed.uniform(.0011,.0058)
                sphere(u+cos(q)*a0,y+sin(q)*a0,z+.0006,t,.73*t,.0021,lead,7,4)
        broken=not big and r.random()<.038
        if not broken:
            turn(u+drift,y,[(high-.043,width),(high-.032,width+.0027),
                  (high-.017,width+.0028),(high+.014,width+.0021),
                  (high+(.119 if big else .084),.00088)],m,10)
        else:cyl(u+drift,y,high-.031,width,.026,RUST,10)
        if big:
            for side in (-1,1):
                stem=[(u+side*(.004+.045*(i/7)**2),high-.043+.092*i/7) for i in range(8)]
                stroke(stem,y,.024,.0076,m)
            cyl(u,y,high-.042,.019,.026,EDGE,12)
        if full and k<N:
            # Small coiled C-heads. The lower rail supports the end
            # of each curve. Occasional missing sections on old runs.
            if r.random()<.989:
                curl(u+.5*step,y,Z-.118,step*.488,1,1,m,r.uniform(1.089,1.294),.0066,
                    h=1.121,join=[(u+.006,Z-.175)])
        if big and k==0 and lock:
            box(u+.036,y-.029,z+.83,.139,.028,.098,COLD)
            box(u-.054,y-.035,z+.819,.086,.031,.036,EDGE)
            beam((u-.047,y-.048,z+.811),(u-.047,y-.047,z+.863),.008,LEAD)
            box(u-.049,y-.052,z+.789,.037,.024,.041,LEAD)
    for h,t in [(z+.052,.016),(Z-.177,.013),(Z-.056,.013)]:
        box(x+(a+b)*.5,y,h,b-a+.018,.023,t,EDGE if h==z+.052 else COLD)
    if lower:
        box(x+(a+b)*.5,y,z+.013,b-a+.026,.038,.013,EDGE)
    if board is not None:
        notice(x+a+(b-a)*board,y-.021,z+.927)

def entrance(half,y,sill,top):
    # Two leaves. Broad panels carry paired scrolls with an open centre.
    base=sill+.047;H=top-base
    high=top-.143
    cross=base+.484*H
    for j in (-1,1):
        xmid=j*(half/2+.002)
        width=half-.018
        for i in range(7):
            u=xmid+(i-3)*width/6
            m=COLD if i%2 else STEEL
            box(u,y,(base+high)/2,.018 if i%3 else .026,.037,high-base,m)
            if i%3==0:
                box(u,y,high+.026,.013,.016,.186,EDGE)
                box(u,y,high+.067,.096,.018,.013,EDGE)
            if i==6:continue
            r=width/12
            for k,t in enumerate((base+.091,cross,high-.08)):
                curl(u+r,y-.002,t,r*.964,1 if k!=1 else -1,1,m,1.172,.008,h=.798)
        for t in (base,base+.173,cross-.059,cross+.059,high-.161,high):
            box(xmid,y,t,width+.018,.034,.019,EDGE)
        for i in range(3):
            u=xmid+(i-1)*width/3
            box(u,y,(base+high)/2,.0106,.025,high-base,STEEL)
            # Heart and nested opposing S scrolls resting on the rails.
            for a,b in ((base+.184,cross-.067),(cross+.071,high-.177)):
                for sgn in (-1,1):
                    for k in range(3):
                        t=a+(b-a)*(k+.488)/3
                        rad=.076 if i==1 else .062
                        for direction in (-1,1):
                            curl(u+rad*sgn,y,t+direction*(b-a)*.073,rad,sgn,direction,STEEL,
                                 turns=1.268 if i==1 else 1.091,w=.0091,h=1.02,
                                 join=[(u,t-.031*direction)])
        for h in (base+.237,high-.237):
            box(j*(half-.047),y-.024,h,.145,.028,.06,EDGE)
            cyl(j*(half-.012),y-.036,h,.022,.138,COLD,16)
    box(-.045,y-.018,cross,.151,.049,.131,STEEL)
    box(.058,y-.035,cross,.283,.018,.039,EDGE)
    for pos in (-.092,-.047,.029,.172):
        beam((pos,y-.042,cross),(pos,y-.052,cross),.0078,LEAD,10)

def plate(x,y,z):
    with frame(x,y,z,.011,-.019):
        box(0,0,0,.238,.027,.286,STEEL)
        # The inset green numerals are nearly square at No.10.
        face=M('39A16E','metal')
        for x0,w,h in ((-.066,.026,.192),(-.019,.022,.173),(.077,.022,.173)):
            box(x0,-.0146,0,w,.0053,h,face)
        for j in (-1,1):
            box(.029,-.01475,j*.084,.083,.0054,.024,face)
            for i in (-1,1):beam((i*.102,-.013,j*.126),(i*.102,-.02,j*.126),.0051,LEAD,8)
        stroke([(-.092,.063),(-.065,.086)],-.016,.0051,.021,face)
