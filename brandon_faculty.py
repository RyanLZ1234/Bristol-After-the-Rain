"""31 Great George Street. OSM 177171766. A front office range and the
cascading flat roof to the south surveyed separately. For dimensions of
the entrance and the differing number of levels see field_notes_t41.txt.
"""
from george_fabric import *
from george_court import fz
from north_fabric import skin

OFFICE='05K  /  Great George Street west'
pale=m('31 / creamy Bath','CAB991','stone.portland')
sharp=m('31 / dressed Bath','D0BE9D','stone.ashlar')
edge=m('31 / pencilled edge','9C8C6E','stone.soiled')
brick=m('31 / dark red brick','97503D','brick.school')
jamb=m('31 / coated aluminium','232D2F','metal')
bluish=m('31 / mezzanine shade','596267','window')
spout=m('31 / coated drain','434444','metal')
porch=m('31 / revolving doors','353D3E','glass')
laundry=m('31 / blinds','858077','fabric')
roof=m('31 / grey tile','46474B','slate')
# The central projecting bay stands on the axis just west of the bend.
X0=257.067;Y0=-11.352
F=46.508
E=59.59
def local():
    return frame(*gg.xy(X0,Y0),0,gg.theta)
def window(A,x,width,bottom,height,r,k=0):
    top=bottom+height
    A.open(x,width,bottom,top,r.choice(pane+[bluish]),.227,trim=edge)
    for s in (-1,1):
        bar(x+s*(width-.065)*.5,.139,(bottom+top)*.5,.071,.102,height,jamb)
    for level in (bottom+.048,top-.045):
        bar(x,.118,level,width,.089,.091,jamb)
    if k==1:bar(x,.107,bottom+.432,width,.09,.052,jamb)
    if k==2:
        for side in [-1,1]:bar(x+side*width*.233,.133,(top+bottom)/2,.044,.066,height,jamb)
        bar(x,.091,top-.344,width,.08,.042,jamb)
    if r.random()<.416:
        h=r.choice([.233,.389,.58,1.052])
        bar(x,.201,top-.086-h/2,width-.191,.012,h,laundry if r.random()<.61 else stain)
        for z in np.arange(.094,h,.062):
            bar(x,.185,top-.07-z,width-.168,.014,.008,silver)
    bar(x,.034,bottom-.025,width+.084,.323,.07,edge if k!=1 else sharp)
def lined(w,z,Z,slots,h=.368):
    for k in range(1,int((Z-z)/h)+1):
        H=z+k*h
        last=0.
        for a,b,c,d in slots:
            if c-.03<H<d+.03:
                if last<a-.009:bar((last+a)/2,-.011,H,a-last,.018,.021,edge)
                last=b
        if w-last>.009:bar((last+w)/2,-.011,H,w-last,.018,.021,edge)
def elevation(w,r,kind,levels=3,b=F,roofline=E,side=False):
    m0=sharp if kind else brick
    # Lower podium is worked stone even below red brick upper bays.
    first=b+3.423
    B=Ashlar(w,b-5.231,first,pale)
    n=max(1,round((w-.461)/2.362))
    if n==3 and kind:
        for i,width in [(0,.685),(1,1.5),(2,.685)]:
            window(B,w/2+(i-1)*1.414,width,b+.754,1.99,r)
    else:
        for i in range(n):
            window(B,w*(i+.5)/n,min(1.185,w/n*.557),b+.733,1.984,r)
    B.finish()
    lined(w,b-.63,first,sorted(B.gaps),.471)
    bar(w*.5,-.044,first-.121,w+.027,.113,.107,new)
    B=Ashlar(w,first,roofline,m0)
    for j in range(levels-1):
        z=first+.728+3.454*j
        if kind:
            for h in (z-.037,z+2.109,z+2.276):bar(w/2,-.058,h,w+.021,.151,.094,edge if h<z else sharp)
        for i in range(n):
            x=w*(i+.5)/n;fw=min(1.333,w/n*.632)
            window(B,x,fw,z,1.984 if not j else 1.883,r,j%2)
            if not kind:
                bar(x,-.011,z+1.997,fw+.23,.115,.133,sharp)
                for s in (-1,1):bar(x+s*(fw+.124)/2,-.006,z+1.214,.125,.085,1.501,sharp)
    B.finish()
    upper=first+3.454*(levels-1)
    if roofline-upper>2.28:
        n=max(1,round((w-.2)/3.141))
        for i in range(n):
            x=(i+.5)*w/n
            bar(x,-.122,upper+1.441,min(w/n*.681,2.46),.282,2.178,jamb)
            sash(x,min(w/n*.62,2.247),upper+.441,upper+2.335,-.297,r,zincdark,2,1)
            bar(x,-.142,upper+.369,min(w/n*.72,2.636),.548,.135,sharp)
        bar(w/2,-.261,roofline-.084,w+.024,.806,.185,lead)
    for s in (-1,1):
        x=w*.5+s*(w/2-.108)
        bar(x,-.066,first+.06,.185,.166,.445,pale)
        if kind:
            bar(x,-.075,upper-3.237,.188,.17,6.593,pale)
            bar(x,-.16,upper,.267,.385,.217,sharp)
            if not side:outlet(x,-.242,b-.174,roofline-.37,.06,spout)
    bar(w*.5,-.139,roofline-.189,w+.08,.478,.151,anthracite)
def portico(r):
    # Convex facade to a circular entrance. The inner passage is 1.50 m.
    w=7.02
    with frame(-w/2,-1.073,0):
        B=Ashlar(w,40.04,E,sharp)
        B.open(w/2,3.873,F,F+2.953,dark,.729)
        for s in (-1,1):
            window(B,w/2+2.738*s,.874,F+.56,2.04,r)
            bar(w/2+s*3.388,-.096,F+5.072,.241,.253,10.674,sharp)
        for j in range(3):
            z=F+4.164+3.21*j
            window(B,w/2,2.696,z,2.171,r,2)
            for s in (-1,1):
                window(B,w/2+s*2.241,1.12,z,1.921,r)
                bar(w/2+s*1.552,-.058,z+.913,.157,.169,2.577,pale)
            bar(w/2,-.089,z-.116,w+.052,.241,.163,sharp)
            bar(w/2,-.117,z+2.309,w+.118,.317,.14,new)
        B.finish();lined(w,F-.415,E-.104,sorted(B.gaps),.415)
        bar(w/2,-.135,E-.067,w+.46,.614,.22,lead)
        for s in (-1,1):
            box(w/2+s*(w/2-.077),.586,(E+40.04)*.5,.154,1.361,E-40.04,sharp)
        hips(w/2,1.187,E,w+.448,3.469,61.296,.893,roof)
    for s in [-1,1]:
        x=s*1.893
        for rad,h,z in [(.364,.189,.071),(.286,2.62,1.472),(.36,.115,2.814),(.39,.071,2.907)]:
            cyl(x,-1.699,F+z,rad,h,pale,22)
        box(s*1.626,-.722,F+1.343,.297,.08,2.71,jamb)
        box(s*1.33,-.705,F+1.399,.855,.065,2.826,bluish)
    for s in range(2):
        with frame(0,-1.038,F,pi*.5*s):
            bar(0,0,1.33,2.794,.078,2.661,porch)
            bar(0,0,.122,2.798,.084,.187,jamb)
            for j in [-1,1]:bar(j*1.363,0,1.337,.064,.106,2.712,jamb)
    cyl(0,-1.038,F+.016,1.44,.053,jamb,36)
    cyl(0,-1.038,F+2.653,1.46,.302,jamb,40)
    for j in range(32):
        t=(j+.5)*tau/32
        if abs(cos(t))<.537:continue
        with frame(1.408*cos(t),-1.038+1.408*sin(t),F,t+pi*.5):
            bar(0,0,1.294,.286,.048,2.542,porch)
            if j%3==1:bar(.127,0,1.295,.048,.089,2.577,iron)
    # Stone fascia, segmental balcony and a line of X shaped iron railings.
    for z,h,radius,M in [(2.893,.157,2.316,lintel),(3.096,.267,2.414,pale),
                         (3.489,.544,2.481,sharp),(3.773,.093,2.525,coping)]:
        cyl(0,-1.016,F+z,radius,h,M,48)
    for i in range(14):
        a=pi+i*pi/14;b=a+pi/14
        u,v=2.381*cos(a),2.381*sin(a)-1.016
        U,V=2.381*cos(b),2.381*sin(b)-1.016
        z=F+3.82
        cyl(u,v,z+.325,.022,.756,iron,7)
        for h,k in [(.07,.07),(.717,.717),(.07,.717),(.717,.07)]:
            beam((u,v,z+h),(U,V,z+k),.012 if h!=k else .021,iron,7)
def forecourt():
    # Set the two risers and the landing from the same front threshold.
    h=F+.026
    box(0,-2.414,h-.271,6.31,3.279,.522,tread)
    for i in range(2):
        box(-.45,-4.268-.421*i,h-.312-.141*i,5.356,.447,.601,tread)
        box(-.45,-4.457-.421*i,h-.035-.141*i,5.399,.119,.068,coping)
    for i in range(12):
        a=2.29+i*.461;b=a+.462
        def Z(t):return h-.419*(t-2.29)/5.549
        slope((a,-3.045,Z(a)-.284),(b,-3.045,Z(b)-.284),1.891,.544,tread,.003)
        for v in [-2.072,-4.018]:slope((a,v,Z(a)+.003),(b,v,Z(b)+.003),.139,.121,coping,.002)
    for s in [-1,1]:
        start=3.843 if s<0 else 8.174
        end=21.44
        n=round((end-start)/1.814)
        for i in range(n):
            x=s*(start+(i+.5)*(end-start)/n)
            w=(end-start)/n
            box(x,-3.251,F-.412,w-.012,.421,1.472,pale)
            box(x,-3.251,F+.346,w,.516,.102,coping)
            fence((x-w/2,-3.251,F+.369),(x+w/2,-3.251,F+.369),1.125,.141,iron,0)
        x=s*start
        box(x,-3.244,F-.052,.684,.608,2.938,pale)
        box(x,-3.244,F+1.38,.748,.694,.163,coping)
        cyl(x,-3.244,F+1.549,.168,.223,jamb)
        sphere(x,-3.244,F+1.822,.178,.178,.207,paper,14,10)
        if s==-1:
            box(x,-3.602,F+.96,.783,.136,.855,spout)
            label('31',x,-3.678,F+.962,.42,paper,0,.592)
            for j in (-1,1):beam((x+.243*j,-3.548,F+1.017),(x+.243*j,-3.292,F+.883),.03,bronze)
    for x in [-2.806,2.021]:
        cyl(x,-4.868,F+.164,.093,1.489,anthracite,12)
        sphere(x,-4.868,F+.914,.094,.094,.084,lead,12,6)


def return_front(x0,y0,x1,y1,z,Z,kind,r,rows=4):
    a=x1-x0;b=y1-y0;l=hypot(a,b)
    with frame(x0,y0,0,atan2(b,a)):
        A=Ashlar(l,z,Z,brick if not kind else pale)
        n=max(1,round(l/2.708))
        for j in range(rows):
            h=Z-3.181-j*3.432
            if h<z+.368:break
            for i in range(n):
                u=(i+.5)*l/n
                window(A,u,min(1.372,.596*l/n),h,1.85,r,1)
            bar(l/2,-.053,h-.126,l+.063,.122,.164,new)
        A.finish()
        bar(l/2,-.081,Z-.209,l+.207,.267,.27,lead)
        for i in range(1,round(l/6.5)):
            outlet(l*i/round(l/6.5),-.127,z+.221,Z-.427,.324)
def terraced(r):
    # The rear steps twice more down the fall of the hill. Two wings sit
    # below the podium, with no enormous blank box continuing to the roof.
    for i,(a,b,c,d,z) in enumerate([(-18.89,19.04,16.38,28.26,53.47),
                                    (-18.89,19.04,28.26,38.47,49.27),
                                    (18.98,26.41,14.932,26.75,53.328)]):
        d0=32.1
        return_front(b,c,b,d,d0,z,False,r,rows=5)
        return_front(b,d,a,d,d0,z,i!=2,r,rows=4)
        return_front(a,d,a,c,d0,z,False,r,rows=5)
        if i==2:return_front(a,c,b,c,37.26,z,True,r,rows=3)
        box((a+b)/2,(c+d)/2,z-.106,b-a,d-c,.227,felt[i])
        for p,q,P,Q in [(a,c,a,d),(a,d,b,d),(b,c,b,d)]:
            slope((p,q,z+.24),(P,Q,z+.24),.29,.542,lintel)
            slope((p,q,z+.536),(P,Q,z+.536),.329,.068,lead)
        if i==0:
            # service heads and roof lanterns positioned under DSM peaks
            box(1.915,19.971,55.09,6.784,5.339,3.44,alabaster)
            box(1.915,19.972,56.881,7.116,5.8,.284,lead)
            for x,y in [(-9.47,20.86),(-13.62,20.86),(9.679,21.58),(15.108,21.58)]:
                box(x,y,z+.164,2.864,4.401,.352,anthracite)
                for s in [-1,1]:
                    slope((x-1.34*s,y,z+.336),(x,y,z+.975),4.218,.038,bluish)
                    for j in range(7):
                        X=y-2.134+j*.71
                        slope((x-1.408*s,X,z+.331),(x,X,z+1.015),.05,.076,zincdark)
        if i==1:
            for x in [-9.146,-5.761,6.454,9.785]:
                box(x,30.989,51.346,3.317,5.129,4.145,labs[1])
                box(x,30.989,53.52,3.349,5.185,.221,lead)
                for j in range(6):bar(x,33.587,52.027+.132*j,2.115,.056,.097,zincdark)
def main():
    r=Random(177171766)
    with local():
        setgroup(OFFICE,'No 31  /  Great George Street')
        control('No 31 / approach',0,-4.4,F)
        for s in [-1,1]:
            for a,b,depth,kind in [(3.51,8.834,0.,0),(8.834,16.739,1.057,1),(16.739,21.193,0.,0)]:
                u,v=sorted([s*a,s*b])
                with frame(u,-depth,0):
                    elevation(v-u,r,kind)
                    for x in [0,v-u]:
                        if depth>0:box(x,depth*.499,49.658,.19,depth+.022,19.836,pale)
        portico(r);forecourt()
        # Short returns at the edge of the main offices.
        for side in [-1,1]:
            with frame(side*21.193,0,0,0):
                box(0,2.189,49.583,.149,4.424,19.969,brick)
                box(side*.758,4.361,49.583,1.629,.193,19.961,sharp)
                with frame(1.468*side,4.331 if side==1 else 12.639,0,side*pi*.5):
                    elevation(8.307,r,1,side=True)
                box(side*.757,12.659,49.583,1.629,.186,19.96,sharp)
                box(0,14.607,49.56,.134,4.13,19.925,brick)
                box(.736*side,8.414,E-.072,1.644,8.677,.18,lead)
                bar(side*1.539,8.414,E-.164,.29,8.642,.367,pale)
                with frame(0,8.407,0,pi*.5):
                    hips(0,0,E+.017,8.438,3.617,E+1.363,1.138,roof)
        return_front(21.209,16.639,-21.206,16.639,37.14,E,False,r,6)
        box(0,8.159,E-.176,42.662,17.143,.354,anthracite)
        hips(0,8.323,E,43.1,17.284,62.453,4.728,roof)
        for x in [-12.798,12.798]:
            box(x,1.33,E-.078,8.392,5.62,.179,lead)
            hips(x,1.771,E,8.438,6.342,61.449,1.623,roof)
        for x in [-14.11,-10.817,-3.215,3.421,10.63,14.017]:
            box(x,7.539,62.381,1.116,.922,.868,new)
            box(x,7.539,62.858,1.308,1.128,.123,lead)
            for i in range(2):
                cyl(x+(i-.5)*.443,7.539,63.206,.127,.694,zinc)
                cyl(x+(i-.5)*.443,7.539,63.551,.186,.121,zincdark)
        setgroup(OFFICE,'No 31  /  lower wings and stepped roof')
        terraced(r)
def build():main()
