"""Queen's Building, north elevation. Street View October 2024 and photo notes.
Keep the little steel windows, inlet vents and high fluted panels independent
of the large window frames. Use true negative reveals even for the slit lights.
"""
from tyndall_fabric import *
from walk_axis import HALL,BASE,DOOR,SPANS
stones=colours('Engineering / Portland','C4B395 C9B99D C8B69A C3B396 C8B799 CAB99F C8B59B','stone.walk')
cream=colours('Engineering / lab ashlar','BCA481 B79E7D BEA581 B8A281 B79C7D B19A79','stone.walk')
common=colours('Engineering / commons','926F56 8F694D 917058 926C50 8E6953 916D54 967357','brick.walk')
pressed=colours('Engineering / commons in shade','76523E 784E3E 7D5744 705445','brick.walk')
jamb=m('Engineering / warm soffit','7F6D51','stone.soiled')
weather=m('Engineering / joints','877960','stone.coping')
cool=colours('Engineering / fanlight','627074 5B686B 737D80 5E666A','window')
shopgreen=m('Source / vinyl','1C4542','paint')
walnut=m('Engineering / revolving leaves','422D27','paint')
joinery=m('Engineering / solid side','35251F','paint')
patina=m('Engineering / patina','47776D','metal')
bulb=m('Engineering / light','DEDCD2','paint')
bluegrey=m('Engineering / rail','858C93','metal')
enamel=m('Engineering / crest','903D3A','paint')
W=7.745
def dressed(a,b,z,Z,r,stone=stones,v=.37,u=1.041,y=0.0):
    if b-a<.02 or Z-z<.02:return
    # A thin joint is visible in oblique shadow, not a black rectangle.
    skin(a,b,z,Z,weather,y+.021)
    rows=max(1,round((Z-z)/v))
    n=max(1,round((b-a)/u))
    for k in range(rows):
        h=(Z-z)/rows;pitch=(b-a)/n
        offset=.479 if k%2 and n>1 else 0.
        for j in range(n+int(offset>0)):
            x=max(a,a+pitch*(j-offset));X=min(b,a+pitch*(j+1-offset))
            if X-x<.026:continue
            bar((x+X)*.5,y+.025+r.uniform(-.0017,.0017),z+(k+.5)*h,X-x-.0043,.051,h-.0049,r.choice(stone))

def stone_light(x,w,z,h,n,r,depth=.252,rounds=True):
    a=x-w*.5;b=x+w*.5
    framed(a,b,z,h,r,n,zincdark,depth,None,() if rounds else (.696,),False,masonry=cream[0],weight=.044)
    for j in range(1,n):
        xx=a+j*w/n
        if rounds:
            cyl(xx,.071,z+h*.5,.139,h+.032,stones[j],14,.132)
            for dz in [.011,h-.011]:cyl(xx,.076,z+dz,.159,.035,cream[4])
        else:
            box(xx,.081,z+h*.5,.176,.368,h+.01,stones[j%5])
            bar(xx,-.096,z+h*.5,.12,.084,h+.016,stones[(j+2)%6])
    for dz,hh,dep in [(-.083,.163,.312),(h+.045,.092,.204)]:
        bar(x,.015,z+dz,w+.176,dep,hh,cream[2 if rounds else 1])
    bar(x,-.126,z-.023,w+.217,.08,.044,coping)
    for xx in (a,b):bar(xx,-.018,z+h*.5,.092,.113,h+.34,stones[1])

def plaque(x,z,y,width,txt,sub=''):
    bar(x,y,z,width,.041,width*.813,stones[4])
    label(txt,x,y-.023,z+.073,width*.083,jamb,0,width*.931,'Roman')
    if sub:label(sub,x,y-.023,z-.021,width*.069,jamb,0,width*.943,'Roman')
    for k,u in enumerate((.29,.4,.33,.24)):bar(x,y-.022,z-.083-k*.037,width*u,.007,.008,weather)

def clamp(x,y,z):
    bar(x,y,z,.236,.14,.251,midnight)
    bar(x,y-.078,z-.016,.193,.033,.193,anthracite)
    bar(x,y-.033,z-.119,.198,.103,.024,bulb)

def crest(z):
    # A small enamel shield and scroll on the central spandrel. Indicative
    # colour blocking only; no institutional graphic is embedded.
    outline=[(-.443,.395),(.443,.395),(.413,-.109),(.306,-.281),(.131,-.391),(0,-.449),(-.172,-.375),(-.336,-.222),(-.408,-.063)]
    with frame(0,-.143,z):
        for scale,y,col in [(1.0,0,brass),(.944,-.017,bone)]:
            face([(scale*x,y,scale*t)for x,t in reversed(outline)],col)
        for a,b in zip(outline,outline[1:]+outline[:1]):
            beam((a[0],0,a[1]),(b[0],0,b[1]),.026,lead,6)
        bar(0,-.046,.009,.11,.05,.767,enamel)
        bar(0,-.048,.056,.813,.056,.116,enamel)
        for x in (-.203,.203):
            bar(x,-.051,.253,.179,.029,.127,brass if x<0 else patina)
            bar(x,-.051,-.142,.126,.029,.09,patina if x<0 else enamel)
            for j in [-1,0,1]:bar(x+j*.052,-.06,.203,.026,.048,.107,brass)
        for j in range(-6,7):
            u=j*.083
            beam((u-.044,-.068,-.564+.537*(u-.044)**2),(u+.044,-.068,-.564+.537*(u+.044)**2),.047,bone,8)
        for s in (-1,1):beam((s*.492,-.08,-.423),(s*.669,-.035,-.492),.061,lead)

def doors(r):
    """A row of three recesses, each with its own door leaf and external light."""
    with frame(0,0,DOOR):
        w=4.918
        recess(0,w,0.,2.588,1.234,walnut,dark)
        for xx in (-w/2,-.838,.838,w/2):
            box(xx,.596,1.289,.162,1.316,2.578,joinery)
            bar(xx,-.072,1.299,.129,.078,2.544,walnut)
            box(xx,-.004,.038,.193,.214,.077,patina)
            for j in range(1,9):
                for s in (-1,1):
                    box(xx+s*.083,j*.135,1.291,.017,.068,2.579,walnut)
        for j,x in enumerate((-1.654,0,1.654)):
            with frame(x,1.153,0):
                for dx in (-.71,.71):bar(dx,0,1.228,.083,.049,2.441,walnut)
                for dz in (.084,2.215,2.422):bar(0,0,dz,1.409,.093,.106,walnut)
                # Single automatic door on the east; manual pair on the right.
                for l,b in ([(-.671,.251),(.251,.671)]if j==0 else [(-.674,0.),(0.,.674)]):
                    c=(l+b)/2
                    skin(l,b,.075,2.173,r.choice(pane),-.036)
                    for xx in (l,b):bar(xx,-.052,1.104,.072,.079,2.171,walnut)
                    bar(c,-.071,.149,b-l,.064,.211,lead)
                    bar(c,-.074,.985,b-l,.063,.137,walnut)
                    if b-l>.54:beam((b-.127,-.148,.86),(b-.127,-.148,1.285),.017,brass)
            for y in (-.316,.791):
                cyl(x,y,2.533,.154,.071,zincdark)
                cyl(x,y,2.497,.128,.023,bulb)
        box(0,.359,2.58,w+.162,2.004,.059,walnut)
        for i in range(21):box(0,-.596+.091*i,2.546,w+.113,.008,.01,joinery)
        for k in range(5):box(0,-.621-(k%2)*.027,2.593+.039*k,w+.193,.111,.043,midnight if k%2 else zincdark)
        for x in (-2.493,2.493):box(x,-.272,2.661,.105,.732,.206,zincdark)
        bar(0,-.074,2.428,w,.147,.232,walnut)
        bar(0,-.161,2.432,1.494,.032,.137,brass)
        label('FACULTY OF ENGINEERING',0,-.189,2.426,.09,cream[3],0,1.399,'Roman')
        bar(-2.535,-.082,.977,.105,.085,.169,lead)
        bar(-2.535,-.134,.981,.082,.024,.133,chrome)
        box(0,.667,-.057,w,1.492,.12,tread)
        box(0,.633,.009,4.523,.803,.019,anthracite)


def portico(z,r):
    top=83.662
    dressed(-2.471,2.471,z,DOOR-.009,r,cream)
    doors(r)
    # Grid of the staircase above the separate timber lobby.
    h=6.314
    framed(-2.457,2.457,DOOR+2.669,h,r,5,bluegrey,.167,None,(.2,.4,.6,.8),
           False,lead,stones[0],weight=.072)
    for u in [-2.472,2.472]:
        bar(u,-.044,(DOOR+DOOR+9.141)*.5,.126,.168,9.145,stones[1])
    dressed(-2.47,2.47,DOOR+8.972,80.917,r)
    for sign in [-1,1]:
        x=sign*5.111
        a=x-1.487;b=x+1.487
        for l,u in [(2.431,3.628),(6.598,W)]:
            l,u=sorted((l*sign,u*sign))
            dressed(l,u,z,80.905,r,v=.371,u=1.33)
            bar((l+u)*.5,-.028,BASE+.087,u-l+.005,.113,.423,wet[3])
        for u in (sign*2.936,sign*(W-.253)):
            bar(u,-.074,75.426,.449,.179,10.951,stones[1])
            bar(u,-.069,70.167,.491,.217,.308,wet[2])
            bar(u,-.061,80.777,.493,.221,.292,stones[5])
        for h,hh in ((1.851,.795),(6.622,1.118)):
            stone_light(x,b-a,BASE+h,hh,3,r,.346)
        dressed(a,b,z,BASE+1.85,r)
        dressed(a,b,BASE+2.639,BASE+6.628,r)
        dressed(a,b,BASE+7.73,80.91,r)
        for u in [a-.061,b+.061]:
            bar(u,-.054,BASE+4.407,.124,.112,6.947,cream[0])
            bar(u,-.111,BASE+4.373,.048,.06,6.903,stones[5])
        for dz,hh,yy in [(1.045,.073,.17),(1.606,.079,.2),(2.768,.18,.21),
                         (2.961,.037,.11),(6.362,.092,.145),(6.493,.168,.21),(7.852,.142,.181)]:
            bar(x,-.047,BASE+dz,3.296,yy,hh,stones[4])
        # Inset field with returned margins below the high triplet.
        bar(x,-.012,BASE+4.656,2.806,.137,3.398,stones[1])
        clamp(x,-.164,BASE+4.379)
        runnels(r,x,-.085,BASE+4.26,.169,.423,tones=[cream[0],cream[1]],n=3)
        for dx in (-1.521,1.526):
            runnels(r,x+dx,-.116,BASE+1.568,.082,.319,n=4)
        if sign==1:
            for txt,Z in [('Queen’s',5.771),('Building',5.261)]:
                label(txt,x,-.101,BASE+Z,.592,midnight,0,2.329,'Sans',.0021)
            plaque(x,BASE+1.336,-.092,1.274,'UNIVERSITY OF BRISTOL','FACULTY OF ENGINEERING')
            bar(2.911,-.186,BASE+1.826,.471,.052,1.193,midnight)
            for dz,h,col in [(.47,.101,paper),(.273,.018,chrome),(-.379,.068,wine)]:
                bar(2.911,-.221,BASE+1.826+dz,.407,.009,h,col)
            for txt,zz in [('Queen’s Building',2.149),('Engineering',2.046)]:
                label(txt,2.914,-.224,BASE+zz,.062,paper,0,.41,'Narrow')
        else:
            bar(x,-.041,BASE+1.29,1.191,.151,.574,stones[1])
            bar(-2.901,-.182,BASE+1.719,.265,.074,.346,paper)
            label('ENTRANCE',-2.898,-.221,BASE+1.719,.035,wine,0,.252,'Narrow')
    for a,b,n in [(-7.209,-3.287,8),(-2.54,2.54,11),(3.287,7.209,8)]:
        for j in range(n):bar(a+(j+.5)*(b-a)/n,-.018,80.457,.276,.075,.653,stones[3])
    for dz,ww,hh,d,matl in [(80.757,W*2+.142,.178,.391,cream[0]),(80.887,W*2+.415,.127,.523,coping),
                             (81.034,W*2+.581,.192,.615,stones[3]),(81.159,W*2+.644,.039,.664,lead)]:
        bar(0,-.043,dz,ww,d,hh,matl)
    crest(79.963)
    # Three, six and three high-level windows, set back from the cornice.
    with frame(0,.14,0):
        z0=81.471;h=1.369
        last=-W
        for x,n,sw in [(-5.141,3,2.219),(0.,6,4.334),(5.141,3,2.219)]:
            a=x-sw/2;b=x+sw/2
            dressed(last,a,81.048,top,r)
            dressed(a,b,81.048,z0,r)
            dressed(a,b,z0+h,top,r)
            stone_light(x,sw,z0,h,n,r,.274,False)
            last=b
        dressed(last,W,81.048,top,r)
        for s in (-1,1):
            box(s*(W-.09),3.302,82.455,.237,6.627,2.413,stones[1])
            box(s*W,3.282,top,.327,6.688,.101,lead)
        box(0,6.518,82.506,2*W,.213,2.309,cream[1])
        box(0,3.351,top-.084,2*W-.161,6.534,.122,felt[1])
        box(0,.015,top,2*W+.139,.391,.109,coping)
        box(0,.027,top+.053,2*W+.192,.407,.038,lead)

def shade_arm(x,z):
    pts=[(x,-1.389,z-.133),(x,-1.389,z+1.77)]
    for j in range(1,10):
        t=j*pi/18
        pts.append((x,-.695-.694*cos(t),z+1.77+.997*sin(t)))
    pts.append((x,-.009,z+2.767))
    for a,b in zip(pts,pts[1:]):beam(a,b,.023,iron,8)
    bar(x,-.061,z+2.766,.069,.079,.156,iron)
    cyl(x,-1.389,z+.11,.038,.541,strap,8)

def industrial(x,z,w,h,r,brasswork=False,source=False,tilt=False):
    """A wide centre, thin side leaves; each side has an extra transom."""
    recess(x,w,z,z+h,.176,jamb,void)
    fraction=.229 if brasswork else .194
    bounds=[x-w*.5,x-w*(.5-fraction),x+w*(.5-fraction),x+w*.5]
    for j,(a,b) in enumerate(zip(bounds,bounds[1:])):
        c=(a+b)*.5
        levels=(0,.19,.468,.783,1.) if j!=1 else (0,.19,.783,1.)
        base=r.choice(pane)
        for k,(p,q) in enumerate(zip(levels,levels[1:])):
            material=base if k!=len(levels)-2 or r.random()<.71 else r.choice(cool)
            skin(a,b,z+p*h,z+q*h,material,.152)
        if tilt and j==0:
            with frame(c,.107,z+.774*h,0,0,.082):
                hh=.298*h
                bar(0,0,-hh*.5,b-a-.036,.043,hh,cool[0])
                for t in (a-c,b-c):box(t,-.042,-hh*.5,.038,.056,hh,silver)
                box(0,-.044,-hh,b-a,.054,.056,bluegrey)
        for dz in levels:
            bar(c,.108,z+dz*h,b-a+.008,.102,.066,bluegrey)
    for k,a in enumerate(bounds):
        bar(a,.091,z+h*.5,.069,.128,h+.031,bluegrey)
        bar(a,.022,z+h*.5,.039,.019,h+.024,chrome if k==0 else silver)
        for dz in (.182,.774):
            bar(a,.014,z+h*dz,.044,.027,.031,lead)
    for dz in (-.061,h+.053):bar(x,.017,z+dz,w+.094,.22,.093,cream[4])
    bar(x,-.079,z-.136,w+.163,.302,.087,coping)
    if source:
        bar(x,.119,z+.415,.994,.037,.518,shopgreen)
        label('source',x-.05,.078,z+.411,.283,paper,0,.835,'Sans')
        cyl0=x+.374
        beam((cyl0,.043,z+.463),(cyl0,.102,z+.463),.052,paper,12)
        beam((cyl0,.037,z+.463),(cyl0,.043,z+.463),.031,shopgreen,12)

def flutes(x,r):
    """Each unit is centred on a PIER. A rectangular panel hangs below."""
    bar(x,-.051,77.005,.963,.226,1.391,r.choice(cream))
    bar(x,-.126,77.022,.722,.064,1.103,r.choice(cream))
    for side in (-1,1):bar(x+side*.436,-.164,77.005,.093,.073,1.368,stones[0])
    for z,h,y,w,m0 in [(76.311,.087,.264,.946,cream[0]),(77.675,.118,.287,1.036,cream[5]),
                (77.827,.177,.357,1.094,coping),(77.967,.086,.368,1.013,stain),
                (80.256,.115,.341,1.004,stones[2]),(80.39,.164,.341,1.044,cream[0])]:
        bar(x,-.092,z,w,y,h,m0)
    bar(x,-.022,79.121,.877,.226,2.321,jamb)
    for j in range(6):
        u=x+(j-2.5)*.159
        bar(u,-.18,79.133,.075,.153,2.248,cream[2])
        bar(u,-.189,80.193,.156,.136,.112,stones[0])
        box(u,-.212,77.933,.078,.149,.145,cream[2])
    for dx in [-.413,.385]:
        runnels(r,x+dx,-.172,77.612,.071,.278,tones=[cream[4],jamb],n=4)


def side(a,b,z,r,cafe):
    width=b-a
    pitch=(width-.471)/6
    x=(a+b)*.5
    lint=75.809;fl=71.819
    deep=69.768
    for j in range(6):
        mid=a+.2355+(j+.5)*pitch
        l=mid-1.271;h=mid+1.271
        u=a if not j else mid-pitch*.5
        v=b if j==5 else mid+pitch*.5
        skin(u,v,z,68.773,r.choice(pressed))
        skin(u,l,68.773,71.645,common[2])
        skin(h,v,68.773,71.645,common[2])
        skin(l,h,deep+.706,71.645,common[2])
        framed(l,h,68.773,deep+.706-68.773,r,4,lead,.198,None,(.712,),True,lead,common[1],weight=.046)
        for k in range(1,15):
            xx=l+k*(h-l)/15
            bar(xx,-.038,69.611,.021,.025,1.709,strap)
        for dh in (68.822,69.921,70.421):bar(mid,-.044,dh,h-l,.037,.034,iron)
        skin(u,v,71.639,fl,cream[3])
        dressed(u,l,fl,lint,r,cream,.388)
        dressed(h,v,fl,lint,r,cream,.388)
        industrial(mid,fl,h-l,lint-fl,r,True,cafe and j>=2,tilt=j==(1 if cafe else 3))
        for dx in (-1.327,1.327):
            pos=mid+dx
            # Keep the supports within the trench. Where a window reaches
            # past the masonry end, its last foot lands on the return.
            if any(l+.159<pos<h-.159 for l,h in SPANS):shade_arm(pos,BASE)
        bar(mid,-.075,fl-.091,h-l+.198,.306,.112,coping)
        runnels(r,mid-.473,-.007,fl-.17,.062,.581,tones=pressed,n=4)
        if j:flutes(mid-pitch*.5,r)
    dressed(a,b,lint,76.802,r,cream,.503)
    skin(a,b,76.802,80.487,common[3])
    skin(a,b,80.487,81.962,common[2])
    for top,hh,d,col in [(75.949,.165,.281,cream[1]),(76.053,.066,.309,coping),
                         (76.806,.074,.103,stones[3]),(80.559,.197,.116,cream[3]),
                         (80.943,.083,.169,weather),(81.881,.083,.254,coping)]:
        bar(x,-.045,top,width+.014,d,hh,col)
    for j in range(7):
        xx=a+.2355+j*pitch
        for k in range(-2,3):
            bar(xx+k*.105,-.027,80.781,.073,.073,.226,cream[3])
        if 0<j<6: runnels(r,xx-1.021,-.015,81.841,.131,.887,tones=pressed,n=3)
    for j in range(46):
        xx=a+(j+.428)*width/46
        if r.random()<.674:
            # Catch water on the stone pier, never in thin air in the opening.
            pier=a+.2355+round((xx-a-.2355)/pitch)*pitch
            if abs(xx-pier)<.395:runnels(r,xx,-.029,75.858,.122,.44,tones=[cream[5],jamb],n=5)
            else:runnels(r,xx,-.187,76.091,.142,.183,tones=wet,n=5)
    # A pair of real sloping, lead-capped roof lights on the hall roof.
    for y in (1.197,5.361):
        f=width-.138
        y0=y;ym=y+1.73;y1=y+3.483
        box(x,(y0+y1)*.5,81.958,f,y1-y0,.507,lead)
        for u in (a+.065,b-.065):
            face([(u,y0,82.087),(u,ym,83.205),(u,y1,82.087)],lead)
        count=round(f/.929)
        for i in range(count):
            l=x-f*.5+i*f/count;h=l+f/count
            for yy in (y0,y1):
                face([(l,yy,82.1),(h,yy,82.1),(h,ym,83.201),(l,ym,83.201)],r.choice(cool))
                beam((l,yy,82.122),(l,ym,83.214),.029,zinc,6)
        box(x,ym,83.201,f+.113,.158,.112,silver)
    for j in range(12):box(a+j*width/11,.166,82.125,.029,.025,.46,lead)
    box(x,.166,82.293,width,.046,.044,lead)
    box(x,.166,81.931,width,.352,.124,lead)

def hall(w,z,r):
    with frame(w*.5,0,0):
        side(-w*.5,-W,z,r,True)
        side(W,w*.5,z,r,False)
        portico(z,r)
