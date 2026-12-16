"""The pair of Georgian returns at the foot of Unity Street.
Keep the building points in the original BNG frame. Forward faces are
towards -Y.  The historic windows are openings cut into the wall, with
the painted brickwork carried right into the reveals. The rear additions
and heights are interpreted from the 1 m DSM. See field_notes_t40.txt.
"""
from kit import *
from harris import cut,turn,block
from random import Random
from terrace import M
import unity_front as uf,unity_site as us
from college import stroke
import numpy as np

# Relative to 511355800. Edge order as supplied by OSM. Eaves, ridge,
# entrance sill. Corner plots keep their Denmark Street and Avenue faces.
HOUSES={
    22:(0,3,23.12,25.19,12.685),21:(0,3,23.081,25.63,12.591),
    20:(4,5,23.005,25.66,12.492),19:(2,3,22.914,25.61,12.312),
    28:(1,0,23.464,25.614,12.781),26:(5,4,23.315,25.679,12.592),
    24:(5,4,23.246,25.649,12.53),27:(1,0,23.089,25.597,12.373),
    25:(1,2,22.873,25.53,12.281)}
IDS={511355800+n for n in [*HOUSES,18]}
CREAM=M('DFD6C0','brick.lime');BONE=M('E3DACD','brick.lime')
OVER=M('E9E1CE','brick.lime')
PUTTY=M('E5DFD3');IVORY=M('D3C8B5')
SNOW=M('DEDACD','render')
RENDER=M('E8E3CF','render.wash')
ASH=M('A99069','stone.leached');TAN=M('BA9D73','stone.ashlar')
BROWN=M('866C53','stone.leached')
SMOKE=M('675B4D','stone.soiled')
SKIRT=M('BC674F','trim');CILL=M('E2DBCA','trim')
INK=M('21262A','iron');RUST=M('79503D','rust');COPPER=M('827957','metal')
DEEP=M('172028');GREEN=M('203733')
LEAD=M('676B6B','metal');WET=M('4B4840','trim')
POTS=M('975139','trim');SOIL=M('362F27','matte')
BLUE=M('2B5289')
CLAY=M('90513D','slate')
MORTAR=M('665346','stone.leached')

def group(n,label0):
    setgroup('Orchard Street  /  the lower return','Orchard %02d  /  '%n+label0)
def layout(n,i,j):
    pts=us.lots()[511355800+n]
    a,b=pts[i],pts[j]
    L=hypot(*(b-a));c,s=(b-a)/L
    return a,atan2(s,c),L,(pts-a)@np.array([[c,-s],[s,c]])

def wall(a,b,z,Z,voids,m,depth=.32):
    # Masonry beds align between bays. Keep neighbouring lintels separate.
    hs=sorted(set([z,Z]+[max(z,min(Z,v)) for *_,l,h in voids for v in (l,h)]))
    for l,h in zip(hs,hs[1:]):
        blocked=sorted((x,y) for x,y,v,w in voids if w>l+.0002 and v<h-.0002)
        x=a
        for u,v in blocked:
            block(x,min(b,u),0.,depth,l,h,m)
            x=max(x,v)
        block(x,b,0.,depth,l,h,m)

def slate(x,z,width,txt,tall=.183,y=-.038,ground=PUTTY,letter=INK):
    box(x,y,z,width,.039,tall,letter)
    box(x,y-.021,z,width-.028,.004,tall-.027,ground)
    label(txt,x,y-.026,z,tall*.613,letter,0,width-.083,'Narrow')

def sash(voids,x,z,w,h,seed,top=False,k=0,tiers=2):
    # Tall, narrow six-over-nine or nine-over-nine sashes at the corner.
    # Two separate moving frames. The upper slides behind the lower.
    l=x-w/2;b=x+w/2
    voids.append((l,b,z,z+h))
    r=Random(seed)
    m=r.choice((PUTTY,PUTTY,IVORY))
    pane=r.choice(uf.t.GLAZES)
    n=2 if w<.87 else 3
    tilt=r.choice([.0,.0,.0,.0,.0,.014,.057,.106,.181]) if k!=2 else .0
    box(x,.241,z+h*.5,w,.082,h,DEEP)
    if r.random()<.42:
        curtain=r.choice((M('6B7176'),M('54565B'),M('767978'),IVORY))
        area=r.uniform(.177,.904)*h
        box(x,.163,z+h-area/2,w-.076,.01,area,curtain)
        if r.random()<.49:
            for j in range(round(area/.061)):
                box(x,.152,z+h-.054-.061*j,w-.093,.012,.007,SMOKE)
    for side in (-1,1):
        u=x+(w*.5-.037)*side
        box(u,.077,z+h*.5,.074,.131,h,m)
        box(u,.005,z+h*.5,.088,.042,h+.021,m)
        box(u-.048*side,.022,z+h*.5,.014,.052,h,m)
    ratio=.513
    for i,(lo,hi,count,y) in enumerate(((tilt,ratio*h+tilt,tiers,.061),(ratio*h,h,tiers,.106))):
        H=hi-lo
        box(x,y+.026,z+.5*(lo+hi),w-.124,.014,H-.075,pane)
        for u in (lo+.028,hi-.028):box(x,y,z+u,w-.125,.044,.056,m)
        for v in range(1,n):
            box(l+.081+(w-.162)*v/n,y-.012,z+.5*(lo+hi),.021,.034,H-.085,m)
        for v in range(1,count):
            box(x,y-.011,z+lo+.035+(H-.07)*v/count,w-.127,.041,.024,m)
    box(x,.014,z+h-.026,w+.076,.079,.077,m)
    box(x,-.028,z-.045,w+.192,.237,.084,CILL)
    box(x,-.085,z-.012,w+.216,.173,.032,m)
    if k in (0,1):
        matl=TAN if k==0 else CILL
        cut([(x-.066,z+h+.03),(x+.066,z+h+.03),(x+.107,z+h+.304),
             (x-.107,z+h+.304)],-.021,.043,matl)
        if seed%5==0:
            box(x,.001,z+h+.144,.05,.055,.165,BROWN)
    if tilt>.04:box(x,.123,z+tilt/2,w-.131,.051,tilt,DEEP)

def courses(a,b,z,dirty=False):
    uf.edges(a,b,z,[(-.201,.055,.064,BROWN),(-.164,.04,.082,ASH),
            (-.106,.097,.109,SMOKE if dirty else TAN),(-.041,.034,.138,ASH),
            (-.019,.033,.158,SMOKE),(.006,.019,.16,LEAD)])
    N=max(1,round((b-a)/.81))
    for j in range(1,N):
        box(a+j*(b-a)/N,-.104,z-.109,.008,.014,.128,WET)
def angle(x,z,Z,sign,m,return_edge=False):
    N=round((Z-z)/.342)
    for i in range(N):
        w=.262 if not return_edge else .318
        a=x+sign*w/2
        u=z+i*(Z-z)/N;v=u+(Z-z)/N
        cut([(a-w/2,u+.012),(a+w/2,u+.012),(a+w/2,v-.003),(a-w/2,v-.003)],-.049,.065,m)
        box(a,-.055,.5*(u+v),w-.012,.023,v-u-.044,m)
def pipe(x,z,Z):
    cyl(x,-.107,(z+Z)/2,.049,Z-z,INK,18)
    for j in range(ceil((Z-z)/1.897)):
        a=z+.27+1.897*j
        if a>Z-.005:break
        cyl(x,-.107,a,.062,.064,INK,18)
        box(x,-.057,a,.222,.068,.035,INK)
        for v in (-1,1):beam((x+.091*v,-.068,a),(x+.091*v,-.096,a),.009,RUST,7)
    turn(x,-.112,[(Z-.367,.058),(Z-.313,.069),(Z-.211,.128),(Z-.092,.129),(Z-.08,.148)],INK,13)
    beam((x,-.107,z+.136),(x,-.197,z+.037),.052,INK,16)


def swan(x,y,z,w):
    # Profile of the segmental head on the larger stone surrounds.
    for j in range(2):
        a=w*.588+j*.038
        ring=[(x+a*cos(t*pi/24),z+.24*sin(t*pi/24)+j*.068) for t in range(25)]
        cut(ring,y+.046,y+.351,SMOKE if not j else ASH)
        stroke(ring,y,.134,.071,ASH if not j else SMOKE)
def cross_door(x,z,W,H,number):
    """The doors facing one another at the crossing are not a pair.
    No.14 has a letterbox and individual top lights. Across the road
    there is a deep six-panel leaf, central knob and horizontal bars."""
    r=Random(1993+number)
    left=number==14
    leaf=M('172926' if left else '222729','paint')
    trim=M('13211E' if left else '1D2021','paint')
    wood=M('EBE5D7' if left else 'D4D1C8','paint')
    worn=M('604734' if left else '543A2D','trim')
    brass=M('A38551' if left else '927348','metal')
    with frame(x,0,z):
        box(0,.211,H/2,W,.153,H,DEEP)
        box(0,.143,H/2,W-.093,.084,H-.116,leaf)
        # Flush rails, rebates, weather-struck beads and centre stile.
        for s in (-1,1):
            u=s*(W/2-.066)
            box(u,.081,H/2,.097,.137,H,wood)
            box(u-s*.063,.087,H/2,.042,.097,H,trim)
            box(u-s*.124,.101,H/2,.102,.057,H-.111,leaf)
        box(0,.094,H*.499,.086,.053,H-.093,leaf)
        for b,t in ((.086,.111),(.762,.094),(H-.46,.097),(H-.125,.116)):
            box(0,.091,b,W-.287,.056,t,leaf)
        for side in (-1,1):
            u=side*(W*.25-.03)
            for lo,hi in ((.164,.679),(.851,H-.526),(H-.392,H-.201)):
                v=.5*(lo+hi)
                w=W*.5-.235;h=hi-lo
                for j in (-1,1):
                    box(u+j*w*.5,.073,v,.021,.022,h,trim)
                    box(u,.077,v+j*h*.5,w+.021,.022,.018,trim)
                    box(u+j*(w*.5-.015),.082,v,.009,.021,h-.021,leaf)
                box(u,.094,v,w-.047,.031,h-.044,leaf)
        box(0,.024,.031,W+.054,.273,.066,worn)
        box(0,.07,H-.022,W+.066,.137,.061,wood)
        if left:
            box(0,.054,.753,.296,.033,.077,brass)
            box(0,.032,.764,.26,.014,.024,trim)
            for j in (-1,1):box(j*.151,.034,.751,.015,.025,.063,brass)
        else:
            box(.359,.043,.919,.064,.041,.125,trim)
            box(0,.061,1.746,.095,.023,.041,brass)
            for h in (.709,1.329):box(-.387,.071,h,.038,.034,.079,COPPER)
        high=1.079 if left else .989
        beam((0,.08,high),(0,.039,high),.071 if left else .053,brass,28)
        beam((0,.039,high),(0,.009,high),.026,brass,24)
        sphere(.0,-.012,high,.048,.039,.047,brass,24,13)
        if left:
            box(.819,-.026,1.158,.148,.064,.266,M('534B43','metal'))
            box(.819,-.062,1.166,.103,.023,.221,COPPER)
            for j in range(4):box(.819,-.081,1.196+.014*j,.069,.021,.004,INK)
            beam((.819,-.074,1.123),(.819,-.097,1.123),.022,INK,16)
        a=H
        box(0,.143,a+.178,W,.077,.372,uf.t.GLAZES[5])
        if left:
            for j in (-1,1):box(.176*j,.076,a+.176,.037,.082,.343,wood)
        else:
            for h in (.12,.224):box(0,.097,a+h,W-.072,.024,.014,wood)
        for h,d,b in ((-.018,.123,.065),(.356,.157,.061),(.417,.331,.072),
                      (.466,.384,.026),(.497,.481,.051),(.531,.501,.02)):
            w=W+.069+(d-.123)*1.57
            box(.0,.091-d/2,a+h,w,d,b,wood if h<.52 else LEAD)
        for j in (-1,1):
            u=j*(W*.5+.044)
            for h,q,depth in ((.07,.087,.141),(.146,.062,.178),(.201,.049,.201),
                             (.252,.054,.206),(.308,.059,.291),(.353,.036,.317)):
                box(u,-depth*.5,a+h,.118+q,depth,q,wood)
        from college_masonry import dressed,TREAD,LIP
        m=TREAD if not left else LIP
        wd=.83 if left else .87
        dressed(-wd,wd,-.858,.119,-.169,.007,m,r,.0084,.0062,.52,False,.0049)
        dressed(-wd-.024,wd+.006,-1.148,-.616,-.392,-.159,m,r,.006,.0047,.34,False,.0028)
        box(0,-.456,-.274,2*wd-.069,1.021,.286,uf.soot)
        if left:
            for j in (-1,1):box(j*.584,.034,H*.492,.047,.089,H+.086,wood)

def entrance(voids,x,z,n,stone=False,*,number=None):
    W=1.174 if stone else 1.086
    H=2.278 if stone else 2.167
    voids.append((x-W/2,x+W/2,z-.101,z+H+.413))
    if number in (14,25):
        cross_door(x,z,W,H,number)
        return
    crown=ASH if stone else PUTTY
    uf.door(n,x,z,W,H,.185,GREEN if n%2 else DEEP)
    a=z+H
    box(x,.129,a+.173,W,.064,.434,uf.t.GLAZES[5])
    box(x,.084,a+.383,W+.095,.074,.077,crown)
    box(x,.079,a-.009,W+.121,.109,.093,crown)
    for s in (-1,1):
        u=x+s*W/2
        box(u,.055,z+(H+.39)/2,.116,.153,H+.413,crown)
        box(u,-.009,z+(H+.39)/2,.143,.036,H+.447,crown)
        for k in range(2):
            v=x+s*(.153+k*.21)
            stroke([(v,.172+a),(v+.143,.013+a),(v+.29,.172+a),(v+.143,.35+a)],.081,.026,.034,crown,True)
        if stone:
            u+=s*.176
            turn(u,-.191,[(z,.192),(z+.22,.193),(z+.258,.171),(z+.316,.167),(z+.363,.143),
                (a-.148,.116),(a-.117,.142),(a-.086,.141),(a-.012,.114),(a+.091,.157),
                (a+.133,.205),(a+.21,.216)],ASH,18)
            for j in (-1,1):beam((u+j*.113,-.324,a+.109),(u+j*.113,-.39,a+.109),.073,BROWN,15)
        else:
            with frame(u,-.038,a+.147,pi/2):
                cut([(-.31,.142),(-.31,.176),(.014,.178),(.014,-.238),(-.099,-.196),
                     (-.152,-.055),(-.269,.041)],-.067,.067,PUTTY)
    stroke([(x+.17*cos(i*tau/28),a+.171+.16*sin(i*tau/28)) for i in range(28)],.065,.029,.032,PUTTY,True)
    if stone:
        box(x,-.202,a+.337,W+.921,.601,.235,ASH)
        box(x,-.211,a+.482,W+1.069,.667,.09,BROWN)
        swan(x,-.524,a+.505,W+.689)
    else:
        box(x,-.138,a+.37,W+.426,.512,.095,PUTTY)
        box(x,-.14,a+.449,W+.55,.542,.075,CILL)
        box(x,-.152,a+.502,W+.586,.586,.036,LEAD)
    box(x,-.211,z-.092,W+.206,.89,.194,uf.grey)
    box(x,-.711,z-.239,W+.183,.544,.187,uf.cill)
    box(x,-.44,z-.391,W+.207,1.161,.357,uf.soot)

def lantern(x,z):
    # Square, tapered lantern on an iron bracket with a slotted shoe.
    m=M('86887C','window')
    box(x,-.063,z-.144,.104,.126,.527,INK)
    with frame(x,-.05,z,pi/2):
        beam((0.,0.,-.324),(-.681,0.,-.017),.019,INK,10)
        box(-.374,0,0,.759,.053,.036,INK)
        for j in (0,1):
            rr=.097-.031*j
            points=[]
            for i in range(26):
                t=i*.275
                r=rr*(1-.101*t)
                points.append((-.161-.23*j+sin(t)*r,-rr+cos(t)*r))
            stroke(points,.0,.027,.021,INK)
    Y=-.823
    turn(x,Y,[(z-.047,.042),(z+.051,.05),(z+.119,.081),(z+.156,.121)],INK,12)
    box(x,Y,z+.176,.241,.251,.047,INK)
    for j in range(4):
        with frame(x,Y,z,j*pi/2):
            face([(-.108,-.104,.171),(.108,-.104,.171),(.162,-.162,.528),(-.162,-.162,.528)],m)
            beam((.109,-.107,.163),(.163,-.163,.549),.014,INK,8)
            face([(-.187,-.183,.552),(.187,-.183,.552),(0,0,.693)],INK)
    box(x,Y,z+.554,.38,.38,.044,INK)
    turn(x,Y,[(z+.65,.046),(z+.691,.058),(z+.747,.029)],INK,12)
    sphere(x,Y,z+.761,.043,.043,.046,INK,12,6)

def pot(x,y,z,r):
    w=r.uniform(.151,.222);h=r.uniform(.259,.377)
    turn(x,y,[(z,w*.724),(z+h*.786,w*.921),(z+h*.803,w*1.027),(z+h*.962,w),
           (z+h,w*.929),(z+h,w*.83),(z+h*.877,w*.81)],POTS,14)
    cyl(x,y,z+h*.907,w*.82,.016,SOIL,14)
    green=[M(c,'matte') for c in ('50552D','516133','405729','758044','505F2D','47582C','7B6533')]
    for j in range(21):
        u=j*2.39996
        X=x+.91*w*cos(u);Y=y+.91*w*sin(u)
        Z=z+h+r.uniform(.085,.286)
        beam((x,y,z+h*.864),(X,Y,Z),.0044,BROWN,4,.002)
        for k in range(16):
            v=r.uniform(-.063,.061);t=r.uniform(-.064,.066)
            a=X+v;b=Y+t;c=Z+r.uniform(-.063,.094)
            g=r.random()*tau;u1=cos(g);v1=sin(g)
            w1=r.uniform(.007,.018)
            face([(a,b,c),(a+u1*.021-v1*w1,b+v1*.021+u1*w1,c+.018),
                 (a+u1*.047,b+v1*.047,c+r.uniform(-.007,.032)),
                 (a+u1*.019+v1*w1,b+v1*.019-u1*w1,c+.011)],r.choice(green))


def garden(lo,hi,base,r,paint,deep=.816,clay=True):
    """Round the ironwork at the projecting corner, beside the doorway."""
    if hi-lo<.281:return
    dz=base+.186
    outer=.151
    radius=min(.153,(hi-lo)*.25)
    ring=[(lo,0),(lo,-deep+radius)]
    for i in range(1,6):
        a=pi*(1+i*.1)
        ring.append((lo+radius+radius*cos(a),-deep+radius+radius*sin(a)))
    ring.append((hi-radius,-deep))
    for i in range(1,6):
        a=pi*(-.5+i*.1)
        ring.append((hi-radius+radius*cos(a),-deep+radius+radius*sin(a)))
    ring.append((hi,0))
    # Low stucco plinth; turf and urns lie inside its small vertical lip.
    prism(ring,base-.426,dz,paint)
    box((hi+lo)/2,-deep*.5,dz+.007,hi-lo-.167,deep-.182,.022,SOIL)
    chain=[]
    for x,y in ring:
        X=x+.042 if x<lo+.15 else x-.042
        Y=y+.047 if y<-.14 else -.025
        chain.append((X,Y))
    travel=0.;mark=0.;order=0
    for (x,y),(u,v) in zip(chain,chain[1:]):
        length=hypot(x-u,y-v)
        for z,w in ((dz+.057,.012),(dz+.61,.014)):
            beam((x,y,z),(u,v,z),w,INK,6)
        while mark<travel+length:
            f=(mark-travel)/length
            a=x+(u-x)*f;b=y+(v-y)*f
            W=.014 if order%11==0 else .0082
            t=dz+r.uniform(.671,.689)+.033*(W>.013)
            cyl(a,b,(t+dz)*.5,W,t-dz+.014,INK,8)
            turn(a,b,[(t-.013,W),(t,.0147),(t+.019,.013),(t+.076,.0016)],INK,7)
            order+=1;mark+=.104
        travel+=length
    if clay and hi-lo>1.02:
        for j in range(max(1,int((hi-lo)/1.204))):pot(lo+.54+1.204*j,-deep*.51,dz+.019,r)

def front(n,W,top,sill):
    r=Random(62245+n)
    portals={22:.124,21:.665,20:.152,19:.748,28:.677,26:.177,24:.79,27:.721,25:.739}
    first={22:(.493,.772),21:(.138,.398,.867),20:(.47,.792),19:(.184,.492),
        28:(.161,.409,.886),26:(.522,.811),24:(.139,.412,.59),27:(.192,.459),25:(.156,.408)}
    walls={22:CREAM,21:OVER,20:BONE,19:OVER,28:OVER,26:BONE,24:SNOW,27:CREAM,25:RENDER}
    x=W*portals[n]
    voids=[]
    group(n,'Window reveals and the hall door')
    entrance(voids,x,sill,n,n in (21,27),number=14 if n==25 else None)
    if n==28:
        # Small, open triangular timber pediment and fanlight
        for j in (-1,1):
            beam((x+j*.966,-.383,sill+2.724),(x,-.383,sill+3.186),.069,ASH,4)
            box(x+.706*j,-.337,sill+2.694,.526,.287,.126,ASH)
    for j,p in enumerate(first[n]):
        w=.773 if (p>.883 or (n==24 and j>0)) else 1.14
        sash(voids,W*p,sill+.478,w,2.181 if n>22 else 2.236,n*102+j,k=1,tiers=2)
    N=4 if n in (28,21,22) else 3
    for row in range(2):
        z=sill+4.067 if not row else top-2.643
        for j in range(N):
            u=W*(.157+.686*j/(N-1))
            h=(2.199 if n==22 else 2.142) if not row else 1.764
            # Archival pane counts differ even on opposite sides of a party wall.
            sash(voids,u,z,1.114,h,n*71+11*row+j,bool(row),1 if n==21 else 0,
                 3 if (n==22 and row==0) or (n==20 and row==1) else 2)
            if n==21:
                sphere(u,-.059,z+h+.178,.086,.081,.122,BROWN,9,5)
                for s in (-1,1):sphere(u+s*.037,-.124,z+h+.189,.023,.022,.014,SMOKE)
    wall(0.,W,10.6,top,voids,walls[n])
    for j,y in enumerate((sill+3.517,top-3.398,top-.063)):
        courses(.003,W-.003,y,j==0)
    for s in (-1,1):
        a=.0 if s<0 else W
        angle(a,12.065,top,-s,TAN if n!=24 else CILL,n in (22,28))
    for a,b in [(.0,x-.643),(x+.643,W)]:
        block(a,b,-.033,.018,sill+.11,sill+.209,IVORY)
    if n==22:slate(W-.884,sill+3.091,1.51,'ORCHARD STREET',.193)
    if n in (24,19):lantern(W-.482,sill+3.932)
    if n in (20,21,24,26):pipe(.287,sill-.23,top-.091)
    if n in (20,27):
        with frame(W-.352,-.54,sill+3.896,pi/2):
            for j in (-1,1):
                box(0,-.024*j,0,.937,.042,.793,IVORY)
                box(0,-.048*j,-.277,.937,.018,.239,GREEN)
                with frame(0,0,0,pi if j<0 else 0):
                    for i,txt in enumerate(('Orchard Street','Business Centre','Offices to let')):
                        label(txt,0,-.056,.184-.094*i,.115 if i<2 else .067,INK,0,.812,'Narrow')
                    label('Reception',0,-.063,-.27,.082,PUTTY,0,.777,'Narrow')
    group(n,'Area plinth, wrought iron and planters')
    paint={22:SKIRT,21:SKIRT,20:SKIRT,19:SKIRT,28:M('A04230','trim'),26:CILL,24:INK,
        27:SKIRT,25:SKIRT}[n]
    if n==25:paint=M('D3805F','render.wash')
    for a,b in [(.026,x-.731),(x+.731,W-.031)]:
        garden(a,b,sill-.213,r,paint,deep=1.059 if n==25 else .933,
               clay=n in (22,20,21,19,24,25,27))
    num={22:29,21:28,20:27,19:26,28:10,26:11,24:12,27:13,25:14}[n]
    label(str(num),x,.062 if n==25 else -.017,sill+1.57,.069 if n==25 else .119,uf.t.BRASS,0,.183,'Narrow')
    if n==26:
        beam((W-.41,.026,sill+4.56),(W-.41,-.834,sill+4.56),.026,INK)
        for j in (-1,1):
            with frame(W-.41,-.426,sill+4.18,j*pi/2):
                box(0,-.026,0,.837,.057,.68,PUTTY)
                box(0,-.06,0,.81,.014,.24,BLUE)
                label('TO LET',0,-.074,.0,.183,PUTTY,0,.781,'Narrow')
                for i in range(3):box(0,-.063,.197-i*.047,.571,.007,.018,INK)


def shop(voids,W):
    # The corner has retained its tall pilasters and a later, single-storey
    # display front. Its doorway stands between the two groups of panes.
    t=min(5.672,W);z=12.489;Z=16.061
    voids.append((.263,t-.262,z-.216,Z-.32))
    for u in (.161,t-.161):
        for j in range(8):
            block(u-.16,u+.16,-.239,.265,z-.364+j*.421,z+.052+j*.421,TAN)
        block(u-.18,u+.18,-.266,.151,Z-.574,Z-.344,ASH)
        block(u-.172,u+.172,-.249,.153,z-.421,z+.354,SMOKE)
    block(.011,t,-.189,.18,Z-.388,Z,TAN)
    courses(-.074,t+.077,Z+.139,True)
    for j in range(1,5):
        box(t*j/5,-.194,Z-.196,.007,.012,.364,ASH)
    centre=t*.5
    piece=centre-.86
    for a in (.322,centre+.54):
        b=a+piece
        x=(a+b)*.5
        block(a-.052,b+.023,-.082,.146,z-.322,z+.522,ASH)
        block(a-.073,b+.037,-.152,.065,z+.481,z+.581,SMOKE)
        h=Z-.391-z-.551
        box(x,.081,z+.551+h/2,piece,.079,h,uf.reed)
        for i in range(6):
            u=a+piece*i/5
            box(u,-.052,z+.551+h/2,.064 if i in (0,5) else .029,.127,h,PUTTY)
        for i in range(5):
            box(x,-.06,z+.566+i*h*.25,piece,.117,.032 if 0<i<4 else .061,PUTTY)
    uf.door(29,centre,z+.094,1.077,2.53,.138,IVORY,glass=True)
    box(centre,.138,z+2.903,1.07,.086,.626,uf.t.GLAZES[1])
    box(centre,-.005,z+.032,1.168,.516,.127,uf.grey)
    for i in (-1,1):box(centre+.508*i,-.035,14.02,.081,.135,3.342,PUTTY)
    box(centre,-.022,z+2.614,1.046,.096,.112,PUTTY)
    for z,w in [(12.58,.036),(12.943,.067),(13.164,.025)]:box(10.352,-.008,z,9.332,.064,w,IVORY)

def denmark(W,top):
    group(22,'Denmark Street  /  limestone shop, plastered return')
    v=[]
    shop(v,W)
    for i,x in enumerate([6.426,10.507]):
        sash(v,x,13.137,1.114,2.209,650+i,k=2,tiers=3)
    for i,x in enumerate([4.505,6.403]):
        sash(v,x,16.736,1.071,2.188,680+i,k=2,tiers=3)
    wall(0,W,10.384,top-.411,v,RENDER)
    block(0,W-1.778,.0,.286,top-.422,top,RENDER)
    block(.03,10.773,-.022,.073,19.828,19.902,RENDER)
    block(-.074,W-1.773,-.137,.301,top-.089,top+.046,INK)
    block(W-1.778,W+.066,-.078,.297,top-.481,top-.371,LEAD)
    for i,x in enumerate((.587,11.357)):
        lantern(x,16.507+i*.3)
    slate(1.254,17.251,1.428,'DENMARK STREET',.292)
    angle(0.,12.087,top,1.,TAN)
    pipe(W-.167,12.532,top-.297)
    for z in (15.907,17.015,17.207):
        box(7.368,-.053,z,.193,.129,.118,IVORY)
    box(.797,-.012,16.823,.017,.039,.614,RUST)
    box(3.491,-.027,16.168,.007,.076,.098,RUST)
    box(7.621,-.094,14.06,.065,.159,2.918,LEAD)
    box(7.621,-.167,15.275,.236,.016,.316,CILL)
    box(7.621,-.185,15.361,.167,.013,.064,BLUE)

def opposite(W,top):
    group(28,'Denmark Avenue  /  roughcast wall and stone cap')
    # Service elevation. Most of the return is blank. Do not continue
    # the four-pane rhythm of the Orchard front around this corner.
    v=[]
    wall(0.,W,10.451,top,v,RENDER)
    block(.0,W,-.021,.041,11.326,13.701,uf.t.M('B2A488','render'))
    block(.0,W,-.138,.133,top-.078,top+.047,BROWN)
    pipe(W-.543,12.521,top)
    angle(W,12.308,top,-1,TAN)
    slate(W-1.083,16.329,1.53,'DENMARK AVENUE',.172)
    beam((W-.233,-.22,12.467),(W-.233,-.22,16.01),.063,LEAD,12)
    for z in (12.683,15.844):cyl(W-.233,-.22,z,.079,.05,uf.steel,12)
    # Cast direction plate faces approaching traffic.
    with frame(W-.247,-.249,15.263,-1.47):
        box(0,.022,.013,.513,.046,.722,LEAD)
        box(0,-.007,.013,.473,.021,.687,BLUE)
        cut([(-.069,-.244),(.069,-.244),(.069,.049),(.149,.049),(0,.255),
             (-.148,.049),(-.069,.049)],-.026,-.018,PUTTY)

def no30(L):
    group(18,'Denmark 30  /  passage and portico')
    voids=[]
    entrance(voids,L*.449,12.523,30,True)
    for j,z in enumerate((13.091,16.043,18.832)):
        for i,x in enumerate((.14,.461,.831)):
            if j==0 and i==1:continue
            sash(voids,L*x,z,1.119,1.831 if j==0 else 1.648,788+j*3+i,k=2)
    wall(0,L,10.,21.07,voids,SNOW)
    pipe(.052,12.367,21.24)
    box(L/2,-.036,21.094,L+.112,.273,.158,BROWN)
    box(L/2,3.864,15.647,L-.116,7.044,10.83,SNOW)
    for side in (-1,1):
        x=L*.5+side*(L*.5-.048)
        box(x,3.886,15.496,.19,7.76,11.207,uf.paper)
        cut([(x-.18,21.),(x+.18,21.),(x+.18,21.22),(x-.18,21.22)],-.109,7.814,LEAD)
        with frame(x,0,0,pi/2):
            cut([(0.,21.),(7.793,21.),(3.88,22.513)],-.074,.084,SNOW)
    for a in (-.2,7.915):face([(0,a,21.13),(L,a,21.13),(L,3.88,22.511),(0,3.88,22.511)],CLAY)
    beam((-.13,3.88,22.511),(L+.12,3.88,22.511),.093,CLAY,10)


def denmark_roof(W,D,top,ridge):
    """LiDAR ridgeline parallel to Denmark Street behind the two stacks."""
    from clay_roofs import field,caps
    x=.487*W
    front=.226;rear=min(11.638,D-.162)
    h=top-1.162
    # The eaves sit below the parapet of the narrow Orchard front.
    block(.037,W-.304,.271,rear,18.953,h-.011,RENDER)
    a=(.037,front,h);b=(W-.063,front,h);c=(W-.063,rear,h);d=(.037,rear,h)
    l=(x,2.493,ridge);r=(x,rear-.444,ridge-.0)
    field(a,b,l,l,5714);field(b,c,l,r,5668)
    field(c,d,r,r,172);field(d,a,r,l,311)
    for i,(p,q) in enumerate([(a,l),(b,l),(c,r),(d,r),(l,r)]):caps(p,q,173+i)
    box(W-.187,(front+rear)*.5,h-.036,.312,rear-front,.125,INK)
    block(.047,W-.181,rear-.261,rear,18.763,h,uf.rust)
    for j,y in enumerate((2.84,7.466)):
        X=W-.463
        H=(26.332,26.017)[j]
        uf.stack(X,y,top-.717,H,22+j,4 if j else 3)
        length=1.562 if j else 1.244
        box(X,y,(H+h-.28)/2,.751,length,H-h-.281,M('968977','render.wash'))
        for k in range(6):
            v=X-.526+k*.168
            z=h+.046+.834*max(0.,W-.10-v)
            for side in (-1,1):
                box(v,y+side*(length*.5+.021),z,.189,.166,.168,LEAD)
        block(X-.5,X+.508,y-length*.5-.069,y+length*.5+.066,h-.054,h+.147,LEAD)
    # A small front dormer projects between the two hip lines.
    uf.dormer(x,.658,top-.591,0.,1.375,CILL)

def crown(n,W,D,top,ridge,Q):
    group(n,'Pantiles, chimneys and the rear service range')
    # Preserve the original rear parcel and its returns. It includes
    # one-storey extensions, outside the principal double depth roof.
    depth=10.839 if n<23 else 10.218
    eave=top-(1.251 if n==22 else .294)
    side=.314 if n in (22,28) else .109
    L=side if n==28 else .026;U=W-side if n==22 else W-.026
    block(L,U,.302,depth,10.,eave,uf.paper)
    block(.0,W,.206,.549,top-.462,top,uf.paper)
    if n!=22:block(.0,W,depth-.302,depth,top-.413,top,uf.paper)
    block(.0,W,0.,.335,top-.063,top+.089,CILL)
    if n==22:block(W-.592,W-.303,10.602,D-.148,10.431,top-1.628,RENDER)
    low=16.696 if n<23 else 18.741
    if n in (22,28):low=top-.486 if n==28 else 19.057
    rear=[(min(W-.16,max(.141,x)),y) for x,y in Q if y>depth-.34]
    if rear:
        # The original OSM ring can change direction on shared walls.
        from road_skin import clip
        q=clip(Q.tolist(),(0.,1.,-depth+.187))
        if n==22:q=clip(q,(-1.,0.,W-.281))
        if n==28:q=clip(q,(1.,0.,-.295))
        if len(q)>2:
            prism(q,10.421,low,uf.rust)
            face([(a,b,low+.008) for a,b in q],LEAD)
    if n==22:
        denmark_roof(W,D,top,ridge)
        return
    # Hip the corner plot at the side-street stacks. A stepped height
    # change is taken up by the thicker party-wall coping.
    a,b=.119,W-.138
    k=depth*(.483 if n%2 else .504)
    h=2.812 if n in (22,28) else .021
    c=h if n==28 else .016;t=W-h if n==22 else W-.009
    P=[(a,.277,eave+.052),(b,.277,eave+.052),(b,depth,eave+.048),(a,depth,eave+.048),
       (c,k,ridge),(t,k,ridge)]
    mesh(P,[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],CLAY)
    for i,j in [(0,4),(1,5),(2,5),(3,4),(4,5)]:beam(P[i],P[j],.103,CLAY,11)
    # Narrow runs of half-round ridge tile, a close joint at each end.
    for j in range(round((t-c)/.312)):
        X=c+j*.312
        beam((X,k,ridge),(X+.029,k,ridge),.112,M('935C43','trim'),10)
    for j in range(1 if n in (22,28,19,25) else 2):
        u=(.49 if n in (22,28,19,25) else (.25+.5*j))*W
        uf.dormer(u,.735,top-.033,0.,1.463 if n!=19 else 3.613,CILL)
    for s in (0,1):
        X=.172 if not s else W-.172
        if n in (22,28) and bool(s)==(n==22):continue
        # Raking fire break seals the double pitch.
        with frame(X,0,0,pi/2):
            cut([(.021,eave-.46),(depth,eave-.46),(depth,eave+.375),
                 (k,ridge+.253),(.021,eave+.486)],-.135,.135,uf.rust)
            for v in (.051,depth):
                beam((v,0,eave+.421),(k,0,ridge+.235),.156,uf.old,4)
        at=(n<23 and s==0) or (n>23 and s==1)
        if at:
            uf.stack(X,2.477,eave-.1,ridge+.647,n,3 if n%2 else 4)
            uf.stack(X,depth-2.471,eave-.1,ridge+.506,n+1,3)
    if n in (22,28):
        for j,y in enumerate((2.776,7.138)):
            X=W-.511 if n==22 else .512
            uf.stack(X,y,top-.717,26.246-.168*j+(.15 if n==28 else 0),n+j,4 if j else 3)
            box(X,y,24.15,.76,1.622 if j else 1.429,3.624,M('9C8974','render'))
            box(X,y,23.068,.879,1.726,.184,LEAD)

def build():
    uf.palette()
    for n,(i,j,top,ridge,sill) in HOUSES.items():
        a,t,W,Q=layout(n,i,j)
        D=float(np.max(Q[:,1]))
        with frame(*a,0,t):
            front(n,W,top,sill)
            crown(n,W,D,top,ridge,Q)
        if n==22:
            a,t,L,q=layout(n,3,2)
            with frame(*a,0,t):denmark(L,top-1.162)
        if n==28:
            a,t,L,q=layout(n,2,1)
            with frame(*a,0,t):opposite(L,top)
    a,t,L,q=layout(18,3,0)
    with frame(*a,0,t):no30(L)


def nine(W,Q,top):
    """The uphill, black-plinthed return, viewed from 29 Orchard Street."""
    group(9,'Unity Street  /  return along Denmark Avenue')
    A=Q[-1];B=Q[1]
    i,j=B-A
    L=hypot(i,j)
    with frame(A[0],A[1],0.,atan2(j,i)):
        voids=[]
        for k,x in enumerate((4.191,7.033,10.424)):
            sash(voids,x,14.112,1.073,2.126,4903+k,k=2)
            if k!=1:sash(voids,x,18.126,1.119,2.122,4906+k,k=2)
        wall(.036,L,10.129,top-.133,voids,M('DED8C9','render.wash'),.377)
        block(.011,L,-.044,.021,10.216,13.568,M('29272B','trim'))
        block(.0,L,-.013,.112,13.563,13.619,WET)
        for z in (13.621,13.791,13.881):box(4.131,-.011,z,8.086,.039,.014,IVORY)
        angle(.049,13.599,top,1,TAN,True)
        slate(.846,16.805,1.121,'DENMARK AVENUE',.149)
        pipe(L-.131,12.517,top)
        for x in (2.336,8.782):
            pts=[(x+cos(t*pi/24)*.707,13.+.261*sin(t*pi/24)) for t in range(25)]
            cut(pts+[(x-.707,12.338),(x+.707,12.338)],-.075,-.017,DEEP)
            stroke([(x+.707,12.452)]+pts+[(x-.707,12.452)],-.082,.081,.071,M('806B5C','stone.leached'))
            for a in range(7):
                box(x+(a-3)*.178,-.076,12.796,.021,.029,.404,INK)
        for a,b in ((11.34,L+.012),(.0,11.326)):
            block(a,b,-.114,.316,top-.159,top+.006,SMOKE)
        # Double roof behind a raised party wall.
        cut([(.93,top-.177),(1.628,top+.597),(2.365,top+.609),(2.955,top+1.353),
             (4.45,top+1.637),(6.598,top+1.07),(7.631,top+1.411),
             (9.494,top+.516),(10.723,top-.171)],-.009,.301,RENDER)
        for x,Z in ((3.481,27.696),(8.427,27.367)):
            with frame(x,.216,0.,pi/2):uf.stack(0,0,top-.237,Z,9,4)
        box(2.411,-.007,14.122,1.374,.019,.477,M('D6D2C8','render.wash'))
        # Galvanised pole, sleeve and return arrow.
        cyl(.487,-.319,14.63,.054,3.911,LEAD,16)
        cyl(.487,-.319,13.11,.084,.77,uf.steel,16)
        with frame(.487,-.319,16.047,pi/2):
            box(0,-.053,.0,.446,.032,.638,LEAD)
            box(0,-.073,.0,.414,.018,.605,BLUE)
            cut([(-.049,-.209),(.049,-.209),(.049,.071),(.138,.071),(.0,.209),
                 (-.138,.071),(-.049,.071)],-.088,-.083,PUTTY)
