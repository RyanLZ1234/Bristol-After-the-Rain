"""Charles Holden's Central Library and the Norman arch, College Green.
OSM 22751064 and 409874795, plus revised passageway 208691396.
See library_arch_refs.txt for primary references."""
from kit import *
import college as c
from college import slab, bulk, stroke, panel, arch, ring, mould, arcfill, portal, pinnacle, castellate, rail
group='College Green | Deanery & Library'
def colours():
    global ash,neat,sand,grey,dark,trim,lead,greyglass,iron,glass,paint,dormer,slate,paving,plaque,letter,wood,darkbrick,cream,patina
    c.palette()
    ash=c.ash;neat=c.trim;sand=c.bath;grey=c.grit;dark=c.deep;trim=c.carving;iron=c.iron
    lead=c.lead;glass=c.pane;paving=c.grey;letter=c.letter;wood=c.oak;patina=c.patina
    cream=c.chalk
    greyglass=mat('Holden | north light','465154','window')
    paint=mat('Holden | bronze joinery','66533D','paint')
    dormer=mat('Holden | Fins','B0ADA2','concrete')
    slate=mat('Holden | Westmorland green','5D685E','slate')
    plaque=mat('Holden | Council blue','20304A','paint')
    darkbrick=mat('Holden | Pennant panels','786C58','stone')
def plates(x,z,w,h,m,n=2,k=3,depth=.12,leads=False,stone=False):
    # Mullioned glazing with standing structural bars, stopped drip cills.
    box(x,-.028,z+h*.5,w+.048,.085,h+.076,dark)
    box(x,-.082,z+h*.5,w-.044,.052,h-.069,m)
    t=trim if stone else paint
    for i in range(n+1):
        xx=x+w*(i/n-.5)
        box(xx,-depth,z+h*.5,.084 if stone else .060,depth+.042,h+.084,t)
    for j in range(k+1):
        box(x,-depth,z+j*h/k,w+.054,depth+.051,.088 if stone else .062,t)
    if leads:
        W=n*4;H=round(h/.204)
        for j in range(1,W):
            box(x+w*(j/W-.5),-.112,z+h*.5,.012,.015,h,iron)
        for j in range(1,H):
            box(x,-.112,z+j*h/H,w,.021,.014,iron)
    box(x,-.135,z-.041,w+.238,.36,.111,trim)
    box(x,-.108,z+h+.043,w+.173,.298,.102,neat)
    for s in [-1,1]:box(x+s*(w*.5+.08),-.058,z+h*.5,.106,.189,h+.13,neat)
def tracery(x,z,w,h,n=2,k=2,m=None):
    plates(x,z,w,h,m or glass,n,k,.105,True,True)
    for j in range(n):
        xx=x+w*((j+.5)/n-.5)
        stroke(arch(xx,z+h-.18,w/n*.924,.182,4),-.175,.073,.068,trim)
        if k==2:stroke(arch(xx,z+h*.5-.17,w/n*.924,.175,4),-.175,.073,.066,trim)
def banded(w,z0,z1,d=.21,r=.17,m=None,x=0):
    slab(x,-d*.44,z0,w,d,z1-z0,m or sand)
    for z in (z0,z1):
        box(x,-d*.52,z,w+.053,d+.128,r,trim)
def cornice(w,z,d=.32):
    for i,(y,h,r,m) in enumerate([(0,.092,1.05,patina),(.076,.12,1.27,trim),(.181,.14,1.39,neat)]):
        box(0,-d*.37,z+y,w+.032*i,d*r,h,m)
def lamps(x,y,z,h,m=0):
    with frame(x,y,z):
        for a,b,r,d in [(-.31,.2,.151,.147),(.2,.72,.125,.09),(.72,h-.99,.082,.051),(h-1.04,h-.74,.067,.113),(h-.74,h-.64,.147,.17)]:
            cyl(0,0,(a+b)/2,r,b-a,iron,8,d)
        for t in (.157,.365,.628,h-1.02,h-.833):
            cyl(0,0,t,.146 if t<.7 else .085,.057,iron,8)
        for s in [-1,1]:
            pts=[(.19*s*sin(j*pi/8),-.0,h-.714-j*.04) for j in range(8)]
            for a,b in zip(pts,pts[1:]):beam(a,b,.017,iron,6)
        with frame(0,0,h-.67,pi/4):
            cyl(0,0,.311,.224,.63,c.glow if m else c.glass2,4,.343)
            for j in range(4):
                t=pi*j/2
                beam((.219*sin(t),.219*cos(t),0),(.35*sin(t),.35*cos(t),.633),.021,iron,6)
            cyl(0,0,.63,.399,.075,iron,4)
            cyl(0,0,.774,.396,.231,iron,4,.112)
            cyl(0,0,.906,.119,.051,iron,9)
            sphere(0,0,.978,.063,.063,.091,iron,8,5)
def icon(x,y,z,h,tone=None):
    m=tone or neat
    with frame(x,y,z):
        cyl(0,0,.28*h,.157*h,h*.56,m,9,.106*h)
        for i in range(6):
            a=i*pi/5
            beam((.154*h*cos(a),-.146*h*sin(a),.021*h),(.119*h*cos(a),-.113*h*sin(a),.623*h),.016*h,trim,6)
        cyl(0,0,.62*h,.104*h,.32*h,m,8,.138*h)
        for s in [-1,1]:
            a=(.13*s*h,0,.73*h);b=(.151*s*h,-.053*h,.54*h);q=(.06*s*h,-.104*h,(.58+.04*s)*h)
            beam(a,b,.048*h,m,7,.042*h)
            beam(b,q,.058*h,m,7,.036*h)
            sphere(*q,.038*h,.026*h,.04*h,m,7,4)
        sphere(0,0,.761*h,.128*h,.096*h,.089*h,m,9,5)
        cyl(0,0,.834*h,.052*h,.101*h,m,7)
        sphere(0,-.02*h,.927*h,.084*h,.093*h,.103*h,m,10,6)
        sphere(0,-.105*h,.916*h,.018*h,.02*h,.028*h,m,6,4)
        sphere(0,.01*h,.956*h,.097*h,.097*h,.088*h,trim,9,5)
def badge(x,y,z,r):
    with frame(x,y,z):
        panel([(-r*.81,r),(r*.81,r),(r*.69,-r*.37),(0,-r),(-r*.69,-r*.37)],-.02,patina)
        stroke([(-r*.81,r),(r*.81,r),(r*.69,-r*.37),(0,-r),(-r*.69,-r*.37)],-.072,.083,.069,neat,True)
        box(0,-.086,r*.23,r*1.42,.078,.052,trim)
        box(0,-.086,0,.055,.076,r*1.76,trim)
        for a in [-1,1]:
            for b in [-1,1]:
                ring(a*.359*r,-.08,r*(.21+b*.387),.187*r,.037,trim,8)
def oriel(x,z,w,h,d,layers=1,base=.35,open=True):
    with frame(x,0,z):
        a=.342*w;b=w*.5
        pts=[(-b,0),(-a,-d),(a,-d),(b,0)]
        prism(pts,-base,h+.33,sand)
        for z0,r,t in [(-base-.015,1.052,.12),(-.113,1.052,.122),(h+.073,1.063,.161),(h+.316,1.131,.092)]:
            prism([(X*r,Y*r) for X,Y in pts],z0,z0+t,trim)
        for i,(p,q) in enumerate(zip(pts,pts[1:])):
            cx=(p[0]+q[0])/2;cy=(p[1]+q[1])/2
            ww=dist(p,q)
            with frame(cx,cy,0,atan2(q[1]-p[1],q[0]-p[0])):
                if open or i==1:
                    m=(4 if w>3.6 else 3) if i==1 else 1
                    if layers==1:
                        plates(0,.03,ww*.851,h-.17,greyglass,m,4 if h>4 else 3,.099,True,True)
                    else:
                        tracery(0,.046,ww*.841,1.921,4 if i==1 else 1)
                        tracery(0,h-2.089,ww*.841,1.94,4 if i==1 else 1)
                        badge(0,-.014,h*.5,.266 if i==1 else .164)
        for i in range(5):
            s=.941-.123*i
            prism([(X*s,Y*s-.035) for X,Y in pts],-base-.14-.112*i,-base-.025-.112*i,neat if i%2 else trim)
def gatehouse():
    colours()
    setgroup(c.MARK,'Abbot’s gatehouse | twin Norman passages')
    with frame(-228.76,-310.70,17.115,radians(4.6)):
        # OSM 138181411,138181415 and 352696289. North facade appears to the east of the library.
        for x,w,s,j in [(6.160,3.32,2.575,1.47),(2.54,1.684,1.949,.80)]:
            with frame(x,0,0,pi):
                portal(w,s,w*.5,j,8.05,ash)
                for end,ang in [(0,0),(8.05,pi)]:
                    with frame(0,end,0,ang):
                        for t in range(3 if w>2 else 1):
                            k=w+.16+t*.27
                            mould(0,-.122-t*.033,-.32,k,k/2,s,.113,.163,trim if t%2==0 else neat,16)
                        n=34 if w>2 else 22
                        for ringid in range(2):
                            r=w/2+.185+ringid*.158
                            points=[((r+(k%2)*.108)*cos(k*pi/(2*n)),s+(r+(k%2)*.108)*sin(k*pi/(2*n))) for k in range(2*n+1)]
                            stroke(points,-.253,.112,.064,neat if ringid else trim)
                        for side in [-1,1]:
                            for u in range(3):
                                xx=side*(w/2+.054+u*.135)
                                cyl(xx,-.183,s*.5,.071,s+.4,trim,9)
                                cyl(xx,-.202,.112,.119,.43,patina,9,.073)
                                cyl(xx,-.2,s-.085,.079,.168,neat,8,.124)
                                if u==1:
                                    p=[(xx+.071*cos(k*.864),-.182+.071*sin(k*.864),.43+k*(s-.591)/81) for k in range(82)]
                                    for a,b in zip(p,p[1:]):beam(a,b,.019,neat,5)
                for d in [1.19,3.51,5.5,7.49]:
                    stroke(arch(0,s,w-.029,w*.5,13),d,.063,.082,trim)
        bulk(0,.99,-8.06,.0,-2.56,7.72,ash)
        bulk(.04,3.55,-8.06,.006,2.796,7.72,ash)
        bulk(3.05,9.231,-8.05,.003,4.24,14.594,ash)
        bulk(9.20,14.541,-5.71,-.09,-2.8,5.21,ash)
        bulk(9.151,14.545,-10.783,-5.686,-3,15.57,sand)
        for x,y,z in [(11.86,-5.69,5.31),(6.16,0,0),(6.16,-8.05,0)]:
            if z:
                with frame(x,y,z,pi):
                    for xx in [-1.54,1.54]:
                        tracery(xx,1.55,.78,1.62,2,1)
                        tracery(xx,6.995,.60,1.276,1,1)
                    for h in [1.12,5.45,10.28]:cornice(5.441,h,.41)
                    castellate(5.391,10.36,5,sand,.54)
                    slab(0,1.16,10.72,2.063,.958,1.89,sand)
                    for xx in [-.61,-.21,.21,.61]:
                        box(xx,.668,11.969,.172,.212,.957,patina)
                    box(0,1.15,12.682,2.26,1.29,.22,neat)
                continue
            with frame(x,y,0,pi if not y else 0):
                cornice(6.20,4.82)
                cornice(6.20,5.91)
                cornice(6.20,13.86)
                for side in [-1,1]:
                    for j in range(2):
                        q=side*(1.601+.597*j)
                        ring(q,-.042,5.442,.131,.064,neat,9)
                        sphere(q,-.04,5.44,.101,.101,.111,trim)
                    xx=2.695*side
                    slab(xx,-.211,-1,.542,.62,14.71,ash)
                    for h in [.537,4.814,9.442,13.621]:
                        box(xx,-.212,h,.61,.738,.121,trim)
                    xx=1.78*side
                    for j in [-1,1]:
                        cyl(xx+.437*j,-.191,9.56,.091,6.957,trim,8)
                        for k in range(12):
                            cyl(xx+.437*j,-.194,6.41+.553*k,.114,.057,neat,8)
                    for h in [6.97,10.13]:
                        slab(xx,-.08,h-.22,.69,.084,2.17,patina)
                        cyl(xx,-.275,h-.105,.231,.273,trim,8,.35)
                        icon(xx,-.237,h+.033,1.73)
                        for t in range(-2,3):
                            pinnacle(xx+.167*t,-.227,h+1.817,.883-.13*abs(t),0)
                            cyl(xx+.166*t,-.205,h+1.742,.087,.175,neat,7)
                        badge(xx,-.218,h-.502,.138)
                oriel(0,7.19,2.029,6.348,.817,2,.744)
                badge(0,-.837,6.841,.174)
                castellate(6.237,14.51,7,ash,.43)
                for j in range(23):
                    xx=(j-11)*.26
                    mould(xx,-.132,14.084,.18,.12,14.53,.042,.07,neat,3)
                    ring(xx,-.086,13.785,.078,.029,trim,8)
                for xx in [-3,-1,1,3]:pinnacle(xx,-.147,14.61,1.226,0)
                for a in [-1,1]:
                    if y==0 and a<0:
                        cyl(-3.06,.161,14.77,.51,1.711,sand,8)
                        cyl(-3.06,.161,16.16,.66,1.16,trim,8,.052)
        for x,a in [(3.054,-pi/2),(9.23,pi/2)]:
            with frame(x,-4.03,0,a):
                for j in [-2.31,2.31]:
                    tracery(j,10.55,.56,1.485,1,1)
                castellate(8.03,14.51,8,ash,.451)
                cornice(8.045,13.846)
        with frame(11.867,-.073,0,pi):
            for xx in [-1.24,1.24]:tracery(xx,2.74,1.51,1.44,3)
            cornice(5.311,2.42)
            cornice(5.311,4.254)
            box(0,0,5.3,5.6,.432,.139,trim)
            box(0,-.764,.124,5.52,.36,.293,patina)
            with frame(0,-.766,.25):rail(5.31,.85)
            lamps(-1.97,-1.58,.16,4.3)
        with frame(1.575,.011,0,pi):
            tracery(0,4.21,.837,1.41,2,1)
            cornice(3.11,6.338)
            cornice(3.11,7.64)
        with frame(1.586,-8.073,0):
            tracery(.08,4.39,.957,1.48,2,1)
            cornice(3.202,6.52)
            cornice(3.202,7.63)
        with frame(11.885,-10.795,0):
            for t in [1.875,6.156,11.239]:
                for xx in [-1.207,1.207]:tracery(xx,t,1.131,1.843,2,1)
            for z in [.75,5.16,10,15.41]:cornice(5.45,z)
            castellate(5.49,15.47,5,sand,.58)
        with frame(14.54,-7.97,0,pi/2):
            for i in [2.81,7.43,12.88]:tracery(.2,i,1.02,1.71,2,1)
            for z in [5.16,10,15.41]:cornice(5.27,z)
            castellate(5.49,15.47,5,sand,.58)
        with frame(14.54,-2.81,0,pi/2):
            c.gothic(0,.89,1.724,2.935,2,3)
            for i in range(7):slab(0,-.351-i*.281,-1.23,2.26,.332,2.17-i*.168,paving)

def portico():
    # Entry over the light well, supported by two returns and a central span.
    with frame(5.54,-.18,0):
        c.arcfill(0,-.141,1.13,4.20,2.1,4.41,patina)
        c.arcfill(0,-.174,1.13,3.87,1.931,4.41,trim)
        for j in range(5):
            r=1.49+.161*j
            mould(0,-.188-j*.061,1.01,2*r,r,4.41,.149,.173,neat if j%2 else trim,14)
        for j in range(37):
            a=j*pi/36
            cyl(1.881*cos(a),-.382,4.41+1.881*sin(a),.051,.113,trim,5)
        box(0,-.254,2.969,2.31,.193,3.097,dark)
        for s in [-1,1]:
            xx=s*.339
            box(xx,-.362,2.954,.665,.049,2.924,iron)
            box(xx,-.397,3.262,.561,.032,2.173,c.glass2)
            box(xx,-.411,2.413,.622,.011,.116,c.fin)
            box(s*.101,-.439,2.708,.028,.038,.64,c.fin)
            box(xx,-.417,1.707,.613,.036,.227,c.lead)
            with frame(.97*s,-.319,0,.282*s):
                box(0,-.004,2.941,.562,.177,2.905,wood)
                for v in [1.809,2.212,3.224]:box(0,-.112,v,.45,.045,.321,paint)
                box(0,-.115,3.615,.382,.072,1.24,glass)
                box(-s*.224,-.185,2.473,.041,.044,.388,c.gold)
                for j in range(6):box(0,-.169,3.096+j*.214,.42,.034,.034,paint)
            for j in range(11):
                sphere(1.19*s,-.356,1.621+.267*j,.063,.047,.063,trim,6,4)
            box(1.195*s,-.312,2.947,.155,.179,3.066,neat)
            box(s*1.534,-.32,3.37,.508,.066,.316,plaque)
            label('LIBRARY',s*1.534,-.361,3.422,.078,letter,0,.424,'Sans')
        box(0,-.349,4.527,2.629,.231,.151,neat)
        panel(arch(0,4.602,2.674,1.01,11)[::-1],-.291,cream)
        label('C E N T R A L',0,-.352,5.210,.234,plaque,0,2.106,'Roman')
        label('L I B R A R Y',0,-.352,4.887,.248,plaque,0,2.126,'Roman')
        # Worn stone treads and the half-depth midlanding
        slab(0,-2.416,-4.77,4.782,4.91,4.89,grey)
        rows=[(-4.50+.31*j,.226+j*.163,.325) for j in range(5)]
        rows+=[(-2.539,.879,1.24)]+[(-1.789+.287*j,1.036+j*.151,.302) for j in range(4)]
        rows+=[(-.323,1.489,.871)]
        for y,z,d in rows:
            slab(0,y,-.54,4.822,d,z+.54,paving)
            box(0,y-d*.5,z-.013,4.805,.061,.074,cream)
        for s in [-1,1]:
            xx=2.588*s
            slab(xx,-2.41,-4.898,.55,4.81,6.56,ash)
            box(xx,-2.37,1.65,.653,5.18,.14,trim)
            box(xx,-4.867,.926,.423,.11,.712,plaque)
            label('Central Library',xx,-4.934,1.08,.055,letter,0,.411,'Sans')
            label('Bristol',xx,-4.934,.722,.039,letter,0,.375,'Sans')
            beam((s*2.269,-4.641,1.141),(s*2.269,-1.16,2.301),.038,iron,8)
            for i in range(5):
                beam((2.479*s,-4.641+i*.87,1.141+i*.29),(2.269*s,-4.641+i*.87,1.141+i*.29),.033,iron,7)
            lamps(xx,-3.244,1.71,3.55)
            with frame(xx,-2.13,1.71,pi/2):rail(4.134,1.041)
def mainfront():
    bulk(.08,42.23,-.031,17.94,-8.4,14.118,sand)
    bulk(.25,42.26,1.48,17.82,14.03,16.26,ash)
    c.roof(.26,42.26,1.52,17.88,16.34,2.76,.0,.821)
    for j in range(3):
        x=13.943+j*7.269
        with frame(x,-.021,0):
            a=arch(0,10.419,6.64,2.15,10)
            panel([(-3.32,.41),(3.32,.41)]+a[::-1],-.063,c.dun)
            stroke(a,-.199,.193,.215,trim)
            for s in [-1,1]:
                xx=3.36*s
                slab(xx,-.123,-5,.414,.44,17.43,sand)
                box(xx,-.17,12.514,.59,.564,.18,trim)
                with frame(1.49*s,-.122,0):
                    plates(0,2.54,1.738,3.162,greyglass,2,3,.13,True,True)
                    plates(0,-1.58,1.72,2.36,glass,2,2,.139,True,True)
            for s in [-1,1]:
                for ix in range(3):
                    for iz in range(13):
                        box(s*(2.02+ix*.303),-.138,6.114+iz*.311,.3,.232,.31,[trim,patina][(ix+iz)%2])
            oriel(0,6.145,4.032,3.933,1.002,1,.452)
            icon(0,-.229,10.638,1.654,cream)
            for s in [-1,1]:
                for t in range(5):
                    xx=s*(.579+.335*t)
                    slab(xx,-.133,10.62,.237,.18,1.55-.199*t,neat)
                    box(xx,-.14,10.68,.257,.252,.145,trim)
    for xx in [5.55,36.78]:
        with frame(xx,-.068,0):
            bulk(-5.27,5.27,-.105,3.02,-8.3,14.464,sand)
            for s in [-1,1]:
                with frame(3.636*s,-.146,0):
                    c.arcfill(0,-.047,2.46,1.739,.839,5.681,patina)
                    stroke(arch(0,5.68,1.739,.839),-.151,.14,.145,trim)
                    plates(0,2.484,1.45,3.086,greyglass,2,3,.12,True,True)
                    plates(0,7.571,1.447,4.062,greyglass,2,4,.119,True,True)
                    plates(0,-1.639,1.336,2.37,glass)
                    ring(0,-.097,5.982,.123,.049,neat)
                for dx in [2.55,4.86]:
                    x=s*dx
                    slab(x,-.208,-6.88,.64,.734,15.28,sand)
                    slab(x,-.119,7.57,.57,.542,6.83,ash)
                    for z in [2.19,7.51,11.744,14.292]:
                        box(x,-.24,z,.703,.733,.186,trim)
                    if dx==2.55:
                        cyl(x,-.47,9.298,.095,5.911,trim,8,.081)
                        icon(x,-.457,11.296,1.64)
            if xx>20:
                with frame(0,-.142,0):
                    c.arcfill(0,-.132,1.32,4.37,2.18,4.46,patina)
                    mould(0,-.222,1.4,4.43,2.19,4.46,.221,.205,trim)
                    with frame(0,-.145,0):plates(0,1.681,3.67,3.642,greyglass,4,4,.19,True,True)
            with frame(0,-.221,0):
                oriel(0,7.111,4.145,5.79,.87,1,.16)
                badge(0,-1.119,6.596,.483)
            with frame(0,1.204,0):
                banded(9.86,14.15,16.66,.34,.131,sand)
                panel([(-4.905,16.537),(4.905,16.537),(0,19.34)],-.301,sand)
                panel(c.disk(0,15.677,1.84,36),-.326,glass)
                ring(0,-.427,15.677,1.876,.171,trim,32)
                for s in [-1,0,1]:
                    box(s*.893,-.506,15.677,.098,.178,2*sqrt(3.451-(s*.893)**2),neat)
                    box(0,-.506,15.677+s*.893,2*sqrt(3.45-(s*.893)**2),.182,.118,neat)
                stroke([(-4.96,16.758),(0,19.547),(4.96,16.758)],-.465,.567,.355,trim)
                for s in [-1,1]:
                    box(4.81*s,-.145,15.201,.754,.763,3.216,neat)
                    ring(3.49*s,-.394,16.756,.312,.12,trim,12)
                badge(0,-.516,18.405,.469)
            with frame(0,9.08,0,pi/2):
                # cross gabled slate ridge
                for s in [-1,1]:
                    face([(-7.714,4.848*s,16.648),(7.9,4.848*s,16.648),(7.9,0,19.42),(-7.714,0,19.42)][::s],slate)
    for x,w in [(1.521,2.883),(25.126,34.28)]:
        with frame(x,0,0):cornice(w,1.786,.73)
    for z in (13.132,14.369):
        with frame(21.23,0,0):cornice(42.32,z,.73)
    # separated attic clerestory
    for j in range(11):
        x=11.78+j*1.914
        with frame(x,1.416,0):plates(0,14.841,1.326,1.126,glass,3,1,.136)
    for j in range(92):box(.384+j*.455,-.26,12.86,.203,.51,.336,neat)
    for x in [10.275,17.581,24.841,32.144]:
        cyl(x,-.361,6.026,.082,13.929,lead,8)
        for z in [.4,3.93,7.754,11.18]:box(x,-.264,z,.224,.51,.102,iron)
    portico()
    for x0,x1 in [(.17,2.992),(8.267,41.75)]:
        w=x1-x0
        with frame((x0+x1)*.5,-4.801,0):
            banded(w,-5.82,.678,.463,.135,darkbrick)
            with frame(0,-.27,.74):rail(w,1.08)
            n=round(w/3.78)
            for j in range(n+1):
                slab((j/n-.5)*w,-.237,-1.46,.451,.638,2.294,ash)
                box((j/n-.5)*w,-.257,.854,.514,.693,.131,trim)
    for i in range(9):
        x=-.132+2.471*i
        cyl(x,-6.91,.561,.075,1.121,iron,12,.051)
        cyl(x,-6.91,1.01,.074,.104,c.fin,8)
        sphere(x,-6.91,1.151,.067,.067,.047,iron)
    for x in [-1.672,17.54,38.6]:lamps(x,-6.127,0,4.53)

def secondary():
    # Stair hall bows into College Square. Not a second unrelated street facade.
    P=[(.03,0),(.234,8.13),(.52,13.518),(1.561,13.78),(1.76,16.53),(2.691,16.722),(3.013,19.54),(6.425,22.808),(10.29,23.254),(10.36,32.17),(42.34,31.73),(42.26,0)]
    prism(P,-8.302,12.46,sand)
    bulk(10.32,42.23,26.05,31.78,12.44,14.97,ash)
    c.roof(10.28,42.22,25.972,31.79,14.95,2.69)
    side=[(.035,.21),(.052,8.18),(.061,17.95),(2.833,17.95)]+P[6:10]
    for p,q in zip(side,side[1:]):
        x,y=(p[0]+q[0])*.5,(p[1]+q[1])*.5;w=dist(p,q)
        with frame(x,y,0,atan2(p[1]-q[1],p[0]-q[0])):
            if w>=2.2:
                cornice(w,12.33)
                n=max(1,round(w/3))
                for j in range(n):
                    xx=(j+.5)*w/n-w*.5
                    for z in [-1.862,2.057,7.31]:
                        plates(xx,z,min(w/n*.63,1.814),2.764 if z<4 else 3.49,greyglass,2,3,.114,True,True)
            if w>3:
                for s in [-1,1]:banded(.392,-5.3,12.33,.423,.177,sand,s*(w*.5-.183))
    with frame(26.37,32.06,0,-pi+.0138):
        for j in range(5):
            x=(j-2)*5.337
            with frame(x,0,0):
                stroke(arch(0,9.228,4.283,1.209),-.212,.128,.213,trim)
                box(0,-.113,9.233,4.773,.317,.194,trim)
                for s in [-1,1]:
                    plates(s*1.155,7.372,1.564,1.543,glass,2,1,.116)
                    plates(s*1.142,-1.807,1.425,1.643,glass,2,1,.127)
                    plates(s*1.142,-4.753,1.425,1.711,glass,2,2,.129)
                    banded(.49,-5.763,11.304,.628,.183,sand,x=2.374*s)
                plates(0,1.628,1.679,3.561,glass,2,3,.142,True,True)
                if j==2:
                    oriel(0,2.12,2.439,3.511,.788,1,1.186)
        for s in [-1,1]:
            banded(.996,-5.19,19.481,.91,.264,ash,10.103*s)
            slab(s*10.103,.991,13.222,1.05,2.62,6.229,ash)
        cornice(31.96,13.451)
    with frame(42.279,20.827,0,pi/2):
        for z in [-3.943,.18,4.512,8.481]:
            for j in [-7.59,-4.41,-1.13,2.11,5.48,8.929]:
                plates(j,z,1.521,2.622,glass)
    # Postwar extension on the west. The data shows a covered upper bridge between the blocks.
    setgroup(group,'West range | stacks and elevated bridge')
    bulk(42.418,76.18,3.71,20.66,-8.766,10.189,dormer)
    bulk(50.63,71.64,20.57,29.392,-8.771,10.176,dormer)
    bulk(71.57,76.23,20.55,26.18,-8.84,5.03,dormer)
    bulk(42.18,50.81,26.171,28.06,-1.772,.263,grey)
    bulk(55.24,59.13,12.59,18.61,10.116,13.475,dormer)
    for x,y,a,w,n in [(59.26,3.694,0,33.59,9),(61.14,29.41,pi,21.05,6),(76.222,12.18,pi/2,16.73,5)]:
        with frame(x,y,0,a):
            for i in range(n):
                xx=(i+.5)*w/n-w*.5
                for z in [-5.53,-1.84,2.014,5.921]:plates(xx,z,w/n*.79,2.719,greyglass,3,2,.095)
                slab(xx-w/(2*n),-.427,-6.46,.332,1.16,16.984,dormer)
                for h in [-2,.9,5.131,9.571]:
                    box(xx,-.318,h,w/n,.757,.313,dormer)

def build():
    colours()
    setgroup(group,'Holden | Central Library 1906')
    with frame(-228.76,-310.7,17.742,radians(-173.77)):
        mainfront()
        setgroup(group,'Bowed stair | College Square')
        secondary()
