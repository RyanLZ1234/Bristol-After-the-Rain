"""The red infill and the east and west ends of St Brandon's House.
See the front-on and raking checks in field_notes_t41. The masonry
breaks and doors do not line up with OSM address labels at this point.
"""
from george_fabric import *
from george_paty import heel,bridge,back,roof,water,BLUE,grilles
from george_court import fz

old=m('Brandon / red faces','934B3D','brick.school')
rubbed=m('Brandon / gauged arches','924834','brick')
tall=m('Brandon / red flush','884331','brick.school')
panelstone=m('Brandon / rain cartouche','A38B67','stone.rustic')
greywall=m('Brandon / rubble plinth','736B5D','stone.rubble')
spots=colours('Brandon / red header','904034 893D30 9B4936 884438 824137 A74B36','stone.ashlar')
lantern=m('Brandon / opal','CDC5A2','glass')

def infill():
    a=187.329;w=14.623;d=14.241
    e=55.96;h=57.392;r=Random(187329)
    door=w-1.519
    z=heel(a+door)+.135
    setgroup(GC,'West of 27  /  six bays and an uphill entrance')
    with frame(*gg.xy(a,-8.468),0,gg.theta):
        A=Ashlar(w,z-6.437,e-.395,old)
        for j in range(6):
            x=1.519+(door-1.519)*j/5
            if j==5:
                A.open(x,1.324,z-.053,z+2.797,shade,.318,arch=.209,trim=lintel)
                panel(x,.114,z,1.272,2.286,BLUE,True)
                box(x,.097,z+2.329,1.322,.108,.089,creamy)
                for s in (-1,1):
                    box(x+s*.632,.067,z+1.349,.074,.154,2.861,creamy)
                    box(x+s*.764,-.039,z+2.728,.204,.216,.453,lintel)
                for u in range(9):
                    for s in (-1,1):
                        k=(u-4)*.201
                        l=max(-.617,k-.25);p=min(.617,k+.25)
                        if l<p:
                            beam((x+l,.135,z+2.633+s*(l-k)),(x+p,.135,z+2.633+s*(p-k)),.012,tar,6)
                mould(x,-.054,z+2.793,.709,.201,.158,.237,honey,12)
                box(x,-.073,z+2.975,.146,.243,.326,washed)
                box(x,-.101,z-.048,1.513,.684,.128,coping)
            else:
                georgian(A,x,1.282,z+.157,z+2.637,4,r)
                if j in (1,2,3):
                    box(x,.195,z+.77,1.247,.015,1.205,shelf[[2,3,0,4][j]])
            for b,t,n in [(z+3.644,z+6.104,4),(z+7.679,z+9.847,4)]:
                georgian(A,x,1.271,b,t,n,r)
            for Z in [z+6.104,z+9.847]+([] if j==5 else [z+2.637]):
                for k in range(17):
                    box(x+(k-8)*.083,-.012,Z+.161,.078,.026,.285,r.choice(spots))
        A.finish()
        for x in [.296,w-.328]:
            box(x,-.054,(e+z)*.5-.491,.539,.211,e-z+.314,lintel)
        box(w/2,-.052,z-3.061,w,.137,6.243,greywall)
        for x in (3.431,8.059,10.661):
            box(x,-.145,z-.657,.361,.08,.283,shade)
            for j in range(7):box(x+.048*(j-3),-.19,z-.652,.016,.029,.291,grilles)
        for Z,Y,H,D,M in [(z+3.186,-.074,.194,.291,lintel),(z+3.533,-.09,.081,.306,coping),
                         (z+7.573,-.073,.081,.331,washed),(e-1.058,-.052,.163,.357,honey),
                         (e-.972,-.135,.141,.53,faded)]:
            box(w*.5,Y,Z,w+.023,D,H,M)
        parapet_cap(w/2,w,.096,e-.436,.411,.32,old)
        outlet(.121,-.189,z-2.111,e-1.141,-.067)
        water(w,e,6,1.271,z+3.644,z+7.679,r)
        back(w,d,z,e,r,28,6)
        roof(w,d,e,h,28,0,r)
        bridge(a,w,8.468,door,1.157,z,r)

def loop(x,y,z,a,b,r,M,n=19):
    pts=[(x+a*cos(t),y,z+b*sin(t)) for t in np.linspace(0,tau,n+1)]
    for p,q in zip(pts,pts[1:]):beam(p,q,r,M,5)
def plaque(x,z):
    # Small carved relief after the projection and masses of the real
    # cartouche, without inventing any lettering or family heraldry.
    box(x,-.103,z,1.121,.217,1.329,panelstone)
    box(x,-.204,z,.979,.086,1.183,sooty)
    box(x,-.253,z,.837,.033,1.081,panelstone)
    for side in (-1,1):
        for j in range(5):
            u=.284+.056*sin(j*1.465);h=-.321+j*.166
            with frame(x+side*u,-.267,z+h,0,side*(.42+j*.11),0):
                sphere(0,0,0,.097,.046,.164,honey,7,4)
        for dx in (.486,.537):
            box(x+side*dx,-.214,z,.039,.064,1.275,honey)
        box(x,-.213,z+side*.628,1.19,.126,.092,walling[0])
    loop(x,-.269,z,.216,.314,.041,honey)
    sphere(x,-.297,z,.19,.053,.258,walling[5],12,7)
    for d in (-.117,0.,.117):sphere(x+d,-.297,z+.427,.064,.041,.091,honey,8,5)
    # The scrolls sit on a broad recessed stone back, not in mid-air.
    top=z+.812
    for i in range(20):
        a=i*pi/20;b=(i+1)*pi/20
        face([(x,-.155,top),(x+.685*cos(a),-.155,top+.648*sin(a)),
              (x+.685*cos(b),-.155,top+.648*sin(b))],panelstone)
    for sign in (-1,1):
        p=(x,-.165,top+.323)
        for t in np.linspace(.0,1.,21):
            a=pi*(1.124-t*2.73);r=.214*(1.-.863*t)
            q=(x+sign*(.235+r*cos(a)),-.16,top+.224+r*.721*sin(a))
            beam(p,q,.028,honey,6);p=q
        with frame(x+sign*.091,-.176,top+.427,0,sign*.247):
            sphere(0,0,0,.075,.041,.171,walling[2],9,5)
    bar(x,-.124,top+.018,1.336,.207,.082,lintel)
    mould(x,-.072,z+.836,.677,.664,.138,.254,panelstone,18)
    box(x,-.143,z+1.473,.141,.265,.219,panelstone)

def lodge():
    a=217.133;w=8.557;d=14.026
    # The vented balcony wall sits proud of the two upper registers.
    # The all-brick side elevation is visible across the rear lane.
    r=Random(482116458)
    z=fz(218.585,-6.524)+.101;e=57.554
    dep=8.554
    setgroup(GC,'St Brandon’s House  /  west porch and sunken side entrance')
    with frame(*gg.xy(a,-dep),0,gg.theta):
        with frame(0,1.537,0):
            A=Ashlar(w,z-6.264,e,tall)
            for x in [1.969,3.492,5.014,6.533]:
                for b,t in [(z+5.043,z+6.926),(z+8.762,z+10.799)]:
                    georgian(A,x,1.08,b,t,4,r)
                    for k in range(14):
                        box(x+(k-6.5)*.0793,-.012,t+.159,.0751,.041,.291,r.choice(spots))
            A.finish()
            for t in (z+4.865,z+7.56,z+8.615):
                box(w/2,-.057,t,w+.133,.35,.15,coping)
            box(w/2,-.029,e-.076,w+.322,.312,.141,lead)
            for x in (.186,w-.188):
                box(x,-.063,(z+e)*.5,.368,.152,e-z,honey)
            outlet(.367,-.174,z+4.514,e-.14)
        front=-1.049
        with frame(0,front,0):
            A=Ashlar(w,z-3.287,z+4.381,old)
            for x in [1.436,7.163]:
                bot=z-.069 if x<2 else z+1.146
                A.open(x,1.591,bot,z+2.793,glassdoor,.266,.806,trim=rubbed)
                for k in range(24):
                    a0=k*pi/24+.003;a1=(k+1)*pi/24-.003
                    face([(x+rad*cos(u),-.025,z+2.793+rad*sin(u)) for rad,u in
                         [(.812,a0),(1.087,a0),(1.087,a1),(.812,a1)]],r.choice(spots))
                harp(x,.104,z+2.793,1.584,.79,creamy)
                if x<2:
                    panel(x,.147,z,1.536,2.743,BLUE,True)
                    box(x-.449,.051,z+1.101,.349,.051,.141,brass)
                    box(x+.041,.036,z+.147,1.463,.058,.212,BLUE)
                    box(x,-.084,z-.063,1.68,.646,.138,cut[3])
                    for h in (z+2.731,z+3.193):
                        beam((2.567,-.057,h),(2.567,-.389,h+.009),.022,tar,7)
                    cyl(2.567,-.354,z+2.946,.141,.343,lantern,6,.177)
                    cyl(2.567,-.354,z+3.163,.217,.144,tar,6,.038)
                    cyl(2.567,-.354,z+2.733,.169,.081,tar,6)
                    cyl(2.567,-.354,z+3.261,.039,.157,tar,7)
                else:
                    sash(x,1.509,z+1.185,z+2.737,.145,r,creamy,4,3)
                    box(x,.037,z+1.929,.112,.108,1.561,creamy)
                    box(x,-.093,z+1.151,1.793,.34,.104,washed)
            A.finish()
            for j,x in enumerate([.17,2.558,6.076,w-.158]):
                for i in range(14):
                    box(x,-.083,z-.528+i*.34,.338,.208,.331,r.choice(walling))
                for h,M in [(.992,washed),(2.831,lintel),(4.143,washed)]:
                    box(x,-.128,z+h,.441,.316,.088,M)
                box(x,-.067,z+4.49,.389,.326,.311,walling[2])
            for H,W,X in [(z+1.104,w-2.36,2.36),(z+2.782,3.314,2.642)]:
                box(X+W*.5,-.058,H,W,.171,.079,lintel)
            for H,Y,D,X,M in [(3.917,-.051,.369,.161,washed),(4.066,-.114,.42,.119,faded),
                            (4.166,-.181,.492,.096,coping),(4.538,-.028,.327,.073,panelstone)]:
                box(w*.5,Y,z+H,w+.16,D,X,M)
            plaque(4.276,z+1.996)
            bar(w/2,-.071,z-.163,w,.229,.438,greywall)
            X=2.035;Y=.028;Z=z+4.591
            for q in range(4):
                u=X+q*1.138
                for s in (-1,1):
                    beam((u,Y,Z+(.686 if s>0 else 0)),(u+1.138,Y,Z+(.686 if s<0 else 0)),.017,grilles,6)
                loop(u+.569,Y,Z+.343,.123,.123,.022,grilles)
            for i in range(5):box(X+i*1.138,Y,Z+.332,.038,.046,.746,grilles)
            for up in (0.,.696):box(X+2.276,Y,Z+up,4.611,.066,.063,grilles)
            for s in (-1,1):
                xx=X+(4.552 if s>0 else 0)
                loop(xx+s*.187,Y,Z+.161,.133,.132,.021,grilles)
                beam((xx,Y,Z+.583),(xx+s*.381,Y,Z),.019,grilles,6)
            box(w/2,.993,z+4.31,w+.016,2.435,.122,lead)
        for side in (-1,1):
            with frame(w if side>0 else 0,front if side>0 else d,0,side*pi/2):
                A=Ashlar(d-front,z-6.831,e,old)
                if side>0:
                    for x in (4.164,6.925,9.687,12.446):
                        for b,t in [(z-.416,z+1.622),(z+4.167,z+6.301),(z+8.383,z+10.137)]:
                            georgian(A,x,1.364,b,t,4,r,arch=.618 if b<z+1. else .0)
                    A.gaps.append((0,2.586,z+4.378,e))
                    box((d+1.537)/2-front,-.057,e-.042,d-1.537,.381,.137,coping)
                    outlet(2.794,-.14,z-2.689,e-.217)
                else:A.gaps.append((d-1.537,d-front,z+4.378,e))
                A.finish()
        with frame(w,d,0,pi):
            A=Ashlar(w,z-6.831,e,tall)
            for x in (1.763,4.322,6.813):
                for H in (-2.241,1.416,5.13,8.761):georgian(A,x,1.389,z+H,z+H+1.764,4,r)
            A.finish()
        with frame(w/2,(d+1.536)/2,0,pi*.5):
            hips(0,0,57.51,d-1.294,w+.196,59.258,1.619,roofing[3])
        for x in (.461,w-.487):
            chimney(x,3.762,57.181,1.42,.672,2.697,tall,3,pi/2)
        box(w+1.231,front+.171,z-.584,2.466,.326,6.718,old)
        box(w+1.226,front+.091,z+2.776,2.482,.378,.11,coping)
        box(w+2.471,front+.12,z-.219,.336,.486,6.107,panelstone)
        box(w+2.472,front+.123,z+2.81,.433,.569,.092,coping)

def build():
    infill()
    lodge()
