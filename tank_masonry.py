"""Broken lifts of Pennant stone and brick spread across the full length
of a retaining wall. Do not align veneer joints with the support mesh.
The longer beds sag and turn independently of the gate and its coping.
"""
from math import sin,cos,hypot,dist
from random import Random
from north_fabric import *
from north_street import floor_z
from wood_masonry import stone,clip,lime
import numpy as np

stones=colours('Tankard / dark red sandstone','815547 84523F 724939 735246 834C3C 8C503B 804C39 7B483E 81543F 825342','stone.split')
ochres=colours('Tankard / garden wall','795B4B 88634F 7D6654 7A5A47 7D5B45 906854 895948 98745C','stone.split')
grey=colours('Tankard / shale','6C6256 766355 69584F 806755 66584B 746760 7A6660','stone.split')
lower=colours('Tankard / wet foot','52473F 614B3E 554537 685744 615443 6F5345 544C3C','stone.split')
repaired=colours('Tankard / fresh joints','A7957F B0957B A59078 A48F78 A89077 9C8673','stone.coping')
def bed(edge,h,H,r):
    w=edge.w
    if w<.092:return
    ground=[floor_z(*edge.point(x,.449)) for x in np.linspace(0,w,round(w/.35)+2)]
    base=min(ground)-.286
    sy=(H-h)/w
    u=base
    phase=r.uniform(0.,3.)
    def material(x,z):
        damp=z-np.interp(x*(len(ground)-1)/w,np.arange(len(ground)),ground)
        hue=.83*sin(.742*x+phase+.293*z)+.373*cos(3.817*x+.744*z)+.508*sin(6.226*z-1.618*x)+r.uniform(-.98,.99)
        if damp<.201+.161*sin(3.213*x)+r.uniform(-.134,.137)and r.random()<.897:return r.choice(lower)
        if hue<-.566:return r.choice(grey if r.random()<.917 else repaired)
        if hue<.073 or r.random()<.147:return r.choice(ochres)
        return r.choice(stones)
    # For each bed, use the same weakly undulating courses for the
    # top of one lift and the bottom of the next. Split shorter ledges
    # at different levels among the through-stones.
    def pt(x,z):
        return (x,z+.034*sin(2.47*x+.89*z)+.021*sin(4.67*x+z*2.8+phase)+.019*sin(10.13*x+z*2.637))
    with frame(*edge.place()):
        # Some areas have received fresh lime flush with the outer edges.
        n=max(1,round(w/.812))
        for j in range(n):
            a=w*j/n;b=w*(j+1)/n
            mat=repaired[3] if sin(.893*a+phase)>.551 else repaired[5]
            face([(a,-.222,base),(b,-.222,base),(b,-.222,h+b*sy),(a,-.222,h+a*sy)],mat)
            for s in range(2):
                t=a+r.random()*(b-a)
                z=r.uniform(base,h+t*sy-.222);l=r.uniform(.219,.712)
                face([(max(0.,t-l),-.2227,z+.083),(min(w,t+.302),-.2227,z-.047),
                      (min(w,t+.068),-.2227,z+.189)],r.choice(lime))
        while u<max(h,H)+.12:
            U=u+r.uniform(.173,.323)
            l=L=0.
            for j in range(1+int(w/.138)):
                if l>=w-.003:break
                t=r.choice([.226,.31,.342,.44,.33,.383,.296,.367,.201,.584,.387])
                a=r.uniform(-.042,.036)+l+t
                A=a+r.uniform(-.087,.083)
                if max(a,A)>w-.079:a=A=w
                loop=[pt(l,u),pt(a,u),pt(A,U),pt(L,U)]
                # Remove the fragments at a pitched coping.
                loop=clip(loop,-sy,1.,h)
                l,L=a,A
                if len(loop)<3:continue
                pieces=[loop]
                if r.random()<.553:
                    bias=r.uniform(-.528,.528) if r.random()<.38 else r.uniform(-.119,.113)
                    centre=sum(x*bias+z for x,z in loop)/len(loop)+r.uniform(-.034,.029)
                    pieces=[clip(loop,bias*d,d,centre*d) for d in (-1.,1.)]
                for part in pieces:
                    if len(part)<3:continue
                    def put(q):
                        if len(q)<3:return
                        x=sum(i for i,v in q)/len(q);z=sum(v for i,v in q)/len(q)
                        if abs(sum(x*v-u*y for (x,y),(u,v) in zip(q,q[1:]+q[:1])))<.0019:return
                        # Most edges lie almost flush; a few split off well
                        # forward of the pointing and retain deeper shadows.
                        depth=.0018+r.random()**3*.008
                        stone(q,-.2223,r,material(x,z),depth)
                    if t>.285 and r.random()<.318:
                        b=r.uniform(-.798,.812);mid=sum(x+b*z for x,z in part)/len(part)+r.uniform(-.063,.063)
                        for d in (-1.,1.):put(clip(part,d,d*b,d*mid))
                    else:put(part)
            u=U
