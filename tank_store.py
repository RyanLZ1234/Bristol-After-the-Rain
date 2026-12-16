"""University workshops on the western bend of Tankard's Close.
Keep two roof levels, and the eight staggered openings on a nearly
circular plan. Horizontal positions interpreted from the Oct 2024
orthogonal view and the measured chain of six short OSM chords.
"""
from tank_west import *
from tank_landing import rect,step,gooseneck,lightstone,tar,capstone,steel
from math import ceil
from bisect import bisect_right
chalk=colours('Bend / cement stucco','C9BDAD C7BDAC C9BFAB CAC0AD CDC1AF C6BBA9 C8BCAA','render')
chalkdust=colours('Bend / washed sills','AEA08C B0A895 A69D8C 988F7B 9D9586 A09687','stone.soiled')
cess=colours('Bend / damp sandstone','684431 644131 59382B 633C30 654839 5A3E30','stone.pennant')
blocks=colours('Bend / coarse red beds','835342 765141 814B39 815446 875542 8F5D45 84563F 794632 80513D 805040 925E4E','stone.rubble')
ash=colours('Bend / limescale','947360 A57966 856454 B38873 947466 8A6859','stone.soiled')
grey=m('Bend / old steel doors','878886','paint')
cap_metal=m('Bend / zinc strips','606363','metal')
returns=m('Bend / jambs','978671','render')
shade=m('Bend / sheltered lights','30332F','window')
flue=m('Bend / weathered zinc','868883','metal')
keys=m('Bend / beeswax paint','815E39','paint')
cream=m('Bend / old cream lamp','D3BC91','paint')
fade=m('Bend / salt frosting','A4876F','brick.ada')
LOW=75.469
HIGH=80.313
HEAD=76.475
PARAPET=80.569
LEDGE=72.538
# Positions in metres refer to the arc length, not to the tangent
# plane at its centre. Window centres and jambs inherit the turn.
arc_s=np.r_[0.,np.cumsum([dist(p,q) for p,q in zip(SCREEN,SCREEN[1:])])]
arc_xy=np.array(SCREEN)
arc_m=np.gradient(arc_xy,arc_s,axis=0,edge_order=2)
LENGTH=arc_s[-1]
LIGHTS=((.055,.028,1),(.136,.05,0),(.209,.09,2),(.4,.101,1),
        (.606,.107,0),(.715,.092,2),(.80,.056,0),(.93,.037,1))
def arc(x):
    i=max(0,min(len(arc_s)-2,bisect_right(arc_s,x)-1))
    w=arc_s[i+1]-arc_s[i]
    t=(x-arc_s[i])/w
    return tuple(arc_xy[i]+(arc_xy[i+1]-arc_xy[i])*t*t*(3-2*t)+w*t*(1-t)*((1-t)*arc_m[i]-t*arc_m[i+1]))

def pieces():
    # C1 interpolation between the GIS vertices with one true straight
    # reveal per opening. The roof follows the same set of corners.
    last=0.
    for c,width,k in (*LIGHTS,(1.,0.,0)):
        u=(c-width*.5)*LENGTH;v=(c+width*.5)*LENGTH
        pitch=np.linspace(last,u,max(2,1+int(ceil((u-last)/.31))))
        for a,b in zip(pitch,pitch[1:]):yield Edge(arc(a),arc(b)),None
        if width:yield Edge(arc(u),arc(v)),k
        last=v
def cap_bend(w,roof=LOW,top=HEAD):
    # Outer leaf has already been raised to the top. Return into
    # the roof behind a shallow termination bar and a folded drip.
    e=top-roof
    box(w*.5,.153,top-e*.5,w+.019,.268,e,returns if top<77. else warmred[3])
    box(w*.5,.106,top+.019,w+.081,.364,.045,cap_metal)
    bar(w*.5,-.065,top-.007,w+.059,.035,.046,lead)
    box(w*.5,.294,roof+.096,w+.083,.079,.196,flue)
def plinth_side(w,z,r):
    skin(0,w,z,LEDGE,cess[2])
    for k in range(5):
        a=LEDGE-(k+1)*.207
        x=0.
        while w-x>.016:
            X=min(w,x+r.uniform(.396,.714))
            if X>w-.155:X=w
            t=r.uniform(.067,.116)
            col=r.choice(blocks if k<4 else cess)
            bar((x+X)*.5,-.024,a+.106,X-x-.018,t,.193,col)
            if r.random()<.35:runnels(r,x+.052,-.086,a+.198,.084,.112,cess,4)
            x=X
    box(w/2,-.01,LEDGE,w+.026,.189,.036,cess[2])
def lower_curve(r):
    # Randomise the running joints independently of each aperture.
    # Cutting all five plinth courses at every bend reads as tile.
    for k in range(5):
        s=0.;base=LEDGE-.208*(k+1)
        while s<LENGTH-.02:
            t=min(LENGTH,s+(r.uniform(.415,.611) if s or k%2==0 else .215))
            if LENGTH-t<.117:t=LENGTH
            edge=Edge(arc(s),arc(t));w=edge.w
            with frame(*edge.place()):
                out=r.uniform(.089,.107);h=r.uniform(.193,.198)
                classmat=r.choice(blocks if k<4 else cess)
                box(w*.5,-out+.101,base+.105,w-.008,.202,h,classmat)
                if k==0:
                    box(w*.5,-.011,LEDGE-.006,w-.011,.212,.025,cess[0])
                if r.random()<.59:
                    runnels(r,.052,-out-.001,base+.195,.093,r.uniform(.076,.223),cess,4)
                if r.random()<.27:
                    x=r.uniform(.031,w-.032)
                    face([(x,-out-.002,base+.204),(x+.013,-out-.002,base+.186),(x+.028,-out-.002,base+.166),(x+.067,-out-.002,base+.199)],cess[4])
            s=t
def crescent_wall(r):
    chain=[]
    for edge,k in pieces():
        chain.append(edge.point(0,0))
        w=edge.w
        with frame(*edge.place()):
            c=w*.5
            cap_bend(w)
            skin(0,w,70.486,LEDGE,cess[2],.039)
            if k is not None:
                # Middle level narrow lights, low level recessed windows,
                # upper pair of staggered louvres.
                z=LEDGE+.752*k+.017;h=.738
                skin(0,w,LEDGE,z,chalk[1]);skin(0,w,z+h,HEAD,chalk[1])
                recess(c,w,z,z+h,.346,returns,void)
                if k==2:
                    bar(c,.296,z+h/2,w-.036,.08,h-.044,iron)
                    for j in range(9):
                        with frame(c,.241,z+.054+.079*j,0.,0.,.353):
                            box(0,0,0,w-.058,.114,.021,tarnished)
                    for a in (.021,w-.024):bar(a,.261,z+h/2,.034,.177,h,cap_metal)
                else:
                    bar(c,.298,z+h/2,w-.018,.042,h-.008,shade)
                    for a in (.023,w-.024):bar(a,.262,z+h/2,.042,.152,h,cap_metal)
                    for t in (z+.029,z+h-.022):bar(c,.254,t,w,.172,.053,lead)
                    if w>.91:bar(c,.262,z+h*.5,.033,.099,h,zincdark)
                bar(c,.131,z-.016,w+.021,.331,.041,cap_metal)
                runnels(r,w-.034,-.003,z-.029,.115,min(.792,z-LEDGE),chalkdust,8)
                runnels(r,.004,-.004,z-.031,.176,min(.483,z-LEDGE),chalkdust,6)
                if k==1:
                    for a in np.arange(.091,w,.116):
                        runnels(r,a,-.003,z-.026,.16,r.uniform(.12,.433),chalkdust,4)
            else:
                skin(0,w,LEDGE,HEAD,chalk[1])
            if r.random()<.68:runnels(r,w-.049,-.003,HEAD-.024,.156,r.uniform(.154,.648),chalkdust,7)
            if r.random()<.46:runnels(r,c,-.001,LEDGE+.177,.173,.183,chalkdust,6)
    lower_curve(r)
    return chain
def workshop_gate(w,z,r):
    l=.081;u=w-.072;c=(l+u)*.5
    h=2.583;d=71.782
    skin(0,l,z,HEAD,chalk[2]);skin(u,w,z,HEAD,chalk[2])
    skin(l,u,z,d,cess[2]);skin(l,u,d+h,HEAD,chalk[2])
    recess(c,u-l,d,d+h,.32,returns,void)
    n=4;p=(u-l)/n
    for j in range(n):
        x=l+(j+.5)*p
        bar(x,.223,d+h*.5,p-.008,.093,h-.038,grey)
        bar(x,.161,d+1.521,p-.103,.044,.338,lead)
        bar(x,.134,d+1.521,p-.158,.026,.271,pane[3])
        bar(x,.137,d+.12,p-.029,.063,.239,cap_metal)
        for k in range(1,13):
            zz=k*.192
            if 1.274<zz<1.754:continue
            bar(x,.174,d+zz,p-.034,.026,.011,tarnished)
    for t in [l,u]:
        bar(t,.061,d+h/2,.103,.283,h+.083,cap_metal)
    bar(c,.09,d+h,w,.294,.195,lead)
    bar(c,-.011,d+.005,w,.378,.048,iron)
    bar(c,-.032,75.112,1.486,.17,.098,whitepipe)
    bar(c,-.104,75.074,1.347,.089,.066,bulb)
    runnels(r,.103,-.003,HEAD,.217,1.124,chalkdust,7)
def lamp(x,y,z):
    beam((x,y+.06,z),(x,y-.098,z),.143,cast,18)
    beam((x,y-.094,z),(x,y-.137,z),.116,cream,18)
    beam((x,y-.135,z),(x,y-.153,z),.085,bulb,18)
def side_door(w,z,r):
    c=w*.59;l=c-.702;u=c+.702;h=2.368;start=71.793
    with frame(0,0,0):plinth_side(l,z,r)
    with frame(u,0,0):plinth_side(w-u,z,r)
    skin(0,l,LEDGE,HEAD,chalk[1]);skin(u,w,LEDGE,HEAD,chalk[1])
    skin(l,u,z,start,cess[1]);skin(l,u,start+h,HEAD,chalk[2])
    recess(c,u-l,start,start+h,.3,returns,void)
    for side in (-1,1):
        x=c+.337*side
        bar(x,.229,start+h/2,.656,.1,h-.058,grey)
        bar(x,.166,start+.124,.649,.048,.204,cap_metal)
        for j in range(5):
            for k in range(3):
                bar(x+(k-1)*.168,.152,start+1.386+.174*j,.156,.071,.161,r.choice(cool))
        bar(c+.083*side,.083,start+1.076,.045,.143,.287,chrome)
    for t in (l,u):box(t,.036,start+h/2,.086,.271,h+.063,lead)
    box(c,-.041,start+h,1.515,.259,.102,cap_metal)
    box(c,-.089,start-.011,1.589,.474,.099,washed[1])
    lamp(c,-.073,74.662)
    for a in (l,u):runnels(r,a-.038,-.001,HEAD,.271,1.667,chalkdust,8)
    campus_plate(.57,73.339,.472)
def chimneyhead(r):
    # A small stack visible above the low return. The DSM resolves the
    # larger vent housing at -6,-7 but not the narrow blades separately.
    with frame(*FIRE.place()):
        with frame(-6.28,6.935,LOW):
            box(0,0,.39,2.58,1.944,.906,cap_metal)
            for i in range(10):box(0,-.982,.103+.069*i,2.353,.147,.032,flue)
            box(0,0,.878,2.681,2.037,.103,flue)
        with frame(-3.61,4.215,LOW):
            box(0,0,1.196,1.429,1.388,2.392,chalk[0])
            for side in (0,1,2,3):
                with frame(0,0,0,side*pi*.5):
                    runnels(r,-.691,-.716,2.354,.18,1.954,chalkdust,7)
                    runnels(r,.494,-.716,2.354,.253,1.783,chalkdust,7)
            for z in [2.315,2.583,2.813,3.031,3.253]:
                box(0,0,z,1.573,1.535,.121,flue)
                if z<3.25:box(0,0,z+.128,1.232,1.174,.265,lead)
            box(0,0,3.361,1.628,1.621,.094,washed[2])

FIRE_FOOT=10.332
FIRE_RUN=.2874
FIRE_RISE=.161
FIRE_N=23
FIRE_HEAD=CROWN+FIRE_N*FIRE_RISE
FIRE_TOP=FIRE_FOOT-FIRE_N*FIRE_RUN
def fire_face(w,z,r):
    # The old brick emergency stair has its own cheek. Lower lights
    # bracket both ends at pedestrian height and align with the paired
    # cut slots surviving on the northern wing.
    l=1.622;u=3.194
    base=72.732
    ht=1.036
    bays=[]
    for d in (.226,w-2.913):
        bays.extend([(d,d+.134,0),(d+.33,d+.447,0),(d+.616,d+1.504,1),
                     (d+1.703,d+2.585,1)])
    low_strip(w,z,r,bays,base,ht)
    skin(0,w,L1,FIRE_HEAD,warmred[3])
    skin(0,l,FIRE_HEAD,FIRE_HEAD+2.244,warmred[3])
    skin(u,w,FIRE_HEAD,FIRE_HEAD+2.244,warmred[2])
    recess((l+u)/2,u-l,FIRE_HEAD,FIRE_HEAD+2.244,.247,brindle[3],void)
    for j in (-1,1):
        x=(l+u)/2+(u-l)*.25*j
        bar(x,.173,FIRE_HEAD+1.116,(u-l)/2-.021,.105,2.215,keys)
        bar(x,.112,FIRE_HEAD+.147,.728,.047,.247,cap_metal)
        bar(x,.11,FIRE_HEAD+1.529,.281,.042,.435,lead)
        bar(x,.078,FIRE_HEAD+1.529,.204,.025,.367,cool[2])
        bar((l+u)/2+.079*j,.039,FIRE_HEAD+1.022,.044,.127,.269,cap_metal)
    for t in (l,u):bar(t,.027,FIRE_HEAD+1.121,.096,.217,2.295,cap_metal)
    bar((u+l)*.5,.008,FIRE_HEAD+2.244,u-l+.105,.306,.084,cap_metal)
    bar((u+l)*.5,-.019,FIRE_HEAD,u-l+.154,.394,.036,iron)
    skin(0,w,FIRE_HEAD+2.244,PARAPET,warmred[3])
    lamp((l+u)*.5,-.091,FIRE_HEAD+2.763)
    for x in np.arange(.061,w,.73):
        runnels(r,x,-.003,PARAPET,.377,r.uniform(.671,2.113),moss,7)
    for x in (4.273,8.51,11.919):
        bar(x,-.069,76.354,.223,.167,.196,lead)
        bar(x,-.164,76.349,.161,.054,.143,white)
        runnels(r,x,-.003,76.286,.132,.774,brindle,6)
    # The rear supports hold the landing clear of the paired slit vents.
    rect(.853,FIRE_TOP+.017,-.091,1.743,FIRE_HEAD,.31,lightstone[4],brindle[1])
    rect(.866,1.113,-.092,1.771,FIRE_HEAD+.978,4.867,cap_metal,warmred[4])
    with frame(FIRE_FOOT,-1.742,0,pi/2):
        for k in range(FIRE_N):
            h=CROWN+(k+1)*FIRE_RISE
            step(.016,1.749,-FIRE_RUN*(k+1),-FIRE_RUN*k,h,r,.408,True,True,lightstone)
        gooseneck(1.61,0.,-(FIRE_RUN*FIRE_N),CROWN,FIRE_HEAD,FIRE_N,cast,False)
    def front(x):
        return FIRE_HEAD+.978-max(0.,x-FIRE_TOP)*FIRE_RISE/FIRE_RUN
    sizes=[.862,FIRE_TOP,FIRE_FOOT+.081]
    for a,b in zip(sizes,sizes[1:]):
        rect(a,b,1.562,1.824,lambda x,d:front(x),5.037,brindle[1],warmred[2])
        n=max(2,round((b-a)/.468))
        for j in range(n):
            x=a+(b-a)*j/n;X=x+(b-a)/n
            rect(x+.003,X-.003,1.524,1.87,lambda u,d:front(u)+.064,.079,r.choice(capstone))
            if r.random()<.56:
                runnels(r,x+.017,-1.826,front(x)-.064,.113,r.uniform(.18,.736),brindle,7)
        # Stepped damp courses and traces of efflorescence just below the
        # string. Break the salt front at the horizontal bed joints.
        for x in np.arange(a+.03,b-.068,.094):
            span=front(x)-CROWN
            h=round((front(x)-1.496)/.075)*.075
            dx=r.uniform(.043,.143)
            if h>CROWN+.171 and r.random()<.574+.293*sin(x*4.88):
                bar(x,-1.826,h,dx,.017,r.uniform(.016,.053),r.choice(ash))
                runnels(r,x,-1.836,h,dx,min(h-CROWN,r.uniform(.081,.273) if r.random()<.744 else r.uniform(.458,.831)),ash,5)
            if r.random()<.63:
                runnels(r,x-.057,-1.825,CROWN+r.uniform(.072,.374),.15,.53,brindle,7)
        bar((a+b)*.5,-1.815,CROWN+.049,b-a,.04,.17,brindle[1])
    campus_plate(5.781,73.429,.494,-1.851)
    for x in (.144,12.919):
        cyl(x,-.149,75.849,.062,8.039,iron,12)
        for h in np.arange(72.146,80.46,1.41):
            cyl(x,-.149,h,.075,.047,flashing,12)
            box(x,-.093,h,.048,.156,.042,cast)
        runnels(r,x+.063,-.002,72.413,.121,.616,brindle,7)
def crescent(p,group,title,r):
    setgroup(group,title+' · west  /  stepped laboratory and curved store')
    q=p['parts'][0];walls=q['walls']
    curve=crescent_wall(r)
    axis=lambda k:tuple(walls[k][:2])
    base=[axis(k) for k in range(3,8)]+curve+[axis(k)for k in range(14,19)]
    upper=[axis(k) for k in (0,1,2,3,18,19)]
    for points,z in ((base,LOW),(upper,HIGH)):
        # The deck abuts the *inside* of the enclosing wall. A second
        # vertical face along the stucco would z-fight with the wall and
        # leave a broken dark line all along the curve at 75.469 AOD.
        face([(*v,z)for v in points],felt[1])
        face([(*v,z-.197)for v in points[::-1]],tar)
    for k,f in enumerate(walls):
        if 8<=k<=13:continue
        edge=Edge(f[:2],f[2:4])
        w=edge.w;z=min(f[4],71.284)
        with frame(*edge.place()):
            if 3<=k<=17:
                cap_bend(w)
                if k==7:side_door(w,z,r)
                elif k==17:workshop_gate(w,z,r)
                else:
                    skin(0,w,LEDGE,HEAD,chalk[1])
                    plinth_side(w,z,r)
                    for x in np.arange(.103,w,.553):
                        runnels(r,x,-.012,HEAD-.087,.282,r.uniform(.181,1.041),chalkdust)
                continue
            cap_bend(w,HIGH,PARAPET)
            if k==0:sign_side(w,z,PARAPET,r,True)
            elif k==19:fire_face(w,z,r)
            elif k==2:
                skin(0,w,z,77.468,warmred[1])
                skin(0,w,78.424,PARAPET,warmred[3])
                last=0
                for a,b in [(.622,2.694),(4.32,6.011),(8.699,12.132)]:
                    skin(last,a,77.468,78.424,warmred[6])
                    framed(a,b,77.468,.956,r,max(2,round((b-a)/.864)),alum,.189,cool[1],(),True)
                    last=b
                skin(last,w,77.468,78.424,warmred[3])
            else:skin(0,w,z,PARAPET,warmred[5])
    # Upper return rises through the lower flat roof, closing both the
    # courtyard side and the gap between the two measured roof levels.
    edge=Edge(axis(3),axis(18))
    with frame(*edge.place()):
        skin(0,edge.w,LOW-.314,PARAPET,warmred[4])
        cap_bend(edge.w,HIGH,PARAPET)
        box(edge.w*.5,-.048,LOW+.083,edge.w,.137,.233,cap_metal)
        for x in np.arange(.176,edge.w,.63):
            runnels(r,x,-.001,PARAPET,.347,r.uniform(.451,1.721),brindle,8)
    edge=Edge(tuple(walls[0][2:4]),axis(1))
    with frame(*edge.place()):
        skin(0,edge.w,HIGH-.234,PARAPET,warmred[3])
        cap_bend(edge.w,HIGH,PARAPET)
    chimneyhead(r)
