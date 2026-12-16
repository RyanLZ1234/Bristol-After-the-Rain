"""Brandon Hill entrance and the corner with Charlotte Street South.
OSM points and the September 2025 survey are in field_notes_t41.txt.
The wall and gate have estimated heights and slopes, in metres.
"""
from george_fabric import *
from george_steps import lamp,ironwork,blackened,lane,gilt
from george_court import fz
from paving_stone import level,ground_bvh
from mathutils import Vector
import north_furniture as nf
import streetlife as life

acid=m('Park / rust bloom','704C32','rust')
creamplate=m('Park / enamel nameplate','DBDAD3','paint')
greenplate=m('Park / Bristol parks','2F4740','paint')
psign=m('Park / parking blue','233B76','paint')
ledge=colours('Park / eroded sandstone','626054 555047 69645C 55514D 656052 69685E','stone.rubble')

def foot(t,v,offset=.0):
    return (*gg.pos(t,v),fz(t,v)+offset)
def boundary():
    setgroup(GC,'Brandon  /  Pennant dwarf wall and raked railings')
    r=Random(57223)
    def run(q):
        prev=None
        for l,h in zip(q,q[1:]):
            t,v,d=l;a,b,c=h
            n=max(1,round(hypot(t-a,v-b)/2.623))
            for j in range(n+1):
                if j==0 and prev is not None:continue
                k=j/n;x=t+(a-t)*k;y=v+(b-v)*k
                z=fz(x,min(7.879,y))
                now=(*gg.pos(x,y),z+d+(c-d)*k)
                if prev is not None:
                    def lay(u):return (u[0],u[1],u[2]-.464)
                    slope(lay(prev),lay(now),.307,.827,r.choice(ledge),-.006)
                    for u in range(3):
                        def at(index):
                            w=(u+index)/3
                            return tuple(x+(y-x)*w for x,y in zip(prev,now))
                        slope(at(0),at(1),.365,.116,r.choice(cut[1:6]),.004)
                    def up(p):return p[0],p[1],p[2]+.044
                    fence(up(prev),up(now),.962,.133,ironwork,1,1)
                prev=now
        return prev
    run([(194.846,8.213,.249),(198.251,8.227,.31),(235.341,8.223,.312),
         (261.79,8.24,.306),(266.67,8.401,.349),(270.437,8.739,.371),
         (272.299,8.651,.397),(273.435,8.32,.393),(274.028,7.512,.308),
         (274.62,4.31,.256),(275.162,2.02,.221)])
    run([(260.97,-7.119,.312),(272.143,-7.01,.329),(273.974,-6.17,.361),
         (274.657,-4.373,.371),(275.06,-1.574,.216)])

def entrance():
    setgroup(GC,'Brandon  /  park gates, iron collars, stays, bin and cycle')
    for s,t,v in [(-1,275.06,-1.574),(1,275.162,2.02)]:
        z=fz(t,v)
        with frame(*gg.pos(t,v),z,gg.theta-s*.219):
            box(0,0,.706,.152,.152,1.802,blackened)
            for h,w,b,material in ((.134,.214,.436,ironwork),(.349,.226,.074,iron),
                 (1.386,.19,.107,iron),(1.496,.223,.057,ironwork)):
                box(0,0,h,w,w,b,material)
            cyl(0,0,1.579,.132,.134,ironwork,8,.047)
            sphere(0,0,1.683,.064,.064,.091,blackened,8,5)
            for h in (.419,1.292):
                box(.142,0,h,.172,.071,.061,iron)
                cyl(.198,0,h,.043,.131,acid,9)
            # Both leaves are folded against the paths behind the piers.
            fence((.191,0,.291),(1.703,0,.309),1.096,.129,blackened,1,1)
            slope((.177,0,.334),(1.695,0,.352),.043,.081,ironwork)
            slope((.195,.016,.383),(1.697,.016,1.31),.024,.029,ironwork)
            box(1.689,0,.773,.045,.053,1.211,blackened)
            box(1.666,.011,.705,.102,.072,.168,strap)
            for d in (.114,.205):cyl(1.69,0,d,.014,.171,strap,8)
    with frame(*foot(275.346,.343),gg.theta):
        box(0,0,.051,.229,.229,.135,strap)
        cyl(0,0,.461,.071,.861,blackened,12)
        for h in (.137,.723,.803,.90):cyl(0,0,h,.077,.042,creamplate if h==.803 else strap,12)
        sphere(0,0,.934,.071,.071,.086,blackened,10,5)
    with frame(*foot(273.562,-2.756,.121),gg.theta):lamp(4.571)
    with frame(*foot(277.402,-.782),gg.theta-pi*.5):
        cyl(0,0,.352,.304,.827,greenplate,16,.333)
        for h in (.163,.679,.817):cyl(0,0,h,.34,.051,blackened,16)
        for j in range(16):
            a=j*tau/16
            with frame(.344*cos(a),.344*sin(a),.417,a):
                box(0,0,0,.037,.081,.63,greenplate)
        for s in (-1,1):box(s*.251,0,.888,.095,.317,.296,greenplate)
        cyl(0,0,1.063,.36,.123,blackened,16,.253)
        label('LITTER',0,-.368,.598,.046,gilt,0,.253)
    t=273.534;v=2.988
    with frame(*gg.pos(t,v),fz(t,v)+.123,gg.theta+.053):
        life._bike(6)
    with frame(*foot(274.964,2.71,.12),gg.theta-pi*.5+.094):
        for s in (-1,1):box(s*.408,0,.952,.064,.064,2.139,greenplate)
        box(0,0,1.689,.896,.086,.59,greenplate)
        label('BRANDON HILL',0,-.046,1.824,.098,creamplate,0,.77,'Roman')
        box(0,-.046,1.733,.727,.01,.01,gilt)
        label('Welcome to the park',0,-.052,1.613,.056,creamplate,0,.704,'Roman')

def corner():
    setgroup(GC,'Brandon  /  Charlotte Street South street furniture')
    # Recorded points from the OSM fixtures. Keep the box vertical.
    for t,v,yaw,prop in [(175.95,5.81,2.864,nf.letterbox),
                        (173.94,7.293,2.335,nf.grit_bin),(175.76,9.6,2.976,nf.grit_bin)]:
        with frame(*foot(t,v,.009),gg.theta+yaw):
            prop()
            if prop is nf.grit_bin:
                # Seats on the bank are cut level and sink past the lowest
                # of the four supports. The lid has a recessed hand grip.
                box(0,0,-.196,1.128,.744,.381,scoria)
                box(0,0,-.043,1.149,.762,.083,faded)
                for sx in (-.431,.431):
                    box(sx,-.281,.374,.033,.053,.43,nf.grit)
                    box(sx,.278,.619,.103,.077,.104,iron)
                box(0,-.288,.573,.246,.031,.041,oldiron)
                box(0,-.304,.609,.269,.05,.043,nf.grit)
            else:
                cyl(0,0,.049,.302,.091,blackened,22)
                for z1 in (.407,1.397):
                    cyl(0,0,z1,.257,.023,nf.red,22)
                label('POST',0,-.251,1.328,.048,blackened,0,.153,'Roman')
                for x1 in [-.094,.094]:
                    for h in (.77,1.068):sphere(x1,-.233,h,.013,.011,.012,blackened,7,4)
    t=171.68;v=9.27
    with frame(*foot(t,v),gg.theta-pi/2):
        for x in [-.917,.917]:
            box(x,0,.524,.038,.038,1.364,blackened)
            box(x,0,.673,.052,.056,.077,iron)
        box(0,0,1.074,1.929,.056,.266,blackened)
        box(0,-.028,1.074,1.903,.008,.233,creamplate)
        label('CHARLOTTE STREET SOUTH',0,-.035,1.072,.132,blackened,0,1.798,'Sans')
    for t,v in [(177.294,5.624),(193.534,6.722),(216.142,4.303),(230.908,4.248),(250.211,4.12)]:
        with frame(*foot(t,v),gg.theta+pi-.13):
            cyl(0,0,1.313,.031,2.817,zincdark,9)
            for z in (2.257,2.474):cyl(0,0,z,.039,.031,strap,9)
            box(0,-.047,2.369,.368,.027,.569,iron)
            box(0,-.061,2.369,.354,.005,.549,creamplate)
            box(-.088,-.064,2.552,.139,.004,.14,psign)
            label('P',-.088,-.069,2.555,.112,creamplate,0,.112)
            label('Mon – Sat',0,-.069,2.421,.052,blackened,0,.291)
            label('8 am – 6 pm',0,-.069,2.338,.051,blackened,0,.324)
            label('Permit holders',0,-.069,2.209,.041,blackened,0,.317)


def edge():
    # Irregular patches of uncut grass beneath the rail and rounded turn.
    # Ray-test only the turf so blades do not grow through the pavement.
    s=ground_bvh(('grass',));down=Vector((0,0,-1))
    r=Random(17442)
    blades=colours('Verge / shade','586135 5C6537 585C34 706F39 7F7643 7D774E 72673F 7E7843 5A6429 626A3F','leaf')
    setgroup(GC,'Brandon  /  tufts at the limits of mowing')
    V=[];F=[];M=[]
    for i in range(457):
        if i<98:
            t=r.uniform(175.,194.83);v=8.107+r.expovariate(2.266)
        elif i<312:
            t=r.uniform(194.832,260.31);v=8.454+r.expovariate(3.411)
        elif i<375:
            t=r.uniform(262.,275.28);v=8.419+r.expovariate(1.748)
        else:
            t=r.uniform(276.381,285.5);v=r.uniform(-8.491,9.59)
        height=.034+.137*r.random()**2
        k=r.choice(blades)
        for j in range(r.randint(6,24)):
            x,y=gg.pos(t+r.gauss(0,.131),v+r.gauss(0,.068))
            hit=s.ray_cast(Vector((x,y,64)),down,36.)[0]
            if hit is None:continue
            z=hit.z-.008
            for j in range(r.randint(3,6)):
                a=r.random()*tau;w=r.uniform(.0014,.0044)
                h=height*r.uniform(.391,1.14);b=h*r.uniform(.123,.744)
                u=cos(a);l=sin(a)
                m0=len(V)
                V.extend([(x-l*w,y+u*w,z),(x+l*w,y-u*w,z),(x+.19*u*b+l*w,y+.19*l*b-u*w,z+h*.613),
                     (x+u*b,y+l*b,z+h),(x+.19*u*b-l*w,y+.19*l*b+u*w,z+h*.613)])
                F.extend([(m0,m0+1,m0+2,m0+4),(m0+2,m0+3,m0+4)])
                M.extend([k if r.random()>.253 else r.choice(blades)]*2)
    if F:mesh(V,F,M)

def build():
    life._init()
    throat()
    boundary()
    entrance()
    corner()
    edge()


def throat():
    setgroup(GC,'Brandon  /  granite setts at the entrance to the park')
    from road_skin import asphalt
    r=Random(83471)
    S=asphalt()
    for s in (-1,1):
        def edge(t):
            v=gg.brandon.throat(t,s)
            z=S.height(*gg.world((t,v-.077*s)))
            if z is None:z=gg.grade(t)-.029
            return v,z+.129
        def loc(t,u):
            v,z=edge(t)
            return (*gg.pos(t,v+s*u),z-.004*u)
        e=np.linspace(269.771,275.516,22)
        for a,b in zip(e,e[1:]):
            d=min(3.625-abs(edge(a)[0]),3.625-abs(edge(b)[0]))
            h=max(3.625-abs(edge(a)[0]),3.625-abs(edge(b)[0]))
            if h<.028:continue
            def block(i,j,k,l,M,m0):
                p=[loc(a,i),loc(b,j),loc(b,k),loc(a,l)]
                q=[(x,y,z+m0) for x,y,z in p]
                rr=[(x,y,z-.245) for x,y,z in p]
                mesh(q+rr,[(0,1,2),(2,3,0),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],M)
            block(.0,.0,h+.067,d+.063,sooty,-.016)
            block(.0,.0,min(h+.065,.134),min(d+.062,.134),r.choice(cut),.008)
            i=.144
            while i<h-.042:
                k=i+r.uniform(.121,.209)
                if i<d-.013:block(i,i,min(h+.014,k),min(d+.012,k),r.choice(ledge+cut),r.uniform(-.005,.002))
                i=k+.008
