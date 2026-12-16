"""Small pantile fields. Hip cuts sit below half-round ridge caps.
Profile and overlaps are modelled perpendicular to each eave."""
from math import hypot,sin,cos,pi,ceil,dist
from random import Random
from kit import mat,mesh,beam,face
from functools import lru_cache

@lru_cache(None)
def colours():
    return [mat('Pantile / '+h,h,'tile.clay') for h in
            ['915136','945238','9A5938','9A5737','8D533D','784532',
             '845138','77442D','A66545','905032','894C31','864833']]

def material(s,k):
    fine=s.noise(154,2,.62,label='Coarse fired clay')
    flake=s.noise(38,4,.65,label='Pitting')
    green=s.noise(8.29,4,.64,label='Lichen')
    soot=s.noise(2.03,5,.65,label='Blackening at stacks')
    patina=s.mask(s.add(s.mul(soot,.493),s.mul(green,.317),s.mul(flake,.19)),.562,.677)
    col=s.tone(s.tint,s.gain(fine,.29,.69,.712,1.173),s.gain(flake,.31,.62,.682,1.193),
               s.gain(soot,.372,.691,1.093,.469))
    col=s.mix(s.mul(patina,.783),col,s.tone('685F42',s.gain(green,.51,.716,.479,1.25)))
    n=s.relief(flake,.411,.0034)
    n=s.relief(fine,.51,.0011,n)
    s.base(col,s.gain(soot,.296,.713,.449,.709),normal=n)
    s.set('Specular IOR Level',.274)

def field(A,B,C,D,seed,pitch=.218,course=.29):
    """Horizontal eave A-B, ridge C-D (possibly one point).
    Courses share a constant pitch. Truncate at the two hip lines."""
    rng=Random(seed);palette=colours()
    u,v,h=A
    L=dist(A,B);tx=(B[0]-u)/L;ty=(B[1]-v)/L
    x=(C[0]-u)*tx+(C[1]-v)*ty
    X=(D[0]-u)*tx+(D[1]-v)*ty
    y=(C[1]-v)*tx-(C[0]-u)*ty
    z=C[2]-h
    face([A,B,D,C] if dist(C,D)>.001 else [A,B,C],palette[7])
    n=max(2,round(L/pitch));k=max(2,round(hypot(y,z)/course))
    P=L/n
    # Local S-shaped fold of a pantile. Small lengths of nearly flat
    # channel alternating with the turned lip of the neighbouring tile.
    profile=[.041,.037,.024,.013,.005,.003,.006,.012,.023,.036,.043]
    def point(t,f,dh):
        return u+tx*t-ty*y*f,v+ty*t+tx*y*f,h+z*f+dh
    for j in range(k):
        large=j/k;small=(j+1)/k
        for i in range(n):
            m=rng.choice(palette)
            if (i+1)*P<large*x or i*P>L+large*(X-L):continue
            V=[];F=[];M=[]
            tail=rng.uniform(-.0022,.0019)
            shift=rng.uniform(-.0017,.0024)
            def top(a,t):
                f=min(1.,max(.0,t/P-i))
                r=f*(len(profile)-1);p=min(int(r),len(profile)-2)
                return point(t,a,.0044+profile[p]+(profile[p+1]-profile[p])*(r-p)+shift+.012*(1.-(a*k-j)))
            for t in range(10):
                lo=P*(i+t/10.);hi=lo+P/10.
                left=max(lo,x*large);right=min(hi,L+large*(X-L))
                if right-left<.0005:continue
                m0=max(lo,x*small);m1=min(hi,L+small*(X-L))
                a=large+tail
                if m1-m0<.0006:
                    end=min(small,(hi/x if x>0 else small),
                            ((L-lo)/(L-X) if X<L else small))
                    b=max(lo,min(hi,x*end))
                    pairs=[top(a,left),top(a,right),top(end,b)]
                else:pairs=[top(a,left),top(a,right),top(small,m1),top(small,m0)]
                q=len(V);V.extend(pairs)
                F.append(tuple(range(q,q+len(pairs))));M.append(m)
                for s in pairs[:2]:V.append((s[0],s[1],s[2]-.013))
                F.append((q,len(V)-2,len(V)-1,q+1));M.append(palette[7] if t==1 else m)
            if V:mesh(V,F,M)

def caps(A,B,seed):
    rng=Random(seed)
    n=max(1,round(dist(A,B)/.345))
    def p(t):return tuple(a+(b-a)*t/n for a,b in zip(A,B))
    for i in range(n):
        beam(p(i-.009),p(i+1.008),.105,rng.choice(colours()),13,.119)
        beam(p(i+.975),p(i+1.),.118,colours()[7],13)
