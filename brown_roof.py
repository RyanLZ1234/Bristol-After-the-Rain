"""The post-war cover on the old museum. Hip intersections are defined by
the two EA ridges and a single physical slope. North-east service roof
observations are less clear than the two large roof planes.
"""
from brown_lane import *
from road_skin import clip
from paving_stone import clean,metric
A=7.135
B=5.535
U=2*A
V=2*B
SLOPE=.555
Z=65.311
WEST=Z+A*SLOPE
SOUTH=Z+B*SLOPE
shale=colours('Library / laid slates','56575C 55565A 5A5B61 5D5C5F 57575A 595960 5A585B 565759 535356 5B5856','roof.laid')
edges=colours('Library / damp cuts','3D423D 484743 44433F 404542 4B4B47 46494C 484946','roof.laid')
mended=colours('Library / reslated','484D55 505461 555760 494E54 424651','roof.laid')
leads=colours('Library / lead wings','686865 787873 606264 696C6B 686962 5D625F 77766E','metal')
roofgrit=colours('Library / grit felt','6B6A66 666561 5E5F5D 666662 66676C','concrete')
returns=colours('Library / rear red','AB7652 B47A53 A2694A B07855 AD7457 B77650 B87854 986748 955E46 AB7050','stone.split')
brick0=m('Library / return brick','986651','brick')
claylead=m('Library / green gutter','69695C','metal')

def slope(x,y):
    return Z+SLOPE*max(min(x,U-x,y,D-y),min(x,W-x,y,V-y))

def face_panel(r,p,offset,ux,uy):
    """Project individual slates along the eaves and stop them at a hip,
    valley or ridge. Every boundary segment has the same height on the
    adjacent plane to avoid a crack through to the sky.
    """
    def local(x,y):
        return (x-offset[0])*ux+(y-offset[1])*uy,(y-offset[1])*ux-(x-offset[0])*uy
    def world(u,v,extra=0.):
        return offset[0]+u*ux-v*uy,offset[1]+v*ux+u*uy,Z+v*SLOPE+extra
    poly=clean([local(x,y)for x,y in p])
    face([world(u,v)for u,v in poly],slateiron)
    mender=random.Random(int(15293+91*offset[0]+57*offset[1]))
    y0=0.
    upper=max(v for u,v in poly)
    height=upper/round(upper/.186)
    j=0
    while y0<upper-.0001:
        y1=y0+height
        q=clip(poly,(0.,1.,-y0-.0018))
        if q:q=clip(q,(0.,-1.,y1-.0002))
        if len(q)>2:
            w=.273
            a=min(x for x,y in q)
            b=max(x for x,y in q)
            u=math.floor(a/w)*w-(.5 if j%2 else 0.)*w
            while u<b:
                v=u+w
                cell=clip(q,(1.,.0,-u-.0019))
                if cell:cell=clean(clip(cell,(-1.,0.,v-.0019)),.0005)
                if len(cell)>=3 and metric(cell)>.00016:
                    ma=r.choice(shale)
                    rise=r.uniform(.013,.019)
                    x,y,z=world((u+v)*.5,(y0+y1)*.5)
                    # Drift accumulates next to the valley and sheltered
                    # eaves, with a few cooler repairs under the service box.
                    cut=abs(x-U-y+V)*.7071 if x>U-B-.256 and y>V-B-.244 else 20.
                    if min(y0*1.23,cut)<.135+mender.random()**3*.587:
                        ma=mender.choice(edges)
                    elif ((x-10.2)**2+(y-14.2)**2<1.84 or
                          (x-16.98)**2+(y-3.28)**2<.621 or
                          (x-4.32)**2+(y-9.73)**2<.738)and mender.random()<.891:
                        ma=mender.choice(mended)
                    curl=mender.uniform(-.0028,.0028)
                    if mender.random()<.033:rise+=mender.uniform(.003,.008)
                    vs=[world(k,d,rise-(d-y0)*.044+curl*((k-u)/w-.5))for k,d in cell]
                    n=len(vs)
                    vs.extend(world(k,d,-.004) for k,d in cell)
                    mesh(vs,[tuple(range(n))]+[(i,i+n,(i+1)%n+n,(i+1)%n)for i in range(n)],ma)
                u=v
        y0=y1
        j+=1

def hipped(r):
    batch('15 · Joined hipped roofs')
    p=(A,A);q=(A,D-A);a=(U-B,B);b=(W-B,B)
    face_panel(r,[(0,0),(W,0),b,a,p],(0.,0.),1.,0.)
    face_panel(r,[(0,0),p,q,(0,D)],(0.,D),0.,-1.)
    face_panel(r,[(0,D),q,(U,D)],(U,D),-1.,0.)
    face_panel(r,[p,a,(U,V),(U,D),q],(U,0.),.0,1.)
    face_panel(r,[a,b,(W,V),(U,V)],(W,V),-1.,0.)
    face_panel(r,[b,(W,0),(W,V)],(W,0.),0.,1.)
    # Dark roll edges along high and falling ridges and a lead-lined valley.
    for v,t in [(p,(0,0)),(q,(0,D)),(q,(U,D)),(b,(W,0)),(b,(W,V)),(p,q),(a,b)]:
        start=Vector((*v,slope(*v)+.023))
        end=Vector((*t,slope(*t)+.023))
        n=round((end-start).length/.496)
        for k in range(n):
            beam(start.lerp(end,k/n),start.lerp(end,(k+1.004)/n),.094,r.choice(leads),9,.106)
    for s,delta in ((1.,.097),(-1.,-.097)):
        c=(U+delta,V-delta)
        d=(a[0]+delta,a[1]-delta)
        beam((*c,slope(*c)+.013),(*d,slope(*d)+.013),.031,zincgrey,6)
        face([(*p0,slope(*p0)+.031) for p0 in [(U,V),c,d,a]],r.choice(leads))
    # The inner west eave stands on a short level ledge over the wall.
    for k in range(24):
        box(14.572,11.076+(k+.5)*.865,65.319,.724,.864,.097,r.choice(leads))
    # Close the eaves below the slates, including the inner angle.
    for xx,yy,wide,deep in ((W*.5,B,W,V),(A,(D+V)*.5,U,D-V)):
        box(xx,yy,Z-.104,wide,deep,.208,slateiron)
    for y,w,x,yaw in ((.456,W-.565,.327,0),(D-.112,U-.38,U-.265,pi),
                      (D-.101,D-.745,.448,-pi*.5),(.027,V-.191,W-.124,pi*.5),
                      (V-.131,W-U+.107,W-.073,pi),(V-.014,D-V-.069,U-.084,pi*.5)):
        with frame(x,y,0.,yaw):
            z=Z+(.315 if x<.56 else .154)
            n=round(w/.962)
            for i in range(n):
                u=(i+.5)*w/n
                box(u,.021,z,w/n-.004,.251,.042,r.choice(leads))
                box(u,-.097,z+.036,w/n,.032,.086,slateiron)
                box(u,.147,z+.055,w/n-.016,.037,.138,r.choice(leads))
                box(u+.5*w/n,.022,z+.027,.046,.271,.049,claylead)

def backwall(w,count,r,kind):
    batch('16 · Back gables and courtyard walls')
    b=49.62 if kind=='end' else 51.121
    box(w*.5,.591,(b+Z)*.5,w,1.147,Z-b,brick0)
    for z,d,t,ma in [(Z-.102,.258,.22,dol),(Z-.316,.221,.169,faint),(Z-.44,.143,.098,damp),
                     (BELT-.186,.223,.333,faint),(BELT+.031,.27,.097,dol),(58.769,.126,.149,damp)]:
        n=max(1,round(w/.89))
        for j in range(n):bar((j+.5)*w/n,.011,z,w/n-.004,d,t,r.choice(ma))
    if kind in ('end','north','return'):
        box(w*.5,.244,Z+.113,w,.529,.227,r.choice(faint))
        box(w*.5,.208,Z+.249,w,.578,.111,r.choice(damp))
    for k in (0.,w-.368):
        if kind=='end' and k==0:continue
        ashface(k,k+.364,-.024,53.06,Z-.222,r,.365,faint,[(k+.113,.511,.335)])
    for i in range(count):
        x=(i+.5)*w/count
        if kind=='north' and i in (0,4):continue
        if kind=='court' and (i<=1 or i==5):continue
        if kind=='return' and i>0:continue
        z0=60.933 if kind!='north' else 61.294
        if kind=='court' and i==4:z0=62.386
        w0=1.462 if kind=='court' else 1.58
        for z,hh in ((z0,2.142),(54.386,2.554)):
            if z<60 and kind!='end':continue
            # Rear windows are inferred from visible service yard bays;
            # treat them as sheltered windows, not additional public arches.
            box(x,-.034,z+hh*.5,w0+.282,.127,hh+.281,r.choice(damp))
            box(x,-.104,z+hh*.5,w0,.087,hh,bluegrey)
            for ix in range(4):
                for iy in range(5):
                    u=x+(ix-1.5)*w0/4.
                    v=z+hh*(iy+.5)/5.
                    bar(u,-.155,v,w0*.25-.031,.034,hh*.2-.034,r.choice(oldglass))
            for v,t in ((z-.068,.136),(z+hh+.071,.184)):
                box(x,-.099,v,w0+.365,.37,t,r.choice(dol))
            bar(x,-.178,z+hh*.608,w0,.079,.061,slateiron)
            for sx in (x-w0*.5,x+w0*.5):
                box(sx,-.12,z+hh*.5,.087,.132,hh,r.choice(faint))
    for xx in (.55,w-.635):
        if kind=='end' and xx<1:continue
        start=60.282 if kind!='end' else 50.064
        cyl(xx,-.211,(Z+start)*.5,.065,Z-start,slateiron,9)
        for u in np.arange(start+.467,Z-.016,2.046):
            bar(xx,-.11,u,.123,.282,.057,cooper)
            cyl(xx,-.211,u,.087,.093,poles,8)
        box(xx,-.141,Z-.551,.379,.39,.349,slateiron)
        box(xx,-.161,Z-.425,.433,.413,.107,cooper)
def hood(r):
    # Elevated enclosure between the two ridges and the service deck.
    # Measured outline. Slatted face and detail on the unseen side inferred.
    batch('17 · Service riser and flashing')
    x=17.483;y=12.816;w=6.18;h=4.396;base=60.187;z=68.372
    box(x,y,(base+67.233)*.5,w,h,67.233-base,brick0)
    for t in (60.514,64.748,65.163,66.996):
        box(x,y,t,w+.128,h+.14,.172,r.choice(faint))
    for sg in (-1.,1.):
        a=x+sg*w*.5
        v=y+sg*h*.5
        face([(a,y-h*.5,67.201),(a,y+h*.5,67.201),(a,y,z)],brick0)
        face([(x-w*.5,y,z),(x+w*.5,y,z),(x+w*.5,v,67.162),(x-w*.5,v,67.162)],slate)
        beam((a,y,z+.023),(a,v,67.194),.101,r.choice(faint),8)
        box(x,v,67.178,w+.334,.257,.172,r.choice(damp))
        for k in range(13):
            u=x+w*(k/12-.5)
            beam((u,y,z+.021),(u,v,67.181),.017,r.choice(leads),6)
    box(x,y,z+.048,w+.342,.222,.139,r.choice(leads))
    for a,width in [(pi,w),(-pi*.5,h),(pi*.5,h)]:
        with frame(x,y,0,a):
            d=-.5*(w if abs(a)==pi*.5 else h)
            for u in (-width*.224,width*.224):
                bar(u,d-.056,66.256,width*.325,.123,.719,slateiron)
                for j in range(10):
                    bar(u,d-.118,65.951+j*.072,width*.31,.116,.042,r.choice(leads))
    # A lower junction to the rear lecture range, roughly 62.2 m ODN.
    box(16.154,29.551,61.172,3.854,4.732,1.814,brick0)
    for j in range(9):
        box(14.533+.403*j,29.534,62.089,.407,4.78,.062,r.choice(roofgrit))
        box(14.334+.403*j,29.534,62.132,.049,4.78,.041,r.choice(leads))
    for a in (27.173,31.919):box(16.164,a,62.153,3.879,.254,.134,faint[2])
    for a in (14.293,18.044):box(a,29.559,62.165,.235,4.897,.193,r.choice(damp))
def build():
    r=random.Random(413819)
    batch('16 · Back gables and courtyard walls')
    # Solid behind the side windows. Stop it clear of the three open bays.
    box(W*.5,6.913,57.624,W-1.74,7.219,14.996,brick0)
    box(7.713,21.184,57.844,12.38,20.08,14.686,brick0)
    with frame(W,.36,0,pi*.5):backwall(11.024,3,r,'end')
    with frame(W,11.38,0,pi):backwall(W-14.721,3,r,'return')
    with frame(14.915,11.148,0,pi*.5):backwall(D-11.148,6,r,'court')
    with frame(14.951,D,0,pi):backwall(14.738,5,r,'north')
    hipped(r)
    hood(r)
    courts(r)

COURT=58.647
RX,RY,RR,RT=14.882,15.343,21.597,27.241
def recess(q):
    # Keep the T41p recessed arcade and public frontage. The lower well is
    # wholly inside the service deck behind it and needs no change in OSM.
    out=[]
    for t in q['roof']:
        src=[(*ref.back(x,y),z) for x,y,z in t]
        for a,b,c in ((1,0,-RX),(-1,0,RR),(0,1,-RY),(0,-1,RT)):
            if len(src)<3:break
            part=clip(src,(-a,-b,-c))
            if len(part)>2:
                pts=[(*ref.xy(x,y),z) for x,y,z in part]
                for j in range(2,len(pts)):
                    if abs(metric([v[:2] for v in (pts[0],pts[j-1],pts[j])]))>1.e-6:
                        out.append([pts[0],pts[j-1],pts[j]])
            src=clip(src,(a,b,c))
    return dict(q,roof=out)
def lantern(x,y,z,width,length,rise,n,r):
    box(x,y,z-.077,width+.207,length+.206,.181,slateiron)
    box(x,y,z+.036,width+.12,length+.12,.127,r.choice(leads))
    for sign in (-1,1):
        u=x+sign*width*.5
        for j in range(n):
            a=y+length*(j/n-.5)
            b=y+length*((j+1)/n-.5)
            face([(x,a,z+rise),(u,a,z+.094),(u,b,z+.094),(x,b,z+rise)],r.choice(frontglass))
        for j in range(n+1):
            v=y+length*(j/n-.5)
            beam((x,v,z+rise),(u,v,z+.107),.027,r.choice(leads),6)
        box(u,y,z+.096,.076,length+.034,.078,r.choice(leads))
        y0=y+sign*length*.5
        face([(x-width*.5,y0,z+.086),(x+width*.5,y0,z+.086),(x,y0,z+rise)],slateiron)
    box(x,y,z+rise+.023,.128,length+.173,.078,zincgrey)
def courts(r):
    batch('18 · Recess and rooflights')
    x=(RX+RR)*.5;y=(RY+RT)*.5
    w=RR-RX;h=RT-RY
    box(x,y,COURT-.079,w+.096,h+.09,.158,roofgrit[1])
    for j in range(9):
        u=RX+w*(j+.5)/9
        box(u,y,COURT-.019,w/9-.014,h,.061,r.choice(roofgrit))
    for i in (-1,1):
        for sx,sy,dx,dy in ((x+i*w*.5,y,.172,h+.136),(x,y+i*h*.5,w+.157,.194)):
            box(sx,sy,59.396,dx,dy,2.066,brick0)
            box(sx,sy,60.412,dx+.048,dy+.049,.134,r.choice(damp))
            box(sx,sy,58.782,dx+.131,dy+.078,.224,r.choice(leads))
    lantern(17.477,21.94,COURT+.229,1.21,9.847,.847,18,r)
    lantern(23.984,22.147,60.503,3.179,3.116,.257,6,r)
    # Lightly pitched area beside the long strip and lead seams of the flat.
    for j in range(14):
        v=RY+(.5+j)*h/14
        box(19.939,v,58.671,3.135,h/14-.008,.074,r.choice(roofgrit))
        box(23.829,v,60.356,4.096,h/14-.007,.078,r.choice(roofgrit))
    # Two small raised structures are visible from above near the
    # parapets. Greenish metal cover is inferred, not sampled imagery.
    patina=colours('Library / verdigris cowl','568276 729990 538679 769A89 6A9485','metal')
    for px,py,a in ((5.235,1.697,.0),(1.368,8.719,-pi*.5)):
        with frame(px,py,0,a):
            box(0,0,66.101,2.383,1.254,1.282,slateiron)
            box(.0,.0,66.817,2.537,1.411,.184,patina[2])
            for k in range(6):
                u=(k-2.5)*.414
                box(u,0,66.927,.405,1.388,.054,r.choice(patina))
                box(u+.202,.0,66.958,.024,1.395,.067,r.choice(patina))
            for j in range(6):bar(0,-.664,66.331+j*.059,2.179,.066,.032,r.choice(patina))
            for sign in (-1.,1.):bar(1.132*sign,-.596,66.52,.088,.182,.502,patina[3])
