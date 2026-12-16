"""Local iron casements, repair fillets and hopper catches, South Block.
All bearings are relative to the window frame, looking into +y. The stone
dressings are shared with the rest of the college. Shorter panes above the
transoms have thin green metal beads and a fixed lower section.
"""
from campus_masonry import *

patent=colours('South Block / inner bead','4F5D51 48554E 505E57 566159 555F59 51564F','paint')
putty=m('South Block / chalked putty','958D78','paint')
gasket=m('South Block / waxed joints','33362D','rubber')
oldbrass=m('South Block / oxidised catches','766542','metal')
cloud=m('South Block / obscured lower light','8C9084','paint')
dirt=m('South Block / damp stool','544B43','stone.soiled')
chalk=colours('South Block / new limestone','C0AE92 D4B996 B6A387 BAAB91 C6AF8F C4B596 B59E7D','stone.portland')
frost=colours('South Block / shaded light','728385 74817D 797F80 728681 777D7B 717877 686F71 696F72','window')
loam=m('South Block / pipe collar','675E4F','rust')
def window(x,y,w,z,Z,n,r,style=2,transom=.666):
    # Keep the random sequence for the carved surrounds independent of
    # changes to casement fittings. A continuous backing closes each opening.
    stone_lights(x,y,w,z,Z,n,r,style,transom)
    rw=Random(round(abs(1000*x+400*y+500*Z+5792)))
    with frame(x,y,0):
        t=z+transom*(Z-z)
        p=w/n
        span=p-.079
        rise=min(.469,.39*span)
        for j in range(n):
            cx=(j+.5-.5*n)*p
            inner=p-.12
            a=rw.choice(patent)
            with frame(cx,0,0):
                for b,u in ((z+.018,t-.076),(t+.04,Z-rise)):
                    f=(b+u)*.5
                    glass=rw.choice(frost)
                    if b>t:
                        # The small fixed panes are often lighter than
                        # the taller shuttered ones below.
                        skin(-inner*.5,inner*.5,b,u,glass,-.117)
                        arch_fill(0,-.117,u,inner*.5,rise-.026,glass,14,.189)
                    elif rw.random()<.45:skin(-inner*.5,inner*.5,b,u,glass,-.117)
                    for side in (-1,1):
                        X=side*inner*.5
                        bar(X,-.144,f,.034,.048,u-b+.031,a)
                        bar(X-.024*side,-.129,f,.007,.019,u-b+.004,putty)
                        bar(X+.012*side,-.178,f,.005,.027,u-b+.005,gasket)
                    for h in [b,u] if b<t else [b]:
                        bar(0,-.153,h,inner+.012,.057,.045,a)
                        bar(0,-.182,h-.012,inner,.026,.008,putty)
                    if b>t:
                        mould(0,-.154,u,inner*.5,rise-.037,.031,.04,a,14,.189)
                        bar(.013,-.182,b+.038,.126,.041,.046,gasket)
                        bar(.013,-.219,b+.048,.174,.03,.014,oldbrass)
                    else:
                        for side in (-1,1):
                            for h in (b+.161,u-.199):
                                cyl((inner*.5-.008)*side,-.179,h,.011,.119,a,7)
                        bar(0,-.167,b+.143,inner-.044,.018,.016,a)
            for side in (-1,1):
                a=cx+side*(p*.5-.064)
                bar(a,-.246,(z+Z)/2,.028,.033,Z-z+.026,rw.choice(chalk))
            for k in range(2):
                a=cx+(k-.5)*p*.5
                bar(a,-.273,z-.055,p*.5-.004,.043,.129,rw.choice(chalk))
                if rw.random()<.26:bar(a,-.297,z-.099,p*.5-.007,.012,.029,rw.choice(soot))
        for k in range(n+1):
            x0=(k-.5*n)*p
            for lo,hi in ((z,t-.048),(t+.035,Z)):
                nb=max(1,round((hi-lo)/.679))
                for j in range(nb):
                    bar(x0,-.28,lo+(j+.5)*(hi-lo)/nb,.061,.034,(hi-lo)/nb-.004,rw.choice(chalk))
        bar(0,-.285,t+.021,w+.061,.052,.032,chalkstone)
        bar(0,-.293,z-.164,w+.442,.044,.024,dirt)
def basement(x,w,r):
    # A short single obscured pane. Its cill is close to the sloping
    # footway. The adjoining oblique face is solid Pennant to ground level.
    with frame(x,0,0):
        b=57.624;z=58.119
        box(0,-.088,(b+z)*.5,w+.057,.091,z-b+.036,gasket)
        skin(-w*.5+.032,w*.5-.032,b+.037,z-.028,cloud,-.141)
        for i in (-1,1):
            box(i*(w*.5+.087),-.119,(b+z)*.5,.162,.222,z-b+.063,r.choice(chalk))
            bar(i*(w*.5-.022),-.157,(b+z)*.5,.047,.04,z-b,edge)
            bar(i*(w*.5-.048),-.165,(b+z)*.5,.009,.027,z-b,r.choice(patent))
        for t in (b+.022,z-.024):bar(0,-.157,t,w,.051,.054,edge)
        bar(0,-.129,z+.076,w+.431,.246,.155,r.choice(chalk))
        bar(0,-.149,b-.041,w+.245,.279,.084,dirt)
        for u in [-.33,.342]:bar(u,-.158,b+.029,.117,.048,.014,oldbrass)
        bar(0,-.081,58.381,.311,.141,.161,dirt)
        bar(0,-.155,58.383,.276,.021,.135,gasket)
        for i in range(-6,7):box(i*.021,-.171,58.383,.009,.022,.134,loam)
        for j in (-1,0,1):box(0,-.173,58.383+j*.053,.277,.021,.012,loam)

def step_pedicel():
    # Short sloping spur in the re-entrant corner below the cant.
    b=57.279
    pts=[(-.283,-.498,b),(.398,-.478,b),(.398,.241,b),(-.283,.241,b),
         (-.093,.015,b+.578),(.271,-.018,b+.578),(.271,.236,b+.578),(-.093,.241,b+.578)]
    mesh(pts,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],chalk[3])
    for t in (0.,.24,.455):
        bar(.051,-.295+t*.847,b+t+.017,.706-.344*t,.412,.037,soot[3])

def casting(x,y,b,Z,kink,colour):
    # The bend on the return catches the sky. A single continuous skin
    # carries the normal past the mitre rather than exposing flat end caps.
    def crank(x1,y1,z1,x2,y2,z2,z0,z3):
        S=16;v=[];faces=[]
        mag=hypot(x2-x1,y2-y1)
        u=(x2-x1)/mag;w=(y2-y1)/mag
        path=[(x1,y1,z0,0.)]
        for i in range(13):
            t=i/12.;r=t*t*(3-2*t)
            path.append((x1+(x2-x1)*r,y1+(y2-y1)*r,z1+(z2-z1)*t,
                         atan2(6*t*(1-t)*mag,z2-z1)))
        path.append((x2,y2,z3,0.))
        for k,(xx,yy,h,a) in enumerate(path):
            for j in range(S):
                r1=.0484*cos(tau*j/S);r2=.0484*sin(tau*j/S)
                v.append((xx+cos(a)*r1*u-w*r2,yy+cos(a)*r1*w+u*r2,h-sin(a)*r1))
                if k:
                    i=(k-1)*S+j;ii=(k-1)*S+(j+1)%S
                    faces.append((i,ii,ii+S,i+S))
        mesh(v,faces,colour)
    u=x+kink;v=y-.013
    crank(u,v,b+.125,x,y,b+.332,b-.045,b+.553)
    cyl(x,y,(b+.54+Z-.512)*.5,.048, Z-.512-b-.54,colour,16)
    crank(x,y,Z-.349,x,y-.129,Z-.135,Z-.523,Z+.019)
    for xx,yy,d,r,h,ma in [(u,v,.029,.065,.129,loam),(u,v,.084,.069,.036,edge),
                          (u,v,.106,.062,.012,oldbrass),(u,v,.135,.055,.045,colour),
                          (x,y,.343,.055,.033,colour),(x,y,.36,.057,.009,loam),
                          (x,y,.372,.056,.017,colour)]:
        cyl(xx,yy,b+d,r,h,ma,16)
    from school_apron import heel
    rr=Random(32291+round(abs(x)*100))
    heel(u,v-.001,.457,rr,.96)
    # Paint loss stays below the bottom fixing.
    for i in range(15):
        a=rr.uniform(3.2,6.12)
        with frame(u+.065*cos(a),v+.065*sin(a),b+rr.uniform(.012,.059),a):
            sphere(0,0,0,.0017,rr.uniform(.002,.009),rr.uniform(.001,.007),rr.choice((edge,dirt,putty,loam)),6,4)
