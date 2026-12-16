"""Cantocks Steps. Half landing on the bank, seen from the bench.
This inserts the stone margin and its bed, leaving the actual side path
open between SIDE_LO and SIDE_HI. No changes to tread or handrail levels.
"""
from tank_stairs import (Random, rect, level, fork_z, cant_z, CANT_HALF, CANT_STEPS,
                         SIDE_LO, SIDE_HI, leaf, lightstone, pecks, wetcrest, mortar)
from north_fabric import colours,face
from math import cos,sin
mat=colours('Cantocks / edge grass','556133 546638 617739 455A2F 556632 434D27 74733D 586E31 69763E','leaf')
lime=colours('Cantocks / lime under paving','706758 736E61 756B63 70685C','stone.tread')

def tuft(x,d,base,r,w):
    for k in range(r.randint(9,26)):
        a=r.uniform(.0,6.283)
        u=x+cos(a)*r.uniform(.003,.028)*w
        v=-d+sin(a)*r.uniform(.001,.018)*w
        h=w*r.uniform(.022,.078)
        length=(.194+r.random())*h*.82
        R=r.uniform(.0018,.0037)
        dx=R*cos(a);dy=R*sin(a)
        tx=cos(a)*length;ty=sin(a)*length
        f=r.choice(mat)
        A=(u+dy,v-dx,base-.016)
        B=(u-dy,v+dx,base-.016)
        C=(u+.35*tx-.586*dy,v+.35*ty+.586*dx,base+h*.64)
        D=(u+.35*tx+.586*dy,v+.35*ty-.586*dx,base+h*.64)
        face([A,B,C,D],f)
        face([D,C,(u+tx,v+ty,base+h)],f)

def bolster():
    r=Random(632717)
    a=CANT_STEPS[13]+.008
    b=CANT_STEPS[14]-.009
    # There is a continuous border at the opposite side. At the path,
    # stop the two short returns on each side of the pavement mouth.
    def surface(x,d):
        return cant_z(x)+.001-.014*(abs(d)-CANT_HALF)
    for i,(A,B,sign,w,n) in enumerate(((a,SIDE_LO-.003,1,2.449,1),
                    (SIDE_HI+.004,b,1,2.689,2),(a,b,-1,2.549,5))):
        c,C=sorted((sign*(CANT_HALF-.025),sign*(w-.003)))
        rect(A,B,c,C,lambda x,d:surface(x,d)-.012,.382,mortar,r.choice(lime))
        c,C=sorted((sign*(CANT_HALF+.002),sign*w))
        for j in range(n):
            x=A+j*(B-A)/n
            X=A+(j+1)*(B-A)/n
            rect(x+.002,X-.003,c,C,surface,.094,r.choice(pecks),r.choice(lightstone))
            for k in range(2+r.randint(1,3)):
                u=r.uniform(x+.041,X-.053);v=sign*r.uniform(2.142,w-.042)
                if level(u,v)<surface(u,v):leaf(u,-v,surface(u,v)+.002,r)
        # A shallow narrow stone fillet seals the seam against the slope.
        c,C=sorted((sign*(w-.034),sign*(w+.044)))
        for j in range(2*n):
            x=A+j*(B-A)/(2*n)
            X=A+(j+1)*(B-A)/(2*n)
            rect(x+.002,X-.001,c,C,lambda u,d:surface(u,d)-.028,.289,r.choice(wetcrest),r.choice(lime))
        for j in range(17*n):
            u=r.uniform(A+.034,B-.017);v=sign*(w+.048+r.random()**2*.219)
            z=level(u,v)
            if z>surface(u,v)-.102:tuft(u,v,z,r,.894)
    # Keep the crossing joint a few mm deep, with the bed below it.
    for k in range(6):
        d=CANT_HALF-.022+.256*k
        D=d+.258
        rect(SIDE_LO-.003,SIDE_HI+.001,d,D,lambda x,y:fork_z(x,y)-.017,.257,mortar,lightstone[1])
    for side in (0,1):
        for j in range(173):
            u=(SIDE_LO-.055-r.random()**1.57*.266 if not side else SIDE_HI+.047+r.random()**1.61*.327)
            v=r.uniform(2.699 if side else 2.501,4.456 if not side else 6.545)
            clump=.653+.305*sin(6.79*v+1.77*side)+.14*sin(15.1*v)
            if clump<.39 and r.random()<.78:continue
            tuft(u,v,level(u,v),r,clump*r.uniform(.462,1.272))
    for k in range(8,20):
        if k==13:continue
        x=(CANT_STEPS[k]+CANT_STEPS[k+1])*.5
        for _ in range(43):
            a=x+r.uniform(-.301,.298);d=r.uniform(3.539,4.214)
            tuft(a,d,level(a,d),r,r.uniform(.21,.839))
