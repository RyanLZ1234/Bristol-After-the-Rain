"""Arts & Social Sciences Library and the red brick arcade of No. 5."""
from tyndall_fabric import *
FIVE={256619338:(1,2,1),256619337:(1,2,0),1177096422:(0,2,0)}
def fin(x,z,w,f,g):
    # The concrete divider flares out above the sill and is cut back
    # under its head. Use a solid section to cast the oblique shadows.
    path=[(.18,z-.05),(-.042,z-.05),(-.473,z+.722),(-.473,z+1.12),(.18,z+1.12)]
    q=[(x+i*w/2,y,h)for i in (-1,1)for y,h in path]
    mesh(q,[(0,1,2,3,4),(9,8,7,6,5)]+[(j,j+5,(j+1)%5+5,(j+1)%5)for j in range(5)],[f,g,*[f,g,g,f,f]])
def panel(a,b,lo,hi,r,drip):
    if b<=a+.025:return
    y=-.253 if drip else -.046
    bar((a+b)*.5,y+.175,(lo+hi)*.5,b-a-.008,.348,hi-lo,r.choice(precast))
    if drip:
        bar((a+b)*.5,y+.036,lo+.008,b-a,.146,.047,wet[3])
        bar(a+.011,y-.014,(lo+hi)*.5,.021,.039,hi-lo,wet[2])
def library(k,w,base,e,r):
    if w<3:return False
    # Full-width shadow to the ground floor. The datum is that of the
    # top of the five surveyed steps, not the ground below the east wall.
    n=round(w/1.49)
    p=w/n;door=20.27
    skin(0,w,base,77.198,precast[1],.227)
    if k==1:
        framed(0.,door-3.098,77.198,3.404,r,12,zincdark,.353,belts=(.235,.818),sill=False,masonry=precast[1])
        framed(door-3.098,door+3.098,77.198,3.404,r,6,stainless,.413,belts=(.764,),door=True,sill=False,weight=.092)
        framed(door+3.098,w,77.198,3.404,r,17,zincdark,.353,belts=(.215,.818),sill=False,masonry=precast[1])
        for x0,x1 in [(0,door-3.098),(door+3.098,w)]:
            bar((x0+x1)*.5,.044,77.476,x1-x0,.501,.588,precast[2])
        for x in [door-3.26,door+3.26]:
            box(x,.042,78.926,.363,.898,3.531,precast[3])
        # Projecting canopy over the stair and ramp. Separated purlins
        # and flashing give it thickness in the views along the hill.
        soffit(door-8.435,door+7.674,80.226,3.931,17,clear,stainless,.182)
        for j in range(5):
            x=door-8.254+j*3.924
            box(x,-1.947,80.169,.123,4.27,.226,stainless)
            for y in (-.29,-3.746):
                bar(x,y,80.251,.109,.142,.474,chrome)
            beam((x,-.27,80.19),(x,-1.264,79.99),.046,silver)
        for t in (-1.883,-3.822):
            bar(door-.37,t,80.378,16.159,.049,.067,silver)
        box(door,.088,80.127,6.211,.212,.449,zincdark)
        label('Arts and Social Sciences Library',door,-.031,80.143,.249,white,max_width=5.6)
    else:
        m0=max(2,round(w/5.69));dx=w/m0
        for j in range(m0):
            a=j*dx;b=a+dx
            skin(a,b,base,77.18,precast[4])
            if j in (0,m0-1) and k!=0:
                skin(a,b,77.18,80.602,precast[3]);continue
            framed(a,b,77.18,3.422,r,3,zincdark,.346,belts=(.197,.818),sill=False)
            bar(a+.07,.038,78.907,.287,.64,3.508,precast[0])
    box(w/2,-.017,80.671,w+.006,.894,.209,precast[2])
    # A small amount of variation at each mould joint is sufficient.
    # The dark washes sit under the rib lines, not in the middle of bays.
    low=80.738
    for row,z in enumerate((82.517,85.309)):
        stop=z+1.115
        skin(0,w,low,z,wet[3],.037)
        for j in range(n):
            a=j*p;b=a+p
            panel(a,b,low,z,r,False)
            framed(a,b,z,1.115,r,1,midnight,.174,belts=(),sill=False,weight=.046,masonry=precast[1])
        for j in range(n+1):
            x=p*j
            fin(x,z,.178,r.choice(precast),r.choice(wet))
            t=r.uniform(.75,1.0)
            for leg in (-1,1):
                runnels(r,x+.088*leg,-.062,z+.006,.16,r.uniform(.52,1.52)*t,runoff if row==0 else wet,6)
            if row==0 and j%5==2:
                box(x,-.161,z-.731,.16,.111,1.582,wet[3])
        bar(w*.5,-.191,stop+.013,w+.146,.651,.109,wet[2])
        bar(w*.5,.053,z+.02,w,.462,.057,runoff[2])
        low=stop+.056
    skin(0,w,low,e,wet[1],.039)
    for j in range(n):panel(j*p,(j+1)*p,low,e,r,True)
    for z in (e-.05,83.729):
        bar(w*.5,-.131,z,w+.086,.42,.056,wet[1])
        for j in range(n+1):
            x=j*p
            runnels(r,x,-.269 if z>86 else -.063,z-.019,.217,.275 if z>86 else 1.21,wet if z>86 else runoff,5)
    return True

def careers(i,k,w,base,e,r):
    face_id,n,entry=FIVE[i]
    if k!=face_id:
        # Return the red screen round the exposed sides. The subdivision
        # into three roofs is from the survey and is retained.
        if w<2.01 or base>83.7:
            skin(0,w,base,e,red[3])
            return True
        m=max(2,round(w/4.721));pitch=w/m
        skin(0,w,base,78.212,red[0])
        for j in range(m):
            a=j*pitch;b=a+pitch
            skin(a,b,78.212,82.468,red[3])
            skin(a,a+.384,82.468,84.641,red[2])
            framed(a+.384,b,82.468,2.173,r,3,pewter,.216,belts=(.704,),masonry=red[1])
            skin(a,b,84.641,e,red[0])
        return True
    # One recessed arcade, not three Georgian doorways. The brick piers
    # stop on the landing; the far side of the opening is set back 1.63 m.
    pitch=w/n
    first=i==256619338;last=i==1177096422
    g=77.913;lint=81.216
    skin(0,w,base,g,red[2])
    for j in range(n):
        x0=j*pitch;x1=x0+pitch
        cap=(first and j==0) or (last and j==n-1)
        if not cap:
            door=j==entry or i==1177096422
            boxed=(i==256619337 and j==1)
            inner=1.734
            face([(x0,0,lint),(x0,inner+.31,lint),(x1,inner+.31,lint),(x1,0,lint)],cavity)
            box((x0+x1)/2,inner*.5,g-.119,pitch+.01,inner+.103,.244,wet[3])
            with frame(x0,inner,0):
                framed(.0,pitch,g,lint-g,r,5,midnight,.154,belts=(.778,),door=door,sill=False,weight=.088)
                if boxed:
                    bar(pitch*.5,-.038,g+1.488,pitch-.08,.179,2.868,midnight)
                    label('CAREERS',pitch*.5,-.138,g+1.495,1.138,blue,max_width=pitch-.28)
        else:
            if last:
                skin(x0,x1,g,g+.465,red[3])
                skin(x0,x0+.357,g+.465,g+3.031,red[4])
                skin(x1-.36,x1,g+.465,g+3.031,red[4])
                framed(x0+.357,x1-.36,g+.465,2.566,r,4,pewter,.219)
                skin(x0,x1,g+3.031,lint,red[4])
            if first:
                skin(x0,x1,g,lint,red[4])
                label('5   Tyndall Avenue',(x0+x1)*.5,-.091,80.137,.323,white,max_width=pitch-.576)
        box((x0+x1)/2,.067,81.973,pitch,.372,1.52,r.choice(red))
        skin(x0,x1,82.711,84.622,red[1],.487)
        for sub in range(3):
            a=x0+sub*pitch/3.
            framed(a+.061,a+pitch/3.-.061,82.711,1.922,r,1,pewter,.392,belts=(.171,.78),masonry=red[0])
            box(a,.023,83.672,.181,.403,2.022,red[4])
        bar((x0+x1)/2,-.081,82.707,pitch+.01,.276,.178,red[2])
    for j in range(n+1):
        x=j*pitch
        if j==0 and not first:continue
        box(x,.767,(g+lint)/2,.443,1.968,lint-g+.04,red[2])
        for dx in (-.136,0,.136):box(x+dx,-.232,81.287,.112,.212,6.768,red[1])
        box(x,-.05,83.6,.261,.515,2.121,red[1])
        if j<n:box(x+.837,-.079,81.166,.197,.198,.183,paper)
    skin(0,w,84.601,e,red[2])
    bar(w*.5,-.097,84.753,w+.021,.261,.111,red[1])
    bar(w*.5,-.009,e+.024,w+.044,.362,.174,red[4])
    bar(w*.5,-.026,e+.103,w+.031,.341,.059,strap)
    return True
