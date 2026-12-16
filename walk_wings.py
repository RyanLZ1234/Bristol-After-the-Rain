"""Short laboratory ranges turning off University Walk. The repeated
component is the steel opening. Band heights, loading leaves and solid
end panels refer to each OSM wall in its own local frame.
"""
from walk_queens import *
from walk_axis import WEST_DOOR,EAST_DOOR,RIGHT_FRONT,LEFT_FRONT
from north_street import floor_z
sunbuff=colours('Engineering / pale stone band','C5B898 C5B59D CEBFA4 C3B396 C7B8A0 D1C2AB CBBB9F','stone.walk')
facing=colours('Engineering / coloured brick','9E795B 9C765B 977157 99745A 9B7458 9C795D','brick.walk')
peach=colours('Engineering / buff brick','A3835F A98B69 A58465 9F805F A48665','brick.walk')
edge=m('Engineering / well return','6C5D47','stone.coping')
grey=m('Engineering / stainless surround','ADB0AF','metal')
steel=m('Engineering / pressed window','8E949A','metal')
hood=m('Engineering / hood return','51575F','iron')
motor=m('Engineering / red gates','792535','paint')
darkred=m('Engineering / cheeks','54212D','paint')
perspex=m('Engineering / amber wirelight','907955','window')
faded=colours('Engineering / garage lintel','A29377 958973 A79982 A5957D 928269','stone.walk')

def side_door(w,z,e,r,east):
    # The narrow end of each court is a glazed link. The bearings of
    # the links and the legs of the main block are not collinear.
    floor=EAST_DOOR if east else WEST_DOOR
    skin(0,w,z,floor-.043,common[0])
    pitch=w/4
    centre=1.926 if east else 1.999
    a=centre-.873;b=centre+.873
    for u,v in ((0.,a),(b,w)):
        framed(u,v,floor,2.376,r,max(1,round(v-u)),grey,.169,None,(.291,.85),False,lead,grey,weight=.071)
    framed(a,b,floor,2.376,r,2,grey,.288,None,(.772,),False,steel,grey,door=True,weight=.081)
    box(centre,.135,floor-.017,b-a,.382,.047,stainless)
    bar(a-.093,.062,floor+1.16,.104,.146,.161,iron)
    for u in (0.,w):bar(u,-.061,76.132,.127,.152,11.743,steel)
    framed(.028,w-.029,floor+2.376,e-floor-2.433,r,4,grey,.171,None,
           (.166,.329,.448,.571,.709,.891),False,silver,silver,weight=.079)
    for j in range(4):
        for v in (74.308,78.715):
            if j in ((0,3) if east else (1,3)):
                bar((j+.5)*pitch,.101,v,pitch-.061,.061,.82,peach[j])
    for v in [floor+2.35,74.771,79.181,e-.083]:bar(w/2,.01,v,w+.061,.133,.144,grey)
    bar(w/2,-.061,e-.464,w,.135,.779,lead)
    for j in range(10):bar(w/2,-.147,e-.828+j*.082,w,.076,.044,steel)
    bar(centre,.026,floor+2.211,1.599,.065,.146,zincdark)
    label("Queen’s Building",centre,-.027,floor+2.206,.093,paper,0,1.73,'Sans')

def broad(a,b,z,h,r,fold=False,vent=False):
    if fold:
        framed(a,b,z,h,r,6,grey,.142,None,(.178,.533,.873),False,silver,lead,weight=.109)
        for j in range(5):bar(a+(j+1)*(b-a)/6,.033,z+h/2,.143,.078,h,steel)
    elif vent:
        mid=(a+b)/2
        recess(mid,b-a,z,z+h,.164,stainless,void)
        for zz in np.arange(z+.017,z+h,.073):
            bar(mid,.096,zz,b-a,.112,.039,pewter)
        for x in [a,b]:bar(x,.036,z+h*.5,.097,.147,h,grey)
        for u in (z,z+h):bar(mid,.016,u,b-a+.101,.145,.112,grey)
    else:industrial((a+b)*.5,z,b-a,h,r,tilt=r.random()<.118)

def range_wall(w,z,e,r,n,which,upper,delta=0.):
    # The two monotonous grids on the pilot were one storey too regular.
    # The first floor band is deeper than the second, which wraps the bay.
    pitch=w/n
    east=which.startswith('e')
    c=w*.5
    dg=.949 if east else .0
    basement=BASE+1.222+dg
    head=BASE+4.505+dg*.59
    low2=BASE+5.859+dg*.54
    head2=BASE+8.652+dg*.281
    low3=BASE+9.301+dg*.235
    head3=BASE+11.245
    top=e+.314
    skin(0,w,z,basement-.277,common[3])
    for bottom,high in ((basement-.277,basement),(head,low2),(head2,low3),(head3,head3+.482)):
        dressed(0,w,bottom,high,r,sunbuff,.291,1.319)
        for level,depth,col in [(bottom+.018,.198,cream[4]),(high-.031,.247,sunbuff[0])]:
            bar(c,-.047,level,w+.143,depth,.079,col)
        for j in range(n+1):
            mid=j*pitch
            if j==0:mid=.499
            if j==n:mid=w-.499
            dx=1.088 if j==0 or j==n else min(1.767,pitch*.374)
            # Narrow shadow along the undercut of the projecting piers.
            bar(mid,-.081,(bottom+high)*.5,dx,.189,high-bottom,r.choice(sunbuff))
            bar(mid,-.129,bottom+.029,dx+.056,.176,.063,cream[2])
            bar(mid,-.079,high-.028,dx+.016,.243,.076,sunbuff[1])
    for level,(lo,hi) in enumerate(((basement,head),(low2,head2),(low3,head3))):
        for j in range(n):
            mid=(j+.5)*pitch
            wid=min(pitch*.651,3.271)
            if n==1:wid=min(w*.583,2.668)
            fold=which=='w-end' and level==0 and j==0
            vent=which in ('w-short','e-short') and level==2 and n==2 and j==1
            if fold:wid=min(pitch*.811,4.239)
            a=mid-wid*.5;b=mid+wid*.5
            for l,v in [(j*pitch,a),(b,(j+1)*pitch)]:
                if level==2 or (level==1 and upper=='stone'):
                    dressed(l,v,lo,hi,r,sunbuff,.29,1.185)
                else:
                    skin(l,v,lo,hi,r.choice(peach if east else facing))
            broad(a,b,lo+.026,hi-lo-.072,r,fold,vent)
            if not fold and level==2:
                for dx in (-1,1):bar(mid+dx*(wid/2-.015),-.06,lo+.047,.082,.157,.201,pewter)
            if level==0:
                u=j*pitch+.095 if j else .388
                if not fold:clamp(u,-.081,lo+1.272)
                if which=='w-front' and j==0:
                    plaque(.553,lo-.791,-.052,.865,'UNIVERSITY OF BRISTOL','FACULTY OF ENGINEERING')
                if which in ('w-front','e-front'):
                    runnels(r,a+.17,-.008,lo-.356,.103,.477,tones=pressed,n=4)
                    for v0 in (a+.012,b-.084):
                        if r.random()<.47:runnels(r,v0,-.009,lo-.285,.144,.396,tones=pressed,n=3)
    bar(c,-.036,head3+.596,w+.042,.283,.179,sunbuff[1])
    skin(0,w,head3+.611,top,hood)
    bays=max(1,round(w/.631))
    for j in range(bays):
        bar((j+.5)*w/bays,-.017,(head3+.656+top)/2,w/bays-.013,.083,top-head3-.651,r.choice([steel,pewter]))
    box(c,-.034,top-.017,w+.697,.739,.196,hood)
    box(c,-.18,top+.074,w+.712,.57,.092,steel)

def workshops(w,z,e,r,gate=False):
    if not gate:
        dressed(0,w,z,e,r,cream,.331,1.24)
        for dz in (e-.24,e-.603):bar(w*.5,-.051,dz,w+.079,.274,.147,cream[3])
        if w>2.87:
            for x in (.285,w-.285):bar(x,-.069,76.085,.291,.221,11.991,cream[2])
        return
    dg=70.034
    dressed(0,w,dg+3.281,e,r,cream,.387,.997)
    for u in (0.218,w-.218):
        bar(u,-.069,76.077,.418,.236,12.463,cream[0])
        bar(u,-.164,e-.527,.477,.271,.161,wet[2])
        bar(u,-.157,74.688,.493,.311,.138,stain)
    for u in (.826,w-.826):bar(u,-.062,77.777,.213,.276,5.647,cream[4])
    for u in (e-.394,e-.767,80.47,74.937):bar(w*.5,-.073,u,w-.701,.273,.156,cream[0])
    bar(w*.5,-.157,78.195,w-2.129,.138,3.403,cream[1])
    for u in (76.48,79.888):bar(w*.5,-.154,u,w-2.023,.252,.077,cream[3])
    x=w*.5
    with frame(x,0,dg):
        skin(-x,x,z-dg,.006,basecourse)
        skin(-x,-1.584,0,3.288,cream[3])
        skin(1.584,x,0,3.288,cream[4])
        for sign in (-1,1):
            u=sign*1.814
            box(u,-.631,1.826,.526,1.41,4.063,cream[4])
            with frame(u,-1.356,0):
                dressed(-.277,.277,-.1,3.409,r,faded,.394)
                runnels(r,sign*.153,-.034,3.338,.168,1.772,tones=runoff,n=4)
            bar(u,-1.295,.063,.551,.173,.336,wet[1])
        box(0,-.716,3.487,4.159,1.378,.781,faded[0])
        for v,dy,h,rim in ((3.037,.106,.126,wet[1]),(3.768,.181,.159,wet[0]),(3.928,.234,.139,coping)):
            box(0,-.798,v,4.21+dy,1.486+dy,h,rim)
        for j in range(19):
            runnels(r,r.uniform(-2,2),-1.409,3.692,.144,r.uniform(.066,.286),tones=[faded[1],faded[3],faded[4]],n=5)
        recess(0,3.226,-.031,3.191,.293,darkred,void)
        box(0,-1.075,1.459,3.186,.073,3.052,darkred)
        for sign in (-1,1):
            u=sign*.752
            bar(u,-1.113,1.461,1.469,.078,2.914,motor)
            bar(u,-1.156,2.589,1.143,.035,.321,walnut)
            bar(u,-1.178,2.591,1.087,.014,.268,perspex)
            bar(u,-1.161,.159,1.419,.031,.314,stainless)
            bar(u,-1.162,2.163,1.496,.068,.071,darkred)
            box(sign*.119,-1.192,1.133,.049,.076,.46,silver)
            for v in (.213,1.067,1.983):
                bar(sign*1.474,-1.177,v,.119,.042,.089,lead)
        bar(-.583,-1.156,1.573,.393,.043,.357,paper)
        bar(-.583,-1.184,1.678,.356,.012,.067,motor)
        bar(.711,-1.173,1.331,.462,.037,.233,shopgreen)
        bar(0,-1.197,2.951,2.386,.096,.083,silver)
        bar(0,-1.237,2.945,2.296,.063,.053,bulb)
        for cap in [-1,1]:
            x=cap*1.825
            for zz in (.249,1.941,3.78):
                runnels(r,x,-1.389,zz,.214,.289,tones=[faded[1],faded[4]],n=3)
        label('KEEP CLEAR',.711,-1.204,1.347,.063,paper,0,.427,'Sans')
        for k in range(4):bar(-.578,-1.189,1.611-.041*k,.268,.015,.012,grey)
        box(0,-.61,2.979,2.537,.173,.113,lead)
        box(0,-.61,2.926,2.45,.16,.036,bulb)


def flytower(w,z,e,r,k):
    # Solid masonry returns and the narrow stair strip in the east angle.
    if k==15:
        framed(.056,w-.056,71.092,e-71.093,r,4,grey,.173,None,
               (.131,.208,.317,.457,.571,.674,.812,.949),False,lead,silver)
        skin(0,w,z,71.092,facing[1])
        for x in [.024,w-.024]:bar(x,-.009,76.701,.103,.192,11.313,sunbuff[1])
    elif k in (14,16):
        range_wall(w,z,e,r,1,'e-tower','stone')
    elif k==13:
        # Follow the drop towards Cantocks with two basement courses.
        n=7;pitch=w/n
        skin(0,w,z,62.369,pressed[1])
        for lo,hi in [(62.344,66.44),(66.44,70.54),(70.54,74.677),(74.677,78.685),(78.685,e)]:
            v=lo+.981;V=hi-.402
            for j in range(n):
                x=pitch*(j+.5);a=x-pitch*.347;b=x+pitch*.347
                skin(x-pitch/2,a,lo,hi,common[3])
                skin(b,x+pitch/2,lo,hi,common[3])
                skin(a,b,lo,v,common[3])
                skin(a,b,V,hi,common[3])
                broad(a,b,v,V-v,r)
            bar(w/2,-.044,hi-.045,w+.127,.228,.15,sunbuff[1])
            if hi<81:bar(w/2,-.024,hi+.065,w+.113,.174,.076,cream[2])
        for j in (1,3,5):line_rain(j*pitch,-.179,62.36,e)
    else:return False
    return True

def handles(j,k,w,z,e,r):
    if (j,k) in ((6,12),(17,4)):
        side_door(w,z,e,r,j==17)
    elif (j,k) in ((6,11),(6,9)):
        dressed(0,w,z,e,r,cream,.396)
        for v in [71.672,76.023,80.526,e-.119]:
            bar(w*.5,-.046,v,w+.064,.236,.181,cream[1])
    elif (j,k) in ((14,24),(14,25),(14,26),(17,1),(17,2),(17,3)):
        name,n={(14,24):('w-short',1),(14,25):('w-front',5),(14,26):('w-end',3),
                (17,1):('e-end',3),(17,2):('e-front',5),(17,3):('e-short',2)}[j,k]
        range_wall(w,z,e,r,n,name,'stone' if name=='e-front' else 'brick')
    elif j==16 and k in (0,1,2,3,5):
        workshops(w,z,e,r,k==2)
    elif j==9 and k in (2,4,5,6,7):
        if w<2.01:
            workshops(w,z,e,r)
        else:
            range_wall(w,z,e,r,1 if w<6.1 else 2,'w-back','stone')
            if k==7:
                for l in np.arange(.87,w-.79,.144):bar(l,-.17,72.551,.033,.042,3.482,steel)
                for dz in [70.87,71.47,73.212,74.277]:bar(w/2,-.193,dz,w-1.486,.077,.055,grey)
    elif j==19:return flytower(w,z,e,r,k)
    else:return False
    return True


def pitched_wing(axis,east):
    """The 1 m EA surface drops in the gutters and rises along the length
    of each lab at d=-7.5. Keep the rolled seams on the shallow slopes.
    The exact ridge detail and safety fittings are interpretations.
    """
    coil=colours('Engineering / pitched seam','747A7F 797E84 727880 747980 767A82','metal')
    r=Random(19842+int(east))
    with frame(*axis.place()):
        start=.812;stop=axis.w-.694
        outer=1.403;apex=7.668;inner=11.67 if east else 12.77
        ridge=82.926 if east else 82.975
        def pt(x,y):
            length=(apex-outer) if y<apex else (inner-apex)
            return x,y,ridge-(ridge-82.438)*(abs(y-apex)/length)
        n=round((stop-start)/.625)
        for y in (outer,inner):
            # Each folded standing seam casts its own fine shadow.
            for j in range(n):
                x=start+(stop-start)*j/n
                X=start+(stop-start)*(j+1)/n
                p=[pt(x,y),pt(X,y),pt(X,apex),pt(x,apex)]
                face(p if y<apex else p[::-1],r.choice(coil))
                beam(p[0],p[-1],.024,lead,6)
            beam(pt(stop,y),pt(stop,apex),.024,lead,6)
            box((start+stop)/2,y,82.418,stop-start+.067,.15,.139,zincdark)
            for x in (start,stop):
                face([(x,y,82.345),pt(x,y),pt(x,apex),(x,apex,82.336)],hood)
        box((start+stop)*.5,apex,ridge,stop-start+.085,.284,.098,pewter)
        if not east:
            # Short rise in the west ridge, x=11 to x=15 in the profile.
            for j in range(3):
                x=11.135+1.428*j
                box(x,apex,83.046,1.388,1.791,.358,lead)
                box(x,apex,83.243,1.424,1.833,.069,pewter)
                box(x,apex,83.285,1.25,1.661,.047,steel)
                for v in (-.949,.949):
                    for k in range(4):
                        bar(x,apex+v,83.013+.057*k,1.277,.098,.028,steel)
        for y in (.913,):
            for j in range(13):
                x=.736+(axis.w-1.472)*j/12
                bar(x,y,82.77,.038,.042,.961,lead)
                bar(x,y,82.524,.149,.186,.354,steel)
            for h in (82.881,83.236):beam((.72,y,h),(axis.w-.707,y,h),.0175,pewter,7)
        for x in (start-.081,stop+.071):
            for j in range(6):box(x,1.331+1.901*j,82.811,.076,.064,.959,lead)
            for h in (82.881,83.246):beam((x,1.333,h),(x,10.869,h),.02,lead,7)
