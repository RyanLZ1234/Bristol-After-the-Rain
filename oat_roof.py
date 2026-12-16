"""Clipped hipped clay courses, half-dormers, leadwork and grouped flues.
Coordinates AOD on the 43 Woodland Road grid. See oat_axis for axes."""
from oat_fabric import *
from wood_masonry import clip
roofclay=colours('43 / fired clay tiles','614A3B 675144 654639 684E3F 675246 5F493C 715345 674E44 614B41 704D3F 5D473E 745246','tile.clay')
coldtiles=colours('43 / damp clay tiles','63574C 6B5D50 655447 594D46 554C48 665849 564E46 564B42 615247 695849','tile.clay')
purlin=m('43 / eaves shadow','383029','paint')
streak=colours('43 / lichens','7C7357 777451 656140 756237 696546 846F46','soil')
def pitch(axis,d,left,right,z,Z,r,tones=roofclay,goods=True,slip=True,cuts=()):
    w=axis.w
    if d<=.01 or w<.03:return
    k=left/d;h=right/d
    def H(v):return z+(Z-z)*v/d
    with frame(*axis.place()):
        back=[(0.,0.,z),(w,0.,z),(w-right,d,Z)]
        if abs(left-w+right)>.002:back.append((left,d,Z))
        # Remove tile, deck, soffit and gutter over the same horizontal
        # intervals as the dormers. A continuous gutter through the lights
        # was visible from the courtyard in the C pilot.
        strips=[(0.,w)]
        cutoff=min(1.282,d*.923)
        for start,end in cuts:strips=spare(strips,start,end)
        def fragments(poly):
            if not cuts:return [poly]
            result=[clip(poly,0.,-1.,-cutoff)]
            for start,end in strips:
                fragment=clip(clip(clip(poly,0.,1.,cutoff),1.,0.,end),-1.,0.,-start)
                if len(fragment)>2:result.append(fragment)
            return result
        for part in fragments([(p[0],p[1])for p in back]):
            if len(part)>2:plate([(u,t,H(t)) for u,t in part],.106,purlin,lead if not goods else purlin)
        rows=max(2,round(hypot(Z-z,d)/.169))
        stride=.193
        for j in range(rows):
            y=j*d/rows;Y=(j+1)*d/rows+.003
            beg=y*k;end=w-h*y
            offset=stride*.5*(j%2)
            x=floor((beg-offset)/stride)*stride+offset
            while x<end:
                X=x+stride
                q=[(x+.002,y),(X-.002,y),(X-.002,Y),(x+.002,Y)]
                q=clip(clip(q,-1.,k,0.),1.,h,w)
                if len(q)>2 and abs(sum(a*f-b*c for (a,b),(c,f) in zip(q,q[1:]+q[:1])))>.0002:
                    lift=r.uniform(.012,.021)
                    if slip and r.random()<.019:lift+=r.uniform(.003,.014)
                    p=[(u,t,H(t)+.004+lift*(Y-t)/(Y-y))for u,t in q]
                    tone=r.choice(tones)
                    for part in fragments(q):
                        if len(part)>2:plate([(u,t,H(t)+.004+lift*(Y-t)/(Y-y))for u,t in part],.016,tone,purlin)
                    if r.random()<.083 and x>beg and X<end and (not cuts or y>cutoff or any(b<=x and a>=X for b,a in strips)):
                        u=(x+X)*.5;v=y+.013
                        face([(u-.039,y,H(y)+lift+.006),(u+.05,y,H(y)+lift+.006),
                              (u+.018,v+.023,H(v+.023)+lift+.005),(u-.024,v,H(v)+lift+.005)],r.choice(streak))
                x=X
        if goods:
            for start,end in strips:
                if end-start<.017:continue
                box((start+end)/2,.021,z-.106,end-start+.004,.104,.202,purlin)
                box((start+end)/2,.187,z-.169,end-start,.404,.063,r.choice(shutters))
                beam((start-.02,-.048,z-.067),(end+.02,-.048,z-.067),.063,strap,12)
                n=ceil((end-start)/1.274)
                for i in range(1,n):
                    x=start+i*(end-start)/n
                    box(x,.14,z-.192,.079,.334,.093,r.choice(patina))
                    beam((x-.028,-.048,z-.067),(x+.028,-.048,z-.067),.069,r.choice(patina),12)
def hip(a,b,c,d,z,Z,r,*,depth=.264,nose=(1.,1.),cross=False,tones=roofclay,goods=True,cuts=None):
    """Hip index 0 makes a gable. Cross=True runs the ridge towards Woodland."""
    A=a-depth;B=b+depth;C=c-depth;D=d+depth
    axes=[west(A,B,D),north(A,C,D),east(A,B,C),south(B,C,D)]
    if cross:axes=[axes[1],axes[2],axes[3],axes[0]]
    long=axes[0].w;half=axes[1].w/2
    l,rgt=[v*min(half,long/2)for v in nose]
    cuts=cuts or {}
    pitch(axes[0],half,l,rgt,z,Z,r,tones,goods,cuts=cuts.get(0,()))
    pitch(axes[2],half,rgt,l,z,Z,r,tones,goods,cuts=cuts.get(2,()))
    for i,q in ((1,l),(3,rgt)):
        E=axes[i]
        if q>.001:pitch(E,q,half,half,z,Z,r,tones,goods,cuts=cuts.get(i,()))
        with frame(*E.place()):
            if q<.001:
                face([(0.,depth,z-.068),(E.w,depth,z-.068),(E.w/2,depth,Z)],r.choice(bond))
                box(E.w/2,depth+.148,z-.017,E.w-.05,.296,.139,purlin)
            for x in (0.,E.w):
                beam((x,0.,z+.037),(half,q,Z+.035),.072,r.choice(tones),10)
    if long>l+rgt+.03:
        with frame(*axes[0].place()):
            n=ceil((long-l-rgt)/.327)
            for j in range(n):
                x=l+(long-l-rgt)*j/n
                beam((x,half,Z+.049),(x+(long-l-rgt)/n+.001,half,Z+.049),.085,r.choice(tones),10)
def deck(a,b,c,d,z,r):
    with frame(*course()):
        box((a+b)/2,-(c+d)/2,z-.102,b-a,d-c,.204,r.choice(felt))
        n=ceil((b-a)/.784)
        for i in range(1,n):box(a+(b-a)*i/n,-(c+d)/2,z+.01,.023,d-c,.025,lead)
def flue(s,d,z,Z,count,r,angle=0.,scale=1.):
    """Crowns of separate square shafts turned through 45 degrees."""
    X,Y=pt(s,d)
    with frame(X,Y,0,PLANE.a-pi+angle):
        step=.622*scale;w=count*step+.176
        # A stepped stack passes through both sloping surfaces. The
        # flashing may be above local eaves, but the masonry below it
        # must extend into the loft, even at the upslope corners.
        colour=r.choice(bond)
        low=76.309 if z<78. else 79.343
        box(0,0,(low+z+.835)*.5,w,.859,z+.835-low,colour)
        box(0,0,z+.83,w+.091,.924,.132,r.choice(ash))
        box(0,0,z-.008,w+.087,.917,.214,lead)
        for j in range(count):
            x=(j-(count-1)*.5)*step
            with frame(x,0,0,pi/4 if count>1 else .0):
                a=.448*scale if count>1 else .528
                box(0,0,(z+.758+Z)/2,a,a,Z-z-.758,r.choice(bond))
                for k in range(3):
                    b=a+.046+.017*k
                    box(0,0,Z-.216+.088*k,b,b,.087,r.choice(bond))
                box(0,0,Z+.039,a+.102,a+.102,.075,r.choice(stock))
                box(0,0,Z+.077,a-.11,a-.11,.009,dark)
def dormer(axis,x,w,z,Z,r,n=2,og=1.194,stone=False):
    """A hipped cheek and through-eaves window, including a rainwater shoe."""
    with frame(*axis.place()):
        with frame(x-w/2,-.28,0):
            for v in (.083,w-.083):
                box(v,.741,(z+Z)/2,.164,1.464,Z-z,r.choice(bond))
                box(v,.739,Z+.033,.231,1.626,.112,purlin)
            slots(w,z,Z,[(w/2,w-.472,z+.161,Z-.139,n,'cross')],r)
            course_stone(-.098,w+.098,-.174,z-.096,.149,r,honey)
            for v in (.045,w-.045):
                beam((v,-.222,Z-.04),(v,0.,Z-.314),.037,r.choice(pearl),10)
            width=w+.403
            with frame(-.2015,-.31,0):
                local=Edge((0,0),(width,0))
                t=min(width*.46,1.032)
                pitch(local,t,t*.87,t*.87,Z,Z+.595,r,roofclay)
                for k in (0.,width):
                    beam((k,0,Z+.032),(t*.87 if not k else k-t*.87,t,Z+.624),.046,r.choice(roofclay),10)
                    box(k,t*.98,Z-.041,.073,t*2,.106,purlin)
                for ax in (Edge((width,0.),(width,2.1)),Edge((0.,2.1),(0.,0.))):
                    pitch(ax,t*.87,t if ax.x else 0.,0. if ax.x else t,Z,Z+.595,r,roofclay)
                L=t*.87
                plate([(L,t,Z+.607),(width-L,t,Z+.607),(width-L,2.1,Z+.607),(L,2.1,Z+.607)],.048,r.choice(roofclay))
