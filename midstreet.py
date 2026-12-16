"""Mid-slope elevations and roof returns. Independent fascia/eaves levels.
Front floor x increases to the right when standing outside looking in.
All roof profiles are absolute AOD, measured depth into the plan.
"""
from kit import *
import terrace as t, chambers as ch, shopcraft as sc, rooftops as rt, folk
from random import Random
# Sloping plots. The first two numbers are front cornice AOD and occupied
# upper-floor depth. Rear wing tuples are end depth and top AOD.
FACES={
277783078:(35.372,12.593,[(21.302,28.375)],'C2B499','stone',39),
265348912:(36.394,15.997,[],'C1A679','stone',41),
190054096:(36.732,12.198,[(20.183,32.92),(25,26.02)],'C7B18A','stone',40),
190054097:(37.238,11.572,[(21,33.189)],'C5AF88','stone',42),
553633782:(37.994,11.54,[],'C0B297','stone',44),
1290336505:(38.426,7.779,[(11.612,31.171)],'C0A578','stone',46),
190054101:(39.076,7.994,[(11.66,31.866)],'C6B18D','stone',48),
296347559:(39.559,11.54,[],'BBA47A','stone',50),
190054103:(40.355,11.534,[],'C0A479','stone',52),
296347557:(40.752,11.536,[],'C2AC89','stone',54),
190054105:(41.533,11.53,[],'C4B18F','stone',56),
190054083:(42.317,11.52,[],'C1B195','stone',58),
190054107:(43.369,11.532,[],'C9B590','stone',60),
190054108:(43.829,11.35,[],'CDB691','stone',62),
190054109:(44.699,7.234,[(11.177,40.416),(17.311,40.053)],'B19D79','stone',64),
186312014:(43.594,7.325,[(10.546,34.845)],'D3C6B2','render',55),
186312024:(44.0,10.496,[],'DEDAD0','render',57),
186312033:(44.822,10.496,[],'D9D3C5','render',59),
186312043:(45.727,10.49,[],'B7A57C','stone',61),
186310108:(46.382,10.489,[],'C1A87B','stone',63),
186310130:(47.362,10.489,[],'B9A984','stone',65),
}
JOIN={553633782:190054098,1290336505:190054099,296347559:190054102,296347557:190054104}
PROFILES={
 39:([(.221,34.929),(12.486,34.929)],'615B57',0),
 41:([(.206,36.163),(1.844,38.382),(12.432,38.423),(15.996,38.444)],'5B534D',3),
 40:([(.18,36.985),(2.286,38.858),(5.682,39.647),(8.305,39.43),(10.992,38.904),(12.151,38.505)],'995A44',1),
 42:([(.195,37.194),(2.662,39.528),(7.776,39.471),(10.812,39.396),(11.568,37.267)],'69696A',2),
 44:([(.159,37.649),(3.462,40.768),(5.788,40.458),(7.922,40.456),(9.243,40.618),(11.521,39.715)],'A75B3D',0),
 46:([(.163,38.262),(3.822,39.848),(7.757,37.647)],'96513B',0),
 48:([(.163,38.646),(4.043,40.562),(7.931,38.392)],'4F4D52',3),
 50:([(.162,39.202),(4.191,41.017),(8.267,38.994),(11.53,38.901)],'645D57',3),
 52:([(.163,40.118),(1.714,42.095),(11.512,42.162)],'676360',3),
 54:([(.155,40.307),(11.526,40.306)],'696664',0),
 56:([(.155,41.031),(11.515,41.031)],'615E5C',0),
 58:([(.183,42.146),(4.49,44.511),(6.431,43.748),(8.627,44.415),(11.51,42.344)],'A1573B',0),
 60:([(.15,43.078),(5.91,45.864),(11.526,43.978)],'AC5F41',0),
 62:([(.15,43.642),(3.497,46.427),(6.194,45.434),(8.657,46.444),(11.215,44.968)],'964F37',0),
 64:([(.165,44.185),(3.135,44.819),(5.612,44.137),(7.207,41.172)],'595659',0),
 55:([(.155,43.53),(2.487,45.328),(5.511,43.24),(7.313,42.14)],'934F36',0),
 57:([(.15,44.07),(2.852,47.03),(5.286,45.619),(7.763,46.958),(10.467,44.652)],'874933',0),
 59:([(.168,44.543),(2.989,47.923),(5.45,46.514),(7.751,47.858),(10.474,45.185)],'89533A',0),
 61:([(.163,45.602),(2.817,48.024),(5.257,47.969),(10.431,47.808)],'675C59',0),
 63:([(.173,46.408),(1.427,47.581),(3.147,45.545),(10.465,45.461)],'635B52',0),
 65:([(.165,47.429),(3.079,50.606),(5.417,49.061),(7.731,50.642),(10.472,47.389)],'91563B',0),
}
def railcap(w,h,c):
    for dh,d,sz,m in [(-.631,.163,.103,c),(-.542,.332,.116,t.SILL),(-.472,.319,.038,t.SOOT),(-.403,.413,.093,c),(-.322,.498,.063,c),(-.118,.139,.311,c),(.058,.209,.089,t.LEAD)]:
        box(w/2,-d/2-.047,h+dh,w,d+.133,sz,m)
def elevation(w,b,h,r,c,num):
    clay=t.M('A69477','trim')
    # Shallow blocks around recessed sashes, no continuous glass layer.
    count=3
    dx=(w-.516)/count
    import park_sash
    west=park_sash.WEST.get(num)
    c=park_sash.front_wall(num,c,h)
    ww=west[0] if west else min(1.194,dx*.557)
    for j in range(4):
        left=0 if j==0 else .258+(j-.5)*dx+ww*.5
        right=w if j==3 else .258+(j+.5)*dx-ww*.5
        box((left+right)/2,-.045,(b+h)/2,right-left,.213,h-b,c)
    for j in range(3):
        x=.258+(j+.5)*dx
        lev=[(b+.524,h-4.468),(h-3.318,h-1.481)]
        if west:
            _,z0,z1,a0,a1=west
            lev=[(z0,z1),(h-a0,h-a1)]
        elif num in (40,42,44,60,62,64):
            lev=[(b+{40:.89,42:.681,44:.778,60:.787,62:.621,64:.748}[num],h-4.631),
                 (h-3.39,h-1.592)]
        elif h-b<7.02:lev=[(b+.413,b+2.552),(h-3.047,h-1.42)]
        for a,v in [(b,lev[0][0]),(lev[0][1],lev[1][0]),(lev[1][1],h)]:
            box(x,-.045,(a+v)/2,ww,.213,v-a,c)
        for k,(bot,top) in enumerate(lev):
            t.sash(x,bot,ww,top-bot,r,t.IVORY if num in (39,44) else t.WHITE,rows=1 if num==39 else 2 if num==40 else 3)
            if west:continue
            # Five tight voussoirs across the flat head.
            y=top+.172
            for u in range(-2,3):
                l=ww/5
                t.vpoly([(x+(u-.493)*l,top),(x+(u+.493)*l,top),(x+(u+.493)*l*1.264,y+.147),(x+(u-.493)*l*1.264,y+.147)],-.154,-.126,c if u else clay if num==41 else c)
    for u in (.105,w-.105):box(u,-.157,(h+b)*.5,.201,.103,h-b,c)
    railcap(w,h,c)
    if num in (55,57,59,61,63,65):
        import park_trade
        park_trade.services(w,b,h,num)
    for v in (b-.014,b+.053,b+.084):box(w*.5,-.263,v,w,.448,.047,t.SOOT if v<b else clay)
    x=w-.147
    if num in (40,42,44,55,64):
        for k in range(7):
            cyl(x,-.231,b+.556+k*.922,.018,.942,t.IRON,7)
            box(x,-.211,b+.134+k*.922,.09,.046,.026,t.LEAD)
    for u in (.169,w-.169):
        if r.random()<.581 and num not in (61,63,55,57):
            box(u,-.247,b+.228,.244,.14,.181,t.IVORY)
            cyl(u,-.32,b+.228,.034,.049,t.SOOT,8)
def skylight(x,y,z,w,d):
    box(x,y,z+.107,w,d,.227,t.LEAD)
    box(x,y,z+.218,w-.114,d-.121,.049,t.GLAZES[1])
    for k in range(3):box(x+(k-1)*w/4,y,z+.249,.032,d-.05,.036,t.SILL)
def deck(w,d,h,profile,r,c,num,delta=0):
    shape,colour,lights=profile
    skin=t.M(colour,'slate')
    for j,((a,z1),(b,z2)) in enumerate(zip(shape,shape[1:])):
        A=lambda x,y,z:(x+y*delta,y,z)
        pts=[A(x,y,z) for x,y,z in [(0,a,z1),(w,a,z1),(w,b,z2),(0,b,z2)]]
        face(pts,skin)
        if j>0:beam(pts[0],pts[1],.053,t.LEAD,8)
        for x in (.056,w-.056):
            u=A(x,a,z1+.155);v=A(x,b,z2+.155)
            V=[A(x+t1,y,z) for t1 in (-.078,.078) for y,z in [(a,min(h-.742,z1-.039)),(b,min(h-.742,z2-.039)),(b,z2+.187),(a,z1+.187)]]
            mesh(V,[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],c)
            beam(u,v,.103,t.SOOT,6)
        if num in (40,44,46,55,57,58,59,60,62) and abs(z2-z1)>.36:
            # Slightly uneven flashing between the courses, with actual roll at party walls.
            N=ceil(hypot(b-a,z2-z1)/.282)
            for k in range(1,N):
                y=a+(b-a)*k/N;z=z1+(z2-z1)*k/N
                beam(A(.119,y,z),A(w-.119,y,z),.017,t.M('724638','trim'),5)
            with frame(delta*(a+b)/2,0,0):
                rt.pantiles(w,(a,z1),(b,z2),r,skin)
    for y,z in [shape[0],shape[-1]]:
        if z>h-.527:box(w/2+y*delta,y,(z+h-.648)*.5,w,.087,z-h+.651,c)
    if lights==1:
        with frame(w*.5,.897,h-.037):
            box(0,1.114,.699,w*.624,2.235,1.511,t.LEAD)
            box(0,1.061,1.49,w*.643,2.411,.117,t.SLATE)
            for j in range(3):t.sash((j-1)*.195*w,.11,w*.19,1.29,r,t.WHITE,front=False)
    if lights in (2,3):
        for j in range(lights):
            x=w*(j+.5)/lights
            y=.874 if num==52 else 1.13
            (y0,lo),(y1,hi)=shape[:2]
            base=lo+(y-y0)*(hi-lo)/(y1-y0)
            height=1.314 if num==52 else 1.174
            bottom=min(base-.084,h-.025)
            rt.dormer(x,y,bottom,1.247,height,r)
            # Fold the sill apron onto the roof. Cover the vertical face
            # below each sash where the low pitch recedes from the parapet.
            box(x,y+.121,bottom-.122,1.256,.252,.369,t.LEAD)
            point=lo+(y-y0-.318)*(hi-lo)/(y1-y0)
            rt.strip(x,1.334,(y-.328,point+.023),(y+.106,bottom+.057),.018,.038,t.LEAD)
    if num in (39,41,61,63):
        with frame(0,0,shape[-1][1]):rt.plant(w,d,r)
    elif num in (52,54,56):
        level=shape[-1][1]
        if num==52:
            skylight(w*.663,8.618,level,1.463,1.735)
            skylight(w*.287,4.731,level,1.195,1.436)
            with frame(0,0,level):rt.plant(w,d,r)
        else:
            for j in range(3):
                for l in range(3):
                    if j==1 and l==2:continue
                    x=1.33+j*2.259;y=2.425+l*3.113
                    for k in (-.692,.692):box(x+k,y,level+.165,.075,2.623,.326,t.SOOT)
                    with frame(x,y,level+.34,0,0,.135):
                        box(0,0,0,1.864,2.796,.077,t.LEAD)
                        for k in (-.455,.455):
                            for v in (-.676,.676):box(k,v,.051,.879,1.318,.036,t.M('344052','window'))
                        for v in range(15):box(0,v*.173-.173*7,.075,1.734,.006,.004,t.LEAD)
            skylight(w*.5,8.569,level,1.666,1.882)
    else:
        y,z=max(shape,key=lambda a:a[1])
        with frame(0,0,h-.613):
            rt.stack(.292+y*delta,min(d-1.97,y+.318),z-h+1.123,r,t.SOOT,num in (40,55,64),num in (42,44,59))
        if num==42:
            for j in range(2):skylight(1.52+j*3.67,9.327,39.488,1.12,1.311)

def opening(x1,x2,b,colour,n=3,door=(),mid=.406,trans=2.157,threshold=.127):
    # Metal doors, clear glazed transoms and hollow display volumes.
    dx=(x2-x1)/n
    for j in range(n):
        x=x1+dx*(j+.5)
        t.panel(x,-.132,(b+threshold)/2,dx-.016,b-threshold-.012,sc.GLASS)
        sc.trim(x,-.173,(b+threshold)*.5,dx+.021,b-threshold+.032,colour,.072)
        box(x,-.192,trans,dx,.102,.072,colour)
        if j in door:
            sc.trim(x,-.206,(trans+threshold)*.5,dx-.14,trans-threshold-.047,colour,.056)
            side=x+.294*dx
            beam((side,-.284,.877),(side,-.284,1.351),.017,t.LEAD,8)
            for h in (.909,1.313):beam((side,-.283,h),(side,-.187,h),.017,t.LEAD,8)
        elif mid>.09:box(x,-.106,mid*.5+.002,dx,.264,mid+.28,colour)
def interior(w,b,c,r,tr=2.45):
    for x in (.087,w-.087):
        box(x,tr/2,1.418,.185,tr,3.068,c)
    box(w/2,tr-.02,b*.5,w,.073,b+.044,r.choice((t.INK,t.SOOT,sc.INK)))
    box(w/2,tr/2,.035,w,tr,.142,t.M('7D654A','paint'))
    box(w/2,tr/2,b-.037,w,tr,.087,t.IVORY)
    for j in range(5):
        x=.53+(w-1.06)*j/4
        cyl(x,.689,b-.101,.114,.056,t.IRON,10)
        cyl(x,.689,b-.133,.088,.019,t.FIRE,10)
    shoplight(w*.48,.79,b-.161,w*.746,94,(1,.777,.59))
def rack(x,z,c,h,s=1.0):
    beam((x,.738,z),(x,.738,z+h),.025,c,8)
    beam((x-.684*s,.738,z+h),(x+.684*s,.738,z+h),.021,c,8)
    for j in range(9):
        with frame(x+(.14*j-.542)*s,.727,z+h-.13,.896):
            beam((-.196,0,-.093),(0,0,.089),.012,t.WOOD,6)
            beam((.196,0,-.093),(0,0,.089),.012,t.WOOD,6)
            coat=t.STOCK[(j+4)%len(t.STOCK)]
            t.vpoly([(-.183,0),(-.292,-.083),(-.354,-.49),(-.246,-.559),(-.186,-.311),(-.188,-.822),(.181,-.827),(.195,-.31),(.259,-.567),(.339,-.504),(.305,-.076),(.107,.023),(.033,-.039),(-.072,-.037)],-.035,.035,coat)
def camera_shop(w,b,r):
    alloy=t.M('A1A3A0','metal');blue=t.M('244477')
    m=t.M('B7B9B7');h=sc.casing(w,b,alloy,m,.841)
    label('london camera exchange',w*.552,-.436,b-.414,.412,blue,font='Sans',max_width=w*.798)
    for a in range(6):
        with frame(.717,-.449,b-.411,0,a*pi/3):box(.137,0,0,.099,.024,.154,blue)
    cylx=lambda x,y,z,q,c:beam((x,y,z),(x,y-.086,z),q,c,13)
    opening(.222,1.342,h,alloy,1,[0],.1,2.27)
    label('42',.835,-.248,2.654,.411,t.IRON,font='Light')
    opening(1.38,2.501,h,m,1,[0],.1,2.248)
    opening(2.542,w-.22,h,alloy,2,[],.609,2.451)
    for j in range(4):
        z=.687+j*.392
        box(w*.643,.458,z,w*.542,.916,.035,t.LEAD)
        box(w*.643,.024,z-.011,w*.541,.051,.027,t.FIRE)
        for k in range(9):
            x=2.86+k*.387;h0=r.uniform(.115,.206)
            if j==1 and k in (1,2,4,7):box(x,.231,z+.123,.255,.221,.22,r.choice(t.STOCK));continue
            box(x,.361,z+h0/2+.034,.24,.144,h0,t.IRON)
            box(x-.074,.366,z+h0+.039,.077,.062,.031,sc.SILVER)
            cylx(x,.291,z+h0/2+.049,.079,sc.INK)
            cylx(x,.229,z+h0/2+.049,.067,t.LEAD)
            cylx(x,.204,z+h0/2+.049,.052,t.DEEP)
            t.panel(x,.073,z+.064,.111,.049,t.WHITE)
            t.panel(x,.069,z+.062,.068,.011,t.SOOT)
    box(w-.79,-.162,1.624,.737,.064,1.253,blue)
    label('TRADE IN',w-.79,-.208,1.993,.147,t.WHITE,font='Sans',max_width=.639)
    label('CAMERAS',w-.79,-.209,1.797,.141,t.WHITE,font='Sans',max_width=.667)
    for j in range(4):t.panel(w-.79,-.208,1.533-j*.092,.541,.015,t.IVORY)
    shoplight(w*.65,.182,2.44,3.416,37,(.839,.914,1.))
def fitout(w,b,r,num,fall):
    dark=sc.INK
    interior(w,b-.726,dark,r)
    if num==42:camera_shop(w,b,r)
    if num==40:
        m=t.M('C2B9A6','metal');h=sc.casing(w,b,m,t.M('D7CEB7','stone'),1.049)
        label('JACOBS',w*.52,-.461,b-.526,.598,t.M('566939'),font='Italic',max_width=w*.59)
        opening(.172,1.286,h,t.BRASS,1,[0])
        for k,word in enumerate(('BESPOKE','FITTINGS','REPAIRS')):
            box(.727,-.29,.721+k*.596,1.014,.236,.51,t.M('324035'))
            sc.trim(.727,-.41,.721+k*.596,.961,.457,t.BRASS,.017)
            label(word,.727,-.422,.73+k*.596,.131,sc.GOLD,font='Roman',max_width=.827)
            label('•  J A C O B S  •',.727,-.422,.61+k*.596,.057,sc.GOLD,font='Roman',max_width=.816)
        opening(1.347,w-.19,h,t.WHITE,3,[0],.311)
        for j in (0,1):rack(2.987+j*1.335,.152+j*.1,dark,1.535,.912)
        box(2.84,1.807,.642,3.341,.54,.752,t.WOOD)
        for j in range(8):
            box(2.348+j*.333,1.781,1.172,.296,.385,.259,r.choice(t.STOCK))
        t.panel(3.483,2.331,1.623,3.245,1.591,t.GLAZES[0])
        sc.trim(3.483,2.277,1.623,3.318,1.666,t.BRASS,.041)
        shoplight(3.904,.561,2.456,3.678,91,(1,.768,.442))
    if num==39:
        h=sc.casing(w,b,dark,t.M('232120'),.952)
        label('WOK TO WALK',w*.263,-.449,b-.459,.648,t.M('DE602C'),font='Sans',max_width=w*.417)
        opening(.23,4.734,h,dark,2,[],.449,2.49)
        opening(4.767,6.47,h,dark,2,[0,1],.27)
        sc.panel_door(7.246,-.178,.201,1.24,2.48,dark)
        label('39',7.267,-.234,2.829,.291,t.IVORY,font='Narrow')
        box(2.433,.92,.629,3.864,.712,1.237,t.M('7F877F','metal'))
        box(2.433,.92,1.252,4.078,.783,.062,t.IRON)
        for j in range(6):
            x=.741+j*.592;cyl(x,.676,1.294,.212,.08,dark,14,.257)
            for k in range(4):sphere(x,.676,1.336+k*.039,.158,.153,.036,t.IVORY,9,4)
        for j in range(3):
            box(1.037+j*1.611,1.89,2.364,1.504,.169,.669,t.M('252726'))
            for k in range(6):t.panel(1.037+j*1.611,1.777,2.565-.071*k,1.208-.218*(k%3),.018,t.WHITE)
    if num==41:
        c=t.M('B0A082','stone');h=sc.casing(w,b,c,c,.759)
        box(2.47,-.434,b-.466,4.438,.063,.638,t.IVORY)
        label('F U T O N',1.526,-.482,b-.426,.421,dark,font='Sans',max_width=1.487)
        opening(.287,4.973,h,dark,2,[],.512,2.691)
        opening(4.973,5.78,h,dark,1,[0])
        sc.panel_door(6.452,-.228,.174,1.097,2.289,t.M('64696A'))
        for i in range(7):
            z=.616+i*.112
            box(1.586,.55,z,1.815,.841,.104,r.choice(t.STOCK+[t.IVORY,t.WHITE]))
        for x in [3.27,4.14]:
            for y in (.371,1.006):box(x,y,.402,.084,.084,.812,t.WOOD)
            box(x,.722,1.222,.681,.575,.717,r.choice(t.STOCK))
        box(3.699,.672,.857,1.686,.863,.094,t.WOOD)
        t.panel(1.646,-.236,1.81,1.939,.344,t.M('DFBE4A'))
        label('CLEARANCE',1.646,-.243,1.812,.269,dark,font='Sans',max_width=1.89)
    if num>=44:
        import mid_shops
        mid_shops.fit(w,b,num,r,fall)
def replace(i,p,z,mini,h,r,occupied):
    if i==folk.FOLK:return folk.replace(i,p,z,mini,h,r,occupied)
    if i in JOIN.values():return True
    if i not in FACES:return False
    H,d,rear,tint,kind,num=FACES[i]
    if i in JOIN:
        left=t.TERRACE[JOIN[i]][-1]
        p=[left[0],p[1],p[2],left[-1]]
        z=(roadheight(*p[0])+roadheight(*p[1]))*.5+.132
        setgroup('04 • Park Street | East','PS %d  /  %d + %d · shared upper floors'%(num,i,JOIN[i]))
    x,y=p[0];a=atan2(p[1][1]-y,p[1][0]-x);m=t.M(tint,'stone.parade' if kind=='stone' else kind)
    L=t.local_coords(p);w=L[1][0];fw=w
    B={39:3.861,40:3.712,41:3.992,42:3.746,
       55:4.5,57:5.063,59:4.834,61:4.822,63:3.94,65:4.39}.get(num,3.942)
    low=mini-z
    if num==40:fw=7.131
    if num==40:L2=[(0.,0),(fw,0),(6.973,11.18),(6.987,12.198),(.178,d)]
    else:L2=ch.cut(L,d,True)
    # At street level the unit does not absorb the covered public passage.
    pback=ch.cut(ch.cut(L,d,True),2.406)
    fall=(roadheight(*p[1])-roadheight(*p[0]))/w
    with frame(x,y,z,a):
        prism(pback,low,B,m)
        prism(ch.cut(L,2.416,True),low,.038,t.SOOT)
        if num not in (61,63):
            box(w/2,-.084,-.344,w-.014,.412,1.025,t.M('685D52','stone'))
            box(w/2,-.145,.145,w-.052,.362,.063,t.LEAD)
        entrance={39:.699,40:.428,41:.779,42:.324,44:.473,46:.294,48:.368,50:.335,52:.689,
                  54:.141,56:.856,58:.271,60:.358,62:.824,64:.196,61:.86,63:.326}.get(num,.689)
        delta=.186-(entrance-.5)*w*fall
        if delta>.035 and num not in (61,63):
            n=max(1,ceil(delta/.163))
            for j in range(n):
                top=.186-j*delta/n
                box(w*entrance,-.36-.261*j,top-.16,min(1.52,w*.231),.293,.32,t.KERB)
        prism(L2,B,H-z-.616,m)
        box(fw/2,.114,H-z-.317,fw,.249,.714,m)
        elevation(fw,B,H-z,r,m,num)
        fitout(w,B,r,num,fall)
    with frame(x,y,0,a):
        if num==40:folk.corridor()
        setgroup('04 • Park Street | East' if num%2==0 else '03 • Park Street | West','PS %d  /  parapet and service wing · %d'%(num,i))
        deck(fw,d,H,PROFILES[num],r,m,num,0 if num==40 else (L2[-1][0]-0)/d if abs(L2[-1][0])<1.42 else 0)
        # The taller rear has exposed windows above the service wing.
        tail=[v[0] for v in L2 if abs(v[1]-d)<.02]
        if len(tail)>1 and not rear:
            with frame(max(tail),d,z,pi):
                t.sidewall(max(tail)-min(tail),H-z-.61,r,m,1,base=-1.693)
        if len(tail)>1 and rear:
            hi=max(tail);len0=max(tail)-min(tail)
            with frame(hi,d,0,pi):
                for j in range(3):
                    xx=len0*(.196+.301*j)
                    if rear[0][1]<H-3.015:t.sash(xx,H-2.997,.921,1.829,r,t.IVORY,front=False)
                    if rear[0][1]<H-6.109:t.sash(xx,H-6.039,1.061,1.959,r,t.IVORY,front=False)
                box(len0/2,-.052,H-.727,len0,.163,.125,t.IRON)
                cyl(len0-.41,-.066,(H-.754+rear[0][1])*.5,.053,H-.725-rear[0][1],t.IRON,8)
        prev=d
        for k,(stop,top) in enumerate(rear):
            P=ch.cut(ch.cut(L,stop,True),prev)
            if len(P)>2:
                prism(P,mini,top-.056,t.M('AD8670','brick'))
                prism(P,top-.056,top,t.LEAD)
                if k==0:
                    for j in range(2):skylight(w*(.274+.427*j),prev+1.871,top,1.273,1.347)
                    if stop-prev>5.42:
                        with frame(.412,prev+.696,top):rt.plant(w*.791,stop-prev-1.87,r)
                for j,(u,v) in enumerate(zip(P,P[1:]+P[:1])):
                    l=dist(u,v)
                    if l<2.18 or abs(u[1]-prev)<.02 and abs(v[1]-prev)<.02 or top-z<3:continue
                    theta=atan2(v[1]-u[1],v[0]-u[0])
                    with frame(*u,z,theta):
                        box(l/2,.058,top-z+.065,l,.182,.168,t.SOOT)
                        if abs(u[1]-v[1])<1.624:
                            t.sidewall(l,top-z,r,m,0,0)
            prev=stop
    return True
