"""Former Merchant Venturers College. Red brick, dressed surrounds, relief
carving, pointed arches, opening lights and spear-headed area railings.
All openings are left out of the outer wall. +Y in, Z above sea level.
"""
from kit import *
from college import stroke,disk,arch,ring
from harris import turn,block,cut
from frog_shops import wall,slats
import streetlife as st,terrace as t
from random import Random
M=t.M
CLAY=M('A65740','brick.school')
RED=M('984B3D','brick.school')
REPAIR=M('AB5C48','brick.school')
SAND=M('C7AC81','stone.portland')
PALE=M('D5BE9C','stone.portland')
HONEY=M('C4A477','stone.ashlar')
OLD=M('AB936F','stone.portland')
LEDGE=M('958360','stone.leached')
WET=M('82765E','stone.soiled')
CARVE=M('B1976F','stone.portland')
SHADOW=M('584833','trim')
ASH=M('726D62','trim')
LEAD=M('464644','metal')
BAND=M('332F2F','iron')
IRON=M('242327','iron')
RUST=M('90583A','rust')
JOIN=M('DFD9C7')
CREAM=M('E4DFCE','render')
BLACK=M('191A1B')
GILT=M('C8A666','metal')
GOLD=M('D2AF6D')
GREEN=M('347753')
PINE=M('143631')
STONE=M('9F988B','stone.leached')
SMOKE=M('4B514F','window')
CLEAR=M('8B99A0','plate.glass')
PANE=[M(h,'window') for h in ('617380','4D5A61','767979','636B6F','677274','5C6975')]
SILLS=(19.103,24.147,28.412)
HEADS=(22.387,27.18,30.968)
def group(label):setgroup('Merchant Venturers  /  Unity and Denmark','MV College  /  '+label)

def string(a,b,z,kind=0):
    # Combinations of projected hood, weathered sill and lower fillet.
    if kind==0:
        block(a,b,-.143,.128,z-.127,z+.084,LEDGE)
        block(a-.019,b+.019,-.187,.051,z+.059,z+.138,WET)
        block(a,b,-.084,.059,z-.223,z-.127,SAND)
        block(a,b,-.163,-.004,z-.106,z-.063,OLD)
    if kind==1:
        block(a,b,-.091,.121,z-.042,z+.065,OLD)
        block(a,b,-.128,.056,z+.046,z+.103,LEDGE)
    if kind==2:
        block(a,b,-.093,.115,z-.318,z+.045,HONEY)
        block(a,b,-.184,.124,z+.032,z+.111,WET)
        block(a,b,-.134,.067,z+.109,z+.154,LEDGE)
        block(a,b,-.127,.191,z-.381,z-.314,OLD)
        block(a,b,-.157,.047,z-.065,z-.023,SAND)

def fleuron(x,y,z,r,m=OLD,n=6):
    # Abbreviated lobes with a dark recess between them. Pine cone boss
    # below the springing and repeated flower stops on the hood moulds.
    beam((x,y,z),(x,y+.036,z),r*.817,SHADOW,12)
    for j in range(n):
        a=j*tau/n
        with frame(x,y,z,0,a):
            sphere(.568*r,-.207*r,0.,.486*r,.36*r,.25*r,m,6,4)
    sphere(x,y-.506*r,z,.318*r,.355*r,.318*r,SAND,6,4)

def pier(x,y,z,b):
    turn(x,y,[(z,.159),(z+.083,.157),(z+.12,.131),(z+.168,.144),(z+.213,.122),
              (z+.272,.084),(b-.275,.08),(b-.238,.11),(b-.195,.088),(b-.127,.158),
              (b-.057,.17),(b-.048,.182),(b,.181)],OLD,14)
    for k in range(4):
        a=.183+k*.883
        fleuron(x+.119*cos(a),y-.119*sin(a),b-.126,.068,SAND,4)
def pointed(x,z,w,h,keystone=False,big=False):
    # Continuous voussoirs divided by radial joints. This is a moulding
    # applied to a blind arcade or the edge of an actual recessed reveal.
    pts=arch(x,z,w,h,13)
    s=1.35 if big else 1
    stroke(pts,-.072,.286,.235*s,SAND)
    for b,w1,y,th,m in [(-.119,.029,-.179,.103,OLD),(-.066,.034,-.201,.114,LEDGE),
            (.021,.067,-.213,.103,PALE),(.081,.034,-.208,.082,LEDGE),
            (.127,.05,-.171,.214,SAND)]:
        stroke(arch(x,z,w+2*s*b,h+s*b,13),y,th,w1*s,m)
    for j in (3,6,10,16,20,23):
        u,v=pts[j];a=(pts[j+1][0]-pts[j-1][0]);b=pts[j+1][1]-pts[j-1][1]
        with frame(u,-.249,v,0,-atan2(b,a),0):
            box(0,0,0,.011,.025,.244*s,ASH)
    if keystone:
        for u in (x-w*.5,x+w*.5):fleuron(u,-.257,z,.157,OLD,6)

def trefoil(x,z,w,y,high=False):
    # Three small cusps inside a square spandrel. No font, image or
    # camera-facing surfaces. The back of the recess is stained sandstone.
    W=w*.5;h=w*(.384 if high else .287)
    shape=[(x-W,z),(x-W,z+.28*h)]
    for i in range(1,19):
        a=pi*i/18
        shape.append((x-W*cos(a),z+h*(.28+.72*sin(a))))
    shape.append((x+W,z))
    cut(shape,y,y+.036,SHADOW if high else OLD)
    stroke(shape,y-.028,.062,.044,PALE)
    p=[]
    for k in range(3):
        for i in range(8):
            a=pi*i/7
            p.append((x+(k-1)*w*.278-cos(a)*w*.139,z+(.03+.32*sin(a)+.26*(k==1))*h))
    stroke(p,y-.041,.071,.041,SAND)
    for j in (-1,1):
        sphere(x+j*.137*w,y-.063,z+.041*h,.032,.033,.05,OLD,6,4)

def shaft(x,z,Z,width,m,quoins=True):
    # Fine bedded blocks with alternating long and short stones.
    count=max(2,round((Z-z)/.354))
    for i in range(count):
        d=width+(.13 if quoins and i%2==1 else 0.)
        t=(Z-z)/count
        off=1 if x>0 else -1
        box(x+off*(d-width)*.5,.036,z+t*(i+.5),d,.108,t-.006,
            m if i%5 else OLD)
def vent(x,z,w,n=2):
    block(x-w/2-.104,x+w/2+.104,-.094,.079,z-.131,z+.285,HONEY)
    for i in range(n):
        a=x-w/2+w*(i+.5)/n;d=w/n-.108
        box(a,-.107,z+.093,d,.037,.189,BLACK)
        box(a,-.134,z+.002,d,.051,.026,WET)
        K=max(2,round(d/.074))
        for k in range(K):
            box(a+d*((k+.5)/K-.5),-.129,z+.095,.015,.014,.169,IRON)
        for q in (-1,1):
            box(a+q*d*.5,-.138,z+.096,.025,.061,.195,SAND)
def opening(holes,x,z,Z,w,n,seed,top=False,vented=False,blind=False,shop=False,
            casing=True,high=False,arched=False):
    # Glazing recessed by a deep stone reveal. Hung sashes below a
    # 3x2 transom light. Randomness is local to the window, not the city.
    holes.append((x-w/2,x+w/2,z,Z))
    with frame(x,0,0):
        r=Random(seed)
        pitch=w/n
        head=Z-min((Z-z)*.225,.487 if not top else .391)
        if casing:
            for j in (-1,1):
                shaft((w/2+.13)*j,z-.123,Z+.153,.277,SAND)
                box(j*(w/2+.017),.071,(z+Z)*.5,.115,.336,Z-z+.194,OLD)
                box(j*(w/2-.014),-.046,(z+Z)*.5,.066,.151,Z-z+.183,PALE)
                box(j*(w/2+.083),-.112,(z+Z)*.5,.041,.059,Z-z+.15,OLD)
            for b,h,y,d,m in [(z-.083,.156,.029,.387,LEDGE),(z-.009,.072,-.063,.214,PALE),
                              (Z+.102,.219,.058,.321,HONEY),(Z+.027,.096,-.068,.143,SAND)]:
                box(0,y,b,w+.541,d,h,m)
            if high:
                box(0,-.031,Z+.248,w+.646,.259,.113,LEDGE)
                box(0,-.117,Z+.308,w+.751,.225,.043,SAND)
        if vented:vent(0,Z+(.361 if high else .264),w,n)
        if top:
            box(0,-.05,Z+.188,w+.179,.109,.311,CARVE)
            box(0,-.108,Z+.371,w+.533,.197,.088,LEDGE)
        for k in range(n+1):
            left=pitch*k-w/2
            box(left,.109,(Z+z)*.5,.107,.236,Z-z,JOIN)
            if k and k<n:
                box(left,.031,(Z+z)*.5,.141,.263,Z-z+.013,OLD)
                box(left,-.106,(Z+z)*.5,.092,.077,Z-z+.028,PALE)
            if k==n:continue
            a=left+.049;b=left+pitch-.049;c=(a+b)/2
            if top:trefoil(c,Z+.107,pitch-.021,-.134)
            blank=blind or r.random()<.137
            m=CLEAR if shop else r.choice(PANE) if not blank else r.choice([
                M('A79F91'),M('C7BFAC'),M('D4CFC1'),M('8E8782')])
            zc=z+(head-z)*.511
            if not shop:
                block(a,b,.174,.22,z,head,m)
            if not blind:
                face([(a,.14,z),(b,.14,z),(b,.14,head),(a,.14,head)],CLEAR)
            block(a,b,.161,.218,head,Z,SMOKE if not blind else m)
            for v in (a,b):box(v,.101,(z+Z)/2,.052,.121,Z-z,JOIN)
            for v in [z+.032,head,Z-.032]+([] if blind else [zc]):
                box(c,.089,v,b-a,.142,.054,JOIN if v!=head else SAND)
            box(c,.025,head,b-a,.158,.112,SAND)
            box(c,-.082,head,b-a,.086,.061,OLD)
            if not blind:
                box(c,.051,zc+.039,b-a,.086,.029,JOIN)
                box(c,.014,zc-.019,b-a,.087,.019,ASH)
                for j in (-1,1):
                    box(c+(b-a)*j/6,.113,(head+Z)/2,.024,.043,Z-head-.059,JOIN)
                box(c,.109,(head+Z)/2,b-a,.055,.021,JOIN)
                if blank and r.random()<.586:
                    for i in range(1,17):box(c,.147,z+i*(head-z)/17,b-a,.025,.011,ASH)
        if not shop:
            block(-w*.5,w*.5,.287,.395,z,Z,BAND)

def drain(x,b,z=32.31,out=.199):
    y=-out
    cyl(x,y,(b+z)*.5,.069,z-b,BAND,12)
    cyl(x,y,b+.501,.088,1.012,IRON,12)
    for Z in np.arange(b+.889,z-.17,2.333):
        cyl(x,y,Z,.082,.083,IRON,12)
        box(x,y/2,Z,.117,-y,.039,LEAD)
        box(x,-.074,Z,.235,.134,.072,IRON)
    turn(x,y,[(z-.361,.07),(z-.171,.128),(z-.084,.146),(z,.147)],BAND,12)
    box(x,y+.052,z-.043,.305,.246,.06,LEAD)

def grille(x,y,a,b,z,Z,full=True):
    # Upright posts on stepped level sections. Lower plinth follows the
    # changing pavement grade. Retain gaps for both stairs and the drive.
    if b<=a:return
    N=max(1,round((b-a)/.143));step=(b-a)/N
    for k in range(N+1):
        u=x+a+k*step
        big=k in (0,N) or k%13==0
        r=.026 if big else .013
        cyl(u,y,(z+Z)/2,r,Z-z,IRON,8)
        cyl(u,y,Z-.063,.033 if big else .022,.036,BAND,8)
        if big:
            cyl(u,y,Z,.037,.069,BAND,8)
            sphere(u,y,Z+.046,.042,.042,.061,LEAD,8,5)
            cyl(u,y,Z+.119,.034,.122,IRON,6,.001)
        else:
            cyl(u,y,Z+.023,.033,.137,IRON,5,.001)
        if full and k!=N:
            ring(u+step*.5,y,Z-.155,step*.451,.008,IRON,10)
    for h in (z+.067,Z-.235,Z-.076):
        box(x+(a+b)*.5,y,h,b-a+.055,.037,.031,BAND)
