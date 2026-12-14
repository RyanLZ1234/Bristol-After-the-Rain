"""Woodland to Park Row | continuous stepped pedestrian link between WMB and MVB.
All X,Y are in the parkbed survey frame. The same landings and treads carry
the walkthrough. Railings and walls are genuine obstacles, not part of it.
"""
from kit import *
import parkbed as geo, campus_grade as cg, footing, university_gate as ug
FLOOR='Campus  /  Walkable levels'
STREET='Campus  /  Stairs and railings'
R=random.Random(1154780466)
def group(name,floor=False):
    setgroup(FLOOR if floor else STREET,'Woodland  ·  '+name)
def palette():
    global grit,kerb,stones,rail,deck,wall,clay,bull,seam,paint,tile,glass,base
    ug.paints()
    def m(t,c,k='trim'):return mat('Campus  /  '+t,c,k)
    grit=m('Riser','908674','concrete')
    kerb=m('Coping blocks','A2927F','stone.soiled')
    stones=[m('Cast stone '+str(j),col,'concrete') for j,col in enumerate(('A99B89','A39785','B1A18B','9D9386'))]
    rail=m('Light grey powder coat','E3E5DE','paint')
    deck=m('Penetrating damp','847B6B','concrete')
    wall=m('New retaining stone','B89C7C','stone.soiled')
    clay=m('Red retaining stone','8D5943','stone.rubble')
    bull=m('Gritstone joints','645A4C')
    seam=m('Recessed mortar','554C42','matte')
    paint=m('Worn white nosing','D9D5C4','paint')
    tile=m('Corduroy','BB9274','concrete')
    glass=m('Protected lens','FCEDC8','opal')
    base=m('Lamp body','394242','metal')
def flight(f,name):
    a,b,z0,z1,n,l,r=f
    step=(b-a)/n;dh=(z0-z1)/n
    group(name+'  /  Treads',True)
    # The beginning of the first tread is flush with the upper landing.
    # At the far end step n drops to the lower slab.
    bays=ceil((r-l)/1.337)
    for j in range(n):
        z=z0-j*dh;x=a+j*step
        box(x+step/2,(l+r)/2,(42.41+z-.0045)/2,step,r-l,z-.0045-42.41,grit)
        for i in range(bays):
            c=l+(r-l)*(i+.5)/bays
            box(x+step/2,c,z-.042,step+.005,(r-l)/bays-.003,.084,R.choice(stones))
            box(x+step-.042,c,z-.001,.061,(r-l)/bays-.014,.006,paint)
            box(x+step+.005,c,z-.022,.008,(r-l)/bays-.012,.044,paint)
        for t in (.101,.121):
            box(x+step-t,(l+r)/2,z,.006,r-l-.028,.002,seam)
    # Contrasting ribbed paving at the upper and lower landings.
    for x,z in [(a-.542,z0),(b+.447,z1)]:
        x=x if name!='05' or z==z0 else b+.201
        wide=.592 if name!='05' or z==z0 else .368
        ntiles=round((r-l)/.399)
        for j in range(ntiles):
            y=l+(r-l)*(j+.5)/ntiles
            box(x,y,z-.021,wide,(r-l)/ntiles-.004,.049,tile)
        for k in np.arange(-wide*.5+.049,wide*.5,.079):
            box(x+k,(r+l)/2,z+.005,.027,r-l-.028,.009,kerb)
    group(name+'  /  Handrails')
    def run(y,x1,x2,z,h):
        beam((x1,y,z),(x2,y,h),.027,rail,9)
    for i,y in enumerate((l+.147,l+(r-l)/3,r-(r-l)/3,r-.147)):
        # Intermediate rail returns with a closed loop at both ends.
        a0=a+.154;b0=b+.106
        for dz in (.939,.603) if i in (1,2) else (.929,):
            run(y,a0-.419,a0,z0+dz,z0+dz)
            run(y,a0,b0,z0+dz,z1+dz)
            run(y,b0,b0+.364,z1+dz,z1+dz)
            for x,z,s in ((a0-.419,z0+dz,-1),(b0+.364,z1+dz,1)):
                for t in np.arange(4)*pi/8:
                    beam((x+s*.067*sin(t),y,z-.067*(1-cos(t))),(x+s*.067*sin(t+pi/8),y,z-.067*(1-cos(t+pi/8))),.027,rail,8)
        bottom=.277 if i in (1,2) else .866
        for x,z in ((a0-.486,z0),(b0+.431,z1)):
            cyl(x,y,z+.862-bottom*.5,.027,bottom+.029,rail,9)
        for j in range(5):
            t=j*.25
            x=a0+(b0-a0)*t;z=z0+(z1-z0)*t
            ground=z0-min(n,max(0,int((x-a)/step)))*dh
            cyl(x,y,.5*(ground+z+.875),.026,z+.995-ground,rail,8)
            cyl(x,y,ground+.029,.065,.057,ug.steel,8)
def slab(a,b,l,r,z):
    assert a<b and l<r
    box((a+b)/2,(l+r)/2,(z+42.37)/2,b-a,r-l,z-42.37,deck)
    nx,ny=max(1,round((b-a)/.764)),max(1,round((r-l)/.48))
    # Large flags with weathered, narrow mortar joints, no gaps to terrain.
    for j in range(ny):
        d=.5*(j%2)
        for i in range(-1 if d else 0,nx):
            x=a+(b-a)*max(0,i+d)/nx;u=a+(b-a)*min(nx,i+1+d)/nx
            y=l+(r-l)*(j+.5)/ny
            box((x+u)/2,y,z-.0335,u-x-.004,(r-l)/ny-.004,.069,R.choice(stones))
def landings():
    group('00  /  Raised landings',True)
    slab(-16.625,-7.416,-61.464,-54.556,52.812)
    slab(-16.454,-9.033,-62.067,-61.464,52.812)
    slab(-4.268,-2.664,-61.372,-56.397,51.162)
    slab(1.113,3.698,-60.694,-56.11,49.362)
    slab(3.698,4.147,-59.154,-56.11,49.362)
    slab(4.147,5.728,-57.912,-56.11,49.362)
    slab(2.531,5.728,-56.11,-48.316,49.362)
    slab(9.116,12.741,-57.683,-49.414,47.708)
    # Splay each landing to the stone coping. These corner triangles are
    # exposed where the flights turn and the boundary bends outwards.
    prism([(12.733,-57.722),(12.893,-57.72),(13.62,-56.412),(14.138,-54.544),(12.733,-54.544)],42.457,47.708,deck)
    prism([(3.664,-59.244),(3.861,-59.237),(4.201,-58.728),(5.709,-57.987),(5.71,-57.855),(3.667,-57.865)],42.435,49.357,deck)
    prism([(1.085,-56.281),(2.737,-56.291),(2.703,-54.271),(1.085,-54.27)],42.434,49.348,deck)
    prism([(-2.733,-61.397),(-2.345,-61.408),(-.607,-60.737),(-2.737,-60.737)],42.486,51.151,deck)
    slab(16.762,20.314,-54.632,-47.613,45.904)
    slab(16.305,16.762,-49.487,-47.613,45.904)
    # A small fan of slabs makes the transition between the DTM road
    # surface and the first horizontal tread.
    a,b,z0,z1,n,l,r=cg.Y_FLIGHT
    steps=np.linspace(l-.049,r+.008,9)
    for x,u in zip(steps,steps[1:]):
        def f(v,t):
            y=b+t*2.089;end=footing.here(v,b+2.089)+.003
            return v,y,z1+max(0,(t-.221)/.779)*(end-z1)
        for i in range(5):
            p=[f(x,i/5),f(u,i/5),f(u,(i+1)/5),f(x,(i+1)/5)]
            face(p,R.choice(stones))
            for j in (1,3):
                s=p[j];k=p[(j+1)%4]
                face([k,s,(*s[:2],s[2]-.5),(*k[:2],k[2]-.5)],grit)
def retaining(line,heights,mat,lib=False,wide=.258):
    assert len(line)==len(heights)
    for k,(a,b) in enumerate(zip(line,line[1:])):
        with ug.elevation(a,b) as w:
            z=heights[k];h=heights[k+1]
            half=wide/2
            ug.xz_block([(-.028,41.765),(w+.028,41.765),(w+.028,h-.071),(-.028,z-.071)],-half,wide,mat)
            n=max(1,round(w/.642))
            for i in range(n):
                l=w*i/n;r=l+w/n;u=z+(h-z)*i/n;t=u+(h-z)/n
                ug.xz_block([(l+.002,u-.121),(r-.002,t-.121),(r-.002,t),(l+.002,u)],-half-.039,wide+.078,kerb)
            if lib:
                beam((0,0,z+.347),(w,0,h+.347),.029,rail)
                for x in np.linspace(.017,w-.016,max(2,ceil(w/1.4)+1)):
                    cyl(x,0,z+(h-z)*x/w+.17,.019,.357,rail,7)
def walls():
    group('06  /  Retaining walls · Woodland side')
    L=lambda i:geo.local(next(q['pts'] for q in city['roads'] if q['id']==i)).tolist()
    # Curved head wall facing Woodland. Stop at the graded path, leaving
    # the former vehicle access open.
    raw=L(1154780487)
    points=raw[:14]+[[-2.386,-61.396],[-.666,-60.902],[3.713,-60.693],[3.832,-59.185],[4.196,-58.759],[5.718,-58.018],[6.333,-57.918],[12.851,-57.791],[13.629,-56.414],[14.171,-54.808],[16.764,-54.703],[20.427,-54.692]]
    # The upper pavement overhangs a much lower service court. The DTM
    # interpolates between them. Keep a level strip behind the rail.
    group('00  /  Woodland footway',True)
    skirt=raw[:14]+[[-2.42,-61.431]]
    def pace(y):return 52.797+max(0,-y-67.01)*.091
    skirt=[(x,y,pace(y)) for x,y in skirt]
    # Deliberately use a triangulated strip, not a concave non-planar ngon.
    for j in range(14):
        a,b=skirt[j:j+2]
        def rim(q):return (-13.352,q[1],footing.here(-13.352,q[1])+.004)
        # At a horizontal tangent use the arc chord to bound the paving.
        if b[1]>a[1]:
            face([rim(a),a,b],deck)
            face([rim(a),b,rim(b)],deck)
            face([a,(*a[:2],43.989),(*b[:2],43.989),b],clay)
    a=skirt[0];b=rim(a);c=(b[0],b[1]-1.768,footing.here(b[0],b[1]-1.768)+.004)
    d=(a[0],a[1]-1.768,footing.here(a[0],a[1]-1.768)+.004)
    face([b,c,d,a],deck)
    group('06  /  Retaining walls · Woodland side')
    retaining(points,[max(53.37,pace(p[1])+.617) for p in raw[:12]]+[52.69,52.336,51.84,51.152,50.14,50.137,50.131,50.116,49.862,48.363,48.321,48.088,46.515,46.514],clay,True)
    retaining([[-9.043,-62.074],[-9.047,-61.472],[-7.416,-61.479],[-4.268,-61.479],[-2.404,-61.472]],[53.436,53.436,53.436,51.869,51.845],clay,True)
    group('07  /  Lower courts and low walls')
    retaining([[5.708,-51.546],[8.532,-51.517],[9.171,-51.517],[9.181,-49.426],[12.694,-49.349],[16.202,-49.331],[16.216,-47.482],[16.216,-42.703],[16.217,-41.693]],
              [50.017,48.656,48.372,48.366,48.366,46.796,46.56,44.193,44.186],wall,True)
    retaining([[20.437,-54.63],[20.427,-47.615],[20.465,-42.721],[20.481,-41.689]],[46.513,46.519,44.24,44.236],clay,True)
    retaining([[2.639,-48.244],[5.692,-48.245],[5.708,-51.546]],[50.068,50.064,50.034],wall,True)
    retaining(L(1154780453)[3:],[49.876,49.471,44.981,44.98],clay)
    retaining(L(1154780454)[2:],[48.224,48.134,47.967,47.838,47.64],wall)
    for i in (1154780455,1154780456):
        line=L(i)
        retaining(line,[footing.here(*p)+.631 for p in line],wall)
def fittings():
    group('08  /  Lighting, bins and grates')
    for x,y,z in ((-8.421,-61.48,53.436),(3.726,-60.657,50.14),(12.669,-57.731,48.369),(20.391,-54.654,46.512),(20.445,-47.834,46.511),(16.21,-42.897,44.271)):
        cyl(x,y,z+.662,.045,1.355,base,9)
        cyl(x,y,z+.065,.096,.157,base,9)
        cyl(x,y,z+1.302,.189,.228,glass,12,.251)
        cyl(x,y,z+1.441,.286,.091,base,12,.157)
        for j in range(4):
            cyl(x,y,z+1.19+j*.071,.245,.018,base,12)
    for x,y,z,theta in ((-15.883,-58.881,52.814,-.015),(17.332,-48.858,45.908,pi*.5),(11.433,-50.33,47.715,0)):
        with frame(x,y,z,theta):
            box(0,0,.003,.485,.514,.009,base)
            for i in range(11):box(.04*(i-5),0,.007,.026,.436,.014,ug.iron)
            for d in (-1,1):box(0,.147*d,.011,.444,.022,.009,ug.lead)
    for x,y,z in ((-9.928,-56.876,52.814),(16.885,-33.853,footing.here(16.885,-33.853))):
        cyl(x,y,z+.47,.268,.933,base,16)
        cyl(x,y,z+.976,.317,.114,base,16,.291)
        cyl(x,y,z+1.034,.232,.018,ug.shadow,16)
        for a in np.arange(18)*pi/9:
            box(x+.268*cos(a),y+.268*sin(a),z+.496,.027,.07,.774,ug.mahog,a)
def build():
    R.seed(1154780466);palette()
    landings()
    for j,f in enumerate(cg.X_FLIGHTS):
        flight(f,'0'+str(j+1))
    a,b,z,h,n,l,r=cg.Y_FLIGHT
    with frame(0,0,0,pi*.5):flight((a,b,z,h,n,-r,-l),'05')
    walls()
    fittings()
