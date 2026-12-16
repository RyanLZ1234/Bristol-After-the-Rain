"""The winter garden at Woodland Road and two enclosed gardens on
University Walk. Locations are interpreted from the surface model and
the photographs, not surveyed tree positions. Units are metres.
"""
from oat_court import *
from north_gardens import instance
from lodge_plant import bush
from walk_leaves import sprig
import numpy as np
import kit
wallbase=colours('43 / pavement pioneers','404928 516232 5C6427 475A2E 5C642E 63623D 666529','leaf')
mulch=colours('43 / spring moss','495029 464A2C 51572C 4E502C 4E532D 5E6141','leaf')
blade=colours('43 / arrow bamboo','2A462D 354B23 3B5329 42562C 3D5027 4F6131 41572A 4B5B2B 696C35 44512C 797643','leaf')
culm=colours('43 / nodes','6A6C3A 687635 7C7641 71743A 525D2D 826E45','bark')
def line_d(s):
    return np.interp(s,*np.array(LINE[-1:4:-1]).T)
def westbank(s,u):
    return pt(s,line_d(s)-u)
def crowns():
    # Location, ground-to-apex, template and width correction.
    a=[(-30.301,.437,6.351,2,.824),(-11.674,1.404,10.268,0,1.047),
       (-9.253,1.964,6.699,0,.827),(22.873,2.724,10.353,2,1.038),
       (31.21,4.257,10.661,2,.957),(38.446,3.617,7.77,0,1.163),
       (44.818,3.014,6.55,0,1.144),(47.661,4.817,9.543,0,1.102),
       (55.927,2.696,5.012,1,.973)]
    roots=[(*westbank(s,d),h,k,w)for s,d,h,k,w in a]
    roots.extend((*pt(s,d),h,k,w)for s,d,h,k,w in [
           (33.659,1.438,8.143,2,.689),(53.819,.543,8.309,0,1.173),
           (59.484,2.369,7.556,0,1.171),(64.648,4.125,5.073,1,.966)])
    return roots
def bamboo(seed):
    r=Random(61173+seed)
    # Points are metre sized. Bending culms carry paired, alternate
    # sets of lanceolate leaves, with new branchlets from each node.
    for i in range(15):
        a=r.random()*tau
        k=r.uniform(.14,.49)
        t=cos(a);v=sin(a)
        x0=k*t;y0=k*v
        height=r.uniform(2.871,4.574)
        n=round(height/.264)
        old=(x0,y0,-.291)
        for j in range(n+1):
            f=j/n
            x=x0+t*f*f*r.uniform(.58,.73);y=y0+v*f*f*r.uniform(.423,.58)
            z=f*height
            radius=.0143-.0097*f
            beam(old,(x,y,z),radius,r.choice(culm),5,radius*.929)
            old=x,y,z
            cyl(x,y,z,radius+.002,.024,r.choice(culm),6)
            if f<.197:continue
            for b in (1,-1):
                g=a+2.413*j+b*r.uniform(.69,1.481)
                dx=cos(g);dy=sin(g)
                w=r.uniform(.231,.424)
                h=r.uniform(.048,.273)
                beam((x,y,z),(x+w*dx,y+w*dy,z+h),.0041,r.choice(culm),4,.001)
                points=[];polys=[];tones=[]
                for j1 in range(11):
                    p=.319+.0674*j1
                    X=x+p*w*dx;Y=y+p*w*dy;Z=z+p*h
                    beta=g+(-1 if j1%2 else 1)*r.uniform(.497,1.178)
                    u=cos(beta);v1=sin(beta)
                    L=r.uniform(.112,.237);W=L*r.uniform(.047,.091)
                    ang=r.uniform(-.92,.396)
                    base=len(points)
                    for dist,side,fold in [(0,0,0),(.36,-1,0),(.715,-.724,0),(1.,0,0),(.39,1,0),(.54,0,.035)]:
                        points.append((X+u*L*dist-v1*W*side,Y+v1*L*dist+u*W*side,
                                       Z+L*(ang*dist+.68*dist*(1.-dist)+fold)))
                    tone=r.choice(blade)
                    for q in ((0,1,5,4),(1,2,3,5),(3,4,5)):
                        polys.append([base+i for i in q]);tones.append(tone)
                mesh(points,polys,tones)
def clump(x,y,z,r,size):
    # A few centimetres, rooted only in protected joints.
    for k in range(r.randint(4,14)):
        a=r.random()*tau
        u=cos(a);v=sin(a)
        n=r.uniform(.37,1.31)*size
        w=r.uniform(.041,.166)*n
        h=n*r.uniform(.283,1.18)
        p=(x,y,z-.003)
        q=(x+.416*u*n+v*w,y+.416*v*n-u*w,z+h*.677)
        Q=(x+.41*u*n-v*w,y+.41*v*n+u*w,z+h*.647)
        m=(x+.43*u*n,y+.43*v*n,z+h*.79)
        tip=(x+u*n,y+v*n,z+h)
        mesh([p,q,Q,m,tip],[(0,1,3),(0,3,2),(1,4,3),(3,4,2)],r.choice(wallbase))
def grit(E,r,reach):
    # Leave dead spots around thresholds. The fringe follows the bond
    # and location of each toe, fading out into grit across the pavement.
    t=.0
    while t<E.w:
        t+=r.uniform(.19,.73)
        a,b=E.point(t,reach+.011)
        z=floor_z(a,b)
        if r.random()<.34:clump(a,b,z,r,r.uniform(.027,.085))
        for i in range(r.randrange(11,42)):
            x,y=E.point(t+r.gauss(.0,.108),reach+min(.276,abs(r.gauss(.016,.089))))
            h=floor_z(x,y)
            if abs(h-z)>.081:continue
            l=r.uniform(.003,.026)
            col=r.choice(r.choice([flake,mulch,earth,flake]))
            sphere(x,y,h+.0006,l,r.uniform(.003,.013),l*.277,col,5,3)
        if r.random()<.31:
            for j in range(8):
                s,d=local(*E.point(t+r.uniform(-.191,.143),reach+r.uniform(.028,.192)))
                litter(s,d,r,.616)
def banks():
    pool={};r=Random(6646347)
    def cluster(p,k,h,w=.881,on=None):
        x,y=p
        if on is None:
            z=through(x,y,'grass')
            if z is None:return
        else:z=on
        turn=r.random()*tau
        instance(pool,k,'43 / garden understorey '+str(k),(x,y,z-.056),
                 (w*r.uniform(.92,1.121),w*r.uniform(.841,1.086),h),turn,
                 lambda:bush(k,Random(8565+k)))
    # Dense hedge, including gaps at the trees and below bay windows.
    for s in np.arange(-13.556,21.726,.327):
        d=r.uniform(.641,.846)
        k=r.choice((10,10,10,2))
        h=1.067+.068*sin(s*1.22)+r.uniform(-.064,.059)
        if 7.4<s<11.3:h*=.779
        if -5.6<s<-3.7:h*=.842
        cluster(westbank(s,d),k,h,.983)
    for s0,s1,l,L in [(-14.284,-7.213,1.079,2.219),(15.774,32.731,.721,2.072),
            (31.212,51.098,1.891,2.627),(51.31,57.869,.684,1.728)]:
        for _ in range(round((s1-s0)*9.4)):
            s=r.uniform(s0,s1);d=r.uniform(.49,4.481)
            k=r.choice((0,2,2,3,4,6,6,7,10))
            h=r.uniform(l,L)
            if k==7:h*=.39
            cluster(westbank(s,d),k,h,r.uniform(.714,1.42))
    for i in range(97):
        s=r.uniform(32.174,49.537)
        x,y=westbank(s,r.uniform(.892,5.141))
        z=through(x,y,'grass')
        if z is None:continue
        k=21+i%3
        h=r.uniform(.727,1.188)
        instance(pool,k,'43 / bamboo '+str(k),(x,y,z-.103),(.817,.831,h),r.random()*tau,lambda:bamboo(k))
    for i in range(124):
        s=r.uniform(49.515,68.76)
        d=r.uniform(-3.682,3.936)
        cluster(pt(s,d),r.choice((0,2,3,5,6,7,9)),r.uniform(.827,1.948),r.uniform(.722,1.173))
    for i in range(43):
        s=r.uniform(32.345,34.957);d=r.uniform(-.126,2.56)
        cluster(pt(s,d),r.choice((2,3,7,9)),r.uniform(.197,.521),r.uniform(.384,.747),69.538)
    # Mass behind the low inner retaining wall beside the flight.
    for i in range(41):
        s=r.uniform(30.427,35.509);d=r.uniform(-2.355,-.971)
        cluster(pt(s,d),r.choice((0,2,4,7,9,10)),r.uniform(.462,1.193),r.uniform(.562,1.043),here(s,d))
def edges(r):
    setgroup(GARDEN,'43 / splash, broken lime and seedlings')
    for E in mainwall():grit(E,r,.218)
    for E in [east(38.729,41.261,-4.226),east(42.762,48.271,-4.231),
              east(29.734,36.311,-4.149),east(18.559,29.331,-4.036),
              east(9.339,16.537,-3.97),north(9.271,2.453,8.779),
              north(38.086,4.39,8.961),east(33.153,37.971,8.997)]:
        grit(E,r,.014)
    for x in (13.415,23.451,31.793,42.055):
        for i in range(19):
            s=x+r.gauss(.0,.366)
            d=(-4.232 if s>36.4 else -4.089 if s>28.994 else -4.028 if s>16.441 else -3.985)-r.uniform(.034,.243)
            clump(*pt(s,d),here(s,d),r,r.uniform(.019,.089))
    for i in range(2360):
        s=r.uniform(-9.45,53.31);d=line_d(s)-r.uniform(.267,2.314)
        x,y=pt(s,d);z=through(x,y,'grass')
        if z is None:continue
        clump(x,y,z,r,r.uniform(.04,.132))
def build():
    banks()
    edges(Random(118439))
