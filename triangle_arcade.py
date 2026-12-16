"""Queen's Road street elevations. Local x follows the frontage and -Y faces the street.
Two connected but differently weathered Bath stone ranges and their counterparts.
All z values use the existing terrain and DSM building datums.
"""
from triangle_joinery import *
from triangle_shops import freeze,return_pipe,ice,dusk,inkblue,rust,enamel,whitewashed

BIG={227778369,261007877,227778919}
NEXT={261007868,261007874,257139073,261007870,257139074}
PAIR={249628886,249628887,249628892,249628896,249628906,249628899,249628883,252983545}
STRIP={249628882,252983546,249628888,252983544,218391386}
blueiron=m('Arcade / painted struts','233956','metal')
canopy=m('Arcade / rain silk','698882','shelter.glass')
copper=m('Arcade / stained acanthus','534F38','metal')
roof=m('Arcade / scale tiles','53565B','slate')
warm=m('Arcade / painted ashlar','D0BF9F','stone.ashlar')
wash=m('Arcade / cleaned ashlar','D6CBBB','stone.ashlar')
burn=m('Arcade / weathered architrave','897457','stone.soiled')
rope=m('Arcade / weathered capitals','8E7C5D','stone.bath')
sand=m('Arcade / stained gold','B8A07A','stone.ashlar')
silvergreen=m('Arcade / mural ground','CBD5D1','render')
orange=m('Arcade / orange letters','E56221','paint')
aub=m('Arcade / berry','6B3561','paint')
tea=m('Arcade / cut stone','E2DCD1','trim')
smoke=m('Arcade / cherry bronze','45332D','paint')
shutter=m('Arcade / blind ladder','C8C4BB','metal')
gild=m('Arcade / engraved sign','B29B60','paint')
pepper=colours('Arcade / posters','7E262C 953D4B B44C26 C58E35 BF9E52 D4CA8D 759136 869C48 404A2C','paint')
neat=m('Arcade / red rail','AE272B','paint')
printer=m('Arcade / terracotta sign','C65833','paint')
news=m('Arcade / mineral green','494B3E','stone.soiled')
lilac=m('Arcade / lilac','704B7B','paint')
steely=m('Arcade / pewter finish','54565A','paint')
ivory=m('Arcade / light lime','E1D9CC','render')
hot=m('Arcade / spring blue','1D5087','paint')

def fillet(w,z,h,d,col,Y=None):
    bar(w/2,-d*.438 if Y is None else Y,z,w+.023,d,h,col)
def fan(x,z,R,H,bound,material,stone,mode,dep,r,trim=white,n=18):
    """True arch at the top of an open bay. Close the spandrels without
    painting a dark semicircle onto an existing plane or shadowing a fill."""
    P=[(R*cos(a),H*sin(a))for a in np.linspace(0,pi,n+1)]
    for (u,v),(b,d) in zip(P,P[1:]):
        face([(x+b,0,z+d),(x+u,0,z+v),(x+u,0,bound),(x+b,0,bound)],material)
        face([(x+b,0,z+d),(x+b,dep,z+d),(x+u,dep,z+v),(x+u,0,z+v)],stone)
    arch_fill(x,dep,z,R,H,mode,n)
    mould(x,-.028,z,R,H,.089,.114,stone,n)
    mould(x,-.057,z,R+.077,H+.077,.051,.155,stone,n)
    if trim:
        mould(x,dep-.052,z,R-.073,H-.073,.072,.095,trim,n)
        bar(x,dep-.061,z+.019,2*R,.121,.057,trim)

def post(x,z,h,pitch,facing,r):
    pier(x,-.023,z,h-z,.314,facing,stain)
    bar(x,-.051,z+.155,.468,.427,.403,freestone)
    bar(x,-.023,h-.208,.326,.339,.327,copper)
    for j in (-1,0,1):
        for side in (-1,1):
            a=x+j*.094+side*.024
            beam((x+j*.059,-.199,h-.286),(a,-.251,h-.087),.029,copper,7)
            beam((a,-.254,h-.093),(a,-.272,h-.116),.042,strap,7)
    for Z,d,t,col in ((h-.36,.39,.061,strap),(h-.039,.493,.122,copper),(h+.012,.492,.037,iron)):
        bar(x,-.087,Z,d,d*.756,t,col)
    bar(x,-.167,(z+h)/2,.318,.116,.066,copper)

def suspension(x,pitch,h,slant):
    """Slender tubes carry a two-part glazed overhang and return to rosettes."""
    depth=2.68
    for k in (0,1):
        u=x+k*pitch*.5+.012;b=u+pitch*.5-.024
        for a,c in ((-.201,-1.46),(-1.478,-depth)):
            z=h-.183+a*.028;Z=h-.183+c*.028
            face([(u,c,Z),(b,c,Z),(b,a,z),(u,a,z)],canopy)
        beam((u-.012,-.131,h-.117),(u-.012,-depth,h-.221),.026,blueiron,8)
    for y,z,rad in ((-1.469,h-.213,.036),(-depth,h-.093,.058),(-depth+.021,h-.222,.017)):
        beam((x-.011,y,z),(x+pitch+.011,y,z),rad,blueiron,10)
    X=x+slant
    beam((X,-.009,h+1.493),(X,-.099,h+1.493),.128,blueiron,14)
    beam((X,-.101,h+1.493),(X,-.174,h+1.493),.066,lead,10)
    beam((X,-.147,h+1.493),(x,-depth,h-.095),.021,blueiron,6)
    beam((x,-.149,h-.129),(x,-depth,h-.129),.042,blueiron,7)
    beam((x,-depth+.083,h-.088),(x,-depth-.049,h-.088),.117,blueiron,14)
    beam((x,-depth-.052,h-.088),(x,-depth-.082,h-.088),.069,iron,12)
    for y in (-.378,-1.479,-depth+.132):
        cyl(x,y,h-.241,.061,.099,silver,10)

def market(x,width,z,h,i,r):
    u=x-width*.5;a=here(u+.094);b=here(x+width*.5-.094)
    if i in (3,4,7,9,10,13,15,16):
        threshold=door(u,u+width,z,h,smoke,r,.022,2,1.021 if i in (7,16) else .568,.467)
        if i in (9,10):
            for y in (.199,.388):bar(x,y,h-.223,width,.043,.071,neat)
        elif i==16:
            bar(x,-.089,h-.52,width,.243,.931,alabaster)
            for l,word in enumerate(('TRIANGLE','FITNESS')):
                label(word,x,-.224,h-.402-.253*l,.282,brass,max_width=width-.25,font='Sans')
        return
    low=52.318
    skin(u,u+width,z,low,freestone)
    for zz,d,t,M in [(low-.656,.184,.12,stain),(low-.213,.204,.092,alabaster),(low-.05,.269,.131,baths[0])]:
        bar(x,-.068,zz,width,d,t,M)
    frame_fill(u,u+width,low,h,.294,smoke,r,1,.366)
    if i in (0,1,2,5,6):
        W=width-.234;H=h-low-.598;Z=low+H*.5+.084
        bar(x,.142,Z,W,.033,H,pepper[0] if i==5 else orange if i==2 else paper)
        if i in (5,6):
            # Flush, cropped fruit lithographs on two different poster panels.
            # Flat shapes share a single back, without raised circles or shadows.
            import random
            art=random.Random(3936+i)
            for j in range(6):
                for k in range(6):
                    offset=(k*6+j+1)*.00061
                    X=x+(j-2.5+art.uniform(-.23,.21))*W*.182
                    A=Z+(k-2.5+art.uniform(-.24,.19))*H*.178
                    Y=.124-offset
                    if i==5 and k>j+1:continue
                    rad=art.uniform(.188,.321)
                    tone=art.choice([0,1,2,3,4,6,7])
                    def spot(dx,dz,dy,U,V,colour):
                        points=[(max(x-W*.498,min(x+W*.498,X+dx+U*cos(a))),Y-dy,
                                 max(Z-H*.498,min(Z+H*.498,A+dz+V*sin(a))))for a in np.arange(0,6.28,.419)]
                        if max(q[0]for q in points)-min(q[0]for q in points)>.002 and max(q[2]for q in points)-min(q[2]for q in points)>.002:
                            poly=list(dict.fromkeys(points))
                            if len(poly)>2:face(poly,colour)
                    spot(0,0,0,rad,rad*1.034,pepper[tone])
                    spot(rad*.102,rad*.114,.00025,rad*.835,rad*.857,pepper[tone+1])
                    spot(-.058,.071,.00047,.032,.016,bone)
                    if art.random()<.423:spot(.036,.156,.0005,.094,.032,pepper[8])
            if i==5:
                label('Fresh from',x-W*.248,.054,Z+H*.363,.166,paper,max_width=.918,font='Roman')
                label('our growers',x-W*.242,.053,Z+H*.289,.171,paper,max_width=.971,font='Roman')
        if i==2:
            Z=low+.606
            bar(x,-.012,Z,.893,.342,1.177,lead)
            box(x,-.203,Z+.181,.755,.064,.618,coffee)
            box(x,-.241,Z+.184,.601,.041,.448,blue)
            box(x,-.328,Z-.246,.723,.312,.167,zincdark)
            for l in range(4):
                bar(x,-.258,Z-.112+l*.041,.261,.048,.019,silver)
            label('Cash',x,.057,h-.688,.194,paper,font='Sans')
        if i<2:
            for l in range(4):
                bar(x,.097,low+.229+l*.09,W-.07,.043,.086,pepper[6+l%3])
            label('Fresh  food' if i else 'Local',x,.082,low+1.229,.231,orange,max_width=W*.768,font='Sans')
    elif i in (11,14):
        for j in range(3):
            menu(x+(j-1)*.5,.177,low+.666,.428,.411,r,j%2==0)
    else:
        skin(u+.094,u+width-.094,h-.336,h-.055,oak,.149)

honeycomb=m('Arcade / citrus','C5A556','paint')
def balcony(x,w,z,stone):
    with frame(x,0,0):
        bar(w*.5,-.533,z,w+.168,1.229,.216,stone)
        bar(w*.5,-.567,z+.141,w+.239,1.267,.127,stain)
        bar(w*.5,-1.049,z+.254,w+.09,.201,.21,stone)
        for X in np.linspace(.173,w-.173,8):
            bar(X,-.538,z-.204,.226,1.161,.179,freestone)
            bar(X,-.829,z-.329,.201,.267,.173,baths[2])
            beam((X,-.146,z-.633),(X,-.882,z-.317),.096,stone,9)
        for X in np.linspace(.126,w-.126,5):
            box(X,-1.048,z+.536,.202,.219,.684,stone)
        for k in range(26):
            X=(k+.5)*w/26
            cyl(X,-1.052,z+.49,.079,.301,stone,8,.041)
            cyl(X,-1.052,z+.671,.049,.137,stone,8,.084)
            cyl(X,-1.052,z+.539,.082,.054,stone,8)
        for X in (.078,w-.078):
            for Y in (-.209,-.46,-.725):
                cyl(X,Y,z+.527,.076,.48,stone,8)
            bar(X,-.538,z+.789,.191,1.158,.135,stone)
        bar(w*.5,-1.051,z+.794,w+.079,.234,.126,stone)
        bar(w*.5,-1.047,z+.875,w+.127,.281,.045,coping)

def arched_sash(x,W,z,h,bound,body,stone,r,sealed=False):
    cap=h-.5*W;rad=W/2
    if sealed:
        skin(x-rad,x+rad,z,cap,body,.059)
        for X in (x-rad,x+rad):bar(X,.021,(z+cap)/2,.074,.132,cap-z,stone)
        bar(x,-.016,z+(cap-z)*.454,W,.142,.064,stain)
    else:
        sash(x,W,z,cap,r,stone,'bare',2,1,r.choice((False,False,False,.94,.13,.51)),reveal=.286,frame0=whitewashed)
    fan(x,cap,rad,rad,bound,body,stone,body if sealed else pane[6],.064 if sealed else .286,r,stone if sealed else whitewashed)
    if not sealed:
        bar(x,.206,(cap+h)/2,.028,.048,h-cap,white)
    mould(x,-.083,cap,rad+.13,rad+.13,.047,.188,stone,19)
    for side in (-1.,1.):
        u=x+side*(rad+.107)
        bar(u,-.063,z+(cap-z)*.5,.16,.159,cap-z,stone)
        for zz,b,d in ((z+.038,.214,.203),(z+.111,.259,.231),(cap-.139,.208,.187),(cap-.028,.287,.25)):
            bar(u,-.121,zz,b,d,.086,stone)
        for j in (-1,0,1):beam((u+.059*j,-.139,cap-.127),(u+.064*j,-.231,cap-.059),.031,stone,7)
        beam((u,-.142,cap-.901),(u,-.174,cap-.901),.061,stone,9)
    sill(x,W,z,stone)
def trim_top(w,z,stone):
    for Z,d,h,c in ((z-.621,.131,.146,stone),(z-.441,.229,.119,stone),(z-.206,.447,.136,stone),
                   (z-.121,.556,.118,stain),(z-.011,.677,.134,lead)):
        fillet(w,Z,h,d,c)
    dentils(w,-.151,z-.34,stone,.673,.342,.187)
    for x in np.arange(.374,w-.117,.673):
        bar(x,-.084,z-.423,.19,.208,.223,stone)
        bar(x,-.194,z-.377,.279,.249,.107,stone)
def mansard(w,n,level,r):
    end=70.826;pitch=w/n
    for k in range(11):
        def pt(x,j):
            t=j/11
            return (x,-.592+.53*t,level+(end-level)*t)
        face([pt(0,k),pt(w,k),pt(w,k+1),pt(0,k+1)],r.choice(roofing))
        beam(pt(0,k),pt(w,k),.019,lead,6)
    bar(w*.5,-.034,end,w+.049,.191,.116,lead)
    for k in range(n):
        x=(k+.5)*pitch
        with frame(x,-.738,0):
            width=1.343;H=level+1.861
            low=level+.184
            for side in (-1,1):
                bar(.5*(width+.214)*side,.267,(low+H)/2,.224,.641,H-low,deco)
                bar(.5*(width+.173)*side,-.034,(low+H)/2,.161,.136,H-low,alabaster)
            sash(0,width,low,H,r,deco,'bare',2,1,r.choice((False,False,.422)),.218,white)
            bar(0,.123,low-.046,width+.371,.586,.101,deco)
            arch_fill(0,.211,H,width/2,.668,pane[4],18)
            mould(0,.208,H,width*.5,.664,.213,.613,alabaster,21)
            mould(0,-.131,H,width*.5+.13,.799,.094,.093,coping,21)
            mould(0,.139,H,width*.5-.067,.597,.083,.118,white,21)
            bar(0,.149,H+.319,.046,.063,.678,white)
            bar(0,-.083,H+.784,.252,.292,.332,lintel)
            bar(0,-.043,H+.963,.263,.344,.059,lead)
def grand(w,z,e,r,i):
    n={227778369:8,261007877:8,227778919:1}[i]
    start=0 if i==227778369 else 8 if i==261007877 else 16
    margin=.027 if n==8 else .593
    pitch=(w-2*margin)/n
    sign=55.179;belt=57.469
    low=57.901;hi=61.01
    upper=62.468;top=64.938
    cornice=66.097 if n==8 else e
    body=warm if i==261007877 else baths[1]
    for x in (0,w-margin):
        skin(x,x+margin,z,min(e,cornice),body)
    for k in range(n):
        a=margin+pitch*k;X=a+pitch*.5;b=a+pitch
        number=k+start
        W=pitch-.358
        # Repairs in the limestone retain the same reveal and different runoff.
        m0=wash if number in (3,4,5,6,14,15,16) else body
        trim=deco if m0==wash else lintel
        shopbase=here(a)-.082
        skin(a,a+.179,z,belt,m0);skin(b-.179,b,z,belt,m0)
        market(X,W,z,sign,number,r)
        fan(X,sign,W*.5,W*.5,belt,m0,trim,darkpanes[number%6],.266,r,smoke)
        for phi in np.arange(.121,pi,.32):
            R=W*.5-.147
            beam((X+R*cos(phi),.203,sign+R*sin(phi)),(X+R*cos(phi),.176,sign+R*sin(phi)),.024,paper,7)
        post(a,z,sign,pitch,baths[0],r)
        bar(a,-.066,(shopbase+52.316)/2,.419,.546,52.316-shopbase,freestone)
        suspension(a,pitch,sign,.016)
        tol=1.341 if n!=1 else 1.258
        skin(a,b,belt,low,m0)
        skin(a,X-tol*.5,low,upper-.524,m0);skin(X+tol*.5,b,low,upper-.524,m0)
        arched_sash(X,tol,low,hi,upper-.524,m0,trim,r,number in (3,4,7,15,16))
        bar(X,-.028,low-.19,1.771,.13,.386,trim)
        bar(X,-.038,low-.041,1.834,.217,.115,trim)
        if number in (5,11,12):
            for g in range(9):
                cyl(X+(g-4)*.143,.055,low+.544,.014,1.071,white,6)
            bar(X,.045,low+1.069,1.334,.038,.047,white)
        at=upper-.524
        skin(a,b,at,upper,m0)
        skin(a,b,top,cornice,m0)
        width=1.392
        skin(a,X-width*.5,upper,top,m0);skin(X+width*.5,b,upper,top,m0)
        sash(X,width,upper,top,r,trim,'bare',2,1,.116 if number%6==0 else False,.227,whitewashed)
        bar(X,.142,top-.439,width,.054,.069,white)
        for X0 in (X-width*.5-.099,X+width*.5+.099):bar(X0,-.024,(upper+top)*.5,.171,.091,top-upper+.332,trim)
        for H in (upper-.139,top+.102):bar(X,-.027,H,width+.337,.116,.13,trim)
        if k and pitch>2.16:
            bar(a,-.032,top+.095,pitch-1.844,.084,.096,trim)
        if number in (0,7,8,16):
            for d in np.arange(0,4,.34):
                h=sign+1.449+d
                bar(a,-.029,h,.361 if d%1.02<.52 else .247,.083,.332,trim)
    end=w-margin;post(end,z,sign,pitch,baths[0],r)
    beam((end,-.01,sign+1.493),(end,-2.68,sign-.093),.024,blueiron,8)
    beam((end,-.134,sign-.122),(end,-2.68,sign-.122),.049,blueiron,8)
    for Z,d,h,col in ((belt-.257,.124,.096,stain),(belt-.088,.291,.144,baths[3]),(belt+.047,.451,.142,rope),
                      (belt+.104,.484,.058,lead),(61.388,.095,.052,trim),(61.946,.141,.143,trim),(62.042,.229,.072,stain)):
        fillet(w,Z,h,d,col)
    dentils(w,-.122,belt-.176,rope,.246,.183,.133)
    dentils(w,-.097,61.892,trim,.14,.148,.087)
    if n!=1:
        if start==0:
            x=margin+pitch*4
            balcony(.071,3*pitch-.062,belt+.096,baths[0])
            for a in (-1,1):bar(x,-.317,54.643+float(a)*.143,pitch*2.077,.164,.044,copper)
            label('Sainsbury’s',x,-.453,54.64,.722,orange,max_width=pitch*1.763,font='Sans',outline=.018)
            with frame(margin+pitch*7,-.648,54.306,pi/2):
                box(0,0,0,.886,.111,.598,smoke)
                for t in (-1,1):skin(-.397,.397,-.264,.264,orange,t*.071)
        else:
            x=margin+pitch*2
            for a in (-1,1):
                bar(x,-.371,54.421+a*.172,pitch*2.923,.078,.063,neat)
                for m0 in (-1,0,1):box(x+m0*pitch,-.206,54.421+a*.172,.094,.431,.091,smoke)
            label('wilko',x,-.458,54.427,.811,chalk,max_width=2.27,font='Sans',outline=.011)
        trim_top(w,cornice,rope)
        mansard(w,n,cornice,r)
    else:
        trim_top(w,cornice,trim)
        for side in (-1,1):
            X=w*.5+side*(w*.5-.113)
            for t in range(33):
                H=(e-51.13)/33
                bar(X,-.122,51.13+(t+.5)*H,.251 if t%2 else .472,.267,H-.018,trim)
def secondary(w,z,e,r,i):
    tall=i in (261007868,261007874)
    n={261007868:3,261007874:3,257139073:3,261007870:4,257139074:4}[i]
    sign=55.621 if tall else 55.139
    top=sign-.917
    body=baths[1] if i==261007874 else baths[0] if tall else deco if i==257139073 else baths[2]
    if i==257139074:
        shopfront(w,z,54.53,dusk,r,[(2.69,'P2'),(3.23,'P3'),(2.128,'D'),(3.346,'P2')],ledge=.46,trans=.473,rise=.091)
        skin(0,w,54.53,54.961,alabaster)
        floors(w,54.961,e,n,2,r,body,deco,'stool',1,1,.374,.352)
        for x in (1.256,4.327,9.91):
            bar(x,-.022,52.632,1.852,.061,2.393,rust)
            menu(x,-.063,52.84,.974,.662,r,True)
        return
    P,col,letters,tint={
        261007874: ([(1.44,'D'),(2.596,'P2'),(2.227,'T'),(2.254,'P2')],enamel,'BLACK SHEEP COFFEE',white),
        261007868: ([(2.931,'P2'),(1.993,'T'),(3.037,'P2'),(1.59,'D')],smoke,'',paper),
        257139073: ([(3.45,'P2'),(2.635,'T')],steely,'GREGGS',chalk),
        261007870: ([(2.61,'P2'),(2.331,'T'),(2.88,'P2')],iron,'WINGSTOP',chalk)
    }[i]
    pos=shopfront(w,z,top,col,r,P,ledge=.561,trans=.346,rise=.071,recess0=.573,stone=body)
    skin(0,w,top,sign,col)
    if i==257139073:
        board(w*.5,w,top,sign,col)
        bar(w*.5,-.316,top+.464,3.845,.182,.785,hot)
        label(letters,w*.5+.332,-.412,top+.465,.547,tint,max_width=2.794,font='Sans')
        for l in (-1,1):
            for t in (-1,1):box(w*.5-1.434+l*.144,-.427,top+.461+t*.143,.204,.079,.199,orange)
    elif i==261007874:
        for x in np.arange(.046,w,.077):bar(x,-.099,top+.429,.069,.27,.934,r.choice((oak,smoke,bronze)))
        bar(.765,-.168,top+.467,1.484,.401,1.091,enamel)
        label('60',.765,-.388,top+.479,.43,white,max_width=.761,font='Roman')
        label(letters,w*.587,-.249,top+.477,.419,white,max_width=6.025,font='Sans')
        for x in (2.128,4.796,w-.741):flex(x,sign+.064,.731,iron)
    else:
        board(w*.5,w,top,sign,body if i==261007870 else col,letters,col if i==261007870 else tint,'Sans',.619)
    # First-floor arches and the upper square heads continue one range
    # beyond the ornate building at either end.
    u=sign+.781;H=u+2.955
    v=H+1.315;V=e-1.421
    pitch=w/n
    skin(0,w,sign,u,body)
    skin(0,w,H+.317,v,body)
    skin(0,w,V,e,body)
    for j in range(n):
        x=(j+.5)*pitch;W=min(pitch*.586,1.386)
        a=x-W*.5;b=x+W*.5
        for A,B in ((u,H+.317),(v,V)):
            skin(pitch*j,a,A,B,body);skin(b,pitch*(j+1),A,B,body)
        arched_sash(x,W,u,H,H+.317,body,lintel,r)
        sash(x,W,v,V,r,lintel,'stool',1,1)
        mould(x,-.071,V-.024,W*.5,.154,.103,.131,lintel,13)
        if tall:
            bar(x,-.151,e-.344,.719,.221,.612,body)
            bar(x,-.132,e-.099,.904,.333,.167,coping)
    freeze(w,sign+.082,body,coping)
    dentils(w,-.189,sign-.186,rope,.354,.318,.236)
    fillet(w,H-W*.5,.081,.119,lintel)
    fillet(w,v-.233,.167,.257,body)
    freeze(w,e-.074,body)
    for X in (.104,w-.109):bar(X,-.111,(sign+z)/2,.248,.286,sign-z,body)


def lower_pair(w,z,top,r,i):
    paint,text,letters,form,head={
        249628886:(steely,'runnersneed',white,'PWX',54.416),
        249628887:(news,'ST NEWS',gold,'PD',54.521),
        249628892:(coffee,'BE AT ONE',chalk,'WTWD',53.584),
        249628896:(tea,"Jo’s  TEA",iron,'DWDP',54.46),
        249628906:(printer,'Ryman',paper,'PDW',54.493),
        249628899:(lilac,'Penny Brohn',paper,'PD',54.265),
        249628883:(coffee,'168 MART',honeycomb,'PDW',54.263),
        252983545:(freestone,'KILROY',inkblue,'WDXPDT',54.307)
    }[i]
    recipe={'P':(2.943,'P2'),'W':(1.619,'P1'),'X':(1.311,'X'),'D':(1.189,'D'),'T':(1.798,'T')}
    trim=tea if i==249628896 else rust if i==249628906 else smoke if i==249628887 else paint
    pos=shopfront(w,z,head,trim,r,[recipe[k]for k in form],ledge=.496 if i!=249628892 else .808,trans=.502,
        rise=.062,recess0=.451 if i!=249628887 else .906,stone=trim,handles=True)
    h=head+(.811 if i!=249628892 else .767)
    skin(0,w,head,h,paint)
    board(w*.5,w,head,h,paint,text,letters,'Roman' if i in (249628906,249628899) else 'Sans',.559 if i!=249628887 else .605)
    if i==249628892:
        bar(w*.5,-.119,(top+h)/2,w,.294,top-h,steely)
        bar(w*.5,-.269,(top+h)/2,w-.447,.051,top-h-.267,shelf[4])
        bar(w*.5,-.296,(top+h)/2,.646,.126,top-h-.176,zinc)
        for j in (0,2):
            X,W,H=pos[j]
            for q in range(5):bar(X,-.173,H-.623+q*.1,W-.116,.066,.043,steely)
            bar(X,.094,H+.447,W-.028,.103,.084,coffee)
        for X in (.234,w-1.302):
            box(X,-.186,head-.441,.123,.198,.264,bone)
            cyl(X,-.289,head-.433,.082,.191,paper,10)
    else:skin(0,w,h,top,body0)
    if i in (249628887,249628906,249628883):
        X,W,H=pos[0]
        for l in range(3 if i==249628887 else 2):
            for j in range(8):
                Z=H+.317+l*.348
                bar(X+(j-3.5)*W*.118,.054,Z,.103*W,.041,.294,r.choice(pallet))
                bar(X+(j-3.5)*W*.118,.031,Z+.041,.069*W,.017,.039,paper)
        for x in np.arange(.266,w-.4,1.202):flex(x,h+.081,.517,iron)
    if i in (249628896,249628906,249628886):
        drape(.292,w-.108,top-.07,top-.083,-.207,r,.23,2)
        X=.569 if i==249628896 else w-.413
        if i==249628896:disc(X,h-.406,.326,tea,smoke,'TEA')
        else:
            with frame(X,-.572,h-.352,pi/2):
                box(0,0,0,1.011,.124,.471,paint)
                label(text,0,-.076,0,.178,letters,max_width=.876,font='Sans')
                label(text,0,.076,0,.178,letters,yaw=pi,max_width=.876,font='Sans')
    if i==249628899:menu(w*.297,.076,52.481,.761,.951,r,True)
body0=m('Arcade / rubbed limestone','B7A181','stone.bath')
def paired(w,z,e,r,i):
    # Each plot has a single richly dressed paired window on each of
    # two floors. Only the upper pair has the triangular pediment.
    n=2 if i==252983545 else 1
    pitch=w/n
    bottom=55.418
    lower_pair(w,z,bottom,r,i)
    stone=r.choice((freestone,rope,stain))
    body=r.choice((baths[1],baths[2],baths[0],body0))
    for j in range(n):
        with frame(j*pitch,0,0):
            x=pitch*.5
            for k,(low,high,u,v) in enumerate(((bottom,59.771,55.862,58.644),(59.771,e,60.609,62.733))):
                pair=1.102
                width=.891
                skin(0,pitch,low,u,body);skin(0,pitch,v,high,body)
                end=0
                for side in (-1,1):
                    X=x+.5*side*pair
                    skin(end,X-.5*width,u,v,body)
                    sash(X,width,u,v,r,stone,'bare',1,2,r.choice((False,False,.109,.94)),.237,white)
                    end=X+.5*width
                skin(end,pitch,u,v,body)
                for x0 in (x-pair,x,x+pair):
                    bar(x0,-.089,(u+v)/2,.202,.209,v-u+.418,stone)
                    bar(x0,-.169,(u+v)/2,.124,.109,v-u+.218,stone)
                    bar(x0,-.161,v+.317,.189,.25,.444,stone)
                    bar(x0,-.197,v+.444,.224,.27,.143,stone)
                    beam((x0,-.22,v+.129),(x0,-.32,v+.129),.074,burn,10)
                for H,dx,dep,hh,mat0 in ((u-.216,2.589,.285,.347,stone),(u-.076,2.792,.43,.116,body),
                                            (v+.131,2.469,.277,.224,stone),(v+.367,2.463,.208,.238,stone),
                                            (v+.543,2.733,.421,.138,stone),(v+.641,2.851,.516,.073,coping)):
                    bar(x,-dep*.393,H,dx,dep,hh,mat0)
                if k:
                    pediment(x,-.248,v+.635,2.746,.47,stone)
                    face([(x-1.014,-.279,v+.728),(x+1.014,-.279,v+.728),(x,-.279,v+1.067)],burn)
                    for X in (x-1.242,x+1.242):bar(X,-.174,u-.516,.139,.219,.419,stone)
                else:
                    for X in (x-.574,x+.574):bar(X,-.173,59.883,.851,.105,.667,body)
            for h in (59.633,60.198):bar(x,-.029,h,pitch,.131,.062,body)
            # Under the cornice alternate hung stone swags and small blind lights.
            count=6;span=pitch/count
            for t in range(count):
                X=t*span
                bar(X,-.081,e-.602,.167,.317,.891,stone)
                bar(X,-.153,e-1.011,.219,.316,.104,stone)
                for d in (-.043,.043):bar(X+d,-.25,e-.594,.031,.04,.543,body)
                if t in (0,4) and i%3:
                    bar(X+span*.5,-.032,e-.653,.731,.081,.491,pane[4])
                    bar(X+span*.5,-.061,e-.932,.817,.165,.067,body)
                else:
                    for l in (0,1):
                        strand([(X+u*span,-.156,e-.447-l*.087-.301*sin(u*pi))for u in np.linspace(.042,.958,10)],.044,stone)
            for H,h,d,M in ((e-1.101,.081,.227,stone),(e-.334,.174,.357,stone),(e-.191,.134,.506,body),(e-.063,.127,.688,coping)):
                fillet(pitch,H,h,d,M)
            drape(.174,pitch-.114,bottom+.081,bottom+.188,-.191,r,.124)
            if i in (249628892,249628906,249628899):
                strand([(pitch-.171,-.072,bottom+.193),(pitch-1.064,-.093,60.116),(pitch-1.05,-.099,63.852),(pitch-.22,-.197,e-.344)],.013)
    freeze(w,bottom,stain,stain)
def strips(w,z,e,r,i,name):
    h=54.23;t=55.178
    col=coffee if i==252983546 else wine if i==218391386 else dusk
    pattern=[(1.25,'D')]if w<3 else[(3.71,'P3'),(2.48,'T'),(3.26,'P3')]
    shopfront(w,z,h,col,r,pattern,ledge=.449,rise=.152,trans=.276,recess0=.512)
    skin(0,w,h,t,col)
    board(w*.5,w,h,t,col,name,white,'Sans',.397 if w<3 else .631)
    n=1 if w<3 else 2 if w<8 else 3
    pitch=(w-.246)/n
    for l in range(3):
        H=(e-t)/3;low=t+l*H
        A=low+.441;B=low+H-.657
        skin(0,w,low,A,sand);skin(0,w,B,low+H,sand)
        prev=0
        for k in range(n):
            x=.123+(k+.5)*pitch
            a=x-.457*pitch;b=x+.457*pitch
            skin(prev,a,A,B,sand)
            frame_fill(a,b,A,B,.153,lead,r,3 if w>=3 else 2,.564,mun=3)
            if r.random()<.547:
                X=(a+b)*.5
                face([(X-.142*pitch,-.337,A+.19),(X+.142*pitch,-.337,A+.19),
                      (X+.142*pitch,.043,B-.577),(X-.142*pitch,.043,B-.577)],silvergreen)
                bar(X,-.346,A+.167,.298*pitch,.058,.063,zincdark)
            prev=b
        skin(prev,w,A,B,sand)
        fillet(w,A-.031,.117,.16,body0)
    for k in range(n+1):
        X=.123+k*pitch
        bar(X,-.046,(t+e)/2,.248,.186,e-t,stain)
    freeze(w,e-.069,body0)
def street(p,q,j,k,w,z,g):
    i=p['i']
    if tuple(p['front'])!=(j,k):return False
    r=Random(i*19)
    e=q['profile'][1]
    if i in BIG:grand(w,z,e,r,i)
    elif i in NEXT:secondary(w,z,e,r,i)
    elif i in PAIR:paired(w,z,e,r,i)
    elif i in STRIP:strips(w,z,e,r,i,p['shop'])
    else:return False
    return True
