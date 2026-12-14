"""Banded house, arched storefronts and the upper end of Park Street.
No. 24 and its narrow stair parcel share a roof and one three-window composition.
Street evidence and roof interpretation are documented in v2_refs.txt.
"""
from kit import *
from math import *
import terrace as t, rooftops as roofs, corner as c, chambers as ch, shopcraft as s
SPA,SOB,STAIR,HUB,GAN,TOR,CUP,YAK,JIG,BLK=190054085,511355833,190054086,186312017,186312047,190054081,186312034,186312041,186312030,186312050
# ground cornice, eaves above pavement and ridge AOD
HEIGHTS={SPA:(4.297,11.541,35.25),SOB:(4.108,11.354,34.824),HUB:(4.68,11.97,44.63),
 GAN:(4.685,12.011,45.283),TOR:(4.121,11.84,52.41),CUP:(4.512,12.46,54.78),
 YAK:(4.155,12.422,55.26),JIG:(4.194,12.723,55.862),BLK:(4.221,12.97,56.14)}
BATH=t.M('CAAF86','stone')
TR=t.M('BFB19D','trim')
GREY=t.M('777F7F')
INK=t.M('1F2224')
BLACK=t.M('121419')
WHITE=t.M('EAE6DE')
IRON=t.M('242729','iron')
PINK=t.M('D48791','render')
CLEAR=ch.GLASS
def darkfan(x,z,w,h,blue=False):
    r=w/2
    t.vpoly([(x+r*cos(j*pi/24),z+h*sin(j*pi/24)) for j in range(25)],-.099,-.064,t.GLAZES[0])
    for j in range(1,8):
        q=pi*j/8
        beam((x,-.142,z),(x+r*cos(q),-.142,z+h*sin(q)),.019,s.DUST if blue else t.IVORY)
    box(x,-.117,z,w,.093,.053,t.SILL)
    t.arch(x,-.207,z,h,r,.067,TR,17,.129,False)
def banded(w,b,h,r):
    stone=t.M('BDA785','stone')
    # Deep rusticated joints at street level and continuing quoin bands.
    for k in range(12):
        y=k*.385+.234
        for x,d in [(.371,.683),(4.87,1.024),(w-.378,.681)]:box(x,-.081,y,d,.217,.359,stone)
    for k in range(19):
        for x in (.169,w-.169):
            box(x,-.059,b+.193+k*.381,.338,.147,.359,stone)
    ch.pane(.736,4.349,3.952,GREY,False,-.191,2,.281)
    for k in range(3):
        x=1.341+1.198*k
        box(x,-.253,.632,1.081,.069,.666,t.M('CF673D') if k==2 else GREY)
        for z in [1.34,3.213]:box(x,-.241,z,1.211,.093,.049,GREY)
        beam((x,-.214,2.844),(x,-.235,2.844),.171,t.M('E37B43'),24)
    label('The Orange Tree Hub',2.534,-.274,2.159,.191,t.WHITE,font='Sans')
    label('51',3.691,-.281,1.93,.255,t.WHITE,font='Roman')
    for k in (0,1):box(2.53,-.368,.574+k*.653,3.913,.067,.053,IRON)
    for j in range(25):cyl(.561+j*.16,-.366,.778,.011,1.076,IRON,6)
    # Six panel entrance, radiating fanlight, Doric side pilasters and triglyphs.
    x=w-1.558;blue=t.M('293C56');d=1.328
    s.panel_door(x,-.153,.456,1.227,2.64,blue)
    for k in (-1,1):
        box(x+.293*k,-.183,2.764,.505,.066,.537,blue)
        s.trim(x+.293*k,-.199,2.764,.49,.486,blue)
    darkfan(x,3.099,d,.413,True)
    for side in (-1,1):
        xx=x+.827*side
        box(xx,-.143,1.95,.241,.304,3.021,TR)
        for z,w2,d2,ht,m in [(.578,.331,.414,.328,t.SILL),(.787,.352,.407,.073,TR),(3.24,.313,.378,.099,t.SILL),(3.33,.374,.453,.093,TR)]:
            box(xx,-d2*.5,z,w2,d2,ht,m)
    for dz,ww,dep,m in [(3.473,2.026,.393,TR),(3.607,2.11,.448,t.SILL),(3.731,2.296,.504,TR)]:box(x,-dep/2,dz,ww,dep,.146,m)
    for k in range(5):
        for j in range(3):box(x+(k-2)*.392+(j-1)*.046,-.218,3.463,.023,.075,.156,t.TRIM)
    t.vpoly([(x-1.132,3.779),(x+1.132,3.779),(x,4.271)],-.41,-.145,TR)
    t.vpoly([(x-.964,3.815),(x+.964,3.815),(x,4.192)],-.415,-.406,t.SOOT)
    for k in (-1,1):
        with frame(x+.552*k,-.274,4.05,0,k*.412):
            box(0,0,0,1.342,.566,.114,TR)
            box(0,0,.069,1.38,.584,.036,t.LEAD)
    # The pavement rises along the front. Treads die into the surface.
    for k in range(5):
        box(x,-.367-.294*k,.665-.112*k,1.76,.591,.169,t.SILL)
        box(x,-.621-.294*k,.748-.112*k,1.78,.094,.025,TR)
    for g in [-1,1]:
        xx=x+g*.91
        for k in range(10):
            y=-.185-k*.152;z=.762-k*.056
            beam((xx,y,z-.168),(xx,y,z+.91),.024,IRON,8)
            sphere(xx,y,z+.928,.034,.034,.069,IRON,7,4)
        for z in [1.667,.93]:beam((xx,-.146,z),(xx,-1.593,z-.542),.032,IRON,9)
        beam((xx,-.268,.662),(xx,-1.506,.231),.116,t.KERB,6)
    for z in [4.498,5.212]:box(w/2,-.12,z,w,.267,.082,TR)

def mandala(x,z,scale,sgn):
    for j in range(13):
        a=(.04+.92*j/12)*pi
        for side in (-1,1):
            last=(x,-.475,z)
            for k in range(1,7):
                t0=k/6;r=.513*t0*scale
                nx=x+cos(a)*r*sgn+sin(a)*side*.038*sin(pi*t0)
                pt=(nx,-.475,z+sin(a)*r-cos(a)*side*.038*sin(pi*t0))
                beam(last,pt,.0067,t.IVORY,5);last=pt
def ganesha(w,b,h,r):
    purple=t.M('63395E');gilt=t.M('D4B988','metal')
    aged=t.M('A79882','flaking')
    box(w/2,-.041,b+.276,w,.132,.591,aged)
    for dz,col,dep,ht in [(-.046,t.SOOT,.195,.062),(.024,TR,.232,.062),(.535,t.SILL,.149,.082),(.617,aged,.276,.113)]:
        box(w/2,-dep/2,b+dz,w,dep,ht,col)
    bay=(w-.277)/4
    bt=3.352
    for k in range(4):
        x=.131+bay*(k+.5)
        t.arch(x,-.232,bt,.904,bay*.413,.159,aged,21,.157)
        t.arch(x,-.263,bt,.815,bay*.372,.071,TR,17,.089,False)
        for sgn in [-1,1]:
            xx=x+sgn*bay*.464
            box(xx,-.145,1.337,.139,.298,4.162,aged)
            ch.scroll(xx,bt-.075,-.228)
        if k==3:
            darkfan(x,bt,bay*.717,.729)
            s.panel_door(x,-.123,.204,1.129,2.371,t.M('362633'),True)
            t.panel(x,-.1,2.965,1.174,.72,t.GLAZES[2])
            box(x,-.109,2.639,1.328,.224,.11,t.IVORY)
        else:
            # Stained glass fanlights and curving lead cames.
            for n in range(10):
                a=n*pi/10;d=(n+1)*pi/10
                def fan(q,rr):return (x+rr*cos(q),-.122,bt+.889*rr*sin(q))
                face([fan(0,0),fan(a,.681),fan(d,.681)],[t.M('42365F','glass'),t.M('516157','glass'),t.M('702E30','glass'),t.M('A0824E','glass')][n%4])
                beam(fan(0,0),fan(a,.687),.014,gilt,5)
            for off in [-.324,0,.324]:t.arch(x+off,-.173,bt,.304,.337,.026,gilt,11,.054,False)
    length=bay*3+.165
    box(length/2,-.192,3.049,length,.503,.712,purple)
    for j in (-1,1):mandala(length*.5+j*(length*.5-.591),2.787,1.097,j)
    label('GANESHA',length*.486,-.481,3.053,.518,s.CREAM,font='Sans')
    box(length/2,-.175,2.481,length,.478,.378,BLACK)
    for x,txt in zip((.191,.5,.812),('CLOTHING & HANDICRAFTS','53 PARK STREET','SILVER JEWELLERY')):
        label(txt,length*x,-.429,2.501,.132,t.WHITE,font='Roman',max_width=length*.282)
    for x0,x1 in [(.144,length*.39),(length*.608,length-.144)]:
        ch.pane(x0,x1,2.326,BLACK,False,-.192,0,.293)
        for u in [x0,x1]:box(u,-.223,1.142,.158,.337,2.429,BLACK)
        box((x0+x1)/2,-.203,.067,x1-x0,.342,.527,BLACK)
        for k in range(3):
            xx=x0+(x1-x0)*(.221+.271*k)
            rod=r.choice([purple,t.M('86765B','fabric'),t.WHITE,t.M('548879','fabric')])
            cyl(xx,.313,1.328,.014,1.978,t.BRASS)
            cyl(xx,.308,.871,.235,.978,rod,12,.125)
            sphere(xx,.309,1.544,.189,.117,.347,rod)
            for j in range(4):cyl(xx,.311,.478+j*.118,.23-.014*j,.024,gilt,12)
            cyl(xx,.312,1.881,.062,.115,t.IVORY)
    ch.pane(.393*length,.605*length,2.308,BLACK,True,.463)
    box(length/2,-.188,.027,1.265,.974,.071,t.SILL)
    for k in range(3):box(.204+w*.186*k,-.275,3.489,.166,.204,.083,IRON)
    s.wire([(.171,-.255,b+.088),(w*.627,-.217,b+.056),(w-.11,-.224,b+.176)],.039)

def seat(x,y,z,angle,m):
    with frame(x,y,z,angle):
        for side in (-.194,.194):
            beam((side,-.218,0),(side,.189,.841),.018,IRON,7)
            beam((side,.237,0),(side,-.212,.452),.018,IRON,7)
        for j in range(5):box(0,-.17+j*.08,.437,.451,.063,.022,m)
        for j in range(3):box(0,.116+.041*j,.652+.083*j,.444,.036,.053,m)
def cafe_table(x,y,z,m):
    with frame(x,y,z):
        for a in [-1,1]:
            beam((-.243,a*.243,.0),(.198,-a*.198,.724),.019,IRON)
        for j in range(5):box(0,-.227+.115*j,.747,.592,.103,.041,m)
        cyl(.086,.018,.852,.068,.15,WHITE,10,.085)
        cyl(.086,.018,.93,.072,.014,t.COPPER,10)
def upper_shop(i,w,b,r,slope):
    cool=t.M('7E9395')
    opt={CUP:(t.M('535B61'),GREY,'Coffee Under Pressure',.281,'Roman',WHITE),
         YAK:(INK,t.M('34343B'),'Yakinori',.483,'Italic',t.M('B9B755')),
         JIG:(cool,cool,'J I G S A W',.342,'Sans',BLACK),
         BLK:(t.M('B6BDA6'),t.M('47584C'),'BLANK STREET',.276,'Sans',t.M('2A3733')),
         TOR:(PINK,t.M('835E63'),'TORO',.349,'Light',WHITE),
         SPA:(INK,t.M('37383B'),'PURE',.546,'Light',WHITE),
         SOB:(INK,INK,'S O B E Y S',.328,'Light',WHITE)}
    fascia,m,name,sz,font,letter=opt[i]
    h=s.casing(w,b,m,fascia,.912)
    if i==YAK:
        for j in range(10):box(w/2,-.451,b-.143-.067*j,w-.329,.058,.026,BLACK)
    if i==SOB:cx=w*.687
    else:cx=w*{SPA:.618,YAK:.243,TOR:.247}.get(i,.504)
    label(name,cx,-.496,b-.41 if i!=SPA else b-.332,sz,letter,font=font)
    if i==SPA:
        label('Spa & Beauty',cx,-.5,b-.654,.189,WHITE,font='Light')
        for l,txt in enumerate(('Book online','purespauk.com','Gift cards available')):
            label(txt,w*.166,-.501,b-.247-l*.185,.129,WHITE,font='Light')
    if i==YAK:
        label('Noodle • Bento • Sushi',w*.556,-.5,b-.472,.245,t.M('DE8540'),font='Light')
        box(w-.62,-.861,b+.34,.137,.791,.737,INK)
        beam((w-.612,-.284,b+.734),(w-.612,-1.297,b+.734),.039,IRON)
        for q in (-1,1):
            with frame(w-.62,-.861,b+.34,q*pi/2):
                box(0,-.078,0,.613,.023,.616,WHITE)
                label('Y',0,-.104,.007,.51,INK,font='Roman')
    if i==CUP:
        label('Speciality Coffee & Tea',cx,-.489,b-.668,.128,WHITE,font='Light')
        for xx in (w*.249,w*.615,w*.802):
            if xx>w*.3:
                z=(w/2-xx)*slope+.043
                cafe_table(xx,-.932,z,t.SILL)
                seat(xx-.472,-.93,z+.025,pi*.489,IRON)
                seat(xx+.476,-.91,z-.035,-pi*.478,IRON)
        s.board(w*.454,-1.713,.068,-.52,'COFFEE')
    if i==TOR:
        label('NOODLE   BAR',w*.521,-.518,b-.528,.194,INK,font='Roman')
        for xx in [.441,w-.374]:box(xx,-.194,1.427,.816,.423,3.959,PINK)
    if i==SOB:
        # One unbroken upper storey over the small staircase and the deep shop.
        stair=1.546
        box(stair/2,-.191,h*.5,stair,.329,h+.511,t.SILL)
        box(stair/2,-.313,b-.462,stair,.296,.761,t.IVORY)
        label('Marco Polo',stair/2,-.476,b-.461,.184,INK,font='Roman')
        s.panel_door(.758,-.358,.146,1.132,2.571,t.M('232D2B'),True)
        x=(w+stair)*.5;span=w-stair-.171
        ch.fabric(x,span,b-.151,1.971,1.546,t.M('222328','fabric'))
        with frame(x,-1.171,b-.885,0,0,.735):
            for j,txt in enumerate(('VINTAGE','REWORKED','CLOTHING')):
                label(txt,0,-.112,.376-j*.406,.434,WHITE,font='Sans')
        label('S O B E Y S',x,-1.991,b-1.784,.141,WHITE,font='Sans')
    elif i==YAK:
        s.panel_door(.792,-.246,.198,1.089,2.543,m,True)
        for x in [w*.681,w*.769,w*.858]:seat(x,-.679,(.5*w-x)*slope+.042,.086,t.M('C7612E'))
        s.board(w*.287,-1.641,.096,-.331,'BENTO')
    a=1.526 if i in (SOB,YAK) else .726 if i==TOR else .304
    end=w-(.672 if i==TOR else .272)
    door=w*{CUP:.319,SPA:.598,SOB:.42,YAK:.43,TOR:.731,JIG:.599,BLK:.47}[i]
    ch.pane(a,door-.659,h,m,y=-.161,framebars=max(0,round((door-.66-a)/1.17)-1),knee=.414)
    ch.pane(door-.651,door+.651,h,m,True,.27,1)
    ch.pane(door+.661,end,h,m,y=-.161,framebars=max(0,round((end-door-.66)/1.17)-1),knee=.458)
    for k in range(10):
        xx=a+(end-a)*(k+.5)/10
        box(xx,-.211,h-.411,.034,.089,.824,m)
    box((a+end)/2,-.204,h-.794,end-a,.133,.083,m)
    for x in (a,door-.691,door+.691,end):box(x,-.208,1.473,.126,.22,4.107,m)
    if i==YAK:
        for x in (door+.954,w-.693):box(x,-.241,1.122,1.117,.031,.116,t.M('E36D37'))
    if i==CUP:
        label('Speciality coffee & tea',w*.679,-.207,1.603,.16,t.IVORY,font='Roman')
        box(door,-.193,.039,1.29,1.08,.144,t.TRIM)
    if i==JIG:
        for x in (1.03,2.311,w-1.663):
            cyl(x,.441,.468,.037,.831,IRON)
            m1=r.choice(t.STOCK)
            sphere(x,.428,1.46,.236,.131,.341,m1,11,6)
            cyl(x,.428,.942,.29,.731,m1,14,.156)
            cyl(x,.428,1.804,.094,.136,TR)
def upper(i,w,b,h,m,r):
    sills={HUB:(5.328,9.087),GAN:(5.321,9.079),TOR:(4.946,8.83),CUP:(5.452,9.667),
           YAK:(4.954,9.276),JIG:(5.058,9.318),BLK:(5.156,9.564)}
    y1,y2=sills.get(i,(b+.457,8.414))
    for level,sill in enumerate((y1,y2)):
        for k in range(3):
            x=w*(.177+.323*k)
            hh=2.338 if level==0 else 1.884 if i in (GAN,HUB,SPA,SOB) else 1.515
            ww=1.235 if i in (TOR,GAN,HUB) else 1.169
            t.sash(x,sill,ww,hh,r,t.WHITE,rows=1 if i==SPA or (i==GAN and level==0) else 3,
                   glass=t.M('98A6A8','window') if i==CUP else None)
            if i in (YAK,SPA,HUB,BLK):
                box(x,-.063,sill+hh+.096,ww+.332,.143,.169,m)
            if i==GAN and k==1 and level==0:t.panel(x,-.036,sill+.571,ww-.152,1.027,t.M('865B47','fabric'))
    t.cornice(w*.5,w,h,m)
    if i in (JIG,CUP,TOR):
        for x in [.089,w-.092]:box(x,-.047,(b+h)*.5,.183,.136,h-b,m)
        box(w/2,-.079,y1-.114,w,.2,.096,m)
    if i in [GAN,SPA,SOB,JIG]:
        t.pipe(w-.129,h,r,-.295)
    s.utility(w,b,0,r)

def roofcourt(i,L,w,d,h,peak,r,stone):
    # Roof of the 76–82 row. Preserve the taper of both party returns.
    # Three pitches around a small well on the white corner house, then
    # an open plant deck, a double ridge with a lantern, and the green surface.
    p=t.M('A85535','slate') if i==CUP else t.M('555359','slate')
    with frame(0,0,h):
        box(w/2,.053,.281,w,.281,.588,stone)
        box(w/2,.06,.593,w,.361,.054,t.SOOT)
        box(w/2,.069,.648,w,.382,.066,TR)
        def at(x,y,z):
            a=x/w;b=y/d
            return ((1-b)*x+b*((1-a)*L[3][0]+a*L[2][0]),(1-b)*y+b*((1-a)*L[3][1]+a*L[2][1]),z)
        def pitch(*pts):
            v=[at(*q) for q in pts]
            face(v,p)
        def ridge(a,b,mat=t.LEAD,rad=.074):beam(at(*a),at(*b),rad,mat,9)
        if i==CUP:
            # The courtyard sits between the high front and rear pitches.
            a=3.06;v=d-3.111
            pts=[(0,.311,0),(w,.311,0),(w,d-.162,.0),(0,d-.162,.0)]
            crest=[(0,a,peak),(w-2.891,a,peak),(w-2.891,v,peak),(0,v,peak)]
            well=[(0,a+2.481,.423),(w-4.918,a+2.481,.423),(w-4.918,v-2.71,.423),(0,v-2.71,.423)]
            for k in range(3):
                q=k+1
                pitch(pts[k],pts[q],crest[q],crest[k])
                pitch(crest[k],crest[q],well[q],well[k])
                ridge(crest[k],crest[q],p,.106)
                if k:ridge(pts[k],crest[k],p,.095)
            for k in [1,2]:ridge(crest[k],well[k])
            # No.76: a rolled valley around three slopes, with a narrow well at
            # the party line. Do not use the filled surface of the DSM as a lid.
            prism(L,-.256,-.046,t.LEAD)
            prism([at(*q)[:2] for q in well],-.059,.438,t.LEAD)
            for k in range(3):
                ridge(well[k],well[k+1],t.SOOT,.072)
                ridge(pts[k],pts[k+1],t.LEAD,.056)
            # Keep separate from the adjacent house even when it has a low roof.
            for a0,a1 in zip((pts[0],crest[0],well[0],well[3],crest[3]),(crest[0],well[0],well[3],crest[3],pts[3])):
                A0=at(*a0);A1=at(*a1)
                face([A0,A1,(*A1[:2],-.219),(*A0[:2],-.219)],stone)
                ridge(a0,a1,t.LEAD,.109)
            for u,v0 in [(1,2),(2,3)]:
                x1,y1=L[u];x2,y2=L[v0]
                with frame(x1,y1,0,atan2(y2-y1,x2-x1)):
                    width=hypot(x2-x1,y2-y1)
                    box(width/2,.103,.157,width,.214,.762,stone)
                    box(width/2,.096,.553,width,.239,.046,t.LEAD)
            # Dormer pair set clear of the hip. Both side and front height
            # use the eaves offset plus the slope at the face of each window.
            yaw=atan2(L[2][1],L[2][0]-w)
            for j,q in enumerate((d*.241,d*.498,d*.754)):
                with frame(*at(w-.923,q,0),yaw):
                    roofs.dormer(0,.011,.923*peak/2.891-.042,1.136,1.086,r)
                    box(0,-.016,.904,1.19,.243,.101,t.LEAD)
            for x in (1.661,4.876):
                roofs.dormer(x,1.094,(1.094-.311)*peak/(a-.311)-.062,1.306,1.219,r)
                box(x,1.067,.762,1.381,.302,.143,t.LEAD)
            box(1.634,d*.51,.605,1.431,1.479,.348,t.SILL)
            box(1.634,d*.51,.804,1.318,1.301,.051,t.GLAZES[1])
            for j in range(4):box(1.137+j*.331,d*.51,.844,.037,1.38,.046,t.IVORY)
            box(.732,6.223,.68,.919,.813,.474,t.LEAD)
            cyl(.732,6.223,.928,.328,.062,t.IRON,14)
            roofs.stack(.279,3.426,peak+.987,r,stone,False,True)
        else:
            lip=4.968
            pitch((0,.279,.0),(w,.279,0),(w,2.47,peak),(0,2.47,peak))
            pitch((0,2.47,peak),(w,2.47,peak),(w,lip,.296),(0,lip,.296))
            ridge((0,2.47,peak),(w,2.47,peak))
            for xx in (.109,w-.117):
                roofs.cheek(xx,[(.277,0),(2.47,peak),(lip,.286)],stone)
                box(xx,d*.657,.188,.188,d-.251-lip,.496,t.SILL)
            for j in (0,1):roofs.dormer(1.859+3.792*j,.921,.612,1.151,min(1.195,.594*peak),r)
            deck=ch.cut(L,4.775)
            prism(deck,.005,.319,t.M('5D7D57','paint') if i==BLK else t.M('828280','slate'))
            if i==JIG:
                a=d-5.622;y=d-2.849
                pitch((0,a,.281),(w,a,.281),(w,y,peak*.913),(0,y,peak*.913))
                pitch((0,y,peak*.913),(w,y,peak*.913),(w,d-.18,.268),(0,d-.18,.268))
                ridge((0,y,peak*.913),(w,y,peak*.913))
                for xx in (.106,w-.121):roofs.cheek(xx,[(a,.249),(y,peak*.91),(d-.12,.26)],stone)
                # Glazed double-pitch lantern over the valley.
                xx=w*.426
                box(xx,7.625,.584,4.012,2.977,.539,t.SILL)
                for sgn in (-1,1):
                    with frame(xx,7.625+sgn*.751,1.16,0,0,-sgn*.331):
                        box(0,0,0,3.977,1.649,.061,t.GLAZES[2])
                        for j in range(7):box(-1.954+j*.651,0,.069,.046,1.67,.071,t.IVORY)
                box(xx,7.625,1.468,4.052,.117,.086,t.SILL)
            else:
                for j in range(2 if i==BLK else 3):
                    x=1.41+j*2.11;y=6.631+j*1.429
                    box(x,y,.573,1.058,1.347,.538,t.LEAD)
                    cyl(x,y,.854,.457,.054,IRON,16)
                    for k in range(11):
                        v=2*pi*k/11
                        beam((x,y,.885),(x+.421*cos(v),y+.421*sin(v),.885),.009,t.SILL,6)
                if i==YAK:
                    for k in range(3):
                        for j in range(2):
                            with frame(1.366+k*1.241,11.976+1.837*j,.628,0,0,.159):
                                box(0,0,0,1.21,1.811,.072,t.M('424858','metal'))
                                for a in range(1,4):box(.301*a-.603,0,.043,.014,1.818,.018,t.SILL)
            roofs.stack(w-.348,3.417,peak+.535,r,stone,True,False)
        for k in range(3):
            x,y,_=at(w*(.201+.301*k),d-.174,0)
            box(x,y,.254,.687,.191,.43,t.SILL)

def side74(w,b,h,r):
    wall=t.M('9B5546','brick')
    box(w/2,-.029,h*.5,w,.077,h,wall)
    box(w/2,-.103,(b-.463)*.5,w,.126,b+.483,PINK)
    box(w/2,-.139,b-.164,w,.18,.17,t.SOOT)
    for z in (h-.188,h+.198):box(w/2,-.103,z,w,.21,.179,TR)
    for k in range(5):
        x=(k+.5)*w/5
        for idx,(sill,height) in enumerate([(4.991,2.254),(8.831,1.557)]):
            if k>=3:
                box(x,-.086,sill+height/2,1.237,.101,height,wall)
                box(x,-.188,sill-.063,1.373,.243,.089,t.SILL)
            else:
                with frame(0,-.081,0):t.sash(x,sill,1.212,height,r,t.IVORY)
            for j in range(-2,3):
                v=sill+height+.094
                with frame(x+.31*j,-.148,v,0,.144*j):box(0,0,0,.287,.272,.233 if j else .331,BATH)
        if k==1:
            s.panel_door(x,-.266,1.471,1.16,1.973,INK,True)
            ch.head(x,3.596,1.791,1)
        else:
            mid=2.788-.159*k
            box(x,-.19,mid,.947,.128,1.535,INK)
            t.panel(x,-.259,mid,.826,1.413,t.GLAZES[0])
            box(x,-.271,mid,.022,.049,1.372,t.IVORY)
            box(x,-.264,mid,.843,.049,.028,t.IVORY)
    t.pipe(w*.188,h,r,-.251)

def replace(i,p,z,mini,h,r,occupied):
    if i==STAIR:return True
    if i not in HEIGHTS:return False
    if i==SOB:
        L=t.TERRACE[STAIR][-1]
        p=[L[0],p[1],p[2],L[3]]
        setgroup('04 • Park Street | East','PS 24  ·  Sobeys + stair  /  511355833 & 190054086')
    (X,Y),(U,V)=p[:2];a=atan2(V-Y,U-X)
    w=hypot(U-X,V-Y)
    z=roadheight((U+X)/2,(V+Y)/2)+.133
    slope=(roadheight(X,Y)-roadheight(U,V))/w
    # Corner chamfer and non-rectangular rear edges are not extruded as boxes.
    b,h,top=HEIGHTS[i]
    wall={SPA:t.M('C7B999','stone'),SOB:t.M('B39F7D','stone'),HUB:t.M('B6A78B','stone'),
          GAN:t.M('A79882','flaking'),TOR:t.M('CAAC8F','stone'),CUP:t.M('E8E5DB','render'),
          YAK:t.M('BEA180','stone'),JIG:t.M('CCBB99','stone'),BLK:t.M('B5AA96','stone')}[i]
    with frame(X,Y,z,a):
        L=t.local_coords(p)
        prism(L,mini-z,-.121,t.KERB)
        prism(ch.cut(L,2.858),-.121,b,wall)
        prism(L,b-.056,h,wall)
        ch.interior({CUP:ch.BEAN,TOR:ch.WOOD,YAK:ch.EIGHT,BLK:ch.BEAN,HUB:ch.HAIR,GAN:ch.HAIR,
                     SOB:ch.WORK,JIG:ch.WORK,SPA:ch.HAIR}[i],w,b-(.527 if i==HUB else 1.17 if i==GAN else .857),r,TR)
        upper(i,w,b,h,wall,r)
        if i==HUB:banded(w,b,h,r)
        elif i==GAN:ganesha(w,b,h,r)
        else:upper_shop(i,w,b,r,slope)
        if i in [CUP,YAK,JIG,BLK]:
            roofcourt(i,L,w,(L[2][1]+L[3][1])*.5,h,top-z-h,r,wall)
        else:t.roof(w,t.inscribed(p),h,top-z-h,r,wall,i,True)
    for j,((x,y),(u,v)) in enumerate(zip(p,p[1:]+p[:1])):
        if not j:continue
        ang=atan2(v-y,u-x);wi=hypot(u-x,v-y)
        if i==TOR and j==len(p)-1:
            with frame(x,y,z,ang):side74(wi,b,h,r)
        elif not occupied((x+u)*.5+.302*sin(ang),(y+v)*.5-.302*cos(ang),i):
            with frame(x,y,z,ang):
                dz=max(-5.1,min(0.,ground((x+u)/2,(y+v)/2)-z))
                a=wall if i==CUP and j==1 else t.M('995F4B','brick')
                box(wi/2,-.037,(h+dz-.151)*.5,wi,.092,h-dz+.151,a)
                with frame(0,-.091,0):t.sidewall(wi,h,r,a,int(wi>6.7),base=dz)
    return True
