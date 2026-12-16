"""The former Museum and Library, Queen's Road. Historic England 1218162.
Stone and brick courses in metre units. All vaults use two circles with
their centres on the springing line. z is ODN throughout this assembly.
"""
from lecture_fabric import *
from brown_axis import W,D
import brown_axis as ref
CAP=55.812
BAND=58.429
BELT=59.521
COVE=65.353
TOP=66.244
POD=52.092
LIP=50.984
CP=12.604
FP=3.488
SP=3.397
UP=3.391
WC=15.919
OC=56.357
FLOOR=53.422
UNI='10  /  Triangle'
PRE="97655812 · Old City Museum / "
def batch(part):setgroup(UNI,PRE+part)
toast=colours('Library / yellow brick','CF9570 D29D78 CDA07F C39879 D9A180 CE9667 C9956F CA986C D5A77E C29972 C79271 D6A684 CD9879 D8A37B D5A886 C18E6D','stone.split')
pinks=colours('Library / lost headers','BA775F BE785A C67D5C B3765E B27A59','stone.split')
dol=colours('Library / limestone','D7C09B D1B695 C9B18C D7C39D C9B593 D6C3A2 C7B18A CFBB95 C3AF91 D4BC94 CFBA9D D8C19A D4BE97 DBCAA9','stone.portland')
buff=colours('Library / repaired limestone','D6C9AA E4D7B6 D8CAA6 D7C4A2 CEBC96 DBCCAD','stone.portland')
faint=colours('Library / drab brown beds','B39C7F B2A188 B39F81 AF9F81 B5A182 C1AE91 B09A77','stone.soiled')
damp=colours('Library / runnels','9D8D72 908266 9D8664 A69170 9F9478 877C67 8E8368','stone.soiled')
cast=colours('Library / carving','D1BFA1 D8C698 C4B08E CEB58E C8B08C C6B397','stone.bath')
mortar=m('Library / buff pointing','BDA485','stone.portland')
mosaic=m('Library / old pointing','9A886D','stone.soiled')
gum=m('Library / drip lip','716555','stone.soiled')
slateiron=m('Library / drip edge','5C5C52','iron')
bluegrey=m('Library / aged paint','49504B','paint')
pepper=m('Library / charcoal joints','272522','iron')
oldglass=colours('Library / shaded panes','43494B 444548 434646 454949 444748 3F444A 393F41 353D3F 414441','glass')
frontglass=colours('Library / southern sky','4D585B 424C50 425255 445358 515A5F 505D5D 495354','glass')
louvre=colours('Library / woven blinds','62605A 54504B 5A574D 5A5A4D','paint')
brass0=m('Library / lettering','DAAF70','metal')
gold0=m('Library / gilding','F6D496','paint')
awning=m('Library / canopy','37393B','matte')
fern=m('Library / olive tub','333935','paint')
def ashface(a,b,y,z,Z,r,measures=.307,ma=dol,smudges=(),support=True):
    """Courses continue across structural changes. Darkening follows vertical
    drip paths interrupted by new face stones; it does not tile per column.
    """
    if b-a<.024 or Z-z<.023:return
    if support:skin(a,b,z,Z,mosaic,y+.005)
    n=max(1,round((Z-z)/measures))
    for j in range(n):
        lo=z+(Z-z)*j/n;hi=z+(Z-z)*(j+1)/n
        a1=a
        while a1<b-.018:
            w=r.uniform(.363,.99) if r.random()>.125 else r.uniform(.188,.423)
            if a1+w+.146>b:w=b-a1
            wet=0.
            for x,weight,wide in smudges:
                wet+=weight*math.exp(-((a1+w*.5-x)/wide)**2)*math.exp(-(Z-hi)*.9)
            pick=damp if r.random()<wet else (buff if r.random()<.055 else ma)
            split(a1+.003,a1+w-.003,y,lo+.003,hi-.003,r.uniform(.004,.013),r.choice(pick),r)
            a1+=w
def curve(x,t,s,tall):
    # Height above the springer at lateral distance x for a ring of width t.
    rr=(s*s+tall*tall)/(2*s)
    return math.sqrt(max(0.,(rr+t)**2-(abs(x)+rr-s)**2))
def point(s,h,t,a):
    rr=(s*s+h*h)/(2*s)
    k=math.acos((rr-s)/(rr+t))
    return (rr+t)*cos(a*k)-(rr-s),(rr+t)*sin(a*k)
def cutout(s,h,rise):
    rr=(s*s+h*h)/(2*s)
    return max(0.,math.sqrt(max(0.,rr*rr-rise*rise))-rr+s)
def extrude(v,y,back,ma):
    # v in counter-clockwise x,z order.
    n=len(v)
    q=[(x,a,z) for a in (y,back) for x,z in v]
    mesh(q,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+
         [(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],ma)
def arch(x,y,z,s,h,start,end,d,palette,r,n=12):
    for sign in (-1,1):
        for i in range(n):
            a=(i+.0015)/n;b=(i+.9985)/n
            path=[]
            for t,k in ((start,a),(end,a),(end,b),(start,b)):
                u,v=point(s,h,t,k)
                path.append((x+sign*u,z+v))
            extrude(path if sign>0 else path[::-1],y-r.uniform(.001,.0046),y+d,r.choice(palette))
def crown(x,y,z,s,h,ma):
    v=[(x,y,z)]+[(x+sign*u,y,z+v) for sign in (1,-1)
         for u,v in (point(s,h,0.,k/28.) for k in (range(29)if sign>0 else range(27,-1,-1)))]
    mesh(v,[(0,i,i+1)for i in range(1,len(v)-1)],ma)
def spandrels(a,b,y,z,Z,opens,d,ma):
    # Masonry wedge covers the whole depth over an actual opening. Do not
    # close the three middle bays of the ground-floor arcade with a plane.
    last=a
    for x,s,h in sorted(opens):
        if x-s>last+.001:box((x-s+last)*.5,y+d*.5,(z+Z)*.5,x-s-last,d,Z-z,ma)
        for sign in (-1,1):
            for i in range(18):
                edge=[]
                for k in (i,i+1):
                    u,v=point(s,h,0.,k/18.)
                    edge.append((x+sign*u,z+v))
                p,q=sorted(edge)
                extrude([p,q,(q[0],Z),(p[0],Z)],y,y+d,ma)
        last=x+s
    if b>last+.001:box((last+b)*.5,y+d*.5,(z+Z)*.5,b-last,d,Z-z,ma)
def gaps(a,b,holes):
    first=a
    for left,right in sorted(holes):
        if first<left and left>a:yield first,min(left,b)
        first=max(first,right)
        if first>=b:return
    if first<b:yield first,b
def bricks(a,b,y,z,Z,opens,r,base=None):
    """West and front brickwork. Alternate bed offset across all bays.
    Each stretcher is fitted inside both shoulders of its arch.
    """
    n=max(1,round((Z-z)/.0782))
    for i in range(n):
        lo=z+(Z-z)*i/n;hi=lo+(Z-z)/n
        exclude=[]
        for x,s,h,ring in opens:
            t=lo-(z if base is None else base)
            rr=(s*s+h*h)/(2*s)
            rem=math.sqrt(max(0.,(rr+ring)**2-max(.0,t)**2))-rr+s
            if rem>.001:exclude.append((x-rem,x+rem))
        col=toast
        step=.226 if i%7 else .114
        x0=a-step*(.52 if i%2 else .031)
        for loX,hiX in gaps(a,b,exclude):
            u=loX
            while u<hiX-.0001:
                v=min(hiX,x0+(math.floor((u-x0)/step+1e-6)+1)*step)
                if v-u>.026:
                    if i%7==0 and r.random()<.291:ma=r.choice(pinks)
                    elif r.random()<.033:ma=r.choice(pinks)
                    else:ma=r.choice(col)
                    bar((u+v)*.5,y+r.uniform(-.0014,.0014),(lo+hi)*.5,v-u-.008,.014,hi-lo-.008,ma)
                u=v
def dentil_frieze(w,r):
    # A fine band of pyramids runs beneath the hollow cove. Width and
    # joints are independent of the bay spacing.
    for i in range(round(w/.225)):
        x=(i+.5)*w/round(w/.225)
        v=[(x+a,-.06,COVE-.167+z)for a,z in [(-.089,-.074),(.089,-.074),(.089,.074),(-.089,.074)]]
        mesh(v+[(x,-.143,COVE-.16)],[(i,(i+1)%4,4)for i in range(4)],r.choice(faint))
    for lo,hi,Y,depth,ma in [
        (-.273,-.059,.014,.157,dol),(-.067,.004,-.042,.158,damp),
        (.0,.123,-.061,.238,faint),(.119,.266,-.102,.314,dol),
        (.252,.32,-.161,.357,faint),(.318,.391,-.204,.392,damp),
        (.373,.469,-.114,.626,faint),(.45,.514,-.143,.639,dol),
        (.496,.819,.057,.741,faint),(.81,TOP-COVE,.041,.868,damp)]:
        n=round(w/r.uniform(.658,.921))
        for j in range(n):
            bar((j+.5)*w/n,Y,COVE+(lo+hi)*.5,w/n-.0039,depth,hi-lo,r.choice(ma))
    for j in (0.,w):box(j,.04,TOP+.037,.778,.849,.089,r.choice(faint))
def coat(a,z,s,ma):
    v=[(-.372,.441),(-.153,.38),(.0,.426),(.166,.369),(.359,.443),(.358,-.101),
       (.303,-.233),(.193,-.353),(.0,-.456),(-.206,-.347),(-.333,-.231),(-.379,-.116)][::-1]
    extrude([(a+x*s,z+h*s)for x,h in v],-.266,-.151,ma)
def belt(w,count,r):
    box(w*.5,.283,(BELT+BAND)*.5,w,.843,BELT-BAND,mosaic)
    for h,d,t,mm in [(BAND,.251,.119,faint),(BAND+.113,.359,.114,dol),
                    (BELT-.194,.338,.123,dol),(BELT-.114,.395,.068,damp),(BELT-.06,.438,.074,faint)]:
        n=round(w/.726)
        for j in range(n):
            box((j+.5)*w/n,-d*.41,h,w/n-.003,d,t,r.choice(mm))
    pitch=w/count
    z=(BAND+BELT)*.5-.031
    for j in range(count):
        x=(j+.5)*pitch
        bar(x,-.142,z,pitch-.004,.091,.725,r.choice(dol))
        bar(x,-.197,z,pitch-.064,.031,.658,r.choice(faint if r.random()<.44 else dol))
        coat(x,z,pitch*.91,r.choice(dol))
        if j%5==2:
            # Carved civic panels: stepped walls under three crenellated towers.
            for k in (-1,0,1):
                p=x+k*.109
                t=z+.017+(.069 if k==0 else 0)
                bar(p,-.278,t,.078,.043,.203,r.choice(cast))
                bar(p,-.291,t+.109,.102,.045,.044,r.choice(cast))
                for s in (-1,1):bar(p+.036*s,-.297,t+.143,.024,.037,.035,faint[2])
            for ty in (-.116,-.151):
                for k in range(5):
                    a=x+(k-2)*.034
                    beam((a,-.287,z+ty+.009*cos(3*k)),(a+.034,-.287,z+ty+.009*cos(3*(k+1))),.013,r.choice(cast),5)

from brown_carving import acanthus as leaf,volute
def capital(x,y,H,r,factor=1.,heavy=False):
    w=factor
    with frame(x,y,H):
        for t,R,Q,b,ma in ((-.711,.336,.346,.048,faint),(-.661,.353,.362,.059,dol),
                            (-.604,.331,.397,.471,cast),(-.251,.389,.492,.158,dol)):
            cyl(0,0,(t+b*.5)*w,R*w,b*w,r.choice(ma),36,Q*w)
        n=12 if heavy else 10
        for half in (0,1):
            for i in range(n):
                a=(i+.47*half)*tau/n
                d=w*(.374-.021*half)
                leaf(d*sin(a),-d*cos(a),w*(-.483-.152*half),a,w*.284,w*(.312 if half else .358),r.choice(cast))
        for j in range(4):
            # Acanthus and small paired volutes below the abacus.
            a=j*pi/2+pi/4
            with frame(sin(a)*.373*w,-cos(a)*.373*w,-.372*w,a):
                for sign in [-1,1]:
                    x0=.074*w*sign
                    shades=[r.choice(cast)for _ in range(13)]
                    volute(x0,sign,w,shades[2])
                    beam((x0,-.01*w,.13*w),(x0,-.134*w,.13*w),.066*w,shades[5],20,.054*w)
                    sphere(x0,-.144*w,.139*w,.032*w,.035*w,.034*w,r.choice(faint),14,8)
                leaf(0.,-.039*w,-.113*w,0,w*.215,w*.227,r.choice(cast))
        for u,z,t,ma in ((.864,-.118,.084,faint),(.925,-.073,.053,dol),(.956,-.025,.043,faint)):
            box(0,0,z*w,u*w,u*w,t*w,r.choice(ma))
def pier(x,y,z,r,kind='round'):
    fac=1.086 if kind=='corner' else 1.057 if kind=='oct' else 1.014
    g=z
    # Top of the square pedestal is common even on the steep return.
    feet=53.337 if kind!='front' else 53.512
    n=8 if kind=='corner' else 42
    with frame(x,y,0.):
        box(0,0,(g+feet)*.5,.748*fac,.784*fac,feet-g,mosaic)
        for j,(p,dx) in enumerate(((0.,.812),(.185,.804),(.38,.751))):
            a=feet-.48+p
            box(0,0,a,.758*fac,.818*fac,.204 if j==0 else .193,r.choice(faint if j==0 else dol))
        if feet-g>.707:
            ashface(-.382*fac,.382*fac,-.418*fac,g,feet-.579,r,.326,faint)
        with frame(0,0,0,pi/8 if n==8 else .021):
            for z0,d,ra,rb,ma in [(-.04,.062,.465,.459,faint),(.022,.059,.451,.417,dol),
                                  (.081,.077,.421,.377,dol),(.157,.052,.356,.322,faint),
                                  (.204,.048,.347,.338,dol)]:
                cyl(0,0,feet+z0+d*.5,fac*ra,d,r.choice(ma),n,fac*rb)
            b=feet+.25;t=CAP-.702*fac
            for j in range(3):
                lo=b+(t-b)*j/3
                hi=b+(t-b)*(j+1)/3
                cyl(0,0,(lo+hi)*.5,.336*fac,hi-lo-.002,r.choice(faint if j==0 and kind=='oct'else dol),n)
                if j:cyl(0,0,lo,.332*fac,.016,mosaic,n)
            if n==8:
                for k in range(8):
                    a=k*pi/4
                    cyl(sin(a)*.303*fac,-cos(a)*.303*fac,(b+t)*.5,.027,t-b,r.choice(dol),7)
        capital(.0,.0,CAP,r,fac,kind=='corner')
def ribbon(x,y,b,t,s,r,pal=dol):
    n=max(1,round((t-b)/.477))
    h=(t-b)/n
    for j in range(n):
        cyl(x,y,b+(j+.5)*h,s,h-.002,r.choice(pal),12)
    for z,rad,h,top in ((b+.085,1.47,.17,1.19),(b+.197,1.22,.054,1.),
                         (t-.076,1.02,.049,1.21),(t+.017,1.12,.145,1.49)):
        cyl(x,y,z,rad*s,h,r.choice(cast),12,top*s)
    for j in range(5):
        a=j*tau/5
        leaf(x+s*sin(a),y-s*cos(a),t-.067,a,s*1.2,s*1.63,r.choice(cast))
    box(x,y,t+.113,3.126*s,3.126*s,.047,r.choice(dol))
