"""Red Pennant masonry in the University Road and Woodland Road elevations.

The surveyed buildings have red, brown, grey and olive courses punctuated
by limestone dressings. Faces are split and their bed joints are geometry.
A continuous backing takes the returns behind the applied work.
"""
from north_gothic import *
from triangle_joinery import here,strand

stonework=colours('Old College / quarried face',
    '976E58 916D5C 886352 956655 9C6E5D 93725E 856157 7F6256 856C5D 896559 826D60 8E735E 7B7565 96836A 8D816B 8F7E6A 9A927C A38061 A37358 845A4A','stone.split')
ash=colours('Old College / limestone repairs','D4B884 BEA279 CBAF84 B89C79 B79B6E CAB286 A79168','stone.portland')
darkstone=colours('Old College / splash zone','625447 736356 766251 775E52 664F41 685953 645550 675A4C','stone.split')
soot=colours('Old College / soot','74604A 76664F 63584A 8A764F 8B7159','stone.soiled')
courses=colours('Old College / worn steps','918473 928575 908979 7D766A 857C70 8A7C6D','stone.tread')
chalkstone=m('College / pale hood stone','CEB488','stone.portland')
jointer=m('College / deep joints','716354','stone.portland')
beading=m('College / cast aluminium','BAB8AB','metal')
bronce=m('College / waxed oak','513727','paint')
darkwood=m('College / end grain','3F2D24','paint')
stained=m('College / vestry window','526266','window')
tagRed=m('College / University red','991D3C','paint')
signWhite=m('College / boards','D8D7CB','paint')
edge=m('College / black enamel','1D2120','iron')

def split(a,b,y,z,Z,deep,m0,r):
    # Bevel the front perimeter in a broken line. The underlying mortared
    # face stays behind the whole row, including a rare receding block.
    if b-a<.019 or Z-z<.016:return
    d=min((b-a)*.16,(Z-z)*.16,r.uniform(.002,.009))
    xa=r.uniform(-.004,.003)
    xb=r.uniform(-.003,.004)
    ledge=[(a+xa,z),(b+xb,z),(b-xb,Z),(a-xa,Z)]
    lip=[(a+d,z+d),(b-d,z+d),(b-d,Z-d),(a+d,Z-d)]
    v=[(x,y+.007,t)for x,t in ledge]+[(x,y-deep*.69,t)for x,t in ledge]+[
        (x,y-deep+r.uniform(-.003,.003),t)for x,t in lip]
    f=[(8,9,10,11)]
    for j in [0,4]:
        for k in range(4):
            i=(k+1)%4
            f.append((j+k,j+i,j+i+4,j+k+4))
    mesh(v,f,m0)

def rubble_strip(r,a,b,y,z,Z,kind='red',step=.188):
    if b-a<.076 or Z-z<.063:return
    # A grey seam occurs across a course, not as identical dots per stone.
    n=max(1,round((Z-z)/step))
    courses0=[r.uniform(.69,1.3)for _ in range(n)]
    levels=np.r_[z,z+(Z-z)*np.cumsum(courses0)/sum(courses0)]
    wash=r.uniform(0,6.3)
    for lo,hi in zip(levels,levels[1:]):
        c=r.uniform(-1,1)+.48*sin(lo*2.18+wash)
        x=a
        while b-x>.028:
            w=r.uniform(.212,.551) if kind!='lime' else r.uniform(.337,.781)
            if b-x<w+.116:w=b-x
            hue=c+r.uniform(-.87,.88)+.415*sin(x*2.97-lo*1.02)
            if kind=='wet':stone=r.choice(darkstone)
            elif kind=='lime':stone=r.choice(ash)
            elif hue>1.061:stone=r.choice(stonework[11:17])
            elif hue<-.751:stone=r.choice(stonework[:5])
            else:stone=r.choice(stonework[:10])
            deep=r.uniform(.012,.027)
            if r.random()<.067:deep*=.39
            split(x+.004,x+w-.004,y,lo+.0043,hi-.0043,deep,stone,r)
            x+=w

def rainpipe(x,y,b,z,r,lightpipe=True,kink=-.129,hoppers=(),socket=False):
    colour=beading if lightpipe else zincdark
    ends=[(x+kink,y-.013,b-.11),(x+kink,y-.013,b+.183),(x,y,b+.286),(x,y,z-.33),
          (x,y-.128,z-.2),(x,y-.129,z+.021)]
    if socket:
        from school_windows import casting
        casting(x,y,b,z,kink,colour)
    else:strand(ends,.048,colour)
    for zz in np.arange(b+.466,z-.166,2.183):
        cyl(x,y,zz,.062,.068,colour,10)
        cyl(x,y,zz+.039,.064,.013,strap,10)
        bar(x,y+.058,zz,.168,.148,.047,colour)
        for dx in (-.073,.073):sphere(x+dx,y-.018,zz,.009,.011,.009,r.choice([iron,strap]),6,4)
    for t in hoppers:
        cyl(x,y,t-.143,.07,.194,colour,8,.184)
        box(x,y,t,.365,.228,.166,colour)
        box(x,y,t+.098,.393,.261,.048,colour)
        bar(x,y-.126,t-.093,.281,.016,.018,r.choice(soot))

def school_board(x,y,g,top='Geographical Sciences',lower='School of Geographical Sciences',red=True):
    with frame(x,y,g):
        for u in (-.477,.477):
            box(u,0,.583,.046,.059,1.428,beading)
            for h in (.789,1.226):box(u,.041,h,.077,.063,.051,zinc)
        box(0,-.035,.995,1.249,.035,.673,signWhite)
        box(0,-.057,1.257,1.251,.017,.146,tagRed if red else lead)
        label('University of Bristol',-.242,-.071,1.25,.053,paper,0,.681,'Sans')
        label(top,0,-.062,1.049,.108,strap,0,1.151,'Sans')
        if lower:label(lower,-.079,-.061,.907,.05,lead,0,1.01,'Sans')
        for u in (-.553,.553):
            for h in (.716,1.153):sphere(u,-.058,h,.009,.009,.009,chrome,7,4)

def stair(x,y,z,n,w,run,h,r):
    # Solid tread returns. Bottom riser is cut by the local street slope.
    for j in range(n):
        Y=y-(j+.5)*run/n;H=z-j*h/n
        low=min(here(x-w/2,Y),here(x+w/2,Y),H-.22)-.142
        box(x,Y,(H+low)*.5-.032,w,.008+run/n,H-low-.062,crust)
        rem=w;a=x-w*.5
        while rem>.028:
            l=r.uniform(.712,1.474)
            if l+.356>rem:l=rem
            box(a+.5*l,Y-.018,H-.047,l-.0058,run/n+.031,.091,r.choice(courses))
            box(a+.5*l,Y-.5*run/n-.035,H-.061,l-.006,.018,.033,sill)
            a+=l;rem-=l

def crown(x,y,z,w,h,r,span=.79):
    n=max(2,round(w/span))
    box(x,y,z+.095,w+.061,.389,.191,sill)
    for j in range(n):
        a=x-w*.5+(j+.5)*w/n
        box(a,y,z+.117+h*.5,w/n*.551,.319,h,rust)
        box(a,y-.009,z+h+.136,w/n*.596,.391,.118,r.choice(ash))
        box(a,y-.217,z+h+.091,w/n*.571,.021,.055,r.choice(soot))

def tooth(x,y,z,scale):
    with frame(x,y,z):
        for j in range(3):
            box(0,-j*.039,j*.123,.22+j*.071,.187+.09*j,.134,light)
        for side in [-1,1]:
            sphere(side*.064,-.215,.281,.068,.08,.067,sill,8,5)
        sphere(0,-.241,.182,.133,.081,.096,brown,9,5)
        beam((0,-.117,.368),(0,-.273-scale*.157,.404),.069,sill,7,.057)
        cyl(0,-.245-scale*.157,.347,.046,.115,strap,7)

def parapet_grid(x,y,z,w,h,n,r,crest=False):
    with frame(x,y,z):
        for sign in [-1,1]:
            box(sign*w*.5,0,h*.5,.182,.325,h+.16,r.choice(ash))
            box(sign*w*.5,0,h+.019,.218,.371,.214,sill)
        for zz in (0,h):course(0,0,zz,w+.203,.294,.134,sill)
        for j in range(n+1):
            u=w*(j/n-.5)
            box(u,0,h*.5,.064,.158,h,light)
            if j==n:break
            m0=w/n*.5
            mould(u+m0,-.018,h-.201,m0-.021,.153,.042,.18,brown,8,.26)
        if crest:
            for j in [-1,1]:
                with frame(0,0,0,0,j*.334):
                    box(j*.218,-.046,h+.161,.516,.426,.107,light)
            box(0,-.05,h*.53,.667,.364,h+.188,brown)
            for j in (-1,1):
                bar(.318*j,-.229,h*.47,.082,.093,h+.101,light)
                sphere(.318*j,-.209,h+.059,.071,.083,.086,r.choice(ash),8,5)
            # Carved shield, worn fleur and surrounding oak leaves.
            v=[(-.224,.213),(-.206,-.051),(-.142,-.172),(0,-.251),(.142,-.172),(.206,-.051),(.224,.213)]
            pts=[(a,-.248,h*.5+b)for a,b in v]
            face(pts,sill)
            strand(pts+pts[:1],.034,light)
            for u in (-.081,.081):
                for dz in (-.052,.061):sphere(u,-.274,h*.5+dz,.047,.046,.051,light,9,5)
            for j in range(4):
                sphere(0,-.267,h*.5+.268,.121-j*.022,.076,.056,r.choice(ash),8,5)
