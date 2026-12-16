"""The former medical school on University Road. Historic England 1202652.
A three-bay entrance range, full-height canted turn and a two-bay gable
with the chimney between its windows. All heights in national datum.
"""
from campus_masonry import *
import school_windows as sw

def door(x,y,z,w):
    # The door lies behind the second, smaller arch inside the porch.
    with frame(x,y,z):
        bar(0,.042,1.17,w+.217,.135,2.443,void)
        arch_fill(0,-.042,2.108,w/2,.356,oak,18,.24)
        for sign in [-1,1]:
            X=w*.249*sign
            box(X,-.071,1.079,w*.495,.081,2.11,bronce)
            for u in (-.185,.185):
                for h in (.394,.983,1.666):
                    bar(X+u,-.117,h,.289,.023,.518,darkwood)
                    bar(X+u,-.143,h,.227,.045,.444,bronce if h<1.4 else stained)
            bar(X,-.152,.058,.747,.059,.071,brass)
            bar(sign*.067,-.172,1.105,.064,.052,.421,brass)
            sphere(sign*.066,-.22,1.012,.042,.054,.047,brass,8,5)
            fillet=sign*(w*.5+.112)
            box(fillet,-.091,1.053,.214,.211,2.28,brown)
            cyl(fillet,-.203,1.076,.051,2.188,light,8)
            for h in (.163,2.092):box(fillet,-.116,h,.247,.267,.109,sill)
        for j in range(3):
            mould(0,-.168-j*.034,2.09,.5*w+j*.067,.367+j*.057,.075,.129,light if j!=1 else sill,24,.22)
        stone_lights(0,-.061,w,2.796,3.511,3,Random(7113),2,0)
        bar(.579,-.2,1.639,.235,.019,.32,signWhite)
        for h in [1.591,1.639,1.687]:bar(.579,-.222,h,.188,.022,.012,lead)
        box(1.064,-.143,1.109,.159,.156,.337,edge)
        bar(1.064,-.233,1.107,.119,.03,.088,zincdark)
        bar(1.064,-.256,1.184,.098,.017,.009,beading)

def entry(x,r):
    with frame(x,0,0):
        z=58.767
        skin(-1.676,1.733,57.191,63.332,jointer,-.06)
        door(-.191,-.102,z,1.443)
        for u in (-1.362,1.242):
            stone_lights(u,-.092,.316,z+.882,z+3.601,1,r,1,.492,False)
        box(.984,-.291,z+1.517,.424,.052,.206,brass)
        label('UNIVERSITY',.984,-.323,z+1.52,.041,ruby,0,.379,'Sans')
        # Mixed stone voussoirs around the raised arch. Deep side returns
        # let the jamb project a full metre without filling the doorway.
        for side in (-1,1):
            X=1.621*side
            box(X,-.633,60.129,.393,1.207,4.216,brown)
            for u in (0,.172,.312):
                cyl(X-side*(.146-u*.42),-1.17-u*.31,60.113,.084,3.721,r.choice(ash),9)
            # Set the low plinth back against the shaft, leaving the second
            # nosing clear below it. Position the stone bed behind the mould.
            box(X,-.661,58.288,.483,1.205,.526,crust)
            course(X,-.654,58.607,.574,1.237,.152,sill)
            for h in (58.789,59.338,61.834):
                course(X,-.708,h,.574,1.32,.152,sill if h<59 else brown)
        for j in range(4):
            m0=light if j%2==0 else r.choice(ash)
            mould(0,-.694-.052*j,61.834,1.422+.114*j,.904+.11*j,.136,1.151,m0,24,.355)
        for j in range(14):
            # Fill curved spandrel only above the external arch line.
            a,b=pi*j/14,pi*(j+1)/14
            def pt(t):return (1.77*cos(t),61.803+1.277*sin(t)*(1-.355*abs(cos(t))))
            x0,z0=pt(a);x1,z1=pt(b)
            face([(x1,-1.173,z1),(x0,-1.173,z0),(x0,-1.173,63.217),(x1,-1.173,63.217)],r.choice(ash))
        course(0,-.717,63.294,3.653,1.297,.178,sill)
        box(0,-.69,63.352,3.53,1.291,.119,light)
        parapet_grid(0,-1.173,63.508,3.214,.68,14,r,True)
        # A shallow top landing before the door, then four full-width nosings.
        box(0,-.509,z-.531,2.932,1.054,.941,crust)
        box(0,-.509,z-.052,2.932,1.054,.103,tread)
        stair(0,-1.017,z-.151,4,3.113,1.21,.608,r)
        for xx in (1.613,-1.611):
            bar(xx,-1.106,z-.423,.152,.416,.954,crust)

def front(r):
    # Existing OSM pier returns at x=4.39 and 7.89 are retained and capped.
    with frame(-13.94,11.90,0,-pi/2):
        w=11.874
        for a,b in [(0,7.959),(7.959,11.874)]:
            for lo,hi in ((57.839,59.277),(62.837,64.171),(67.533,68.474)):
                if a>7 and lo<60:continue
                rubble_strip(r,a,b,-.094,lo,hi,'red')
        for a,b in ((.16,1.035),(3.51,4.85),(7.166,8.514),(11.14,w)):
            rubble_strip(r,a,b,-.09,59.212,68.372)
        # Ground level has two banks only. The third is the arched entrance.
        for j,(x,span) in enumerate(((2.199,2.754),(6.137,2.632),(9.797,2.577))):
            if j<2:sw.window(x,-.11,span,59.392,62.771,3,r,2,.666)
            sw.window(x,-.103,span,64.461,67.679,3,r,2,.63)
            if j==2:continue
            for k in range(-5,6):
                X=x+k*.262
                with frame(X,-.155,63.153-.092*(k/5)**2,0,k*.073):
                    bar(0,0,0,.251,.092,.309,r.choice(stonework[:8]))
        for t in (58.946,59.177,63.54,64.183,67.995,68.258):
            L=w if t>64 else 7.981
            course(L/2,-.139,t,L+.101,.418,.139,sill if t<59.2 else brown)
        for j,x in enumerate((.25,4.374,7.893,11.633)):
            y=-.838 if j in (1,2) else -.432
            D=-y
            bar(x,y*.5,63.43,.644,D+.092,10.624,jointer)
            rubble_strip(r,x-.325,x+.325,y-.047,58.176,68.734,step=.222)
            for k in (-1,1):blocks(x+k*.321,y-.066,58.731,68.43,-k,brown,.268)
            for zz in (58.934,59.29,63.548,67.954,68.332):course(x,y*.54,zz,.779,D+.284,.151,light)
            if j in (1,2):
                pediment(x,y-.129,66.532,.597,.673,chalkstone)
                course(x,y,66.371,.684,.356,.246)
                bar(x,y-.171,65.943,.162,.128,.828,sill)
            tooth(x,y-.131,67.962,1.)
        for x in (.651,4.915,11.142):
            rainpipe(x,-.429,here(x-.129,-.442),68.082,r,True,hoppers=(63.776,) if x>8 else (),socket=True)
        crown(w*.5,-.156,68.476,w,.444,r,1.03)
        x=5.94
        school_board(x,-1.014,max(here(x-.469,-1.014),here(x+.469,-1.014))+.01)
        entry(9.79,r)

def canted(p,r):
    part=p['parts'][1]
    a,b=p['ctr'];u,v=cos(p['angle']),sin(p['angle'])
    for k in (13,14,15):
        X,Y,A,B=part['walls'][k][:4]
        w=hypot(A-X,B-Y)
        with frame((X-a)*u+(Y-b)*v,(Y-b)*u-(X-a)*v,0,atan2(B-Y,A-X)-p['angle']):
            g=here(w/2,-.192)
            for lo,hi in [(g-.42,59.186),(62.833,64.212),(67.709,68.491)]:
                rubble_strip(r,0,w,-.024,lo,hi,'wet' if lo<59 else 'red')
            if k!=13:
                sw.window(w*.5,-.036,w-.517,59.381,62.884,3 if w>2.6 else 2,r,2,.666)
                sw.window(w*.5,-.051,w-.519,64.479,67.686,3 if w>2.6 else 2,r,2,.639)
                if k==15:
                    sw.basement(w*.5,1.251,Random(1221))
                    with frame(w,0,0):sw.step_pedicel()
            for a0,b0 in ((g-.173,58.455),(58.833,59.057)):
                for x0,x1 in ((.162,w*.5-.811),(w*.5+.811,w-.167)) if k==15 else ((.23,w-.197),):
                    rubble_strip(Random(k+112),x0,x1,-.082,a0,b0,'red',.164)
            for zz in [58.54,58.736,59.146,63.511,64.159,67.966,68.241]:
                course(w/2,-.064,zz,w+.079,.347,.137,sill)
            for x in (.038,w-.041):
                side=1 if x<w*.5 else -1
                for j,t in enumerate(np.arange(g-.148,68.418,.271)):
                    w0=.182 if j%2 else .111
                    bar(x+side*w0*.5,-.092,t,w0,.124,.262,r.choice(ash))
            crown(w*.5,-.063,68.484,w,.482,r,.964)
            if k==14:rainpipe(w-.202,-.296,here(w-.331,-.309),68.349,r,True,socket=True)
            if k==15:
                from school_apron import heel
                heel(.037,-.167,.165,Random(1501),.59)
                heel(w*.5,-.294,w-.48,Random(1514),.44)
                heel(w-.17,-.279,.387,Random(1532),.97)

def gable(r):
    import school_gable
    school_gable.build(r)

def south(p,r):
    setgroup('10  /  University Road','Geography · South Block / entrance and cant')
    front(r)
    canted(p,r)
    setgroup('10  /  University Road','Geography · South Block / street gable and area')
    gable(r)

def entrance_cap(p,q):
    a,b=p['ctr'];c,s=cos(p['angle']),sin(p['angle'])
    def f(x,y,h):
        d=(x-a)*c+(y-b)*s
        return x,y,max(68.47,min(h,71.86+(d+9.65)*.805))
    roof=[[f(*u)for u in tri]for tri in q['roof']]
    gables=[(*f(*u[:3]),*f(*u[3:]))for u in q['gables']]
    return dict(q,roof=roof,gables=gables)
