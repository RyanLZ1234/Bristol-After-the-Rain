"""Fort boundary at University Walk, on the south side of OSM 103009757.
Rubble is laid from the outer toe, coping is at the actual bank edge.
"""
from north_street import *
from wood_masonry import run,lime
from walk_leaves import sprig,frost
from north_gardens import branch,bark
import numpy as np
from tyndall_ground import plate
stain=colours('Fort / Pennant caps','756D62 71685A 867669 817468 776C5D 796E64','stone.tread')

def frontage(x,y):
    return -296<x<-152.1 and 252.<y<328.37

def sound(x,y,dx,dy):
    z=floor_z(x+.492*dx,y+.492*dy)
    behind=floor_z(x-.424*dx,y-.424*dy)
    # Cap the garden, allow scattered coping to break over the crown.
    return max(z+1.829+.109*sin(.265*x)+.054*cos(y*.487),behind+.258)+.049

def length(p,q,r,dress=True):
    x,y,z,h=p;X,Y,Z,H=q
    w=hypot(X-x,Y-y)
    if w<.038:return
    yaw=atan2(Y-y,X-x)
    u,v=sin(yaw),-cos(yaw)
    d=floor_z(x+.414*u,y+.414*v)-.137
    D=floor_z(X+.414*u,Y+.414*v)-.137
    wall_run((x,y,min(z,d-.24),h),(X,Y,min(Z,D-.24),H),.428,r.choice(lime),top=0)
    with frame(x,y,0,yaw):
        if dress and w>.161:run(0.,w,d,D,h,H,-.218,r,1.194)
        n=max(1,round(w/.471))
        for i in range(n):
            a=w*i/n+.005;b=w*(i+1)/n-.005
            def height(x):return h+(H-h)*x/w
            dy=r.uniform(-.014,.014);offset=r.uniform(.083,.119)
            ramp=[(t,j,height(t)+offset) for t,j in [(a,-.266+dy),(b,-.266+dy),(b,.266),(a,.266)]]
            plate(ramp,.162,r.choice(stain))
        if r.random()<.322:
            # Ivy branches cross the coping from the lawn, then trail down.
            a=r.uniform(.062,w-.042);length=r.uniform(.264,.872)
            y0=r.uniform(.1,.24)
            stem=(a,y0,h+(H-h)*a/w+.172)
            for j in range(12):
                t=(j+1)/12
                p0=(a+.059*sin(t*6),max(-.311,y0-t*1.858),h+(H-h)*a/w+.194-max(t-.262,0.)*length)
                beam(stem,p0,.0034,bark,5)
                if j%2==0:sprig(*p0,r,frost,.681)
                stem=p0
        if (sin(x*.41)+cos(y*.236)+r.uniform(-.793,.522))>-.143:
            for j in range(max(3,round(w/.174))):
                a=r.random()*w;b=r.uniform(.144,.533)
                top=height(a)
                base=floor_z(x+cos(yaw)*a-u*b,y+sin(yaw)*a-v*b)
                az=r.uniform(-.087,.085)
                tip=(a+az,b-.121,top+r.uniform(.121,.517))
                beam((a,b,min(base,top)-.319),tip,.015,bark,5,.004)
                for k in range(3):
                    branch(tip[0]+r.uniform(-.08,.08),tip[1]+r.uniform(-.073,.067),tip[2]-.125*k,r,frost[:6],r.uniform(.756,1.025))
                if j%2==0:sprig(*tip,r,frost,1.128)
