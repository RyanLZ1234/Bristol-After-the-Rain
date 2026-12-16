"""Close-range mixed ragstone on the Woodland Road boundary and bays."""
from north_fabric import *
facecol=colours('Woodland / breccia',
    '7F5242 854D38 8A4F3C 875140 805447 754832 825648 714E3B 806051 8B6454 7C5141 624841 7E624A 775B4A 645650 715C4E 877462 886B5A 705443 7B5C4C 746357 896452 72432D 8F523A','stone.split')
pool=colours('Woodland / foot of garden wall','46473B 5B5444 574736 5E5141 504636 635145 565342 413D37 68523F','stone.split')
lime=colours('Woodland / old pointing','918371 91806C 8A7969 9D8C77 796A5C 9D8B78 8C7C69','stone.coping')
wash=colours('Woodland / mortar repairs','9A8C71 917C60 9F8E7A 8B735D 867057 958064 81624C','stone.portland')

def clip(path,a,b,c):
    # Clip convex cells in wall coordinates. The actual chipped margin
    # is applied on the wall-normal axis afterwards.
    if not path:return []
    result=[]
    x,y=path[-1];h=x*a+y*b-c
    for X,Y in path:
        H=X*a+Y*b-c
        if (h>0)!=(H>0):
            u=h/(h-H);result.append((x+u*(X-x),y+u*(Y-y)))
        if H<=0:result.append((X,Y))
        h=H;x=X;y=Y
    return result

def stone(loop,y,r,col,deep):
    # Slightly broken arrises, tight near the joint and less regular
    # on the rock face. Seams share one filled backing.
    a=sum(x for x,z in loop)/len(loop)
    b=sum(z for x,z in loop)/len(loop)
    bevel=r.uniform(.003,.012)
    ring=[]
    for p,q in zip(loop,loop[1:]+loop[:1]):
        if dist(p,q)<.009:continue
        f=r.uniform(.061,.253)
        ring.extend([(p[0]*(1.-t)+q[0]*t,p[1]*(1.-t)+q[1]*t) for t in (f,1.-f*.729)])
    if len(ring)<4:return
    vs=[];n=len(ring)
    for x,z in ring:
        d=max(.0001,hypot(x-a,z-b))
        b0=min(.41,r.uniform(.0039,.0092)/d)
        b1=min(.83,b0+r.uniform(.63,1.51)*bevel/d)
        vs.append((x+(a-x)*b0,y+.005,z+(b-z)*b0))
        vs.append((x+(a-x)*b1,y-deep*r.uniform(.62,1.14),z+(b-z)*b1))
    vs.append((a,y-deep*r.uniform(.812,1.393),b))
    fs=[]
    for i in range(n):
        j=(i+1)%n
        fs.append((2*i,2*j,2*j+1,2*i+1))
        fs.append((2*i+1,2*j+1,2*n))
    mesh(vs,fs,col)

def run(a,b,z,Z,t,T,y,r,scale=1.,foot=True):
    # Staggered centres with a few double-width stones, pockets of
    # relaid lighter rock and darker fragments at downpipes and damp bases.
    if b-a<.073 or min(t-z,T-Z)<.043:return
    w=b-a;h=max(t,T)-min(z,Z)
    sx=.241*scale;sz=.156*scale
    nx=max(1,round(w/sx));ny=max(1,round(h/sz))
    pts={}
    for j in range(-1,ny+1):
        for i in range(-1,nx+1):
            if r.random()<.128:continue
            x=i+.288+.388*(j%2)+r.uniform(-.347,.323)
            q=j+.515+r.uniform(-.354,.326)
            pts[i,j]=(x,q)
    kx=w/nx;ky=h/ny;minz=min(z,Z)
    phase=r.uniform(-pi,pi)
    for (i,j),(x,q) in pts.items():
        up=[(x-2,q-2),(x+2,q-2),(x+2,q+2),(x-2,q+2)]
        for ix in range(i-2,i+3):
            for jx in range(j-2,j+3):
                if (ix,jx)not in pts or (ix==i and jx==j):continue
                X,Q=pts[ix,jx];u=X-x;v=Q-q
                if u*u+v*v<8.103:up=clip(up,u,v,(u*(x+X)+v*(q+Q))*.5)
        up=[(p*kx,h0*ky+minz)for p,h0 in up]
        for A,B,C in ((-1,0,-.002),(1,0,w-.002),((Z-z)/w,-1,-z),((t-T)/w,1,t)):
            up=clip(up,A,B,C)
        if len(up)<3:continue
        area=.5*abs(sum(p[0]*v[1]-p[1]*v[0]for p,v in zip(up,up[1:]+up[:1])))
        if area<.00092:continue
        surface=q*ky+minz
        damp=surface-z-(Z-z)*x/nx
        hue=sin(x*.337+.39*q+phase)+.47*cos(q*.72+phase)+r.uniform(-.819,.9)
        if foot and damp<r.uniform(.031,.415) and r.random()<.81:clr=r.choice(pool)
        elif hue<-.967 and r.random()<.66:clr=r.choice(facecol[11:19])
        elif hue>.596:clr=r.choice(facecol[0:11])
        elif r.random()<.091:clr=r.choice(wash)
        else:clr=r.choice(facecol)
        if r.random()<.034:clr=r.choice(pool)
        # Split the longer cells into tight uneven shards. Some of these
        # narrow packing pieces are pushed further into the pointing.
        if area>.038*scale**2 and r.random()<.46:
            angle=r.uniform(-.67,.67)
            h0=sum(v+angle*dx for dx,v in up)/len(up)+r.uniform(-.037,.031)
            for side in (1.,-1.):
                piece=clip(up,angle*side,side,h0*side)
                if len(piece)>=3:
                    stone([(a+q0,v)for q0,v in piece],y,r,clr if side>0 else r.choice(facecol),r.uniform(.004,.021)*scale)
        else:stone([(a+q0,v)for q0,v in up],y,r,clr,r.uniform(.007,.023)*scale)

def ridge(w,t,T,r,material):
    # Round-backed clay brick copings. Each cap has a full rear return.
    n=max(1,round(w/.101))
    slope=(T-t)/w
    for j in range(n):
        x=w*j/n+.004;X=w*(j+1)/n-.004
        drop=r.uniform(-.006,.005)
        if r.random()<.02:drop-=.033
        for k in range(2):
            center=.073+k*.276
            ring=[(center-.135,-.145),(center+.135,-.145)]
            ring.extend((center+.135*cos(a),-.073+.135*sin(a))for a in np.linspace(0,pi,9))
            vs=[(loc,v,t+slope*loc+z+drop)for loc in (x,X) for v,z in ring]
            m=len(ring);faces=[tuple(range(m-1,-1,-1)),tuple(range(m,2*m))]
            faces.extend((i,(i+1)%m,m+(i+1)%m,m+i)for i in range(m))
            mesh(vs,faces,r.choice(material))
