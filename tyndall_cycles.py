"""Open cycle compounds at Physics and 5 Tyndall Ave.

The public lay-by is paved and has ordinary Sheffield hoops. On the
opposite side the front of the service yard supports two-tier rails.
The OSM bike-parking node sits midway along the first of those rails.
"""
from tyndall_ground import *
import streetlife
from north_street import road_z
from math import tau

from tyndall_sites import SOUTH_PITS
tubes=m('Physical sciences / anodised slides','898B88','metal')
handle=m('Physical sciences / worn grips','575249','rubber')
M=m('Physical sciences / rack anchors','4A4743','iron')
soil=m('Street tree / bark chips','4D382C','concrete')
tips=m('Rack end / orange tabs','A65D36','paint')

def wheelchair(p,s,d,reverse=False):
    def stroke(pts,w=.081):
        sign=-1 if reverse else 1
        p.draw([(s+sign*x,d+sign*y) for x,y in pts],w)
    stroke([(-.087+.394*cos(q),-.192+.401*sin(q)) for q in np.linspace(.193*pi,2.044*pi,27)],.096)
    stroke([(-.153,.438),(-.046,-.084),(.382,-.083),(.536,-.346),(.684,-.299)],.102)
    stroke([(-.071,.143),(.236,.146)],.079)
    stroke([(-.174+.093*cos(q),.584+.097*sin(q))for q in np.linspace(0,tau,16)],.134)

def markings(p):
    # Inside the turning head, not in the carriageway. Align the last two
    # bay corners with the jamb of the actual open passage through the lab.
    for s in (75.17,78.245,79.68,82.513,83.738,86.406,87.785,90.639,91.978,94.14):
        p.draw([(s,-15.684),(s,-20.26)],.076)
    p.line(75.18,94.18,-20.266,.071)
    p.line(75.18,94.18,-15.651,.086)
    for a,b in ((78.245,79.68),(82.513,83.738),(86.406,87.785),(90.639,91.978)):
        p.lattice(a,b,-20.119,-15.762,p.c.straw,1.463)
    p.lattice(75.208,93.953,-15.42,-11.688,p.c.white,3.16)
    p.lattice(78.036,79.279,-11.534,-7.175,p.c.straw,1.33)
    p.draw([(75.144,-11.683),(75.144,-7.247),(77.928,-7.247)],.093)
    p.draw([(91.731,-7.203),(93.894,-7.203),(93.894,-11.113)],.087)
    wheelchair(p,76.594,-9.876)
    wheelchair(p,76.576,-17.344,True)
    wheelchair(p,81.121,-17.245,True)

def rack(s,d,r,n,occupied,upper):
    # Independent base plates are set into the slope. Only the top beam is
    # shared. Each running channel and wheel guide sits on that same datum.
    x0=-.5*(n-1)*.482
    z=max(level(s+u,d+v)for u in (x0,0,-x0) for v in (-.852,.852))+.017
    with planter_frame(s,d,-1,z):
        for x in (x0-.193,-x0+.193):
            for y in (-.657,.664):
                box(x,y,.633,.06,.06,1.546,tubes)
                box(x,y,-.015,.175,.174,.048,M)
                beam((x,y,.757),(x,0,1.315),.023,tubes,8)
        for y in (-.703,.715):
            box(0,y,1.305,-2*x0+.441,.066,.094,tubes)
            box(0,y,.017,-2*x0+.482,.077,.045,M)
        for i in range(n):
            u=x0+i*.482
            for tier in (0,1):
                x=u+(.106 if tier else -.056)
                h=1.363 if tier else .044
                reach=r.uniform(-.091,.116) if tier else 0.
                with frame(x,reach,h,pi/2 if (i+tier)%2==0 else -pi/2):
                    box(0,0,0,1.961,.113,.036,tubes)
                    for y in (-.053,.053):
                        box(0,y,.029,1.959,.014,.043,tubes)
                        beam((-.843,y,.036),(-.77,y,.357),.014,pewter,7)
                        beam((-.77,y,.357),(-.491,y,.063),.014,pewter,7)
                        beam((.249,y,.048),(.552,y,.381),.017,pewter,7)
                        beam((.552,y,.381),(.946,y,.047),.017,pewter,7)
                    if tier:
                        box(.984,0,.003,.057,.132,.069,tips)
                        beam((.942,-.126,0),(.942,.126,0),.023,handle,8)
                    if i in (upper if tier else occupied):
                        with frame(.027,0,.031):
                            streetlife._bike(6152+r.randrange(416),stand=False)

def island(r):
    setgroup(KERB,'Tyndall / island hoops and ticket machine')
    for s in (73.538,79.586):
        with planter_frame(s,3.421):
            cyl(0,0,.398,.081,.983,midnight,14)
            cyl(0,0,.073,.119,.194,midnight,14)
            cyl(0,0,.867,.095,.048,pewter,12)
            cyl(0,0,.938,.127,.069,midnight,14,.078)
    for i in range(6):
        s=74.377+i*.874
        with planter_frame(s,3.32):
            with frame(0,0,.006,r.uniform(-.147,.117)+pi*(.5+i%2)):
                streetlife._bike(4408+i*11)
    with planter_frame(76.6,4.567):
        box(0,0,.868,.388,.246,1.831,midnight)
        box(0,-.135,1.491,.331,.031,.365,matt)
        box(0,-.162,1.544,.238,.018,.11,zincdark)
        box(0,-.159,1.113,.139,.023,.034,pewter)
        cyl(0,0,1.796,.249,.087,midnight,8,.171)

def pits(r):
    from channel_stone import fallen
    setgroup(KERB,'Tyndall / square tree wells')
    keep=[]
    for s,d,w,h in SOUTH_PITS:
        for j in range(4):
            for k in range(3):
                a=s-w*.5+w*j/4;b=d-h*.5+h*k/3
                bed(a,a+w/4,b,b+h/3,lambda x,y:level(x,y)+.004,.068,soil)
        for j in range(104):
            x=s+r.uniform(-.49,.49)*w;y=d+r.uniform(-.49,.49)*h
            if hypot(x-s,y-d)<.129:continue
            keep.append((*raise_at(x,y,.004),r.random()*tau,r.uniform(.029,.068),r.random()<.548))
    kit.flush()
    fallen('Tyndall / square tree wells',('concrete','paving'),keep,937)
    keep=[]
    for j in range(1104):
        s=r.gauss(r.choice((55.64,62.53,70.28,77.218,83.187,86.618)),5.377)
        d=-4.12+r.triangular(.062,.311,.097)
        if not 35.06<s<92.722:continue
        x,y=pos(s,d)
        h=road_z(x,y)
        if h==None:continue
        keep.append((x,y,h,r.uniform(-.331,2.644),r.uniform(.024,.062),r.random()<.595))
    fallen('University hill paving / Tyndall channel',('asphalt',),keep,938)
def build():
    r=Random(539721);streetlife._init()
    setgroup(KERB,'Physics / two tier rails')
    rack(82.724,-8.138,r,8,[0,1,3,5,7],[2,6])
    rack(88.013,-8.16,r,8,[0,1,2,4,7],[5])
    with planter_frame(90.688,-8.047,-1):
        cyl(0,0,.407,.081,1.003,midnight,12)
        cyl(0,0,.909,.093,.063,pewter,12)
        box(0,0,.032,.48,.458,.068,treads[3])
    island(r)
    pits(r)
