"""The view along Orchard Street to College House.
Only the standing buildings that previously read as blank blocks in the
existing scene are replaced. OSM edges set the wall returns. The sections
interpret the Environment Agency DSM and the sight lines in field_notes_t40.
"""
from kit import *
from math import atan2,pi
from random import Random
import unity_front as uf,unity_site as us,orchard as o
import bridge_grade as g
from terrace import M
from harris import cut,turn,block
from college import stroke

# id, first & last node of the face, base of door, coping, roof, door bay.
ROW={
    15:(299757462,8,7,12.295,24.329,26.475,.793),
    16:(511467502,4,3,12.394,24.391,26.499,.166),
    17:(511467503,7,6,12.444,24.413,26.611,.739),
    18:(511467504,4,5,12.531,24.446,26.589,.174),
    19:(511467506,6,5,12.654,24.475,26.548,.23),
    20:(511467494,0,1,12.628,23.122,24.894,.733),
    21:(511467493,3,4,12.527,23.139,24.829,.766),
    22:(511467492,8,7,12.475,23.081,24.817,.246),
    23:(511467500,3,2,12.383,23.088,24.69,.777),
    24:(511467491,0,5,12.311,23.098,24.747,.209),
    241:(511467499,1,0,12.235,23.157,24.934,.484)}
COURT=299757466
GARDEN=511467489
HOUSE=299757463
IDS={v[0] for v in ROW.values()}|{COURT,GARDEN,HOUSE}
CLOUD=M('ECE4D2','render.wash')
PARCH=M('EEE8D7','brick.lime')
BUFF=M('D9C199','render.wash')
PLASTER=M('EDE8D9','render.wash')
BLUE=M('B4CECA','brick.lime')
AQUA=M('B7CECD','render.wash')
YORK=M('957754','stone.leached')
RED=M('AA7660','brick')
OIL=M('273139','paint')
BLACK=M('212123','paint')
WOOD=M('DBD9D1','paint')
GILT=M('9D7D40','metal')
INK=o.INK
PUTTY=o.PUTTY
LEAD=o.LEAD
COLLECTION='Orchard Street  /  College House and the square'

def group(s):setgroup(COLLECTION,'Court  /  '+s)
def base(idx,i,j):
    pts=us.lots()[idx]
    a,b=pts[i],pts[j]
    W=hypot(*(b-a))
    c,s=(b-a)/W
    Q=(pts-a)@np.array([[c,-s],[s,c]])
    assert Q[:,1].max()>2,(idx,Q)
    return a,atan2(s,c),W,Q

def end():
    """Three pairs over a central fanlight, with a shared flagged step.
    The right door of the square is in the garden wall, one storey high.
    """
    group('College House   •   arched entrance and sash pairs')
    p,t,W,Q=base(COURT,1,2)
    with frame(*p,0,t):
        x=W*.489
        z=12.724
        a=z+2.178
        R=.918
        openings=[(x-R,x+R,z-.063,a+R)]
        for j,v in enumerate([W*.171,x,W*.824]):
            if j!=1:
                o.sash(openings,v,z+.488,.923,1.977,779+j,k=2,tiers=3)
            for row,(low,H) in enumerate(((z+3.881,1.599),(z+6.655,1.445))):
                for k in (-1,1):o.sash(openings,v+k*.343,low,.686,H,889+j*17+row*3+k,k=2)
        o.wall(.0,W,10.781,22.551,openings,CLOUD)
        # Survey polygon continues through the party wall of no. 19.
        behind=[(x0,max(.302,y)) for x0,y in Q]
        prism(behind,10.748,22.364,CLOUD)
        box(W/2,-.031,22.52,W+.058,.47,.113,LEAD)
        for u,U,m,z0,h,b in [(-.066,W+.074,o.BROWN,21.499,.099,.18),
                (-.029,W+.041,o.TAN,21.591,.123,.157),(-.03,W+.04,PUTTY,21.67,.067,.134)]:
            box(.5*(u+U),-.031,z0,U-u,b,h,m)
        uf.door(119,x,z,1.079,2.229,.173,BLACK)
        box(x,.108,a,2*R,.152,.129,WOOD)
        for sign in (-1,1):
            X=x+sign*.716
            box(X,.138,z+1.062,.389,.106,2.135,WOOD)
            box(X,.064,z+1.337,.283,.019,1.414,o.DEEP)
            for v in (.696,1.356,1.946):
                box(X,.042,z+v,.363,.072,.061,WOOD)
            box(X,.035,z+.357,.306,.088,.447,PUTTY)
            box(x+.918*sign,.052,z+1.063,.093,.114,2.174,WOOD)
        arc=[(x+R*cos(j*pi/32),a+R*sin(j*pi/32)) for j in range(33)]
        for u,b in zip(arc,arc[1:]):
            cut([u,b,(b[0],a+R+.009),(u[0],a+R+.009)],.0,.293,CLOUD)
        cut(arc,.188,.25,o.DEEP)
        stroke(arc,.052,.107,.053,WOOD)
        for v in (.183,.419):
            stroke([(x+v*cos(i*pi/28),a+v*sin(i*pi/28)) for i in range(29)],.089,.021,.018,PUTTY)
        for i in range(1,6):
            theta=i*pi/6
            beam((x,.081,a),(x+R*cos(theta),.081,a+R*sin(theta)),.013,WOOD)
        box(x,-.14,z-.112,2.089,.953,.218,uf.grey)
        box(x,-.096,z-.369,2.191,1.226,.317,uf.soot)
        box(x-1.352,-.042,z+1.286,.425,.063,.354,GILT)
        o.pipe(W-.061,12.594,22.538)
        uf.stack(1.178,2.989,21.37,24.328,19,4)
        box(W*.554,2.747,22.471,W,4.744,.174,LEAD)
        # The path turns into a small forecourt at the end of the street.
        garden(W,z-.126)


def garden(x,z):
    group('Garden wall   •   iron spikes, Pennant cap and pointed door')
    X=13.973
    gate=X-2.097
    r=Random(216836)
    top=15.209
    m=M('8A7F67','stone.ashlar')
    block(x,X,.153,7.168,10.32,top-.154,AQUA)
    for a,b in [(x,gate-.593),(gate+.593,X+.08)]:
        block(a,b,-.041,.171,11.03,top,BLUE)
        box(.5*(a+b),-.029,z-.021,b-a,.186,.282,m)
    block(x,X,-.056,.267,top,top+.077,m)
    block(gate-.64,gate+.64,-.019,.124,z+1.371,top,BLUE)
    outer=[(gate-.526,z-.21),(gate-.526,z+1.364)]
    outer+=[(gate-.526*cos(j*pi/30),z+1.364+.823*sin(j*pi/30)) for j in range(1,30)]
    outer.append((gate+.526,z+1.364))
    outer.append((gate+.526,z-.21))
    cut(outer,-.079,.12,BLACK)
    stroke(outer,-.092,.146,.092,m)
    for i in (-1,1):
        box(gate+i*.526,-.106,z+1.368,.186,.238,.119,o.TAN)
    box(gate,-.112,z+1.445,.36,.055,.084,GILT)
    box(gate+.962,-.106,z+1.361,.496,.101,.298,GILT)
    box(gate,-.137,z+2.193,.177,.152,.123,o.TAN)
    for i in range(52):
        u=x+.057+(X-x-.124)*i/51
        h=r.uniform(.68,.731)
        beam((u,.019,top+.074),(u,.019,top+h),.012,INK)
        cyl(u,.019,top+h+.029,.029,.074,INK,7,.004)
        if i%3==1 and (i<23 or i>29):o.pot(u,.341,top+.061,r)
    for v in (.171,.537):beam((x,.019,top+v),(X,.019,top+v),.0134,INK)
    # The return of the two-storey house on the right overlooks its garden.
    a,t,L,Q=base(HOUSE,7,0)
    with frame(12.75,6.98,0.,atan2(-6.96,1.23)):
        openings=[]
        for j,U in enumerate((.991,2.631,5.932)):
            if j!=1:o.sash(openings,U,15.753,.991,1.761,187+j,k=2)
            else:o.entrance(openings,U,15.243,39)
            o.sash(openings,U,18.369,.962,1.331,274+j,k=2)
        o.wall(0,L,10.818,20.422,openings,AQUA)
        o.courses(0,L,17.939)
        o.courses(0,L,20.443)
        prism([(u,max(v,.312)) for u,v in Q],10.814,20.41,AQUA)
        box(L*.49,3.397,20.52,L,6.817,.118,LEAD)
        uf.stack(L-.58,3.74,20.446,21.94,21,3)
    # The Victorian cast lamp stands by the parking meter.
    z=12.493
    with frame(x+1.292,-.832,z):
        turn(0,0,[(-.251,.11),(.061,.11),(.151,.084),(.794,.077),(.894,.102),
                  (.921,.081),(1.157,.047),(2.959,.04),(3.086,.131)],INK,20)
        cyl(0,0,1.043,.086,.207,PUTTY,20)
        for k in range(4):
            with frame(0.,0.,3.083,k*pi/2):
                face([(-.095,-.095,0),(.095,-.095,0),(.184,-.184,.402),(-.184,-.184,.402)],uf.t.GLAZES[3])
                beam((-.095,-.095,0.),(-.184,-.184,.404),.017,INK,5)
                face([(-.196,-.196,.401),(.196,-.196,.401),(0,0,.546)],INK)
        cyl(0.,0.,3.642,.034,.192,INK)
    box(x+1.989,-.875,z+.712,.412,.331,1.824,OIL)
    box(x+1.989,-1.043,z+1.277,.314,.013,.164,PUTTY)
    box(x+1.989,-1.049,z+.839,.24,.027,.134,PUTTY)
    for i in range(3):
        bin(x-2.154+.566*i,-.444,12.508,r)
    bin(x-.279,-.517,12.495,r,True)

def bin(x,y,z,r,blue=False):
    m=M('364845','paint') if r.random()<.35 else M('303535','paint')
    lid=o.BLUE if blue else m
    with frame(x,y,z,r.uniform(-.208,.149)):
        V=[(a*W,b*D,h) for h,W,D in [(.077,.217,.24),(.919,.268,.307)] for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        mesh(V,[(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
        box(0.,0.,.943,.56,.657,.059,lid)
        box(0.,-.071,.974,.518,.456,.052,lid)
        box(0.,-.329,.934,.324,.067,.063,INK)
        box(0.,-.31,.767,.149,.029,.101,PUTTY)
        for s in (-1,1):
            beam((s*.201,.203,.094),(s*.272,.203,.094),.112,INK,14)


def terrace(n,W,Q,z,Z,ridge,pos):
    group(('Weston House' if n==241 else str(n))+'   •   Orchard Street')
    h=Z-z
    r=Random(99261+n)
    fabric=BUFF if n==241 else PARCH if n in (15,17,18,21,23) else (PLASTER if n%2==0 else CLOUD)
    xd=W*pos
    void=[]
    o.entrance(void,xd,z,n,n in (15,18,19,241))
    if n==241:
        for j in (-1,1):
            beam((xd+j*1.123,-.522,z+2.914),(xd,-.522,z+3.33),.081,INK,6)
            box(xd+j*.834,-.36,z+1.485,.182,.294,2.911,o.TAN)
    bays=6 if n==241 else 4 if n<20 and n!=15 else (3 if n==15 else 2)
    left=n<20
    height=h/3.
    for row in range(3):
        count=bays+1 if row==0 and n==241 else bays
        for j in range(count):
            x=W*(.139+.722*j/(count-1)) if left else W*(.204+.592*j/(count-1))
            if n==241:x=.827+(W-1.654)*j/(count-1)
            w=1.114 if n!=241 else 1.329
            if not row and abs(x-xd)<(1.522 if n in (15,18,19,241) else 1.261):continue
            sill=z+(.505, height+.396, 2.*height+.388)[row]
            H=height*(.61,.588,.492)[row]
            o.sash(void,x,sill,w,H,6607*n+row*21+j,k=2,tiers=2 if row==2 or n>20 else 3)
            if n in (15,16,241):
                for v in (-1,1):box(x+v*(w*.5+.073),-.014,sill+H*.5,.14,.11,H+.251,YORK if n==15 else o.TAN)
                block(x-w/2-.153,x+w/2+.153,-.085,.013,sill+H,sill+H+.156,o.TAN)
    o.wall(.0,W,10.428,Z,void,fabric)
    if n not in (20,22,23,24,241):
        for k in (1,2):o.courses(0,W,z+k*height-.122,True)
    o.courses(0,W,Z-.061)
    block(0,W,-.044,.12,Z-.029,Z+.058,LEAD)
    block(.003,W-.003,-.017,.019,10.874,z+.112,o.SKIRT if n in (16,17,19) else o.TAN)
    if left or n==241:o.angle(.0,z-.204,Z,1,o.TAN)
    o.pipe(W-.134,z-.16,Z-.058)
    for l,u in [(0,xd-.771),(xd+.771,W)]:
        if u-l>1.114:o.garden(l,u,z-.238,r,o.SKIRT if left else BLACK,deep=.874 if left else .692,clay=n in (16,20,21,23))
    if n in (16,19,20,241,15,24):
        nx=xd+.931 if xd<W/2 else xd-.931
        box(nx,-.073,z+1.19,.287,.037,.22,GILT)
        for i in range(1 if n==20 else r.choice((2,3))):
            x=W-.371-.594*i if xd<W/2 else .509+.592*i
            bin(x,-1.266,z-.193,r,i==1 and n in (15,24))
    core=[(x,max(.291,y)) for x,y in Q]
    depth=max(p[1] for p in core)
    eave=Z-.282
    prism(core,10.69,eave,fabric)
    face([(u,v,eave+.017) for u,v in core],LEAD)
    back=min(depth,8.836 if left else 8.167)
    mid=.497*back
    mesh([(.0,.35,eave),(W,.35,eave),(W,back,eave),(0,back,eave),(.0,mid,ridge),(W,mid,ridge)],
              [(0,1,5,4),(2,3,4,5),(3,0,4),(1,2,5)],[o.CLAY,o.CLAY,fabric,fabric])
    beam((0,mid,ridge),(W,mid,ridge),.103,o.CLAY)
    uf.stack(.352,mid,eave-.206,ridge+r.uniform(.941,1.626),n,r.choice((3,4,5)))
    amount=1 if 20<n<241 else 2 if n!=241 else 3
    for j in range(amount):
        x=(j+.52)*W/amount
        a=eave+.741
        Y=1.517 if n!=15 else 1.758
        with frame(x,Y,0.):
            void=[]
            o.sash(void,0,a,.81,.95,n*933+j,k=2)
            o.wall(-.53,.531,a-.235,a+1.065,void,WOOD,.241)
            box(0,.812,a+.465,1.05,1.241,1.167,WOOD)
            box(0,.76,a+1.074,1.192,1.811,.075,LEAD)
    if n==15:
        block(-.124,.0,.012,10.23,11.08,Z,CLOUD)
        o.pipe(.211,z-.137,Z)
        cyl(.378,-.213,13.319,.053,2.493,INK,12)
        with frame(.378,-.213,14.168,-pi/2):
            beam((0,-.161,0),(0,-.224,0),.319,M('AE3024'),36)
            box(0,-.231,0,.47,.018,.107,WOOD)


def along():
    # Corner return of the intermediate square, matching the bend in
    # the plinth. Close the former gap between Orchard 26 and the corner.
    group('Junction   •   shop return and plaque')
    a,t,W,Q=base(GARDEN,3,2)
    with frame(*a,0,t):
        v=[]
        o.entrance(v,W*.225,12.196,25,number=25)
        for row in range(3):
            for j,k in enumerate((.195,.502,.803)):
                if not row and not j:continue
                o.sash(v,W*k,(12.784,16.455,20.112)[row],1.173,(2.22,2.11,1.988)[row],29561+row*312+j,k=2)
        o.wall(0,W,10.891,23.112,v,PARCH)
        for H in (15.827,19.543,23.115):o.courses(0,W,H)
        salmon=M('CE7556','render.wash')
        o.garden(.045,W*.225-.784,12.029,Random(49),salmon,1.065)
        o.garden(W*.225+.756,W-.032,12.039,Random(42),salmon,.994)
        o.lantern(.424,16.517)
        o.slate(1.387,15.666,1.498,'ORCHARD STREET')
        o.pipe(.109,11.915,23.18)
        prism([(s,max(y,.317)) for s,y in Q],10.56,23.081,PARCH)
        face([(s,y,23.117) for s,y in Q],LEAD)
        for v in (1.126,W-1.126):uf.stack(v,4.,22.685,25.929,25,3)
        mesh([(.0,.4,23.),(W,.4,23.),(W,8.19,23.),(0.,8.19,23.),(.0,4.03,25.636),(W,4.03,25.636)],
          [(0,1,5,4),(2,3,4,5),(3,0,4),(1,2,5)],[o.CLAY,o.CLAY,CLOUD,CLOUD])
    for n,(idx,i,j,z,Z,ridge,pos) in ROW.items():
        a,t,W,Q=base(idx,i,j)
        with frame(*a,0,t):terrace(n,W,Q,z,Z,ridge,pos)
def build():
    uf.palette()
    along()
    end()
