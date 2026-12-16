"""Great George Street, south side. Plot boundaries and skyline from the EA
1 m DSM and OSM. The area well is cut in the physical street mesh. A bridge
over it leads to the actual door opening. Local x is uphill, y into the plot.
"""
from george_fabric import *
from north_royal import oldpane
from random import Random
from math import copysign

# house, end points, main building offset and depth, parapet, ridge,
# number of principal window axes, entrance axis and number of dormers
PATY=[
    (3,42.24,54.568,8.193,11.421,43.376,45.162,3,1,3),
    (5,54.568,62.228,8.214,14.271,43.792,45.114,2,0,2),
    ('5a',62.228,66.14,8.225,14.269,43.786,45.084,1,0,1),
    (7,66.14,78.967,8.253,16.432,47.142,48.706,3,1,1),
    (23,130.942,143.331,8.87,12.875,52.418,54.7,3,1,2),
    (25,147.839,162.649,8.169,15.176,53.201,55.262,5,2,0),
    (27,174.813,187.329,8.496,14.254,54.432,57.611,3,1,3),
    (29,201.966,217.128,8.644,14.043,58.169,60.673,5,1,0)]
BLUE=m('Paty / indigo paint','25415A','paint')
lampblack=m('Paty / tar door','222323','paint')
pine=m('Paty / green-black door','222F2B','paint')
quiet=m('Paty / grey door','4C5051','paint')
darkred=m('Paty / mahogany','4F3026','paint')
mod=m('Paty / mineral black','433C34','trim')
grilles=m('Paty / area lead','3C4245','iron.forged')
sun=m('Paty / lacquered fan','93865F','metal')
oldred=m('Paty / red returns','894C3C','brick.school')
smudged=m('Paty / smoke','776E60','stone.soiled')
chamfer=m('Paty / rain line','756857','stone.coping')
ironplate=m('Paty / coal hole','3A3736','gully.iron')
sill=m('Paty / Portland','AC9B81','stone.coping')
joint=m('Paty / chiseled joints','938064','stone.soiled')
dado=m('Paty / Portland repairs','BFAC8B','stone.bath')

def rail_y(t,w):return 6.097-w-gg.zero(t)
def heel(t):return gg.landing(t,-5.921)+.146
def bridge(a,w,dep,x,door,z,r,dutch=False):
    t=a+x
    wide=door+(.308 if dutch else .614)
    L=rail_y(t,dep)
    b=heel(t)
    N=max(1,round((z-b)/.163))
    rise=(z-b)/N
    spacing=min(.326,(.102-L-.353)/N)
    soil=m('Area / gravel bottom','443D36','soil')
    # Sloping upstand at the street edge below the railings. Each side
    # of a doorway is independently terminated on the stone bridge.
    portions=[(.037,max(0.,x-wide/2-.03)),(min(w,x+wide/2+.03),w-.046)]
    for u,v in portions:
        if v-u<=.066:continue
        n=max(1,round((v-u)/1.181))
        for j in range(n):
            d=u+(v-u)*j/n;f=u+(v-u)*(j+1)/n
            y,Y=rail_y(a+d,dep),rail_y(a+f,dep)
            k,q=heel(a+d),heel(a+f)
            slope((d,y,k-1.165),(f,Y,q-1.165),.347,2.596,basecourse)
            slope((d,y-.023,k+.153),(f,Y-.023,q+.153),.42,.124,r.choice(cut),.008)
            if j in (0,n-1) and v-u>1.2:
                slope((d,y-.041,k+.217),(f,Y-.041,q+.217),.302,.014,grey,.016)
        y,Y=rail_y(a+u,dep),rail_y(a+v,dep);k,q=heel(a+u)+.195,heel(a+v)+.195
        fence((u,y,k),(v,Y,q),.939 if dutch else 1.131,.144 if dutch else .118,grilles,0 if dutch else 1,1)
        for X,y0,z0 in [(u,y,k),(v,Y,q)]:
            if X<.066 or X>w-.062:
                box(X,y0*.5,z0-1.137,.123,-y0+.028,2.639,basecourse)
                fence((X,y0,z0),(X,-.011,z0+.047),.912 if dutch else 1.049,.131,grilles,0)
        for j in range(max(1,round((v-u)*.67))):
            xx=r.uniform(u,v);Y=rail_y(a+xx,dep)
            box(xx,Y+.317,heel(a+xx)-2.212,.469,.463,.113,soil)
    # Short flight with a continuous landing. The basement remains open
    # on either side. A flat doorstep can still have two different cheek heights.
    y=L-.119
    box(x,(y+.13)*.5,z-.226,wide-.038,.148-y,.34,scoria) if z-b<.247 else None
    for i in range(N):
        H=b+rise*(i+1)
        lo=y+i*spacing
        hi=y+(i+1)*spacing if i+1<N else .278
        box(x,(lo+hi)*.5,H-.343,wide-.057,hi-lo+.027,.604,basecourse)
        box(x,(lo+hi)*.5-.014,H-.058,wide+.052,hi-lo+.021,.121,cut[(i+3)%6])
        bar(x,lo-.023,H-.032,wide+.039,.031,.051,r.choice(cut))
    for s in (-1,1):
        X=x+s*wide*.5
        Y=rail_y(a+X,dep)
        Z=heel(a+X)
        box(X,Y+.266,(b+z)*.5-1.289,.163,.631,2.791,scoria)
        box(X,Y*.5,(b+z)*.5-1.469,.118,.11-Y,2.739,basecourse)
        if 201.96<a<201.97:
            # The sweep of the white cheek carries a continuous iron
            # handrail. Its top and bottom are fixed at the measured
            # door and at the boundary of the basement area respectively.
            y0=Y-.037
            D=-.043-y0
            def profile(u):
                f=(1.-sqrt(max(0.,1.-u*u)))*.66+.34*u
                return X+s*.245*(1-u)**3,y0+u*D,Z+.169+(z-Z-.031)*f
            for i in range(23):
                u,v=i/23,(i+1)/23
                p,q=profile(u),profile(v)
                x0,ya,H=p;X0,yb,G=q
                slope((x0,ya,H-.447),(X0,yb,G-.447),.188,.851,creamy)
                slope(p,q,.221,.096,cream_trim)
                beam((x0,ya,H+.99),(X0,yb,G+.99),.023,grilles,8)
                if i%2==0:
                    cyl(x0,ya,H+.504,.016 if i%6 else .024,1.025,grilles)
                    if i%6==0:
                        cyl(x0,ya,H+1.027,.044,.086,brass,8,.024)
                        sphere(x0,ya,H+1.104,.039,.039,.066,brass,9,5)
        elif not dutch:
            y0=Y+.081
            y1=min(-.168,y0+N*spacing)
            fence((X,y0,Z+.114),(X,y1,z+.043),1.041,.143,grilles,1,1)
            if y1<-.209:fence((X,y1,z+.044),(X,-.11,z+.047),1.041,.135,grilles,1)
        elif y<-.291:
            fence((X,y,b+.08),(X,-.081,z+.029),.784,.156,blueblack,0)
    # A thin, tilted retaining wall masks the actual transition into the well.
    slope((0,rail_y(a,dep),heel(a)-1.158),(w,rail_y(a+w,dep),heel(a+w)-1.158),.273,2.286,scoria)
def entry(A,x,z,w,mark,r):
    flat=mark in (3,'5a')
    H=z+(2.641 if mark==3 else 2.418 if mark=='5a' else 2.253)
    h=.0 if flat else w*.5
    A.open(x,w,z-.042,H,dark,.291,h,trim=washed)
    colour={3:BLUE,5:quiet,'5a':lampblack,7:pine,23:darkred,25:pine,27:BLUE,29:BLUE}[mark]
    panel(x,.152,z,w-.073,H-z-.02,colour)
    if not flat:
        harp(x,.142,H,w-.016,h-.013,sun if mark==7 else creamy)
        mould(x,-.053,H,w*.5,h,.126,.213,lintel,23)
    else:
        bar(x,.145,H-.24,w-.046,.042,.354,glassdoor)
        bar(x,.091,H-.435,w,.041,.08,cream_trim)
    t=H+h
    for s in (-1,1):
        c=x+s*(w*.5+.161)
        bar(c,-.111,.5*(z+t),.28,.361,t-z,washed)
        bar(c-.121*s,-.239,.5*(z+H),.082,.194,H-z,dado)
        if mark==3:
            for j in range(6):bar(c,-.17,z+.323+j*.417,.491,.398,.279,freestone)
        for q,L,D,b in ((z+.149,.351,.481,.297),(H,.371,.491,.141),(t-.068,.427,.476,.137)):
            box(c,-.109,q,L,D,b,lintel)
    if mark==3:
        for z0,w0,d in [(t+.041,w+.885,.447),(t+.219,w+1.107,.721)]:
            bar(x,-.234,z0,w0,d,.193,pristine)
    elif mark=='5a':
        bar(x,-.125,t+.123,w+.839,.296,.166,lintel)
    else:
        bar(x,-.189,t+.122,w+.859,.42,.224,lintel)
        pediment(x,-.35,t+.284,w+1.123,.529,dado)
        beam_cap(x,-.177,t+.353,w+1.173,.678,.523,coping)
        bar(x,-.208,t+.269,w+1.188,.604,.126,archstone)
    box(x,-.063,z-.037,w+.247,.747,.103,tread)
    cyl(x+w*.5+.167,-.371,z+1.071,.058,.028,brass,12)
    label(str(mark),x+w*.5+.166,-.394,z+1.185,.081,brass,0,.153,'Roman')
    if mark==7:
        # Small projected hanging sign between the doorway and sash window.
        with frame(x+w*.5+.825,-.574,z+2.957,pi/2):
            box(0,0,0,.66,.082,.986,iron)
            for s in (-1,1):box(0,.043*s,.0,.594,.012,.892,paper)
            for a in (-.153,.0,.153):box(a,-.058,.0,.066,.016,.23,blue)
            beam((-.492,0,.566),(.597,0,.566),.024,iron)
            beam((-.401,0,.573),(.59,0,.909),.012,iron)
    return t
cream_trim=m('Paty / canopy undercoat','CAC0A9','paint')
pristine=m('Paty / light cream','CEBC97','stone.bath')
archstone=m('Paty / rain ledge','96896D','stone.coping')
def header(x,w,Z,r):
    # Seven voussoirs plus the smaller key. Mortar is the block behind it.
    n=7
    for j in range(n):
        h=.423 if j!=3 else .557
        u=(j/n-.5)*w;U=((j+1)/n-.5)*w
        y=-.146 if j!=3 else -.193
        v=[(x+u+.005,Z),(x+U-.005,Z),(x+U*1.283-.006,Z+h),(x+u*1.283+.006,Z+h)]
        mesh([(a,b,c) for b in (y,.029) for a,c in v],[(0,1,2,3),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],r.choice(walling))

def attic(x,y,z,w,r,hip=True):
    with frame(x-w/2,y,z):
        A=Ashlar(w,-.457,1.474,lead)
        georgian(A,w/2,w-.262,.017,1.213,2,r,cols=2)
        A.finish()
        for u in [.054,w-.054]:box(u,.847,.535,.094,1.802,1.819,lead)
        box(w/2,.813,1.481,w+.091,1.873,.113,lead)
        if hip:
            with frame(w/2,.834,0,pi/2):hips(0,0,1.532,1.918,w+.17,1.986,.604,roofing[0])
        else:bar(w/2,-.012,1.467,w+.26,.361,.129,coping)
def roof(w,d,h,ridge,mark,n,r):
    # The two ridges are separate runs. The party walls rise through both
    # planes, with chimney stacks founded on the wall and lead at the feet.
    e=h-.656
    box(w/2,d/2,e-.207,w-.018,d-.018,.422,soffit)
    if mark==3:
        for s in (-1,1):
            y=d*(1+s)/2
            lip=y-s*1.591
            face([(0,y,e),(w,y,e),(w,lip,ridge-.622),(0,lip,ridge-.622)][::-s],clay)
            face([(0,lip,ridge-.622),(w,lip,ridge-.622),(w,d/2,ridge),(0,d/2,ridge)][::-s],clay)
            for X in (.013,w-.013):
                face([(X,y,e-.041),(X,lip,ridge-.627),(X,d/2,ridge),(X,d/2,e-.041)],oldred)
                slope((X,y,e),(X,lip,ridge-.587),.219,.109,coping)
                slope((X,lip,ridge-.562),(X,d/2,ridge+.044),.214,.103,coping)
        beam((0,d/2,ridge),(w,d/2,ridge),.123,clay,9)
    elif mark==29:
        hips(w/2,d*.25,e,w,d*.49,ridge,.947,roofing[1])
        box(w/2,d*.749,e-.116,w,d*.503,.376,lead)
        for i in range(3):
            box(w*.5,d*.761,e+.091+i*.174,w*.318-.69*i,2.491-i*.342,.182,glass if i%2 else lead)
    else:
        for k in range(2):
            Y=d*(.252+.5*k)
            h2=ridge-(.248 if k and mark!=27 else 0.)
            a=Y-d*.25;b=Y+d*.25
            for j,y in enumerate([a,b]):
                face([(0,y,e),(w,y,e),(w,Y,h2),(0,Y,h2)][::1-2*j],r.choice(roofing))
                beam((0,y,e),(w,y,e),.132,lead,9)
                for X in (.073,w-.073):
                    slope((X,y,e+.159),(X,Y,h2+.137),.283,.189,oldred)
                    slope((X,y,e+.261),(X,Y,h2+.269),.336,.063,lead)
            for X in (.079,w-.079):
                face([(X,a,e-.134),(X,b,e-.134),(X,Y,h2+.116)],oldred)
            beam((0,Y,h2),(w,Y,h2),.112,lead,9)
    for i in range(n):
        x=(i+.63)/(n+.26)*w
        attic(x,1.04 if mark==3 else 1.121,h-.134,2.75 if mark==7 else 1.579,r,mark!=3)
    if mark in (3,5,7,23,25,27):
        for i in range(2 if mark!=5 else 1):
            with frame(w,d,0,pi):attic((i+.61)*w/(2.21 if mark!=5 else 1.22),1.151,h-.229,1.509,r,mark!=3)
    for X in ([.391,w-.417] if w>9 else [.36]):
        for y in [d*.253,d*.746]:
            chimney(X,y,e+.133,1.811,.727,ridge-e+r.uniform(.459,1.183),oldred,4,pi*.5)
        if mark in (23,25,27):
            u=d*.2465-.919
            # Spring the arch from the inner edges of the stacks.
            with frame(X,d*.4995,0,pi/2):
                mould(0,0,ridge-.991,u,1.11,.362,.586,bricks[3],25)
                for s in [-1,1]:
                    box(s*(u+.093),0,ridge-1.087,.387,.686,.494,oldred)
                    box(s*(u+.132),0,ridge-.936,.446,.698,.106,coping)
def back(w,d,z,e,r,mark,n,rubble=False):
    base=z-6.74
    is3=mark==3
    body=renders[2] if is3 else greygold if rubble else r.choice([oldred,rubble_wall,greygold])
    with frame(w,d,0,pi):
        C=Ashlar(w,base,e-.631,body)
        for j in range(n):
            x=(j+.5)*w/n
            if is3 and j==n-1:continue
            for i,(b,t) in enumerate([(z-2.211,z-.91),(z+.536,z+2.864),(z+4.479,z+6.407),(e-3.472,e-2.026)]):
                if i==3 and b<z+6.83:continue
                georgian(C,x,1.409 if n<5 else 1.238,b,t,4 if i==1 else 3,r,arch=.26 if i==0 else 0.,cols=3)
        C.finish()
        bar(w/2,-.017,e-.481,w,.438,.519,coping)
        bar(w/2,-.119,z-.394,w,.311,.162,archstone)
        if is3:
            a=w-.911;X=w-4.19
            pts=[(X,0),(X+.72,-1.668),(a-.72,-1.668),(a,0)]
            for p,q in zip(pts,pts[1:]):
                l=dist(p,q)
                with frame(*p,0,atan2(q[1]-p[1],q[0]-p[0])):
                    A=Ashlar(l,base,e-.326,body)
                    for b,t in [(z-2.19,z-.71),(z+.624,z+2.784),(z+4.353,z+6.519),(e-3.342,e-1.746)]:
                        georgian(A,l/2,1.156,b,t,4,r,cols=2)
                    A.finish()
            prism(pts,e-.326,e-.073,lead)
        for u in [.278,w-.265]:
            outlet(u,-.167,max(z-3.719,base),e-.341,0.)
    for i in range(2):
        X=w if i else 0.
        with frame(X,0 if i else d,0,pi*.5 if i else -pi*.5):
            A=Ashlar(d,base,e-.635,oldred if mark!=3 else honey)
            if (mark==3 and i==0 or mark in (7,23) and i==1):
                x=d*.552
                georgian(A,x,1.709,z+3.415,z+6.101,6,r,'fan',.843)
                georgian(A,x,1.456,z-.014,z+2.027,4,r)
                if mark==3:
                    for u in [d*.194,d*.829]:
                        for b,h in [(z+.722,1.953),(z+4.576,2.071),(e-3.086,1.419)]:
                            georgian(A,u,1.263,b,b+h,4,r)
                    bar(d/2,-.057,z+3.692,d,.299,.187,dado)
                    bar(d/2,-.057,e-.89,d,.453,.179,coping)
                    bar(d/2,-.046,z-1.47,d,.138,2.399,basecourse)
            A.finish()
            box(d/2,.09,e-.576,d,.178,.321,body)
greygold=m('Paty / weathered quoins','AA9472','stone.soiled')
rubble_wall=m('Paty / rear elevations','847469','stone.rubble')

def town(item):
    no,a,b,dep,d,e,ridge,n,door,lofts=item
    w=b-a
    rng=Random(int(a*413))
    x0=(door+.5)*w/n
    z=heel(a+x0)+({3:.693,5:.522,'5a':.483,7:.604,23:.751,25:.798,27:.828,29:.648}[no])
    # The frieze is set from the roof datum, and the floor from the threshold.
    first=z+3.916 if no in (3,5,'5a',27,29) else z+4.179
    left=first+.438;right=min(first+2.873,e-4.231)
    upper=e-1.698
    low=max(right+.587,upper-1.669)
    if no==29:
        upper=e-1.437;low=upper-1.092;first=z+3.972;left=first+.218;right=left+2.345
    opening=1.59 if n<4 else 1.398;doorwidth=1.48 if w>8 else 1.22
    if no==3:opening=1.834
    setgroup(GC,'No. '+str(no)+'  /  '+('The Georgian House Museum' if no==7 else 'Great George Street'))
    with frame(*gg.xy(a,-dep),0,gg.theta):
        control('Great George Street '+str(no),x0,.215,z)
        toned=colours('Paty / dressed Bath','BFA57D B6A27D C3B091 B6A181 C4AC86','stone.paty')
        body=m('Brandon / buff wirecut','895B43','brick.school') if no==29 else toned[{3:2,5:3,'5a':0,7:0,23:4,25:3,27:2}[no]]
        A=Ashlar(w,z-6.74,e-.627,body)
        T=entry(A,x0,z,doorwidth,no,rng)
        holes=[(x0-doorwidth/2-.014,x0+doorwidth/2+.014,z-.18,T+.149)]
        for j in range(n):
            x=w*(j+.5)/n
            if j!=door:
                u=z+.613;v=first-.813
                georgian(A,x,opening,u,v,2 if no==3 else 4,rng,cols=1 if no==3 else 3)
                holes.append((x-opening/2-.006,x+opening/2+.006,u-.041,v+.018))
                if no!=29:header(x,opening,v+.016,rng)
                if no!=3 and (j%2==0 or no==7):
                    block=rng.choice(shelf)
                    for i in range(29):
                        q=x+opening*((i+.5)/29-.5)
                        bar(q,.197,u+.579,opening/29,.023,1.139,block)
                        if i%4==0:bar(q,.186,u+.568,.015,.011,1.107,shelf[0])
                georgian(A,x,opening*.813,z-2.122,z-.874,3,rng,arch=.166,cols=2)
            georgian(A,x,opening*.94,left,right,4,rng,cols=3)
            georgian(A,x,opening*.937,low,upper,2 if no in (3,29) else 4,rng,cols=3)
        A.finish()
        basement=Ashlar(w,z-5.911,z-.372,rubble_wall)
        for j in range(n):
            if j==door:continue
            x=(j+.5)*w/n
            basement.gaps.append((x-opening*.443,x+opening*.443,z-2.14,z-.701))
        with frame(0,-.043,0):basement.finish()
        if no!=29:
            courses(w,z-.392,first-.057,holes,rng,.421 if no==7 else .397,1.157 if no==7 else .952)
        if no in (3,29):
            for xx in [.349,w-.349]:
                if no==3:courses_end(xx,first,e)
                elif xx<1.:bar(xx,-.052,.5*(z+e)-.438,.37,.143,e-z-1.073,lintel)
        for u,h,k,q in [(z-.371,.197,.394,sill),(first,.248,.347,lintel),
                        (e-1.107,.118,.299,smudged),(e-.944,.277,.538,lintel),
                        (e-.768,.114,.711,chamfer)]:
            if no==29 and (u==first or u>e-1.58):continue
            bar(w/2,-.041,u,w+.021,k,h,q)
        if no==29:
            bar(w/2,-.035,e-.641,w,.332,.132,coping)
            x=w*.571
            with frame(x,-.717,z+2.981,pi/2):
                box(0,0,0,1.16,.082,1.203,mod)
                for a in (0,pi):
                    with frame(0,0,0,a):
                        label('ROMBOURNE',0,-.047,.301,.093,creamy,0,.942,'Roman')
                        label('ST BRANDON’S HOUSE',0,-.046,-.293,.053,creamy,0,.843)
                        bar(0,-.045,-.021,.783,.004,.009,brass)
                for Z in (-.356,.338):beam((-.597,0,Z),(.724,0,Z),.015,iron,6)
        if no==3:
            dentils(w,-.207,e-1.172,coping,.346,.226,.182)
            balusters(w,-.011,e-.709)
            bar(w/2,-.054,left-.123,w,.273,.083,lintel)
        else:parapet_cap(w/2,w,.09,e-.713,.659,.337,body)
        if no!=7:
            for xx in ([w-.197] if no!='5a' else [.196]):
                outlet(xx,-.238,z-2.42,e-.837,-1.803 if no==3 else -.29)
        water(w,e,n,opening,left,low,rng)
        back(w,d,z,e,rng,no,n)
        roof(w,d,e,ridge,no,lofts,rng)
        bridge(a,w,dep,x0,doorwidth,z,rng)
def courses_end(x,z,Z):
    n=max(3,round((Z-.988-z)/.523))
    for j in range(n):
        h=(Z-.988-z)/n
        bar(x,-.069,z+h*(j+.5),.693,.22,h-.018,new if j%4 else lintel)


def water(w,e,n,opening,left,low,r):
    soot=m('Paty / sill end runoff','312D26','sootfall')
    lime=m('Paty / limescale','988976','mineral')
    def mark(x,z,Y,f):
        x=max(.099,min(w-.106,x))
        size=min(f*r.uniform(.067,.178),x,w-x)
        M=soot if r.random()>.17 else lime
        for a in range(r.randrange(2,5)):
            u=x+r.uniform(-.61,.61)*size
            span=r.uniform(.244,.758)*size
            lo=z-r.uniform(.256,1.064)*f
            face([(u-span,Y,z),(u+r.uniform(-.068,.067),Y,lo),(u+span,Y,z)],M)
    for j in range(n):
        x=(j+.5)*w/n
        for Z in [left-.072,low-.071]:
            for xx in (x-opening*.46,x+opening*.46):mark(xx,Z,-.003,.69)
            for xx in (x-opening*.27,x+.301):mark(xx,Z,-.0035,.416)
    for u in range(int(w*1.64)):
        mark(r.uniform(.146,w-.164),e-1.131,-.004,r.uniform(.513,1.913))

def sidelight():
    # The museum's service entrance is a solid, black, rectangular door
    # with no transom. The street is already rising past its stone jambs.
    a=78.933;w=3.651;dep=8.386;H=heel(a+w*.5)+.206
    setgroup(GC,'No. 7  /  side door and rear wall')
    with frame(*gg.xy(a,-dep),0,gg.theta):
        A=Ashlar(w,H-1.859,H+3.791,greygold)
        A.open(1.669,1.639,H,H+2.75,shade,.29)
        A.finish()
        for j in range(21):
            bar(1.669+.077*(j-10),.219,H+1.351,.074,.116,2.7,lampblack)
        bar(1.669,.15,H+1.14,.048,.107,.267,black)
        bar(1.669,-.087,H+2.826,2.18,.41,.217,lintel)
        bar(1.669,-.116,H+3.032,2.431,.549,.153,chamfer)
        for s in (-1,1):
            bar(1.669+s*.929,-.044,H+1.422,.201,.421,2.812,washed)
        box(w/2,.236,H+3.747,w+.196,.857,.218,smudged)
        box(w/2,.556,H+.687,w,.194,5.816,basecourse)
        box(w*.5,-.274,H-.109,2.086,1.283,.219,cut[3])
        box(w*.5,-.992,H-.213,2.21,.796,.183,cut[2])
        courses_end(w-.352,H-.791,H+4.712)
        fence((w,.111,H-.152),(7.367,.081,H+.151),2.613,.126,ironwork2)
        for x in (w,7.36):
            box(x,.071,H+1.132,.187,.162,3.091,ironwork2)
            sphere(x,.069,H+2.744,.112,.112,.129,ironwork2)
        box(.107,10.9,H-4.083,.252,21.143,10.195,oldred)
        box(.107,10.9,H+1.084,.31,21.178,.158,coping)
    for a,b,dep in ((129.528,130.961,8.845),(143.31,147.88,8.168)):
        H=heel(a)
        with frame(*gg.xy(a,-dep),0,gg.theta):
            fence((0,0,H-.109),(b-a,0,heel(b)),2.518,.129,ironwork2)
            box(.178,.148,H+.524,.39,.592,3.694,greygold)
            box(.179,.141,H+2.474,.511,.67,.21,coping)
black=m('Municipal / forgings','33312E','iron')
ironwork2=m('Paty / forge','373834','iron.forged')
def wing():
    # The lower range on the corner is within the same footprint as 27.
    w=6.338;d=14.207
    r=Random(2746)
    setgroup(GC,'No. 27  /  garden range and roof light')
    with frame(*gg.xy(168.484,-8.545),0,gg.theta):
        A=Ashlar(w,38.461,45.316,greygold)
        for j in [-1,0,1]:
            georgian(A,w/2+j*1.283,1.478 if not j else .89,42.663,44.761,4,r,'west',cols=3 if j==0 else 2)
            georgian(A,w/2+j*1.269,1.118,40.191,41.501,3,r)
        A.finish()
        bar(w/2,-.026,42.129,w,.163,.194,archstone)
        bar(w/2,-.033,45.221,w+.281,.41,.273,coping)
        with frame(0,d,0,-pi/2):
            A=Ashlar(d,37.77,45.284,greygold)
            for x in [2.487,5.327,11.096]:
                georgian(A,x,1.545,42.355,44.419,4,r,'west')
            A.finish()
            bar(d/2,-.044,45.219,d+.238,.414,.273,coping)
        box(w/2,d,41.31,w,.253,7.963,oldred)
        box(w/2,d*.5,45.339,w+.122,d+.266,.189,lead)
        box(w*.5,8.113,45.916,3.322,4.056,1.109,rooflead2)
        hips(w*.5,8.113,46.451,3.586,4.236,48.059,1.476,glass)
        for a in [-1,1]:
            for b in [-1,1]:beam((w*.5+1.791*a,8.11+2.111*b,46.47),(w*.5+.317*a,8.11,48.079),.052,lead)
        fence((1.518,-1.674,41.657),(6.362,-1.558,42.171),1.093,.126,grilles)
rooflead2=m('Paty / lead','71736F','metal')
def build():
    for item in PATY:town(item)
    sidelight()
    wing()
