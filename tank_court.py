"""The small hardstanding at the south Biomedical entrance.
Runoff from the bicycle court, a narrow motorcycle bay and the
arched iron gate ahead of the descent to the sunken service yard.
"""
from tank_landing import *
from tank_stairs import level
from tank_green import cold,wire
from walk_objects import scraps
from road_skin import Joined,footway,COURSE,FILM
from road_type import stencil
from park_repairs import zig
import kit

ash=m('Close / worn bitumen','5C554F','asphalt.refill')
grey=m('Close / fine aggregate','6A625A','asphalt.refill')
split_ash=m('Close / driveway joint','423F39','road.split')
oldpatch=m('Close / pavement repair','797062','asphalt.refill')
salmon=m('Close / faded rose','A9686B','marking.faded')
limestone=m('Close / weathered ochre','C19C50','marking.faded')
chalk=m('Close / bay','A8A69F','marking.chalk')
moss=colours('Close / encrustation','645B46 4C4836 4F553C 55513E','concrete')
def on(p):
    x,d=p
    return (*CANT.point(x,d),level(x,d))
def field(title):
    # A pavement inlay has to conform to concrete, not to the hidden
    # road below. Keep its paint margin and material intact.
    p=Joined('Tankard hardstand / '+title)
    p.surface=footway()
    return p
def mc(p,r):
    # In the October panorama the dark surface fills the whole apron
    # on the yard side, all the way to the safety rail of the sunken walk.
    for u,v,d,D in [(-3.764,5.062,-22.952,-18.932),(-1.349,1.044,-18.932,-17.674)]:
        m=ceil((v-u)/.524);n=ceil((D-d)/.497)
        for i in range(m):
            for j in range(n):
                x=u+(v-u)*i/m;y=d+(D-d)*j/n
                p.patch([(x,y),(x+(v-u)/m,y),(x+(v-u)/m,y+(D-d)/n),(x,y+(D-d)/n)],ash,COURSE,on)
    def line(q,w=.066,c=salmon):p.stroke(q,w,c,FILM,on)
    for d in (-22.708,-20.743,-18.991):
        line([(-.87,d),(2.214,d),(4.859,d)],.064,limestone if d<-22.7 else salmon)
    line([(-.844,-22.711),(-.844,-19.009)],.067,limestone)
    line([(.477,-22.695),(.477,-19.043)],.067,limestone)
    for i in [-.017,1.117,2.224,3.388,4.57]:
        d=-22.655+i
        a=max(-.84,-.84-i);b=min(.477,-.842+(-19.037-d))
        if b-a>.037:line([(a,d+a+.84),(b,d+b+.84)],.064,limestone)
    def txt(x,y):return .97+y,-21.527+x
    for char,t in [('M',-.234),('C',.243)]:
        stencil(p,char,lambda x,y:txt(x+t,y),.315,.493,chalk,.123,on)
    line([txt(-.063,-.227),txt(.07,.231)],.041,chalk)
def drainage(r):
    # The doorway and cycle line can drain to the shallow gully along
    # the corner. Slot covers sit higher than the patches, not the kerb.
    with frame(*CANT.place()):
        for i in range(9):
            x=-1.128+i*.66;X=x+.65
            d=-10.404;D=-10.238
            z=lambda x,d:level(x,d)+.006
            rect(x,X,d,D,z,.053,lead)
            for j in range(17):
                t=x+.017+j*.037
                rect(t,t+.018,d+.019,D-.018,lambda t,d:z(t,d)+.002,.009,pitch)
            for k in range(3):
                t=r.uniform(x,X)
                leaf(t,-D,z(t,D)+.004,r)
        for x,d in ((.407,-12.418),(.852,-17.831),(3.416,-21.466)):
            with frame(x,-d,0,r.uniform(-.081,.071)):
                u=r.choice([.41,.614]);v=.61
                def z(a,t):return level(x+a,d+t)+.009
                for a,b in [(-.5,-.44),(.44,.5)]:
                    rect(a*u,b*u,-v*.5,v*.5,z,.061,iron)
                    rect(-u*.44,u*.44,a*v,b*v,z,.061,iron)
                rect(-u*.44,u*.44,-v*.44,v*.44,lambda i,j:z(i,j)-.002,.051,lead)
                for t in np.arange(-v*.4,v*.39,.043):
                    for a in np.arange(-u*.36,u*.29,.072):
                        b=a+.04
                        h=z(a,t)+.0003
                        beam((a,-t,h),(b,-t-.014,h),.0035,pitch,5)
                for a in (-1,1):
                    bar(a*u*.333,0,z(a*u*.333,0),.018,.063,.004,pitch)
def patina(p,r):
    def join(q,w,c=split_ash,step=.288,fuzz=.026):
        p.stroke(list(zig(q,r,step,fuzz)),w,c,FILM,on)
    for a,b,d,D,col in [(-1.172,.696,-15.367,-14.848,oldpatch),
                          (.724,1.191,-18.447,-14.628,oldpatch),
                          (3.917,4.437,-14.494,-10.391,oldpatch),
                          (-1.142,4.947,-10.711,-10.355,grey)]:
        n=max(1,round((D-d)/.429))
        for k in range(n):
            u=d+(D-d)*k/n;v=d+(D-d)*(k+1)/n
            p.patch([(a,u),(a,v),(b,v),(b,u)],col,COURSE,on)
        for x in [a,b]:join([(x,d),(x,D)],.013)
        join([(a,D),(b,D)],.009)
    for pts in (((1.227,-13.86),(1.564,-13.991),(1.762,-13.844),(2.313,-14.034)),
                 ((2.911,-17.093),(2.811,-16.909),(1.613,-16.638),(1.131,-16.827)),
                 ((-1.163,-16.761),(-.587,-16.307),(.284,-16.148),(.717,-16.23)),
                 ((3.178,-13.722),(3.026,-12.184),(3.21,-11.639),(2.938,-10.667)),
                 ((.39,-12.33),(.014,-12.329),(-.44,-11.451),(-.344,-11.095))):
        join(pts,.011,split_ash,.436,.127)
    with frame(*CANT.place()):
        for j in range(583):
            if j%4==0:
                x=r.uniform(.12,4.961);d=-10.297-r.random()**2*.812
            elif j%3==0:
                x=5.106-r.random()**2*.631;d=r.uniform(-14.337,-10.37)
            elif j%2==0:
                x=-1.133+r.random()**2*.863;d=r.uniform(-14.535,-10.373)
            else:
                x=r.uniform(-1.102,3.991);d=r.uniform(-14.533,-11.197)
            z=level(x,d)+.010
            if j%3==0:leaf(x,-d,z,r,length=r.uniform(.026,.103))
            else:sphere(x,-d,z-.003,r.uniform(.004,.036),r.uniform(.007,.021),.007,r.choice(moss),5,3)


def portal():
    # Centred on the clear opening of the two flanking rails, not on
    # the line joining the upper road to the door. Separate arched iron leaves.
    with frame(*FLIGHT_A.place()):
        with frame(-.384,0,YARD,pi/2):
            for i in [-1,1]:
                x=1.039*i
                box(x,0,.938,.071,.078,2.168,cast)
                box(x,0,.052,.143,.154,.177,cast)
                box(x,0,1.981,.111,.109,.093,cast)
                box(x,0,1.243,.082,.082,.061,lead)
                # Dished head matching the two radii of the outer hoop.
                with frame(x-i*.044,0,0,pi if i>0 else 0):
                    def crown(t):return 1.909+.588*max(0.,1.-((.99-t)/.98)**2)**.5
                    for t in (0.,.97):
                        cyl(t,0,(.092+crown(t))*.5,.023,crown(t)-.092,cold,9)
                    for t in np.linspace(.093,.884,9):
                        bottom=.121
                        cyl(t,0,(bottom+crown(t))*.5,.011,crown(t)-bottom,cold,8)
                    for h in [.132,.364,1.739]:
                        beam((0.,0,h),(.974,0,h),.019,cold)
                    for t in np.linspace(.0,.889,12):
                        beam((t,0,crown(t)),(t+.081,0,crown(t+.081)),.02,cold,9)
                    for h in (.269,1.483):
                        cyl(0,0,h,.041,.157,lead,9)
                        cyl(0,0,h+.073,.043,.019,wire,9)
                        beam((0,0,h),(-.07,0,h),.023,lead,8)
                    if i<0:
                        bar(.943,0,.928,.137,.067,.195,cast)
                        beam((.941,.024,.964),(.941,.091,.964),.012,steel)
                        beam((.941,.091,.964),(.812,.091,.964),.014,steel)
            for w,h in [(1.036,.728),(.929,.618)]:
                points=[(w*cos(a),0.,1.938+h*sin(a))for a in np.linspace(0,pi,25)]
                for a,b in zip(points,points[1:]):beam(a,b,.026 if w>1 else .014,cold,9)
                if w<1:
                    for side in (-1,1):beam((side*.928,0.,1.948),(side*1.039,0.,1.911),.019,cast)
                else:
                    for a in np.linspace(.031,pi-.031,16):
                        beam((w*cos(a),0,1.938+h*sin(a)),(.929*cos(a),0,1.938+.618*sin(a)),.011,cast,6)
def build():
    r=Random(772324)
    p=field('lower medical gate')
    mc(p,r)
    setgroup(KERB,'Tankard / drains and repairs')
    drainage(r)
    patina(p,r)
    portal()
    p.commit()
