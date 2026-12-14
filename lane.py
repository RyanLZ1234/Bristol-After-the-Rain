"""Berkeley Avenue and There and Back Again Lane.
The single map polygon 186310131 encloses several very different roofs.
Work in the 89 Park Street survey frame, using absolute heights in metres.
No generated mass is retained under the street elevations.
"""
from kit import *
import terrace as t, shopcraft as sc, great_george as gg, avenue as av
import midstreet as ms, mid_shops as shops, chambers as ch, footing
from random import Random
LOT=186310131
W=gg.W;CREAM=gg.CREAM;OAK=av.GREIGE; BLACK=gg.BLACK; GLASS=sc.GLASS; MOSS=t.M('576338','render')
WHITE=t.M('D5CDBF','render');SAND=t.M('D2C5AA','render')
ASH=t.M('C6C0B3','concrete');RED=t.M('9B5540','brick')
BRICK=t.M('754031','brick');BROWN=t.M('634C3F','brick')
BLUE=t.M('274361');GREEN=t.M('54675B')
ZINC=t.M('838889','metal');GRAY=t.M('75787A','concrete')
TAR=t.M('525257','concrete');SLATE=t.M('494C54','slate')
def along(a,b):return frame(*a,0,atan2(b[1]-a[1],b[0]-a[0]))
def mix(a,b,k):return tuple(u+(v-u)*k for u,v in zip(a,b))
def drop(poly,base,cap,wall,roof):
    prism(poly,base,cap,wall)
    face([(*pt,cap+.017) for pt in poly],roof)
def deck(P,z,c,m,base):
    pts=[(x,y,base) for x,y in P]+[(*q,h) for q,h in zip(P,z)]
    n=len(P)
    faces=[tuple(range(n))[::-1],tuple(range(n,2*n))]
    faces.extend((j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n))
    # Reverse faces as a group to keep the top normal pointing up.
    if sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(P,P[1:]+P[:1]))<0:
        faces=[f[::-1] for f in faces]
    mesh(pts,faces,[m,c]+[m]*n)
def edge(a,b,h,c=t.LEAD,r=.068):
    beam((*a,h),(*b,h),r,c,7)
def band(w,z,n,long,r,tall=True):
    # White continuous transoms interrupted by three full-height fixed lights.
    left=.037;right=w-.037;dx=(right-left)/n
    for j in range(n):
        x=left+(j+.5)*dx
        h=(1.938 if tall else 1.633) if j in long else .431
        box(x,-.119,z-h*.5,dx+.001,.273,h,t.INK)
        t.panel(x,-.268,z-h*.5,dx-.057,h-.048,r.choice(t.GLAZES))
        sc.trim(x,-.299,z-h*.5,dx+.012,h+.009,W,.059 if j in long else .045)
        box(x,-.149,z-h-.041,dx+.023,.371,.082,t.SILL)
        if j in long or r.random()<.12:
            with frame(0,.159,0):av.rain_marks(x+.299,z-h-1.47,z-h-.08,r,1.348)
        if h<.5 and j%11==8:
            with frame(x,-.306,z,roll=.331):
                t.panel(0,0,-.183,dx-.067,.365,t.GLAZES[0])
                sc.trim(0,-.047,-.181,dx-.051,.38,W,.027)
    box(w*.5,-.155,z+.062,w,.376,.118,W)
    box(w*.5,-.157,z+.133,w,.389,.038,t.SOOT)
    for x in (.021,w-.021):
        box(x,-.142,z-.222,.058,.356,.497,W)
def return_strip(p0,p1,p2):
    # Close the wedge between the sills on either side of the splayed corner.
    def direction(a,b):
        d=dist(a,b)
        return (b[0]-a[0])/d,(b[1]-a[1])/d
    a,b=direction(p0,p1);c,d=direction(p1,p2)
    for level in (52.668,56.166):
        for low,hi,reach,col in [(-.51,-.43,.329,t.SILL),(-.43,.006,.311,W),
                                    (.006,.117,.339,W),(.117,.152,.352,t.SOOT)]:
            x,y=p1
            prism([p1,(x+b*reach-a*.002,y-a*reach-b*.002),
                   (x+d*reach+c*.002,y-c*reach+d*.002)],level+low,level+hi,col)
def fan(x,y,z,R):
    for j in range(16):
        a=j*pi/8
        with frame(x,y,z,0,-a):
            t.vpoly([(.057*R,.014*R),(.776*R,-.055*R),(.919*R,.039*R),(.516*R,.132*R)],-.026,0,t.LEAD)
    for k in range(1,5):gg.ring(x,y-.046,z,R*k/4,.008,t.IVORY)
    for j in range(12):
        a=j*pi/6
        beam((x,y-.06,z),(x+R*cos(a),y-.06,z+R*sin(a)),.009,t.TRIM,5)
    beam((x,y-.044,z),(x,y-.085,z),.116*R,t.IVORY,12)
def outdoor_unit(x,z,y=-.432):
    box(x,y,z,1.192,.442,.938,t.IVORY)
    for s in (-1,1):
        box(x+s*.409,y,z-.517,.076,.523,.081,t.LEAD)
        beam((x+s*.41,y+.191,z-.814),(x+s*.41,y-.129,z-.541),.028,t.LEAD,6)
    beam((x-.123,y-.221,z),(x-.123,y-.237,z),.392,BLACK,24)
    fan(x-.123,y-.262,z,.381)
    box(x+.398,y-.246,z,.294,.046,.751,WHITE)
    for k in range(7):box(x+.416,y-.274,z+.131-k*.046,.168,.018,.018,t.SILL)
    for i in (0,1):
        sc.wire([(x+.422,-.399,z-.419),(x+.412-i*.31,-.265,z-.747),
             (x+.917+i*.167,-.203,z-.614),(x+.943+i*.191,-.199,z+.06)],.143,0,.022)
        box(x+.943+i*.191,-.218,z+.06,.136,.087,.158,CREAM)
def louvre(x,z,w,h,d=.218):
    box(x,-d,z,w,.083,h,t.IRON)
    for j in range(max(2,round(h/.067))):
        with frame(x,-d-.064,z-h*.5+.042+j*.067,roll=.387):
            box(0,0,0,w-.103,.052,.039,ZINC)
    sc.trim(x,-d-.073,z,w,h,t.SILL,.055)
def door(x,w,z,h,c,roller=False):
    match=t.LEAD if roller else c
    box(x,-.155,z+h*.5,w,.108,h,match)
    if roller:
        for j in range(round(h/.071)):
            box(x,-.235,z+.036+j*.071,w-.042,.061,.046,ZINC)
    else:
        sc.trim(x,-.234,z+h*.5,w,h,c,.081)
        if w>1.5:box(x,-.244,z+h*.5,.023,.064,h,BLACK)
        x1=x-.106 if w>1.5 else x+w*.316
        box(x1,-.286,z+1.053,.05,.081,.217,ZINC)
        box(x1-.057,-.332,z+1.106,.165,.04,.042,ZINC)
        box(x,-.223,z+1.657,.44,.029,.162,GREEN)
        label('EXIT',x,-.242,z+1.66,.091,W,font='Sans')
    box(x,-.122,z+h+.104,w+.326,.244,.261,t.SILL)
    box(x,-.252,z-.034,w+.156,.208,.084,t.KERB)
def wing(Q,L,r):
    start,end=Q[2:4];span=dist(start,end)
    corner=mix(Q[4],Q[5],.463)
    inner=(-1.438,14.017)
    a=atan2(end[1]-start[1],end[0]-start[0])
    def local(q):
        x=q[0]-start[0];y=q[1]-start[1]
        return x*cos(a)+y*sin(a),-x*sin(a)+y*cos(a)
    # A narrow stair bay connects the older curved wall to the ribbon facade.
    H=57.293
    crest=(-.947,12.347)
    link=[L[5],L[4],L[3],Q[1],start,inner,crest]
    drop(link,40.117,56.411,SAND,TAR)
    with along(L[3],Q[1]):
        w=dist(L[3],Q[1])
        box(w*.5,-.032,51.33,w,.149,10.56,SAND)
        door(w*.449,1.051,46.012,2.434,GREEN)
        with frame(0,-.138,0):t.sash(w*.5,50.521,1.147,1.47,r,W)
        av.plate(w*.521,49.237,'BERKELEY  AVENUE',1.679)
    with along(Q[1],start):
        box(dist(Q[1],start)*.5,-.06,51.584,dist(Q[1],start),.212,10.797,WHITE)
    # Continuous weathering of the full side and much lower gutter than ridge.
    s,back,last=local(Q[4]),local(corner),local(inner)
    with along(start,end):
        P=[(0,0),(span,0),s,back,last]
        prism(P,49.136,H,WHITE)
        prism([(0,2.159),(13.921,2.159),(13.921,.017),(span,0),s,back,last],40.005,49.169,WHITE)
        for level,breaks in [(52.668,[2,10,18]),(56.166,[2,10,18])]:band(span,level,24,breaks,r)
        for z,thick in [(49.307,.105),(57.254,.153)]:box(span*.5,-.085,z,span,.221,thick,t.SILL)
        with frame(0,.157,0):
            for k in range(19):av.rain_marks(k+.641,54.545,H-.029,r,r.uniform(.903,2.538))
        # Actual lower window dimensions change with the gradient.
        axis=[0,2.625,6.815,10.305,13.971]
        for j,(lo,hi) in enumerate(zip(axis,axis[1:])):
            x=(lo+hi)*.5;z=footing.here(x,-.364)+.507
            h=49.18;w=hi-lo
            box(x,1.076,h-.085,w,2.258,.15,GREEN)
            box(x,1.138,z-.136,w,2.566,.252,t.M('846345'))
            box(x,.033,z-.794,w,.437,1.609,GREEN if j%2 else BLACK)
            ms.opening(lo+.135,hi-.184,h,GREEN,2 if j!=1 else 4,(),0,h-.652,z)
            post=BLACK if j==0 else t.M('58AD49')
            box(lo,.018,47.759,.34,.531,3.293,post)
            if j:
                for k in range(4):
                    z0=46.191+k*.787
                    t.vpoly([(lo-.17,z0+.211),(lo+.17,z0),(lo+.17,z0+.389),(lo-.17,z0+.602)],-.267,-.222,t.M('B7392A'))
            table=z+.296
            box(x,.668,table,w-.417,.731,.057,OAK)
            box(x,.668,table-.052,w-.438,.711,.067,t.M('735444'))
            for u in (-.276,.276):
                cyl(x+u*w,.691,table-.427,.049,.761,t.IRON,10)
            box(x,1.566,z-.037,w-.216,.654,.264,t.M('6E3026'))
            box(x,1.758,z+.231,w-.18,.219,.549,t.M('833D2D'))
            for k in range(1,round(w*5)):
                xx=lo+.174+(w-.35)*k/round(w*5)
                box(xx,1.642,z+.241,.014,.028,.482,t.M('522921'))
            for u in (-.743,.633):
                cyl(x+u,.471,table+.15,.041,.26,t.GLAZES[3],10)
                cyl(x+u,.471,table+.332,.016,.122,t.GLAZES[3],10)
                ch.lamp(x+u,.855,h-.136,.532+j*.056)
            box(x,1.742,h-.876,w-.435,.291,.072,OAK)
            for k in range(round(w*3)):
                xx=lo+.425+k*(w-.804)/max(1,round(w*3)-1)
                y=1.702;bb=h-.84
                c=r.choice([t.M('355144'),t.M('70412D'),t.M('192D22'),t.M('9F6734')])
                cyl(xx,y,bb+.099,.054,.192,c,9)
                cyl(xx,y,bb+.203,.053,.057,c,9,.019)
                cyl(xx,y,bb+.262,.019,.084,c,9)
                cyl(xx,y,bb+.095,.055,.092,r.choice([CREAM,W,BLACK]),9)
                cyl(xx,y,bb+.311,.02,.019,OAK,9)
            box(x,1.918,47.771,w,.057,3.187,t.M('6E422B','brick'))
            shoplight(x,.891,h-.251,w*.714,54,(1,.619,.379))
        box(4.685,-.194,49.498,4.297,.432,.576,BLACK)
        for zh in (49.21,49.731,49.816):box(4.673,-.303,zh,4.486,.363,.091,t.IRON)
        for j in range(6):
            x=14.313+j*.903
            box(x,-.058,48.337,.897,.122,1.97,WHITE)
        door(15.068,1.066,47.497,1.763,t.IVORY)
        louvre(16.947,48.926,1.883,.496,.116)
        for x in [12.751,19.628]:
            box(x,-.253,51.852,.166,.225,.18,BLACK)
        return_strip((0,0),(span,0),s)
        return_strip((span,0),s,back)
        for q0,q1 in [((span,0),s),(s,back)]:
            with along(q0,q1):
                length=dist(q0,q1)
                band(length,52.668,max(1,round(length/.841)),[],r)
                band(length,56.166,max(1,round(length/.841)),[0] if length>2 else [],r)
                if length>2:
                    door(length-1.471,2.387,48.093,2.185,ZINC,True)
                    door(length-3.443,.993,48.114,2.159,t.LEAD)
                    box(length-2.197,-.194,50.629,3.853,.223,.349,t.LEAD)
                    for i in range(4):
                        x=.514+i*.593
                        t.panel(x,-.003,49.447,.604,r.uniform(1.017,1.31),[ASH,WHITE,SAND,ASH][i])
                    for x in (.82,1.179):
                        sc.wire([(x,-.053,50.992),(x+.126,-.061,50.331),(x+.113,-.054,49.658)],.063,.008,.014)
                        box(x+.114,-.051,49.61,.103,.09,.17,GRAY)
                    av.plate(1.385,51.861,'THERE AND BACK AGAIN LANE',2.599,-.33)
        # Return above the low kitchens, several narrow and blind vents.
        with along(back,last):
            width=dist(back,last)
            for j in range(6):
                x=1.898+j*3.401
                for h in (51.454,54.902):t.sash(x,h,1.031,1.212,r,t.TRIM,front=False)
            for j in range(2):outdoor_unit(9.474+j*1.547,53.595)
            for x in (.578,width-.574):
                with frame(x,0,49.908):t.pipe(0,H-49.91,r,-.241)
        # Section cuts follow the T-shaped end: historic front strip rising
        # to the flat maintenance roof and the lower inner gutter.
        pts=[(-.221,.147),(span,.121),s,back,last]
        rises=[(0.,56.146),(.132,57.477),(.459,60.227),(.65,59.218),(1.,58.802)]
        for j,((u,z),(v,hh)) in enumerate(zip(rises,rises[1:])):
            b0,b1=mix(pts[0],last,u),mix(pts[0],last,v)
            d0,d1=mix(s,back,u),mix(s,back,v)
            deck([b0,d0,d1,b1],[z,z,hh,hh],SLATE if j in (0,1) else GRAY,WHITE,55.582)
            edge(b0,d0,z+.058)
            if j==1:
                for k in range(1,12):edge(mix(b0,b1,k/12),mix(d0,d1,k/12),z+(hh-z)*k/12+.005,t.SOOT,.012)
        # Zinc flat over the back rooms and individual pipe penetrations.
        for j in range(4):
            x=1.954+j*3.546
            cyl(x,6.445,59.041,.107,.448,t.LEAD,10)
            cyl(x,6.445,59.277,.152,.054,t.IRON,10)
        for j in range(3):
            with frame(2.41+j*4.357,1.597,58.083,roll=.785):
                box(0,0,0,2.104,1.156,.167,t.LEAD)
                box(0,0,.129,1.947,.997,.102,t.GLAZES[1])
                for x in (-.686,0,.686):box(x,0,.186,.045,.998,.064,t.TRIM)
    # Over the narrow stair bay. Connect to 89's zinc ridge, not to its windows.
    deck([L[5],L[4],Q[1],start,inner,crest],[60.764,58.288,58.63,56.121,59.226,60.618],TAR,SAND,55.004)
    return corner

def brickhead(x,z,w,wall):
    # Segmental soldier course and lime joints.
    rad=.096/(w*.5)**2
    for j in range(13):
        a=(j/13-.499)*w;b=((j+.967)/13-.499)*w
        t.vpoly([(x+a,z+.094-rad*a*a),(x+b,z+.094-rad*b*b),
           (x+b*1.131,z+.293-rad*b*b),(x+a*1.131,z+.293-rad*a*a)],-.244,-.112,wall if j%4 else RED)
def shed(l,w,d,base,level,ridge,wall,roof,r,style,corner=None):
    with along(l[0],l[1]):
        if style=='five':
            # This narrow element has a ridge normal to the alley.
            a=atan2(l[1][1]-l[0][1],l[1][0]-l[0][0])
            u,v=corner[0]-l[0][0],corner[1]-l[0][1]
            p0,p1,p2,p3=(0,0),(w,0),(u*cos(a)+v*sin(a),-u*sin(a)+v*cos(a)),(-2.127,10.17)
            k,m=(w*.638,0),mix(p3,p2,.563)
            deck([p0,k,m,p3],[level,ridge,ridge,level],roof,wall,level-.462)
            deck([k,p1,p2,m],[ridge,level,level,ridge],roof,wall,level-.462)
            edge(k,m,ridge+.067)
            prism([p0,p1,p2,p3],base,level-.327,wall)
            with frame(2.896,4.646,ridge+.042,.196):
                box(0,0,0,.834,1.081,.32,t.LEAD)
                box(0,0,.169,.724,.947,.046,t.GLAZES[1])
                box(0,0,.201,.034,.967,.041,W)
        elif style=='flat':
            drop([(0,0),(w,0),(w,d),(0,d)],level-.449,level,wall,roof)
            ms.skylight(w*.533,2.043,level,1.667,1.821)
            for x in (.134,w-.115):edge((x,0),(x,d),level+.111,wall,.146)
            edge((0,.026),(w,.026),level+.116,wall,.147)
        else:
            a,b,c,d0=(0,0),(w,0),(w,d),(0,d)
            e,f=(0,d*.486),(w,d*.486)
            deck([a,b,f,e],[level,level,ridge,ridge],roof,wall,level-.435)
            deck([e,f,c,d0],[ridge,ridge,level,level],roof,wall,level-.435)
            edge(e,f,ridge+.056)
            edge(a,b,level+.036)
            if style=='industrial':
                for j in range(1,18):
                    k=j/18
                    beam((w*k,0,level+.014),(w*k,d*.486,ridge+.013),.022,GRAY,6)
        if style!='five':box(w*.5,d*.5,(base+level-.327)*.5,w,d,level-base-.327,wall)
        h=level-.125
        if style=='flat':
            door(.837,1.174,footing.here(.837,-.574)+.034,2.076,t.LEAD)
            door(w*.622,1.956,footing.here(w*.622,-.511)+.017,2.098,GREEN,True)
            outdoor_unit(w*.529,level-.926)
            louvre(w-.739,49.116,.884,.638)
        if style=='industrial':
            # Construction was in progress in the 2024 view. Keep earlier
            # steel casements where the new work is hidden by the scaffold.
            for j in range(5):
                x=(j+.5)*w/5
                z=level-2.321
                t.panel(x,-.061,z+.833,w/5*.641,1.782,t.GLAZES[j%4])
                sc.trim(x,-.099,z+.839,w/5*.654,1.794,BLACK,.052)
                for u in (-.159,.159):box(x+u*w/5*.641,-.107,z+.841,.021,.062,1.773,BLACK)
                for dz in (.522,1.09):box(x,-.109,z+dz,w/5*.636,.064,.037,t.IRON)
                brickhead(x,z+1.714,w/5*.657,wall)
                if j in (0,4):louvre(x,49.738,.754,.879,.103)
                if j in (1,2) or j==3:
                    door(x,w*.131,footing.here(x,-.448)+.079,2.363,BLUE if j==2 else GREEN)
                    for k in range(7):box(x+(k-3)*.16,-.226,49.429,.018,.026,2.119,BLACK)
            box(w*.5,-.173,51.113,w-.319,.293,.188,BLUE)
            for x in (.086,w-.104):
                with frame(x,0,47.992):t.pipe(0,h-47.935,r)
            av.plate(w*.36,51.231,'THERE AND BACK AGAIN LANE',2.186,-.339)
        if style=='five':
            # Use a separate row of attic lights and a darker header at the door.
            for j in range(3):
                x=(j+.543)*w/3
                t.sash(x,50.898,1.079,1.234,r,W,rows=2)
                box(x,-.127,51.731,1.065,.097,.061,W)
                if j:
                    t.sash(x,48.615,1.196,1.804,r,W,rows=2)
                    brickhead(x,50.418,1.261,wall)
                else:
                    door(x,1.079,footing.here(x,-.553)+.161,2.051,BLUE)
                    box(x,-.162,50.765,1.323,.277,.162,BLUE)
                    av.steps(x,footing.here(x,-.553)+.155,1.23)
            for j in range(5):
                box(w*.167+j*w*.166,-.022,50.63,.208,.078,.111,t.TRIM)
            with frame(w-.088,0,47.105):t.pipe(0,5.73,r)
        if style=='hip':
            for j in range(3):
                x=(j+.5)*w/3
                z=51.113
                t.sash(x,z,.88,1.529,r,W,rows=2)
                brickhead(x,z+1.529,.969,RED)
                if j==0:door(x,.975,48.297,2.129,BLUE)
                else:
                    t.sash(x,48.99,1.035,1.533,r,W,rows=2)
                    brickhead(x,50.516,1.048,RED)
            with frame(.086,0,48.063):t.pipe(0,5.434,r)
        back=(p2,p3) if style=='five' else ((w,d),(0,d))
        with along(*back):
            n=max(1,floor(dist(*back)/1.51))
            for j in range(n):
                t.sash((j+.5)*dist(*back)/n,level-2.241,.997,1.416,r,t.IVORY,front=False)
def rear(Q,corner,r):
    # One-storey machine room, vented roller door and traditional mews.
    w=dist(Q[5],corner)
    with along(corner,Q[5]):
        drop([(0,0),(w,0),(w,5.74),(-1.006,5.74)],42.68,51.533,BRICK,GRAY)
        box(w/2,-.037,51.596,w,.174,.154,t.LEAD)
        zz=footing.here(1.225,-.541)+.024
        box(w*.5,-.166,50.347,w,.249,.225,t.SILL)
        door(1.201,1.542,zz,2.047,t.INK)
        door(w-.963,1.396,footing.here(w-.963,-.501)+.01,1.974,GREEN)
        outdoor_unit(.997,50.913)
        louvre(2.16,50.746,.534,.418,.108)
        with frame(w-.088,0,48.133):t.pipe(0,3.55,r)
        for k in (.209,.433):cyl(k,-.167,50.497,.021,2.242,BLACK,7)
        for x,y in [(.941,1.466),(2.741,2.692)]:
            ms.skylight(x,y,51.54,.935,1.015)
    start,end=Q[5],Q[6]
    joints=[mix(start,end,k) for k in (0,.252,.698,1)]
    for j,segment in enumerate([('hip',7.037,53.544,54.887,RED,t.M('8D5343','slate')),
            ('industrial',7.506,54.022,55.854,BRICK,SLATE),
            ('flat',6.741,51.201,51.201,BROWN,t.M('875140','concrete'))]):
        style,d,e,h,m,c=segment
        a,b=joints[j:j+2]
        shed((a,b),dist(a,b),d,43.041,e,h,m,c,r,style)
    a,b=Q[6:8]
    shed((a,b),dist(a,b),10.284,42.611,52.018,53.411,RED,t.M('595454','slate'),r,'five',Q[8])
    # Local fall at the southern return follows the entrance to the lane.
    a,b=Q[7:9];width=dist(a,b)
    with along(a,b):
        box(width*.5,.342,47.167,width,.636,9.381,BRICK)
        for j in range(4):
            x=(j+.5)*width/4
            t.sash(x,49.679,1.219,1.754,r,W,rows=2)
            brickhead(x,51.433,1.25,RED)
            if j>=2:
                t.sash(x,47.272,1.237,1.411,r,t.IVORY,rows=2)
                brickhead(x,48.683,1.261,RED)
            else:louvre(x,48.841,1.022,.531,.088)
        with frame(width-.148,0,44.577):t.pipe(0,7.459,r)
        edge((.068,.066),(width-.061,.066),52.122,t.IRON)
def lean(x0,x1,y0,y1,ridge,low,high,c,wall,r,lights=0,hip=.0):
    # Long and narrow backs to the terrace run across the pitch direction.
    a,b,c0,d=(x0,y0),(x1,y0),(x1,y1),(x0,y1)
    k,l=(ridge,y0+hip),(ridge,y1-hip)
    drop([a,b,c0,d],40.517,low-.18,wall,BLACK)
    deck([a,k,l,d],[low,high,high,low],c,wall,low-.235)
    deck([k,b,c0,l],[high,low,low,high],t.M('5C4642','slate'),wall,low-.235)
    edge(k,l,high+.024,t.M('9D6044','trim'))
    for u,v in ((a,d),(b,c0)):edge(u,v,low+.019,t.LEAD)
    if hip:
        for u,v,j in [(a,b,k),(c0,d,l)]:
            deck([u,v,j],[low,low,high],c,wall,low-.326)
            for p in (u,v):beam((*p,low),(*j,high),.056,t.SOOT,7)
    for j in range(lights):
        y=y0+hip+1.078+(y1-y0-2*hip-2.156)*(j+.5)/lights
        x=x0+(ridge-x0)*.462
        with frame(x,y,low+.462*(high-low),pi/2,0,atan2(low-high,ridge-x0)):
            box(0,0,.073,.742,1.11,.137,t.LEAD)
            box(0,0,.154,.624,.948,.05,t.GLAZES[0])
            box(0,0,.194,.026,.953,.065,W)
    with frame(x1,y1,0,pi):
        t.sash((x1-x0)*.5,low-1.908,1.215,1.427,r,t.IVORY,front=False)
def court(Q,r):
    # Slab and stepped service decks read from the one metre surface grid.
    drop([Q[9],Q[12],Q[13],Q[14],Q[15],Q[16],Q[17],(-.45,14.005),(-4.098,29.981),(-31.625,29.847),Q[8]],
         39.122,44.063,BROWN,TAR)
    drop(Q[9:13],39.122,44.202,BRICK,TAR)
    drop([(-30.82,10.438),(-15.711,10.16),(-15.646,28.724),(-30.815,28.587)],
         40.517,46.744,BROWN,TAR)
    lean(-38.745,-31.811,16.121,26.118,-35.382,45.422,46.687,SLATE,RED,r,2)
    lean(-30.878,-24.156,13.392,27.978,-27.612,47.397,49.959,t.M('BC6640','slate'),RED,r,0,1.498)
    lean(-22.961,-16.511,12.183,27.805,-20.025,47.248,50.238,t.M('754F44','slate'),BROWN,r,1,2.177)
    lean(-16.362,-9.132,10.662,26.972,-12.776,47.302,48.877,t.M('914F3A','slate'),RED,r,4,2.034)
    for x,w in [(-33.76,2.813),(-23.968,2.077),(-39.185,1.935)]:
        y=14.228 if x<-36 else 16.195
        drop([(x,10.961),(x+w,10.961),(x+w,y),(x,y)],41.412,48.541,BRICK,TAR)
        ms.skylight(x+w*.5,(y+10.961)*.5,48.546,1.31,(y-10.961)*.565)
    drop([(-26.411,27.802),(-24.927,27.802),(-24.927,29.779),(-26.411,29.779)],45.087,51.191,BROWN,TAR)
    box(-25.713,28.768,51.32,1.176,1.437,.209,t.LEAD)
    # Linear patent glazing to the 81 store, opposite its front arcade.
    span=11.014
    for x in (-31.036,-23.569):
        for j in range(11):
            y=16.367+j*span/11
            box(x,y,47.612,1.105,1.017,.278,t.LEAD)
            box(x,y,47.756,.946,.881,.041,t.GLAZES[1])
            box(x,y,47.796,.025,.878,.014,W)
    drop([(-9.277,10.981),(-.109,11.301),(-.863,16.162),(-9.272,16.17)],40.183,47.502,RED,TAR)
    drop([(-9.432,16.015),(-.555,16.059),(-2.67,30.178),(-9.497,30.147)],40.174,50.037,BROWN,TAR)
    for x,y in [(-7.605,17.907),(-6.186,19.837),(-7.773,23.259),(-7.849,27.006)]:
        ms.skylight(x,y,50.055,1.648,1.912)
    for j in range(4):
        x=-8.213+j*1.84
        box(x,14.138,48.113,1.262,1.615,1.247,ASH)
        with frame(x,14.122,48.761,0,0,-pi/2):fan(0,0,0,.452)
    for x,y in [(-4.429,17.889),(-4.827,21.37),(-5.691,24.324)]:
        box(x,y,50.484,1.345,1.077,.933,ASH)
        with frame(x,y,50.955,0,0,-pi/2):fan(0,0,0,.445)
        beam((x,y,50.631),(x+1.672,y,50.631),.266,ZINC,12)
    for j in range(4):
        box(-7.981+j*1.151,28.595,50.38,.124,1.131,.69,t.LEAD)
    box(-6.255,28.594,50.778,4.947,1.188,.362,ZINC)
def build(L,r):
    import kit
    gg.remove_context(LOT)
    T=kit._stack[-1].inverted()
    Q=[(T@Vector((*p,0)))[:2] for p in gg.ext(LOT)]
    assert len(Q)==18 and abs(Q[2][0]-7.77)<.03
    group='05  /  Backstreets'
    setgroup(group,'Berkeley Avenue   /   Ribbon windows · 186310131')
    corner=wing(Q,L,r)
    setgroup(group,'There and Back Again Lane   /   5 and workshops · 186310131')
    rear(Q,corner,r)
    setgroup(group,'Park Street   /   Rear valley roofs · 186310131')
    court(Q,r)
