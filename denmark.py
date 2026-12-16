"""Return of the red college to Denmark Street. Projecting oriels and
a deep, open display behind the two doorways. No external image or font.
"""
from merchant_arch import *
from unity_college import gold,foot,coping,cell
import bridge_grade as g, unity_grade as grade
Q=28.936
END=40.921
FACE=79.82
BACK=82.638
WIDTH=Q-9.329
def gable(x,w=2.794):
    # Dormer-like tracery at the sill line of the second tier.
    with frame(x,0,0):
        cut([(-w/2,22.672),(w/2,22.672),(0,24.908)],-.127,.179,HONEY)
        stroke([(-w/2-.081,22.889),(0,25.029),(w/2+.081,22.889)],-.131,.361,.091,LEDGE)
        stroke([(-w/2-.041,22.796),(0,24.871),(w/2+.041,22.796)],-.205,.267,.068,OLD)
        cut(arch(0,22.667,w*.851,1.402),-.153,-.124,SHADOW)
        for i in (-1,1):
            trefoil(i*w*.195,22.641,w*.386,-.209,True)
            ring(i*.126,-.229,23.361,.106,.046,SAND,11)
        fleuron(0,-.25,23.62,.193,OLD,6)
        fleuron(0,-.333,24.35,.107,SAND,4)
def bay(x,base,top,tall):
    # Five-sided sill, lead cap and corbel. The front face is wider than
    # each chamfer. The central window repeats around each facet.
    with frame(x,0,0):
        p=[(-1.533,.116),(-.931,-1.106),(.931,-1.106),(1.533,.116)]
        def pad(z,Z,m,off):
            prism([(a*(1+off*.621),b*(1+off)) for a,b in p],z,Z,m)
        pad(base,top,RED if tall else OLD,-.321)
        if not tall:
            block(-.326,.326,-.193,.141,13.206,18.259,HONEY)
            for j in range(5):box(0,-.204,13.764+j*.738,.238,.049,.303,REPAIR)
            for i,k in enumerate([-.636,-.537,-.47,-.344,-.26,-.161,-.098,.043]):
                z=base-1.193+i*.148
                pad(z,z+.149,LEDGE if i in (2,5) else OLD,k)
            for j in range(11):fleuron((j-5)*.16,-1.097,base-.105,.078,CARVE,6)
            block(-.317,.317,-.664,.056,base-1.49,base-.515,OLD)
        pad(base,base+.22,OLD,.027)
        pad(top-.12,top,LEDGE,.072)
        pad(top,top+.064,LEAD,.086)
        for ix,((a,b),(c,d)) in enumerate(zip(p,p[1:])):
            w=hypot(c-a,d-b)
            with frame(a,b,0,atan2(d-b,c-a)):
                holes=[]
                for k in range(0 if tall else 1,2):
                    z=14.123 if k==0 else 19.314
                    Z=17.571 if k==0 else 22.419
                    opening(holes,w*.5,z,Z,w-.418,2 if ix==1 else 1,743+11*k+ix,casing=False,top=k==1)
                    for i in [-1,1]:
                        box(w*.5+i*(w-.24)*.5,.012,(z+Z)*.5,.19,.318,Z-z+.076,OLD)
                        box(w*.5+i*(w-.365)*.5,-.122,(z+Z)*.5,.064,.055,Z-z+.074,PALE)
                    box(w*.5,-.078,z-.071,w+.079,.218,.14,LEDGE)
                    box(w*.5,-.083,Z+.083,w+.079,.167,.152,SAND)
                wall(0,w,base+.086,top-.022,holes,HONEY,0,.236)
                if tall:string(0,w,18.796)
                if ix==1:
                    vent(w*.5,18.132 if tall else base+.252,.397 if not tall else 1.161,1)
def cabinet(x,y,z,w,h):
    m=M('29554C');trim=M('36483E','metal')
    with frame(x,y,z):
        box(0,0,h*.49,w,.434,h,m)
        box(0,0,.082,w+.045,.459,.16,ASH)
        box(0,0,h-.011,w+.076,.471,.065,trim)
        for i in (-1,1):
            box(w*.242*i,-.216,.522*h,w*.474,.035,h-.273,m)
            box(w*.039*i,-.252,.636*h,.043,.035,.032,trim)
            for k in range(5):box(w*.213*i,-.242,.246+k*.026,w*.228,.015,.011,trim)

def groceries(x,w,sill,seed):
    # Shelves face the glass. Original generic labels and packages.
    R=Random(seed);cool=M('FAF1D2','glow')
    with frame(x,0,sill):
        block(-w/2,w/2,.141,4.01,-.074,0,ASH)
        block(-w/2,w/2,.104,4.022,3.912,4.06,JOIN)
        for i in (-1,1):
            box(i*(w/2-.033),2.271,1.975,.076,3.622,3.946,CREAM)
        box(0,3.871,1.956,w,.11,3.951,ASH)
        for y in (1.513,2.963):
            box(0,y,3.883,w*.734,.113,.076,cool)
        shoplight(0,1.761,3.73,1.431,68,(.98,.895,.789),.406)
        for h in range(6):
            z=.185+.36*h
            box(0,3.476,z,w*.914,.561,.047,M('604332'))
            box(0,3.181,z,w*.929,.071,.065,OLD)
            n=R.randint(8,13);pitch=w*.873/n
            for j in range(n):
                u=(j-(n-1)*.5)*pitch
                hh=R.uniform(.156,.306);m=R.choice(t.STOCK)
                if j%3:box(u,3.406,z+.024+hh/2,pitch*.815,.236,hh,m)
                else:
                    cyl(u,3.393,z+.025+hh*.441,pitch*.357,hh*.88,m,9)
                    cyl(u,3.393,z+.025+hh*.913,pitch*.216,.048,JOIN,9)
                box(u,3.274,z+.03+hh*.521,pitch*.563,.011,hh*.376,JOIN)
                if j%4==1:box(u,3.136,z,.114,.013,.05,JOIN)
        for j in range(3):
            box(w*.371,1.771, .278+j*.401,.487,.824,.38,t.STOCK[(j+seed)%len(t.STOCK)])
            for i in range(5):sphere(w*.371+.128*(i%3-1),1.424+.138*(i//3),.451+j*.4,.076,.091,.068,t.STOCK[(i+j*2+seed)%len(t.STOCK)],7,4)
def store(x,H,sill,W,main):
    H.append((x-W/2,x+W/2,sill,17.768))
    with frame(x,0,0):
        for j in (-1,1):
            shaft((W*.5+.14)*j,sill-.021,17.911,.394,HONEY)
            box(W*.5*j,.178,(sill+17.76)/2,.151,.549,17.762-sill,OLD)
            box(W*.5*j,-.127,(sill+17.76)/2,.086,.093,17.762-sill,SAND)
            vent(.253*W*j,18.161,W*.427,1)
        box(0,-.079,17.853,W+.841,.412,.193,OLD)
        box(0,-.137,17.966,W+.914,.321,.062,LEDGE)
        box(0,.119,17.451,W-.051,.087,.611,SMOKE)
        for k in range(7):box((k-3)*(W-.116)/6,.046,17.453,.041,.111,.597,BLACK)
        for z in (17.181,17.493,17.733):box(0,.062,z,W-.056,.157,.038,BLACK)
        groceries(0,W-.12,sill,12 if main else 30)
        # Deep opening. The meeting stile is on the fixed pane in the
        # return and a door leaf is folded into the vestibule.
        for j in (-1,1):
            box((W*.5-.122)*j,.214,(sill+17.183)/2,.117,.393,17.183-sill,BLACK)
            box((W*.5-.151)*j,.756,(sill+17.113)/2,.076,1.271,17.113-sill,CREAM)
        r=W*.5-.209
        for j in (-1,1):
            with frame(j*r,.866 if main else .199,0,-1.12*j if main else (-1.25 if j<0 else 0)):
                colour=M('AC2528') if main else BAND
                for t0 in (0.,-r*j):box(t0,.029,sill+1.321,.072,.084,2.735,colour)
                for z in (.127,1.224,2.622):box(-r*j*.5,.029,sill+z,r,.082,.104,colour)
                block(min(0,-r*j),max(0,-r*j),.054,.067,sill+.143,sill+2.597,CLEAR)
                box(-r*j*.846,-.043,sill+1.12,.029,.04,.371,LEAD)
        if main:
            box(0,.021,17.135,W-.121,.143,.189,BLACK)
            label('WAH YAN HONG    ORIENTAL FOOD SPECIALISTS',0,-.057,17.134,.127,JOIN,0,W-.258,'Sans')
            box(0,.845,16.547,W-.247,.218,.662,BLACK)
            gold('main',0,.724,16.604,W-.3,.416)
            label('WAH YAN HONG  /  ORIENTAL FOODS',0,.723,16.31,.084,GOLD,0,W-.549,'Sans')
            beam((-W*.5-.751,.013,17.916),(-W*.5-.751,-.873,17.916),.027,IRON)
            box(-W*.5-.751,-.582,17.459,.059,.528,1.061,BLACK)
            for j in (-1,1):
                gold('blade',-W*.5-.751+j*.037,-.582,17.452,.327,.974,True,pi/2*j)
        else:
            for z in (.606,.716,.82):box(0,.014,sill+z,W-.352,.044,.027,LEAD)
        for i in range(4):
            block(-W/2,W/2,-1.458+.362*i,.576,sill-1.034,sill-.12*(3-i),STONE)


def wall_with_gables():
    group('Denmark  •  traceried hoods and cantilevered oriel')
    with frame(-Q,-FACE,0):
        w=WIDTH
        H=[];d=Q-18.467
        for i,(q,n) in enumerate([(26.59,2),(22.475,2),(18.468,2),(14.498,1),(10.91,2)]):
            x=Q-q
            for k in range(3):
                if k==0 and i==3:continue
                z=SILLS[k];Z=HEADS[k]
                if i==4 and k==0:N=1
                else:N=n
                opening(H,x,z,Z,1.926 if N==2 else .871,N,711+i*7+k,
                        top=(k>0),vented=False)
                if k==0 and i<=2:gable(x,3.199)
            if i in (0,1,4):
                opening(H,x,13.86,17.764,2.042,2,1349+i,shop=i<2,vented=True,high=True)
                if i<2:groceries(x,2.39,13.355,56+i)
        bay(Q-14.517,18.64,23.681,False)
        store(d,H,12.974,2.701,True)
        wall(0,w,9.38,32.55,H,CLAY,0,.364)
        block(0,w,.437,.712,18.597,32.42,RED)
        coping(w,32.68)
        for x in [.229,d+1.929,w-.124]:drain(x,12.581,32.661)
        for x in [4.386,8.126,12.401]:
            box(x,-.18,21.177,.136,.304,4.681,OLD)
            box(x,-.316,21.176,.073,.122,4.666,PALE)
            fleuron(x,-.214,23.436,.156,SAND,5)
        box(w-1.423,-.124,13.715,1.849,.137,.271,CREAM)
        label('DENMARK ST.',w-1.425,-.201,13.714,.211,BAND,0,1.733,'Sans')
        for x,y,span,h in [(4.463,-2.146,1.596,1.177),(6.597,-2.167,1.459,1.279),
                        (7.733,-2.18,.716,1.21),(14.885,-.441,.867,1.368)]:
            cabinet(x,y,foot(Q-x,FACE-y),span,h)
        for k in range(4):
            a=k*2.151;z=foot(Q-a-1,FACE+1.812)+.184
            block(a,a+2.15,-1.916,-1.623,10.339,z,RED)
            block(a-.007,a+2.159,-1.935,-1.604,z,z+.092,LEDGE)
            grille(0,-1.759,a+.027,a+2.121,z+.092,z+1.397)
        with frame(8.593,-1.796,0,pi/2):
            grille(0,0,.033,1.62,12.632,13.971)
        for d in (4.492,6.745):
            block(d-1.097,d+1.097,-1.608,.23,11.913,12.293,STONE)
        with frame(w-1.312,-.492,foot(10.69,80.371)+.015,.006,.016):
            st._bike(1)
        # Recess between the two fronts.
        with frame(0,FACE-BACK,0,pi/2):
            block(0,BACK-FACE,-.071,.415,10.,33.793,RED)
            block(0,BACK-FACE,-.106,.422,33.781,34.061,LEAD)
            string(.011,BACK-FACE,18.844)
            string(.011,BACK-FACE,28.163,1)
def southern():
    group('Denmark  •  shop display and double-height bay')
    with frame(-END,-BACK,0):
        H=[];w=END-Q;d=w-3.086
        for k in range(3):
            for i,x in enumerate([2.03,5.383,d]):
                if k==0 and i==0:continue
                n=1 if i==1 and k>0 else 2
                opening(H,x,SILLS[k],HEADS[k],1.884 if n==2 else .899,n,725+11*k+i,
                        top=k>0,vented=(k==0))
        opening(H,5.383,13.625,17.713,1.983,2,332,shop=True,vented=True,high=True)
        groceries(5.383,2.264,13.267,13)
        store(d,H,12.681,2.345,False)
        bay(2.082,13.395,23.737,True)
        wall(0,w,10.129,33.926,H,CLAY,0,.326)
        block(0,w,.437,.71,18.575,33.862,RED)
        coping(w,34.024)
        for x in (.119,3.557,w-.366):drain(x,12.197,33.941)
        for a,b in [(.107,3.51),(3.51,7.353),(10.265,w-.146)]:
            z=12.612
            block(a,b,-1.821,-1.518,10.747,z,RED)
            block(a,b,-1.855,-1.467,z,z+.122,WET)
            grille(0,-1.691,a+.053,b-.052,z+.122,z+1.448)
        cabinet(4.461,-2.147,foot(END-4.461,BACK+2.147),.992,1.251)
        with frame(w-.237,-1.691,0,pi/2):
            grille(0,0,.061,1.704,12.625,14.04)
        z=foot(31.02,85.439)
        with frame(END-31.02,-2.801,z):
            from unity_lane import lamp
            with frame(0,0,0,pi):lamp(9.672,5)
def build():
    wall_with_gables();southern()
