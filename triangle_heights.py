"""Clifton Heights. One podium, 3 OSM units, independently fitted office plate.
Local metres in the -9 degree frame about OS (357824,173219), elevations m AOD.
See field_notes_t41 for offsets, photographed bays and relative confidence.
"""
from north_fabric import *
import kit
from north_street import floor_z

IDS={261007866,261007873,186164176}
PORTAL=261007866
stonewall=colours('Clifton / precast facing','B7AA91 B9AF9C B9AD99 B0A490 B6AC9D B2A797','concrete')
cream=m('Clifton / nosing','C9C0AC','paint')
denim=m('Clifton / blue lettering','135089','paint')
framebar=m('Clifton / bronze frame','30373C','metal')
fins=m('Clifton / columns','454546','concrete')
night=m('Clifton / recessed blinds','3A4150','window')
office=colours('Clifton / north light','617586 586F7F 586979 637683 697D86 6D7F8D 4C5E6D 758591','window')
deck=m('Clifton / promenade','9D907E','stone.tread')
bronze=m('Clifton / lower pub','3E3F44','paint')
flyers=colours('Clifton / old flyers','782432 433363 8A713F 334C6B 2D4139 AC6D53 343037','matte')
START=-24.78
END=27.07
LENGTH=END-START
FRONT=14.735
PITCH=LENGTH/10
LAND=50.35
PORT=3*PITCH+.187
RIGHT=PORT+6.56
BAND=53.68

def grade(x,y=-.24):
    a,b,_=kit._stack[-1]@Vector((x,y,0.))
    return floor_z(a,b)

def frames(x,w,z,Z,j,r,mode):
    # Strip windows broken by a blind behind a whole bay or a single light.
    th=.047 if mode<2 else .067
    rec=.171 if mode<2 else .216
    recess(x,w,z,Z,rec,framebar,night)
    a,b=x-w/2,x+w/2
    u=.412 if mode==2 else 1/3
    X=[a,a+u*w,b-u*w,b] if j%2==1 or mode==2 else [a,a+w/3,b-w/3,b]
    if mode==0 and j==1:X=[a,a+w*.067,a+.296*w,a+.485*w,a+.713*w,a+w*.928,b]
    base=r.choice(office[:5])
    closed=r.random()<.071
    for l,(p,q) in enumerate(zip(X,X[1:])):
        col=r.choice(office[3:]) if closed or r.random()<.112 else base
        if mode==1:col=night
        if mode==0 and j==1 and l in (0,2,5):col=framebar
        skin(p+.009,q-.009,z,Z,col,rec-.008)
        if closed and l in (0,1) and mode==0:
            skin(p+.024,q-.024,Z-r.uniform(.162,.58),Z,window,rec-.014)
    for p in X:bar(p,rec-.054,(z+Z)*.5,th+.011,.147,Z-z,framebar)
    for zz in (z+.026,Z-.026):
        bar(x,rec-.065,zz,w,.144,.068,framebar)
    if mode==2:
        for zz in (z+.426,Z-.492):bar(x,.077,zz,w,.103,.068,framebar)
        upper_lights(x,.055,z+.437,Z-.522,w*(1-2*u),1,framebar,.061)

def ribbon(width,n,r):
    widthpost=.299
    pitch=(width-widthpost)/n
    # Lowest band is visibly higher. The top two are different storeys.
    rows=[(60.58,62.76)]+[(64.168+3.064*i,65.69+3.064*i) for i in range(9)]
    rows += [(92.528,94.381),(95.293,97.634)]
    for j in range(n+1):
        x=widthpost*.5+j*pitch
        box(x,.009,79.25,widthpost,.349,38.26,fins)
        for z in [62.86,77.79,92.03,97.73]:bar(x,-.166,z,widthpost-.009,.016,.016,strap)
        if j==n:break
        x+=pitch*.5
        w=pitch-widthpost
        b=59.82
        for level,(z,Z) in enumerate(rows):
            skin(x-w/2,x+w/2,b,z,r.choice(stonewall))
            for dx in (-w/6,w/6):
                bar(x+dx,-.003,(z+b)/2,.015,.014,z-b,stain)
            bar(x,-.011,z-.014,w+.016,.118,.054,lead)
            frames(x,w,z,Z,j,r,1 if level==11 else 0)
            if level==10:bar(x,.077,z+.883,w,.113,.082,framebar)
            b=Z
        skin(x-w/2,x+w/2,b,98.34,anthracite)
        bar(x,-.039,98.319,w+.055,.198,.118,lead)
    # Vertical seams on the corners have a heavy return.
    for x in (.026,width-.026):bar(x,-.077,79.02,.076,.231,38.382,strap)

def tower(r):
    left=-14.73;right=11.915;back=-12.339;front=4.03
    w,h=right-left,front-back
    for x,y,d,N,a in [(left,back,w,5,0),(right,back,h,3,pi/2),
                      (right,front,w,5,pi),(left,front,h,3,-pi/2)]:
        with frame(x,y,0,a):ribbon(d,N,r)
    box((left+right)/2,(back+front)/2,98.053,w-.062,h-.062,.217,felt[3])
    for x,y,d,H in [(2.11,-2.986,10.42,5.56),(-6.223,-4.362,3.19,3.376)]:
        z=100.798 if x>0 else 99.26
        box(x,y,(98.121+z)/2,d,H,z-98.121,anthracite)
        box(x,y,z,d+.229,H+.216,.111,zinc)
        for i in range(8):
            box(x+d*.5,y,z-.2-i*.086,.052,H-.38,.04,strap)
    for x,y,z,n in [(6.81,-4.78,100.826,1),(6.24,-2.111,100.826,0),
                    (-1.38,-5.461,100.826,2),(-10,-9.8,98.14,3),(10.19,-8.83,98.14,2)]:
        H=(5.36,6.38,4.25,3.516)[n]
        box(x,y,z+.12,.66,.62,.246,zincdark)
        cyl(x,y,z+H/2,.099,H,zinc,8,.033)
        if n<2:
            for u,v in [(1,0),(-.414,.833),(-.433,-.762)]:
                beam((x,y,z+H*.61),(x+u*1.57,y+v*1.57,z+.029),.015,lead,6)
                for h0 in [H-2.051,H-.693]:beam((x,y,z+h0),(x+u*.42,y+v*.42,z+h0),.028,lead,6)
                box(x+.429*u,y+.429*v,z+H-1.377,.284,.137,1.62,sheet,atan2(-u,v))
        else:
            for i in range(5):box(x,y,z+H-.24-i*.12,.33,.029,.021,zinc)
    for side in (back+.24,front-.24):
        box((left+right)/2,side,98.309,w-.353,.157,.417,lead)

def upper(w,n,r,outer=True):
    pitch=w/n
    skin(0,w,53.071,BAND,cream)
    skin(0,w,56.189,56.999,cream)
    skin(0,w,59.403,60.155,cream)
    for z0,z1 in [(BAND,56.189),(56.999,59.403)]:
        for j in range(n):
            x=pitch*(j+.5)
            frames(x,pitch-.354,z0,z1,j,r,2)
        for j in range(n+1):
            x=j*pitch
            if j in (0,n):x+=.087 if j==0 else -.087
            box(x,.003,(z0+z1)/2,.38,.382,z1-z0+.27,fins)
    reach=.93 if outer else .442
    for z in (53.389,56.654,59.896):
        box(w/2,-reach*.433,z,w+.078,reach*1.177,.342,cream)
        bar(w/2,-reach*1.023,z+.113,w+.079,.063,.129,lead)
        box(w/2,-reach*.701,z-.174,w,.042,.029,stain)
    box(w/2,-reach*.402,60.119,w+.082,reach*1.25,.314,zinc)
    for i in range(n):
        box(i*pitch,-reach*.944,60.162,.018,.066,.289,strap)
    for i in range(0,n,4):
        for z in (53.419,56.662,59.959):
            box(i*pitch,-reach*1.028,z,.027,.043,.292,fins)

def stairs():
    # Each riser supported by the podium, with clearance kept behind the rail.
    rise=LAND-max(grade(PORT+.07),grade(RIGHT-.07))-.021
    n=11
    run=3.226;depth=run/n;w=RIGHT-PORT
    for j in range(n):
        z=LAND-rise*(n-j)/n
        y=(j+.5)*depth-.135
        box((PORT+RIGHT)/2,y,(z+47.)/2,w,depth+.001,z-47.,deck if j%4 else coping)
        box((PORT+RIGHT)/2,y-depth*.5,z-.031,w+.009,.073,.063,tread)
        box((PORT+RIGHT)/2,y-depth*.5+.054,z-.001,w-.052,.028,.004,strap)
    for side in (PORT-.063,RIGHT+.063):
        box(side,run/2-.104,49.228,.137,run+.083,2.289,cream if side>RIGHT else bronze)
        box(side,run/2-.104,LAND,.141,run+.091,.069,deck)
    for x in np.linspace(PORT+.147,RIGHT-.147,4):
        for u in (.08,.52,.96):
            j=int(u*n)
            y=(j+.5)*depth-.134
            z=LAND-rise*(n-j)/n
            cyl(x,y,z+.446,.026,.913,chrome,8)
            cyl(x,y,z+.013,.077,.031,chrome,10)
        a=(x,-.14,LAND-rise+.864)
        b=(x,run-.14,LAND+.864)
        beam(a,b,.034,chrome,10)
        for p,k in [(a,-.199),(b,.209)]:
            x0,y,z=p
            beam(p,(x0,y+k,z),.034,chrome,10)
            beam((x0,y+k,z),(x0,y+k,z-.113),.032,chrome,8)
    bar((PORT+RIGHT)/2,-1.107,53.598,6.54,.102,.117,iron)
    label('CLIFTON  HEIGHTS',(PORT+RIGHT)/2,-1.208,53.613,1.034,denim,max_width=8.637,font='Sans',outline=.009)
    for x in (PORT+.61,RIGHT-.61,(PORT+RIGHT)/2):
        box(x,-.682,53.593,.062,1.017,.126,iron)
        for y in (.68,2.083,3.681,4.913):
            cyl(x,y,53.045,.085,.067,paper,10)

def balcony(a,b,r,brass):
    w=b-a
    for dz in (.164,.389,.603,.816,1.064):
        beam((a,.107,LAND+dz),(b,.107,LAND+dz),.024 if dz>1 else .01,iron,6)
    c=max(2,round(w/(.135 if brass else 1.362)))
    for x in np.linspace(a,b,c+1):
        box(x,.105,LAND+.524,.026 if brass else .032,.037,1.108,iron)
    if brass:
        for t in (.212,.846):
            bar(a+w*t,.064,50.949,.549,.037,.74,white)
            bar(a+w*t,.039,50.986,.457,.023,.529,r.choice(flyers))
            poster(a+w*t,.019,50.986,.432,.505,r)


def poster(x,y,z,w,h,r):
    # Small geometric prints inside the black frames. Vary negative space
    # and handedness instead of repeating a row of blank colour swatches.
    with frame(x,y,z,pitch=r.uniform(-.029,.029)):
        X=w*.5;Z=h*.5
        k=r.randrange(4);shade=r.choice(flyers)
        if k==0 or k==1:
            for j in range(7):
                t=(j+.5)*w/7-X
                H=r.uniform(.1,.443)*h
                bar(t,0,-Z+H*.5,w*.153,.006,H,r.choice([shade,bronze,brass]))
            beam((X*.22,0,h*.137),(X*.22,-.007,h*.137),w*.242,shade if k else brass,16)
        elif k==2:
            for u in range(3):
                x0,z0=r.uniform(-.24,.24)*w,r.uniform(-.27,.19)*h
                beam((x0,-u*.004,z0),(x0,-.004-u*.004,z0),w*r.uniform(.093,.201),r.choice(flyers+[cream]),12)
        else:
            face([(-X,0,-Z),(X,0,-Z),(-X,0,Z*.508)],shade)
            face([(X,-.003,Z),(-X,-.003,Z*.78),(X,-.003,Z*.19)],r.choice(flyers))
        label(r.choice(['LIVE','FRI','CLUB','LATE','OPEN','WEEKEND']),0,-.019,h*r.choice([.301,.104,-.149]),
                w*.254,paper,max_width=w*.932,font=r.choice(['Narrow','Sans','Roman']))
        for j in range(r.randrange(2,5)):
            bar(0,-.023,h*(-.291-.044*j),r.uniform(.27,.87)*w,.006,.019*h,r.choice([gold,white,zinc]))

def groundfloor(r):
    depth=5.33
    # A dark ceiling above the colonnade. First three bays have a second
    # entrance under the terrace. The lowered stair sits inside the footprint.
    box(LENGTH/2,depth/2,53.125,LENGTH,depth+.2,.146,cream)
    for a,b,mat0 in [(0,PORT,bronze),(RIGHT,LENGTH,cream)]:
        box((a+b)/2,depth/2,48.353,b-a,depth,3.919,mat0)
        box((a+b)/2,depth/2,LAND-.047,b-a,depth+.064,.094,deck)
    box((PORT+RIGHT)/2,depth-.999,48.623,RIGHT-PORT,2.515,3.454,tread)
    for j in range(11):
        x=PITCH*j
        if j in (0,10):x+=.162 if j==0 else -.162
        if j!=4:
            box(x,.073,49.997,.394,.409,6.249,iron)
            if j in (1,2,3,5,7,9):
                box(x,-.176,52.717,.204,.109,.239,zincdark)
                box(x,-.223,52.698,.165,.044,.171,window)
        else:
            box(x,depth-.215,51.723,.278,.263,2.768,iron)
        if j==10:continue
        a=j*PITCH+.196;b=(j+1)*PITCH-.196
        x=(a+b)/2
        with frame(0,depth,0):
            recess(x,PITCH,LAND,53.06,.138,bronze,pane[(j*3+1)%9])
            upper_lights(x,.079,LAND,53.04,PITCH,4,chrome if j in (3,4) else iron,.058)
            for z in [LAND+.125,52.56]:box(x,.046,z,PITCH,.113,.1,framebar)
            if j in (3,4,8,9):
                for xx in (x-.133,x+.133):cyl(xx,-.064,51.466,.016,1.343,chrome,7)
            if j not in (3,4) and j>0:
                for col in range(4):
                    X=a+(b-a)*(col+.5)*.25
                    bar(X,.031,51.487,.75,.021,1.141,r.choice(flyers))
                    for yy in (51.052,51.134,51.856):bar(X,.015,yy,r.uniform(.291,.697),.012,.028,paper)
        if j==3:continue
        if j==4:
            a=RIGHT+.13
            box(a-.047,.101,51.605,.169,.184,3.015,iron)
        balcony(a,b,r,j<2)
        if j<3:
            bar(x,-.074,50.197,b-a,.21,.274,bronze)
            z=grade(x)+.126
            for i in range(6):
                width=(b-a)/6;xx=a+width*(i+.5)
                if j==1 and i in (2,3):continue
                z0=48.823 if j<2 else 48.992
                bar(xx,-.062,(z0+50.04)*.5,width-.116,.129,50.04-z0,iron)
                bar(xx,-.123,(z0+50.04)*.5,width-.178,.043,49.953-z0,
                    r.choice(flyers) if j<2 else pane[8])
                if j<2:
                    poster(xx,-.151,49.481,width-.211,.954,r)
                    if z0-z>.193:bar(xx,-.054,(z+z0)*.5,width-.112,.161,z0-z-.096,silver)
            if j==1:
                label('THE  BRASS  PIG',x,-.198,50.185,.364,brass,max_width=3.573,font='Narrow')
                bar(x,-.119,49.226,1.597,.289,1.68,iron)
                for u in [-1,1]:
                    bar(x+u*.359,-.271,49.195,.674,.039,1.647,bronze)
                    bar(x+u*.359,-.295,49.366,.526,.021,1.122,pane[1])
                    bar(x+u*.097,-.333,49.275,.027,.077,.457,brass)
            for i in range(15):
                u=i/15.
                def rope(U):return (a-.173+PITCH*U,.712,52.619-.359*sin(pi*U))
                beam(rope(u),rope((i+1)/15.),.009,iron,5)
                if i%2:
                    X,Y,Z=rope(u)
                    cyl(X,Y,Z-.051,.024,.116,iron,6)
                    sphere(X,Y,Z-.116,.041,.041,.061,paper,6,3)
        else:
            bar((a+b)/2,-.013,LAND-.201,b-a,.111,.311,tread)
            if j in (6,8):
                bar(x,-.028,49.894,2.35,.123,.454,iron)
                for s in range(8):bar(x,-.083,49.69+s*.056,2.322,.062,.022,silver)
            if j in (5,6,7,8,9):
                for s in [-1,1]:
                    beam((a+.51,2.69+1.53*s,53.037),(b-.51,2.69-1.53*s,53.037),.043,paper,6)
    for x in (0,LENGTH):
        box(x,depth/2,51.67,.204,depth,2.82,stonewall[2])
    stairs()
    bar(PITCH*7.5,-.169,52.839,5*PITCH,.244,.529,iron)
    for label0,loc,span0 in [('FORBIDDEN PLANET',8.774,2.026),('THE SCI-FI & CULT ENTERTAINMENT MEGASTORE',6.277,2.38)]:
        label(label0,PITCH*loc,-.301,52.839,.464,paper,max_width=PITCH*span0,font='Sans',outline=.005)
    box(PITCH*7.561,-.315,52.84,.293,.052,.293,wine,pi*.25)

def podium(r):
    with frame(FRONT,START,0,pi/2):
        upper(LENGTH,10,r)
        groundfloor(r)
    # Cut out the west service yard and the external recess to the north.
    contour=[(FRONT,START),(FRONT,END),(4.59,26.89),(4.47,31.23),(-8.46,31.53),
        (-13.38,12.8),(-2.4,11.28),(10.248,10.99),(10.322,4.445),(-15.67,4.65),
        (-15.76,-13.83),(-6.97,-17.66),(10.12,-24.82)]
    for j,(a,b) in enumerate(zip(contour,contour[1:]+contour[:1])):
        if not j:continue
        x,y=a;dx,dy=b[0]-x,b[1]-y
        w=hypot(dx,dy);n=max(1,round(w/5.09))
        with frame(x,y,0,atan2(dy,dx)):
            if j in (1,11,12):
                skin(0,w,45.,53.121,stonewall[4])
                upper(w,n,r,False)
                u=50.413 if j==1 else 49.031
                for k in range(n):
                    X=w*(k+.5)/n;W=w/n-.42
                    bar(X,-.051,(u+52.855)*.5,W,.159,52.855-u,pane[(k+3)%9])
                    upper_lights(X,-.141,u,52.855,W,3,framebar,.053)
                    if j!=1:
                        for l in np.arange(u+.036,50.074,.106):bar(X,-.203,l,W,.136,.057,iron)
            else:
                skin(0,w,45.3,60.035,stonewall[2] if j!=4 else bricks[0])
                for top in [54.211,56.904,59.934]:
                    bar(w/2,-.051,top,w+.16,.167,.38,cream)
                    if top<55:continue
                    for k in range(n):
                        x=(k+.5)*w/n
                        bar(x,-.016,top-1.202,w/n-.625,.077,1.516,pane[(k+j)%9])
                        upper_lights(x,-.081,top-1.966,top-.44,w/n-.625,3,framebar,.053)
                if w>8.:
                    pipe(.286,47.1,60.11,material=lead)
            box(w*.5,0,60.118,w+.134,.218,.318,lead)
    prism(contour,59.843,60.047,felt[3])
    # Plant stair and service equipment sit on the lower wings only.
    for x,y,z,w,d in [(1.217,28.561,63.24,6.123,4.261),(-4.03,-16.299,62.97,5.53,2.582)]:
        box(x,y,(60.014+z)/2,w,d,z-60.014,stonewall[2])
        box(x,y,z,w+.167,d+.161,.087,lead)
        box(x,y-d*.5,z-.971,w*.79,.09,1.33,iron)
        for j in range(11):box(x,y-d*.5-.039,z-.42-j*.107,w*.773,.093,.043,zinc)
    for y in (17.54,20.249,22.97):
        box(5.67,y,60.532,1.395,1.996,.988,lead)
        for v in (-.437,.437):
            cyl(5.67,y+v,61.038,.371,.081,iron,14)
            for j in range(6):box(5.67,y+v,61.097,.756,.027,.021,zinc,j*pi/6)

def make(p,group):
    if p['i']!=PORTAL:return
    r=Random(645314)
    with frame(*p['ctr'],0,p['angle']):
        setgroup(group,'Clifton Heights • Triangle West podium  /  261007873 + 186164176')
        podium(r)
        setgroup(group,'261007866 • Clifton Heights  /  recessed office tower')
        tower(r)
