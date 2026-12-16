"""The stepped Georgian terrace on the NW side of Unity Street.
No.3 spans two OSM objects. Keep the modern roof apparent in the EA DSM.
The other houses have paired pitches. Open front rooms, rear courts and
the decorative carving are estimates, not an interior survey.
"""
from kit import *
import terrace as t
import unity_site as u
from harris import cut,block
from college import stroke
from random import Random
GROUP='Unity Street  /  Georgian terrace'
NAMES={1:'Golden Crane',3:'Arclight House',4:'fanlight and area',5:'Unity Street Chambers',
       6:'blue door',7:'Unity Centre',8:'stepped parapet',9:'lower pair'}
def group(n,which):
    setgroup(GROUP,'Unity %02d  /  '%n+NAMES[n]+'  •  '+which)
def palette():
    global bath,light,old,pale,paper,grey,soot,lead,moss,rust,iron,blue,black,bronze,cream,ash,wood,oxide,pane,ink,thin,cill,coal,deep,mortar,reed,steel,amber
    t.init()
    def m(s,k='paint'):return t.M(s,k)
    bath=m('CCB995','stone.ashlar');light=m('D3C5A9','stone.portland')
    old=m('B3A280','stone.portland');pale=m('E4DED1','render')
    paper=m('D4CABB','render');grey=m('897F72','stone.portland')
    soot=m('736A53','stone.leached');lead=m('635F57','metal')
    moss=m('66796A','verdigris');rust=m('85513F','brick')
    iron=m('2F3437','iron');blue=m('183364');black=m('171E27')
    bronze=m('A17943','metal');cream=m('E7E1D2');ash=m('BAAC95','stone.ashlar')
    wood=m('46342A');oxide=m('9E6044','slate')
    pane=m('ADBAC4','plate.glass');ink=m('151C22')
    thin=m('414449');cill=m('9A8976','stone.portland');coal=m('444746','concrete')
    deep=m('292721','trim');mortar=m('887D71','trim');reed=m('769096','glass')
    steel=m('958C7B','metal');amber=m('FFD99E','glow')

def edges(a,b,z,profile):
    for dz,h,projection,m in profile:
        box((a+b)/2,-projection/2+.056,z+dz,b-a,.118+projection,h,m)
def body(a,b,lo,hi,m,back=.347,y=0):
    block(a,b,y,back,lo,hi,m)
def vault(x,r,h,rise,n=16):
    return [(x+t*r,h+rise*(1.-t*t)) for t in np.linspace(-1.,1.,n+1)]
def spring(x,z,w,h,n=18):
    return [(x-w*cos(a*pi/n),z+h*sin(a*pi/n)) for a in range(n+1)]
def strip(pts,y,depth,w,m):
    stroke(pts,y,depth,w,m)
def rolled(x,z,w,high,ring=.091,short=False):
    q=vault(x,w/2,z,high)
    strip(q,-.037,.13,ring,cill)
    # Individually spaced, tapering keys interrupt the rusticated beds.
    if short:return
    for i in range(5):
        a=(i/5-.5)*w;b=a+w/5
        def at(t):return z+high*(1-(2*t/w)**2)+.005
        cut([(x+a+.006,at(a)),(x+b-.006,at(b)),(x+b*1.362-.007,z+.496),(x+a*1.362+.004,z+.496)],-.189,-.011,light if i==2 else old)
def ceilband(x,z,width,h,slight=False):
    # A pulvinated frieze, little fillets and a full depth pediment.
    for e,H,D,M in ((-.159,.134,.314,old),(-.068,.055,.369,light),(.012,.086,.473,cill),(.076,.052,.526,light)):
        box(x,-D*.466,z+e,width+.068,D,H,M)
    if slight:
        p=vault(x,width/2,z+.082,h)
    else:p=[(x-width*.5,z+.082),(x,z+h+.082),(x+width*.5,z+.082)]
    cut(p,-.294,.015,light)
    for e,w,D,M in ((.024,.072,.5,old),(.082,.055,.549,light),(.139,.049,.611,cill),(.177,.027,.629,lead)):
        strip([(u,v+e) for u,v in p],-.462*D,D,w,M)

def quoins(x,side,z0,z1,w=.431,deep=False,colour=None):
    n=max(2,round((z1-z0)/(.308 if deep else .266)))
    h=(z1-z0)/n
    for i in range(n):
        L=w*(1 if i%2==1 or not deep else 1.41)
        box(x+side*L*.5,-.047,z0+(i+.5)*h,L,.223,h-(.014 if deep else .026),colour or light)
        if deep:box(x+side*L*.5,-.122,z0+(i+.98)*h,L,.09,.018,old)

def ashlar(a,b,lo,hi,no,m):
    # Lay horizontally from one opening to the next. Reveal the mortar
    # between chamfered blocks and stagger the perpendicular joints.
    if b-a<.09:return
    body(a,b,lo,hi,mortar,.364,.047)
    h=.315 if no==4 else .357
    Z=u.LEVELS[no][0]-.169
    i0=floor((lo-Z)/h);i1=ceil((hi-Z)/h)
    for i in range(i0,i1):
        z=max(lo+.002,Z+i*h+.013);t=min(hi-.002,Z+(i+1)*h-.013)
        if t<z+.025:continue
        span=.819 if no==4 else .944
        first=(.44 if i%2==0 else .014)
        line=[a]+[first+k*span for k in range(15) if a+.145<first+k*span<b-.145]+[b]
        for X,Y in zip(line,line[1:]):
            s=(X+Y)/2
            box(s,-.001,(z+t)/2,Y-X-.011,.139,t-z,m)
            box(s,-.032,(z+t)/2,Y-X-.034,.114,max(.012,t-z-.034),m)

def sash(x,z,w,h,n,m,seed,blind=0,upper=False,arc=False,y=0.,join=None,base=False):
    """Full recess, two rails at the meeting, a blind inside the glass.
    m/n describe panes, including the shorter 3-over-6 attic joinery.
    """
    rr=Random(seed);M=join or cream;Y=y+.112
    L=x-w*.5;R=x+w*.5
    box(x,y+.404,z+h*.5,w+.014,.128,h+.009,deep)
    box(x,Y+.056,z+h*.5,w-.084,.052,h-.092,rr.choice(t.GLAZES))
    # Vary transmittance and age between individual sashes.
    lo=3 if m==3 else 2 if m>=2 else 1;hi=3 if m==3 else 1 if (upper or m==1) else 2
    q=h*(lo/(lo+hi))
    if blind:
        B=h*min(.925,blind)
        tint=rr.choice([t.IVORY,old,t.TRIM,steel,deep])
        box(x,Y+.023,z+h-B*.5-.034,w-.094,.018,B,tint)
        box(x,Y+.014,z+h-B-.033,w-.087,.019,.025,grey)
        if blind>.4:
            for j in range(int((B-.039)/.052)):
                box(x,Y+.007,z+h-.069-j*.052,w-.109,.012,.007,t.SOOT)
    for v in (-1,1):
        box(x+v*(w/2-.034),Y-.019,z+h*.5,.069,.142,h,M)
        box(x+v*(w/2-.08),Y-.064,z+h*.5,.029,.063,h-.087,M)
        box(x+v*(w/2-.014),Y-.128,z+h*.5,.026,.038,h+.023,M)
    for a,b,tier,d in [(0,q,lo,Y-.039),(q,h,hi,Y-.006)]:
        for u0 in (a+.026,b-.026):box(x,d,z+u0,w-.123,.061,.049,M)
        for j in range(1,tier):box(x,d,z+a+(b-a)*j/tier,w-.142,.054,.023,M)
        for j in range(1,n):box(L+.076+(w-.152)*j/n,d,z+(a+b)*.5,.024,.046,b-a-.033,M)
    if arc:
        head=vault(x,w*.5,z+h,.113)
        cut(head,Y+.019,Y+.09,t.GLAZES[0]);strip(head,Y-.016,.096,.067,M)
        for j in range(1,n):box(L+w*j/n,Y-.011,z+h+.042,.026,.061,.107,M)
    if base:
        box(x,Y-.054,z+q*.486,w-.168,.012,q-.11,reed)
    if m==3:
        box(x,-.017,z-.027,w+.122,.182,.061,cream)
        box(x,-.023,z+.004,w+.132,.204,.024,paper)
    else:
        box(x,-.038,z-.035,w+.251,.279,.091,cill)
        box(x,-.03,z+.008,w+.268,.294,.034,light)
def casing(x,z,w,h,pale=False):
    # Superimposed fillets and two projecting sill blocks.
    for s in (-1,1):
        for t0,width,d,M in ((.049,.101,.113,light),(.114,.029,.139,cill),(.156,.061,.192,light)):
            box(x+s*(w/2+t0),-.016,z+h/2,width,d,h+.105,M)
        box(x+s*w*.531,-.09,z-.126,.162,.211,.181,old)
        box(x+s*w*.531,-.122,z-.093,.18,.224,.051,light)
    for a,W,H,d,M in ((.05,.37,.123,.175,light),(.139,.398,.067,.219,old)):
        box(x,-.022,z+h+a,w+W,d,H,M)
    box(x,-.105,z-.012,w+.454,.224,.067,light)

def topfloor(n,a,b,axes,mt,project=0.):
    band,top=u.LEVELS[n][:2]
    arc=n in (1,6,7)
    casing_on=n in (3,4)
    w=1.144 if n!=4 else 1.223
    z1=band+.634;z2=band+3.998
    h1=2.143;h2=1.393
    if n==1:z1=band+.325;z2=band+3.924
    if n==3:z1=band+.633;z2=band+4.084
    if n in (5,6,7):z1=band+.616;z2=band+4.003
    if n in (8,9):z1=band+.421;z2=band+3.879;h1=2.229;h2=1.827
    with frame(0,-project,0):
        lo=band
        for j,(z,h) in enumerate(((z1,h1),(z2,h2))):
            body(a,b,lo,z,mt)
            left=a
            for k,x in enumerate(axes):
                body(left,x-w/2,z,z+h+.163,mt)
                left=x+w/2
                real_arc=arc and (not j or n==1)
                if real_arc:
                    p=vault(x,w/2,z+h,.113)
                    cut(p+[(x+w*.5,z+h+.163),(x-w*.5,z+h+.163)],0,.387,mt)
                    strip(p,-.021,.066,.048,light)
                else:body(x-w/2,x+w/2,z+h,z+h+.163,mt)
                seed=579*n+round(x*151)+11*j
                r=Random(seed)
                sash(x,z,w,h,1 if n in (4,5) else 3,1 if n==5 else 3 if n in (8,9) and not j else 2,seed,
                     r.choice([0.,0.,.067,.18,.353,.67]),j,real_arc)
                if casing_on:casing(x,z,w,h)
                if n==4:
                    for y0 in (z+.467,z+h*.842):
                        box(x,-.062,y0,w+.048,.044,.026,steel)
            body(left,b,z,z+h+.163,mt)
            lo=z+h+.163
        body(a,b,lo,top-.157,mt)
        edges(a,b,top,[
            (-.62,.134,.111,cill),(-.506,.091,.196,light),(-.436,.051,.223,old),
            (-.351,.127,.283,light),(-.146,.285,.088,paper),(.022,.079,.167,old),(.076,.041,.205,lead)])
        if n in (1,3,4,5,6):
            if n==3 and project:
                quoins(a,1,band,top-.665,.318,True)
                quoins(b,-1,band,top-.665,.322,True)
            elif abs(a)<.011 and n!=1:
                quoins(a,1,band,top-.69,.374)
            if abs(b-u.shape(n)[2])<.011 and n in (1,3,4,5):
                quoins(b,-1,band,top-.641,.357)


def door(n,x,z,w,h,y,green,leaf=1,glass=False):
    """Deep door stops, muntins, a projecting letter flap and brass furniture."""
    from college import ring
    box(x,y+.093,z+h/2,w+.012,.15,h,deep)
    for s in (-1,1):box(x+s*(w/2-.048),y-.067,z+h/2,.105,.172,h+.094,green)
    box(x,y-.062,z+h-.057,w,.193,.111,green)
    for i in range(leaf):
        l=(w-.19)/leaf;X=x+(i+.5-leaf*.5)*l
        box(X,y-.037,z+h*.498,l-.018,.12,h-.129,green)
        for dz,width,thick in ((.102,.118,.118),(.318*h,.193,.106),(.79*h,.129,.11),(h-.173,.133,.111)):
            if glass and abs(dz-.79*h)<.002:continue
            box(X,y-.071,z+dz,l-.029,thick,width,green)
        for side in (-1,1):
            box(X+side*(l/2-.083),y-.094,z+h*.48,.144,.097,h-.135,green)
        if glass:
            box(X,y-.111,z+h*.642,l-.244,.027,h*.525,reed)
            for a in (-1,1):box(X+a*(l/2-.134),y-.129,z+h*.642,.044,.052,h*.563,green)
            box(X,y-.112,z+h*.337,l-.204,.078,.039,green)
            box(X,y-.088,z+.364,l-.259,.113,.318,green)
        else:
            box(X,y-.11,z+h*.476,.099,.077,h-.215,green)
            for dz,H in ((.18,h*.302-.23),(.318*h+.097,.422*h),(.804*h,h*.14-.116)):
                for side in (-1,1):
                    L=l/2-.174
                    if L<.065:continue
                    X0=X+side*(L/2+.056)
                    box(X0,y-.111,z+dz+H/2,L,.051,H,green)
                    box(X0,y-.13,z+dz+H/2,L-.056,.061,H-.069,green)
            if i==0:
                box(X,y-.162,z+h*.333,min(l*.57,.328),.043,.081,bronze)
                box(X,y-.181,z+h*.344,min(l*.49,.307),.029,.028,deep)
                ring(X,y-.196,z+h*.673,.078,.022,t.BRASS,14)
                sphere(X,y-.182,z+h*.701,.044,.035,.056,bronze,8,4)
        k=X+(l/2-.084)*(1 if i==0 else -1)
        if leaf>1 or glass:
            beam((k,y-.192,z+.794),(k,y-.192,z+1.241),.018,bronze)
            for e in (.825,1.219):beam((k,y-.192,z+e),(k,y-.096,z+e),.014,bronze)
        else:
            sphere(k,y-.172,z+1.011,.044,.039,.041,t.BRASS,8,4)
            box(k,y-.131,z+1.014,.064,.041,.138,bronze)
        box(X,y-.149,z+.077,l-.028,.024,.121,bronze if n in (3,4,6) else green)
def ionic(x,z,w,h,deep_cap,mt):
    # A blocked surround with projecting impost, flutes and volutes.
    from college import ring
    for side in (-1,1):
        X=x+side*(w/2+.203)
        box(X,-.09,z+h/2,.367,.33,h,mt)
        box(X,-.213,z+h/2,.235,.152,h-.253,old)
        for a in range(6):
            cyl(X+(a-2.5)*.044,-.286,z+h*.475,.017,h-.428,light,6)
        for f in (.255,.498,.736):
            box(X,-.139,z+h*f,.365,.383,.181,mt)
            box(X,-.236,z+h*f,.342,.222,.137,light)
        for dz,W,H,D,M in [(.104,.421,.243,.411,cill),(.24,.383,.062,.38,mt),(.286,.337,.044,.336,light),
                           (h-.227,.291,.066,.403,cill),(h-.158,.376,.083,.439,mt),(h-.032,.462,.109,.483,light)]:
            box(X,-D*.379,z+dz,W,D,H,M)
        if deep_cap:
            for k in (-1,1):
                a=X+k*.143
                beam((a,-.388,z+h-.131),(a,-.283,z+h-.131),.077,old,12)
                ring(a,-.398,z+h-.131,.065,.017,light)
                ring(a,-.404,z+h-.131,.037,.014,light,10)
                sphere(a,-.413,z+h-.131,.018,.011,.018,light,8,4)
        box(x+side*(w/2+.031),-.071,z+h*.49,.079,.188,h,light)

def steps(n,x,w,z,count,rail=False):
    Y=.334+.255*(count-1)
    foot=u.terrain(n,x,-Y)
    rise=(z-foot)/count
    assert .019<rise<.214,(n,foot,z,count)
    base=coal if n in (5,7) else grey
    for i in range(count):
        a=i*.255-Y;b=(i+1)*.255-Y if i<count-1 else .695
        W=w+.257+.041*(count-i)
        level=foot+(i+1)*rise
        block(x-W*.5,x+W*.5,a,b,foot-.141,level,base)
        box(x,a+.092,level-.017,W+.021,.233,.048,light if n in (1,3) else cill)
    if not rail:return
    for side in (-1,1):
        a=x+side*(w/2+.106)
        for b,lev in ((-Y+.083,foot+rise),(-.202,z)):
            cyl(a,b,lev+.435,.028,.911,iron)
            cyl(a,b,lev+.075,.05,.142,iron)
            sphere(a,b,lev+.961,.051,.051,.051,iron)
        h=z+.909
        beam((a,-Y-.018,foot+rise+.851),(a,-.221,h),.026,iron)
        beam((a,-.221,h),(a,.065,h),.026,iron)
        for i in range(1,2*count-1):
            f=i/(2*count-1)
            b=(-Y+.079)*(1-f)-.209*f
            lev=(foot+rise)*(1-f)+z*f
            cyl(a,b,lev+.399,.011,.922,iron,6)

def entry(n,x,z,w,mt):
    high=u.LEVELS[n][0]
    green={1:ink,3:cream,4:t.M('253833'),5:ink,6:blue,7:t.M('142D41'),8:t.M('1B3975'),9:ink}[n]
    arc=n in (4,6,7,8,9)
    glazing=n in (3,4,5)
    leaf=2 if n in (3,4) else 1
    H=min(2.373,high-z-(1.026 if n in (1,8,9) else 1.296))
    if n==5:H=2.31
    if n in (3,4):H=2.506
    end=min(high-.709,z+H+(.738 if arc else .446))
    if n==1:end=high-.688
    if n in (8,9):end=z+H+w*.439
    # The ceiling behind the lunette and the full depth of the jambs.
    block(x-w/2,x+w/2,-.036,.522,end+.005,high-.023,mt)
    for side in (-1,1):box(x+side*(w/2+.014),.278,(z+end)/2,.115,.62,end-z+.096,mt)
    Y=.457 if n in (1,3) else .316
    door(n,x,z,w,H,Y,green,leaf,glazing)
    block(x-w/2,x+w/2,.532,.767,z+H,end+.017,deep)
    if arc:
        rise=end-z-H
        head=spring(x,z+H,w*.5,rise)
        cut(head+[(x+w*.5,end+.164),(x-w*.5,end+.164)],-.069,.474,mt)
        cut(head,Y-.061,Y+.052,reed)
        strip(head,-.078,.186,.103,light)
        strip(head,Y-.074,.129,.056,green)
        for j in range(1,8):
            a=pi*j/8;c=cos(a);s=sin(a)
            beam((x+.184*c,Y-.116,z+H+.14*s),(x+w*.5*c,Y-.116,z+H+rise*s),.014,cream)
        strip(spring(x,z+H,.192,.143,10),Y-.109,.053,.042,cream)
        box(x,Y-.083,z+H,w,.123,.059,cream)
    else:
        box(x,Y-.028,(z+H+end)/2,w,.061,end-z-H,reed)
        for k in (-1,1):box(x+w*.181*k,Y-.058,(z+H+end)/2,.042,.101,end-z-H,green)
        box(x,Y-.07,end-.05,w,.188,.074,green)
    if n<=7:
        ionic(x,z,w,end-z+.032,n in (1,3,4),mt)
        ceilband(x,end+.173,w+1.073,.301 if n in (5,7) else .359,n in (5,7))
    else:
        for side in (-1,1):
            X=x+side*(w/2+.098)
            box(X,-.025,z+H/2,.2,.264,H,light)
            box(X,-.083,z+H,.288,.275,.128,old)
    steps(n,x,w,z,{1:1,3:1,4:5,5:5,6:4,7:4,8:4,9:4}[n],n in (4,5,6,7,8,9))
    block(x-w/2,x+w/2,.111,1.244,z-.776,z-.012,coal)
    X=x+w/2+.216;Y=-.363 if n<8 else -.188
    box(X,Y*.5,z+1.435,.168,abs(Y),.256,ink)
    box(X,Y,z+1.435,.186,.059,.302,bronze)
    label(str(n),X,Y-.034,z+1.471,.153,ink,font='Roman')
    for dz in (1.321,1.344,1.372):
        box(X,Y-.033,z+dz,.119,.008,.009,ink)


def railing(n,a,b,stone=False):
    if b-a<1.06:return
    Y=-.876 if n!=5 else -1.047
    za=u.terrain(n,a,Y);zb=u.terrain(n,b,Y)
    m=old if stone else coal
    h=max(za,zb)+(.385 if stone else .199)
    block(a,b,Y-.137,Y+.126,min(za,zb)-.195,h,m)
    box((a+b)/2,Y,h+.043,b-a+.057,.304,.092,cill)
    for x in (a,b):
        block(x-.098,x+.098,Y,.069,min(za,zb)-.158,h+.037,m)
    W=b-a;H=.654 if stone else .794
    for i in range(round(W/1.988)+1):
        x=a+i*W/round(W/1.988)
        if stone:
            box(x,Y,h+H*.55,.334,.308,H+.111,light)
            box(x,Y,h+H+.151,.39,.401,.167,old)
        else:
            cyl(x,Y,h+H*.57,.029,H+.214,iron,8)
            sphere(x,Y,h+H+.211,.043,.043,.045,iron,8,4)
    for i in range(round(W/(.234 if stone else .134))):
        x=a+(i+.5)*W/round(W/(.234 if stone else .134))
        if stone:
            from harris import turn
            turn(x,Y,[(h+v,r) for v,r in ((.064,.084),(.15,.087),(.17,.052),(.242,.078),(.333,.086),(.476,.055),(.53,.056),(.576,.082),(.693,.078))],bath,8)
        else:
            box(x,Y,h+.492,.022,.024,.856,iron)
            cyl(x,Y,h+.948,.032,.118,iron,5,.003)
    for v in (.169,H+.063):
        box((a+b)/2,Y,h+v,W,.257 if stone else .046,.112 if stone else .04,old if stone else iron)
    for x in (a,b):
        box(x,Y*.56,h+H+.063,.167 if stone else .046,abs(Y)*1.026,.102 if stone else .04,old if stone else iron)

def house(n,W,mt,low):
    z0,top,_,_,z=u.LEVELS[n]
    x=u.entrance(n);dw=1.606 if n==4 else 1.312 if n in (6,7) else 1.229
    Z=z0-3.073
    H=2.195 if n in (4,5) else 2.116
    w=1.211
    left=0.
    for k in range(3):
        if (n<=7 and k==0) or (n>=8 and k==2):
            X=x;D=dw
            if x-dw/2-left>.055:
                if n<=7:ashlar(left,x-dw/2,low,z0,n,mt)
                else:body(left,x-dw/2,low,z0,mt)
            entry(n,x,z,dw,mt)
        else:
            X=W*(k+.5)/3;D=w
            L=X-w/2;R=X+w/2
            if n<=7:
                ashlar(left,L,low,z0,n,mt)
                ashlar(L,R,low,Z,n,mt)
                ashlar(L,R,Z+H+.147,z0,n,mt)
            else:
                body(left,L,low,z0,mt)
                body(L,R,low,Z,mt)
                body(L,R,Z+H+.147,z0,mt)
            join=t.M('E5E3D6') if n!=7 else ink
            sash(X,Z,w,H,1 if n in (4,5) else 3,1 if n in (4,5) else 2,
                 18*n+k,.118 if n<=5 else .631,False,True,.047,join,n<8)
            p=vault(X,w*.5,Z+H,.113)
            cut(p+[(R,Z+H+.169),(L,Z+H+.169)],-.031,.351,mt)
            rolled(X,Z+H,w,.117,.063,n>=8)
            if n==4:
                for b in (Z+.391,Z+.806):
                    box(X,-.133,b,w+.195,.057,.028,steel)
                    for s in (-1,1):box(X+s*(w*.5+.082),-.093,b,.055,.128,.084,steel)
        left=X+D*.5
    if n<=7:ashlar(left,W,low,z0,n,mt)
    else:body(left,W,low,z0,mt)
    for a,b in [(0,x-dw*.5-.186),(x+dw*.5+.186,W)]:
        if b-a<.531:continue
        edges(a,b,z0,[(-3.273,.163,.148,cill)])
        if n in (5,6,8,9) and b-a>1.19:railing(n,a+.118,b-.131,n==5)
        elif n!=4:block(a,b,-.144,.158,low,z-.11,coal)
    if n in (5,7):
        plate=ink if n==7 else t.BRASS
        X=x+1.201;zz=z+1.476
        box(X,-.126,zz,.714,.123,.373,plate)
        for i,word in enumerate(('UNITY','CENTRE') if n==7 else ('UNITY STREET','CHAMBERS')):
            label(word,X,-.193,zz+.061-.114*i,.107,cream if n==7 else ink,0,.648,'Roman')
    if n==4:quoins(W,-1,low,z0-.136,.376,True)

def crane(W,low):
    n=1;high,top,_,_,z=u.LEVELS[n]
    x=u.entrance(n);w=1.255;A=2.799;B=W-.212
    L=x-w/2;R=x+w/2
    for a,b in [(0,L),(R,A),(B,W)]:ashlar(a,b,low,high,1,bath)
    entry(n,x,z,w,light)
    X=(A+B)/2;D=B-A;H=high-.876;floor=16.956
    plate=t.M('131715');G=t.M('D5B676','metal')
    block(A,B,-.119,.361,low,floor,plate)
    block(A,B,.037,.443,H,high,bath)
    for k in (-1,1):
        a=X+k*(D/2-.088)
        box(a,-.037,(H+floor)/2,.188,.319,H-floor,plate)
        box(a,-.098,floor+.192,.26,.332,.485,ink)
    box(X,-.067,H+.366,D+.162,.351,.797,plate)
    for dz in (.008,.734):box(X,-.242,H+dz,D+.182,.059,.032,bronze)
    label('G O L D E N   C R A N E',X-.247,-.256,H+.37,.333,G,0,D*.78,'Light')
    # A folded brass wing over the entrance.
    for a,k in ((.038,1),(-.023,.849),(-.079,.646)):
        V=X+D*.385
        cut([(V-.263*k,H+.488+a),(V,H+.405+a),(V+.257*k,H+.483+a),
             (V,H+.348+a)],-.289,-.253,G)
    C=B-1.28
    for a in (A+.151,C):
        box(a,-.018,(H+floor)/2,.089,.226,H-floor,plate)
    z1=floor+.452
    block(A,C,-.119,.306,low,z1,ink)
    box((C+A)/2,-.04,z1,C-A+.126,.33,.098,plate)
    Frost=t.M('A9B7AD','paint')
    for j in range(2):
        a=A+.183+j*(C-A-.206)/2;d=(C-A-.206)/2
        box(a+d/2,.032,(H+z1)/2,d-.027,.021,H-z1,pane)
        box(a+d/2,.052,z1+.709,d-.03,.031,1.417,Frost)
        for z2 in (z1+1.353,z1+1.402):box(a+d/2,-.001,z2,d-.052,.009,.018,t.IVORY)
        box(a,.007,(H+z1)/2,.047,.112,H-z1,ink)
    box((A+C)/2,.927,H-.287,C-A-.253,1.427,.078,cream)
    block(A,B,.188,2.373,floor-.16,floor,wood)
    block(A,B,1.693,2.327,floor,H,deep)
    block(C-.061,C+.058,-.098,.915,floor,H,ink)
    E=(C+B-.178)*.5
    terracotta=t.M('B36034','paving')
    door(n,E,16.931,B-.18-C,2.373,.624,plate,1,True)
    for i in range(3):
        box(E,-.307+i*.316,16.615+.117*i,B-C-.116,.335,.175,terracotta)
    box(E,.528,16.846,B-C-.144,.367,.174,terracotta)
    box(E,.504,19.559,B-C-.172,.225,.567,plate)
    label('GOLDEN CRANE',E,.411,18.46,.116,G,0,.716,'Light')
    label('1',E,.367,19.55,.197,G,0,.272,'Roman')
    shoplight((A+C)/2,.536,H-.353,C-A-.446,32)

def arclight(W,low):
    n=3;high,top,_,_,z=u.LEVELS[n]
    x=W/2;w=1.698;L=x-w/2;R=x+w/2
    for a,b in [(0,.437),(L-.718,L),(R,R+.718),(W-.517,W)]:
        ashlar(a,b,low,high,n,light)
    entry(3,x,z,w,light)
    bright=t.M('F32331','glow')
    black=t.M('16181C');cream2=t.M('C5C1B4')
    for i,(a,b,Z) in enumerate([(.437,L-.718,16.731),(R+.718,W-.517,16.069)]):
        X=(a+b)*.5;D=b-a
        H=high-.747
        base=17.208 if i==1 else 16.864
        dark=cream2 if i else black
        block(a,b,-.041,.43,H,high,light)
        box(X,-.101,H+.287,D+.069,.217,.612,dark)
        box(X,-.174,H+.632,D+.151,.302,.123,cill)
        for s in (-1,1):
            box(X+s*(D*.5-.092),-.016,(base+H)/2,.188,.361,H-base+.096,dark)
            box(X+s*(D*.5-.092),-.098,base+.069,.224,.284,.243,dark)
        block(a,b,.038,2.256,Z-.105,Z,coal)
        block(a,b,1.973,2.353,Z,H,deep)
        if i==1:
            block(a,b,-.104,.661,low,base,old)
            box(X,-.081,base,D+.048,.42,.127,light)
            for j in (-1,1):
                xx=X+j*(D*.25-.054)
                box(xx,.118,(base+H)/2,D*.5-.156,.029,H-base,pane)
                box(xx,.163,(base+H-.686)/2,D*.5-.168,.025,H-base-.676,t.M('AEB7B1'))
                for r in range(2):box(xx,.055,base+.926+.052*r,D*.5-.214,.012,.022,cream)
            box(X,.029,(base+H)/2,.104,.182,H-base,dark)
            box(X,.062,H-.616,D,.184,.079,dark)
            for k in range(6):
                x0=a+.224+k*(D-.228)/6
                box(x0,.881,H-.416,.616,.029,.901,t.VENETIAN)
            box(X,.124,H+.189,D,.412,.481,paper)
        else:
            block(a,b,-.126,.714,low,Z,coal)
            A=a+.208;B=b-.208
            for s in (A,B):
                box(s,.382,(Z+H)/2,.104,.967,H-Z,black)
            for k in range(2):
                L2=A+k*(B-A)/2
                box(L2+(B-A)/4,.865,(Z+H)/2,(B-A)/2-.076,.021,H-Z,pane)
                box(L2,.858,(Z+H)/2,.084,.175,H-Z,black)
            box((A+B)/2,.801,H-.564,B-A,.204,.094,black)
            box(X,.436,H-.093,D,.987,.148,deep)
            box(X,.381,H-.169,D-.527,.052,.026,t.FIRE)
            for k in range(3):
                box(a+.641+k*(D-.783)/3,1.296,H-.14,.049,1.649,.048,t.M('F3F5E7','glow'))
                box(a+.947+k*(D-.746)/3,1.626,Z+.491,.779,.573,.985,wood)
            label('T A T T O O',X,-.224,H+.427,.347,bright,0,D*.767,'Sans')
            label('P I E R C I N G',X,-.224,H+.161,.246,bright,0,D*.729,'Sans')
            shoplight(X,1.169,H-.29,D-.613,74,(1,.794,.714))
            box(X,.831,Z+.869,B-A,.123,.076,black)
            box(X,.798,Z+.153,B-A,.121,.28,black)
            for k in (-1,1):
                beam((X+k*.126,.718,Z+.786),(X+k*.126,.718,Z+1.352),.025,steel)
                for zz in (Z+.804,Z+1.327):
                    beam((X+k*.126,.718,zz),(X+k*.126,.881,zz),.017,steel)
    label('ARCLIGHT HOUSE',x,.288,z+2.693,.137,t.IVORY,0,1.223,'Roman')


def build(subset=None):
    import chambers
    palette()
    for n in u.PARCELS:
        if subset and n not in subset:continue
        a,ang,W,T,Q=u.shape(n)
        mt={1:bath,3:t.M('CAB997','stone.leached'),4:pale,5:t.M('DBCEC3','render'),
            6:paper,7:t.M('CBAF92','stone.ashlar'),8:t.M('E3DAC0','render.wash'),9:t.M('E7E0D5','render.wash')}[n]
        band,top,rid,back,z=u.LEVELS[n]
        low=z-2.779
        with frame(*a,0,ang):
            group(n,'Party walls')
            for q in Q:
                # Separate empty shop depth from the more shallow upper reveals.
                poly=q.tolist()
                if n==9:
                    from road_skin import clip
                    poly=clip(poly,(-1.,-.018,W-.321))
                prism(chambers.cut(poly,2.241),low,band-.099,rust)
                prism(chambers.cut(poly,.306),band-.116,top-.268,rust)
                prism(chambers.cut(poly,.112),top-.269,top-.135,lead)
                prism(chambers.cut(poly,.193),band-.211,band,old)
            for s in (-1,1):
                X=W/2+s*(W/2-.042)
                if n==9 and s==1:continue
                box(X,1.245,(band+low)/2,.126,2.44,band-low,rust)
            group(n,'Window surrounds and cornice')
            if n==3:
                l=W*.207;r=W*.793
                topfloor(n,0,l,[.113*W],mt)
                topfloor(n,l,r,[.308*W,.5*W,.692*W],mt,.189)
                topfloor(n,r,W,[.889*W],mt)
                block(l,r,.134,.351,band,top-.155,mt)
                with frame(W*.5,-.161,top-.274):
                    ceilband(0,0,r-l+.255,1.446)
            elif n==9:topfloor(n,0,W,[W*.198,W*.466,W*.722],mt)
            else:topfloor(n,0,W,[W/6,W/2,W*5/6],mt)
            if n not in (8,9):edges(0,W,band,[(-.201,.152,.176,cill),(-.107,.082,.222,light),(-.026,.081,.298,light),(.043,.054,.313,lead)])
            if n not in (8,9):group(n,'Entrances and shops')
            if n==1:crane(W,low)
            elif n==3:arclight(W,low)
            elif n in (8,9):
                from unity_pair import front
                front(n,W,mt,low)
            else:house(n,W,mt,low)
            group(n,'Roof and rear court')
            roof(n,W,Q,mt)
            if n==9:
                import orchard
                orchard.nine(W,Q[0],top)


def stack(x,y,bottom,cap,k,pots=4):
    from harris import turn
    pot=t.M(['97563B','B26A43','90553E','756353'][k%4],'trim')
    L=pots*.314+.182
    box(x,y,(bottom+cap)/2,.633,L,cap-bottom,rust)
    for d,h,w,m in ((-.317,.078,.722,old),(-.204,.112,.655,rust),(-.082,.115,.776,cill),(-.011,.042,.83,soot)):
        box(x,y,cap+d,w,L+w-.632,h,m)
    for i in range(pots):
        Y=y+(i-pots/2+.5)*.314
        H=.578 if (k+i*2)%4<2 else .407
        turn(x,Y,[(cap+b,r) for b,r in ((0,.153),(.154,.138),(H-.112,.102),(H-.086,.132),(H-.03,.129),(H,.119))],pot,10)
        cyl(x,Y,cap+H+.002,.094,.008,ink,10)

def dormer(x,y,z,angle,W,M):
    # Lead cheeks return into the pitch. The hipped cap has a short ridge.
    with frame(x,y,z,angle):
        H=1.282
        box(0,.599,.525,W,1.223,1.407,lead)
        for s in (-1,1):box(s*(W*.5-.083),-.071,.621,.143,.163,1.188,M)
        with frame(0,-.18,0):
            sash(0,.077,W-.264,1.082,2,2,101+round(x*14),.132,False,False,-.021)
        for b,d in ((.009,.106),(1.173,.092),(1.24,.043)):
            box(0,-.043,b,W+.091,.241,d,M)
        a=W*.5+.126
        V=[(-a,-.189,H),(a,-.189,H),(a,1.496,H),(-a,1.496,H),(0,.425,H+.384),(0,1.496,H+.384)]
        mesh(V,[(0,1,4),(1,2,5,4),(2,3,5),(3,0,4,5),(3,2,1,0)],t.SLATE)
        for i,j in ((0,4),(1,4),(4,5)):beam(V[i],V[j],.034,lead,6)

def roof(n,W,Q,mt):
    band,top,F,B,z=u.LEVELS[n]
    D=u.depth(n)
    R=Random(1711+n)
    # Rear extensions recorded separately from the core of the roof.
    left={1:.46,3:.36,4:-.04,5:-.03,6:-.03,7:.23,8:.15,9:.15}[n]
    right={1:.323,3:.32,4:-.044,5:-.03,6:-.026,7:.06,8:.47,9:-.206}[n]
    def wall(y):return (left*y/D,W+right*y/D)
    def X(y,f):a,b=wall(y);return a+f*(b-a)
    if n==3:
        # The list describes the terrace. This building now has a near
        # level modern deck in the DSM. Do not clone the end houses.
        for q in Q:prism(q,top-.206,top-.174,lead)
        for j in range(1,18):
            f=j/18
            beam((X(.142,f),.142,top-.128),(X(D-.24,f),D-.24,top-.128),.023,steel,5)
        for k in range(2):
            x=3.094+k*6.874
            box(x,5.35+k*.181,top-.12,1.83,1.64,.233,soot)
            box(x,5.35+k*.181,top+.016,1.624,1.48,.108,reed)
            for dx in (-.873,0,.873):box(x+dx,5.35+k*.181,top+.081,.057,1.544,.053,steel)
    else:
        M=t.M({1:'845541',4:'80493B',5:'815142',6:'825C4B',7:'744B3D',8:'845B52',9:'85463A'}[n],'slate')
        front=4.69 if n<=4 else 4.26 if n<=7 else 3.94
        rear=8.843 if n==1 else 8.22 if n<=7 else 7.651
        low=top-.142
        trough={1:30.061,4:29.897,5:28.721,6:27.857,7:27.223,8:26.378,9:26.044}[n]
        # Unequal paired ridges. Hip the sides into the narrow back gutter.
        P=[(.382,low,0),(front,F-.061,1),(D*.533,trough,.45),(rear,B-.069,1),(D-.081,low,0)]
        hip={1:(.283,.443),4:(1.684,.398),5:(1.918,.827),6:(1.696,.743),7:(1.62,.653),8:(1.368,1.814),9:(1.51,1.846)}[n]
        for j,((a,za,fa),(b,zb,fb)) in enumerate(zip(P,P[1:])):
            A,C=wall(a);E,G=wall(b)
            J=A+hip[0]*fa;K=C-hip[1]*fa
            L=E+hip[0]*fb;N=G-hip[1]*fb
            V=[(J,a,za),(K,a,za),(N,b,zb),(L,b,zb),(A,a,low),(C,a,low),(G,b,low),(E,b,low)]
            mesh(V,[(0,1,2,3)],M)
            for f,v in [((0,3,7,4),0),((1,5,6,2),1)]:
                tri=[]
                for i in f:
                    if V[i] not in tri:tri.append(V[i])
                if len(tri)>=3:mesh(tri,[tuple(range(len(tri)))],M)
                if fa<fb:beam(V[4+v],V[3-v],.055,M,7)
                if fa>fb:beam(V[v],V[7-v],.055,M,7)
            # Raised laps in the pantiles run downslope; stop each at the hip.
            for k in range(1,round(W/.231)):
                f=k/round(W/.231)
                aa=A+f*(C-A);bb=E+f*(G-E)
                q0=min((aa-A)/hip[0],(C-aa)/hip[1])
                q1=min((bb-E)/hip[0],(G-bb)/hip[1])
                if max(q0,q1)<=min(fa,fb):continue
                f0=0.;f1=1.
                if q0<fa:f0=min(1.,max(0.,(fa-q0)/(fa-fb+q1-q0)))
                if q1<fb:f1=min(1.,max(0.,(q0-fa)/(fb-fa+q0-q1)))
                def at(f):return (aa+f*(bb-aa),a+f*(b-a),za+f*(zb-za)-.006)
                if (f1-f0)>.023:beam(at(f0),at(f1),.023,M,5)
        for y,h,f in P[1:4]:
            a,b=wall(y);m=lead if f<1 else M
            beam((a+hip[0]*f,y,h),(b-hip[1]*f,y,h),.084,m,9)
        for side in [0,1]:
            A=wall(.234)[side];B1=wall(D)[side]
            beam((A,.234,top-.016),(B1,D,top-.016),.148,cill,5)
        if n>=5:
            for f in (.292,.707):
                dormer(X(1.822,f),1.822,top+.235,0,1.164,light)
                if n in (5,6,8):
                    dormer(X(D-1.22,f),D-1.22,top+.277,pi,1.219,paper)
        if n in (4,5,6,7):
            for j,y in enumerate((4.226,8.591)):
                h={4:31.291,5:30.796,6:30.094,7:30.161}[n]-(.222 if j==1 else 0)
                stack(X(y,.987),y,low-.331,h-.281,n+j,4 if j==0 else 3)
        if n==1:stack(.28,5.836,low-.116,32.694,4,4)
        if n==9:stack(X(6.413,.971),6.444,low-.211,26.457,11,3)
    # Parapet coping, rainwater head and cast iron rainwater stack.
    for x in ([.118,W-.148] if n==3 else [W-.184]):
        h=top-.591
        cyl(x,-.232,(z-1+h)/2,.054,h-z+1,iron,9)
        box(x,-.214,h-.136,.268,.237,.29,iron)
        box(x,-.237,h-.052,.301,.265,.065,lead)
        for e in np.arange(z-.196,h-.296,1.896):
            cyl(x,-.232,e,.069,.066,iron,8)
            box(x,-.116,e,.172,.242,.047,iron)
    rear_elev(n,W,Q,mt)


def rear_elev(n,W,Q,mt):
    # Elevate each return actually exposed above the neighbouring volume.
    # The Doric columns are on Frogmore Street, not in this light well.
    D=u.depth(n);band,top,_,_,Z=u.LEVELS[n]
    for j,q in enumerate(Q):
        for (x,y),(X,Y) in zip(q,np.roll(q,-1,axis=0)):
            if min(Y,y)<D-.621:continue
            if X<x:
                x,X=X,x;y,Y=Y,y
            L=hypot(X-x,Y-y);a=atan2(Y-y,X-x)
            if L<.921:continue
            with frame(X,Y,0,a+pi):
                edges(.022,L-.022,top,[(.024,.111,.122,grey),(-.174,.271,.052,rust),(-.32,.044,.093,lead)])
                if L<1.4:continue
                num=max(1,round(L/2.676))
                for k in range(num):
                    for r in (0,1):
                        if n in (1,3) or (n==4 and y>D+1 and not r):continue
                        with frame((k+.506)*L/num,-.199,band+(.82 if not r else 4.012)):
                            sash(0,0,min(1.01,L/num-.32),1.886 if not r else 1.414,2,2,257*n+109*r+7*k,.261,r,join=t.IVORY)
                            box(0,.109,1.931 if not r else 1.479,1.203,.198,.142,ash)
                if L>2.793:
                    bottom=band-1.728
                    cyl(.114,-.142,(top+bottom)*.5,.057,top-bottom,iron,8)
                    for z in np.arange(bottom,top-.113,1.637):box(.114,-.078,z,.155,.207,.033,iron)
