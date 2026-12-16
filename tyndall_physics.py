"""North-facing elevation of the HH Wills laboratory.
The tower and historic wing in north_physics retain their own axes.
"""
from tyndall_fabric import *
spandrel=colours('Physics / vitreous panel','444C51 40484C 414A51 454D54 444A4F','paint')
porch=m('Physics / rain screen','42546D','paint')
painted=m('Physics / creamy render','C9BEA5','render')
def auditorium(k,w,z,e,r):
    if 2<=k<=9:
        # A nearly blank curved lecture theatre over low windows. Each
        # chord meets the next under a narrow vertical construction joint.
        skin(0,w,z,75.189,freestone)
        framed(0,w,75.189,2.738,r,2,zincdark,.329,belts=(.743,),masonry=deco)
        box(.043,-.045,76.579,.22,.311,2.811,silicate[4])
        skin(0,w,77.927,e,painted)
        bar(.026,-.014,82.61,.034,.059,9.311,wet[4])
        bar(w*.5,-.13,77.956,w+.092,.379,.13,silicate[1])
        bar(w*.5,-.176,e-.014,w+.063,.421,.124,lead)
        if k in (3,6,9):
            box(.061,-.056,82.552,.101,.114,9.271,deco)
            runnels(r,.12,-.012,e-.079,.363,4.122,[freestone,stain],6)
        return True
    if k==10:
        skin(0,w,z,e,painted)
        for x in np.arange(.211,w,3.77):
            bar(x,-.048,(z+e)*.5,.131,.112,e-z,bone)
        return True
    return False

def lobby(j,k,w,z,e,r):
    if j==7 and k==1 or j==3 and k==0:
        # The surveyed outline splits through the opening at s110.5.
        # Both halves use the same threshold, soffit and kick plates.
        a=w-2.941 if j==7 else 0.
        skin(0,w,z,78.425,freestone)
        if a>0:
            framed(0.,a,78.425,e-78.425,r,4,midnight,.26,belts=(.723,),sill=False)
            bar(a/2,.011,78.761,a,.101,.686,porch)
        framed(a,w,78.425,e-78.425,r,3,zincdark,.452,belts=(.731,),door=True,sill=False,weight=.079)
        if j==3:
            box(.181,-.112,81.211,5.91,.17,.406,porch)
            label('School of Physics',.181,-.215,81.211,.264,paper,max_width=4.47)
        return True
    if j==3 and k in (1,2):
        skin(0,w,z,77.494,alabaster)
        framed(0,w,77.494,e-77.494,r,3 if k==1 else 5,midnight,.209,belts=(.303,.819,),sill=False,weight=.087)
        bar(w/2,.105,78.115,w-.018,.042,1.102,window)
        for x in np.linspace(.044,w-.044,4 if k==1 else 6):
            bar(x,-.022,79.501,.127,.203,4.074,zincdark)
        bar(w/2,-.063,e-.089,w+.107,.238,.196,zincdark)
        return True
    if j==3 and k==4:
        # Eastern five high ground-floor windows, a second entrance at
        # street level, and a line of short basement lights behind the well.
        n=5;pitch=w/n
        skin(0,w,z,76.518,silicate[2])
        for j0 in range(n):
            x0=j0*pitch;x1=x0+pitch
            a=x0+.147;b=x1-.151
            skin(x0,a,76.518,e,silicate[3])
            skin(b,x1,76.518,e,silicate[2])
            door=j0==4
            if not door:
                framed(a,b,76.518,.841,r,2,zincdark,.149,belts=(),masonry=silicate[2])
                skin(a,b,77.359,77.669,silicate[3])
                bar((a+b)*.5,-.099,77.491,pitch+.03,.339,.144,wet[0])
            low=76.518 if door else 77.669
            framed(a,b,low,80.919-low,r,3,zincdark,.237,belts=(.258,.804) if not door else (.594,.822),
                   door=door,sill=not door,masonry=silicate[2],weight=.082)
            skin(a,b,80.919,e,silicate[1])
            if door:
                soffit(a-.111,b+.111,79.799,1.351,5,clear,lead)
            else:
                runnels(r,b-.034,-.018,77.411,.293,.716,wet,5)
        for x in (0.,w-.148):line_rain(x,-.199,75.696,81.517)
        return True
    return False

def labs(j,k,w,z,e,r):
    centre=j==4
    left=j==6
    n={(4,2):3,(4,4):3,(5,2):5,(6,10):5,(6,11):1,(6,13):1,(6,15):1}.get((j,k))
    if not n:return False
    pitch=w/n
    limits=[(77.873,81.029),(82.104,85.371),(86.418,89.735),
            (90.749,94.042),(95.062,98.373),(99.431,102.673)]
    if left:
        limits=[(77.971+j*3.821,80.617+j*3.821)for j in range(6)]
    top=103.353 if centre else e
    low=z
    for l,(lo,hi) in enumerate(limits):
        if lo<z-.042:continue
        if hi>top-.025:break
        for j0 in range(n):
            a=j0*pitch;b=a+pitch
            skin(a,b,low,lo,r.choice(spandrel),.065)
            framed(a,b,lo,hi-lo,r,3,midnight,.169,belts=(.235,.764) if l%2 else (.762,),
                   metal=zincdark,masonry=deco,weight=.066)
            if l in (1,4) and r.random()<.69:
                x=a+.116 if r.random()<.5 else b-.972
                for i in range(7):bar(x+.412,.069,hi-.129-i*.078,.879,.087,.051,pewter)
        bar(w/2,-.032,lo-.035,w,.239,.081,zincdark)
        low=hi
    skin(0,w,low,top,silicate[2])
    for j0 in range(n+1):
        x=j0*pitch
        width=.28 if 0<j0<n else .453 if centre else .36
        bar(x,-.067,(z+top)/2,width,.409,top-z,silicate[(j0*3+1)%6])
        for h in np.arange(z+.167,top,.966):
            bar(x,-.272,h,width-.014,.006,.009,wet[3])
    if centre:
        # Close-set tall lights over the middle part of the street range.
        bar(w*.5,-.128,top,w+.333,.728,.211,lintel)
        skin(0,w,top,e,silicate[3],.351)
        dx=w/(n*3)
        for i in range(3*n):
            a=i*dx;b=a+dx
            framed(a,b,top,e-top-.168,r,1,zincdark,.29,belts=(.334,.667),masonry=lintel)
            bar(a,-.048,(top+e)*.5,.273,.602,e-top,silicate[4])
        bar(w,-.037,(top+e)*.5,.309,.576,e-top,silicate[3])
        skin(0,w,e-.169,e,silicate[4])
        railing(.063,w-.063,.114,e+1.413,e+1.413,.973,.0142,.173,zincdark)
    bar(w/2,-.037,e-.058,w+.218,.53,.206,lintel)
    return True

def elevation(j,k,w,z,e,r):
    if j==2:return auditorium(k,w,z,e,r)
    if j in (3,7):return lobby(j,k,w,z,e,r)
    if j in (4,5,6):return labs(j,k,w,z,e,r)
    return False

def entry_roof(q):
    # Avoid the legacy canopy posts in the centre of the stairs.
    pts=[f[:2]for f in q['walls']]
    prism(pts,81.495,81.745,lead)
    x,y,X,Y=q['walls'][3][:4]
    w=hypot(X-x,Y-y)
    with frame(x,y,0,atan2(Y-y,X-x)):
        bar(w*.5,-.046,81.63,w+.183,.184,.364,zincdark)
        for xx in (.148,w-.148):
            box(xx,.154,79.956,.201,.19,3.15,iron)
            bar(xx,2.119,81.449,.169,4.362,.201,strap)
        for xx in np.linspace(.41,w-.41,9):
            box(xx,2.113,81.456,.551,4.044,.086,oak)
            for yy in (1.171,3.153):
                cyl(xx,yy,81.394,.068,.057,stainless)
