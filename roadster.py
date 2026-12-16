"""Air-cooled roadster on the side stand. Dimensions in metres.
Local +X to headlamp, Y to the rider's left. All fittings are geometry.
"""
from kit import *
import streetlife as st

def make():
    st._init()
    paint=mat('Roadster  /  blue black','182023','carpaint')
    saddle=mat('Roadster  /  saddle','302525','rubber')
    metal=mat('Roadster  /  electrolyte','605F59','metal')
    smoke=mat('Roadster  /  mirror','738995','glass')
    black,hub,rubber,zinc=st.iron,st.edge,st.rubber,st.zinc
    # Lean around the contact line, not around the axles.
    with frame(0,0,.006,0,0,-.138):
        def ring(x,y,z,r,t,m,n=32,k=7):st._ring(x,y,z,r,t,m,n,k)
        def bar(points,r,m):st._chain(points,r,m,8)
        def bolt(x,y,z,rad,gap,m,n=12):beam((x,y-gap*.5,z),(x,y+gap*.5,z),rad,m,n)
        for j in (-1,1):
            x=j*.709
            depth=.069 if j==1 else .087
            ring(x,0,.327,.326-depth,depth,rubber,42,12)
            ring(x,0,.327,.212,.026,hub,40,8)
            ring(x,0,.327,.203,.019,black,36)
            bolt(x,0,.327,.056,.184,hub,20)
            for k in (-1,1):
                y=k*(.083 if j>0 else .101)
                bolt(x,y,.327,.024,.039,zinc,8)
                ring(x,y*.614,.327,.146,.012,st.bare,36,6)
                ring(x,k*.043,.327,.223,.005,metal,38,5)
                ring(x,k*.047,.327,.26,.002,black,38,5)
                for i in range(10):
                    a=tau*i/10
                    beam((x+.036*cos(a),y*.42,.327+.036*sin(a)),
                         (x+.206*cos(a+.287*k),0,.327+.206*sin(a+.287*k)),.011,hub,6,.015)
                    beam((x+.041*cos(a),y*.58,.327+.041*sin(a)),
                         (x+.138*cos(a-.133),y*.59,.327+.138*sin(a-.133)),.008,metal,6)
                box(x-j*.133,y*.51,.351,.052,.057,.114,hub)
            # Pressed front mudguard and the deeper rear hugger.
            a,b=((.426,2.927) if j>0 else (.173,2.326))
            v=[];f=[]
            for i in range(17):
                t=a+(b-a)*i/16
                for l in range(7):
                    r=.365-.033*((l-3)/3)**4
                    v.append((x+r*cos(t),depth*1.164*(l-3)/3,.327+r*sin(t)))
                    u=len(v)-1
                    if l*i:f.append((u-8,u-7,u,u-1))
            mesh(v,f,paint)
        for j in (-1,1):
            beam((.707,.095*j,.334),(.567,.095*j,.709),.036,hub,10)
            beam((.567,.095*j,.709),(.458,.095*j,.965),.026,st.brass,12)
            beam((.458,.095*j,.965),(.44,.095*j,1.014),.032,zinc,12)
            bar([(-.71,.113*j,.321),(-.19,.106*j,.349),(.08,.112*j,.265),
                 (.318,.105*j,.307),(.436,.083*j,.834)],.026,black)
            bar([(.43,.083*j,.826),(-.161,.131*j,.584),(-.579,.107*j,.743),(-.817,.094*j,.774)],.025,hub)
            beam((-.697,.114*j,.335),(-.377,.124*j,.724),.035,black,10)
            for i in range(10):
                t=i/15
                beam((-.697+.32*t,.114*j,.335+.389*t),(-.69+.32*t,.114*j,.344+.389*t),.043,metal,10)
            # Bar ends, levers, mirror stalks and the convex silvered glass.
            bar([(.451,0,1.013),(.4,.165*j,1.062),(.34,.264*j,1.057),(.319,.392*j,1.051)],.015,zinc)
            beam((.34,.267*j,1.057),(.319,.392*j,1.051),.023,rubber,11)
            bar([(.362,.239*j,1.042),(.39,.244*j,1.052),(.378,.38*j,1.023)],.007,hub)
            bar([(.385,.239*j,1.061),(.383,.256*j,1.17),(.383,.345*j,1.241)],.009,black)
            sphere(.385,.347*j,1.235,.026,.071,.047,hub,14,6)
            sphere(.365,.347*j,1.235,.012,.063,.039,smoke,14,6)
            for x,z in [(.538,.826),(-.812,.721)]:
                bolt(x,.152*j,z,.012,.088,black)
                sphere(x,.192*j,z,.022,.032,.023,st.orange,8,4)
            # Opposed cylinder heads, separate cooling fins and header pipes.
            bolt(.106,.138*j,.411,.095,.147,metal)
            for l in range(8):bolt(.106,(.113+l*.014)*j,.411,.103,.006,st.bare,14)
            bolt(.106,.241*j,.411,.096,.064,hub,14)
            bolt(.106,.277*j,.411,.071,.012,metal,14)
            bar([(.17,.226*j,.391),(.266,.21*j,.338),(.287,.141*j,.236),
                 (.23,.117*j,.177),(-.22,.117*j,.159),(-.372,.158*j,.249)],.031,metal)
            beam((-.14,.137*j,.322),(-.14,.282*j,.322),.022,rubber)
        sphere(.091,0,.765,.336,.195,.173,paint,24,10)
        sphere(.101,0,.869,.246,.154,.081,paint,20,8)
        cyl(.148,0,.947,.052,.009,zinc,16)
        sphere(-.365,0,.768,.314,.149,.068,saddle,16,6)
        sphere(-.667,0,.811,.216,.142,.054,saddle,16,6)
        box(-.269,0,.577,.303,.246,.211,black)
        sphere(.005,0,.424,.238,.171,.212,hub)
        bolt(-.095,0,.405,.124,.322,metal,18)
        beam((-.291,.158,.243),(-.842,.182,.434),.083,st.bare,18,.095)
        beam((-.836,.181,.434),(-.859,.182,.441),.072,black,16)
        # Side stand to the road and its broad foot.
        beam((-.185,.128,.283),(-.338,.323,.045),.013,hub,9)
        box(-.34,.323,.046,.068,.042,.009,black)
        beam((.439,0,.819),(.613,0,.819),.124,paint,24)
        beam((.593,0,.819),(.629,0,.819),.117,zinc,24)
        sphere(.631,0,.819,.024,.106,.106,smoke,22,10)
        for z in range(-3,4):
            w=sqrt(.0095-(z*.025)**2)
            beam((.654,-w,.821+z*.025),(.654,w,.821+z*.025),.0029,st.bare,5)
        for j in (-1,1):
            cyl(.448,.066*j,1.012,.058,.072,hub,16)
            cyl(.448,.066*j,1.052,.052,.009,smoke,16)
        sphere(-.877,0,.731,.032,.097,.029,st.signred)
        beam((-.873,0,.718),(-1.036,0,.518),.027,black)
        with frame(-1.026,0,.511,-pi/2,roll=.124):
            st._plate(0,0,0,.218,.017,.161,.008,st.traffic)
            for j in (-1,1):
                for k in range(4):box((k-1.5)*.039,-.009,j*.031,.021,.003,.037,black)
