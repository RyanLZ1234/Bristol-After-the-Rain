"""Triangle South / Triangle West. Storefronts occupy particular wall runs.
Dates and uncertainty in field_notes_t41. Text and bas-relief geometry are
editable approximations. Upper sash layouts do not depend on retail tenancy.
"""
from triangle_joinery import *
pitta=m('Pitta / slate blue','405673','paint')
az=m('Pitta / harbour','7A9FB6','paint')
rust=m('Triangle / crimson trim','8E312A','paint')
teal=m('Triangle / letting agent','149BAE','paint')
enamel=m('Triangle / jade panel','22463A','paint')
kitchen=m('Triangle / plum','65354C','paint')
aubergine=m('Triangle / red violet','7D305A','paint')
honey=m('Triangle / pale amber fascia','D1A65A','paint')
byron=m('Triangle / whitewash','DBD8CF','render')
ochre=m('Berkeley / mural ochre','C18230','render')
buff=m('Berkeley / retouched ochre','BE7928','render')
berry=m('Berkeley / warm brick','95503E','brick.school')
sand=m('Berkeley / flat arch','D3C39F','stone.bath')
CORNERS={249628901,275376188,275376191,480529083}
SOUTH={270761115,249628874,270761151,275376178,249628895,249628904,
       267907158,267907153,267907151,267907155,186167370,270761140,249628873,
       249628889,249628891,249628909,249628911,270761131}
WEST={249628902,249628903,252983543,249628880,249628912,317264638,511355834}
def take(w,z,e,r,i,k):
    takeaway=i==275376191
    if k!=0:
        skin(0,w,z,e,coffee if i==275376188 and k in (4,5) else baths[2])
        if k==4 and not takeaway:
            # Grade rises along the short return to Queen's Row.
            for j in range(4):
                X=w-(j+.5)*1.43-.238
                low=here(X-.646,-.302)+.657
                high=e-1.169
                if high<low+.417:continue
                bar(X,-.073,(low+high)/2,1.377,.169,high-low,rust)
                bar(X,-.166,(low+high)/2,1.257,.026,high-low-.137,r.choice(darkpanes))
                bar(X,-.182,low,1.423,.209,.061,oak)
            label('eatchu',w*.72,-.106,e-.625,.529,chalk,font='Sans')
            drape(.481,w-.301,e-.362,e-.301,-.267,r,.071,2)
        return
    if takeaway:
        threshold=here(w*.664)
        hood=threshold+2.461
        # 1 stone service door, 4 windows, narrow light, 2 windows, main
        # entrance, shop window to the right and a return panel.
        bays=[(1.52,'D'),(5.14,'P4'),(.44,'P1'),(2.57,'P2'),(1.51,'D'),(3.283,'P2'),(1.03,'P1')]
        plinth=threshold+.472
        positions=shopfront(w,z,hood,coffee,r,bays,plinth=plinth,trans=.324,rise=.035,recess0=.542)
        for j,(x,W,H) in enumerate(positions):
            if j in (0,4):continue
            if j==2:
                menu(x,.061,53.263,W,.946,r,True)
                continue
            n=int(bays[j][1][-1])
            step=W/n
            for t in range(n):
                xx=x+(t+.5)*step-W*.5;h=.768 if j<4 else .467
                skin(xx-step*.5+.039,xx+step*.5-.039,H+.067,H+h,paper if j<=3 else az,.136)
                bar(xx,.121,H+.074,step-.076,.047,.056,pitta)
                # Geometric motif below the ledge, alternating buff and
                # cool strokes. Never project across the actual doorway.
                if j<4:
                    y=H+.097
                    bar(xx,.117,y+.059,step*.683,.056,.048,mercury)
                    for l in range(6):
                        X=xx+(l-2.5)*step*.092
                        bar(X,.114,y+.162,step*.051,.043,.196,bone)
                    bar(xx,.109,y+.27,step*.703,.061,.049,mercury)
                    face([(xx-step*.354,.085,y+.296),(xx+step*.354,.085,y+.296),(xx,.085,y+.401)],bone)
                else:
                    for l in range(4):
                        bar(xx,.098,H+.201+l*.042,step-.093,.061,.019,pitta if l%2 else white)
                bar(xx,-.073,H-.225,step-.053,.151,.317,white if j<4 else pitta)
        for x in (.099,1.479):
            box(x,-.138,(z+e)/2,.163,.323,e-z,deco)
        bar(.804,-.113,hood+.371,1.517,.236,.819,deco)
        bar(.829,-.17,e-.193,1.699,.265,.787,alabaster)
        skin(0,w,hood,e,coffee)
        board((w+1.442)/2,w-1.476,hood,e+.544,coffee,depth=.27)
        for X in np.arange(1.588,w-.067,.067):
            box(X,-.261,(hood+e+.544)*.5,.021,.057,e+.477-hood,carbon)
        label('TAKA TAKA',w*.328,-.306,hood+.851,1.352,chalk,max_width=6.644,font='Sans',outline=.012)
        label('PITTA HOUSE',w*.727,-.306,hood+.846,.687,chalk,max_width=5.177,font='Sans')
        for x in (1.713,w*.42,w*.712,w-.221):
            box(x,-.279,hood+.129,.119,.044,.031,silver)
        box(w-.124,-.253,hood+.072,.206,.222,.211,iron)
        pipe(w-.046,here(w)-.173,e+.343,.037,coffee)
    else:
        hood=54.711
        pos=shopfront(w,z,hood,rust,r,[(1.02,'D'),(2.884,'P3'),(1.32,'D'),(2.391,'P2')],plinth=52.773,trans=.343,recess0=.39)
        skin(0,w,hood,e,coffee)
        board(w/2,w,hood,e+.307,coffee,'eatchu',chalk,'Sans',.959)
        for k in (1,3):
            x,W,H=pos[k]
            box(x,-.238,H+.057,W,.493,.117,oak)
            bar(x,-.466,H+.026,W,.085,.069,coffee)
            for X in (x-W*.237,x+W*.237):
                Y=-.619;Z=here(X,Y)+.69
                cyl(X,Y,Z,.167,.074,oak,13)
                for sign in (-1,1):
                    for ds in (-1,1):
                        x0=X+sign*.159;y0=Y+ds*.121
                        beam((x0,y0,here(x0,y0)),(X+.098*sign,Y+.092*ds,Z-.036),.022,iron,6)
                for s in (-1,1):
                    beam((X+s*.149,Y-.124,Z-.44),(X+s*.149,Y+.124,Z-.44),.016,iron,6)
        for x in (1.492,5.634):flex(x,e+.272,.651,carbon)

def crescent(w,z,e,r,k):
    top=55.074
    if k!=2:
        skin(0,w,z,e,berry)
        if k==1:
            skin(0,w,z,top,ochre,-.011)
            bar(w*.5,-.048,51.578,w,.121,1.853,drab)
            for x in (w-.154,w*.62):pipe(x,here(x)-.221,e-.16,material=iron)
        return
    low=52.502
    skin(0,w,z,low,drab)
    # Rendered lower return. Small basement window, filled former light,
    # fragmentary brush strokes and ducts separate it from the brickwork.
    skin(0,w,low,top,ochre)
    bar(w*.5,-.043,low,w+.016,.142,.104,drab)
    for x in (.732,5.836,9.91):
        h=here(x)
        bar(x,-.047,h+.549,.475,.122,.277,iron)
        for j in range(7):bar(x,-.133,h+.446+j*.034,.469,.049,.014,strap)
    for j,x in enumerate((2.837,8.914)):
        width=1.434;u=53.286;v=54.372
        with frame(x,-.226,0):
            if not j:bar(0,.11,(u+v)/2,width,.116,v-u,buff)
            else:sash(0,width,u,v,r,sand,'bare',3,1,reveal=.169)
            for X in (-.753,.753):box(X,.088,(u+v)/2,.079,.337,v-u+.12,ochre)
            bar(0,.043,u-.049,width+.219,.428,.083,tread)
            bar(0,.101,v+.068,width+.124,.272,.133,buff)
    for left,right in ((.334,2.121),(4.062,7.881),(9.882,12.283)):
        u=left
        while u<right:
            W=min(r.uniform(.132,.611),right-u)
            h=r.uniform(.086,.311)
            skin(u,u+W-.006,low+.04,low+.04+h,buff if r.random()<.41 else honey,-.017)
            if r.random()<.646:
                face([(u,-.017,low+.04+h),(u+W,-.017,low+.04+h),(u+W*.426,-.017,low+h+.17)],honey)
            u+=W
    for y0 in (54.751,54.789,54.839):
        strand([(.23,-.082,y0),(4.162,-.081,y0),(4.29,-.081,y0-.122),(w-.081,-.117,y0-.122)])
    for X in (4.19,8.15,11.799):
        box(X,-.124,54.617,.209,.167,.292,strap)
    pipe(.209,here(.21)-.151,e-.214,.044,iron)
    pipe(w-.153,here(w)-.165,e-.199,.052,strap)
    floors(w,top,e,4,4,r,berry,sand,'brick',3,2,.492,.689,[.93,False,.21,.342,False])
    bar(w*.5,-.057,top+.068,w,.154,.129,sand)
    quoin(.034,top,e-.109,.599,sand)
    with frame(w,0,0):
        for j in range(39):
            H=(e-.11-top)/39;W=.589 if j%2 else .408
            bar(-W*.5,-.042,top+H*(j+.5),W,.155,H-.01,sand)
    for X in (1.892,7.417,10.716):
        box(X,-.14,top+.272,.104,.132,.182,iron)
    drape(.232,w*.754,top+.336,top+.157,-.121,r,.16,2)

def coconut(w,z,e,r):
    hood=54.01;sign=54.661
    stone=renders[4]
    pos=shopfront(w,z,hood,enamel,r,[(1.184,'D'),(3.75,'P3'),(1.529,'P1'),(1.72,'T'),(3.381,'P3'),(1.26,'D')],
        plinth=51.713,trans=.522,rise=.281,recess0=.432,stone=drab,handles=True)
    skin(0,w,hood,sign,enamel)
    board(w/2,w,hood,sign,enamel,'THE  COCONUT  TREE',paper,'Sans',.662)
    for j in (1,4):
        x,W,H=pos[j]
        for X in [x-W*.502,x+W*.502]:
            pier(X,-.126,here(X)-.147,hood-here(X)+.143,.179,enamel,enamel)
        for l in range(3):
            X=x+W*(l-1)/3
            bar(X,-.026,H-.271,W/3-.177,.134,.334,enamel)
            bar(X,-.101,H-.268,W/3-.247,.051,.258,shop[0])
    x,W,H=pos[2]
    arch_fill(x,-.016,hood-.646,W*.5,.604,enamel,24)
    arch_fill(x,-.035,hood-.646,W*.425,.518,pane[2],24)
    mould(x,-.089,hood-.646,W*.419,.513,.08,.197,enamel,24)
    for t in (.236,.477,.731):
        a=pi*t;beam((x,-.074,hood-.642),(x+.43*W*cos(a),-.074,hood-.65+.527*sin(a)),.014,enamel,5)
    for X in (.836,4.623,8.663,w-1.17):flex(X,sign+.041,.676,iron)
    for j in range(6):
        a=w-.244-.316*j
        for sign0 in (-1.,1.):
            beam((a,-.214,50.336),(a+sign0*.348,-.214,51.561),.019,iron,6)
    box(w-1.066,-.207,51.545,2.041,.072,.054,iron)
    centres=[1.512,4.036,8.994,11.536]
    a=sign+.569;b=e-.644
    skin(0,w,sign,a,byron);skin(0,w,b,e,byron)
    last=0
    for j,x in enumerate(centres):
        skin(last,x-.741,a,b,byron)
        sash(x,1.482,a,b,r,dry,'stool',1,1,.713 if j==0 else False)
        last=x+.741
    skin(last,w,a,b,byron)
    for zz in np.arange(sign+.067,e-.062,.315):
        seq=[(0,w)] if zz<a-.012 or zz>b+.028 else [(0,.749),(2.28,3.282),(4.797,8.232),(9.75,10.766),(12.297,w)]
        for u,v in seq:bar((u+v)*.5,-.006,zz,v-u,.027,.014,fiber)
    bar(w*.5,-.116,e-.044,w+.093,.347,.171,dry)
    dentils(w,-.089,e-.172,dry,.281,.179,.137)
    drape(.167,6.488,sign+.307,sign+.41,-.138,r,.112,2)
    pipe(.114,here(.114)-.113,e-.145,.041,white)


inkblue=m('Byron / ultramarine','23538F','paint')
dusty=m('Byron / mauve','AD9D9E','paint')
victorian=m('Byron / gentle sage','BCB9AD','render')
dusk=m('Byron / quoin','787B7C','trim')
whitewashed=m('Byron / washed','EFEAE4','paint')
warm=m('Byron / wood','A76738','paint')
chocolate=m('Byron / chocolate','523230','paint')
banana=m('South / yellow sign','E8B91D','paint')
real=m('West / indigo','202B48','paint')
pewter=m('West / cool grey paint','81888F','paint')
ice=m('West / cold chalk','CFD3D4','render')
flax=m('West / restored sand','D3BC8D','render')
tie=m('West / brass letters','D1B258','metal')
timbers=colours('West / cladding','886242 8D6033 A2764E 846044 7F573A 58402F','paint')

def freeze(w,h,tint,head=None):
    bar(w*.5,-.081,h-.068,w,.244,.081,tint)
    bar(w*.5,-.144,h+.016,w+.022,.344,.097,tint)
    bar(w*.5,-.217,h+.076,w+.052,.352,.042,head or lead)
def return_pipe(x,e,paint=iron):
    pipe(x,here(x)-.137,e-.099,.043,paint)
    for s in (.219,.388):
        a=here(x)+s
        cyl(x,-.116,a,.061,.049,paint,9)
def rim(w,low,e,m0,margin=.161):
    for X in (.121,w-.121):
        bar(X,-.079,(low+e)/2,margin,.2,e-low,m0)
        bar(X,-.124,e-.274,margin+.093,.272,.179,m0)
        bar(X,-.161,e-.049,margin+.176,.297,.071,lead)
def tee(x,z,p=.26):
    for h in (z+.38,z-.38):
        box(x,-.281,h,.096,.532,.047,iron)
        cyl(x,-.567,h,.121,.129,silver,12)
    cyl(x,-.567,z,.087,.722,paper,16)
    for a0,c in ((0,rust),(pi,inkblue)):
        pts=[(x+.088*cos(a0+.18*i),-.567+.088*sin(a0+.18*i),z-.335+i*.0075)for i in range(90)]
        strand(pts,.021,c)
def corner(w,z,e,r,k):
    h=50.623;top=51.231
    if k==2:
        pattern=[(1.2,'T')]
    elif k==1:
        pattern=[(2.89,'P2'),(1.63,'D'),(3.09,'P2')]
    elif k==3:pattern=[(1.6,'P2')]
    else:pattern=[(1.391,'D'),(3.96,'P3')]
    pos=shopfront(w,z,h,white,r,pattern,ledge=.382,trans=.157,recess0=.332)
    for (x,W,H),(b,t) in zip(pos,pattern):
        if t[0]!='P':continue
        n=int(t[-1])
        for j in range(n):
            X=x+W*((j+.5)/n-.5)
            skin(X-W*.455/n,X+W*.455/n,H+.069,H+.634,teal,.102)
            for j0 in (-1,1):
                menu(X+j0*W*.193/n,.085,H+1.116,.293,.375,r,True)
                beam((X+W*.193/n*j0,.071,H+.62),(X+W*.193/n*j0,.071,h-.051),.007,zinc,4)
    skin(0,w,h,top,teal)
    board(w*.5,w,h,top,teal,'Digs'if k!=3 else 'STUDENT LETTINGS',chalk,'Sans',.683 if k!=3 else .245)
    for x in (.154,w-.154):
        box(x,-.192,(top+z)*.5,.157,.409,top-z,white)
    n={1:3,2:1,3:1,4:2}[k]
    floors(w,top,e,n,2,r,renders[8],byron,'stool',2,2,.529,.206)
    freeze(w,top,dry)
    if k==4:return_pipe(.143,e)
    if k in (1,4):
        for x in (.594,w-.528):flex(x,top+.019,.603,iron)
        drape(.247,w-.211,top+.162,top+.244,-.179,r,.168)
def three_part(x,s,w,z,Z,r,paint=white,stone=byron):
    # A single large sash with narrow hinged side lights in the same reveal.
    sash(x,w,z,Z,r,stone,'bare',1,1,s,reveal=.232,frame0=paint)
    for X in (x-w*.277,x+w*.277):
        bar(X,.107,(z+Z)/2,.098,.153,Z-z,paint)
        bar(X,.027,(z+Z)/2,.057,.034,Z-z,paint)
    for X in (x-w*.5-.069,x+w*.5+.069):
        bar(X,-.027,(z+Z)/2,.138,.112,Z-z+.122,stone)
    sill(x,w,z,stone)
    bar(x,-.034,Z+.098,w+.298,.166,.179,stone)
    bar(x,-.073,Z+.186,w+.389,.211,.057,stone)
def west_upper(w,u,e,r,body,stone=byron,n=1,style='triple',metal=white):
    pitch=w/n
    levels=1 if e-u<4.631 else 2
    step=(e-u-.377)/levels
    for f in range(levels):
        b=u+step*f
        a=b+.159*step
        B=b+step*.827
        skin(0,w,b,a,body)
        skin(0,w,B,b+step,body)
        now=0
        for j in range(n):
            x=(j+.5)*pitch
            W=min(3.046,pitch*.566)
            if style=='narrow':W=1.169
            skin(now,x-W*.5,a,B,body)
            if style=='narrow':
                sash(x,W,a,B,r,stone,'dressed')
                for d in (-1,1):
                    beam((x+d*.968,-.019,a+.762),(x+d*.968,-.074,a+.762),.103,white,16)
            else:three_part(x,r.choice([False,False,.223,.455,.89]),W,a,B,r,metal,stone)
            now=x+W*.5
        skin(now,w,a,B,body)
    skin(0,w,e-.377,e,body)
    freeze(w,e-.07,stone,coping)
    for j in range(n):
        x=(j+.5)*pitch
        for X in (x-pitch*.447,x+pitch*.447):
            bar(X,-.072,e-.301,.221,.221,.293,stone)
            bar(X,-.121,e-.491,.136,.18,.148,stone)
            bar(X,-.131,e-.423,.238,.251,.096,stone)
        if j:return_pipe(x-pitch*.498,e,stone)
def bow(w,u,e,r):
    # Three independent glazed drum windows. Continuous circular stool
    # and head, tapered wall returns and real radial glazing bars.
    v=u+(e-u)*.51
    low=u+.427;high=v-.391
    skin(0,w,u,low,ice)
    skin(0,w,high,v,ice)
    pitch=(w-.344)/3
    for j in range(3):
        x=.172+(j+.5)*pitch
        radius=.418*pitch
        theta=1.347
        def curve(k,z,dr=0):
            a=theta*(k/7-1)
            return x+(radius+dr)*sin(a),.12-(radius+dr)*cos(a),z
        skin(x-radius-.106,x+radius+.106,low,high,dark,.127)
        for i in range(14):
            p=curve(i,low);q=curve(i+1,low)
            face([p,q,curve(i+1,high),curve(i,high)],r.choice(pane[:6]) if i%4==0 else pane[2])
            for A,B,dr,col in ((low-.161,low-.031,.09,dusk),(low-.04,low+.021,.098,ice),
                               (high-.03,high+.096,.084,pewter),(high+.086,high+.142,.123,dusk)):
                a,b=curve(i,A,dr),curve(i+1,A,dr)
                c,d=curve(i+1,B,dr),curve(i,B,dr)
                close=(x,.119,A);far=(x,.119,B)
                face([a,b,c,d],col)
                face([a,close,b],col);face([d,c,far],col)
            for l in range(1,6):
                Z=low+(high-low)*l/6
                beam(curve(i,Z,.005),curve(i+1,Z,.005),.018 if l==3 else .012,iron,5)
        for i in range(0,15,2):beam(curve(i,low,.007),curve(i,high,.007),.019,iron,6)
    for j in range(4):
        x=.172+j*pitch
        skin(max(0,x-.174),min(w,x+.174),low,high,ice)
        pier(x,-.113,u+.112,v-u-.216,.209,pewter,ice)
    bar(w*.5,-.289,v-.196,w+.04,.98,.221,dusk)
    bar(w*.5,-.357,v-.064,w+.069,1.016,.096,pewter)
    bar(w*.5,-.413,v,w+.022,1.023,.044,lead)
    west_upper(w,v,e,r,ice,byron)
def gilt(w,z,head,top,r):
    for X in (.202,w-.202):
        pier(X,-.128,z,top-z,.291,pewter,ice)
        for off in (-.066,0,.066):bar(X+off,-.287,head-1.165,.026,.041,1.868,ice)
        box(X,-.201,head-.146,.412,.35,.284,pewter)
    for X in (.771,w*.5,w-.771):flex(X,top+.042,.703,brass)
    dentils(w,-.221,top+.098,ice,.196,.197,.114)
    freeze(w,top+.24,ice)
def daisy(w,z,e,r):
    for j in range(3):
        pitch=w/3
        with frame(j*pitch,0,0):
            h=[52.548,52.365,52.149][j];sign=h+.652
            P=[[(1.195,'D'),(3.938,'P3')],[(1.63,'P1'),(1.38,'D'),(1.89,'P2')],[(3.51,'P3'),(1.46,'D')]][j]
            pos=shopfront(pitch,z,h,real,r,P,ledge=.604,trans=.438,rise=.164,recess0=.572,stone=real,handles=True)
            skin(0,pitch,h,sign,real)
            board(pitch*.5,pitch,h,sign,real,"Daisy's",honey,'Roman',.689)
            for X in (.177,pitch-.177):
                A=here(X)
                pier(X,-.169,z,sign-z,.193,real,real)
                for dx in (.041,-.041):bar(X+dx,-.287,(A+h)*.5,.014,.017,h-A-.13,tie)
                for dz in (h-.125,h+.016,sign-.119,sign+.009):bar(X,-.18,dz,.275,.283,.042,tie)
            for dz in (h+.019,sign-.05):bar(.5*pitch,-.306,dz,pitch-.45,.025,.023,tie)
            for l in range(34):
                a=.246+(pitch-.492)*l/34;b=.246+(pitch-.492)*(l+1)/34
                face([(a,-.503,h-.089),(b,-.503,h-.089),(b,-.123,h-.014),(a,-.123,h-.014)],real if l%2 else paper)
                skin(a,b,h-.184,h-.089,real if l%2 else paper,-.502)
            for X in (1.052,pitch-1.06):
                flex(X,sign+.036,.73,iron)
                for a in np.arange(0,6,.7854):
                    beam((X+.093*cos(a),-.307,h+.332+.093*sin(a)),(X+.093*cos(a),-.322,h+.332+.093*sin(a)),.037,honey,7)
                beam((X,-.303,h+.332),(X,-.33,h+.332),.056,golden,10)
            if j==0:disc(.41,h-.203,.326,paper,real,"Daisy's")
            for (X,W,H),(width,F) in zip(pos,P):
                if F=='D':continue
                for k in range(14):
                    bar(X,.061,h-.569-k*.018,W-.121,.024,.012,bone)
                for X0 in np.arange(X-W*.5+.048,X+W*.5-.023,.113):
                    bar(X0,-.137,H-.317,.101,.031,.11,real if r.random()<.64 else pitta)
            bar(pitch*.5,-.131,sign+.082,pitch,.424,.156,real)
            for t in range(71):
                X=r.uniform(.169,pitch-.172)
                v=-r.uniform(.136,.355);Z=sign+.125+r.uniform(0,.102)
                beam((X,v,Z-.106),(X+r.uniform(-.136,.136),v-.122,Z+r.uniform(0,.144)),r.uniform(.04,.095),greens,5)
    west_upper(w,53.231,e,r,byron,dry,n=3)
    skin(0,w,52.787,53.231,byron,.016)
def west(w,z,e,r,i):
    if i==317264638:
        daisy(w,z,e,r)
        return
    h,sign,paint,name,ink,parts={
      249628902:(51.073,51.674,inkblue,'STYLE OF MAN',whitewashed,[(1.21,'D'),(2.143,'P2'),(1.01,'P1'),(1.016,'D')]),
      249628903:(51.411,52.021,pewter,'CLIFTON  SUITS',tie,[(2.077,'P2'),(1.324,'D'),(2.077,'P2')]),
      252983543:(51.411,52.021,pewter,'CLIFTON  SUITS',tie,[(1.23,'D'),(2.45,'P2'),(2.45,'P2')]),
      249628880:(51.411,52.021,dusk,'',white,[(2.23,'P2'),(1.12,'D')]),
      249628912:(51.954,52.574,coffee,'BARE GRILLS',chalk,[(1.56,'W'),(1.496,'D'),(2.21,'W2')]),
      511355834:(50.623,51.231,white,'Digs',chalk,[(2.91,'P2')])
    }[i]
    pos=shopfront(w,z,h,paint,r,parts,ledge=.537 if i!=249628912 else .85,trans=.315,recess0=.407,stone=paint,handles=True)
    skin(0,w,h,sign,paint)
    board(w/2,w,h,sign,teal if i==511355834 else paint,name,ink,'Roman' if ink==tie else 'Sans',.44 if ink==tie else .558)
    if i==249628903:
        bow(w,sign,e,r)
        gilt(w,z,h,sign,r)
    elif i==511355834:
        skin(0,w,sign,e,byron);freeze(w,sign,byron)
    elif i==249628880:
        west_upper(w,sign,e,r,ice,byron,style='narrow')
        x,W,H=pos[0];a=here(x)
        skin(x-W/2,x+W/2,a-.111,h,iron,-.027)
        for l in range(13):bar(x+(l-6)*W/13,-.048,(a+h)/2,.047,.106,h-a,lead)
        for l in (a+.207,a+1.038,h-.421):bar(x,-.077,l,W,.083,.072,lead)
        freeze(w,sign+.231,ice)
    elif i==252983543:
        west_upper(w,sign,e,r,ice,byron)
        gilt(w,z,h,sign,r)
    elif i==249628902:
        tee(w-.403,h-.144)
        west_upper(w,sign,e,r,flax,dry)
        drape(.199,w-.069,sign+.229,sign+.127,-.162,r,.128,2)
    elif i==249628912:
        west_upper(w,sign,e,r,dusk,pewter,metal=coffee)
        for x in (.359,w-.359):
            a=here(x)
            for j in range(17):
                H=(h-a+.111)/17
                bar(x,-.127,a-.102+(j+.5)*H,.609,.277,H-.012,r.choice(timbers))
            flex(x,sign+.017,.641,iron)
        rim(w,sign,e,pewter,.242)
    return_pipe(w-.061,e,pewter if i in (249628903,252983543) else iron)


def south(w,z,e,r,i,c,name):
    base=here(.5*w)
    gutter=base+2.709;sign=gutter+.616
    if i==249628874:
        gutter=51.486;sign=gutter+.428
        pos=shopfront(w,z,gutter,coffee,r,[(1.236,'D'),(1.551,'V'),(2.198,'P2'),(2.64,'P2'),(1.326,'P'),(1.41,'D')],
            ledge=.489,trans=.422,recess0=.551,handles=True,stone=iron)
        skin(0,w,gutter,sign,banana);board(w*.5,w,gutter,sign,banana,'DOOLALLY',coffee,'Sans',.469)
        disc(w-.634,gutter-.271,.354,coffee,banana,'D')
        for j,(x,W,H) in enumerate(pos):
            if 1<=j<=4:
                bar(x,.074,H+.186,W-.053,.043,.291,honey if j==1 else coffee)
            if j in (2,3):
                for l in range(6):bar(x,.064,H+1.21+l*.027,W-.095,.027,.014,oak)
        for j in range(2):
            with frame(w*.5*j,0,0):
                floors(w*.5,sign,e,2,2,r,renders[0 if j==0 else 5],byron,'stool',2,2,.442,.362)
        for X in (.13,w*.5,w-.127):return_pipe(X,e,iron)
        drape(.208,w*.503,sign+.474,sign+.192,-.137,r,.201,2)
        bar(w*.5,-.069,e-.341,w,.279,.106,deco)
        return
    if i in (270761151,275376178):
        second=i==270761151
        gutter=52.312;sign=53.312
        if second:
            pos=shopfront(w,z,gutter,warm,r,[(1.071,'D'),(4.15,'P4')],ledge=1.057,rise=.226,plinth=50.633,trans=.212,stone=drab)
            skin(0,w,gutter,sign,inkblue)
            board(w*.5,w,gutter,sign,inkblue)
            x=w*.521;h=.5*(gutter+sign)
            for t in range(36):
                a=pi*t/18;b=pi*(t+1)/18
                face([(x,-.356,h),(x+1.113*cos(a),-.356,h+.563*sin(a)),(x+1.113*cos(b),-.356,h+.563*sin(b))],whitewashed)
            label("Krishna's Inn",x,-.368,h+.066,.348,inkblue,font='Roman',max_width=1.879)
            label("4  Byron Place",.634,-.298,gutter+.124,.173,paper,font='Roman',max_width=1.054)
            strand([(x+t*.819,-.373,h-.149-.144*(1-t*t))for t in np.linspace(-1,1,21)],.022,inkblue)
            for X in (.62,2.373,w-.74):
                strand([(X,-.087,gutter),(X,-.379,gutter-.032),(X,-.401,gutter-.22)],.009,iron)
                cyl(X,-.403,gutter-.247,.072,.114,oak,8,.129)
                for a in np.arange(0,6.28,.79):
                    beam((X,-.411,gutter-.226),(X+.124*cos(a),-.424+.133*sin(a),gutter-.126),.052,r.choice((greens,greens,wine,rust)),6)
            for X in (1.653,w-.832):menu(X,-.163,50.238,.536,.312,r,True)
            for X in (1.638,w-1.621):flex(X,sign+.039,.539,iron)
            bays=[(.199,1.187),(.732,1.238)]
        else:
            width=w*.436
            for m0,(a,b,col,uu) in enumerate(((0,width,coffee,'CABINET HOUSE'),(width,w,dusty,'THE DOLL HOUSE'))):
                with frame(a,0,0):
                    shopfront(b-a,z,gutter,col,r,[(1.977,'P')] if not m0 else [(1.491,'P'),(.977,'D')],ledge=.346,trans=.242,rise=.134,recess0=.65)
                    skin(0,b-a,gutter,sign,col)
                    board(.5*(b-a),b-a,gutter,sign,shop[10] if not m0 else dusty,uu,gold if not m0 else bone,'Roman',.214)
                    if not m0:label('Byron Place',.5*(b-a),-.341,gutter+.197,.201,gold,font='Roman')
                    else:
                        for j in range(3):bar(.5*(b-a),-.066,gutter-.082-j*.163,b-a-.186,.18,.155,dusty)
            bays=[(.288,1.124),(.855,1.171)]
        upper=3
        for level in range(upper):
            step=(e-sign)/upper
            u=sign+step*level
            v=u+step
            A=u+.479;B=v-.553
            skin(0,w,u,A,victorian);skin(0,w,B,v,victorian)
            prev=0.
            for t,(d,W) in enumerate(bays):
                x=w*d
                skin(prev,x-W*.5,A,B,victorian)
                sash(x,W,A,B,r,dry,'stool',3,2,.87 if (level==1 and t) else False,reveal=.22)
                for side in (-1.,1.):
                    bar(x+side*(W*.5+.118),-.016,(u+v)*.5,.243,.051,step,dry)
                bar(x,-.021,B+.109,W+.422,.056,.235,dry)
                if not level and (not second or not t):
                    # top-hung light open a few degrees
                    y=-.376;H=(B-A)*.389
                    face([(x-.5*W,y,B-H),(x+.5*W,y,B-H),(x+.5*W,.089,B),(x-.5*W,.089,B)],pane[7])
                    for j in range(4):
                        X=x+W*(j/3-.5)
                        beam((X,y-.014,B-H),(X,.086,B),.024 if j in (0,3) else .011,white,5)
                    bar(x,y,B-H,W+.039,.061,.065,white)
                prev=x+W*.5
            skin(prev,w,A,B,victorian)
        freeze(w,e-.056,byron)
        if second:
            return_pipe(w-.082,e,lead)
            drape(.439,w*.614,sign+.394,sign+.537,-.102,r,.223)
        return
    if i in (270761131,270761140):
        end=i==270761140
        gutter=51.724 if end else 51.921
        sign=gutter+.762
        use=kitchen if end else aubergine
        P=[(1.013,'X'),(3.443,'P2'),(1.367,'D')] if end else [(2.192,'P2'),(1.326,'D'),(2.237,'P2')]
        pos=shopfront(w,z,gutter,use if end else white,r,P,ledge=.605,recess0=.466,rise=.108,stone=drab)
        skin(0,w,gutter,sign,use)
        board(w*.5,w,gutter,sign,use,'Clifton Burgers' if end else 'S E R E N I T Y',chalk,'Roman' if end else 'Sans',.387)
        if end:
            x=w*.17;Z=gutter+.436
            beam((x,-.301,Z),(x,-.326,Z),.241,brass,20)
            box(x,-.307,Z-.267,.196,.072,.114,gold)
        else:menu(w-.912,.06,50.536,.491,.585,r,True)
        trim=dry if end else dusk
        floors(w,sign,e,2,2,r,renders[8],trim,'dressed',2,2,.771,.989)
        for a in (0,w):
            sign0=-1 if a else 1
            for j in range(19):
                H=(e-sign)/19;W=.39 if j%2 else .566
                bar(a+sign0*W/2,-.071,sign+H*(j+.5),W,.179,H-.019,trim)
        return_pipe(.127,e,trim)
        return
    # The small shops either side of Berkeley Crescent vary in frontage,
    # paint, recess and signage. Datum follows the door, not the canopy.
    colour,letters,n,l,pattern,style={
       249628895:(white,rust,2,2,'DW2','dressed'),
       249628904:(rust,paper,2,2,'WDW','stool'),
       267907158:(coffee,white,2,0,'W2TW2','stool'),
       267907153:(coffee,paper,2,1,'W2D','brick'),
       267907151:(dusk,paper,1,1,'DW','dressed'),
       267907155:(shop[7],gold,2,1,'WDW','stool'),
       186167370:(wine,paper,2,1,'DW2','dressed'),
       249628873:(shop[6],gold,4,3,'DW2VW2D','stool'),
       249628889:(coffee,white,4,2,'W2TWD','dressed'),
       249628891:(shop[6],gold,2,3,'DW2','stool'),
       249628909:(iron,paper,2,2,'W2D','stool'),
       249628911:(white,coffee,2,2,'DW2','dressed')
    }[i]
    if not l:gutter=e-.87;sign=e-.185
    if i in (249628873,249628891):sign=52.856;gutter=52.193
    if i==249628889:sign=53.923;gutter=53.186
    P=[]
    for c0 in pattern:
        if c0=='2':P[-1]=(2.884,'P2')
        else:P.append((dict(D=1.193,T=1.75,W=1.714,V=1.031)[c0],c0))
    pos=shopfront(w,z,gutter,colour,r,P,ledge=r.uniform(.313,.789),rise=r.uniform(.047,.198),trans=.388,recess0=r.uniform(.319,.716))
    skin(0,w,gutter,sign,colour)
    board(w*.5,w,gutter,sign,colour,'TRIANGLE' if i==249628895 else name,letters,'Roman' if i in (249628873,249628891) else 'Sans',min(.548,(sign-gutter)*.887))
    if i==267907158:
        bar(w*.5,-.058,e-.081,w+.035,.206,.176,coffee)
        for x in (w*.213,w*.786):
            menu(x,.069,base+1.383,.481,.699,r,True)
        disc(w-.246,gutter-.014,.346,iron,paper,'K')
    elif l>0:
        body=freestone if i in (249628891,249628873,249628889) else r.choice(renders)
        floors(w,sign,e,n,l,r,body,lintel if body==freestone else byron,style,2 if i%2 else 1,2 if i%3 else 1,.493,.194)
        if i in (249628891,249628873,249628889):
            for X in (.277,w-.331):
                beam((X,-.011,sign+2.106),(X,-.069,sign+2.106),.229,strap,19)
            drape(.185,w-.161,sign+.26,sign+.268,-.228,r,.242)
        if i==249628909:tee(.461,gutter-.117)
        if i in (249628895,249628904,249628889,249628911):
            for X in (.503,w-.556):flex(X,sign+.083,.628,iron)
        return_pipe(w-.121,e,iron)

def facade(p,q,j,k,w,z,g,c,r,f):
    i=p['i']
    if i not in CORNERS and i not in SOUTH and i not in WEST:return False
    e=q['profile'][1]
    r=Random(i*39+k*131)
    if i in (275376188,275376191):take(w,z,e,r,i,k)
    elif i==480529083:crescent(w,z,e,r,k)
    elif i==249628901 and k:corner(w,z,e,r,k)
    elif tuple(p['front'])!=(j,k):return False
    elif i==270761115:coconut(w,z,e,r)
    elif i in WEST:west(w,z,e,r,i)
    else:south(w,z,e,r,i,c,p['shop'])
    return True
