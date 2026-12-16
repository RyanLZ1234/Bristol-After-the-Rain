"""Local mason's kit. Elevations use true reveals. Positive y is inside.
All dimensions in metres and all floor levels are absolute AOD elevations.
"""
from north_fabric import *
from north_royal import Ashlar,keys,georgian,balusters,shell
import george_grade as gg

GC='05G  /  Great George Street'
VENUE='05H  /  St George’s Bristol'
soffit=m('St George / sheltered soffit','A69274','stone.soiled')
washed=m('St George / leached','B9A681','stone.leached')
honey=m('Paty / warm block','B19B77','stone.ashlar')
walling=colours('Paty / dragged','AD9473 AF9874 B29A78 B19974 A48C67 B6A07F B59D79','stone.rustic')
cut=colours('Brandon / Pennant','736E65 918778 827D74 857F73 726E61 88837B 968A79','stone.tread')
sooty=m('Paty / joint','766951','stone.soiled')
bronze=m('Gate hinges','564632','metal')
blueblack=m('Area bars / lead','363D40','iron')
oldiron=m('Area bars / oxide','4B4136','rust')
tar=m('Rainwater heads','303133','iron')
graphite=m('Wrought door','303438','paint')
creamy=m('Bedford primer','DAD3BF','paint')
patina=m('Lead / repair','757776','metal')
gate=m('Pale blue-green','677773','paint')
shade=m('Inside','272725','matte')
glassdoor=m('Concert / door lights','343F42','window')
goldfoil=m('Concert / foil','F0D789','metal')
floorstone=m('Doorstep / worn','998B77','stone.tread')
faded=m('Offcut / wet','857969','stone.coping')
scoria=m('Masonry dark','554D42','stone.rubble')
film=m('Coal tar','3C3B3B','rubber')
grey=m('Ash on wall','625C51','stone.soiled')

def parapet_cap(x,w,y,z,height,depth,stone,top=coping):
    box(x,y,z+height/2,w,depth,height,stone)
    box(x,y,z+height+.049,w+.028,depth+.109,.117,top)
def slope(a,b,dy,h,material,gap=.0):
    x,y,z=a;X,Y,Z=b
    fall=atan2(z-Z,hypot(X-x,Y-y))
    with frame((x+X)/2,(y+Y)/2,(z+Z)/2,atan2(Y-y,X-x),fall):
        box(0,0,0,dist(a,b)-gap,dy,h,material)
def fence(a,b,h=1.051,pitch=.139,rail=blueblack,head=1,wet=0):
    x,y,z=a;X,Y,Z=b
    L=hypot(X-x,Y-y)
    if L<.07:return
    n=max(1,round(L/pitch))
    for dz in (.117,h-.099):
        slope((x,y,z+dz),(X,Y,Z+dz),.037,.029,rail)
    for j in range(n+1):
        f=j/n;u=x+(X-x)*f;v=y+(Y-y)*f;w=z+(Z-z)*f
        thick=(j%11==0 or j==n)
        r=.023 if thick else .012
        M=rail if not wet or j%31 else oldiron
        p=h+(.087 if thick else .0)
        box(u,v,w+p*.5,r*2.,r*2.,p+.013,M)
        if head or thick:
            cyl(u,v,w+p-.04,r*1.67,.04,M,7,r*1.31)
            cyl(u,v,w+p+.024,r*1.43,.078,M,7,.001)
        if thick:
            cyl(u,v,w+.052,.045,.119,M,8,.033)
            cyl(u,v,w+.015,.064,.03,oldiron if wet else M,8)
def courses(w,z,Z,holes,r,step=.394,run=.974,colours=walling,front=-.106):
    """Stone-by-stone channelled work with the openings deducted."""
    n=max(1,round((Z-z)/step));step=(Z-z)/n
    for row in range(n):
        b=z+row*step;t=b+step
        cuts=[(0.,w)]
        for a,d,h,H in holes:
            if h>=t-.0001 or H<=b+.0001:continue
            newcuts=[]
            for x,X in cuts:
                if X<=a or x>=d:newcuts.append((x,X))
                else:
                    if a>x+.009:newcuts.append((x,a))
                    if d<X-.009:newcuts.append((d,X))
                    u=max(a,x);v=min(d,X)
                    if u<v:
                        for s,e in [(b,min(h,t)),(max(H,b),t)]:
                            if e>s+.019:bar((u+v)*.5,front*.5,(s+e)*.5,v-u-.01,-front+.004,e-s-.014,r.choice(colours))
            cuts=newcuts
        for a,d in cuts:
            if d-a<.04:continue
            m0=max(1,round((d-a)/run))
            divs=[a+(d-a)*k/m0 for k in range(1,m0)]
            if row%2 and m0>1:divs=[a+(d-a)*(k+.5)/m0 for k in range(m0)]
            for x,X in zip([a]+divs,divs+[d]):
                gap=r.uniform(.011,.018);r0=-front+r.uniform(-.006,.005)
                width=X-x-gap
                if width<.017:continue
                Y=-r0;F=.016
                gp=[(x+gap/2,b+gap/2),(X-gap/2,b+gap/2),(X-gap/2,t-gap/2),(x+gap/2,t-gap/2)]
                v=[(a,y,c) for y in (.006,Y+F) for a,c in gp]
                v+=[(a+(.017 if i in [0,3] else -.017),Y,c+(.017 if i<2 else -.017)) for i,(a,c) in enumerate(gp)]
                fs=[(8,9,10,11)]+[(j+4*k,(j+1)%4+4*k,(j+1)%4+4*k+4,j+4*k+4) for k in range(2) for j in range(4)]
                mesh(v,fs,r.choice(colours))
def outlet(x,y,z,Z,adj=0.,matl=tar):
    """Slope offset at the rainhead, wall shoes below."""
    d=1 if adj>=0 else -1
    h=min(1.16,abs(adj)*.74)
    U=Z-.433-h
    path=[(x,y-.086,z+.057),(x,y,z+.231),(x,y,U-.084),
          (x+.073*d if adj else x,y,U),(x+adj,y,Z-.42),(x+adj,y-.013,Z)]
    for a,b in zip(path,path[1:]):
        beam(a,b,.049,matl,10)
    for a in path[1:5]:cyl(*a,.064,.096,matl,10)
    n=max(1,int((U-z)/2.29))
    for h in np.linspace(z+.427,U-.408,n+1):
        cyl(x,y,h,.055,.064,matl,12)
        box(x,y*.47,h,.032,abs(y)+.04,.052,matl)
    box(x+adj,y,Z-.071,.209,.223,.192,matl)
    box(x+adj,y,Z+.021,.25,.249,.045,matl)
def panel(x,y,z,w,h,M,twin=False,knob=brass):
    for offset in ([-.25,.25] if twin else [0.]):
        W=w*.5 if twin else w
        X=x+w*offset
        box(X,y+.042,z+h/2,W-.009,.093,h,M)
        for b,H in ((.091,.277),(.432,.219),(.712,.236)):
            for sign in (-1,1):
                u=X+sign*W*.215
                box(u,y-.021,z+h*(b+H*.5),W*.347,.036,h*H,M)
                box(u,y-.041,z+h*(b+H*.5),W*.27,.026,h*H-.07,M)
        x0=X+(-copysign(1,offset) if twin else 1)*W*.36
        sphere(x0,y-.071,z+.958,.039,.056,.048,knob,8,4)
        if not twin:
            box(x,y-.081,z+.829,.311,.043,.081,knob)
            box(x,y-.096,z+.832,.266,.04,.029,iron)
def beam_cap(x,y,z,w,d,h,m):
    # Mitred arched flagstone or coping over a shallow pitch.
    for k in (-1,1):
        slope((x,y,z+h),(x+k*w/2,y,z),d,.093,m)
def sash(x,w,b,t,y,r,framecolour=creamy,nx=2,ny=2,arch=0.):
    """Slim joinery for the service windows and fanlights."""
    bar(x,y-.013,(t+b)/2,w,.041,t-b,r.choice(pane))
    for i in range(nx+1):
        u=x-w/2+i*w/nx
        top=t+arch*sqrt(max(0.,1-(2*(u-x)/w)**2))
        bar(u,y-.061,(b+top)/2,.062 if i==0 or i==nx else .033,.089,top-b,framecolour)
    for j in range(ny+1):
        bar(x,y-.074,b+(t-b)*j/ny,w+.04,.077,.068 if j in (0,ny) else .041,framecolour)
    if arch:mould(x,y-.064,t,w*.5-.034,arch-.034,.061,.082,framecolour,16)
def harp(x,y,z,w,h,colour):
    mould(x,y,z,w*.5-.026,h-.018,.041,.05,colour,22)
    mould(x,y,z,w*.17,h*.349,.026,.044,colour,12)
    box(x,y,z,w,.065,.075,colour)
    for a in np.linspace(pi*.1,pi*.9,9):
        beam((x+w*.17*cos(a),y,z+h*.35*sin(a)),(x+w*.482*cos(a),y,z+h*.951*sin(a)),.012,colour,6)
def hips(x,y,z,w,d,Z,hip,matl):
    p=[(x+s*w/2,y+t*d/2,z) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    a=(x-w/2+hip,y,Z);b=(x+w/2-hip,y,Z)
    face([*p[:2],b,a],matl);face([*p[2:],a,b],matl)
    face([p[3],p[0],a],matl);face([p[1],p[2],b],matl)
    for p0,p1 in zip(p,[a,b,b,a]):beam(p0,p1,.058,lead,7)
    beam(a,b,.084,lead,8)
