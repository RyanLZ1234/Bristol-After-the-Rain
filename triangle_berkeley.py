"""South-west approach sightline. Bristol OS 36990633 and returns.
The car park is a sloping series of decks. OSM splits its shop frontages
but DSM measurements continue over both of them and across the access deck.
"""
from north_fabric import *
from north_street import floor_z
from triangle_heights import office,framebar
import kit
GARAGE={36990633,407772616,419934111}
COURT=285346605
patina=m('Catherine / folded panels','3A5352','metal')
spandrel=m('Catherine / fluted cassette','414E57','metal')
redbrick=m('Catherine / Bristol red','8B5042','brick.school')
concrete=colours('West End / spandrel','76675D 776A61 826D61 78695C 72625A 806E67','concrete')
precast=m('West End / precast','A59B87','concrete')
cable=m('West End / guard','324C47','iron')
cap=m('Catherine / roof zinc','394045','metal')
rivets=m('Catherine / blackened aluminium','2F3D3E','metal')
hos=m('Hospice blue','2A6790','paint')
ochre=m('Parking / amber','CB9D43','paint')

def side(a,b,w,z,Z,d,r,n=3):
    """Dark bronze beads fine enough to keep the long glass bands continuous."""
    x=(a+b)/2
    recess(x,w,z,Z,d,rivets,r.choice(office[:5]))
    for j in range(n):
        X=a+j*w/n
        if r.random()<.21:skin(X,X+w/n,z,Z,r.choice(office[3:]),d-.008)
    upper_lights(x,d-.037,z,Z,w,n,rivets,.047)
    for y in (z+.36,Z-.393):bar(x,d-.076,y,w,.059,.029,strap)

def flank(w,bottom,ix,r,front):
    if w<2.61 or ix in (3,6,8,9,10,11):
        skin(0,w,bottom,67.742,redbrick)
        for z in (52.11,56.475,60.756,65.069,67.663):
            bar(w*.5,-.033,z,w+.094,.167,.141,spandrel)
        return
    count=4 if ix==2 else 1 if ix==1 else max(1,round(w/5.68))
    pitch=w/count
    plinth=48.292 if ix in (1,2) else 51.053
    shade=redbrick if ix in (0,4,5,7,13) else deco
    skin(0,w,bottom,plinth,redbrick)
    for j in range(count):
        a=j*pitch;b=a+pitch;x=(a+b)/2
        # Dressed lower colonnade and a low podium vent.
        border=.522 if pitch>4.611 else .312
        for A,B in ((a,a+border),(b-border,b)):
            skin(A,B,plinth,52.199,shade)
            bar((A+B)*.5,-.067,(plinth+52.199)/2,B-A,.237,52.199-plinth,shade)
        side(a+border,b-border,pitch-2*border,plinth,52.199,.282,r)
        if ix in (1,2):
            for zz in np.arange(plinth+.233,52.07,.443):
                bar(a+.274,-.195,zz,.504,.023,.025,coping)
                bar(b-.274,-.195,zz,.504,.023,.025,coping)
            bar(x,-.011,47.071,pitch-.372,.113,1.384,redbrick)
            if j in (0,2):
                bar(x,-.087,47.48,pitch*.612,.071,.907,dark)
                for q in range(9):
                    bar(x,-.141,47.085+q*.091,pitch*.612,.073,.031,strap)
        for z,Z in ((52.418,56.253),(56.857,60.647),(61.096,64.61)):
            gap=.493 if z<61 else .128
            skin(a,a+gap,z,Z,spandrel);skin(b-gap,b,z,Z,spandrel)
            side(a+gap,b-gap,pitch-2*gap,z,Z,.178,r,4 if pitch>5.381 else 3)
            for X in (a+.071,b-.071):
                bar(X,-.13,(z+Z)/2,.159,.509,Z-z+.172,patina)
                if z<61:
                    d=1 if X<x else -1
                    for offset in (.183,.347,.438):
                        bar(X+d*offset,-.084,(z+Z)/2,.088,.398,Z-z+.254,patina)
        if ix==2:
            for t in (-1.,1.):
                box(x+pitch*t*.45,-.091,57.283,.286,.636,9.414,patina)
                bar(x+pitch*t*.464,-.441,57.351,.063,.104,9.17,silver)
    for z,Z in ((52.199,52.418),(56.253,56.857),(60.647,61.096),(64.61,65.052)):
        skin(0,w,z,Z,spandrel)
        bar(w*.5,-.051,(z+Z)/2,w+.083,.206,Z-z,spandrel)
        if z!=56.253:bar(w*.5,-.094,z,w+.097,.299,.092,cap)
    bar(w*.5,-.206,61.047,w+.253,.731,.158,cap)
    # Recessed last floor, light shelf and deep over-sailing roof.
    side(0,w,w,65.052,67.593,.397,r,count*3)
    bar(w*.5,-.314,67.603,w+1.248,1.672,.373,cap)
    box(w*.5,.23,67.756,w,.664,.131,lead)
    if ix in (4,5,7):
        for zz in (55.76,60.192,64.917):
            bar(w/2,-.367,zz,w+.151,.305,.392,spandrel)
    if ix==2:
        for x in (pitch*.5,3.5*pitch):
            for z in (51.9,57.2,63.42):
                beam((x,-.12,z),(x,-.417,z-.172),.037,lead)
                box(x,-.462,z-.156,.338,.261,.112,iron)

def peak(r):
    # A glazed roof with the ridge running east to west. The projecting
    # hip beyond the fourth bay is higher than the flat plate behind it.
    H=72.731;Z=67.82;L=4.733
    for y,s in [(-.149,1),(8.356,-1)]:
        with frame(0,y,0,0 if s>0 else pi):
            face([(-L,0,Z),(L,0,Z),(0,0,H)],office[3])
            for x in np.arange(-4.,4.01,1.0):
                top=H-abs(x)*(H-Z)/L
                box(x,-.039,(Z+top)/2,.062,.117,top-Z,rivets)
            for z in (68.197,68.677,70.119):
                bar(0,-.059,z,2*L*(H-z)/(H-Z),.163,.064,patina)
            for sign in [-1,1]:
                with frame(sign*L/2,-.267,(H+Z)/2,0,sign*atan2(H-Z,L)):
                    box(.311*sign,0,0,hypot(L,H-Z)+.81,.634,.379,spandrel)
    for sign in (1,-1):
        with frame(L*.5*sign,4.11,(H+Z)/2,0,sign*atan2(H-Z,L)):
            span=hypot(L,H-Z)
            box(.331*sign,0,0,span+.873,10.073,.273,cap)
            for v in np.arange(-4.878,4.954,.437):
                box(.341*sign,v,.143,span+.873,.028,.049,lead)
    box(0,4.11,H+.14,.237,10.133,.229,lead)
    cyl(3.623,2.132,71.323,.051,8.732,lead,8,.024)
    for y in (.66,3.48):
        beam((3.62,y,68.),(3.621,2.134,71.94),.014,strap,6)

def court(p,r):
    q=p['parts'][0]
    for k,f in enumerate(q['walls']):
        a,b,x,y,z=f[:5];w=hypot(x-a,y-b)
        with frame(a,b,0,atan2(y-b,x-a)):
            flank(w,min(z,ground(a,b)-.19,ground(x,y)-.19),k,r,k in (1,2,4))
    for tri in q['roof']:face([(x,y,67.727)for x,y,z in tri],felt[0])
    with frame(*p['ctr'],0,p['angle']):
        with frame(-15.938,-12.124,0,-pi/2):peak(r)
        for j in range(9):
            box(6.11+j*.997,4.11,68.219,.948,3.943,1.003,lead)
            for yy in (2.936,4.12,5.285):
                cyl(6.11+j*.997,yy,68.731,.384,.069,strap,12)
        box(12.17,7.84,69.318,8.451,4.819,3.319,redbrick)
        box(12.17,7.84,71.06,8.803,5.134,.168,lead)
        for j in (-1,1):
            for h in np.arange(68.32,70.844,.174):box(12.17,7.84+j*2.431,h,7.57,.084,.091,strap)
    a,b,x,y=q['walls'][5][:4]
    with frame(a,b,0,atan2(y-b,x-a)):
        land=max(floor_z(a,b),floor_z(x,y))+.179
        H=land-gradeAt(3,-1.612)
        if H>.094:
            steps(3,land,4.759,H,max(1,round(H/.161)),1.622)
            for X in (.739,5.261):
                beam((X,-.148,land+.91),(X,-1.677,land-H+.941),.039,iron)
                for Y in (-.148,-1.677):
                    z0=land if Y>-.2 else land-H
                    cyl(X,Y,z0+.421,.03,.966,iron,7)
        bar(3,-.11,land+1.244,3.46,.326,2.67,pane[8])
        upper_lights(3,-.281,land,land+2.535,3.413,4,framebar,.05)
        bar(3,-.648,land+2.677,4.623,1.437,.172,spandrel)
        label('ST CATHERINE’S COURT',3,-1.372,land+2.68,.133,paper,max_width=3.56,font='Sans')

def gradeAt(x,y):
    u,v,_=kit._stack[-1]@Vector((x,y,0))
    return floor_z(u,v)


def beamSlab(a,b,w,h,M,y=0.):
    from north_street import along
    # End elevations are those of the top of the slab.
    along((a[0],a[1],a[2]-h/2),(b[0],b[1],b[2]-h/2),w,h,M)

def garage():
    r=Random(390681)
    setgroup('10  /  Triangle','West End • decks and two shops  /  36990633')
    with frame(-756,150,0,radians(46.335)):
        a,b=-40.61,41.341;step=(b-a)/13
        levels=(45.127,48.067,50.961,53.431,55.906,58.391,60.866,63.353,65.863)
        for j in range(14):
            x=a+j*step
            for y in (-17.796,-9.232,.81,13.393):
                bottom=min(gradeAt(x,y),42.)-.456
                top=66.68 if y<0 else 66.58+(x-b)*.0357
                box(x,y,(top+bottom)/2,.391,.544,top-bottom,precast)
        for j,z in enumerate(levels):
            dz=.0357
            beamSlab((a,-9.011,z),(b,-9.011,z),18.47,.29,precast)
            beamSlab((a,7.082,z-(b-a)*dz),(b,7.082,z),13.828,.28,precast)
            if j==0:continue
            for i in range(13):
                x=a+i*step
                for y,s in [(-18.139,0),(13.921,dz)]:
                    zz=z+(x-b)*s
                    if j==1 and y<0 and (i<6 or i>9):continue
                    beamSlab((x,y,zz+.864),(x+step,y,zz+step*s+.864),.377,1.034,r.choice(concrete))
                    beamSlab((x,y,zz+.926),(x+step,y,zz+step*s+.926),.436,.08,precast)
                    beam((x,y,zz+1.12),(x+step,y,zz+step*s+1.12),.023,cable)
                if i in (3,7,10) and j!=8:
                    beam((x,-17.5,z+.872),(x+step,-17.5,z+2.296),.073,iron,6)
                    beam((x,-17.5,z+2.296),(x+step,-17.5,z+.872),.073,iron,6)
            for x in (a,b):
                for lo,hi in ((-18.207,-10.093),(-10.093,-4.193),(-4.193,.133),(.133,13.963)):
                    if j==2 and x==b and lo<-4 and hi>-10:continue
                    box(x,(lo+hi)*.5,z+.316,.36,hi-lo,1.039,r.choice(concrete))
                    box(x,(lo+hi)*.5,z+.858,.44,hi-lo,.083,precast)
        # Skylit stair volume above the split decks.
        box(6.24,-2.224,57.139,9.416,5.062,29.84,basecourse)
        for d in range(7):box(6.24,-4.784,68.07+d*.476,8.972,.115,.167,strap)
        for y in (-4.798,.363):box(6.24,y,71.934,9.521,.176,.252,lead)
        box(6.24,-2.223,72.053,9.708,5.243,.176,lead)
        for x in (-38.66,32.986):
            box(x,-16.058,55.312,3.133,4.521,24.693,redbrick)
            box(x,-16.058,67.626,3.528,4.992,.198,cap)
        for X,Y,col,txt in [(-35.09,-2.02,iron,'MICKLEBURGH'),(22.24,41.31,hos,'St Peter’s Hospice')]:
            with frame(X,-18.27,0):
                w=Y-X;n=round(w/3.65)
                bar(w/2,0.,45.268,w,.26,7.6,basecourse)
                bar(w/2,-.219,48.281,w,.253,.764,col)
                label(txt,w/2,-.371,48.246,.573,paper,max_width=w*.86,font='Sans')
                for j in range(n):
                    x=(j+.5)*w/n
                    z=gradeAt(x,-.242)
                    bar(x,-.163,(47.88+z)*.5,w/n-.25,.087,47.88-z,pane[j%5])
                    upper_lights(x,-.246,z,47.893,w/n-.246,3,col,.064)

def bridge():
    # Measured upper route. A parked vehicle, not traffic, is represented
    # by the existing street meshes. Keep the two roads clear below.
    setgroup('10  /  Triangle','Berkeley Place  /  service bridge 36990617')
    pts=np.array([[-680.316,144.133,50.663],[-686.521,149.907,50.724],
                  [-705.925,167.97,50.988],[-711.133,173.441,50.907],
                  [-714.342,176.606,50.953],[-715.541,177.343,50.962],
                  [-716.602,177.401,50.963],[-717.763,176.874,50.968],[-722.481,174.699,50.97]])
    delta=np.diff(pts,axis=0)
    S=np.r_[0,np.cumsum(np.linalg.norm(delta[:,:2],axis=1))]
    v=delta[:,:2]/np.diff(S)[:,None]
    n=v[:,::-1]*[1.,-1.]
    n0=np.vstack((n[0],n))
    n1=np.vstack((n,n[-1]))
    N=(n0+n1)/(1+(n0*n1).sum(axis=1))[:,None]
    def fascia(t,w,h,off,material):
        vertices=[]
        for p,d in zip(pts,N):
            for y,x in [(-w*.5,-h),(w*.5,-h),(w*.5,0),(-w*.5,0)]:
                vertices.append((*list(p[:2]+(t+y)*d),p[2]+x+off))
        f=[]
        for i in range(len(pts)-1):
            for j in range(4):
                k=(j+1)%4;m=i*4
                f.append((m+j,m+k,m+4+k,m+4+j))
        f.extend([(3,2,1,0),tuple(range(len(vertices)-4,len(vertices)))])
        mesh(vertices,[tuple(reversed(a)) for a in f],material)
    ww=2.523
    fascia(0.,ww*2,.339,.013,precast)
    fascia(0.,ww*2-.493,.046,.058,m('West End / approach','4C4A44','asphalt'))
    for side0 in [-1,1]:
        fascia(side0*1.557,.519,.569,-.302,concrete[3])
        fascia(side0*(ww-.107),.311,.325,.281,precast)
        for H in (.422,.742,1.027,1.296):
            fascia(side0*(ww-.074),.074,.047,H,cable)
        for i,(a,b) in enumerate(zip(pts,pts[1:])):
            length=S[i+1]-S[i]
            for d in np.linspace(0,1,max(1,round(length/.141)),endpoint=False):
                x,y,z=a+d*(b-a)
                x,y=np.array([x,y])+side0*(ww-.074)*(N[i]+d*(N[i+1]-N[i]))
                bar(x,y,z+.774,.044,.042,1.053,cable)
    for station in (8.633,33.928,43.261,49.41):
        j=np.searchsorted(S,station)-1
        t=(station-S[j])/(S[j+1]-S[j])
        a,b,h=pts[j]+(pts[j+1]-pts[j])*t
        yaw=atan2(v[j,1],v[j,0])
        with frame(a,b,h,yaw):
            box(0,0,-.839,1.082,4.161,.647,precast)
            for y in (-1.31,1.31):
                z=gradeAt(0,y)-h-.465
                if z<-.7:
                    box(0,y,(z-.668)/2,.663,.657,-z-.664,precast)
                    box(0,y,z+.386,1.11,1.076,.772,concrete[2])
    from north_street import road
    for x,y,yaw in [(-689.29,149.465,1.37),(-703.619,163.01,1.38)]:
        if road(x,y):continue
        h=floor_z(x,y)
        with frame(x,y,h,yaw):
            cyl(0,0,1.632,.046,3.369,zinc,8)
            for side0 in (0,pi):
                with frame(0,0,0,side0):
                    box(-.301,0,2.852,.654,.057,.706,white)
                    box(-.297,-.031,2.864,.537,.026,.544,navy())
                    label('P',-.297,-.051,2.86,.512,paper,font='Sans')
def navy():return m('Parking / royal blue','234D8A','paint')
