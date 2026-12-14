"""Measured footprints • College Green to the bridge.
All dimensions in metres. The street, returns and roofline can be seen independently.
"""
from kit import *
from math import *
import terrace as t

GREEN={724180495:2,295034133:3,1379193377:3,160205288:4}
PIZZA=292008217
BRIDGE=(436318796,436318793)

def ledge(w,z,lines):
    for up,depth,thick,colour in lines:
        box(w/2,-depth/2+.008,z+up,w+.025,depth+.016,thick,colour)

def stone_window(x,sill,width,height,r,stone,vertical=True,hood=False):
    # Blocked-in returns conceal the outer jamb of the timber frame.
    t.sash(x,sill,width,height,r,t.WHITE,rows=1)
    mid=sill+height/2
    if vertical:
        box(x,-.064,mid,.033,.038,height-.08,t.WHITE)
    for sign in (-1,1):
        for dx,d,f,c in ((.014,.115,.063,t.SOOT),(.09,.181,.139,stone),(.039,.196,.029,t.SILL)):
            box(x+sign*(width/2+dx),-d/2,mid,f,d,height+.038,c)
    box(x,-.096,sill+height+.067,width+.33,.196,.154,stone)
    box(x,-.125,sill-.07,width+.381,.283,.142,t.SILL)
    box(x,-.142,sill-.011,width+.405,.31,.051,t.LEAD)
    if hood:
        z=sill+height+.176
        for f,up,d,c in ((.405,0,.237,stone),(.488,.048,.284,t.SOOT),(.555,.101,.344,stone)):
            box(x,-d*.5,z+up,width+f,d,.064,c)

def chimney(x,y,z,n=5):
    w=n*.32+.24
    for offset,l,d,h,m in ((-.66,0,.63,1.72,t.ASHLAR[1]),(.168,.07,.716,.119,t.SILL),(.25,.14,.78,.073,t.SOOT)):
        box(x,y,z+offset,w+l,d,h,m)
    for k in range(n):
        dx=x+(k-(n-1)/2)*.32
        for up,r,h,c in ((.337,.129,.094,t.SILL),(.507,.104,.309,t.TRIM),(.67,.137,.069,t.SILL),(.716,.133,.031,t.TRIM),(.734,.096,.012,t.INK)):
            cyl(dx,y,z+up,r,h,c,10)

def glazed(x,w,h,r,trade,door=False,pizza=False):
    ink=t.INK
    glass=r.choice(t.GLAZES[1:4])
    t.panel(x,-.033,h*.5,w,h,glass)
    if door:
        t.panel(x,-.052,h*.44,w,h*.91,t.DEEP)
        box(x,-.237,.023,w,.5,.095,t.KERB)
        for s in [-1,1]:
            box(x+s*.086,-.16,1.14,.03,.059,.437,t.BRASS)
            box(x+s*.038,-.094,1.12,.061,.069,2.27,ink)
        box(x,-.114,2.294,w,.128,.119,ink)
        box(x,-.122,.15,w,.132,.245,ink)
    else:
        t.display(x,min(w-.072,3.36),h-.09,r,trade,'')
        box(x,-.14,.011,w,.297,1.067,t.KERB)
        if pizza:
            # Ivory and charcoal encaustic tiles, each with a projecting diamond.
            n=max(2,round(w/.183))
            for k in range(n):
                u=x-w*.5+w*(k+.5)/n
                for j in range(3):
                    v=.081+j*.184
                    t.panel(u,-.296,v,w/n-.011,.172,t.IVORY)
                    face([(u,-.301,v-.074),(u+.075,-.301,v),(u,-.301,v+.074),(u-.075,-.301,v)],ink)
                    t.panel(u,-.306,v,.04,.04,t.IVORY)
        box(x,-.177,.541,w,.37,.079,t.LEAD)
        count=max(1,round(w/(.785 if pizza else 1.48)))
        for k in range(1,count):
            box(x+w*(k/count-.5),-.232,h*.5,.054,.138,h,ink)
        box(x,-.207,h-.59,w,.17,.064,ink)
    for s in [-1,1]:
        box(x+s*(w*.5-.037),-.134,h/2,.081,.263,h+.03,ink)
    box(x,-.142,h-.037,w,.265,.077,ink)

def pizzeria(w,j,r,stone):
    # A single set of floor levels continues around the diagonal doorway.
    n=(4,1,2)[j]
    for k in range(n):
        x=(k+.5)*w/n
        for level,(sill,height) in enumerate(((4.738,2.23),(8.30,2.19),(11.785,1.891))):
            if j==1:control('2-4 sash '+str(level+1),x,-.066,sill+height*.5)
            stone_window(x,sill,.987 if j==1 else 1.276,height,r,stone,True,level<2)
    ledge(w,4.32,[(-.31,.216,.143,t.SILL),(-.202,.25,.09,t.SOOT),(-.117,.343,.082,stone),(-.03,.461,.106,stone),(.049,.485,.046,t.LEAD),(.172,.159,.17,stone)])
    ledge(w,14.14,[(-.13,.202,.12,t.SILL),(-.018,.343,.107,t.SOOT),(.063,.397,.093,t.SILL),(.143,.419,.075,t.LEAD),(.45,.127,.584,stone),(.763,.216,.095,t.SILL),(.833,.238,.072,t.LEAD)])
    if j==0:
        spans=[(0,.369,'PIZZAROVA'),(.369,.49,''),(.49,.742,'PIZZA'),(.742,1,'BEER')]
    elif j==1:spans=[(0,1,'2 - 4')]
    else:spans=[(0,.724,'PIZZAROVA'),(.724,1,'')]
    red=t.M('B33427')
    for a,b,word in spans:
        x=(a+b)*w*.5
        width=(b-a)*w-(.415 if j==1 else .515)
        glazed(x,width,3.034,r,'restaurant',door=j==1 or not word,pizza=True)
        if word:
            label(word,x,-.066,3.51,.397 if j==1 else .697,t.INK if j==1 else red if len(word)<7 else t.WHITE,font='Sans' if j==1 else 'Narrow',max_width=width*.925)
        else:
            box(x,-.136,1.505,width,.116,3.044,t.INK)
            for k in range(7):box(x+width*((k+.5)/7-.5),-.202,1.468,.027,.048,2.86,t.LEAD)
        if j==1:
            # The photographed disc hangs on the door glazing below the transom.
            control('2-4 door disc',x,-.215,1.997)
            beam((x,-.19,1.997),(x,-.215,1.997),.288,t.M('B71621','glow'),32)
            for k in range(3):
                label(('PIZ','ZAR','OVA')[k],x,-.223,2.144-k*.145,.165,t.M('FF6F49','glow'),font='Narrow')
        for xx in [a*w]+([w] if b==1 else []):
            breadth=.522 if xx not in (0,w) else .307
            xx+=breadth*.5 if xx==0 else -breadth*.5 if xx==w else 0
            box(xx,-.09,1.649,breadth,.223,4.76,t.SILL)
            for k in range(13):
                box(xx,-.131,k*.35-.389,breadth+.035,.298,.319,stone)
    if j==2:
        box(.798,-.159,4.58,1.526,.062,.236,t.IVORY)
        label('UNITY ST.',.798,-.194,4.582,.181,t.INK,font='Sans',max_width=1.45)
        t.pipe(w-.14,14.241,r,-.335)





def bridge_arcade(segment,w,r):
    """Brick returns above Frogmore Street: two adjoining ground-floor lots
    share a single upper register. Local datum is 18.925 m AOD throughout."""
    cream=t.M('E4DDD0','trim')
    stone=t.M('BDAC93','trim')
    copper=t.M('665B4D','rust')
    brick=t.M('BA7150','brick')
    bright=t.M('F1F1EB','render')
    h=16.635
    second=segment==1
    back=segment>1
    L=4.043 if second else 0
    box(w/2,-.047,(h-4.6)/2,w+.014,.119,h+4.6,brick)
    with frame(0,-.113,0):
        for level in (4.762,8.831,12.804):
            ledge(w,level,[(-.199,.147,.079,t.SOOT),(-.043,.174,.131,stone),(.047,.216,.048,t.LEAD)])
        for dz,dep,thk,c0 in [(-.581,.165,.227,stone),(-.425,.333,.133,t.SOOT),
                    (-.284,.434,.174,stone),(-.074,.481,.216,stone),(.04,.512,.041,t.LEAD)]:
            box(w*.5,-dep*.5,h+dz,w+.061,dep,thk,c0)
        # The short white return is conspicuous in the long shot; the brickwork
        # behind it must still show from the junction.
        if segment==0:
            box(.566,-.054,h*.5,1.174,.158,h,bright)
            for z in (4.762,8.831,12.804):
                box(.566,-.149,z-.054,1.21,.244,.231,cream)
            box(.55,-.193,h-.251,1.28,.449,.574,bright)
            box(.55,-.227,h+.056,1.346,.598,.092,bright)
        if not second:
            x=3.061 if not back else w*.522
            for j,(z,ht) in enumerate([(5.19,2.62),(9.026,2.222),(13.053,1.922)]):
                stone_window(x,z,1.215,ht,r,stone,False,False)
                if not j:
                    t.vpoly([(x-.96,z+2.734),(x+.96,z+2.734),(x,z+3.186)],-.219,-.054,stone)
                    for s in (-1,1):
                        beam((x+s*.98,-.271,z+2.801),(x,-.271,z+3.249),.084,stone,7)
                    box(x,-.113,z+2.737,2.004,.381,.121,stone)
                else:
                    box(x,-.111,z+ht+.118,1.58,.296,.151,cream)
                    t.vpoly([(x-.08,z+ht+.02),(x+.08,z+ht+.02),(x+.15,z+ht+.372),(x-.15,z+ht+.372)],-.196,-.13,cream)
        # The two arches span both title boundaries. The second return and tall
        # rear flank are placed independently in their surveyed wall frames.
        if second:return
        for x in ([1.879,5.502] if not back else [w/2]):
            rad=1.537 if not back else w*.425
            spring=2.41
            t.arch(x,-.172,spring,1.528,rad,.137,stone,21,.097)
            t.vpoly([(x+rad*cos(k*pi/30),spring+1.523*sin(k*pi/30)) for k in range(31)],-.055,-.025,t.M('878679','window'))
            for s in (-1,1):
                box(x+s*(rad+.072),-.098,1.053,.183,.198,2.788,stone)
                for zz in (-.343,2.414):box(x+s*(rad+.07),-.138,zz,.333,.332,.167,cream)
            box(x,-.04,1.05,rad*2,.128,2.681,t.GLAZES[1])
            box(x,-.139,spring,rad*2+.05,.089,.092,cream)
            for k in [-1,1]:
                box(x+k*rad*.484,-.127,1.021,.039,.073,2.681,copper)
            for k in range(4):
                for j in range(3):
                    box(x+(k-1.5)*rad*.465,-.127,.76+j*.292,rad*.464,.05,.252,t.M('7B6951','paint'))
            box(x,-.14,-.275,rad*2+.262,.473,.167,stone)
            box(x,-.091,-1.786,rad*2+.171,.212,2.827,t.M('655D52','stone'))
            t.panel(x,-.206,-1.749,rad*1.621,1.851,t.GLAZES[0])
            for k in range(-4,5):box(x+k*.274,-.245,-1.727,.037,.063,1.923,t.IRON)
        if back:
            cyl(.173,-.207,6.2,.068,19.658,copper,10)
            for k in range(8):cyl(.173,-.207,k*2.505-1.82,.093,.077,copper,10)

def bridge_return(w,h,r,cream,shop):
    # Paired arched shop openings along the descent to the viaduct.
    if shop:
        stone_window(w*.5,4.978,1.283,2.485,r,cream,True,True)
        stone_window(w*.5,8.925,1.283,2.301,r,cream,True,True)
        stone_window(w*.5,12.694,1.283,1.916,r,cream)
    for f in (4.337,8.194,11.981):
        ledge(w,f,[(-.14,.167,.083,t.SILL),(0,.245,.158,cream),(.102,.295,.05,t.TRIM)])
    t.cornice(w*.5,w,h,cream,True)
    x=w/2;rad=x-.381
    for xx in (.171,w-.171):
        box(xx,-.126,1.156,.31,.308,5.98,cream)
        for k in range(12):
            box(xx,-.206,k*.414-1.1,.36,.24,.368,t.TRIM)
    base=2.312
    t.arch(x,-.292,base,1.42,rad,.189,t.TRIM,17,.228)
    t.vpoly([(x+rad*cos(k*pi/20),base+1.42*sin(k*pi/20)) for k in range(21)],-.065,-.048,t.GLAZES[0])
    for k in range(1,12):
        s=k*pi/12
        beam((x,-.105,base),(x+rad*cos(s),-.105,base+1.42*sin(s)),.026,t.IRON,7)
    t.panel(x,-.025,.727,rad*2,3.325,t.DEEP)
    for k in range(5):
        xx=x+rad*(k*.5-1)
        box(xx,-.115,.907,.078,.149,2.844,t.INK)
        if k<4:
            box(xx+rad*.25,-.147,.12,rad*.47,.129,1.102,t.INK)
            for j in (1.572,.638):box(xx+rad*.25,-.143,j,rad*.49,.075,.042,t.BRASS)
    box(x,-.162,2.197,rad*2+.116,.22,.279,t.INK)
    label('P A R K   S T R E E T' if shop else "Epic’ly Taper’d",x,-.287,2.206,.187,t.WHITE,max_width=rad*1.7,font='Roman')



def replace(i,p,z,mini,h,r,occupied):
    if i not in GREEN and i!=PIZZA and i not in BRIDGE:return False
    if i in GREEN:
        import college_front
        college_front.build(i)
        return True
    elif i==PIZZA:
        stone=t.M('C6B088','stone')
        h=32.79-z
        # Leave party-wall vertices on the original survey. The 1 m grid is
        # mixed at the facade. Use the chamfer centre in the fixed portrait.
        p=[(u+.782*off,v+.624*off) for (u,v),off in zip(p,[.46,.76,.81]+[0.]*(len(p)-3))]
    else:
        z=18.925 if i==436318793 else z
        stone=t.M('F1EEE5','render')
        h=35.56-z
    prism(p,mini,z+h,stone)
    prism(p,z+h-.004,z+h+.043,t.LEAD)
    for j,((x,y),(u,v)) in enumerate(zip(p,p[1:]+p[:1])):
        w=hypot(u-x,v-y)
        a=atan2(v-y,u-x)
        with frame(x,y,z,a):
            if i==PIZZA and j<3:
                pizzeria(w,j,r,stone)
                if j==0:
                    with frame(w-1.15,1.94,0,pi/2):
                        chimney(0,0,h+1.013,8)
                        control('2-4 pot midpoint',0,0,h+1.747)
                    # The staff seen above these pots belongs to the bevel
                    # on the other side of Unity Street, see college_front.
                    for a,b in [(.37,4.63),(4.63,8.91),(8.91,w-.19)]:
                        for l in range(3):
                            cyl(a+(b-a)*l/2,.211,h+.428,.018,.82,t.IRON,8)
                        beam((a,.211,h+.812),(b,.211,h+.812),.022,t.IRON)
                    for k in range(3):
                        box(2.71+1.415*k,4.91,h+.251,1.129,1.22,.423,t.LEAD)
                        cyl(2.71+1.415*k,4.91,h+.53,.355,.166,t.IRON,12)
            elif i==PIZZA and j in (7,8):
                box(w/2,-.036,h/2-1.83,w,.112,h+3.66,t.M('B8A384','render.viaduct'))
                box(w/2,-.041,h-.019,w,.233,.113,t.LEAD)
                if j==7:
                    for k in range(4):cyl(.04+k*w*.312,-.034,h+.511,.024,1.14,t.IRON)
                    for zc in (.52,1.044):box(w/2,-.031,h+zc,w,.051,.046,t.IRON)

            elif i==436318793 and j in (1,2):
                bridge_arcade(j,w,r)
            elif i in BRIDGE and j==1:
                # Street View shows orange-red brick on the arched return,
                # picked out in cream against the white Park Street elevation.
                box(w/2,-.023,(h-2)/2,w,.081,h+2,t.M('B4704E','brick'))
                with frame(0,-.063,0):
                    bridge_return(w,h,r,stone,i==436318796)
            elif i==436318796 and j==0:
                t.upper(w,4.31,h,3,3,r,stone,2,t.WHITE,True)
                t.shop(w,4.31,r,'Fluffy Fluffy','restaurant','8',i)
                # Subordinate roof storey set back from the white parapet.
                box(w*.289,3.532,36.717-z,w*.539,3.212,2.419,t.SLATE)
                box(w*.289,3.532,37.961-z,w*.56,3.339,.104,t.LEAD)
            elif w>1.68 and not occupied((x+u)*.5+.315*sin(a),(y+v)*.5-.315*cos(a),i):
                dz=max(-6.57,min(0,ground((x+u)/2,(y+v)/2)-z))
                t.sidewall(w,h,r,stone,int(w>6.7),base=dz)
    return True
