"""Life Sciences Building and the north entrance to NSQI.
The envelope follows the survey in XY. Duct shrouds, upper pod, plinth
and curtain-wall reveals are independent solids or returned surfaces.
"""
from tyndall_fabric import *
import wood_masonry as split
from north_street import mortar
opal=colours('Life / silver grey','C6C9C7 C7CAC9 C8CECC C4C8C7 C8CAC8 C1C7C7','paint')
shell=colours('Life / light anodised','ABB5BA B4BBC0 B6BFC2 AEB5BC','metal')
lime=colours('Life / green run-off','929A8B A8AF9D 989E97 B1B4A3','concrete')
gasket=m('Life / plate gap','545955','iron')
def glazing(w,z,e,r,n,low=74.33,booms=(77.86,82.24,86.784,91.165),access=False):
    skin(0,w,z,low,basecourse)
    z=max(z,low)
    for j,hi in enumerate([*booms,e]):
        if hi<z+.095:continue
        framed(0,w,z,hi-z,r,n,zincdark,.178,belts=(.669,) if j else (.725,),
               sill=False,weight=.071,door=access and not j)
        bar(w/2,-.041,hi-.016,w+.07,.223,.153,midnight)
        z=hi
    for x in (0.,w):bar(x,-.073,(low+e)*.5,.106,.172,e-low,zincdark)
def life(j,k,w,z,e,r):
    if j==2 and k in (0,1):
        lo=72.954
        if k==1:
            n=4;pitch=w/n
            skin(0,w,z,lo,silicate[4])
            for i in range(n):
                a=i*pitch;b=a+pitch
                void0=i<3
                if void0:
                    framed(a,b,lo,3.851,r,2,pewter,.232,belts=(.714,),sill=False,weight=.081)
                    box(a+.042,.031,74.841,.226,.649,3.956,silicate[1])
                else:cassette(a,b,lo,lo+3.851,r,silicate,1.339,.472)
                for q in range(4):
                    low=lo+3.851+q*4.002
                    high=low+4.002 if q<3 else e
                    if i==0 or i==3:
                        cassette(a,b,low,high,r,silicate,1.511,.426)
                    else:
                        cassette(a,b,low,low+.617,r,silicate,1.412,.464)
                        x=a+.871
                        cassette(a,x,low+.617,high,r,silicate,1.423,.471)
                        framed(x,b-.332,low+.617,high-low-1.077,r,1,zincdark,.226,belts=(.208,))
                        cassette(b-.332,b,low+.617,high,r,silicate,.338,.46)
                        cassette(x,b-.332,high-.46,high,r,silicate,1.567,.46)
            return True
    if j==2 and 2<=k<=9:
        if k==5:
            # Projecting blade between the two re-entrant slots.
            cassette(0,w,z,e,r,fibre,1.184,.657,-.028,.009,False)
            with frame(w*.5,-.141,82.313,0,-pi/2,0):
                label('University of Bristol',0,0,0,.423,anthracite,max_width=5.156)
            return True
        if k in (3,7):
            skin(0,w,z,e,iron);return True
        glazing(w,z,e,r,max(1,round(w/1.593)),73.894,access=k==9)
        return True
    if j==3 and 2<=k<=10:
        # First part of the east bay is glazing. The remaining perimeter
        # belongs to the continuous rounded screen built in street XY.
        x0=3.107 if k==2 else 0.
        if x0:
            glazing(x0,z,e,r,2,74.478,access=True)
            bar(x0*.645,-.059,85.8,.286,.292,21.936,pale[1])
        foot=78.392
        skin(x0,w,z,foot,mortar)
        split.run(x0,w,max(z,74.449),max(z,74.449),foot-.063,foot-.063,0.,r,1.076)
        bar((x0+w)/2,-.028,foot-.082,w-x0+.007,.175,.129,coping)
        if k==10:
            skin(0,w,foot,e,anthracite,.861)
            for d in (80.903,85.477,90.178):
                bar(w/2,.577,d,w,.676,.149,zincdark)
        return True
    return False

def fillet(A,radius):
    # Tangent construction in the horizontal plane. Segment length is
    # limited independently of the corner radius, including straight runs.
    points=[A[0]]
    for p,q,t in zip(A,A[1:],A[2:]):
        u=q-p;v=t-q;U=np.linalg.norm(u);V=np.linalg.norm(v)
        if min(U,V)<.01:continue
        extent=min(U*.455,V*.455,radius)
        a=q-u*extent/U;b=q+v*extent/V
        points.extend([a*(1.-t0)**2+q*2.*t0*(1.-t0)+b*t0**2 for t0 in np.linspace(0.,1.,10)])
    points.append(A[-1])
    out=[points[0]]
    for a,b in zip(points,points[1:]):
        n=max(1,ceil(np.linalg.norm(b-a)/.121))
        out.extend(a+(b-a)*(j/n)for j in range(1,n+1))
    return np.array(out)

def track(path,step=.901):
    d=np.gradient(path,axis=0)
    d/=np.linalg.norm(d,axis=1)[:,None]
    norm=d[:,::-1]*[1,-1]
    s=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
    joints=np.linspace(0.,s[-1],max(2,round(s[-1]/step)+1))
    grid=np.unique(np.r_[s,joints])
    def resample(M):return np.stack([np.interp(grid,s,x)for x in M.T],axis=1)
    p=resample(path);n=resample(norm)
    return p,n,np.searchsorted(grid,joints),grid

def strip(a,b,z,h,materials,uv):
    n=len(a);points=[(*p,z)for p in a]+[(*p,h)for p in b]
    fs=[(k,k+1,n+k+1,n+k)for k in range(n-1)]
    mesh(points,fs,[materials[i]for i in uv])
def trim(a,b,h,colour):
    n=len(a)
    mesh([(*p,h)for p in a]+[(*p,h)for p in b],[(j,j+1,j+1+n,j+n)for j in range(n-1)],colour)

def plates(path,levels,tone,step,r,offset=0.,duct=False,drips=False):
    p,n,joints,grid=track(path,step)
    assignment=np.searchsorted(joints,np.arange(len(grid)-1),side='right')-1
    for k,(lo,hi) in enumerate(zip(levels,levels[1:])):
        panels=[r.choice(tone) for j in joints]
        a=p+offset*n
        strip(a,a,lo,hi,panels,assignment)
        delta=.039 if not duct else .051
        strip(a+.011*n,a+.011*n,lo,lo+delta,[gasket],np.zeros(len(a)-1,int))
        for j in joints:
            x,y=a[j]+n[j]*.004
            beam((x,y,lo),(x,y,hi),.009 if not duct else .011,gasket,5)
            if drips and r.random()<.131:
                with frame(x,y,0,atan2(n[j,0],-n[j,1])):
                    runnels(r,0,-.011,hi-.028,.223,r.uniform(.284,1.205),lime,6)
    return p+n*offset,n

def shell_build(q):
    r=Random(8846);w=q['walls']
    first=np.array(w[2][:2]);u=np.array(w[2][2:4])-first
    p0=first+u*(3.107/np.linalg.norm(u))
    corner=[p0]+[np.array(f[2:4])for f in w[2:10]]
    side=np.array(w[10][2:4])-corner[-1];span=np.linalg.norm(side);side/=span
    out=side[::-1]*[1,-1]
    straight=corner[-1]
    # A smooth offset of a 1.5 m duct, meeting a shallow recessed return
    # through a tangent. The long axes are parallel to the service lane.
    wave=[]
    for x in np.linspace(.0,span,368):
        t=(x-.853)/3.586
        rise=(.5-.5*cos(t*tau))**1.24
        fade=max(0.,min(1.,(x-.07)/1.,(span-x)/1.82))
        wave.append(straight+x*side+out*(1.354*rise*fade))
    path=np.vstack((fillet(corner,.814),wave[1:]))
    skinpath,n=plates(path,[78.392,82.654,87.093,91.318],opal,1.022,r,.021,False,True)
    # Junction between the shrouds and their rubble plinth.
    along=(skinpath-straight)@side
    return_path=skinpath-.279*n
    idx=along>.074
    return_path[idx]=straight+np.outer(along[idx],side)-out*.072
    trim(skinpath,return_path,78.392,lead)
    trim(skinpath,skinpath-.307*n,91.29,pewter)
    # At the outward end each shroud has a short strip of contrasting
    # punched screen. The pattern is defined along the straight reference.
    for x in np.arange(2.649,span-1.662,3.586):
        with frame(*straight,0,atan2(side[1],side[0])):
            xs=np.linspace(x-.876,x+.876,21)
            ys=[-.094-1.354*(.5-.5*cos((a-.853)/3.586*tau))**1.24 for a in xs]
            v=[(a,b,z)for z in (83.376,86.992)for a,b in zip(xs,ys)]
            mesh(v,[(j,j+1,j+22,j+21)for j in range(20)],shell[1])
            for h in (83.376,86.992):
                for a,b,c,d in zip(xs,ys,xs[1:],ys[1:]):beam((a,b,h),(c,d,h),.023,gasket,5)
            for a,b in zip(xs[1::2],ys[1::2]):
                beam((a,b-.016,83.397),(a,b-.016,86.974),.0092,zincdark,5)
    # The flat upper pod steps in at the Tyndall front and projects out
    # over the service ducts, with a rolled soffit underneath.
    deck=fillet([p0,*corner[1:-2],straight+out*1.155,straight+out*1.426+side*1.499,
                 straight+out*1.426+side*(span-1.83),straight+side*span],1.117)
    outer,n=plates(deck,[91.581,95.029],pale,.671,r,.067)
    circs=np.linspace(0,pi*.5,10)
    for h,H in zip(circs,circs[1:]):
        a=outer-.302*(1-cos(h))*n;b=outer-.302*(1-cos(H))*n
        strip(a,b,91.581-.302*sin(h),91.581-.302*sin(H),[pale[3]],np.zeros(len(a)-1,int))
    trim(outer-.301*n,outer-1.881*n,91.279,pewter)
    trim(outer,outer-1.793*n,95.029,pale[2])
    roof=fillet([*corner,straight+side*span],.638)
    plates(roof,[95.,96.754],shell,1.61,r,.002)


def nano(k,w,z,e,r):
    # The two glass wings stop at different depths. A narrow street-
    # facing light is cut only in some of the central stone chords.
    if k not in (0,3,4,5,6,7,8,9,10,11,12):return False
    if k in (0,3,4,12):
        n=max(2,round(w/1.811))
        skin(0,w,z,77.857,wet[3])
        for low,high in [(77.857,81.792),(81.792,85.46),(85.46,89.402),(89.402,93.463)]:
            framed(0,w,low,high-low,r,n,zincdark,.147,belts=(.136,.874),metal=zincdark,
                   masonry=pewter,weight=.063)
        bar(w/2,.011,93.521,w,.41,.167,midnight)
        for x in np.linspace(0.,w,n+1):
            bar(x,-.126,85.503,.115,.328,16.056,midnight)
        for h in (78.47,81.69,85.41,89.34,93.36):
            bar(w/2,-.114,h,w+.175,.391,.088,zincdark)
        cassette(0,w,93.579,e,r,shell,1.524,.716,.079,.021,False)
        return True
    if k==8:
        skin(0,w,z,78.811,wet[2])
        framed(0,w,78.811,2.91,r,2,midnight,.491,belts=(.798,),door=True,sill=False)
        bar(w*.5,-.223,81.61,w+.37,.673,.151,zincdark)
        low=81.718
    else:low=z
    holes={6:[84.63,90.674],7:[87.467],8:[84.79,89.374],9:[86.292,91.219],10:[88.882]}
    for h in holes.get(k,[]):
        if w<.7:continue
        wide=min(.837,w-.24)
        x=(w-wide)*.5
        cassette(0,w,low,h,r,fibre,1.483,.761,-.012,.016,False)
        skin(0,x,h,h+.547,r.choice(fibre),-.023)
        skin(w-x,w,h,h+.547,r.choice(fibre),-.023)
        framed(x,w-x,h,.547,r,1,zincdark,.177,belts=(),metal=pewter,masonry=fibre[2],weight=.046)
        low=h+.547
    cassette(0,w,low,e,r,fibre,1.36,.796,-.012,.018,False)
    bar(w*.5,-.063,e-.036,w+.098,.327,.116,lead)
    if k in (6,7,9):
        runnels(r,w-.177,-.026,85.737,.162,1.383,lime,4)
    return True
