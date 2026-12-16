"""Small garden trees at Cantocks. Reserve the distant taxus meshes
for distant trees. Leaves follow the twigs in 3-D and have no hidden ball.
Templates are shared across the precinct; all dimensions are in metres.
"""
from math import pi,tau,sin,cos,sqrt
from random import Random
from mathutils import Vector
from north_gardens import instance
from north_fabric import *
from tank_axis import CANT
from north_course import route
from north_street import floor_z
import kit
bark=colours('Cantocks / garden bark','57483A 514239 54473C 565046 443529 483E31','bark')
silver=colours('Cantocks / lichens','655F4F 726458 706354 807468 6C6650 736855','bark')
oak=colours('Cantocks / green oak','2D3C26 37432B 34412A 343D28 364432 485632 405230 4D5E37 3D532F 495B31 5A6A45 515B37','leaf')
autumn=colours('Cantocks / last russet','735329 695931 734724 7C562E 836035 835927 795037 614A27 744F32 705E34 816C3D 655732','leaf')
birch=colours('Cantocks / birch','514B32 454529 685732 514831 50482D 634B30 626729 796734 89692E 8C732E 73723A 585127','leaf')
shoot=m('Cantocks / winter twig','433528','bark')
Z=Vector((0,0,1))
def yaw(a):return Vector((cos(a),sin(a),0))
def tree(kind):
    r=Random(359477+kind*777)
    U=r.uniform
    tone=(oak,autumn,birch)[kind]
    foliage=(.978,.493,.227)[kind]
    primary=r.choice(bark)
    def twig(P,Q,n,full):
        # Keep most leaves between 42 mm and 109 mm long even on the
        # large foreground tree. A shallow crease distinguishes the two faces.
        T=Q-P;A=U(0,tau)
        B=r.randrange(4)
        pts=[];faces=[];col=[]
        for j in range(n):
            if r.random()>full:continue
            base=P+T*((j+.6)/n)
            a=A+j*2.958+U(-.28,.26)
            aim=(yaw(a)*.733+T.normalized()*.674+Z*U(-.81,.38)).normalized()
            twist=aim.cross(Z).normalized()
            axis=aim.cross(twist)
            twist=twist+axis*U(-.79,.62)
            L=U(.048,.114);W=L*U(.153,.31)
            i=len(pts)
            for f,k,d in [(0.,0.,0.),(.29,-.83,.084),(.61,-1.,.061),(.83,-.654,.086),(1.,0.,-.026),
                          (.656,1.,.067),(.318,.852,.036),(.49,0.,-.023)]:
                pts.append(tuple(base+aim*(f*L)+twist*(k*W)+axis*(L*d)))
            mat=tone[(B+r.randint(0,7))%len(tone)]
            faces.extend([tuple(i+l for l in face)for face in [(0,1,2,7),(7,2,3,4),(7,4,5),(0,7,5,6)]])
            col.extend([mat]*4)
        if faces:mesh(pts,faces,col)
    def path(P,Q,R,H,thick=7):
        # Slightly overlapping ends remove light leaks at crotches.
        a=(Q-P).normalized()
        beam(tuple(P-.361*R*a),tuple(Q+.272*H*a),R,primary if R>.014 else shoot,thick,H)
    def plume(O,D,L):
        a=U(-pi,pi)
        for k in range(4):
            S=O.copy()
            D=(D+.146*Z+yaw(a+k*2.412)*U(.217,.431)).normalized()
            O+=D*(.253*L)
            path(S,O,.0079-k*.0014,.0067-k*.0015,5)
            twig(S,O,7,foliage*.66)
            if k and r.random()<.09:continue
            for i in [-1,1,0] if k==3 else [-1,1]:
                b=a+2.429*k+i*1.929
                F=(D*.61+yaw(b)*.679+Z*U(-.44,.61)).normalized()
                m=O+F*U(.146,.287)
                path(O,m,.0039,.0016,4)
                twig(O,m,10,foliage)
                for v in (1,-1):
                    A=O.lerp(m,.62 if v==1 else .49)
                    d=(F*.427+yaw(b+v*1.345)*.72+Z*U(-.4,.4)).normalized()
                    t=A+d*U(.104,.211)
                    path(A,t,.0026,.0012,4)
                    twig(A,t,7,foliage)
    def fork(P,D,L,R,k):
        a=U(-pi,pi)
        n=4 if k>0 else 6
        for j in range(n):
            f=(j+1)/n
            d=yaw(a+2.45*j)
            D=(D+Z*U(-.048,.166)+d*U(.078,.221)).normalized()
            q=P+D*U(.87,1.14)*L/n
            path(P,q,R*(1.-.81*j/n),R*(1.-.81*f),max(5,10-2*k))
            P=q
            if j==0 and k==0:continue
            if j+1!=n and r.random()<.137 and k<2:continue
            G=(D*.784+d*U(.47,.983)+Z*U(-.21,.353)).normalized()
            if k<2:
                c=.817-.423*f
                fork(P.copy(),G,L*c*U(.731,1.079),R*U(.43,.53)*(1.26-.707*f),k+1)
            else:plume(P.copy(),G,U(.211,.497))
    P=Vector((.0,.0,-.31));az=U(-pi,pi)
    foot=[(-.31,.208),(.04,.191),(.258,.161),(.736,.148),(1.208,.137),(1.591,.133),(1.947,.143),(2.091,.139)]
    pts=[]
    for j,(z,b) in enumerate(foot):
        center=yaw(az)*(.061*z+.023*z*z)+yaw(j*1.856)*.014
        center.z=z
        pts.append(center)
        if j:
            path(P,center,foot[j-1][1],b,18)
            for k in range(16):
                A=U(0,tau);t=U(.06,.941)
                q=P.lerp(center,t)+yaw(A)*(b*t+foot[j-1][1]*(1-t))*.976
                v=yaw(A+pi*.5)
                p=[tuple(q+v*u+Z*d)for u,d in [(.0,.028),(.033,.011),(.031,-.011),(-.028,-.02),(-.024,.015)]]
                face(p,r.choice(silver)if k%5==0 else r.choice(bark))
        P=center
    for j in range(8):
        d=yaw(j*.786)
        path(pts[2],pts[1]+d*.318-Z*.034,.098,.047,8)
    for i in range(10):
        a=2.418*i+az+U(-.186,.269)
        phi=.14+U(.81,1.172)*(i/10)**.711
        Q=pts[-1] if i<5 else pts[-r.randrange(1,4)]
        aim=(yaw(a)*sin(phi)+Z*cos(phi)).normalized()
        fork(Q.copy(),aim,4.18-.197*i+U(-.31,.24),.081-.00262*i,0)
def sites():
    #  x       d      height  variant  canopy width scale
    garden=[(*CANT.local(*route("Walk").world((s,d))[:2]),h,k,w) for s,d,h,k,w in [
        (272.92,-9.93,7.863,1,.888),(279.691,-10.095,6.752,0,.787),
        (298.14,-13.021,11.928,2,1.138),(305.712,-13.482,13.84,1,1.158),
        (309.431,-9.144,8.962,0,.898)]]
    return [(8.857,-4.65,7.483,0,.864),(-.439,12.22,8.311,0,.957),
            (3.248,-7.162,8.766,1,.801),(7.22,4.981,7.803,2,.869),
            (24.71,-5.061,9.767,2,1.051),(13.617,5.146,6.792,1,.781),
            (25.227,4.75,9.721,2,1.121),(19.654,4.21,7.517,0,.893)]+garden
def build():
    # kit.mesh emits a complete object whenever an accumulated block
    # exceeds 65k faces. Reuse *all* emitted chunks with a common basis.
    import bpy
    from north_gardens import GARDEN
    group=kit.coll(GARDEN)
    pool={};r=Random(6223411)
    import lodge_plant
    roots=[('Cantocks',*CANT.point(x,d),x,d,h,k,w) for x,d,h,k,w in sites()]
    roots.extend(('Lodge',X,Y,X,Y,h,k,w) for X,Y,h,k,w in lodge_plant.crowns())
    import oat_plant
    roots.extend(('Oatley',X,Y,X,Y,h,k,w) for X,Y,h,k,w in oat_plant.crowns())
    for place,X,Y,x,d,h,k,w in roots:
        name=place+' / fine crown '+str(k)
        first=k not in pool
        if first:
            key=(GARDEN,name)
            prior={v.as_pointer() for v in group.objects}
            kit.setgroup(*key)
            tree(k)
            kit.commit(key)
            chunks=[(v,v.location.copy()) for v in group.objects if v.as_pointer() not in prior]
            def top(ob):
                vs=np.empty(3*len(ob.data.vertices),dtype='f')
                ob.data.vertices.foreach_get('co',vs)
                return float(vs[2::3].max())
            peak=max(p.z+top(v) for v,p in chunks)
            if not 4.<peak<11.:raise ValueError((k,peak,len(chunks)))
            pool[k]=(chunks,peak)
            print('Cantocks / canopy',k,round(peak,3),len(chunks),flush=True)
        chunks,peak=pool[k]
        s=h/peak
        scale=(s*w,s*w*r.uniform(.783,1.087),s)
        a=r.uniform(0,tau)
        foot=Vector((X,Y,floor_z(X,Y)-.047))
        for j,(src,pivot) in enumerate(chunks):
            ob=src if first else bpy.data.objects.new(name,src.data)
            if not first:group.objects.link(ob)
            ob.scale=scale;ob.rotation_euler=(0,0,a)
            ob.location=foot+ob.rotation_euler.to_matrix()@Vector(tuple(t*v for t,v in zip(scale,pivot)))
            ob[place+' stem']=(x,d)
            ob['Branch index']=j
