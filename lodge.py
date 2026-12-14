"""17–31 Park Street. Independent, metre-scale batches for later hand edits.
Coordinates in Park Street frontage axes. Roof levels in this file are AOD.
See checks/lodge-grid.csv, 1 m last-return DSM and building register 1282205.
"""
from kit import *
from terrace import M, sash, panel, SILL,TRIM,KERB,IVORY,LEAD,INK,IRON,BRASS,SOOT,GLAZES, WHITE,DEEP
from random import Random
GROUP='03A  /  Freemasons’ Hall  ·  217601549'
def group(title):setgroup(GROUP,'17–31  |  '+title)
patinas=[mat('Hall / copper • '+c,c,'verdigris') for c in ('74A18D','83AA96','85AA93','70A38A','78A28B','74A291','80AA91')]
seam=mat('Hall / folded seams','406653','verdigris')
exposed=mat('Hall / abraded folds','977C52','metal')
lichen=mat('Hall / south slope deposits','84935C','verdigris')
dark=mat('Hall / weathered valley','3E504A','metal')
mortar=mat('Hall / darkened fine joint','756A51','trim')
lead=mat('Hall / roof apron','737675','metal')
wet=mat('Hall / blackened drip edge','474135','trim')
stone=mat('Hall / honey limestone','CDB894','stone.repointed')
def line(a,b,r,m,n=6):beam(a,b,r,m,n)
def copper_roof():
    rnd=Random(217601549)
    group('01  /  recessed upper storey')
    # The outer strip is the masonry parapet, including the back service terrace.
    outline=[(-6.25,3.57)]+[(-3.74+2.51*cos(radians(t)),3.57+2.51*sin(radians(t))) for t in range(190,271,10)]+[(27.94,1.06),(27.94,13.73),(20.02,13.73),(20.02,23.49),(-6.25,23.49)]
    prism(outline,32.18,34.58,dark)
    for a,b in zip(outline,outline[1:]+outline[:1]):
        L=dist(a,b);theta=atan2(b[1]-a[1],b[0]-a[0])
        with frame(*a,0,theta):
            for j in range(max(1,round(L/.535))):
                n=max(1,round(L/.535));x=(j+.5)*L/n
                box(x,-.022,33.43,L/n-.008,.05,2.17,rnd.choice(patinas))
                box(x+L/n/2,-.048,33.5,.022,.045,2.14,seam)
            for z,r,m in [(32.56,.046,dark),(34.43,.065,seam),(34.535,.085,dark)]:
                box(L/2,-.058,z,L+.015,r*2,r,m)
            if L>8:
                for j in range(2,int(L)-1,3):
                    box(j,-.062,33.55,.77,.062,.89,dark)
                    for n in range(10):box(j,-.109,33.19+.079*n,.689,.051,.023,seam)
    group('02  /  standing seam hips & radiating corner')
    def point(a,b,t):return tuple((1-t)*x+t*y for x,y in zip(a,b))
    def plate(v,m):
        if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(v,v[1:]+v[:1]))<0:v=v[::-1]
        face(v,m)
    def fold(a,b,c,d,pitch=.53,stagger=False):
        n=max(1,round(max(dist(a,b),dist(c,d))/pitch))
        for j in range(n):
            l,r=point(a,b,j/n),point(a,b,(j+1)/n)
            u,v=point(c,d,j/n),point(c,d,(j+1)/n)
            k=max(1,round(max(dist(l,u),dist(r,v))/1.55)) if stagger else 1
            cuts=[0]+[(i+(.23 if j%2 else -.23))/k for i in range(1,k)]+[1]
            for lo,hi in zip(cuts,cuts[1:]):
                s,t=point(l,u,lo),point(r,v,lo)
                pigment=rnd.choice(patinas)
                if 12.46<s[0]<19.218 and 3.087<s[1]<8.481 and rnd.random()<.424:pigment=lichen
                plate([s,t,point(r,v,hi),point(l,u,hi)],pigment)
                if lo:
                    line(s,t,.018,seam,6)
                    # A short warm scar on the return lip at occasional end laps.
                    if rnd.random()<.25:line(point(s,t,.03),point(s,t,.271),.0203,exposed,6)
                if rnd.random()<.53:
                    p=point(l,u,.64*lo+.36*hi)
                    q=point(l,u,.62*lo+.38*hi)
                    line(p,q,.029,dark)
            line(l,u,.022,seam)
        for x,y in [(b,d),(a,b),(c,d)]:line(x,y,.027,seam)
    # Front and side eaves rise by about 1 m, with a smooth radiused meeting.
    A=(-3.74,1.06,34.55);B=(28.,1.06,34.55)
    C=(-3.74,3.42,35.55);D=(28.,3.42,35.55)
    fold(A,B,C,D)
    # Each verge follows all three changes of pitch on the main roof.
    side=[(3.57,3.42,35.55),(8.91,8.27,35.75),(15.18,13.77,35.92),(23.49,21.22,35.55)]
    for (u,v,z),(i,j,k) in zip(side,side[1:]):
        fold((-6.25,u,34.55),(-6.25,i,34.55),(-3.74,v,z),(-3.74,j,k))
    def curve(t,r,z):return (-3.74+r*cos(t),3.57+r*sin(t),z)
    for j in range(10):
        a=pi+pi*.05*j;b=a+pi*.05
        u,v=curve(a,2.51,34.55),curve(b,2.51,34.55)
        plate([u,v,C],rnd.choice(patinas))
        line(u,C,.019,seam);line(u,v,.032,seam)
    fold((-6.25,23.49,34.55),(20.02,23.49,34.55),(-3.74,21.22,35.55),(20.02,21.22,35.55))
    fold(C,D,(-3.74,8.27,35.75),(28.,8.27,35.75),.64,True)
    fold((-3.74,8.27,35.75),(28.,8.27,35.75),(-3.74,13.77,35.92),(28.,13.77,35.92),.64,True)
    fold((-3.74,13.77,35.92),(20.02,13.77,35.92),(-3.74,21.22,35.55),(20.02,21.22,35.55),.61,True)
    for v in [[B,D,(28.,8.27,35.75),(28.,13.77,35.92)],[(28.,13.77,35.92),(20.02,13.77,35.92)],
              [(20.02,13.77,35.92),(20.02,21.22,35.55),(20.02,23.49,34.55)]]:
        for a,b in zip(v,v[1:]):
            line(a,b,.053,dark)
            n=max(1,round(dist(a,b)/.555))
            for k in range(n):
                u,w=point(a,b,k/n),point(a,b,(k+1)/n)
                face([(*u[:2],34.5),(*w[:2],34.5),w,u],rnd.choice(patinas))
                line((*u[:2],34.5),u,.021,seam)
    # Higher grey deck. Its diagonal return, vents and three dark panel strips
    # are visually inferred. The height variation is constrained by the EA grid.
    group('03  /  asymmetric service deck')
    def elevation(y):return 36.37-.042*(y-8.27)
    plan=[(2.72,8.34),(20.15,8.34),(20.15,21.43),(-3.65,21.43),(2.72,14.93)]
    edge=[(x,y,elevation(y)) for x,y in plan]
    plate(edge,lead)
    for a,b in zip(edge,edge[1:]+edge[:1]):
        face([(*a[:2],35.31),(*b[:2],35.31),b,a],dark)
        line(a,b,.043,dark)
    # The grey covering has transverse seams, terminating at the mitred end.
    for j in range(40):
        x=-3.58+j*.596
        y=max(8.34,14.93+(2.72-x)*1.02) if x<2.72 else 8.34
        line((x,y,elevation(y)+.007),(x,21.43,elevation(21.43)+.007),.022,wet)
        for k in range(4):
            v=10.415+k*2.79+.516*(j%2)
            if v>y and j<39:line((x,v,elevation(v)+.006),(x+.596,v,elevation(v)+.006),.012,dark)
    for x,y in [(4.86,12.6),(10.71,10.19)]:
        h=elevation(y)
        box(x,y,h+.04,1.18,1.11,.21,dark)
        box(x,y,h+.17,.962,.919,.071,GLAZES[2])
        for d in [-.5,.5]:
            box(x+d,y,h+.221,.055,1.05,.097,lead)
            box(x,y+d,h+.221,1.05,.055,.097,lead)
    box(16.18,7.131,36.63,6.045,2.81,2.08,patinas[1])
    box(16.18,7.131,37.694,6.17,2.94,.141,seam)
    for j in range(12):
        x=13.34+j*.516
        box(x,7.131,37.779,.503,2.86,.046,rnd.choice(patinas))
        box(x,5.718,36.65,.037,.074,2.066,seam)
        box(x,8.55,36.86,.046,.067,1.62,seam)
    for j in range(9):box(16.08,5.675,36.42+j*.093,2.67,.112,.046,dark)
    group('04  /  six glazed strips in three pairs')
    for bank in range(3):
        for row in range(2):
            x=8.52+bank*4.192+row*1.752
            for j in range(10):
                y=12.331+.813*j
                with frame(x,y,elevation(y)+.096,0,0,-.042):
                    box(0,0,0,1.728,.807,.135,dark)
                    box(0,0,.072,1.701,.774,.029,M(rnd.choice(['314461','314058','334453']),'metal'))
                    for a in range(1,6):
                        box((a-3)*.284,0,.088,.006,.768,.004,lead)
                    box(0,.392,.09,1.73,.024,.037,lead)
                    box(.861,0,.09,.024,.81,.037,lead)
    group('05  /  roof safety rails and drainage')
    for a,b in [((.05,.13),(28.2,.13)),((-7.49,5.56),(-7.49,23.88)),((-5.96,26.05),(20.23,26.16))]:
        n=round(dist(a,b)/1.74)
        for j in range(n+1):
            x,y=point(a,b,j/n)
            cyl(x,y,33.001,.023,.833,IRON,8)
            cyl(x,y,32.697,.063,.126,LEAD,8)
        for h in (32.97,33.41):line((*a,h),(*b,h),.024,IRON,8)

def wing(w,h,side=False):
    r=Random(602+side)
    group('08  /  St George’s Road' if side else '07  /  Park Street and No.31')
    # Central applied mouldings are shallow and broken at the later uphill block.
    for z,depth,H,m in [(1.82,.088,.094,SILL),(1.93,.175,.112,TRIM),
                   (6.56,.05,.091,SILL),(6.725,.12,.17,TRIM),(6.853,.209,.079,wet),
                   (6.93,.223,.09,SILL),(7.04,.24,.134,TRIM),(7.204,.11,.17,SILL),
                   (h-.818,.09,.058,TRIM),(h-.756,.14,.041,wet),(h-.667,.235,.129,TRIM),
                   (h-.582,.264,.055,SOOT),(h-.507,.317,.094,TRIM),(h-.299,.066,.347,stone),
                   (h-.077,.187,.104,SILL),(h-.011,.201,.038,LEAD)]:
        a,b=(0,19.86) if not side and z<2 else (0,w)
        box((a+b)/2,-depth/2,z,b-a,depth,H,m)
    def recess(x,z,W,H,back=stone):
        panel(x,-.041,z,W,H,back)
        for s in [-1,1]:
            box(x+s*(W/2+.036),-.067,z,.072,.08,H+.149,SILL)
            box(x,-.05,z+s*(H/2+.04),W,.091,.079,TRIM)
        box(x,-.103,z-H/2-.074,W+.144,.028,.021,mortar)
    if side:
        xs=[2.46+i*3.39 for i in range(5)]
        bars=[(9.24,15.99)]
        box(w/2,-.637,.41,w,1.29,1.23,KERB)
        box(w/2,-.62,1.078,w+.08,1.44,.18,SILL)
        fence(0,w,-1.276,1.171)
        ends=[.268,1.034,w-.258,w-.987]
    else:
        xs=[.95,3.76,6.57,9.38,12.19,15.,17.81,21.32,24.18,26.99]
        bars=[(3.76,7.61),(9.38,1.893),(15.,7.59)]
        ends=[.079,18.93,19.63,20.23,w-.34]
        for x in (21.32,24.18,26.99):recess(x,9.16,1.481,1.36)
        box(24.24,-.072,2.265,8.6,.163,.11,TRIM)
        box(19.63,-.051,5.68,.326,.114,11.81,stone)
    for x,l in bars:recess(x,5.854,l,.891)
    for x in ends:
        box(x,-.074,(h+6.51)/2,.463,.181,h-7.709,stone)
        box(x,-.149,h-.955,.517,.183,.226,SILL)
    for j,x in enumerate(xs):
        if j==7:
            z=1.24
            box(x,-.078,z+2,1.888,.161,4.467,SOOT)
            box(x,-.176,z+1.425,1.49,.065,3.066,INK)
            for a in [-1,1]:
                box(x+.891*a,-.17,z+2.12,.19,.188,4.252,TRIM)
                for k in range(4):
                    box(x+.338*a,-.207,z+.398+k*.68,.619,.044,.62,M('4B3025'))
                    box(x+.338*a,-.238,z+.398+k*.68,.507,.036,.506,M('36241C'))
            box(x,-.17,z+3.166,1.665,.206,.512,TRIM)
            box(x,-.19,z+3.816,1.639,.105,.807,DEEP)
            for k in range(7):box(x+(k-3)*.199,-.254,z+3.818,.023,.042,.798,IRON)
            box(x,-.195,z+4.322,2.149,.278,.175,TRIM)
            sphere(x,-.28,z+3.16,.302,.06,.159,SILL,18)
            label('31',x,-.345,z+3.166,.202,INK,font='Roman')
            box(x,-.301,z-.081,1.98,.814,.204,KERB)
            box(x+1.16,-.248,2.73,.46,.211,.51,M('B5BA39'))
            box(x+1.16,-.369,2.76,.393,.041,.33,M('187A62'))
            label('AED',x+1.16,-.405,2.76,.139,WHITE,font='Sans')
            continue
        if side or j<7:
            sash(x,7.875,1.24,2.084,r,IVORY,1)
        b=2.013 if side or j<7 else 2.328
        sash(x,b,1.456,2.709 if j<7 else 2.558,r,IVORY,1)
        for a in [-1,1]:
            box(x+.872*a,-.165,b+1.369,.065,.061,2.859,TRIM)
            box(x+.82*a,-.191,b+2.664,.222,.141,.198,SILL)
        box(x,-.192,b+2.944,2.041,.211,.091,SILL)
        if j in (1,2):
            for col in range(3):
                for row in range(5):
                    X=x+(col-1)*.421;Z=b+.31+row*.503
                    for a in [-1,1]:
                        line((X-.16,-.049,Z+a*.189),(X+.16,-.049,Z-a*.189),.009,IVORY,5)
                    sphere(X,-.051,Z,.055,.014,.063,IVORY,7,4)

def fence(a,b,y,bottom):
    n=max(1,round((b-a)/.156))
    for j in range(n+1):
        x=a+j*(b-a)/n
        cyl(x,y,bottom+.493,.022 if j%5 else .032,.993,IRON,8)
        cyl(x,y,bottom+1.021,.046,.098,BRASS,8,.012)
        cyl(x,y,bottom+.973,.048,.031,IRON,8)
    box((a+b)/2,y,bottom+.852,b-a,.061,.049,IRON)

def ring(inner,outer,z0,z1,m,lo=-232,hi=-23,n=72):
    # Stepped annular section, including both reveals.
    vs=[];fs=[]
    for i in range(n+1):
        a=radians(lo+(hi-lo)*i/n)
        for rad,z in [(inner,z0),(outer,z0),(outer,z1),(inner,z1)]:
            vs.append((rad*cos(a),rad*sin(a),z))
        if i:
            t=(i-1)*4
            for j in range(4):
                a=t+j;b=t+(j+1)%4
                fs.append((a,b,b+4,a+4))
    mesh(vs,fs+[(0,1,2,3),(-1+len(vs),len(vs)-2,len(vs)-3,len(vs)-4)],m)
def order(x,y,b,cap):
    # Temple of the Winds. A double whorl of pointed, gently curled leaf tips.
    with frame(x,y,b):
        H=cap-b
        for z,R,h,m in [(.094,.487,.194,SILL),(.211,.453,.082,TRIM),(.285,.396,.083,SILL),(.362,.414,.086,TRIM)]:
            cyl(0,0,z,R,h,m,32)
        cyl(0,0,(.398+H-.738)/2,.366,H-1.136,stone,40,.295)
        for z,R,h,m in [(H-.734,.331,.081,SILL),(H-.669,.342,.071,TRIM),(H-.545,.351,.21,stone),(H-.304,.393,.331,SILL),(H-.129,.473,.081,TRIM)]:
            cyl(0,0,z,R,h,m,32)
        for ringN in (0,1):
            for j in range(16):
                with frame(0,0,H-.66+ringN*.128,(j+ringN*.5)*tau/16):
                    top=.304+.136*ringN
                    v=[]
                    for q in range(7):
                        t=q/6
                        y=-.331-.035*ringN-.13*t**3
                        z=top*sin(t*1.85)
                        w=.056*(sin(.4+2.65*t)**.52)
                        v.extend([(-w,y+.008,z),(0,y-.022,z+.012),(w,y+.008,z)])
                    mesh(v,[(3*k+j,3*k+j+1,3*k+j+4,3*k+j+3) for k in range(6) for j in (0,1)],TRIM)
        box(0,0,H-.058,.968,.968,.116,TRIM)

def portico(h,base,r):
    group('09  /  curved wall and portico')
    cyl(0,0,(h+base)*.5,2.701,h-base,stone,88)
    for z,rad,H,m in [(7.18,2.84,.195,SILL),(h-.621,2.819,.208,TRIM),(h-.509,2.882,.073,wet),(h-.449,2.87,.07,SILL),(h-.064,2.818,.13,TRIM)]:
        ring(2.64,rad,z-H*.5,z+H*.5,m)
    for j in range(3):
        rad=5.12-j*.199
        ring(2.425,rad,-1.51,-.238+j*.153,KERB)
        ring(rad-.124,rad+.028,-.282+j*.153,-.229+j*.153,SILL)
    ring(2.493,4.875,.051,.148,SILL)
    group('10  /  portico ceiling and dentils')
    ring(2.61,4.786,6.683,6.924,TRIM)
    for z,rad,H,m in [(6.424,4.807,.184,TRIM),(6.557,4.829,.09,SILL),(6.651,4.851,.132,TRIM),
                 (6.868,4.819,.321,stone),(7.075,4.914,.108,SILL),(7.165,5.035,.11,TRIM),
                 (7.265,5.044,.088,wet),(7.346,4.964,.121,SOOT)]:
        ring(4.016,rad,z-H*.5,z+H*.5,m)
    ring(2.69,4.921,6.817,7.329,lead)
    for j in range(69):
        with frame(0,0,0,radians(-230+3*j)+pi*.5):
            box(0,-4.879,7.003,.117,.14,.126,SILL)
    for row in range(3):
        rad=2.965+row*.475
        for j in range(23):
            with frame(0,0,0,radians(-226+8.68*j)+pi*.5):
                W=rad*.136
                box(0,-rad,6.664,W,.418,.05,SOOT)
                box(0,-rad,6.617,W*.79,.321,.055,SILL)
                box(0,-rad,6.583,W*.61,.249,.028,mortar)
                for d in [-1,1]:
                    box(d*W*.465,-rad,6.597,.041,.441,.171,TRIM)
                    box(0,-rad+d*.214,6.61,W,.038,.14,TRIM)
                cyl(0,-rad,6.569,.071,.063,TRIM,8)
    group('11  /  four columns and bud finials')
    az=[-204,-154,-104,-54]
    for angle in az:
        with frame(0,0,0,radians(angle)+pi/2):
            order(0,-4.37,.144,6.368)
    for lo,hi in [(-228,-211),(-197,-161),(-97,-61),(-47,-25)]:
        for j in range(6):
            a=radians(lo+j*(hi-lo)/6);b=radians(lo+(j+1)*(hi-lo)/6)
            with frame(0,0,0,(a+b)/2+pi/2):
                w=(b-a)*4.55
                fence(-w*.5,w*.5,-4.55,.158)
    group('12  /  corner sash, overlight, timber, relief')
    # Three tangent segments follow the recess above the entrance.
    for j in [-1,0,1]:
        t=radians(-39+17.86*j)
        with frame(2.726*sin(t),-2.726*cos(t),0,t):
            sash(0,7.643,.842,2.457,r,IVORY,1,rows=2 if not j else 1)
            box(0,-.176,7.51,.973,.282,.156,SILL)
    with frame(0,0,0,radians(-39)):
        box(0,-2.667,2.231,2.528,.245,4.21,SOOT)
        for j in (-1,1):
            box(j*.607,-2.805,1.704,1.211,.179,3.178,M('69351E'))
            for q in range(4):
                z=.522+.779*q
                box(j*.607,-2.911,z,.998,.089,.694,M('582A15'))
                box(j*.607,-2.956,z,.854,.063,.553,M('8F4825'))
                box(j*.607,-2.997,z,.721,.026,.422,M('76391F'))
            box(j*.133,-3.052,1.639,.048,.072,.428,BRASS)
            box(j*1.333,-2.605,2.209,.191,.522,4.215,TRIM)
            box(j*1.461,-2.49,2.147,.089,.487,4.132,SILL)
            for q in range(5):box(j*1.314,-2.781-q*.041,3.933+.096*q,.179,.226,.135,TRIM)
        box(0,-2.83,3.758,2.409,.087,.814,GLAZES[0])
        box(0,-2.895,3.264,2.533,.094,.139,M('69351E'))
        for j in range(10):box(.231*(j-4.5),-2.911,3.754,.021,.047,.791,IRON)
        for z,W,D,H,mat0 in [(4.22,2.93,.496,.133,TRIM),(4.373,3.131,.594,.173,SILL),(4.5,3.362,.706,.095,TRIM)]:
            box(0,-2.672,z,W,D,H,mat0)
        # Interpretive low relief rhythm. Not a scan of Baily's relief.
        for j in range(15):
            with frame(0,0,0,radians(4.01*(j-7))):
                box(0,-2.692,5.18,.197,.059,1.037,SILL)
                sphere(0,-2.739,5.421,.056,.042,.074,TRIM,8,5)
                sphere(0,-2.732,5.237,.079,.046,.135,TRIM,8,5)
                for q in (-1,1):
                    line((.052*q,-2.747,5.276),(.102*q,-2.747,5.15+.117*sin(j+q)),.023,TRIM)
                    line((.032*q,-2.744,5.134),(.067*q,-2.738,4.89+.061*cos(j+q)),.028,TRIM)
    ring(2.665,2.798,4.678,4.742,TRIM,-166,-93)
    ring(2.665,2.794,5.696,5.776,TRIM,-166,-93)

def build(p,z,mini,r):
    x,y=p[0];a=atan2(p[1][1]-y,p[1][0]-x)
    h=32.606-z
    core=[(0,0),(28.547,0),(28.5,11.19),(28.69,14.51),(20.54,14.24),(20.44,26.44),(-6.05,26.22),(-7.71,23.9),(-7.71,2.39),(-5.01,2.39),(-5.01,0)]
    with frame(x,y,z,a):
        group('06  /  ashlar carcass')
        prism(core,mini-z,h,stone)
        prism(core,h,h+.011,lead)
        wing(28.547,h)
        with frame(-7.71,23.9,0,-pi*.5):
            wing(18.471,h,True)
        with frame(-5.01,2.39,0):portico(h,mini-z,r)
        # Infill between the porch and the first long street bay.
        with frame(-2.069,0,0):
            sash(0,1.838,1.479,2.787,r,IVORY,1)
            box(0,-.164,3.102,1.198,.052,1.383,M('D2C3A1'))
            for q in range(6):
                box((q%3-1)*.387,-.197,2.779+q//3*.669,.353,.029,.596,M(['804236','B29251','47705A','435678','696656','605080'][q]))
            with frame(.965,-.114,4.458):
                beam((0,0,0),(0,-.056,0),.212,M('274361'),22)
        with frame(0,0,-z):copper_roof()
    # Generic rear openings continue in terrace.py. Reset batching.
    group('13  /  rear service walls')
