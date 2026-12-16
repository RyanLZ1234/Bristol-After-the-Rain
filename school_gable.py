"""Re-entrant gable, University Road. NHLE 1202652. Heights are AOD."""
from campus_masonry import *
import school_windows as sw
import school_area as ar

shell=colours('Geography / red Pennant','896355 7E5F55 865F55 86645C 7F6255 927265 876660 87615B 8D665F 987568 7F6761 876E5D 7F6D5C 8E795F 7C695D 8C725E','stone.split')
flint=colours('Geography / ashlar','C8AF8A CBB492 D2B98F C1A986 B49871 C5AA81 CEB99C D4BC92','stone.portland')
wash=colours('Geography / upper leads','617A71 526A65 5A6B6C 5E716D 5E6F60 637875 6F8275 645F57 566056','window')
jade=m('Geography / old pot-metal','52685F','paint')
umber=m('Geography / tinted medallion','897959','paint')
ribs=m('Geography / lead came','3C4041','metal')
shade=m('Geography / weathered bands','787063','stone.soiled')
course_dark=m('Geography / exposed plinth','6D554B','stone.rubble')
def dyed(r,a,b,y,z,Z,h=.201):
    # Course-scale variations in Pennant colour, with occasional long blocks.
    if Z-z<.046 or b-a<.045:return
    skin(a,b,z,Z,course_dark,y+.008)
    n=max(1,round((Z-z)/h))
    ts=np.cumsum([r.uniform(.72,1.34)for _ in range(n)])
    levels=np.r_[z,z+(Z-z)*ts/ts[-1]]
    for lo,hi in zip(levels,levels[1:]):
        x=a
        t=r.randrange(10)
        while b-x>.023:
            w=r.uniform(.18,.642) if r.random()<.87 else r.uniform(.453,.83)
            if w+.184>b-x:w=b-x
            m0=r.choice(shell[t:t+6]) if r.random()<.702 else r.choice(shell)
            split(x+.004,x+w-.004,y,lo+.004,hi-.004,r.uniform(.007,.032),m0,r)
            x+=w
def dressed(x,y,z,Z,side,r,w=.237):
    h=Z-z
    n=max(2,round(h/.323))
    for i in range(n):
        b=z+h*i/n
        t=w*(1.25 if i%2 else .766)
        split(min(x,x+t*side),max(x,x+t*side),y,b+.002,b+h/n-.002,r.uniform(.01,.023),r.choice(flint),r)
def tide(x,y,z,w,r):
    # Slightly projecting double drip course, in individual lengths.
    n=max(1,round(w/.942))
    for j in range(n):
        t=x+((j+.5)/n-.5)*w
        a=w/n-.0047
        bar(t,y,z,a,.373,.129,r.choice(flint))
        bar(t,y-.022,z+.047,a,.403,.049,r.choice([shade,sill,sill,brown]))
        bar(t,y+.009,z-.099,a,.307,.058,shade)
        bar(t,y+.012,z-.146,a,.278,.032,brown)
def arc_rose(x,y,z,w,h,mat0):
    v=[(x+w*cos(t)*(1.+.16*cos(4*t)),y,z+h*sin(t)*(1.+.16*cos(4*t))) for t in np.linspace(0,tau,41)]
    for a,b in zip(v,v[1:]):beam(a,b,.025,mat0,6)
def painted(x,y,z,Z,w,r):
    # Two small leaded panels per lancet, with iron saddles and an
    # alternating blue/green diamond border seen under the tracery.
    for t in (-.436,.436):
        bar(x+t*w,y,(z+Z)/2,w*.078,.018,Z-z,jade)
        for k in np.arange(z+.131,Z-.089,.184):
            diamond(x+t*w,y-.012,k,.028,.065,umber)
    for j in (-1,1):
        C=(z+Z)/2+(Z-z)*j*.25
        bar(x,y-.013,C,.85*w,.019,(Z-z)*.476,r.choice(wash))
        v=C-.198*(Z-z)
        u=C+.198*(Z-z)
        bar(x,y-.025,v,.797*w,.016,.017,ribs)
        bar(x,y-.025,u,.797*w,.016,.017,ribs)
        for a in np.arange(-.317,.399,.159):
            bar(x+a*w,y-.025,C,.007,.011,u-v,ribs)
        for a in np.arange(v+.12,u-.016,.122):
            bar(x,y-.026,a,.741*w,.011,.007,ribs)
        arc_rose(x,y-.037,C,.198*w,.217*w,jade)
        diamond(x,y-.051,C,.181*w,.216*w,umber if r.random()<.82 else jade)
        sphere(x,y-.041,C,.076,.013,.071,r.choice([jade,umber,ribs]),10,6)
def diamond(x,y,z,w,h,m0):
    v=[(x+w,y,z),(x,y,z+h),(x-w,y,z),(x,y,z-h)]
    for a,b in zip(v,v[1:]+v[:1]):beam(a,b,.0072,m0,4)

def light_bank(x,y,b,r):
    # Shallow segmental hood, pointed lights and interlocking cusps.
    # Fill the spandrel only to the arch, leaving room for rubble courses.
    with frame(x,y,b):
        R=1.325
        h=2.724
        a=.881
        bar(0,.034,h*.5,2.91,.22,h+.09,r.choice(flint))
        arch_fill(0,-.062,h,R+.136,a+.137,brown,36,.132)
        bar(0,-.093,h*.5,2*R,.036,h+.036,void)
        arch_fill(0,-.118,h,R,a,void,36,.132)
        for k in range(3):
            mould(0,-.121-k*.026,h,R+k*.073,a+k*.071,.079,.25-k*.022,r.choice(flint),36,.132)
        for i in (-1,0,1):
            X=i*.872
            apex=h+(.488 if not i else .245)
            spring=apex-.422
            skin(X-.399,X+.399,0,spring+.004,r.choice(wash),-.139)
            arch_fill(X,-.144,spring,.399,.422,r.choice(wash),20,.42)
            painted(X,-.162,.069,2.248,.764,r)
            bar(X,-.23,1.235,.874,.199,.083,brown)
            bar(X,-.21,2.276,.863,.152,.062,shade)
            for j in range(2):
                mould(X,-.216-.041*j,spring,.369+.047*j,.389+.059*j,.057,.198,r.choice(flint),18,.35)
            for t in (-1,1):
                mould(X+t*.243,-.273,spring-.003,.118,.183,.033,.092,light,12,.048)
                beam((X+t*.124,-.264,spring),(X+t*.155,-.263,spring+.213),.022,brown,6)
            mould(X,-.261,spring+.164,.153,.15,.046,.128,light,12,.266)
        for s in (-1,1):
            for X,d,t in ((.436,2.738,.133),(1.312,2.699,.163),(1.441,2.753,.163)):
                bar(s*X,-.164,d*.5,t,.276,d+.039,r.choice(flint))
                cyl(s*X,-.316,d*.5,.039,d,brown,8)
            for t in np.arange(.29,2.63,.369):
                bar(s*1.431,-.317,t,.146,.014,.005,shade)
            arc_rose(s*.469,-.229,3.077,.181,.245,light)
            arc_rose(s*.922,-.231,3.043,.112,.155,brown)
            beam((s*.446,-.218,2.63),(s*.55,-.223,2.859),.052,light,6)
            beam((s*.704,-.218,2.954),(s*.848,-.223,3.119),.051,light,6)
        arc_rose(0,-.21,3.389,.152,.157,light)
        course(0,-.169,-.029,3.102,.48,.119,shade)

def turret(x,y,r):
    with frame(x,y,0,pi/8):
        # Stepped octagon thinning as it rises. Finials sit on a flared
        # cap with hooked crockets, not a conical spire over a castle slit.
        for i,(b,t,radius) in enumerate([(55.521,58.667,.721),(58.668,63.649,.636),(63.648,68.91,.584),(68.91,71.12,.531)]):
            cyl(0,0,(b+t)*.5,radius,t-b,course_dark,8)
            for k in range(8):
                a=(k+.5)*pi/4
                d=radius*cos(pi/8);w=2*radius*sin(pi/8)
                with frame(d*cos(a),d*sin(a),0,a+pi/2):
                    if i<3:
                        dyed(r,-w*.5,w*.5,-.011,b,t,.183)
                        for side in (-1,1):dressed(side*(w*.5+.007),-.044,b,t,-side,r,.112)
                    else:
                        bar(0,-.018,(b+t)*.5,w,.071,t-b,r.choice(flint))
                        bar(0,-.066,b+.901,w*.442,.034,1.162,shade)
                        mould(0,-.084,b+1.463,w*.221,.23,.046,.077,light,8,.362)
                        bar(0,-.086,b+.901,w*.217,.026,1.099,brown)
            for off,h,p,m0 in ((-.193,.086,.066,shade),(-.106,.098,.125,brown),(-.025,.059,.136,sill),(.046,.082,.081,r.choice(flint))):
                cyl(0,0,t+off,radius+p,h,m0,8)
        for z in (59.081,64.221,68.471,69.268,70.762):
            r0=.688 if z<63 else .621 if z<68.7 else .568
            cyl(0,0,z,r0,.064,brown,8)
            cyl(0,0,z+.06,r0+.03,.052,sill,8)
        path=[(71.156,.647),(71.238,.647),(71.301,.551),(71.478,.421),(71.572,.389),
              (71.64,.372),(71.699,.286),(71.748,.193),(71.887,.155)]
        for (b,p),(t,q) in zip(path,path[1:]):cyl(0,0,(b+t)*.5,p,t-b,r.choice(flint),16,q)
        for i in range(8):
            a=pi*i/4
            with frame(.527*cos(a),.527*sin(a),71.236,a-pi/2):
                beam((0,0,-.011),(0,.047,.29),.082,shade,7,.066)
                beam((0,.046,.288),(0,.119,.34),.064,brown,7,.102)
                for s in (-1,1):
                    sphere(.061*s,.132,.337,.089,.058,.105,r.choice(flint),7,5)
                    beam((0,.04,.144),(.091*s,.133,.218),.034,brown,6,.06)
        finial(0,0,71.836,.609)
        for j in range(4):
            a=j*pi/2
            with frame(.193*cos(a),.193*sin(a),71.678,a):
                sphere(0,0,0,.071,.059,.08,shade,6,5)

def flue(r):
    x=4.944
    # The stack is flush at the area, corbelled at first floor.
    with frame(x,0,0):
        box(0,-.398,61.091,1.894,.734,5.743,jointer)
        dyed(r,-.946,.946,-.772,58.269,63.815)
        for side in (-1,1):dressed(.959*side,-.821,58.392,63.822,-side,r,.16)
        # Small vent and iron bars between the two ground floor windows.
        bar(0,-.838,61.912,.458,.037,.438,shade)
        bar(0,-.871,61.911,.411,.049,.391,void)
        for i in range(7):bar((i-3)*.053,-.913,61.911,.009,.022,.392,coal0)
        for h in (61.768,62.026):bar(0,-.918,h,.429,.024,.013,coal0)
        for i,(h,t,d,b) in enumerate([(58.649,.113,.227,-.774),(59.072,.098,.284,-.799),(63.632,.191,.441,-.839),(64.113,.112,.453,-.901)]):
            course(0,b,h,2.011,d,t,r.choice(flint))
        bar(0,-.613,68.724,1.594,.933,9.858,course_dark)
        dyed(r,-.786,.786,-1.081,63.859,73.514,.184)
        for side in (-1,1):
            dressed(side*.796,-1.13,64.24,73.411,-side,r,.217)
            with frame(side*.797,-.498,0,side*pi/2):dyed(r,-.565,.564,-.019,64.12,73.339,.198)
        for t in (68.873,69.531,72.961,73.36):tide(0,-.739,t,1.773,r)
        for h,r0 in [(73.506,.83),(73.64,.92),(73.79,.968)]:
            box(0,-.641,h,2*r0,1.109,.167,r.choice(flint))
        for j in (-1,0,1):
            u=j*.544
            for k in range(7):
                cyl(u,-.641,74.051+.328*k,.269,.325,r.choice(flint),8)
            for t,rr,m0 in [(73.999,.309,brown),(74.055,.301,sill),(74.264,.283,shade),
                            (75.753,.294,sill),(75.836,.302,r.choice(flint)),(76.131,.318,brown),(76.219,.321,sill)]:
                cyl(u,-.641,t,rr,.088,m0,8)
            cyl(u,-.641,76.267,.226,.018,void,8)
coal0=ar.coal

def build(r):
    with frame(-17.811,-5.004,0,-pi/2):
        w=9.888
        # General OSM faces run behind the quoin projections. Close
        # both end faces and the jamb edges right down to the area.
        box(w*.5,-.16,62.393,w-.193,.822,13.99,jointer)
        skin(.093,w-.101,55.421,69.422,jointer,-.551)
        ar.basement(r)
        for b,t in ((58.46,59.331),(62.788,64.392),(67.114,69.583)):
            dyed(r,.103,w-.129,-.581,b,t)
        for u,v in ((.208,1.257),(3.817,6.085),(8.63,9.79)):
            dyed(r,u,v,-.587,59.081,68.982)
        for x in (2.481,w-2.481):
            sw.window(x,-.679,2.706,59.422,62.886,3,r,2,.666)
            light_bank(x,-.666,64.503,r)
            for side in (-1,1):
                dressed(x+side*1.456,-.742,59.208,63.207,side,r,.145)
                dressed(x+side*1.436,-.752,64.376,67.168,side,r,.141)
            # Segmental relieve under the sill of the leaded upper row.
            for k in range(-6,7):
                with frame(x+k*.222,-.628,63.226-.092*(k/6)**2,0,k*.068):
                    bar(0,0,0,.211,.121,.311,r.choice(shell[:9]))
        for h in (58.645,59.124,63.612,64.18,68.642,69.178):
            tide(w*.5,-.713,h,w+.083,r)
        # Copings, fill between the rake and the old generic roof plane.
        p=(0,-.576,69.294);q=(w,-.576,69.294);apex=(w*.5,-.576,74.097)
        face([p,q,apex],course_dark)
        for k in range(23):
            z=69.322+k*.2
            offset=(z-69.294+.223)/4.803*w*.5
            dyed(r,offset,w-offset,-.611,z,z+.201,.21)
        for side in (-1,1):
            a=0 if side<0 else w
            turret(a,-.218 if side<0 else -.436,r)
            if side<0:
                # Short stepped valley where the skew roof dies into the
                # back of the octagon and the upstairs canted window.
                box(-.144,.18,68.15,1.339,.56,.662,course_dark)
                box(-.144,.18,68.487,1.376,.581,.035,lead)
                bar(-.144,-.103,68.539,1.376,.042,.111,lead)
                bar(.518,.166,68.55,.042,.559,.135,lead)
            with frame(w*(.5+side*.25),-.643,71.686,0,side*atan2(4.803,.5*w)):
                box(0,0,.057,hypot(w*.5,4.803)+.183,.41,.181,light)
                box(0,-.028,.183,hypot(w*.5,4.803)+.233,.488,.077,sill)
            for u in np.linspace(.11,.394,5):
                x=w*.5+side*(.505-u)*w
                with frame(x,-.733,69.449+u*9.61):
                    beam((0,0,0),(.128*side,0,.29),.073,brown,7,.041)
                    for j in (-1.,1.):sphere(.103*side,j*.048,.277,.122,.095,.095,r.choice(flint),8,6)
        flue(r)
