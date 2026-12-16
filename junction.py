"""Road inlays, footways and joint treatments at the old crossroads.
Both the marking strokes and the physical courses follow the localised
kerbs and the existing terrain in BNG. No new footprint or road survey.
"""
from math import sin,cos,pi,atan2,tau,ceil,hypot,dist
from functools import lru_cache
from random import Random
import numpy as np
import parkbed,bridge_grade as g
from street_curve import sweep,fair_tail
from road_skin import Inlay,Joined,FILM,COURSE,footway,asphalt,line,clip
from kit import mat

def coord(p):
    return g.world(p[0],-p[1],12.427)
def xy(p):
    x,y=g.local(p)
    return (x,-y)

@lru_cache(None)
def chain(no):
    # Residual survey chords less than 30 mm long must not turn a stripe
    # back over itself. Hold the start, end and returns of the real radius.
    raw=parkbed.kerbs()[no]
    pts=[]
    for a in raw:
        if not pts or dist(a[:2],pts[-1][:2])>.043:pts.append(a)
    return sweep(pts,step=.141,limit=.043,turn=.047)

def paint(m,joins=None):
    lane=Joined('Inlay • Orchard  /  give way and worn restrictions',joins=joins)
    cream=mat('Thermoplastic  /  broken give way','E5DFCC','marking.primrose')
    weak=mat('Thermoplastic  /  repaint remains','D3CBBF','marking.primrose')
    gold=mat('Thermoplastic  /  faded Naples','DFC686','marking.faded')
    pale=mat('Thermoplastic  /  worn primrose','E6D39C','marking.primrose')
    def borders(i,f):
        for t in (0.,.118):
            P=[];start=81.378 if i==109 else 81.901
            run=chain(i)
            if i==120:
                # The chain's first pin lies halfway round the radius.
                # Start the restriction on the cross street, pass the
                # seam once and finish in the original straight.
                cut=min(range(len(run)),key=lambda n:dist(xy(run[n][:2]),(-6.31,131.559)))
                run=run[cut:]+run[1:cut]
            for x,y,z,u,v in run:
                a,d=xy((x,y))
                if not f(a,d):continue
                wobble=.0051*sin(2.116*d+a*.37+t*18.167)+.0097*cos(.744*d-a*.631+t*4.331)
                dist0=(.214+t if i in (120,122) else .346+t+.006*t/.118)+wobble
                P.append((x+dist0*v,y-dist0*u,z+.05))
            if i in (79,109):
                from unity_lane import edge,coord as site
                j=1 if i==109 else -1
                last=site((start,edge(start,j)-j*dist0))
                if j==1:P=[last]+P
                else:P.append(last)
            if len(P)<2:raise ValueError(('empty restriction',i))
            lane.stroke(fair_tail(P,.183),.051 if i in (79,120) else .057,
                  (gold if not t else pale) if i in (120,122) else pale,transform=lambda p:p)
    borders(109,lambda a,d:81.635<d<87.44 and a<17.336)
    borders(79,lambda a,d:82.098<d<87.31 and a>-11.933)
    borders(120,lambda a,d:-5.89<a<4.356 and 89.982<d<131.862)
    borders(122,lambda a,d:5.78<a<14.661 and 91.<d<131.91)
    # Paired, badly abraded give way line across the original intersection.
    # The second line narrows and vanishes before the opposite yellow line.
    for i in range(10):
        a=-3.026+i*.498
        d=83.538+.111*a-.022*cos(2.47*a)
        def piece(u,L,dd,wide):
            lane.stroke([(a+u,dd+u*.13),(a+u+L,dd+(u+L)*.13)],wide,
                        weak if i%4 else cream,transform=coord)
        if i in (1,5,8):
            piece(.012,.134,d-.021,.077)
            piece(.208,.057,d+.026,.037)
        elif i in (2,3,7,9):
            piece(.009,.188,d+.032,.036)
            piece(.196,.096,d+.011,.072)
        else:
            piece(.0,.298,d,.109)
        if i<4 or i in (5,8):continue
        lane.stroke([(a,d-.212),(a+.273,d-.182)],.106,weak,transform=coord)
    for i in range(8):
        x=3.515+i*.507
        y=91.018+.053*(x-3.5)
        lane.stroke([(x,y),(x+.265,y+.006)],.106,m.white if i==1 else cream,transform=coord)
    lane.stroke([(5.231,91.617),(5.325,93.624)],.101,m.white,transform=coord)
    # Single long dashes at the cross street, then parking dashes.
    for i in range(6):
        a=-1.19+i*1.946
        lane.stroke([(a,137.77-.027*a),(a+.973,137.738-.027*a)],.117,
                    m.white if i%3 else cream,transform=coord)
    for i in (-1,1):
        def edge(y):return 3.614+.01584*(y-140.)+i*(3.145+.003*(y-140.))
        s,d=(142.345,172.94) if i>0 else (141.89,171.93)
        for y in np.arange(s,d-.1,.966):
            lane.stroke([(edge(y),y),(edge(y+.511),y+.511)],.059,
                        m.white if (int(y)+i)%7 else cream,transform=coord)
        for y in (s,d):
            for shift in (.0,.928):
                lane.stroke([(edge(y)+i*shift,y),(edge(y)+i*(shift+.557),y)],.064,m.white,transform=coord)
        for y in (s+6.12,s+12.08,s+18.184,s+24.13):
            lane.stroke([(edge(y),y),(edge(y)+i*.355,y)],.055,m.white,transform=coord)
    for offset in (.214,.326):
        tail=[]
        for x,y,z,u,v in chain(99):
            a,d=xy((x,y))
            if 172.86<d<178.088 and -1.749<a<9.881:
                p=(x+v*offset,y-u*offset,z)
                # Contiguous survey pins at the far throat can reverse
                # after offset. Omit a short cusp, retaining the true arc.
                if tail and ((p[0]-tail[-1][0])*u+(p[1]-tail[-1][1])*v<.017):continue
                tail.append(p)
        lane.stroke(fair_tail(tail,.108),.053,gold,transform=lambda pt:pt)
    lane.commit()
    # Old trench around a utility connection. Broken sill of tar and
    # discontinuous short joins instead of a solid uniform black stripe.
    tool=Joined('Inlay • Denmark  /  carriageway utility seams')
    tar=mat('Sealed run  /  old pitch','242324','asphalt')
    charcoal=mat('Sealed run  /  carbon','333335','asphalt')
    R=Random(48804)
    trench=mat('Reinstated  /  grey aggregate','595852','asphalt.refill')
    repair=mat('Reinstated  /  old asphalt','484849','asphalt.refill')
    for p in [[(1.13,74.215),(.81,81.233),(1.084,81.28)],
                [(2.183,81.586),(1.952,84.528),(2.488,85.733),(8.39,86.933),(9.481,86.935),(9.494,88.66),(7.185,88.63)],
                [(6.451,126.084),(6.383,127.173),(6.418,127.572),(6.312,128.413),
                 (6.305,129.342),(6.234,129.899),(6.256,130.15),(6.044,132.455)],
                [(6.37,127.173),(6.17,127.495),(6.134,127.917),(5.86,128.584)],
                [(5.74,118.141),(5.611,123.334),(6.091,125.689)],
                [(-14.773,86.346),(-10.475,86.13),(-6.018,85.986),(-6.046,87.364),(-10.23,87.573)],
                [(6.669,106.869),(6.05,104.107),(6.233,99.198),(6.133,98.21),(7.308,98.027)]]:
        for (a,b),(x,y) in zip(p,p[1:]):
            N=max(3,round(hypot(a-x,b-y)/.133))
            prev=(a,b)
            for j in range(1,N+1):
                q=(a+(x-a)*j/N+R.uniform(-.013,.013),b+(y-b)*j/N+R.uniform(-.013,.013))
                if R.random()<.929:
                    tool.stroke([prev,q],R.uniform(.004,.018) if b>117 else R.uniform(.009,.026),
                             R.choice([tar,charcoal,charcoal]),COURSE,coord)
                prev=q
    # Sealed faults interrupt the trench. Width follows the two saw cuts.
    # The formation breaks away into a ragged wedge near the gully.
    tool.stroke([(.495,81.609),(.488,84.353),(.414,86.362),(.02,88.911)],
                1.091,trench,COURSE,coord)
    T=Random(8891664)
    flanks=[(4.822,127.36,.298),(4.883,128.88,.317),(5.023,130.097,.317),
            (4.776,133.29,.292),(4.758,136.753,.322),(4.751,137.243,.289)]
    prev=None
    for (x,d,b),(X,D,B) in zip(flanks,flanks[1:]):
        n=ceil((D-d)/.087)
        for i in range(n):
            f=i/n
            a=x+(X-x)*f;w=b+(B-b)*f;y=d+(D-d)*f
            rag=.038 if y<127.591 or y>136.66 else .009
            pair=[(a+j*w+T.uniform(-rag,rag),y+T.uniform(-.021,.021)) for j in (-1,1)]
            if prev is None:
                # The lead end has a short oblique seal with an eroded tip.
                nose=[(4.461,127.322),(4.527,127.222),(4.641,127.241),
                      (4.662,127.168),(4.718,127.176),(4.902,127.117),
                      (4.972,127.152),(5.058,127.064),(5.109,127.153)]
                for u,v in zip(nose,nose[1:]):
                    if T.random()>.29:
                        tool.stroke([u,v],T.uniform(.018,.037),charcoal,COURSE,coord)
                centre=(4.829,127.268)
                rim=nose+pair[::-1]+[nose[0]]
                for u,v in zip(rim,rim[1:]):
                    def margin(pt):return max(-1.,min(1.,(pt[0]-4.829)/.307))
                    tool.patch([centre,u,v],repair,COURSE,coord,[.0,margin(u),margin(v)])
            else:
                for k in range(2):
                    if T.random()<(.65 if rag>.02 else .248):
                        tool.stroke([prev[k],pair[k]],T.uniform(.008,.034),charcoal,COURSE,coord)
                tool.patch(prev+pair[::-1],repair,COURSE,coord,[-1.,1.,1.,-1.])
            prev=pair
    tool.stroke([(7.256,138.496),(7.261,139.331)],.94,repair,COURSE,coord)
    tool.commit()


def pavement():
    """Old staggered flags held between the front areas and the toe
    of the ramp. A small sett field closes the north-west corner."""
    from utility_paving import Openings,splays
    from paving_stone import stone,sand,Course,clean,metric
    from seam_growth import Colony
    import unity_grade as ug
    r=Random(8197882);north=ug.crossings()[-1]
    surface=footway()
    tiles=Inlay('Pavers • Denmark and Orchard',surface)
    course=Course('Flags • Orchard Street',463028)
    soot=sand('655A49')
    opening=Openings()
    for x,d,w,v,t,k in [(5.011,84.812,1.689,.809,-.253,'blister'),
            (6.427,82.824,.679,1.178,.138,'split'),(6.81,84.431,.631,.711,.122,'single'),
            (7.23,79.764,.221,.225,-.012,'meter'),(5.696,82.096,.318,.227,.045,'repair'),(-8.434,82.396,.579,.476,.058,'split'),
            (-1.77,91.89,.449,.472,-.022,'cast'),(2.814,99.457,.588,.621,-.027,'cast'),
            (8.34,96.3,.447,.617,-.026,'split'),(8.9,117.883,.471,.883,-.027,'cast'),
            (9.319,130.241,.851,.622,.04,'cast'),(3.18,127.473,.654,.952,.028,'split'),
            (3.69,126.407,.379,.644,.028,'meter'),(9.277,127.653,.595,.46,.044,'repair')]:
        X,Y,H=coord((x,d))
        opening.add(X,Y,H,t+g.THETA,w,v,k)
    gray=[stone(c) for c in ['847B69','857B6A','837967','908775','968B79','746C5B']]
    warm=[stone(c) for c in ['8B7255','8F7759','836D54','967A57','8B7053','846B50']]
    long=[stone(c) for c in ['999385','A9A190','A19A89','A7A08C','ADA492','A19C91']]
    old=[stone(c) for c in ['6F6860','746C5E','716A61','786F62','797262','7C7569','666353','66604F']]
    course.old=set(old+gray)
    selected=(79,109,120,122,99)
    # Normal points away from the asphalt. Use the actual curve from
    # which the masonry was emitted, including short haunches at the corner.
    from collections import defaultdict
    anchors=defaultdict(list)
    for label in selected:
        for x,y,z,u,v in chain(label):
            a,d=xy((x,y))
            if 77<d<(181.39 if label==99 else 132.4) and -25.038<a<23.641:
                for i in range(int(x//1)-1,int(x//1)+2):
                    for j in range(int(y//1)-1,int(y//1)+2):
                        anchors[i,j,label].append((x,y,-v,u))
    def exposure(x,y):
        a,d=xy((x,y))
        q=a-.0231*(d-92.57)
        if d>135.:
            u=a-.016*(d-141.2)
            return max(.093,.82-1.419*min(abs(u+1.681),abs(u-8.837),
                     abs(u+2.83),abs(u-10.221),abs(d-176.919)))
        if d>92.:
            edge=min(abs(q-3.179),abs(q-7.627))
            well=min(abs(q-1.896),abs(q-8.811))
            return max(.155,.93-min(edge*1.78,well*2.03))
        return max(.093,.95-2.283*min(abs(d-92.766),abs(d-79.93),abs(d-91.409),abs(a+7.873)))
    course.wet=exposure
    seed=Colony('Orchard',390533,exposure=exposure)
    def put(corners,m,index,sz=True):
        p=clean([coord(t)[:2] for t in corners])
        if len(p)<3:return
        mid=np.mean(p,axis=0);X,Y=mid
        ref=anchors[int(X//1),int(Y//1),index]
        if ref:
            nearest=min(ref,key=lambda v:(X-v[0])**2+(Y-v[1])**2)
            x,y,a,b=nearest
            u=a*(X-x)+b*(Y-y)
            if u<-.553:return
            if u<.644:
                # Clip against tangent half planes only near their own
                # station, including the diagonal part of a convex bend.
                for x,y,a,b in ref:
                    if (x-X)**2+(y-Y)**2>.55**2:continue
                    p=clip(p,(a,b,-a*x-b*y-.0795))
                    if len(p)<3:return
        if metric(p)<.00113:return
        cx,cy=np.mean(p,axis=0)
        z=surface.height(cx,cy,12.44)
        if z is None:return
        for q in opening.pieces(p):
            if metric(q)<.00091:continue
            for t in (splays(q,north) if index==109 else splays(q,ug.crossings()[1]) if index==79 and 81.21<xy((cx,cy))[1]<82.182 and -5.544<xy((cx,cy))[0] else [q]):
                if metric(t)<.00063:continue
                course.put(t,z,m,.00791 if sz else .00676,.229 if sz else .143,
                           .0491 if sz else .0131,seed.look,sz)
    def rect(i,a,b,d,D,colours,flags,twist=0.):
        j=r.uniform(.0028,.0052) if flags and colours is old else r.uniform(.0017,.0034) if flags else r.uniform(.00136,.00205)
        if b-a<.012 or D-d<.012:return
        box=[(u+twist*(v-92.5),v) for u,v in ((a+j,d+j),(b-j,d+j),(b-j,D-j),(a+j,D-j))]
        put(box,r.choice(colours),i,flags)
    def field(i,a,b,c,d,w,h,colours,flags,twist=0.):
        def at(x,y):return (x+twist*(y-92.5),y)
        tiles.patch([at(a,c),at(b,c),at(b,d),at(a,d)],soot,.00131,coord)
        n=round((d-c)/h)
        for j in range(n):
            x=a;y=c+(d-c)*j/n
            Y=c+(d-c)*(j+1)/n
            first=True
            while x<b-.013:
                length=w
                if first and j%2:length*=.5
                if flags and r.random()<.164:length*=r.choice([.679,1.217])
                u=min(b,x+length)
                if b-u<.132*flags+.025:u=b
                rect(i,x,u,y,Y,colours,flags,twist)
                x=u;first=False
    # Grey pennant widths and longer headers. Row lengths vary, not
    # the actual clearance of the useable walking surface.
    for i,a,b in [(120,1.061,3.59),(122,7.164,9.73)]:
        field(i,a,b,92.516,130.274,.499,.693,old,True,.02309)
    field(120,-23.003,3.591,89.721,92.516,.662,.442,gray,True)
    field(122,7.161,23.033,91.008,92.516,.62,.441,old,True)
    # Follow the school back to the short straight return on Denmark.
    field(79,-23.091,-8.066,79.811,85.317,.611,.441,gray,True)
    # Lower half of the crossing. Fit the second wing explicitly.
    # A flat random offset here exposes the bed on the return slope.
    from utility_paving import slope_node
    ramp=ug.crossings()[1]
    tiles.patch([(-8.066,81.264),(-3.496,81.264),(-3.496,84.389),(-8.066,84.389)],soot,.00131,coord)
    for i in range(7,15):
        for j in range(10):
            P=[slope_node(ramp,I,J) for I,J in ((i,j),(i,j+1),(i+1,j+1),(i+1,j))]
            d=sum(t[0] for t in P)*.25;q=sum(t[1] for t in P)*.25
            k=r.uniform(.0089,.0135)
            put([(-v+(v-q)*k,u+(d-u)*k) for u,v in P],r.choice(long),79,True)
    # Retain the pale flags round the cycle stands. The ochre
    # return is a shallow edging to the second set of blister slabs.
    field(109,2.329,8.433,79.143,82.23,.437,.447,long,True)
    field(109,2.329,4.008,82.23,85.019,.434,.447,long,True)
    field(109,4.008,5.725,82.23,82.884,.438,.332,long,True)
    field(109,4.008,5.725,82.884,84.151,.213,.105,warm,False)
    field(109,4.008,5.725,84.151,85.019,.432,.44,long,True)
    field(109,5.725,8.561,82.23,85.019,.453,.467,long,True)
    field(109,2.329,8.561,85.019,87.239,.21,.105,warm,False)
    field(109,8.561,21.666,85.515,87.337,.413,.326,old,True)
    field(120,-8.847,4.219,130.274,131.756,.506,.421,old,True)
    field(122,7.969,16.157,130.274,131.733,.509,.413,old,True)
    field(99,-8.846,-.34,136.783,138.531,.62,.418,old,True)
    field(99,8.114,18.319,136.518,138.531,.613,.411,gray,True)
    for a,b in [(-3.98,-.889),(8.246,11.37)]:
        field(99,a-.804,b-.804,138.531,173.953,.452,.683,gray,True,.0163)
    field(99,-3.127,11.816,173.953,179.329,.656,.432,gray,True)
    course.finish()
    opening.make(tiles);tiles.commit();seed.build()
