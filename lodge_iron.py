"""Royal Fort gates. OSM way 1160637735 and Grade II entry 1220414.
The side screens stay between the rusticated stone piers. Both iron
leaves shown folded back. See field_notes_t41 for estimated detail.
"""
from lodge_axis import *
from lodge_fabric import *
from north_street import guard,wall_run
from tyndall_ground import KERB,plate
from math import atan,asin,sqrt,tau
from walk_leaves import sprig,frost
import numpy as np

PIERS=(1.927,11.034)
HINGES=(4.858,8.808)
RISE=74.184
slips=colours('Fort Lodge / channelled ashlar','9E9178 B1A188 A89B85 B8AA91 A49A84 968A77 AFA088 A59D82 B6A488','stone.ashlar')
mellow=colours('Fort Lodge / mossy sills','7F765F 837B65 776D59 726A58 84765F 81725D 70654C 766957','stone.coping')
flushed=colours('Fort Lodge / vertical streak','796F5A 776C5B 756954 786B58 73694E 7F765E','stone.soiled')
grime=colours('Fort Lodge / damp footing','5B5240 625747 554C3E 494936 47473D 4D4B37','stone.soiled')
wrought=colours('Fort Lodge / black wrought','28282A 222526 272728 24252A 252725 202126 2A2826','iron')
scale=colours('Fort Lodge / rust scale','724534 7A432A 7A4732 603B28 643D2C 4A3224 58362A 503322','iron')
gap=m('Fort Lodge / channel','554D3E','stone.soiled')
lblue=m('Fort Lodge / indigo sign','1B488D','paint')
rred=m('Fort Lodge / red arrow','B73A2F','paint')
enamel=m('Fort Lodge / white edge','E2DCD0','paint')
chalk=m('Fort Lodge / small letters','DDD3BF','paint')
def bevel(x,y,z,w,h,R,col):
    a=w/2;v=min(.046,h*.233)
    def rim(W,Z):return [(x+i*W,y+j*W,Z) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
    verts=rim(a-R,z)+rim(a,z+v)+rim(a,z+h-v)+rim(a-R,z+h)
    fs=[(3,2,1,0),(12,13,14,15)]
    for i in range(3):
        for j in range(4):
            u=4*i+j;U=4*i+(j+1)%4
            fs.append((u,U,U+4,u+4))
    mesh(verts,fs,col)
def pier_body(x,side,r):
    z=RISE-.24
    box(x,0,z+1.582,1.038,1.034,3.159,gap)
    bevel(x,0,z,1.267,.516,.047,r.choice(mellow))
    z+=.501
    for i in range(7):
        h=.322 if i<6 else .369
        w=1.189+r.uniform(-.012,.012)
        mat=r.choice(slips[(i<2)*2:])
        if i==0:mat=r.choice(mellow)
        bevel(x,0,z,w,h-.011,.039,mat)
        for k in range(4):
            with frame(x,0,0,k*pi*.5):
                if (i+side+k)%3!=1:
                    j=r.uniform(-.307,.379)
                    bar(j,-w*.5,z+h*.493,.009,.008,h-.062,gap)
                if r.random()<.81:
                    runnels(r,r.uniform(-.374,.381),-w*.5-.002,z+h-.04,.074,r.uniform(.105,.246),flushed,4)
                for _ in range(r.randrange(2,7)):
                    u=r.uniform(-.529,.528);t=r.uniform(z+.048,z+h-.054)
                    b=r.uniform(.006,.036)
                    face([(u,-w*.5-.001,t),(u+b,-w*.5-.001,t+.003),
                          (u+b*.637,-w*.5-.001,t+b*.316)],r.choice(mellow))
        z+=h
    # Oversailing capital, a dark drip groove and a low weathered top.
    for w,h,e in [(1.213,.072,.013),(1.326,.084,.031),(1.414,.083,.011),
                  (1.45,.114,.017),(1.306,.04,.013),(1.221,.063,.035)]:
        bevel(x,0,z,w,h,e,r.choice(mellow if w>1.36 or w<1.25 else slips));z+=h
    for k in range(4):
        with frame(x,0,0,k*pi*.5):
            for j in range(26):
                v=r.uniform(-.686,.686);l=r.uniform(.005,.038)
                t=z-r.uniform(.162,.194)
                face([(v,-.726,t),(v+l,-.726,t),(v+.64*l,-.726,t-r.uniform(.008,.041))],r.choice(grime))
    # Stone shelf, beneath a separate iron holdfast into the side screen.
    for t in (.327,1.461,2.374):
        box(x-side*.606,0,RISE+t,.167,.074,.086,strap)
def head(x,z,m0,tall=False):
    w=.061 if tall else .041
    for R,d,h in ((.66,-.027,.025),(.84,.008,.021),(.54,.035,.038)):
        cyl(x,0,z+d,w*R,h,m0,9)
    a=.164 if tall else .116
    p=[(x,0,z+.024),(x-w,0,z+.071),(x,-w*.72,z+.073),
       (x+w,0,z+.071),(x,w*.72,z+.073),(x,0,z+a+.062)]
    mesh(p,[(0,j,(j+2)%4+1) for j in range(1,5)]+[(5,j,j%4+1) for j in range(1,5)],m0)
def curl(x,y,z,R,angle,r,s=1):
    # The last turn tapers into a closed scroll instead of stopping on
    # the main square upright.
    p=None
    mat=r.choice(wrought)
    for a in range(21):
        t=a/20
        A=angle+s*t*pi*2.32
        q=(x+R*(1-t*.778)*cos(A),y,z+R*(1-.778*t)*sin(A))
        if p:beam(p,q,.0103-.003*t,mat,5)
        p=q
def screen(w,x,high,left,r,loose=False):
    # Leaf local x from hinge out to the lock, fixed screens from
    # the hinge along the wall. The top rail is a shallow double sweep.
    def top(u):
        t=min(1.,max(0.,u/w))
        return high-.557*(.5-.5*cos(t*pi))+.13*sin(t*pi)**2
    lower=.078 if loose else .057
    for i in (0,1):
        h=top(w*i)+.207
        b=.071 if not i else .048
        box(w*i,0,.5*(lower+h),b,b,h-lower,wrought[0])
        head(w*i,h,wrought[2],True)
        for z in [.107,.567,1.861,h-.074]:
            box(w*i,0,z,b+.033,b+.027,.061,wrought[4])
    n=round(w/.133)
    for j in range(1,n):
        u=w*j/n
        mat=r.choice(wrought);height=top(u)+.117
        box(u,0,.5*(lower+height),.021,.025,height-lower,mat)
        head(u,height,mat)
        for z in [.373,1.491]:
            box(u,0,z,.031,.047,.051,mat)
        stain=r.uniform(.045,.212)
        if loose:
            box(u,0,lower+stain*.5,.0224,.0264,stain,r.choice(scale))
        if j%2==1:
            x0=u-w/n*.5
            curl(x0,.006,.475,.058,pi*.51,r,1)
            curl(x0,.006,top(u)-.134,.06,pi*.5,r,-1)
            if not loose:curl(x0+w/n,.0,top(u)-.164,.071,-pi*.5,r)
    for z in (.106,.373,.589,1.494):
        box(w*.5,-.001,z,w,.046,.036,wrought[3])
    for dy,dz,t in ((0,0,.025),(.016,-.254,.017),(-.016,-.254,.017)):
        for j in range(19):
            a=w*j/19;b=w*(j+1)/19
            beam((a,dy,top(a)+dz),(b,dy,top(b)+dz),t,wrought[0],6)
    for k in (0,1):
        for u in (.129,w-.129):
            curl(u,.005,top(u)-.395,.124,pi*.5,r,-1 if k else 1)
    if loose:
        # Rust collects at the lower horizontal. Avoid colouring the
        # whole face, even the break remains black at the protected end.
        for j in range(26):
            q=r.uniform(.076,w-.097)
            box(q,-.026,.107,.074,.015,.035,r.choice(scale))
            if j<11:box(q,.026,.107,.064,.014,.036,r.choice(scale))
        for x in (.119,w-.135):
            beam((x,0,.391),(x,0,1.307),.018,iron,7)
        box(w-.014,.064,.39,.056,.078,.52,strap)
        box(w-.016,.059,.266,.093,.109,.062,scale[7])
def plate_notice(x,z,r):
    box(x,-.092,z,.315,.073,.442,stock[3])
    for a in (-.16,.162):
        box(x,-.137,z+a,.304,.012,.022,night)
    for j in range(5):
        box(x,-.131,z+.079-j*.032,.158+r.uniform(-.017,.087),.011,.009,wrought[3])
def banner(x,z):
    w=.692
    box(x,-.078,z,.715,.057,.79,enamel)
    bar(x,-.119,z,.669,.025,.748,lblue)
    for sign in (-1,1):
        l=.547 if sign<0 else .396
        with frame(x+.13*sign,-.142,z,0.,pi if sign==1 else 0.):
            mat=rred if sign>0 else enamel
            bar(0,0,-.036,.071,.019,l-.121,mat)
            face([(-.119,-.01,.5*l-.128),(.119,-.01,.5*l-.128),(0,-.01,.5*l+.035)],mat)
    for d in (-1,1):
        box(x,.033,z+d*.287,.724,.094,.026,zinc)
def gates(r):
    setgroup(KERB,'Royal Fort west / gate posts, wings and ironwork')
    with frame(*GATE.place()):
        for j,(a,h) in enumerate(zip(PIERS,HINGES)):
            s=-1 if j==0 else 1
            pier_body(a,s,r)
            post=RISE+.046
            x=h
            with frame(x,0,post,pi if j==0 else 0.):
                screen(abs(a-x)-.578,0,2.512,False,r)
            with frame(x+.053*s,.034,post,pi*.5-.115*s):
                screen(1.927,0,2.458,True,r,True)
            for p in (.276,1.594,2.299):
                box(x,.047,post+p,.213,.127,.054,wrought[1])
                cyl(x+.067*s,.041,post+p,.053,.161,wrought[2],10)
            for t in (.049,.218,2.758,2.829):
                box(x,0,post+t,.162,.134,.064,iron)
            beam((x,0,post+2.407),(x,0,post+3.034),.028,wrought[0],8)
        banner(9.534,75.591)
        plate_notice(10.122,75.74,r)
        plate_notice(4.612,75.671,r)
def build():
    gates(Random(6317735))
