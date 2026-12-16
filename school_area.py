"""Area way between the two octagonal buttresses, University Rd.
Surviving lawn levels come from the north terrain. The stone curb, ironwork,
basement and both gates are modelled in the same datum as the cut.
"""
from campus_masonry import *
import school_axis as ax

oxblood=m('Geography / lower doors','86352F','paint')
deepred=m('Geography / V tongue','66282B','paint')
turquoise=m('Geography / exit','296E62','paint')
coal=m('Geography / painted grille','292D2A','iron')
footscrape=m('Geography / gate wear','605D51','metal')
air=m('Geography / frosted light','81847C','window')
patio=colours('Geography / area flags','79756B 787065 827965 6F685D 6A655B','stone.tread')
# The sheer wall depth is real. A continuous subgrade behind it prevents
# the old public path from bridging across the heads of the openings.
def wall_segment(a,b,r):
    v=Vector((b[0]-a[0],b[1]-a[1],0))
    w=v.length
    z0,z1=ax.coping(a[0]),ax.coping(b[0])
    with frame(*a,0,atan2(v.y,v.x)):
        def p(x):return z0+(z1-z0)*x/w
        def slab(i,j,d,dz,h,ma):
            pts=[(x,y,p(x)+dz+t)for t in (-h,0) for x,y in [(i,-d),(j,-d),(j,d),(i,d)]]
            mesh(pts,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],ma)
        slab(-.009,w+.011,.137,-.073,1.62,crust)
        n=max(1,round(w/.68))
        for k in range(n):
            i,j=k*w/n,(k+1)*w/n
            slab(i+.002,j-.002,.164,0.,.126,r.choice(patio))
            slab(i+.004,j-.004,.168,-.018,.009,r.choice(soot))
        N=max(1,round(w/.125))
        for j in range(N+1):
            x=w*j/N
            z=p(x)
            post=j in (0,N) or j%11==0
            a=.0245 if post else .0113
            box(x,0,z+.489,a*2,a*2,1.044,coal)
            if post:
                box(x,0,z+.045,.089,.092,.091,coal)
                box(x,0,z+.96,.079,.079,.031,coal)
                sphere(x,0,z+1.04,.042,.042,.047,coal,8,5)
            else:
                cyl(x,0,z+1.006,.021,.045,footscrape,7)
                cyl(x,0,z+1.052,.024,.092,coal,5,.002)
        for h in (.091,.868,.944):
            slab(-.017,w+.016,.019,h,.025,coal)

def lightwell(r):
    # The iron rails enclose an area which is offset in plan at the
    # staircase. The return walls follow the grade on the *street* side.
    for a,b in ((1.101,4.302),(5.602,9.109)):
        pa,pb=(a,ax.parapet(a)),(b,ax.parapet(b))
        for u,v in [((a,-.537),pa),(pa,pb),(pb,(b,-.526))]:
            if a>5 and v==pa:continue  # open return at the gate landing
            wall_segment(u,v,r)
        w=(b-a)/6
        prism([(a,pa[1]),(b,pb[1]),(b,-.367),(a,-.367)],55.77,ax.FLOOR-.028,crust)
        for j in range(6):
            x0=a+j*w+.004;x1=a+(j+1)*w-.004
            prism([(x0,ax.parapet(x0)),(x1,ax.parapet(x1)),(x1,-.392),(x0,-.392)],
                  ax.FLOOR-.037,ax.FLOOR,r.choice(patio))
        for x in (a+.25,b-.26):
            box(x,-.954,ax.FLOOR+.001,.136,.216,.008,coal)
            for i in range(6):bar(x,-1.04+.033*i,ax.FLOOR+.009,.116,.006,.006,footscrape)
    # Cross the kerb onto a shallow top landing, then descend *along*
    # the wall. The former transverse stair ended at a solid breast.
    top=56.941
    box(4.952,-1.181,56.249,1.317,1.402,1.323,crust)
    for j in range(3):
        box(4.952,-1.702+j*.477,top-.036,1.311,.473,.072,r.choice(patio))
    for j in range(1,5):
        a=5.601+(j-.5)*.236
        h=top-(top-ax.FLOOR)*j/5
        box(a,-1.161,(h+55.72)*.5-.029,.239,1.358,h-55.77,crust)
        box(a+.013,-1.161,h-.039,.253,1.331,.078,r.choice(patio))
        box(a+.141,-1.161,h-.036,.013,1.324,.029,sill)
    for i in range(3):
        y=-1.865-.019*i
        box(5.558+.052*i,y,56.852,.127,.14,.491,crust)
    # Painted service gate is hinged on the downhill cheek.
    for t in (0.,1.129):
        box(4.389+t,-1.827,top+.583,.058,.058,1.227,coal)
        sphere(4.389+t,-1.827,top+1.227,.059,.056,.059,coal,10,6)
    with frame(5.472,-1.822,top,-.029):
        for i in range(10):
            u=-.061-i*.106
            bar(u,0,.538,.022,.022,.966,coal)
            cyl(u,0,1.051,.02,.123,coal,5,.001)
        for h in (.088,.822,.966):box(-.544,0,h,1.092,.041,.042,coal)
        for h in (.167,.924):cyl(.007,0,h,.035,.107,footscrape)
        box(-.88,-.045,.638,.257,.022,.178,paper)
        box(-.88,-.064,.638,.128,.015,.126,wine)
        box(-.88,-.074,.637,.095,.008,.023,paper)
        bar(-1.001,-.057,.761,.027,.078,.131,footscrape)

def basement(r):
    # Two small emergency doors beneath the south pair of lights,
    # and one barred white two-light window on the uphill side.
    skin(.731,9.393,55.58,58.791,jointer,-.576)
    for a,b in ((.786,1.27),(3.778,6.532),(9.011,9.361)):
        rubble_strip(r,a,b,-.589,55.914,58.682,'wet')
    for a,b,t in ((1.1,3.95,57.981),(6.501,9.131,58.223)):
        rubble_strip(r,a,b,-.601,t,58.721)
    rubble_strip(r,1.17,3.891,-.604,55.976,56.971,'wet')
    for x in (7.175,8.396):
        with frame(x,-.61,56.086):
            bar(0,0,1.04,1.198,.184,2.158,sill)
            bar(0,-.094,.996,1.116,.041,2.043,void)
            bar(0,-.122,.986,1.022,.033,1.95,deepred)
            for i in range(13):bar((i-6)*.076,-.145,.98,.072,.021,1.92,oxblood)
            for side in (-1,1):
                box(side*.543,-.18,1.026,.043,.06,2.013,deepred)
                bar(side*.596,-.142,1.01,.097,.188,2.113,r.choice(ash))
                box(side*.596,-.143,.111,.138,.204,.216,sill)
            course(0,-.129,2.084,1.218,.215,.156,brown)
            bar(0,-.174,.072,1.022,.028,.139,deepred)
            box(0,-.228,.005,1.185,.322,.079,r.choice(courses))
            for u in (-.236,.236):
                bar(u,-.171,1.414,.411,.023,.175,turquoise)
                label('Fire exit' if u<0 else 'Keep clear',u,-.186,1.415,.052,paper,0,.377,'Sans')
            bar(.383,-.204,.987,.044,.054,.189,iron)
            beam((.38,-.247,.987),(.261,-.247,.987),.019,footscrape)
            bar(0,-.174,2.271,.433,.187,.126,lead)
            bar(0,-.274,2.278,.371,.068,.083,signWhite)
    x=2.541
    with frame(x,-.639,0):
        bar(0,0,57.408,2.463,.174,1.181,r.choice(ash))
        bar(0,-.104,57.401,2.107,.058,1.026,void)
        for i in (-1,1):
            X=i*.513
            box(X,-.168,57.401,.989,.086,.938,signWhite)
            for u in (-.223,.223):
                for z in (57.229,57.684):
                    bar(X+u,-.224,z,.4,.018,.581 if z<57.4 else .252,air)
                for h in (.0,.148,.301):bar(X+u+h-.152,-.238,57.412,.011,.013,.858,coal)
            for z in np.arange(57.037,57.873,.168):bar(X,-.249,z,.936,.019,.012,edge)
        course(0,-.159,56.891,2.461,.472,.114,sill)
        course(0,-.098,57.982,2.457,.266,.149,brown)
    lightwell(r)
