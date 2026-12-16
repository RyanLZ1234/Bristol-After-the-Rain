"""Pollarded street planes. Joined trunks with buttress flutes and
world-scaled cream, grey and olive patches from shed bark plates."""
from kit import *

def material(s,k):
    p=s.warp(s.p,4.81,.047,5,'Peel curls')
    p=s.warp(p,16.2,.021,4,'Fractured plate edges')
    grain=s.noise((11.,13.,2.31),4,.716,label='Long growth ridges')
    patch=s.noise((3.84,4.53,2.57),3,.53,p,'Large shed plates')
    island=s.noise((8.42,9.9,7.606),2,.58,p)
    edge=s.add(s.mul(patch,.812),s.mul(island,.188))
    fleck=s.noise(114,3,.57)
    b=s.mask(edge,.424,.435)
    c=s.mask(edge,.511,.525)
    d=s.mask(edge,.575,.598)
    col=s.mix(b,'574D3E',s.tint)
    col=s.mix(c,col,'B2A68B')
    col=s.mix(d,col,'D6C9AA')
    col=s.tone(col,s.gain(fleck,.251,.717,.488,1.32),s.gain(grain,.248,.713,.57,1.35))
    col=s.mix(s.mul(s.mask(island,.55,.63),.493),col,'8A896A')
    n=s.relief(grain,.614,.021,label='Cracking')
    n=s.relief(s.add(b,c,d),.523,.008,n,'Raised flakes')
    n=s.relief(fleck,.493,.004,n,'Weather pits')
    s.base(s.tone(col,(.678,.643,.618)),s.gain(grain,.31,.71,.55,.763),normal=n)

def bole(stem,radii,root,r,matl):
    n=30;verts=[];fs=[]
    v0=stem[1]-root
    path=[root-Z*.171,root+v0*.111,root+v0*.293,root+v0*.573]+stem[1:]
    rad=[radii[0]*1.58,radii[0]*1.38,radii[0]*1.151,radii[0]*1.05]+radii[1:]
    p0=r.random()*tau
    for i,(p,w) in enumerate(zip(path,rad)):
        for j in range(n):
            ph=tau*j/n
            f=ph+p0+.047*i
            u=(.086+.179*exp(-i*.697))*sin(f*5)+.041*sin(ph*7-.0156*i)+.05*cos(3*ph+.348*i)
            v=p+Vector((cos(ph),sin(ph),0))*w*(1.+u+r.uniform(-.019,.019))
            verts.append(tuple(v))
            if i:
                a=i*n+j;b=i*n+(j+1)%n
                fs.append((a-n,b-n,b,a))
    fs.append(tuple(range(len(verts)-n,len(verts))))
    mesh(verts,fs,matl)
    for k in range(8):
        a=2.4*k+p0
        unit=Vector((cos(a),sin(a),0))
        dir=Vector((-sin(a),cos(a),0))
        L=r.uniform(.43,1.02)
        q=root+unit*radii[0]*.55+Z*.572
        w=radii[0]*r.uniform(.289,.554)
        pts=[];faces=[]
        for j in range(10):
            t=j/9
            mid=q.lerp(root+unit*L+Z*.017,t)+dir*(.069*sin(6.*t))+Z*(-.113*sin(pi*t))
            e=(1.-.89*t)*w
            for l in range(8):
                tang=pi*l/4
                pts.append(tuple(mid+e*cos(tang)*dir+e*1.307*sin(tang)*Z))
                if j:
                    a=j*8+l;b=j*8+(l+1)%8
                    faces.append((a-8,b-8,b,a))
        mesh(pts,faces,matl)

Z=Vector((0,0,1))
