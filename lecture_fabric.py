"""Colman's theatre and aisle on University Road, NHLE 1282082.
Common stonework and masonry. Facades face -y. Gaps between blocks are
true beds over a continuous backing. Blue-grey runoff follows drip lines.
"""
import math
from campus_masonry import *
from school_gable import dyed,dressed,tide,flint,shell,shade,course_dark
import school_axis as ax

BU='10  /  University Road'
def batch(label0):setgroup(BU,'Museum Lecture Theatre / '+label0)
bed=m('Colman / lime beds','998D77','stone.portland')
sand=colours('Colman / snecked ashlar','C7B997 C2AF92 B5A990 B5AA93 AEA494 C4B599 B6AD97 B4A58D D1C29E B7AD98 BBA991 C5B79A BCA982 B19E86','stone.portland')
groundstone=colours('Colman / ground contact','897D68 93866D 9C896E 817B6A 958472 8F846B 6C6956','stone.soiled')
darklime=colours('Colman / parapet drip','554F47 625E51 67604D 75694E 5B564A 5A5347','stone.soiled')
quarry=colours('Colman / newly cut blocks','D7BE92 D6C199 CEB484 C9B691 C7AE87 C9B594 C4AF8B','stone.portland')
tilewarm=colours('Colman / red facing','A8684B AB7756 A36A4F A1694F A77050 B4805A BE8B64 9D624D 96634D B47C5B B28561 A67150','stone.split')
bandred=colours('Colman / diaper course','883F34 98453C 903D32 864135 8B3E31','stone.split')
redbed=m('Colman / sheltered orange joint','966C54','stone.pennant')
sandstone=m('Colman / jointing repairs','C8B28B','stone.portland')
capstone=m('Colman / slate damp course','877B5D','stone.soiled')
louvres=m('Colman / painted louvre','A09079','paint')
slate=m('Colman / Welsh slate','535252','slate')
zincgrey=m('Colman / lead sheet','65655F','metal')
cooper=m('Colman / painted steel','363831','iron')
eccles=m('Colman / green metal doors','3B4D48','paint')
deck=m('Colman / terrace asphalt','65625C','concrete')
poles=m('Colman / drain shoes','4E463D','rust')
lanterns=colours('Colman / lantern glass','809098 667A83 819197 7E928E 96A09D 97A4A5 788C8F 5B6D6D','window')
umberlight=colours('Colman / old leaded panes','46464A 393E44 505153 525252 3F4342 434440 4E514E','window')
timber=colours('Colman / weathered oak','524235 5F5041 5C4837 534637 55412F 5E5143 6C5947','paint')
distemper=m('Colman / pale lead paint','BAAE91','paint')
glasswall=m('Colman / ground-floor shade','232527','matte')
def broken(r,x0,x1,y,z,Z,h=.177,style='ash',columns=()):
    if x1-x0<.067 or Z-z<.035:return
    brick=style=='tile'
    skin(x0,x1,z,Z,redbed if brick else bed,y+.008)
    nr=max(1,round((Z-z)/h))
    rows=np.arange(1,nr+1) if brick else np.cumsum([r.uniform(.707,1.26) for i in range(nr)])
    levels=np.r_[z,z+(Z-z)*rows/rows[-1]]
    for row,(lo,hi) in enumerate(zip(levels,levels[1:])):
        if brick:
            special=(row in (4,5,13,14,22,23))
            width=.224 if not special else .127
            x=x0
            while x<x1-.014:
                t=min(x1,x+(1. if row%2 or x>x0 else .5)*width)
                ma=r.choice(bandred if special else tilewarm)
                drip=r.uniform(.004,.012)
                if special and row%2==1:
                    drip=r.uniform(.012,.028)
                    ma=r.choice([bandred[2],bandred[4],bandred[0],poles])
                if t-x>.015:bar((x+t)*.5,y-drip*.5,(lo+hi)*.5,t-x-.006,drip,hi-lo-.007,ma)
                x=t
            continue
        x=x0
        while x<x1-.019:
            u=r.uniform(.242,.69) if style!='rough' else r.uniform(.171,.501)
            if x+u+.127>x1:u=x1-x
            t0=lo-z
            bleed=max((r0*math.exp(-abs(x+.5*u-c)*3.6)for c,r0 in columns),default=0.)
            rain=max(.0,(Z-hi+.035))
            runoff=bleed*(.52+.48*cos(x*17.36))*math.exp(-rain*.83)
            if style=='cap':palette=darklime if r.random()<.59 else groundstone
            elif style=='wet':palette=groundstone if r.random()<.78 else darklime
            elif style=='wall' and t0<.261+r.uniform(-.095,.131):palette=groundstone
            elif r.random()<runoff:palette=groundstone if rain>.396 else darklime
            elif style=='rough':palette=shell
            elif style=='cut':palette=quarry
            else:palette=sand
            split(x+.0035,x+u-.0035,y,lo+.003,hi-.003,r.uniform(.006,.016) if not style=='rough' else r.uniform(.022,.042),r.choice(palette),r)
            x+=u
def water(r,a,b,y,z,h=.162,deep=.364):
    n=max(1,round((b-a)/.877))
    w=(b-a)/n
    for k in range(n):
        x=a+(k+.5)*w
        bar(x,y,z,w-.004,deep,h,r.choice(groundstone))
        bar(x,y-.016,z+h*.356,w-.003,deep+.046,.069,r.choice(darklime))
        bar(x,y+.022,z-.57*h,w-.004,deep-.029,.044,r.choice(quarry))
        if r.random()<.714:
            bar(x,y-.5*deep,z-.017,w-.022,.017,.039,r.choice([shade,sill,capstone]))
def crown_arc(x,y,b,w,h,depth,ma,r,cut=.361,n=24,extra=.164):
    """A ring of separate voussoirs following the same openings as the jambs."""
    R=w/2
    def pt(a,offset,y1):
        c=cos(a)
        return (x+c*(R+offset),y1,b+sin(a)*(h+offset)*(1-cut*abs(c)))
    for i in range(n):
        a=i*pi/n+.0017;b1=(i+1)*pi/n-.0017
        deep=y-r.uniform(.003,.009)
        q=[pt(u,j,v)for v in (deep,y+depth)for u,j in ((a,0.),(a,extra),(b1,extra),(b1,0.))]
        mesh(q,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(3,2,6,7),(0,3,7,4),(1,5,6,2)],r.choice(ma))
def spandrel(x,y,b,radius,rise,h,mt,point=.37,t=.297):
    """Fill only the wedge above the intrados. Jamb and reveal retain depth."""
    pts=[]
    for j in range(37):
        a=pi*j/36
        pts.append((x+radius*cos(a),y,b+rise*sin(a)*(1-point*abs(cos(a)))))
    for a,c in zip(pts,pts[1:]):
        v=[(p[0],y+k,p[2]+z*(h-p[2])) for k in (0.,t)for p,z in ((a,0),(a,1),(c,1),(c,0))]
        mesh(v,[(0,1,2,3),(0,3,7,4),(5,6,2,1),(7,6,5,4)],mt)

def grille(x,y,z,Z,w,r,cell=.115):
    bar(x,y,(z+Z)*.5,w,.063,Z-z,glasswall)
    for u in np.linspace(x-w/2,x+w/2,max(2,round(w/cell)+1)):
        box(u,y-.048,(z+Z)*.5,.011,.018,Z-z,r.choice([cooper,cooper,poles]))
    for h in np.linspace(z,Z,max(2,round((Z-z)/cell)+1)):
        bar(x,y-.067,h,w,.019,.011,cooper)
def vent(x,y,z,w,h,r):
    bar(x,y,z,w+.114,.141,h+.118,r.choice(quarry))
    grille(x,y-.097,z-h/2,z+h/2,w,r,.056)
    course(x,y-.124,z-h*.5-.039,w+.177,.221,.081,sill)

def latch(x,y,z):
    bar(x,y,z,.058,.014,.164,cooper)
    sphere(x,y-.057,z+.037,.042,.057,.041,brass,8,5)
    cyl(x,y-.029,z-.046,.012,.026,zincgrey,7)
