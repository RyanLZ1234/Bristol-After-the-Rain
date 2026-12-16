"""H H Wills: old laboratory facing Royal Fort and the stair towers.
Based on street- and garden-side photographs, 1920s divisions and DSM steps.
"""
from north_fabric import *
from north_royal import Ashlar
from north_gothic import cusp
buff=m('Oatley / pale buff','CBB998','stone.ashlar')
band=m('Oatley / dressed stone','C9B38F','stone.bath')
dirty=m('Oatley / older parapet','A59477','stone.soiled')
chamfer=m('Oatley / carved Bath','C2AB87','stone.bath')
rims=m('Oatley / weathered drips','96866E','stone.coping')
coat=m('Red heraldry','853A2C','paint')
stiles=m('Laboratory / small panes','676661','iron')
stained=colours('Laboratory / steel lights','525961 45494C 555756 4B4543 4D5151 313B40 495158 606164 423F3E 3B4041','window')

def steel(W,x,w,z,h,r,lights,divisions=1,rise=0.,courses=5,bar=.089):
    # Nearly full-height multi-paned laboratory windows. Concave returns
    # create a hard edge of shade under each head at oblique viewpoints.
    W.open(x,w,z,h,r.choice(stained),.265,arch=rise,pointed=.21,trim=band)
    pitch=w/lights
    for j in range(lights):
        xx=x+(j+.5-lights/2)*pitch
        skin(xx-pitch*.5+.028,xx+pitch*.5-.028,z+.018,h-.028,r.choice(stained),.246)
        if rise:
            arch_fill(xx,.093,h-.064,pitch*.461,pitch*.52,r.choice(stained),12,.16)
            mould(xx,.052,h-.061,pitch*.459,pitch*.518,.092,.217,band,14,.237)
            for a in (-1,1):mould(xx+a*pitch*.23,.024,h-.044,pitch*.171,pitch*.247,.049,.121,chamfer,12,.139)
        # Two vertical glazing bars in each light.
        for a in np.linspace(-.19,.19,2):barre(xx+a*pitch,.215,z,h,.016,.028,stiles)
        for a in range(1,courses*(divisions+1)):
            if a%courses==0:continue
            u=z+(h-z)*a/(courses*(divisions+1))
            box(xx,.214,u,pitch,.039,.017,stiles)
    for j in range(lights+1):
        xx=x+(j-lights/2)*pitch
        barre(xx,.096,z-.04,h+.05,bar,.357,band)
        barre(xx,-.091,z-.04,h+.05,bar*.54,.081,chamfer)
    for j in range(1,divisions+1):
        barz=z+(h-z)*j/(divisions+1)
        box(x,.072,barz,w,.377,.118,band)
        box(x,-.124,barz-.027,w+.048,.107,.086,chamfer)
    for u in (z-.071,h+.025 if not rise else z-.219):
        box(x,-.044,u,w+.207,.448,.143,band)
    if rise:
        mould(x,.037,h,w*.5,rise,.177,.391,band,20,.231)
        mould(x,-.052,h,w*.5+.151,rise+.157,.068,.417,chamfer,20,.211)
        for signed in (-1,1):
            u=x+signed*w*.157
            cup=w*.153
            arch_fill(u,.059,h+rise*.496,cup,cup,r.choice(stained))
            mould(u,.018,h+rise*.494,cup,cup,.045,.162,band,14)
        cusp(x,-.087,h+rise*.581,w*.112,.045,band)
def barre(x,y,z,Z,w,d,m):
    if Z>z:bar(x,y,(z+Z)/2,w,d,Z-z,m)
def escutcheon(x,y,z,w):
    v=[(-.5,.511),(-.424,-.19),(-.311,-.371),(0,-.555),(.311,-.371),(.424,-.19),(.5,.511)]
    prism0=[(x+u*w,y,z+t*w)for u,t in v]
    face(prism0,coat)
    for a,b in zip(prism0,prism0[1:]+prism0[:1]):beam(a,b,.026,gold,7)
    bar(x,y-.017,z+.074,w*.781,.027,.047,gold)
    for u,v in ((-.201,.281),(.201,.281),(0,-.162)):
        sphere(x+w*u,y-.019,z+v*w,w*.113,.027,w*.109,gold,9,6)
def entry(W,x):
    z=78.603;h=81.546
    W.open(x,2.24,z,h,oak,.423,arch=1.129,trim=band)
    arch_fill(x,.343,h,1.122,1.129,stained[0],20)
    for j in range(1,7):
        u=x+(j/7-.50)*2.216
        barre(u,.313,h,h+sqrt(max(0,1.102**2-(u-x)**2)),.037,.06,stiles)
    bar(x,.312,h+.429,2.035,.062,.044,stiles)
    for lane in (-1,1):
        X=x+.548*lane
        bar(X,.344,(z+h)/2,1.076,.144,h-z,oak)
        for j in range(2):
            for l in range(3):
                u=X+(j-.5)*.484;v=z+.531+.919*l
                bar(u,.259,v,.453,.066,.86,strap)
                bar(u,.224,v,.393,.053,.787,oak)
        bar(x+.113*lane,.161,z+1.252,.039,.048,.433,brass)
        column(x+1.611*lane,-.431,z-.134,4.592,.26,band)
        pier(x+1.831*lane,.012,z-.2,4.634,.528,buff,chamfer)
        for j in (-1,1):
            beam((x+1.611*lane+.235*j,-.842,z+4.183),(x+1.611*lane+.235*j,-.632,z+4.183),.096,chamfer,12)
        box(x+lane*2.166,-.517,z+1.596,.072,1.07,.483,blue)
    for j in range(3):mould(x,-.133-j*.031,h,1.121+.094*j,1.131+.102*j,.116,.318+.109*j,chamfer if j else band,22)
    for y,u,t,d in [(-.261,83.117,.227,.872),(-.295,83.311,.168,1.063),(-.428,83.484,.111,1.231)]:bar(x,y,u,4.724,d,t,band if u<83.32 else rims)
    label('H H WILLS  •  PHYSICS LABORATORY',x,-.833,83.278,.125,iron,0,3.996,'Roman')
    steps(x,z,4.64,.772,6,1.723)
    for s in (-1,1):
        box(x+s*2.341,-.844,78.155,.336,1.886,1.173,buff)
        box(x+s*2.345,-.842,78.735,.391,1.969,.144,rims)


def courses(w,z=78.317):
    for h,d,t,mat0 in [(z,.267,.394,dirty),(z+.27,.417,.103,rims),(94.417,.132,.128,chamfer),(94.597,.311,.188,band),(94.744,.486,.098,rims),(104.974,.297,.171,band),(105.138,.451,.16,chamfer),(105.253,.573,.087,rims)]:
        bar(w/2,-d*.227,h,w+.134,d,t,mat0)
def lab_bay(W,x,w,z,r,upper=False,door=False):
    # Three stone-headed registers and two stages to the parapet.
    for j,(a,b) in enumerate([(79.291,83.014),(84.071,88.198),(89.428,93.441),(95.412,98.391),(99.683,102.688)]):
        if a<z+.019:continue
        if j==0 and door:
            entry(W,x);continue
        steel(W,x,w,a,b,r,3,1 if j<4 else 0,1.493 if j==4 else 0.,4 if j<4 else 10,.112)
        for sign in (-1,1):barre(x+sign*w*.514,-.133,a-.283,b+.09,.127,.253,band)
        if j in (1,2) and not upper:
            for u in (-.573,.573):
                for v in (-.063,0,.063):
                    bar(x+u+v,-.032,a-.634,.034,.069,.263,dirty)
    if door:escutcheon(x,-.094,88.936,.573)
    for sign in (-1,1):
        if z<93.527:barre(x+sign*w*.167,-.044,max(z,79.32),93.418,.081,.101,band)

def tower(k,w,z,e,r):
    W=Ashlar(w,z,e,buff)
    if k==7:
        for j in range(3):lab_bay(W,w*(j+.5)/3,2.463,z,r,False,j==1)
        for j in range(4):
            x=w*j/3
            bar(x,-.113,91.96,.438,.523,26.992,band)
            bar(x,-.371,96.29,.253,.202,18.073,chamfer)
            for h in (94.761,105.246):
                box(x,-.451,h,.63,.759,.361,dirty)
                box(x,-.474,h+.126,.83,.972,.167,chamfer)
                sphere(x,-.914,h-.077,.195,.31,.169,band,9,5)
        courses(w,78.669)
    elif k in (12,16,20):
        lab_bay(W,w*.5,min(2.461,w-.407),z,r)
        courses(w,78.662)
    elif k==3:
        for j in range(3):lab_bay(W,w*(j+.5)/3,2.652,z,r,True)
        for h in (94.528,104.981,105.127):bar(w/2,-.142,h,w+.061,.571,.217,chamfer)
    elif k==1:
        for u in [w*.328,w*.5,w*.672]:lab_bay(W,u,2.154,z,r,True)
        bar(w/2,-.149,105.176,w+.091,.487,.327,chamfer)
    elif k in (4,5,9,10,0):
        for a in (81.969,86.582,91.227):
            # The right hand stair bays are blind on the original south elevation.
            if k==9 or a<z+.1:continue
            steel(W,w*(.637 if k==5 else .473),.946,a,a+1.259,r,2,0,0,4,.082)
        for h,d in [(78.211,.326),(80.521,.376),(80.674,.427),(98.804,.367)]:
            bar(w/2,-d*.173,h,w+.147,d,.145,rims if h==80.674 else chamfer)
    W.finish()
def turret(x,y,r,flag=False):
    # The rectangular piers are part of the footprint below the attic.
    # A separate eight-sided lantern, with a splayed base, rises above.
    n=8;turn=pi/n
    with frame(x,y,0,turn):
        cyl(0,0,98.768,2.404,.946,dirty,n,2.272)
        cyl(0,0,103.494,2.272,8.758,buff,n)
        for z,d,h,mt in ((99.537,2.334,.119,band),(100.349,2.356,.122,rims),(107.343,2.342,.331,band),(107.527,2.451,.142,rims),(107.709,2.357,.291,chamfer)):
            cyl(0,0,z,d,h,mt,n)
    for j in range(8):
        a=tau*j/8
        with frame(x,y,0,a):
            box(0,-1.982,108.162,1.083,.32,.921,buff)
            box(0,-1.986,108.709,1.152,.375,.179,band)
            if j%2==0:
                for h in (101.439,104.964):
                    bar(0,-2.102,h,.277,.079,1.116,dirty)
                    bar(0,-2.15,h,.18,.027,.923,stained[2])
                    for m0 in np.arange(-.331,.391,.162):bar(0,-2.171,h+m0,.194,.041,.019,zinc)
    if flag:
        cyl(0,0,111.331,.041,7.573,silver,9,.026)
        sphere(0,0,115.121,.058,.058,.079,brass)
def turret_wall(u,v,w,a):
    with frame(u,v,0,a):
        n=3
        box(w/2,-.084,106.443,w+.156,.469,.171,rims)
        for j in range(n+1):
            x=w*j/n
            bar(x,-.086,106.703,w/n*.638,.487,.843,band)
            bar(x,-.119,107.137,w/n*.638+.111,.612,.133,dirty)
            box(x,-.307,106.331,.457,.579,1.939,band)
            for t in [107.344,107.479]:box(x,-.31,t,.61,.703,.111,chamfer)
            cyl(x,-.316,107.749,.238,.482,dirty,6,.084)
            sphere(x,-.311,108.035,.095,.094,.149,band)
            for h in (101.51,105.68,107.37):
                bar(x,-.231,h,.679,.577,.132,chamfer)
def ornaments():
    r=Random(6253)
    for x,y,w,a in [(-6.391,-47.279,11.029,0),(8.691,-43.296,10.683,pi/2),(5.054,-29.116,11.44,pi),(-11.03,-32.614,10.645,-pi/2)]:
        turret_wall(x,y,w,a)
    top=[(-10.97,-42.086),(-6.024,-47.11),(4.211,-47.14),(8.541,-43.024),(8.56,-32.928),(4.797,-29.136),(-6.781,-29.146),(-10.97,-32.418)]
    prism(top,105.743,106.411,roofing[0])
    for j in (0,2,4,6):
        a,b=top[j];u,v=top[j+1]
        face([(a,b,98.73),(u,v,98.73),(u,v,105.929),(a,b,105.929)],buff)
    for i,(x,y) in enumerate([(-8.502,-45.67),(6.672,-45.684),(-8.529,-31.117),(6.606,-31.371)]):
        turret(x,y,r,i in (0,1))


def historic_wing(w,z,e,r,i,k):
    # Original ashlar frame with two storeys of steel casements set behind
    # a giant pilaster order. Later roof structures are recessed above.
    W=Ashlar(w,z,e,buff)
    if w>2.661 and z<86.8:
        pitch=w-.45
        x=w/2
        if 78.949>z:
            steel(W,x,pitch,78.946,89.066,r,4,5,0.,5,.084)
            for j in (-1,1):
                u=x+j*w*.197
                for h in (90.306,):
                    beam((u,.011,h),(u,-.151,h),.277,band,12,.208)
                    cusp(u,-.158,h,.136,.026,dirty)
        if i==8:
            for k0 in (92.812,96.409):steel(W,x,pitch,k0,k0+2.327,r,4,1,0.,3,.078)
            for t in (92.383,95.59,99.32):bar(x,-.081,t,w+.133,.262,.117,rims)
    elif 1.68<w<2.34:
        for s in (-1,1):barre(w/2+s*.629,-.019,78.84,88.465,.118,.184,band)
        for u in np.linspace(-.46,.46,9):barre(w/2+u,-.043,78.932,88.535,.057,.078,band)
        for h,d,H in [(78.651,.323,.471),(78.929,.454,.189),(88.52,.217,.153),(88.728,.326,.228),(88.966,.52,.221)]:
            bar(w/2,-d*.227,h,w+.041,d,H,chamfer)
        box(w/2,-.071,90.694,.755,.286,1.222,band)
        for u in np.linspace(-.238,.238,5):
            with frame(w/2+u,-.193,90.627,0,-.164*u):
                barre(0,-.035,-.426,.496,.054,.121,dirty)
    W.finish()
    for t,d,H in [(78.281,.21,.396),(89.274,.271,.236),(89.483,.313,.108),(91.363,.258,.106),(91.623,.411,.206),(91.792,.51,.117)]:
        bar(w/2,-d*.208,t,w+.119,d,H,rims if t in (78.281,91.792) else band)
    if w>1.09:
        for u in np.linspace(.153,w-.153,max(1,round(w/1.064))):
            box(u,-.254,91.497,.201,.387,.241,dirty)
            sphere(u,-.424,91.429,.091,.16,.087,chamfer,9,5)
