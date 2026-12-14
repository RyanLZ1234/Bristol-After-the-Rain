"""Park Row public realm, in the 70 Park Row street frame.
Site layout based on OSM, aerial views and the Bristol City Council scheme
overview, page 3. Road markings, ramp stations and street actors are a
reconstruction. Geometry for the track and paint is built on triangulated
ground and includes an independent top for the bypass at the loading bay.
"""
from kit import *
import parkbed as geo,footing
from functools import lru_cache
YEL=mat('Worn ochre • double yellow','DFB544','marking')
WHT=mat('Thermoplastic white','DFDBCD','marking')
TAR=mat('Row   /   longitudinal joint','29292D','rubber')
GREY=mat('Row   /   granite','999289','trim')
PALE=mat('Row   /   pale grit','ACA799','trim')
IRON=mat('Row   /   cast iron','383735','iron')
BOLL=mat('Row   /   graphite','252526','iron')
REF=mat('Row   /   reflector','E8E3D7','paint')
OX=mat('Row   /   oxide lane','834943','asphalt')
BLACK=mat('Row   /   SMA','444448','asphalt')
ART=mat('Row   /   tactile','E3BA6A','trim')
CUT=mat('Row   /   setts','645F59','concrete')
PAV=mat('Row   /   flags','A19A90','concrete')
LEAD=mat('Row   /   galvanized','9D9C94','metal')
COL='01  /  Terrain & streets'
def make_curve(p):
    x,y=np.array(p).T
    return lambda s:float(np.interp(s,x,y))
near=make_curve([(-38.63,-3.91),(-34.94,-2.21),(-11.37,-2.23),(-8.378,-2.30),(-5.23,-3.05),(-3.341,-4.44),
                 (-2.561,-4.56),(4.72,-4.473),(12.11,-4.55),(14.99,-3.24),(17.62,-2.619),(23.61,-2.465),
                 (26.36,-2.27),(28.34,-2.29),(29.37,-2.38),(31.064,-2.33),(34.82,-2.55),(36.18,-2.83),
                 (37.4,-2.97),(40.12,-2.27),(41.7,-1.302)])
far=make_curve([(-43.99,-13.27),(-39.46,-13.62),(-34.94,-13.71),(-21.66,-13.65),(-11.37,-13.67),
                (-2.561,-13.75),(4.72,-13.73),(10.71,-13.75),(12.11,-13.74),(14.99,-13.64),
                (17.62,-13.46),(23.611,-12.802),(26.36,-12.09),(29.48,-11.979),
                (33.17,-11.69),(36.47,-11.33),(37.82,-10.90),(39.47,-11.09),(43.11,-11.73)])
axis=make_curve([(-43.1,-8.503),(-34.61,-8.096),(-20.97,-8.02),(-12.1,-8.207),(-4.8,-8.943),
                 (-1.518,-9.221),(9.491,-9.218),(13.475,-8.891),(18.577,-8.067),
                 (22.84,-7.708),(29.41,-7.381),(35.8,-7.199),(42,-6.326)])
track=make_curve([(-13,-3.331),(-9.281,-3.35),(-6.164,-3.43),(-2.946,-3.39),
                  (5.817,-3.326),(10.376,-3.334),(13.584,-3.439),(17.64,-3.708),(22,-3.483)])
@lru_cache(maxsize=4096)
def height(x,y):
    # Called from within the absolute AOD Park Row frame only.
    return footing.here(x,y)
def platform(x,y):
    base=height(x,near(x)+.191)
    f=max(0.,min(1.,(x+12.662)/3.813,(21.444-x)/3.816))
    end=max(0,min(1,(x+12.664)/1.166,(21.451-x)/1.183))
    return max(height(x,y),base-(1-f)*.136)+.0024+.0106*end
def road(x,y):return height(x,y)+.0052
def pts(x,y,width):
    return [(x,y-width*.5),(x,y+width*.5)]
def strip(a,b,func,width,c,source=road,step=.251,edge=False):
    if b<=a:return
    n=max(1,ceil((b-a)/step))
    p=[];faces=[]
    for j in range(n+1):
        x=a+(b-a)*j/n
        for q in pts(x,func(x),width):
            p.append((*q,source(*q)))
        if j:faces.append((j*2-2,j*2,j*2+1,j*2-1))
    if edge:
        m=len(p)
        p+=[(x,y,z-.209) for x,y,z in p]
        for j in range(0,m-2,2):
            faces.extend([(j,j+m,j+2+m,j+2),(j+1,j+3,j+3+m,j+1+m)])
    mesh(p,faces,c)
def segment(a,b,w,c=WHT,source=road):
    dx,dy=b[0]-a[0],b[1]-a[1]
    d=hypot(dx,dy)
    if d<.0001:return
    u=-dy*w/(2*d);v=dx*w/(2*d);n=ceil(d/.176)
    p=[];f=[]
    for k in range(n+1):
        for s in (-1,1):
            x=a[0]+dx*k/n+s*u;y=a[1]+dy*k/n+s*v
            p.append((x,y,source(x,y)))
        if k>0:f.append((2*k-2,2*k,2*k+1,2*k-1))
    mesh(p,f,c)
def dash(a,b,func,width,on,off,c=WHT):
    while a<b:
        strip(a,min(a+on,b),func,width,c)
        a+=on+off
def cycle(x,y,sign=1,floor=road):
    # Longitudinal stencil, viewed foreshortened along the carriageway.
    def point(u,v):return x+sign*u*1.367,y+sign*v*.826
    def draw(q,w=.065):
        for a,b in zip(q,q[1:]):segment(point(*a),point(*b),w,WHT,floor)
    for dx in (-.424,.424):
        draw([(dx+.279*cos(j*tau/16),-.153+.279*sin(j*tau/16)) for j in range(17)])
    draw([(-.424,-.153),(-.097,.229),(.033,-.153),(-.424,-.153)])
    draw([(.034,-.154),(.289,.212),(-.11,.212)])
    draw([(.424,-.153),(.228,.389),(.374,.391),(.419,.303)])
    draw([(-.079,.216),(-.173,.359)])
    draw([(-.269,.359),(-.034,.359)],.081)
    draw([(.033,-.133),(.108,-.246),(.17,-.246)],.04)
def wand(x,y,ang):
    z=height(x,y)
    with frame(x,y,z,ang):
        box(0,0,.041,.447,.233,.096,TAR)
        for s in (-1,1):
            cyl(.222*s,0,.044,.117,.087,TAR,12)
            cyl(.221*s,0,.086,.024,.021,LEAD,8)
            box(.255*s,0,.056,.051,.125,.013,REF)
        cyl(0,0,.134,.099,.077,BOLL,12,.072)
        cyl(0,0,.469,.061,.661,BOLL,10,.056)
        for z in (.217,.472,.655):cyl(0,0,z,.063,.102,REF,10)
        cyl(0,0,.796,.059,.032,BOLL,10,.046)
def bay_lettering(x,y):
    strokes={
        'L':[[(0,1),(0,0),(1,0)]],
        'O':[[(.24,0),(0,.16),(0,.84),(.24,1),(.76,1),(1,.84),(1,.16),(.76,0),(.24,0)]],
        'A':[[(0,0),(.452,1),(.548,1),(1,0)],[(.21,.4),(.79,.4)]],
        'D':[[(0,0),(0,1),(.601,1),(1,.773),(1,.227),(.601,0),(0,0)]],
        'I':[[(.5,0),(.5,1)]],
        'N':[[(0,0),(0,1),(1,0),(1,1)]],
        'G':[[(1,.743),(1,.867),(.71,1),(.25,1),(0,.82),(0,.18),(.245,0),(.746,0),(1,.127),(1,.48),(.55,.48)]],
        'Y':[[(0,1),(.5,.59),(1,1)],[(.5,.59),(.5,0)]]}
    for i,letter in enumerate('LOADING ONLY'):
        for q in strokes.get(letter,()):
            a=x+(i-6)*.561
            for (u,v),(s,t) in zip(q,q[1:]):
                segment((a+.381*u,y+.488*v),(a+.381*s,y+.488*t),.069,WHT)
def bypass():
    setgroup(COL,'Park Row  /  interpeak loading bay & raised cycle track')
    strip(-12.644,21.435,track,1.644,BLACK,platform,.121,True)
    for sign in (-1,1):
        def lip(u):return track(u)+sign*.808
        strip(-10.027,19.172,lip,.095,GREY,lambda x,y:platform(x,y)+.018,.137,True)
        for x in (1.917,8.393):strip(x,x+.51,lambda u:track(u)+sign*.689,.037,WHT,lambda a,b:platform(a,b)+.007)
    for x in (-5.021,6.349,14.982):
        cycle(x,track(x),1,lambda a,b:platform(a,b)+.006)
    # Blister strip faces the doorways, interrupted by the through-cycle lane.
    for mid in (-2.993,10.842):
        for k in range(5):
            for i in (-1,0):
                x=mid+(i+.5)*.413;y=-.638-.415*k
                pts0=[(x+u,y+v) for u,v in [(-.203,-.204),(.203,-.204),(.203,.204),(-.203,.204)]]
                face([(*q,height(*q)+.018) for q in pts0],ART)
                for j in range(5):
                    for m in range(5):
                        u=x+.08*(j-2);v=y+.08*(m-2)
                        cyl(u,v,height(u,v)+.02,.016,.009,ART,6,.012)
        strip(mid-.42,mid+.42,lambda x:track(x)-.919,.141,ART,lambda a,b:height(a,b)+.012)
    for j in range(12):
        x=-2.446+j*1.243
        strip(x,x+.626,lambda u:near(u)-1.946,.095,WHT)
    for x in (-2.168,11.79):
        for u in (0.,.233):
            for y in (.188,.994):
                segment((x+u,near(x+u)-y),(x+u,near(x+u)-y-.536),.079)
    bay_lettering(4.67,-5.646)
    for x in (-3.07,12.365):
        a=(x-.714,near(x)-.707) if x<0 else (x+.858,near(x)-.673)
        segment(a,(x,near(x)-1.841),.1)
def drains(x,y):
    with frame(x,y,road(x,y)-.002):
        box(0,0,0,.492,.353,.012,IRON)
        box(0,0,.005,.423,.291,.016,TAR)
        for k in range(8):
            box((k-3.5)*.054,0,.016,.024,.307,.012,IRON)
        for s in (-1,1):
            box(.223*s,0,.01,.024,.312,.021,IRON)
            box(0,.155*s,.008,.445,.029,.025,IRON)
@lru_cache(1)
def edge_stones():
    # Same basis and dimensions as the individual Pennant kerbs in realm.
    result=[]
    for seg in geo.kerbs():
        if len(seg)<2:continue
        points=geo.local(seg)
        if (points[:,0].min()>43 or points[:,0].max()<-42 or
            points[:,1].min()>0 or points[:,1].max()<-16):continue
        xyz=np.column_stack((points,np.array(seg)[:,2]))
        for a,b in zip(xyz,xyz[1:]):
            if a[0]>b[0]:a,b=b,a
            dx,dy,dz=b-a
            L=hypot(dx,dy)
            if dx<.067 or L>1.01:continue
            result.append((a,b,atan2(dy,dx),-atan2(dz,L),dist(a,b)))
    return result
def edge_mark(u,y,s):
    best=None
    for a,b,t,r,l in edge_stones():
        if a[0]-.06>u or b[0]+.06<u:continue
        k=max(.041/l,min(1-.041/l,(u-a[0])/(b[0]-a[0])))
        x1,y1,_=a+(b-a)*k
        d=hypot(x1-u,y1-y)
        if d<.211 and (best is None or d<best[0]):best=d,(a+b)*.5,t,r,l*(k-.5)
    if not best:return
    _,(x,y,z),t,r,u=best
    with frame(x,y,z+.038,t,r):
        box(u,0,.1005,.071,.153,.004,YEL)
        box(u,-s*.078,.035,.071,.005,.132,YEL)
def mark():
    setgroup(COL,'Park Row  /  lane paint and rubber separators')
    dash(-42.451,34.84,axis,.107,3.923,2.139)
    for a,b in ((-38.171,-11.744),(21.316,38.969)):
        strip(a,b,lambda x:near(x)-1.958,.142,WHT)
    for a,b in ((-43.44,25.262),(33.019,39.385)):
        strip(a,b,lambda x:far(x)+1.667,.141,WHT)
    dash(25.413,32.994,lambda x:far(x)+1.659,.126,.966,.693)
    for x in (-35.266,-23.489,-14.076,24.617,35.46):
        cycle(x,near(x)-1.018,1)
    for x in (-38.542,-18.941,1.763,21.856,36.015):
        cycle(x,far(x)+.82,-1)
    for x in [-39.414,-33.518,-27.449,-21.573,-15.421,-9.311,-3.121,3.18,9.619,15.642,21.607,25.372,33.855,37.532]:
        wand(x,far(x)+1.74,atan2(far(x+.5)-far(x-.5),1))
    for x in (-34.612,-28.518,-22.58,-16.57,-12.772,23.014,27.733,31.573,36.365):
        wand(x,near(x)-2.007,atan2(near(x+.5)-near(x-.5),1))
    # Short traces at the service entrance and yellow loading restrictions.
    for s,start,stop in [(1,-38.331,-11.917),(1,21.429,40.782),(-1,-42.313,26.176),(-1,33.324,40.177)]:
        edge=far if s<0 else near
        for u in (.17,.311):strip(start,stop,lambda x:edge(x)-s*u,.071,YEL)
    for s,places in [(1,[-31.425,-26.143,-21.501,-16.371,23.531,28.141,32.357,35.812]),
                     (-1,[-36.313,-31.351,-26.244,-21.531,-16.782,-12.074,-7.264,-2.263,2.728,7.736,12.759,17.71,22.773])]:
        edge=far if s<0 else near
        for x in places:
            for u in (x-.087,x+.087):
                edge_mark(u,edge(u),s)
    for x in [-33.621,-15.731,24.071,33.651]:drains(x,near(x)-.716)
    for x in [-37.615,-14.949,5.264,22.537,35.871]:drains(x,far(x)+.685)
    # Worn, slightly meandering repair joints.
    for x in (-18.662,6.143,24.299):
        z=axis(x)
        for j in range(9):
            p=lambda j:(x+.143*sin(j*1.265),z+(j-4.36)*.735)
            segment(p(j),p(j+1),.026,TAR)
def flags(r):
    setgroup(COL,'Park Row  /  flatted kerbs and flagstone joints')
    shades=[mat('Row   /   precast '+q,q,'concrete') for q in ('99958E','9F9A91','9F998F','A09C93','A19B8E','99958C','A39F91')]
    def pave(a,b,n,edge,side):
        w=.618
        for j in range(n):
            start=a+.309*(j%2)
            count=floor((b-start)/w)
            for k in range(count):
                left=start+k*w+.005;right=left+w-.011
                def v(x,d):
                    y=edge(x)+side*(.117+j*.413+d)
                    return (x,y,height(x,y)+.0054)
                Q=[v(left,0),v(right,0),v(right,.403),v(left,.403)]
                if side<0:Q.reverse()
                mesh(Q,[(0,1,2),(2,3,0)],r.choice(shades))
    pave(-37.696,-9.713,4,near,1)
    pave(-9.554,19.695,4,lambda x:-2.337,1)
    pave(19.699,37.244,4,near,1)
    pave(-43.157,1.269,7,far,-1)
    pave(1.28,25.696,6,far,-1)
    pave(33.064,41.569,7,far,-1)
    for x,y in [(-26,-1.337),(-27.188,-15.861),(-11.758,-15.203),(-1.93,-15.122),(9.277,-1.346),(23.663,-1.402),(36.281,-13.292)]:
        with frame(x,y,height(x,y)+.011):
            box(0,0,-.009,.641,.461,.043,IRON)
            box(0,0,.012,.591,.426,.011,CUT)
            for j in range(6):
                for k in range(4):
                    box(.087*(j-2.5),.091*(k-1.5),.018,.056,.015,.007,IRON,(-1)**(k+j)*.687)
    # Low LED heads over flat-cut galvanised posts at the actual breaks in
    # the frontage instead of reusing the ornamental Park Street lantern.
    for x,y,ang in [(-8.96,-1.773,-.178),(18.411,-2.039,.0),(-33.079,-14.266,pi)]:
        with frame(x,y,height(x,y),ang):
            cyl(0,0,3.91,.093,8.02,IRON,12,.054)
            cyl(0,0,.817,.117,1.755,BOLL,12,.113)
            cyl(0,0,1.681,.119,.036,LEAD,12)
            box(0,-.107,1.034,.116,.031,.437,IRON)
            beam((0,0,7.886),(0,-.568,8.074),.046,IRON,8)
            beam((0,-.568,8.074),(0,-1.414,8.167),.038,IRON)
            box(0,-1.607,8.161,.211,.643,.091,IRON)
            box(0,-1.645,8.109,.191,.478,.024,PALE)
            box(0,-.131,1.275,.063,.015,.094,ART)
def court(r):
    # Warm stone front and two gateposts flanking the Wills side entrance.
    setgroup('Street | Furniture','Park Row  /  walls and courtyard benches')
    stone=mat('Row   /   court wall','B7AA8D','render')
    rough=mat('Row   /   nibs','897A65','stone')
    olive=mat('Row   /   algae','787150','concrete')
    def line(x):return -16.869+.0236*(x-6.55)
    def wall(a,b,h,colour):
        for j in range(ceil((b-a)/.91)):
            w=(b-a)/ceil((b-a)/.91)
            x=a+(j+.5)*w;y=line(x)
            low=height(x,y)
            with frame(x,y,low,.02361):
                box(0,0,h*.5-.111,w+.003,.422,h+.226,colour)
                box(0,0,h+.057,w-.007,.51,.141,rough)
                box(0,.208,h-.042,w-.006,.065,.059,rough)
                box(0,.178,.083,w,.108,.214,olive)
                for k in range(r.randint(1,4)):
                    x0=r.uniform(-w*.428,w*.428)
                    l=r.uniform(.094,h*.712)
                    face([(x0,.216,h-.04),(x0+r.uniform(.01,.063),.216,h-.054),(x0+.007,.216,h-l)],olive)
    wall(6.383,12.712,.871,stone)
    wall(12.712,15.811,1.518,stone)
    wall(15.811,17.308,.472,rough)
    wall(17.308,19.456,1.457,rough)
    wall(21.389,24.734,1.568,stone)
    for x in (6.57,17.56,19.32,21.59,24.587):
        y=line(x);z=height(x,y)
        box(x,y,z+.59,.549,.659,1.825,stone)
        box(x,y,z+1.511,.676,.817,.117,rough)
        box(x,y,z+.143,.656,.767,.31,rough)
    for x in (8.253,11.11):
        y=line(x)+.523
        with frame(x,y,height(x,y),.0236):
            for u in (-.854,.857):box(u,0,.167,.207,.327,.517,IRON)
            for k in range(6):
                box(0,(k-2.5)*.078,.424,2.709,.070,.087,mat('Row   /   oiled oak','665440','paint'))
                for u in (-.854,.857):cyl(u,(k-2.5)*.078,.469,.011,.007,LEAD,6)
    for x,y in ((14.812,-16.048),(23.751,-15.986)):
        with frame(x,y,height(x,y),pi):
            cyl(0,0,1.612,.049,3.331,BOLL,9)
            box(0,.059,2.885,.723,.129,.617,BOLL)
            box(0,-.023,2.884,.681,.057,.557,REF)
            box(0,-.063,3.035,.627,.024,.159,IRON)
            for j in range(4):
                box(0,-.057,2.897-.074*j,.42+.077*(j%2),.017,.027,BOLL)
            label('P',-.247,-.083,3.041,.173,REF,font='Sans')
    # Campus-side furniture. The cycle stands are rectangular hoops, each
    # taking one bicycle on either side.
    for x,y,n in [(-21.79,-15.484,4),(-43.818,-15.678,6)]:
        for j in range(n):
            if j%3:continue
            u=x+(j-(n-1)*.5)*1.031
            with frame(u,y,height(u,y),pi*.52):
                for s in (-1,1):
                    cyl(s*.383,0,.337,.029,.827,LEAD,9)
                    cyl(s*.383,0,.023,.074,.034,IRON,10)
                beam((-.383,0,.747),(.383,0,.747),.027,LEAD)
def build():
    r=random.Random(68073)
    with frame(*geo.origin,0,geo.angle):
        mark();bypass();flags(r);court(r)
def actors(parked):
    # UK left-hand flow. Clear the loading bay and the independent survey
    # sightlines. All four contacts use activity's plane + suspension fit.
    for j,(x,y,sg,kind) in enumerate([(-31.27,-10.242,-1,'suv'),(-23.597,-5.995,1,'car'),
                                      (10.313,-7.791,1,'car'),(23.884,-9.407,-1,'van'),
                                      (35.623,-5.61,1,'taxi')]):
        theta=geo.angle+atan2(axis(x+.5)-axis(x-.5),1)+(pi if sg<0 else 0)
        parked(*geo.world(x,y),theta,kind,300+j)
ITEMS=[(14.21,-15.884,'bin',pi),(37.923,-12.098,'bin',pi),
       (30.284,-15.421,'bollard',pi),(26.279,-15.881,'bollard',pi),
       (4.411,-16.594,'bollard',pi),(27.412,-20.721,'bollard',pi)]
REPLACED=[(x,y,k) for x,y,k,a in ITEMS]+[(10.88,-16.28,'bench'),(-21.79,-15.484,'bike'),(-43.818,-15.678,'bike')]
def replaces(x,y,kind):
    u,v=geo.local([x,y])
    return any(k==kind and hypot(u-a,v-b)<.12 for a,b,k in REPLACED)
def people(obj):
    def add(x,y,angle,kind,i):
        return obj(*geo.world(x,y),geo.angle+angle,kind,i)
    for j,(x,y,k,a) in enumerate(ITEMS):
        add(x,y,a,k,371+j)
    for x,y,n in [(-21.79,-15.484,4),(-43.818,-15.678,6)]:
        for j in range(n):
            if j%3:add(x+(j-(n-1)*.5)*1.031+.113,y,pi*.52,'bike',(303 if n==4 else 312)+j)
    for j,(x,y,a) in enumerate([(-29.55,-1.088,.171),(-18.508,-1.019,pi+.015),(-17.632,-1.66,pi-.026),
                                  (-10.472,-1.195,.165),(.741,-1.288,-.068),(4.512,-1.359,pi-.136),
                                  (16.633,-1.153,pi+.114),(23.031,-1.192,.019),(33.174,-1.664,.263),
                                  (-26.624,-15.693,pi+.18),(-19.361,-15.769,-1.8),(-7.803,-14.919,pi),
                                  (-1.767,-15.36,.075),(6.279,-14.627,-.056),(17.677,-14.686,pi+.07),
                                  (22.139,-18.036,-1.598),(34.679,-14.426,pi+.145),(34.118,-15.336,pi+.014)]):
        add(x,y,a,'umbrella' if j in [0,5,11] else 'person',409+j)

STREET_TREES=[(-36.051,2.77,6.2),(-33.648,6.915,6.933),(-31.512,10.973,6.53),
              (-29.248,14.665,6.074),(-27.369,18.326,5.811),(-31.533,-14.44,4.83),
              (-18.974,-14.355,4.911),(-6.432,-14.56,5.379),(17.977,-18.981,10.911),
              (14.877,-23.278,10.013),(8.387,-27.847,8.343),(21.998,-23.699,8.681)]
def planting(records):
    for i,(x,y,h) in enumerate(STREET_TREES):
        a,b=geo.world(x,y)
        if any(hypot(a-u,b-v)<2.21 for u,v,t in records):continue
        records.append((float(a),float(b),{'species:en':'hawthorn' if i<8 else 'lime','height':str(h),'source':'reconstructed Park Row'}))
    with frame(*geo.origin,0,geo.angle):
        setgroup('Street | Furniture','Park Row  /  planted tree pits')
        for x,y,h in STREET_TREES[:8]:
            with frame(x,y,height(x,y)):
                cyl(0,0,-.016,.398,.082,CUT,14)
                for k in (-1,1):
                    cyl(k*.226,.036,.726,.034,1.601,mat('Row   /   supporting stakes','725442','paint'),7)
                    beam((k*.226,.036,1.414),(0,0,1.452),.011,BOLL)
