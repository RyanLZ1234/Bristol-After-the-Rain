"""Three-dimensional curled stone leaves for the Queen's Road capitals.
Use a radial cross-section normal to the growing and returning curve. The
cast shadow on the collar comes from a real underside. Units in metres.
"""
from math import pi,cos,sin,sqrt,atan2
from kit import mesh,frame
def acanthus(x,y,z,az,w,h,colour,tilt=0.):
    if h<.102:
        steps=13
        n=8
    else:
        steps=21
        n=12
    # Each section follows the same involute. Smooth shifts in amplitude
    # create paired scallops. The toothed profile is held at the edge,
    # without notches across the central spine.
    seed=.72*sin(az*2.93+z*.633)+.24*sin(x*1.4+y*9.345)
    def sample(k,j,back):
        u=k/steps
        a=j*2/n-1
        l=abs(a)
        wave=sin(pi*u)
        tooth=cos(7.16*pi*u+.163*seed+.137*a)
        r=.5*(.291+.759*wave**.79)*(.966+.163*tooth*wave)
        r*=1.-.189*u**5
        xx=a*w*r+.024*seed*u*h
        start=atan2(.37,.748)
        if u<=.60:
            q=u/.60
            rise=.748*q
            throw=.02+.185*q*q
            ang=atan2(.37*q,.748)
        else:
            ang=start+(u-.60)/.40*(3.05+.042*seed-start)
            rise=.748+.148*(sin(ang)-sin(start))
            throw=.205+.148*(cos(start)-cos(ang))
        # The underside has enough thickness to read against the sky.
        # Keep the outer face inside its local radius of curvature.
        bulge=(.069*(1.-l*l)+.022*cos(a*pi*3.25)*wave+
               .046*max(0.,1.-l*3.94)**1.3+.005*tooth*l)*w*(1.-.518*u**3)
        thickness=-h*(.051+.09*(1.-u)**2) if back else bulge
        depth=h*throw + cos(ang)*thickness
        zz=h*(rise+(.022*tooth-.042)*l*l*wave)+sin(ang)*thickness
        return (xx,-depth,zz)
    with frame(x,y,z,az,tilt):
        v=[];faces=[]
        stride=n+1
        count=(steps+1)*stride
        for back in [0,1]:
            for i in range(steps+1):
                for j in range(n+1):
                    k=len(v)
                    v.append(sample(i,j,back))
                    if i and j:
                        face=(k-1-stride,k-stride,k,k-1)
                        faces.append(face[::-1]if back else face)
        rim=list(range(stride))+[i*stride+n for i in range(1,steps+1)]
        rim+=[steps*stride+j for j in reversed(range(n))]+[i*stride for i in reversed(range(1,steps))]
        faces.extend((a,b,b+count,a+count)for a,b in zip(rim,rim[-1:]+rim[:-1]))
        mesh(v,faces,colour)

def volute(x,sign,w,colour):
    # Continuous raised spiral with shallow back cut into the capital.
    # Use a non-twisting frame with one axis along the depth of the stone.
    segments=54
    sides=12
    v=[];f=[]
    def path(u):
        a=pi*.85-u*6.37
        r=(.109-.081*u)*w
        return x+sign*r*sin(a),w*(-.126-.015*sin(a)+.098*(1-u)**9),.139*w+r*cos(a)
    for i in range(segments+1):
        u=i/segments
        a,b,c=path(u)
        aa,_,cc=path(u+.0001)
        da=aa-a;dc=cc-c
        d=sqrt(da*da+dc*dc)
        radius=(.027-.006*u**5)*w
        for j in range(sides):
            t=2*pi*j/sides
            r=radius*cos(t)
            k=len(v)
            v.append((a+r*dc/d,b+radius*sin(t),c-r*da/d))
            if i:
                l=k+1 if j+1<sides else k+1-sides
                f.append((k-sides,l-sides,l,k))
    f.extend([tuple(range(sides-1,-1,-1)),tuple(range(len(v)-sides,len(v)))])
    mesh(v,f,colour)
