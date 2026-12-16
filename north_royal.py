"""Royal Fort House. The three principal elevations have distinct orders.
The sloping lawn, corner returns and keyed heads use the same world datum.
See field_notes_t41.txt for the photographs and listing. Inferred dimensions.
"""
from north_fabric import *
from north_gothic import cusp

ash=m('Royal Fort / ochre', 'B7A183','stone.ashlar')
porch=m('Royal Fort / door', '37352B','paint')
sash=m('Georgian sashes', 'DDD7C4','paint')
soot=m('Cornice / streaks','847565','stone.soiled')
shell=m('Carved Bath / east','BAA588','stone.bath')
oldpane=colours('Six panes','515655 4F514F 4F5653 454744 3D4141 383E40 4C504E 4C5253','window')
black=m('West shutters','283431','paint')

class Ashlar:
    """Solid elevation punctured by apertures. Limited to non-overlapping
    openings on the same register. Spandrels, reveals and arch barrels
    have depth. Local y into the wall, external face at y=0."""
    def __init__(self,w,z,Z,wall):
        self.w=w;self.z=z;self.Z=Z;self.body=wall
        self.gaps=[]
    def open(self,x,w,z,Z,glass,depth=.193,arch=0.,pointed=0.,trim=None):
        a=x-w*.5;b=x+w*.5
        if a<-.001 or b>self.w+.001 or z<self.z-.001 or Z+arch>self.Z+.001:
            raise ValueError(('Reveal outside wall',x,w,z,Z,arch,self.w,self.z,self.Z))
        self.gaps.append((a,b,z,Z+arch))
        if arch<.001:
            recess(x,w,z,Z,depth,trim or self.body,glass)
            return
        n=20
        arc=[(x-w/2*cos(t),Z+arch*sin(t)*(1.-pointed*abs(cos(t)))) for t in np.linspace(0,pi,n+1)]
        rim=[(a,z),*arc,(b,z)]
        face([(X,depth,h) for X,h in rim[::-1]],glass)
        for (X,h),(Y,H) in zip(rim,rim[1:]+rim[:1]):
            face([(X,0,h),(Y,0,H),(Y,depth,H),(X,depth,h)],trim or self.body)
        for j,((X,h),(Y,H)) in enumerate(zip(arc,arc[1:])):
            verts=[(X,0.,h),(Y,0.,H)]
            if j+1!=n//2:verts.append((Y,0.,Z+arch))
            if j!=n//2:verts.append((X,0.,Z+arch))
            face(verts,self.body)
    def finish(self):
        cuts=sorted({0,self.w}|{x for a,b,z,Z in self.gaps for x in [a,b]})
        for x,u in zip(cuts,cuts[1:]):
            mid=(x+u)/2
            sub=sorted([(z,Z) for a,b,z,Z in self.gaps if a<mid<b])
            last=self.z
            for z,Z in sub:
                if z<last-.003:raise ValueError(('Overlapping openings',self.w,x,u,z,last))
                skin(x,u,last,z,self.body);last=Z
            skin(x,u,last,self.Z,self.body)

def keys(x,z,w,h,rise=.309,roundtop=False):
    for j in range(5):
        i=j-2;u=i*w/5;L=w/5-.01
        t=rise+(.114 if i==0 else 0)
        if roundtop:
            a=i*.191
            with frame(x+h*sin(a),-.065,z+h*cos(a),0,a):
                box(0,0,t*.48,L*.529,.217 if i==0 else .146,t,lintel)
        else:
            X=x+u
            v=[(X-L/2,z),(X+L/2,z),(X+L*.59+u*.23,z+t),(X-L*.59+u*.23,z+t)]
            y=-.104 if i==0 else -.063
            mesh([(l,Y,k)for Y in (y,.013)for l,k in v],[(0,1,2,3),(1,5,6,2),(3,2,6,7),(0,3,7,4)],shell if i else new)

def georgian(W,x,w,z,Z,n,r,mode='',arch=0,cols=3,side=False):
    """Window with two hung sashes. The attic uses only three over three."""
    top=Z+arch
    W.open(x,w,z,Z,r.choice(oldpane),.21,arch=arch,trim=shell)
    for i in [-1,1]:
        bar(x+.5*i*(w-.065),.148,(Z+z)*.5,.073,.119,Z-z,sash)
    low=Z-(Z-z)*(2/n if n>=4 else .5)
    for u in (z+.041,low,Z-.031):bar(x,.13,u,w,.104,.078 if u==low else .058,sash)
    for j in range(1,cols):
        u=w*(j/cols-.5)
        h=Z+arch*sqrt(1-(2*u/w)**2)
        bar(x+u,.164,(z+h)/2,.023,.044,h-z,sash)
    for j in range(1,n):
        h=z+(Z-z)*j/n
        if abs(h-low)>.01:bar(x,.167,h,w,.049,.022,sash)
    bar(x,-.082,z-.047,w+.191,.32,.123,coping)
    if arch:
        mould(x,.12,Z,w*.5-.063,arch-.062,.066,.106,sash,16)
        mould(x,-.057,Z,w*.5,arch,.134,.175,shell,16)
        if mode!='fan':keys(x,Z,w*.53,arch,.212,True)
    if mode in ('west','ear','cornice','central','fan'):
        for i in [-1,1]:
            bar(x+i*(w/2+.082),-.059,(Z+z)*.5,.167,.147,Z-z+.187,shell)
            bar(x+i*(w/2+.181),-.039,(Z+z)*.5,.039,.122,Z-z+.165,new)
            if mode not in ('west','fan'):
                bar(x+i*(w/2+.148),-.061,Z-.023,.307,.173,.233,lintel)
        if not arch:bar(x,-.051,Z+.051,w+.432,.167,.166,shell)
        if mode=='central':pediment(x,-.128,Z+.316,w+.695,.476,freestone)
        if mode=='cornice':
            for h,d in ((.244,.194),(.348,.346)):bar(x,-.091,Z+h,w+.641,d,.115,lintel)
    if mode=='key':keys(x,Z,w,0.)
    if side:
        for sign in (-1,1):
            a=x+sign*(w*.731+.064)
            bar(a,-.045,(z+Z)/2,.457*w,.134,Z-z,black)
            for j in [-1,1]:
                bar(a,-.116,(z+Z)/2+j*(Z-z)*.231,w*.371,.037,(Z-z)*.408,iron)
def balusters(w,y,z,back=False):
    n=max(1,round(w/.285))
    if back:bar(.5*w,y+.085,z+.467,w,.207,.934,ash)
    for j in range(n):
        x=(j+.5)*w/n
        if j==0 or j==n-1 or j%12==0:
            box(x,y,z+.48,w/n+.043,.376,.832,lintel)
            box(x,y,z+.896,w/n+.092,.432,.128,new)
        else:
            for low,hi,ra,rb in [(.081,.154,.091,.094),(.154,.311,.068,.105),(.311,.594,.105,.042),(.594,.731,.042,.088),(.731,.811,.095,.095)]:
                cyl(x,y,z+(low+hi)*.5,ra,hi-low,shell,9,rb)
    box(w*.5,y,z+.048,w+.107,.394,.111,stain)
    box(w*.5,y,z+.85,w+.093,.435,.134,coping)
def rustication(w,z,Z,holes):
    """Channelled courses return at every opening."""
    n=max(1,round((Z-z)/.359))
    for j in range(n):
        u=z+(j+.5)*(Z-z)/n;last=0
        for x,r,b,h in holes+[(w,0,-999,999)]:
            if u<b-.18 or u>h+.2:continue
            a=x-r
            if a>last:bar((a+last)*.5,-.026,u,a-last,.102,(Z-z)/n-.017,shell)
            last=x+r
def local(x,y):
    c=cos(.4660029);s=sin(.4660029)
    return (x+215)*c+(y-373)*s,(y-373)*c-(x+215)*s

def site(a,b):
    c=cos(.4660029);s=sin(.4660029)
    return -215+a*c-b*s,373+a*s+b*c

def sweep(points,width,material,n=6):
    for a,b in zip(points,points[1:]):
        if dist(a,b)>.0001:beam(a,b,width,material,n)
def scroll(x,y,z,rx,rz,turn,m,rad=.018,loops=1.39,phase=0):
    p=[]
    for f in np.linspace(0,1,25):
        a=phase+tau*f*loops
        p.append((x+turn*rx*(1.-.813*f)*cos(a),y,z+rz*(1.-.813*f)*sin(a)))
    sweep(p,rad,m)
def lantern(x,y,z,side):
    # Six ribs, a hollow neck and scrollwork on the lower standard.
    cyl(x,y,z+.139,.044,2.411,iron,12,.032)
    for h,rad,H in [(-.72,.068,.071),(-.03,.052,.042),(.858,.057,.074),(.958,.084,.127),
                    (1.087,.123,.05),(1.129,.164,.035),(1.583,.274,.05)]:
        cyl(x,y,z+h,rad,H,iron,12)
    cyl(x,y,z+1.354,.157,.447,oldpane[3],6,.253)
    for j in range(6):
        a=j*tau/6
        beam((x+.15*cos(a),y+.15*sin(a),z+1.122),
             (x+.252*cos(a),y+.252*sin(a),z+1.578),.0126,iron)
    cyl(x,y,z+1.651,.274,.135,iron,6,.062)
    cyl(x,y,z+1.711,.067,.049,iron,12)
    sphere(x,y,z+1.794,.032,.032,.082,strap,12,7)
    for sign in (-1,1):
        sweep([(x,y,z+.03),(x,y+sign*.173,z+.159),(x,y+sign*.215,z+.353),
               (x,y+sign*.152,z+.563),(x,y,z+.752)],.014,iron)
        with frame(x,y,z,pi/2):
            scroll(.114*sign,0,.336,.097,.127,sign,iron,.014)
    beam((x,y,z+.056),(x+side*.197,y,z+.121),.017,iron)
    cyl(x+side*.193,y,z+.058,.017,.194,strap,10,.075)
    cyl(x+side*.193,y,z+.142,.078,.027,iron,12)
    cyl(x+side*.193,y,z+.155,.061,.003,dark,14)
def entry(W,x):
    z=78.844;h=81.207;w=1.628
    W.open(x,w,z,h,porch,.276,arch=.788)
    for u in [-1,1]:
        for j in range(3):
            v=z+.347+.783*j;X=x+u*.38
            bar(X,.183,v,.664,.091,.629,oak)
            bar(X,.132,v,.544,.05,.517,porch)
        column(x+u*1.029,-.233,z,3.079,.199,freestone)
        for a in (1,-1):
            beam((x+u*1.029+.171*a,-.474,z+2.791),(x+u*1.029+.171*a,-.386,z+2.791),.101,shell,14)
        sphere(x+u*.112,.051,z+1.048,.046,.053,.057,brass)
        for side in (-1,1):
            scroll(x+u*1.029+side*.171,-.481,z+2.791,.094,.097,side,lintel,.015)
        for j in range(3):
            H=z+.347+.783*j;X=x+u*.38
            for side in (-1,1):
                bar(X+side*.284,.089,H,.024,.029,.561,oak)
                bar(X,.089,H+side*.271,.539,.027,.021,oak)
        for j in range(16):
            a=j*tau/16
            beam((x+u*1.029+.165*cos(a),-.233+.165*sin(a),z+.34),
                 (x+u*1.029+.144*cos(a),-.233+.144*sin(a),z+2.693),.042,shell,7,.032)
    arch_fill(x,.151,h,w*.485,.758,oldpane[2],22)
    for j in range(1,8):
        a=j*pi/8
        beam((x,.117,h),(x+cos(a)*w*.495,.117,h+sin(a)*.758),.014,iron,5)
    mould(x,-.082,h,.818,.789,.096,.261,shell)
    bar(x,-.17,82.012,2.752,.664,.216,lintel)
    bar(x,-.249,82.141,2.857,.644,.131,shell)
    bar(x,-.272,82.204,2.987,.69,.041,new)
    pediment(x,-.415,82.222,2.971,.633,shell)
    for u in (-1,1):
        face([(x+1.485*u,-.414,82.22),(x+1.485*u,.015,82.22),(x,.015,82.857),(x,-.414,82.857)],lintel)
    for i in range(16):box(x+(i-7.5)*.166,-.56,82.101,.118,.118,.112,lintel)
    bar(x,-.552,78.389,3.735,1.268,.798,soot)
    for j in range(4):
        for side in (-1,1):
            bar(x+.916*side,-1.533-j*.314,78.666-j*.151,1.827,.062,.071,coping)
            bar(x+.916*side,-1.542-j*.314,78.609-j*.151,1.819,.037,.034,soot)
    bar(x,-.631,78.769,3.9,1.337,.146,tread)
    for j in range(4):box(x,-1.343-j*.314,78.698-j*.151-.43,3.662,.376,.86,tread)
    for s in [-1,1]:
        xx=x+s*1.812
        for y,h in [(-.084,78.821),(-1.089,78.839),(-2.296,78.244)]:
            cyl(xx,y,h+.471,.033,1.079,iron,8)
            sphere(xx,y,h+1.063,.064,.062,.081,iron)
        beam((xx,-.038,79.837),(xx,-1.094,79.839),.031,iron)
        beam((xx,-1.094,79.839),(xx,-2.373,79.241),.031,iron)
        for j in range(16):
            d=.162+j*.148
            cyl(xx,-d,79.207-.506*max(0,d-1.095),.014,1.216,iron,6)
        lantern(xx,-1.074,79.839,s)
        with frame(xx,-2.361,79.201,pi/2):
            scroll(-.066,0,-.074,.116,.143,-1,iron,.022,1.34,1.57)
            for d in (.276,.568,.86,1.152,1.449,1.752,2.048):
                scroll(d,0,.402-min(0.,d-1.25)*-.49,.069,.112,1,iron,.011,1.16)
                scroll(d+.14,0,.402+min(0.,d-1.25)*.49,.069,.112,-1,iron,.011,1.16)
def portico(W,x,r):
    # Venetian group above the glazed French doors.
    georgian(W,x,1.491,83.485,85.342,4,r,'fan',.689)
    for s in [-1,1]:
        georgian(W,x+s*1.292,.633,83.485,85.324,4,r,'',0,1)
        bar(x+s*1.261,-.116,85.371,1.136,.324,.163,lintel)
        bar(x+s*.875,-.145,84.37,.177,.307,1.908,shell)
    keys(x,85.344,.74,.713,.195,True)
    georgian(W,x,1.63,78.48,81.145,3,r,'ear')
    for s in [-1,1]:
        for j in range(5):bar(x+s*.963,-.165-.026*j,81.239+.068*j,.129+.022*j,.179,.071,lintel)
    pediment(x,-.278,81.626,2.514,.54,lintel)
    for a in np.linspace(0,pi,9):
        sphere(x+.146*cos(a),-.268,81.674+.143*sin(a),.069,.063,.082,new,7,4)
    from triangle_joinery import here
    h=78.482-here(x,-.397)
    steps(x,78.482,2.211,h,max(1,round(h/.152)),.481)
    for u in (-1,1):
        scroll(x+u*.944,-.29,81.356,.154,.204,u,shell,.024)
        scroll(x+u*.329,-.395,81.824,.221,.118,u,new,.029)
    for i in range(7):
        angle=pi*(.17+i*.11)
        beam((x,-.39,81.687),(x+.265*cos(angle),-.392,81.691+.246*sin(angle)),.024,lintel,8,.063)
def villa(k,w,z,e,r):
    W=Ashlar(w,z,e,ash)
    if k in (4,6,8): # North
        n=3 if k==6 else 2
        for j in range(n):
            x=(j+.5)*w/n
            if k==6 and j==1:entry(W,x)
            else:georgian(W,x,1.413,78.969,81.112,4,r)
            georgian(W,x,1.371,83.346,85.376 if k==6 else 86.027,4,r,'',.656 if k==6 else 0)
            georgian(W,x,1.326,87.355,88.627,2,r,'key' if k==6 else '')
        if k==6:
            for x in [w/6,w/2,w*5/6]:
                for s in [-1,1]:bar(x+s*1.016,-.043,85.351,.705,.113,.119,lintel)
    elif k==9: # Western order
        holes=[]
        for j,x in enumerate(np.linspace(1.757,w-1.757,5)):
            inner=0<j<4
            georgian(W,x,1.54,78.788,81.341,5,r,'west' if inner else '',0,3,not inner)
            georgian(W,x,1.416,83.294,85.761,4,r,'central' if inner else 'cornice')
            georgian(W,x,1.426,87.372,88.555,2,r,'ear' if inner else '')
            if inner:
                arch_fill(x,-.042,81.391,.909,.813,stain,16)
                mould(x,-.118,81.391,.909,.813,.191,.273,lintel)
                for s in [-1,1]:bar(x+s*.994,-.139,80.062,.191,.26,2.631,lintel)
                keys(x,81.393,.728,.788,.259,True)
            holes.append((x,1.106 if inner else .787,78.577,82.516))
        rustication(w,78.608,82.411,holes)
        pediment(w/2,-.291,89.941,9.825,2.068,shell)
        with frame(w*.5,-.368,0):
            cusp(0,0,90.517,.377,.086,new)
            import fort_house
            fort_house.tympanum()
            for side in [-1,1]:
                for j in range(7):
                    sphere(side*(.611+j*.412),.006,90.671-j*.069,.317,.072,.142,new,9,5)
                bar(side*4.696,.223,89.876,.281,.467,.255,lintel)
    elif k in (10,14):
        portico(W,w/2,r)
        georgian(W,w/2,1.438,87.358,88.64,2,r)
    elif k in (11,12,13):
        x=w/2
        georgian(W,x,1.53,78.919,81.147,4,r,'',.753)
        for s in [-1,1]:bar(x+s*.897,-.084,80.072,.204,.239,2.31,shell)
        rustication(w,78.624,82.557,[(x,.943,78.732,82.107)])
        georgian(W,x,1.469,83.34,85.908,4,r,'key')
        georgian(W,x,1.434,87.316,88.578,2,r,'key')
    W.finish()
    if k==1:return
    for h,H,d in [(78.421,.454,.212),(78.667,.079,.271),(82.669,.177,.249),(83.274,.124,.249),(89.257,.201,.311),(89.553,.158,.599),(89.714,.178,.683)]:
        if h>z:bar(w/2,-d*.264,h,w+.099,d,H,soot if h in (78.421,89.257) else lintel)
    if w>1.2:dentils(w,-.179,89.401,shell,.311,.344,.166)
    if k in (6,11,12,13):balusters(w,.061,89.778,k==6)
    elif k==9:
        for x in (0.,w-3.384):
            with frame(x,0,0):balusters(3.384,.074,89.786,False)
        box(w/2,.102,89.824,w-6.76,.291,.297,ash)
    else:
        bar(w/2,.088,90.149,w+.057,.372,.865,ash)
        box(w/2,.074,90.551,w+.098,.481,.109,coping)
    if k in (4,8,10,14):pipe(.144 if k in (8,14) else w-.141,78.067,89.278,.057,lead)
def ornaments():
    for x in (-17.81,-3.094):
        for y in (-4.61,4.612):
            chimney(x,y,90.412,1.207,.775,2.881,ash,3,pi*.5)
    chimney(14.,2.75,87.897,2.199,.664,3.266,shell,5,pi*.5)
    chimney(6.724,-3.42,87.052,1.768,.652,2.846,freestone,4,pi*.5)
    import fort_house
    fort_house.approach()
    # Period lanterns and a discreet visitor panel at the approach.
    with frame(-4.207,10.163,78.266,pi):
        for s in [-.733,.733]:box(s,0,.491,.046,.046,1.237,strap)
        box(0,0,.941,1.614,.092,.853,white)
        bar(0,-.061,1.269,1.614,.032,.202,shop[1])
        label('Royal Fort House',0,-.069,1.034,.206,iron,0,1.41,'Sans')
        label('UNIVERSITY OF BRISTOL',0,-.09,1.272,.071,white,0,1.417,'Sans')
