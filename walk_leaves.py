"""Fine laurel, privet and ivy shoots for eye-height work on the Hill.
A winter leaf remains a small leaf on a tall shrub. Vary stem length and
the number of shoots, not the size of a unified green mass.
"""
from kit import mesh,beam,mat
from math import sin,cos,sqrt,hypot,pi,tau
from random import Random
bud=mat('Royal Fort / last season twigs','534739','bark')
stems=mat('Royal Fort / ivy leader','54492A','bark')
frost=[mat('Royal Fort / damp leaf '+str(j),c,'leaf') for j,c in enumerate(
       '374627 3B4F33 445331 4A5428 566237 60613E 374726 40512A 404F26 586B35'.split())]

def sprig(x,y,z,r,col,scale=1.,dry=False):
    vs=[];fs=[];ms=[]
    a=r.random()*tau
    # Preserve radial extent with shoots around a leader. Several
    # oblique leaves per side and a dark underside, with a fine midrib.
    long=.137*scale
    for j in range(4 if scale<1.17 else 5):
        t=a+j*2.414+r.uniform(-.28,.34)
        length=long*r.uniform(.714,1.327)
        tilt=r.uniform(-.53,.55) if j else r.uniform(.52,.95)
        dx=length*cos(t);dy=length*sin(t);dz=length*tilt
        beam((x,y,z),(x+dx,y+dy,z+dz),.0025,stems,4,.0008)
        for k in range(6):
            u=.13+.163*k
            X=x+dx*u;Y=y+dy*u;Z=z+dz*u
            theta=t+(-1 if k%2 else 1)*r.uniform(.49,1.41)*(1.18-u*.44)
            v=cos(theta);w=sin(theta)
            elev=r.uniform(-.58,.38) if dry else r.uniform(-.421,.712)
            length0=r.uniform(.0451,.0921)*min(1.13,max(.74,scale*.784))
            width=length0*r.uniform(.129,.297)
            twist=r.uniform(-.68,.58)
            m=len(vs)
            for f,q,h in [(0,0,0),(.31,-.8,.047),(.61,-1.,.066),(.83,-.538,.039),
                          (1,0,-.051),(.83,.613,.042),(.52,.991,.074),(.278,.714,.046),(.5,0,-.033)]:
                vs.append((X+length0*f*v-width*q*w,Y+length0*f*w+width*q*v,
                           Z+length0*(f*elev+h)+width*q*twist))
            colour=r.choice(col if dry or r.random()<.274 else frost)
            for loop in ((0,1,2,8),(8,2,3,4),(8,4,5,6),(8,6,7,0)):
                fs.append(tuple(m+k for k in loop));ms.append(colour)
    mesh(vs,fs,ms)

def fine_plant(k,r):
    for i in range(16):
        a=i*2.414;w=r.uniform(.247,.463)
        if i<3:w*=.3
        z=(1.09-.394*(w/.463)**2)*r.uniform(.914,1.088)
        x=w*cos(a);y=w*sin(a);joint=(x*.387,y*.387,z*.52)
        beam((x*.11,y*.11,-.207),joint,.013,bud,6,.008)
        beam(joint,(x,y,z),.008,bud,5,.002)
        for j in range(4):
            u=.46+.18*j
            dx=(-1)**j*r.uniform(.047,.136)*(1.27-u)
            b=(x*u-dx*sin(a),y*u+dx*cos(a),z*u)
            beam((x*u,y*u,z*u),b,.004,bud,5,.002)
            sprig(*b,r,frost[1:7],r.uniform(.71,1.16),k==6)
    for j in range(9):
        sprig(.151*cos(j*2.4),.151*sin(j*2.4),.582+.239*cos(2.44*j),r,frost,1.075)

def west_wall(x,y):
    if not (-338<x<-279 and 451<y<496):return None
    from north_course import route
    t=route('Tyndall')
    # Signed offset is positive north of the axis here.
    u,v,_,dx,dy,_=t.at(189.)
    s=189.+(x-u)*dx+(y-v)*dy
    if not 164.84<s<212.19:return None
    u,v,_,dx,dy,_=t.at(s)
    d=(x-u)*dy-(y-v)*dx
    return (t,s,d) if -9.815<d<-4.55 else None
