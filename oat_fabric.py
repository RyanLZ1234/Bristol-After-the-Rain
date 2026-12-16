"""Deep punched walls, fired reveals and stone mullions of the former
Baptist College. Distances relative to the wall. x grows right, y grows
inside, and z is AOD. Window specifications use the clear opening.
"""
from oat_axis import *
from north_fabric import *
from north_street import floor_z
from tyndall_ground import plate
from math import ceil
import kit

bond=colours('43 / kiln','98553E 92513A 94523B 94543F A3563D 90503C 995541 965540','brick.oat')
facebrick=colours('43 / imperial','90543D 995544 974C37 934D3C 91513A 93563E 965241 945545 A25238 954B35 A45F48 8E4E3A','brick.oat.face')
pales=colours('43 / washed','A2604B AA6951 B07355 975140 985544 925748 A35C46 9F6247 945841','brick.oat.face')
plums=colours('43 / clinker','815042 805443 82483E 704438 734234 795449 894B3D 765041 6B4139','brick.oat.face')
aged=colours('43 / London stocks','8E634F 875946 915842 9E6552 905442 9C5C4B 8E5847 995944','brick.oat.face')
salts=colours('43 / carbonate','886B57 8C7064 7F665C 997768 866D63 966558','brick.oat.face')
lime=colours('43 / bedding','897365 866E5F 816757 806956 826F60 937F70','brick.oat.mortar')
tooled=colours('43 / dressings','AE925F B9A079 AB9064 B19873 A18B68 AD9467 B19B72 B19A70 A68E68 C3A575','stone.oat')
after=colours('43 / resawn','D0C2A6 C9B99E D2C19D D2BF9E CCBAA1 D4C4A2','stone.oat')
ash=colours('43 / smoke','71644E 625642 715D46 6F5F47 897253 8C785D 80715C','stone.oat')
stock=colours('43 / exposed edges','91816A A1967C 9A8872 A8967C A39279 847862 998974','stone.coping')
honey=colours('43 / old sill','B19770 BCA583 AF9B7E B6AA8C BCAB8B B4A078','stone.oat')
mull=colours('43 / sunken lead','40392D 373729 49463D 353531 585345','iron')
shutters=colours('43 / timber','5D493B 5E4D3E 685448 4D3C2D 514334 624A39 715644','paint')
pearl=colours('43 / pale conduits','D4D1C8 CABFAF C2BFBA B6B5A7 B6B1AA','iron')
patina=colours('43 / oxidised','4B4D4A 414343 4E4843 43474B 38362B','iron')
coloursash=colours('43 / bottle panes','4B5050 4A4D44 353F41 404142 46423B 434746 4E4A3A 4D5454 5B5D58 333F3D 344242 393C39 4A4F50','window')
inside=colours('43 / glimpses','8E806A 504F4F 4B453A 3D3E3D 35433B 4C524B 515553','fabric')
bluegreen=m('43 / pantry','43685E','window')
vapor=m('43 / manganese','443930','stone.oat')
bronce=m('43 / thumbnail moulding','534530','metal')
edgecap=m('43 / shadow bed','574C3F','stone.oat')
conduit=m('43 / drain','B7BAB7','iron')
repoint=m('43 / grey repair','9A8D79','brick.oat.mortar')
PLINTH=67.25
def spare(spans,start,end):
    return [(x,X) for a,b in spans for x,X in ((a,min(b,start)),(max(a,end),b)) if X-x>.0002]
def cells(w,z,Z,gaps):
    """Uninterrupted horizontally through the window heads and sills."""
    levels=sorted(set([z,Z]+[zz for a,b,l,u in gaps for zz in (l,u) if z<zz<Z]))
    for l,u in zip(levels,levels[1:]):
        spans=[(0.,w)]
        for x,X,c,C in gaps:
            if C>l and c<u:spans=spare(spans,x,X)
        for a,b in spans:
            if u-l>.0002:yield a,b,l,u
def unit(x,X,z,Z,r,colour,b=.0,wear=.0031):
    # variable chamfer, open lime joints, occasional snub or broken arris
    if min(X-x,Z-z)<.008:return
    y=b-r.uniform(.0027,.0068)
    n=r.uniform(.27,1.044)*wear
    n=min(n,.24*(Z-z),.24*(X-x))
    a=r.uniform(2.5,6.1)*n if r.random()<.12 else n*.51
    if X-x<a*3:a=n*.6
    v=[(x,b+.006,z),(X,b+.006,z),(X,b+.006,Z),(x,b+.006,Z),
       (x+n,y,z+n),(X-n,y,z+n),(X-n,y,Z-n),(x+a,y,Z-n)]
    mesh(v,[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],colour)
def bricks(w,lo,hi,gaps,r,pal=facebrick,y=.0,phase=.0,weather=False):
    if hi-lo<.011:return
    p=.076
    start=round(70.06/p)*p
    k=floor((lo-start)/p)-1
    while start+k*p<hi:
        z=max(lo,start+k*p+.004);Z=min(hi,start+(k+1)*p-.004)
        k+=1
        if Z-z<.011:continue
        level=(z+Z)/2
        spans=[(0.,w)]
        for a,b,l,u in gaps:
            if Z>l and z<u:spans=spare(spans,a,b)
        pitch=.228
        if k%9==4 and weather:pitch=.115
        off=(.114*(k%2)+phase)%pitch
        for u,U in spans:
            x=floor((u-off)/pitch)*pitch+off
            while x<U:
                X=x+pitch
                a=max(x+.0043,u+.0018);b=min(X-.0041,U-.0018)
                if b-a>.015:
                    wet=weather and (sin(x*1.31+level*.34)+.81*sin(x*.597-level*2.29)+.93*sin(.761*x+level*3.94))>1.69+r.random()*2.04
                    val=r.random()
                    tones=salts if wet else plums if val<.093 else pales if val>.902 else pal
                    if weather and r.random()<.019:tones=plums
                    unit(a,b,z+r.uniform(-.0013,.0012),Z+r.uniform(-.0014,.0011),r,r.choice(tones),y)
                x=X
def wall(w,z,Z,gaps,r,phys=None,base=None,pal=facebrick,y=0.,deep=.273,weather=False,back=None):
    # Dress a facade once across all apertures. Holes can meet a floor.
    if w<.003 or Z<=z:return
    core=base or r.choice(bond[:4])
    lo=Z if phys is None else min(Z,phys)
    if phys is not None:
        for a,b,l,u in cells(w,z,lo,gaps):
            bar((a+b)/2,y+deep/2,(l+u)/2,b-a,deep,u-l,back or r.choice(lime[1:4]))
        bricks(w,z,lo,gaps,r,pal,y,r.uniform(0,.219),weather)
    for a,b,l,u in cells(w,z if phys is None else lo,Z,gaps):
        bar((a+b)/2,y+deep/2,(l+u)/2,b-a,deep,u-l,core)
def piece(a,b,y,Y,z,Z,material,r,bevel=.009):
    """Clipped stone nose and shallow wear along the front arrises."""
    if min(b-a,Y-y,Z-z)<.002:return
    if min(b-a,Z-z)<.024 or bevel<=.0001:
        return bar((a+b)/2,(y+Y)/2,(z+Z)/2,b-a,Y-y,Z-z,material)
    c=min(bevel*r.uniform(.87,1.22),(b-a)*.15,(Z-z)*.19,(Y-y)*.55)
    d=c*r.uniform(.84,1.15);u=y+c
    v=[(a,u,z),(b,u,z),(b,u,Z),(a,u,Z),(a+c,y,z+c),(b-d,y,z+c),(b-c,y,Z-d),(a+d,y,Z-c),
       (a,Y,z),(b,Y,z),(b,Y,Z),(a,Y,Z)]
    mesh(v,[(4,5,6,7),(8,11,10,9)]+[(i,(i+1)%4,4+(i+1)%4,4+i)for i in range(4)]+
         [(8+i,8+(i+1)%4,(i+1)%4,i)for i in range(4)],material)
def course_stone(x,X,b,z,h,r,tones=stock,width=.827,back=.09,bevel=.009):
    n=max(1,round((X-x)/width))
    if X-x<.012:return
    box((x+X)*.5,(back+b)*.5+.013,z+h*.5,X-x,back-b-.022,h-.011,edgecap)
    ends=[x]+[x+(X-x)*(i+r.uniform(-.117,.126))/n for i in range(1,n)]+[X]
    for a,d in zip(ends,ends[1:]):
        piece(a+.0019,d-.0019,b+r.uniform(-.003,.003),back,z,z+h+r.uniform(-.002,.002),r.choice(tones),r,bevel)
def cornice(w,z,r,scale=1.,reach=.012,tones=stock):
    for dz,y,h in [(0.,-.056,.062),(.062,-.111,.093),(.155,-.14,.063)]:
        course_stone(-reach,w+reach,y*scale,z+dz*scale,h*scale,r,tones)
def rain(x,z,Z,r,y=-.112,paint=conduit,w=.043,head=True):
    if z<71.1:
        X,Y,_=kit._stack[-1]@Vector((x,y,0.))
        ground=floor_z(X,Y)
        if abs(z-ground)<1.6:
            # Tie a cast shoe to the same ground sample as the pipe.
            # Keep the separate upper run over the projecting bay.
            z=ground+.052
            cyl(x,y,ground+.035,w+.029,.161,zincdark,14)
            cyl(x,y,ground+.069,w+.041,.029,strap,14)
            box(x,y,ground-.009,w*4.62,w*4.42,.056,ash[1])
    cyl(x,y,(z+Z)/2,w,Z-z,paint,14)
    n=max(1,round((Z-z)/1.785))
    for j in range(n+1):
        h=z+.102+(Z-z-.263)*j/n
        cyl(x,y,h,w+.009,.068,paint,14)
        cyl(x,y,h+.024,w+.012,.014,r.choice(patina),14)
        box(x,.5*y,h,.154,-y+.017,.031,paint)
    if head:
        box(x,y,Z,.271,.213,.23,paint)
        box(x,y,Z+.087,.367,.254,.078,paint)
        box(x,y,Z+.15,.454,.314,.069,paint)
        box(x,y-.164,Z+.137,.393,.014,.023,r.choice(patina))
    cyl(x,y,z+.075,w+.005,.15,r.choice(ash),12)

def hoop(x,y,z,rx,rz,width,deep,material,start=0,stop=tau,N=32):
    v=[];f=[]
    for j in range(N+1):
        a=start+j*(stop-start)/N
        for t in (y-deep*.5,y+deep*.5):
            for rx0 in (0.,width):
                v.append((x+(rx+rx0)*cos(a),t,z+(rz+rx0)*sin(a)))
        if j:
            k=j*4
            f.extend((k-4+a,k-4+b,k+b,k+a)for a,b in [(0,1),(1,3),(3,2),(2,0)])
    mesh(v,f,material)
def fillet(x,y,z,w,h,m0,thin):
    # Narrow lead cames have square section and slight offsets at solder joints.
    a=x-w/2;b=x+w/2;c=z-h/2;d=z+h/2
    bar(x,y,z,w,thin,h,m0)
def pane_light(x,w,z,Z,n,r,style='plain',ledge=.16):
    old=style not in ('new','service','coal','small')
    light=style in ('chapel','round','sealed','stair','high','crest','nave','niche')
    blocked=style=='sealed'
    width=.102 if old else .124
    trim=after if not old else (tooled[1:5]+ash[2:]+ash[4:]) if light else tooled
    sill=after if not old else honey
    y=-.016 if old else -.024
    a=x-w*.5;b=a+w
    H=Z-z
    # Recessed aperture, shadow behind the glazing and sloping ashlar sill.
    recess(x,w,z,Z,ledge+.084,r.choice(ash),void)
    for j,side in enumerate((-1,1)):
        t=x+side*w/2;c=t+side*width*.5
        count=max(1,round(H/(.441 if old else 1.741)))
        for l in range(count):
            h=z+H*l/count
            u=width+(.068 if (l+j)%2 and old else .006)
            point=t+side*(u*.5-.023)
            piece(point-u*.5,point+u*.5,y+r.uniform(-.003,.003),.156,h+.001,h+H/count-.002,
                  r.choice(trim),r,.009)
        bar(t-side*.029,.065,(z+Z)/2,.041,.191,H,r.choice(trim))
        bar(t-side*.044,.094,(z+Z)/2,.028,.162,H,r.choice(ash if old else stock))
    piece(a-width,b+width,y-.009,.172,Z-.023,Z+width*.84,r.choice(trim),r)
    piece(a-width-.029,b+width+.029,y-(.091 if old else .067),.178,z-.125,z+.02,r.choice(sill),r,.014)
    bar(x,.039,z+.052,w,.208,.088,r.choice(sill))
    if style in ('stair','nave','high'):
        course_stone(a-.229,b+.229,-.141,Z+.098,.091,r,tooled,.881,.055)
        for g in (a-.18,b+.18):
            box(g,-.063,Z-.032,.106,.16,.284,r.choice(trim))
    if style in ('small','coal'):
        skin(a+.026,b-.026,z+.086,Z-.037,inside[2] if style=='coal' else window,ledge)
        for j in range(1,round(w/.072) if style=='coal' else 1):
            box(a+j*.072,ledge-.008,(z+Z)*.5,.009,.018,H-.11,shutters[1])
        return
    ys=ledge-.026
    div=[z+.093]
    fs={'new':(), 'service':(.62,), 'nave':(.46,.734), 'round':(.362,.693),
        'chapel':(.47,.744),'sealed':(.36,.677),'stair':(.445,.782),'niche':(.45,.72),
        'crest':(), 'cross':(.64,), 'high':(.683,), 'casement':(.659,),'plain':(.635,)}
    div.extend(z+H*k for k in fs[style]);div.append(Z-.061)
    post=.079 if light else .086 if old else .04
    for i in range(n+1):
        t=a+w*i/n
        if i not in (0,n):
            bar(t,.072,(z+Z)*.5,post,.152,H,r.choice(trim) if old else silver)
            if old:bar(t,-.01,(z+Z)*.5,post*.58,.062,H,r.choice(tooled))
        else:
            bar(t+(.049 if i==0 else -.049),ys-.003,(z+Z)*.5,.031,.06,H-.085,r.choice(mull) if old else silver)
    for h in div[1:-1]:
        if old:
            bar(x,.063,h,w,.169,.091 if light else .074,r.choice(trim))
            bar(x,-.017,h-.007,w+.009,.041,.038,r.choice(trim))
        else:bar(x,.081,h,w,.088,.035,silver)
    colour=r.choice(coloursash+pane+shelf[:3])
    for i in range(n):
        t=a+w*(i+.5)/n
        for j,(h,u) in enumerate(zip(div,div[1:])):
            W=w/n-.083;H0=u-h-.051
            if W<.021 or H0<.022:continue
            centre=(h+u)/2
            panel=colour if r.random()<.76 else r.choice(coloursash)
            if not light and old and j==0 and r.random()<.15:panel=r.choice(shelf[:3])
            if style=='service' and i==0 and j==0:panel=bluegreen
            if blocked:panel=r.choice(ash)
            skin(t-W*.5,t+W*.5,h-.004,u+.004,panel,ledge)
            if blocked:continue
            stock0=r.choice(mull) if old else silver
            for dx in (-.5,.5):bar(t+dx*W,ys,centre,.021 if old else .039,.046,u-h,stock0)
            for dz in (-.5,.5):bar(t,ys,centre+dz*H0,W,.044,.023 if old else .04,stock0)
            if not old:continue
            radius=min(.224,.314*W,.31*H0)
            special=(style=='round' and j==1)
            ns=max(2,round(W/(.119 if light else .139)))
            nh=max(1,round(H0/(.193 if light else .216)))
            tin=.011 if light else .009
            col=r.choice(mull)
            # The middle cames stop at the roundel instead of crossing it.
            for k in range(1,ns):
                dx=(k/ns-.5)*W
                if special and abs(dx)<radius:
                    off=sqrt(radius*radius-dx*dx)
                    for sign in (1,-1):
                        bar(t+dx,ledge-.012,centre+sign*(H0/2+off)*.5,tin,.018,H0/2-off,col)
                else:bar(t+dx,ledge-.012,centre,tin,.018,H0,col)
            for k in range(1,nh):
                dh=(k/nh-.5)*H0
                if special and abs(dh)<radius:
                    off=sqrt(radius*radius-dh*dh)
                    for sign in (1,-1):
                        bar(t+sign*(W/2+off)*.5,ledge-.01,centre+dh,W/2-off,.015,tin,col)
                else:bar(t,ledge-.01,centre+dh,W,.015,tin,col)
            if special:
                hoop(t,ledge-.023,centre,radius-.009,radius-.009,.016,.032,lead,N=25)
    if style=='niche':
        hoop(x,-.046,(z+Z)/2,.516,.532,.096,.136,r.choice(tooled),N=44)
def slots(w,lo,hi,windows,r,*,gaps=(),**kw):
    holes=[(x-d*.5,x+d*.5,z,Z)for x,d,z,Z,*_ in windows]+list(gaps)
    wall(w,lo,hi,holes,r,**kw)
    for x,d,z,Z,n,*q in windows:pane_light(x,d,z,Z,n,r,*q)
def grate(x,z,w,h,r,slots=False):
    piece(x-w/2-.036,x+w/2+.036,-.032,.011,z-h/2-.035,z+h/2+.035,r.choice(stock),r)
    bar(x,-.044,z,w,.034,h,r.choice(ash))
    count=max(3,round(h/(.069 if slots else .035)))
    for i in range(count):bar(x,-.072,z+(i+.5)*h/count-h/2,w-.012,.055,.023 if slots else .012,strap if slots else r.choice(stock))
    if not slots:
        for j in range(1,round(w/.038)):
            bar(x-w/2+j*.038,-.069,z,.011,.051,h,r.choice(stock))
def lamp(x,z,r,down=True):
    box(x,-.083,z,.131,.167,.129,strap)
    with frame(x,-.172,z,0,0,.43 if down else -.493):
        box(0,0,0,.229,.104,.15,zincdark)
        box(0,-.054,0,.198,.01,.116,pearl[1])
        box(0,-.03,.082,.26,.177,.018,patina[2])
def bare(e,lo,hi,r,**kw):
    with frame(*e.place()):wall(e.w,lo,hi,[],r,**kw)
