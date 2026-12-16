"""At Tankard's Close the one-way lane is asymmetric. Between the two
junctions no unrestricted high-street double yellow template is applied.
Field references and the uncertain numbers are in field_notes_t41.txt.
"""
from road_skin import Joined,FILM,COURSE
from road_type import stencil
from tank_axis import offset,CROSS
from math import ceil,sin,cos,hypot,pi,tau
from random import Random
from kit import mat
import numpy as np

class Loss(Joined):
    """Leave actual holes in road paint by reserving a common FILM cut.
    No floating layer of false asphalt. Grates and slope clipping still
    belong to the road surface and show through the worn letters.
    """
    def _print(self,xy,z,material,lift):pass

def chipper(p):
    cut=Loss('flaked paint',joins=p.mark.joins)
    r=Random(29217)
    def damage(pt,scale=.086,wheel=.0):
        s,d=pt
        a=r.uniform(-.131,.119)+wheel
        length=scale*r.uniform(.459,1.431)
        w=scale*r.uniform(.167,.551)
        # Restrict to convex shards; the joined stroke solver assumes this.
        q=[(s+i*length*cos(a)-j*w*sin(a),d+i*length*sin(a)+j*w*cos(a))
           for i,j in [(-.73,-.34),(-.21,-.53),(.59,-.224),(1.,.29),(-.503,.374)]]
        cut.patch(q,None,FILM,p.map)
    def faded(s,d,span,side,n,scale=.086,wheel=.0):
        for j in range(n):
            pt=(s+r.uniform(-.5,.5)*span,d+r.uniform(-.5,.5)*side)
            damage(pt,scale*r.uniform(.571,1.461),wheel)
    return faded

def turns(p,s,d,scale,colour,age):
    # WAY is closest to the approaching driver. ONE is above it in
    # the field of view. Use its photo-derived spacing, not road names.
    for u,v,n in [(-.03,-.473,37),(.084,.472,26),(1.671,-.446,28),(1.666,.41,41)]:
        age(s+u*scale,d+v*scale,1.294*scale,.624*scale,n,.099*scale)
    p.words('WAY',s,d,1,1.628*scale,1.206*scale,colour)
    p.words('ONE',s+1.668*scale,d-.009,1,1.447*scale,1.253*scale,colour)
def arrow(p,s,d,h,colour,age):
    age(s,d,h*.93,.194,47,.079)
    a=h*.5
    p.line(s-a,s+.031*h,d,.146,colour)
    q=s+.021*h
    p.mark.patch([(q,d-.349),(s+a,d),(q,d+.349)],colour,FILM,p.map)
def approach(p):
    old=mat('University Walk / worn chalk','A9A69A','marking.faded')
    age=chipper(p)
    turns(p,212.76,-.175,1.,old,age)
    arrow(p,217.561,-.138,3.895,old,age)

# Parking-bay figures are small hand-cut, round-ended stencils, distinct
# from the stretched road type. x right, y up, 1 unit em height.
digits={
 '0':[(.47,.927),(.257,.909),(.093,.741),(.057,.431),(.127,.217),(.287,.09),(.549,.071),(.771,.138),(.907,.318),(.92,.646),(.802,.838),(.659,.904),(.461,.927)],
 '1':[(.124,.724),(.389,.818),(.527,.925),(.554,.052)],
 '2':[(.092,.705),(.174,.839),(.323,.919),(.618,.935),(.817,.854),(.908,.709),(.861,.571),(.719,.466),(.324,.288),(.126,.158),(.097,.07),(.944,.07)],
 '3':[(.067,.737),(.195,.857),(.426,.923),(.688,.892),(.866,.789),(.885,.678),(.744,.558),(.496,.497),(.737,.479),(.899,.344),(.909,.24),(.78,.119),(.543,.059),(.267,.085),(.076,.215)],
 '4':[(.698,.037),(.698,.916),(.578,.916),(.062,.307),(.98,.307)],
 '5':[(.912,.902),(.207,.902),(.134,.512),(.398,.604),(.622,.596),(.836,.503),(.916,.31),(.842,.166),(.659,.086),(.367,.061),(.197,.096),(.067,.199)],
 '6':[(.886,.793),(.726,.886),(.523,.918),(.332,.871),(.141,.712),(.097,.395),(.112,.254),(.217,.134),(.427,.064),(.692,.098),(.897,.244),(.877,.414),(.753,.546),(.484,.599),(.261,.55),(.124,.438)],
 '7':[(.057,.915),(.911,.915),(.625,.611),(.371,.186),(.337,.058)],
 '8':[(.50,.517),(.273,.564),(.114,.685),(.137,.826),(.327,.911),(.552,.941),(.79,.887),(.88,.773),(.806,.622),(.512,.51),(.274,.455),(.071,.328),(.113,.171),(.30,.079),(.53,.051),(.747,.106),(.893,.227),(.85,.373),(.714,.453),(.5,.517)],
 '9':[(.097,.187),(.285,.087),(.503,.078),(.726,.149),(.849,.294),(.898,.513),(.846,.743),(.71,.872),(.473,.929),(.249,.888),(.09,.767),(.092,.61),(.194,.477),(.41,.431),(.611,.441),(.866,.56)],
 'U':[(.097,.951),(.08,.357),(.159,.204),(.302,.097),(.491,.063),(.746,.099),(.901,.235),(.912,.931)]}
def axis(s,d,q=0.):
    # Rotate the full group so its poles point to the far kerb.
    def place(x,y):
        return s+cos(q)*x+sin(q)*y,d+sin(q)*x-cos(q)*y
    return place
def figure(p,pt,no,c,h=.459):
    n=len(no)
    for j,num in enumerate(no):
        p.draw([pt(h*(.678*(x-.5)+(j+.5-n/2)*.849),h*(y-.5))for x,y in digits[num]],h*.105,c)
def chair(p,pt,c,t=1.):
    def line(q,w=.089):p.draw([pt(t*x,t*y)for x,y in q],w*t,c)
    line([(-.159+.402*cos(a),-.118+.404*sin(a))for a in np.linspace(2.047,5.832,25)],.079)
    line([(-.235,.336),(-.158,-.049),(.304,-.049),(.439,-.379),(.574,-.339)],.104)
    line([(-.224,.151),(.119,.151)],.082)
    shape=[pt(t*(-.253+.123*cos(a)),t*(.514+.121*sin(a)))for a in np.linspace(0,tau,15,endpoint=False)]
    p.mark.patch(shape,c,FILM,p.map)
def plug(p,pt,col):
    def st(q,w=.079):p.draw([pt(x,y) for x,y in q],w,col)
    st([(.694*cos(a),.677*sin(a)) for a in np.linspace(.0,tau,34)],.059)
    st([(-.274,.192),(-.274,-.094),(-.136,-.242),(.121,-.242),(.271,-.092),(.271,.192),(-.274,.192)])
    for x in (-.146,.146):st([(x,.149),(x,.412)])
    st([(0.,-.225),(0.,-.394),(.064,-.474),(.195,-.491)])
    st([(-.333,.211),(.323,.211)],.088)

def boundary(s):return -offset(s,-1)+.262
def aisle(p,a,b,depth,skew,c,width=.079,border=True):
    # Rule a line between the given endpoints in station space. On a
    # bend, split every 40 cm before projecting onto the triangles.
    Q=lambda s:depth(s) if callable(depth) else depth
    def uv(s,t):
        x=s+t*skew
        return x,(1-t)*Q(s)+t*boundary(x)
    def bar(s,col):
        p.draw([uv(s,t) for t in np.linspace(0.,1.,10)],width,col)
    if border:
        p.line(a,b,Q,width,c)
        p.line(a+skew,b+skew,boundary,width,c)
        bar(a,c);bar(b,c)
    return uv,bar
def hatch(p,a,b,depth,skew,c,pitch=1.79,cross=False):
    uv,bar=aisle(p,a,b,depth,skew,c,.084)
    reach=abs(depth-boundary(.5*(a+b)))*.93
    for k in np.arange(a-reach+pitch*.44,b-.11,pitch):
        t0=max(0.,(a-k)/reach);t1=min(1.,(b-k)/reach)
        for direction in ([1,-1] if cross else [1]):
            if t1-t0<.019:continue
            p.draw([uv(k+reach*t,t if direction>0 else 1.-t)for t in np.linspace(t0,t1,8)],.076,c)


def parking(p):
    w=mat('Tankard / painted lettering','B6B29F','marking.chalk')
    ash=mat('Tankard / paint remnants','898782','marking.faded')
    white=mat('Tankard / desaturated white','AAA99F','marking.faded')
    yellow=mat('Tankard / faded hatching','B69243','marking.faded')
    amber=mat('Tankard / disabled spaces','C8A446','marking.ochre')
    blush=mat('Tankard / pink divisions','AA696E','marking.faded')
    peach=mat('Tankard / car charger','BF7679','marking.faded')
    old=mat('Tankard / old divisions','A28B54','marking.faded')
    faded=chipper(p)
    for s,d,l,h,num,t in [(258.46,-1.308,15.317,.843,216,.123),(258.52,.728,15.238,1.403,192,.096),
            (267.65,-1.323,1.576,.813,49,.099),(267.56,.736,1.714,1.261,58,.117),
            (303.417,-1.392,32.,.317,314,.092),(383.46,-1.983,16.515,.294,154,.114),
            (370.318,-1.964,9.04,1.064,233,.196),(373.031,-3.773,8.443,2.74,121,.254)]:
        faded(s,d,l,h,num,t)
    # Broad worn box opposite the engineering shutters. Five rectangular
    # stripes connect the straight edge of the entrance to the garden gate.
    p.lattice(251.11,266.494,-2.558,2.554,yellow,3.608)
    for d in (-2.114,-1.052,.0,1.053,2.111):p.dot(CROSS,d,1.456,.589,w)
    for s,d,t,col,u,h in [(270.818,.393,.905,white,275.32,3.693),
                          (315.764,.102,.905,w,320.283,3.692),
                          (361.314,-.08,.879,white,365.714,3.453)]:
        turns(p,s,d,t,col,faded);arrow(p,u,d,h,col,faded)
    # Parking before and after the kink in the Royal Fort wall. The
    # straightening curb is a datum, not an extrapolated road width.
    for a,b,depth,col in [(269.311,275.061,-1.632,blush),(275.061,280.426,-1.829,yellow),
                           (280.426,286.167,-1.951,amber)]:
        uv,bar=aisle(p,a,b,depth,0.,col,.071)
    for s,d in [(277.768,-2.88),(283.686,-2.952)]:chair(p,axis(s,d),amber,.889)
    figure(p,axis(282.731,-3.269),'42',amber,.456)
    start=286.17;span=2.877;pitch=2.262
    # The outside edge eases inward as the running lane narrows.
    def lip(s):return -1.297-.556*min(1.,max(0.,(s-302.)/15.83))
    for k in range(41):
        s=286.61+k*.761
        faded(s,lip(s),.636,.148,3+(k*5)%9,.092,.45*sin(k))
    for j,num in enumerate(('13','14','15','16','37','18','19','20','21','U','U')):
        s=start+span*j;end=s+span
        if j==10:end=317.91
        col=yellow if num in ('37','U') else blush
        m=(s+end)*.5
        q=(.46 if j<9 else .55)+.049*sin(1.894*j)
        x=m+.493+.168*cos(j*2.167);d=lip(m)-.903-.143*sin(4.739*j)
        faded(x,d,1.231,1.221,21,.091,.196)
        for t in (.24,.69):
            u=s+t*pitch;v=(1-t)*lip(s)+t*boundary(s+pitch)
            faded(u,v,.382,.749,5+j%4,.081,.218)
        uv,bar=aisle(p,s,end,lip,pitch,col,.078)
        figure(p,axis(x,d,q),num,col,.538)
        if num=='37':chair(p,axis(m+1.354,lip(m)-2.592,q),col,1.127)
    hatch(p,317.91,324.773,-1.863,pitch,yellow,1.913,True)
    # White outline around the cycle stands. The outer line continues
    # round the corner as a smooth arc traced by station-dependent samples.
    a=325.061;b=333.471
    def rack(s):return -2.069-.236*sin(pi*(s-a)/(b-a))
    p.line(a,b,rack,.087,white)
    p.draw([(a,rack(a)),(a+.302,-2.726),(a+1.148,-3.321),(a+2.007,boundary(a+2.007))],.08,white)
    p.draw([(b,rack(b)),(b+.224,-3.268),(b+.421,boundary(b+.421))],.082,white)
    p.line(a+2.007,b+.421,boundary,.073,white)
    hatch(p,333.551,347.63,-2.044,.37,yellow,2.527,True)
    # The narrow remnants at the east gutter are barely visible, in
    # sharp contrast to the surviving yellow hatching across the street.
    for u,v in [(268.85,280.256),(281.447,302.77),(305.617,320.18),
                 (322.813,335.113),(338.37,344.146),(351.51,358.32),
                 (360.625,366.391),(369.074,375.825),(378.863,393.935)]:
        p.line(u,v,lambda t:offset(t,1)-.298,.051,ash)
    # Four perpendicular bays and two pink charging bays. 44 is tentative.
    for j,num in enumerate(['39','43','38','44']):
        a=347.687+3.038*j;b=a+3.038;m=(a+b)*.5
        faded(m,-2.857,1.261,2.459,47,.096,.177)
        sc=amber if j!=2 else yellow
        uv,bar=aisle(p,a,b,-1.847,.211,sc,.087)
        figure(p,axis(m,-2.264),num,sc,.492)
        chair(p,axis(m+.094,-3.947),sc,1.027)
    # The observed runout ends against a tapered hatch. Its long diagonal
    # bounds the final charging bay, avoiding a repeated rectangular grid.
    for j,s in enumerate([359.84,362.925,366.073]):
        l=[0.,1.383,2.837][j]
        X=s+l;D=boundary(X)
        p.draw([(s,-1.947),(X,D)],.086,peach)
        if j==2:continue
        a=361.357 if j==0 else 364.564
        faded(a,-2.403,1.489,1.201,21,.074)
        if j==1:figure(p,axis(a,-2.267),'27',peach,.416)
        stencil(p.mark,'DEPT',axis(a+.244,-2.779),1.267,.341,peach,.176,p.map)
        plug(p,axis(a+.547+j*.567,-3.803),peach)
    p.line(359.84,366.073,-1.948,.081,peach)
    p.line(359.84,368.91,boundary,.081,peach)
    p.line(366.075,377.118,-1.945,.081,old)
    p.line(368.92,377.51,boundary,.078,yellow)
    for i in range(1,9):
        t=i/8
        s=366.073+t*(377.118-366.073)
        j=368.911+t*(377.51-368.911)
        p.draw([(s,-1.948),(j,boundary(j))],.106 if i!=8 else .071,old if i<6 else yellow)
    # A short wedge bridges the differently angled ends of the two runs.
    p.line(377.474,379.541,boundary,.069,old)
    p.draw([(377.116,-1.964),(378.553,boundary(378.553))],.063,old)
    # Worn yellow U bays and a separate single-stripe walking strip.
    for j,num in enumerate(['U46','U45','U44']):
        a=377.139+j*5.072;b=a+5.072;m=(a+b)*.5
        faded(m,-2.66,2.063,1.371,55,.134,.21)
        faded(m+1.219,-3.976,1.726,1.536,121,.139,.56)
        figure(p,axis(m-.788,-2.393,.52),num,old,.437)
        chair(p,axis(m+.441,-3.617,.568),old,.991)
        aisle(p,a,b,-1.947,2.384,old,.084)
    p.line(377.128,392.478,-.909,.074,old)
    for s in np.arange(377.18,391.641,.951):
        p.draw([(s,-.919),(min(392.428,s+.946),-1.947)],.078,old)
    # These lines are seen from the campus junction looking downhill.
    p.words('NO',401.424,-.331,-1,1.47,1.223,white)
    p.words('ENTRY',399.882,-.333,-1,2.339,1.194,white)
    for s in [403.457,403.144]:
        for d in [-2.327,-1.163,.002,1.164]:
            p.draw([(s,d),(s,d+.643)],.169,w)
    for u in (.163,.327):
        for sign in (-1,1):
            p.line(395.69,403.869,lambda s:sign*(offset(s,sign)-u),.064,yellow)
