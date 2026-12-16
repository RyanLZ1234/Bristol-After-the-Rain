"""University Walk from the Woodland Road turn to the workshop.
Station s increases downhill, d points to the houses. The University
Walk text in the panoramas is an overlay and is intentionally absent.
"""
from random import Random
from math import sin,cos,atan2,ceil
import numpy as np
from kit import mat
from road_skin import FILM,COURSE
from lodge_axis import lane,west,eased
from tank_paint import chipper,turns,arrow,chair,figure,axis,digits
from park_repairs import zig
from road_type import stencil

digits.setdefault('W',[(.012,.94),(.233,.062),(.485,.64),(.777,.065),(.993,.933)])
def double(p,start,end,f,width,c):
    for t in (.0,.124):
        p.line(start,end,lambda s:f(s,t),width,c)
    for s in (start,end):
        p.draw([(s,f(s,-.022)),(s,f(s,.149))],.052,c)

def drive(p):
    straw=mat('Lodge / canary lines','DEC27E','marking.faded')
    old=mat('Lodge / faded line','A5884E','marking.faded')
    age=chipper(p)
    for side in (-1,1):
        for a,b in [(70.557,75.571),(78.,91.169),(97.,104.)]:
            age(.5*(a+b),side*1.611,b-a,.272,int((b-a)*3.5),.068)
        double(p,69.498 if side<0 else 60.324,110.624,lambda s,t:side*(1.654-t),.047,straw)
    p.lattice(57.424,59.601,-1.573,1.608,old,1.779)
    # Short crumbled line on the entrance to the shed service loop.
    from north_course import Course
    loop=Course([104058439])
    for w in (1.522,1.66):
        p.mark.strip(32.633,44.826,w,.052,old,transform=loop.world)
    def diag(s,d):
        return loop.world((s,d))
    for s in [40.621,45.532]:
        p.mark.stroke([(s,-1.694),(s,1.787)],.082,straw,transform=loop.world)
    for u in np.arange(37.73,45.33,1.543):
        a=max(40.621,u);b=min(u+3.43,45.531)
        if b-a>.091:
            p.mark.stroke([(q,-1.676+q-u)for q in np.linspace(a,b,10)],.081,straw,transform=loop.world)
    patches(p,True)
def patches(p,drive=False):
    # Distinct hand repairs at the junction, a sawn transverse trench
    # beyond the double yellow and a long ravelled edge along the bays.
    r=Random(52761)
    a=mat('U Walk / service reinstatement','3C3938','asphalt.refill')
    b=mat('U Walk / wet bays','414040','asphalt.refill')
    c=mat('U Walk / worn service track','554F4A','asphalt.refill')
    tar=mat('U Walk / rail gap','292728','road.seal')
    crack=mat('U Walk / map cracking','343130','road.split')
    jobs=[(73.445,76.434,-1.821,-.775,.03,a),(85.433,96.51,-1.927,-1.597,-.056,c),
          (93.04,96.881,.279,1.793,-.29,b)] if drive else [
         (3.507,5.76,-2.095,1.149,.531,a),(6.81,8.68,1.062,3.524,.225,c),
         (7.674,11.412,-4.44,-2.239,.173,b),(16.624,18.389,-5.317,1.972,-.074,a),
         (14.123,25.408,-5.751,-.724,-.055,b),(21.715,29.44,-1.628,-.607,-.15,c),
         (28.719,47.848,-4.073,-1.058,-.499,b),(33.824,37.18,.14,1.354,-.118,a),
         (49.327,57.29,-6.92,-4.412,.71,c),(53.918,63.271,-3.278,-2.591,.418,a),
         (65.766,75.495,-7.311,-4.757,.258,c),(81.63,89.19,-.779,.314,.131,b),
         (93.469,98.331,.053,1.138,-.089,a),(96.712,102.774,-3.72,-1.627,-.394,c),
         (109.126,123.724,-7.498,-3.783,.361,a),(114.44,118.08,-3.83,-2.47,.121,b),
         (122.668,125.368,-6.142,-2.771,.163,c)]
    for i,(u,v,l,h,d,m) in enumerate(jobs):
        lines=[]
        for k,o in enumerate([l,h]):
            pts=[]
            for f in np.linspace(0,1,ceil((v-u)*3.1)+2):
                dev=.109 if k and i in (3,6,11,12,14,15) else .019
                pts.append((u+f*(v-u),o+d*f+r.uniform(-dev,dev)))
            lines.append(pts)
        for j in range(1,len(lines[0])):
            p.mark.patch([lines[0][j-1],lines[1][j-1],lines[1][j],lines[0][j]],
                         m,COURSE,p.map,[-1.,1.,1.,-1.])
        if i%3 or i==0:
            p.draw(list(zig(lines[1],r,.363,.093)),.019,tar)
        for also in range(i%3):
            x,y=r.choice(lines[also])
            p.draw(list(zig([(x,y),(x+r.uniform(-.2,.4),y+.352),(x+r.uniform(-.3,.61),y+.758)],r,.211,.419)),.013,crack)
    if not drive:
        for s,d,w in [(6.78,-.541,1.324),(18.55,-.26,1.427),(51.391,-1.032,.729),
                      (94.972,.281,.586),(112.33,-2.368,1.707),(119.8,.027,1.185)]:
            for j in range(7):
                a=r.uniform(-.74,.68)*w
                start=(s+r.uniform(-w,w),d+a)
                end=(s+r.uniform(-w,w),d+r.uniform(-w,w))
                p.draw(list(zig([start,end],r,.117,.353)),r.uniform(.008,.016),crack)

def parking(p):
    buff=mat('U Walk / ochre slot','CAAB61','marking.ochre')
    yellow=mat('U Walk / gold hatch','DFBC61','marking.ochre')
    old=mat('U Walk / dull yellow','AB925D','marking.faded')
    rose=mat('U Walk / faded rose','A76E70','marking.faded')
    silver=mat('U Walk / exhausted white','A9A49B','marking.faded')
    chalk=mat('U Walk / white bars','CECBC0','marking.chalk')
    r=Random(13092)
    age=chipper(p)
    for j in range(10):
        p.draw([(4.113+j*.048,-3.988+j*.84),(4.136+j*.048,-3.557+j*.84)],.153,chalk)
    for side,end in [(-1,13.062),(1,16.123)]:
        double(p,4.305,end,lambda s,t:lane(s,side)-side*(.188+t),.055,buff)
    for s,d,v,q in [(7.245,-.076,1.001,11.371),(50.769,.223,.823,54.946),
                    (95.532,-.221,.847,99.663),(123.426,-.131,.803,126.972)]:
        turns(p,s,d,v,silver if s>10 else chalk,age)
        arrow(p,q,d,3.683*v,chalk,age)
    def lip(s):
        return -.303-.681*eased((s-14.)/19.11)-.611*eased((s-38.)/18.266)-.503*eased((s-64.)/31.428)
    def bay(a,b,num,c,skew,chairmark=False,cage=False,wear=1.):
        # s is measured along the open edge. Stagger the ends where
        # the diagonal slot meets its neighbour. Most of the dividing
        # stripes survive as four short L shapes, not complete boxes.
        def uv(s,t):
            v=s+t*skew
            return v,(1.-t)*lip(s)+t*(lane(v,-1)+.137)
        mid=.5*(a+b)
        q=atan2(skew,lip(mid)-lane(mid+skew,-1)-.137)
        faded=lambda x,y,w,h,n:age(x,y,w,h,int(n*wear),.112,-.415)
        if num:
            x,y=uv(mid,.063)
            faded(x,y,1.236,.511,17)
            figure(p,axis(x,y,q),num,c,.306 if len(num)>3 else .335)
        if chairmark:
            x,y=uv(mid,.314)
            faded(x,y,1.781,1.354,54)
            chair(p,axis(x,y,q),c,1.197)
        for s,dr in ((a,1),(b,-1)):
            for h in (0.,1.):
                x,y=uv(s,h)
                faded(x,y,.993,.377,14)
                p.draw([uv(s,h),uv(s+dr*(.617 if not cage else .719),h)],.071,c)
            for lo,hi in ([(0,1)] if cage else [(0,.13),(.882,1)]):
                p.draw([uv(s,t)for t in np.linspace(lo,hi,8)],.069,c)
        if not cage:return
        p.draw([uv(s,1.)for s in np.linspace(a,b,8)],.081,c)
        p.draw([uv(s,0.)for s in np.linspace(a,a+.643,4)],.081,c)
        for s in [a-1.251,b]:
            for shift in (0,1.251):
                p.draw([uv(s+shift,t)for t in np.linspace(-.141,1.,8)],.078,c)
            p.draw([uv(s,-.141),uv(s+1.251,-.141)],.078,c)
            for t in np.arange(-.141,.889,.25):
                p.draw([uv(s,t),uv(s+1.251,t+.163)],.077,c)
        p.draw([uv(a,-.141),uv(b,-.141)],.078,c)
        for j in range(3):
            p.draw([uv(a+.883*j,-.141),uv(a+.627+.883*j,.0)],.072,c)
    for j in range(12):
        a=14.069+j*2.962
        num=['','UW6','UW7','','UW9','','','','','','','UW12'][j]
        bay(a,a+2.962,num,buff if j<5 else old,-1.741-.655*eased((j-1.)/6.),j in (1,2,5),False,.74 if j<4 else 1.788)
    for a,n in [(51.259,'UW13'),(55.35,'UW14'),(89.376,'UW18'),(93.467,'UW19'),(97.558,'UW20')]:
        bay(a,a+2.84,n,yellow,-2.55,True,True,.713 if a>61 else 1.325)
    for j in range(9):
        a=60.613+3.042*j
        bay(a,a+3.042,'',rose if j<6 else silver,-2.606,False,False,1.613)
    for q in np.arange(61.,83.727,.551):age(q,lip(q)+.408,.42,.128,7,.102)
    p.line(61.,83.722,lambda s:lip(s)+.408,.064,rose)
    for j in range(6):
        a=101.798+j*3.626
        bay(a,a+3.626,['','UW21','UW22','UW23','',''][j],old if j%2==0 else buff,-2.722,j in (1,2,3),False,2.131)
    patches(p)
