"""Ada Lovelace. Two projecting brick returns with a recessed staircase
between them, the Engineering Mathematics lettering and two rows of sash
units on the north wing. OSM 41180601. All heights are m AOD.
"""
from tank_labs import *
from tank_landing import marine,cast,granite,flashing
from tyndall_ground import plate
from north_street import floor_z
warmred=colours('Ada / dusty facing','935B40 92563F 985B40 995E46 92573E 945639 96583E 985A42 9A6145','brick.ada')
brindle=colours('Ada / dark courses','653E30 674135 6D4935 633C33 694937 694235 6D4A3A','brick.ada')
band=colours('Ada / anodised warm white','B2B2AB B7B4AF B1B3AD B6B4B1 B2B2B3 C1B9B0','metal')
shades=colours('Ada / blue linen','307192 377293 275F80 497B91 317492 2C6C8B','fabric')
spandrel=colours('Ada / flat aluminium','A5A5AB AAAAAC A1A1A8 B0AFB4 A8A7AD AAAAB1','metal')
moss=colours('Ada / rain tracks','524B34 644433 644937 725038 6C4C34','brick.ada')
trim=m('Ada / limestone trim','BAAD9A','stone.tank')
sign=m('Ada / lettershadow','282831','iron')
column=m('Ada / entrance surround','B9AF9F','stone.tank')
silverwhite=m('Ada / aluminium sill','ACAEAD','metal')
yellow=m('Ada / push plate','DDBD65','paint')
cyan=m('Ada / signs','287079','paint')
L1=75.424
L2=78.489
LH=1.872

def cap(q,j):
    t=q['profile'][2]
    # Continuous thin coping; the lidar peak along the main block is
    # behind this face, where the separate upper plant housings stand.
    for k,f in enumerate(q['walls']):
        a,b,x,y=f[:4]
        edge=Edge((a,b),(x,y))
        if edge.w<.037 or f[8]>t-.174:continue
        with frame(*edge.place()):
            w=edge.w
            height=.299 if j==0 else .367
            if j==0 and k==5:
                for l,u in [(0,w*.457),(w*.545,w)]:
                    box(.5*(l+u),.121,t+height/2,u-l+.041,.243,height,warmred[1])
                    box(.5*(l+u),.107,t+height,u-l+.056,.289,.043,lead)
            else:
                box(w*.5,.121,t+height/2,w+.041,.243,height,warmred[3])
                box(w*.5,.117,t+height,w+.063,.291,.048,lead)
            box(w*.5,.241,t+.072,w+.037,.108,.161,lead)
    if j==0:
        with frame(*MATH.place()):
            for z in [.374,.761]:beam((5.02,.417,t+z),(6.296,.417,t+z),.021,steel_grey)
            for x in [5.06,5.657,6.212]:cyl(x,.416,t+.369,.025,.76,steel_grey)
            with frame(5.811,8.01,t):plant(4.12,4.274,2.153,Random(301),True)

def letters(txt,x,y,z,w,h,mat,style='Sans'):
    label(txt,x+.013,y+.009,z-.014,h,sign,0,w,style)
    label(txt,x,y-.01,z,h,mat,0,w,style)

def campus_plate(x,z,w,y=-.083):
    h=w*1.273
    bar(x,y,z,w,.037,h,white)
    bar(x,y-.022,z+.516*w,w,.028,w*.234,blue)
    label('University of Bristol',x,y-.041,z+.526*w,.074*w,paper,0,w*.924,'Sans')
    for j in range(4):
        bar(x,y-.022,z+w*(.308-.062*j),w*(.611 if j%3==0 else .832),.014,.026*w,lead)
    label('PERMIT PARKING',x,y-.037,z-.072*w,w*.097,wine,0,w*.861,'Sans')
    for j in range(4):
        bar(x,y-.023,z-w*(.201+.048*j),w*(.523 if j%3==0 else .783),.014,.013*w,lead)
    for i in (-1,1):beam((x+i*w*.407,y-.032,z-w*.511),(x+i*w*.407,y+.076,z-w*.511),.013,zinc)

def sign_side(w,z,e,r,main=False):
    skin(0,w,z,e,warmred[3])
    c=.5*w
    name_at=76.067 if main else 76.217
    h=.383 if main else .279
    letters('Ada Lovelace',c,-.054,name_at+.277,min(3.91,w-.41),h,alabaster)
    letters('Building',c-.486,-.054,name_at-.124,min(2.5,w-.52),h,alabaster)
    for xx in (c-.93,c+.96):
        bar(xx,-.044,name_at-.712,.244,.237,.155,lead)
        bar(xx,-.164,name_at-.734,.164,.04,.068,bulb)
    for xx in np.arange(.431,w,.88):runnels(r,xx,-.002,e+.014,.221,.983,brindle,5)

def double_doors(x,z,r):
    # One fixed opening and two equal leaves. Mapped position at the
    # upper platform, not at the street door of the small wing.
    c=x;d=.564;w=1.776;h=2.278
    for j in (-1,1):
        a=c+j*.444
        bar(a,d,z+h*.5,.881,.049,h,cool[3])
        bar(a,d-.059,z+.125,.887,.101,.247,alum)
        for t in (-1,1):bar(a+t*.402,d-.064,z+h*.5,.067,.132,h,chrome)
        for t in (1.098,2.214):bar(a,d-.085,z+t,.836,.092,.099,silverwhite)
        for t in (.812,1.457):beam((c+j*.145,d-.132,z+t),(c+j*.145,d-.238,z+t),.017,chrome)
        cyl(c+j*.145,d-.247,z+1.112,.024,.731,chrome)
        bar(a,d-.151,z+1.074,.506,.012,.062,paper)
        bar(a,d-.133,z+1.68,.199,.013,.246,paper)
        bar(a,d-.144,z+1.768,.184,.011,.045,wine if j<0 else marine)
    for xx in (x-.983,x+.968):
        bar(xx,.417,z+.946,.131,.111,.302,lead)
        bar(xx,.345,z+.969,.089,.054,.201,yellow)
    bar(x,.344,z+.001,w+.047,.688,.023,lead)

def tower(w,z,e,r):
    base=ADOOR;roof=79.154
    mid=w*.5;open_w=1.105
    skin(0,w,z,base,warmred[1])
    recess(mid,w,base,roof,.758,lead,void)
    # Lower court and lettered panel, with satin-finish columns accepting
    # separate shadow lines at the beam and near the entrance threshold.
    l=.192;a=w*.436;b=w*.543;D=w*.929
    bar(a*.5,.099,base+.526,a,.209,1.19,warmred[1])
    with frame(0,.224,0):
        framed(l,a-.156,base+1.119,1.677,r,3,chrome,.233,cool[4],(),True,alum)
    bar((a+b)*.5,.441,base+1.379,b-a,.102,2.875,cyan)
    for i in range(6):
        bar((a+b)*.5,.377,base+2.58-i*.193,b-a-.282,.041,.029,blue)
    for i,j in ((b,b+.764),(D,w)):
        box((i+j)*.5,.371,base+1.385,j-i,.644,2.83,column)
    centre=(b+.764+D)*.5
    double_doors(centre,base,r)
    for i,j in [(b+.764,centre-.888),(centre+.888,D)]:
        with frame(0,.264,0):
            framed(i,j,base,2.44,r,1,alum,.282,cool[5],(.398,),False)
        bar((i+j)*.5,.146,base+1.207,j-i,.052,.139,alum)
    bar(centre,.262,base+2.602,D-b-.768,.279,.712,opal)
    for j in (0,1):
        x=centre-.226+j*.449
        bar(x,.089,base+2.618,.395,.113,.286,marine)
    for i in (0,a,b,w):
        box(i,.171,base+1.412,.162,.412,2.881,chrome)
    for i in (0,w):
        bar(i,-.064,base+1.439,.166,.147,.211,lead)
        bar(i,-.149,base+1.442,.137,.041,.139,white)
    h=76.569;H=77.659
    for j in range(8):
        x=(j+.5)*w/8.
        box(x,-.153,(h+H)/2,w/8.-.006,.689,H-h,spandrel[j%5])
    bar(mid,-.46,h+.009,w+.049,.139,.059,lead)
    bar(mid,-.454,H-.022,w+.065,.162,.051,silverwhite)
    box(mid,.086,h-.023,w,.986,.06,alum)
    letters('Engineering Mathematics',w*.729,-.518,(h+H)*.5-.011,w*.49,.486,sign,'Sans')
    for j in range(9):
        x=w*(j+.5)/9.
        cyl(x,-.145,h-.083,.107,.029,bulb,14)
        if j==4:continue
        with frame(w*j/9.,.188,0):
            framed(0,w/9.,H,roof-H,r,1,alum,.096,cool[(j+2)%5],(),False,weight=.041)
    for i,j in ((0,a),(b,w)):
        for x in (i+.102,j-.073):
            cyl(x,.067,(H+roof)/2,.082,roof-H+.059,silverwhite,12)
    # The split between bricks is deep enough to show returns beside
    # each recessed landing. Leave a narrow open slot to the roof.
    l=mid-.544;u=mid+.544
    for i,j in ((0,l),(u,w)):
        corner=(i,i+1.182) if i==0 else (j-1.182,j)
        S,T=corner
        prev=roof
        for level in (80.129,83.113,86.089):
            skin(i,j,prev,level,warmred[3 if i==0 else 2])
            skin(i,S,level,level+1.543,warmred[3])
            skin(T,j,level,level+1.543,warmred[2])
            framed(S,T,level,1.543,r,1,alum,.119,cool[3],(.614,),True,chrome)
            prev=level+1.543
        skin(i,j,prev,e,warmred[3])
        bar((i+j)*.5,-.039,roof-.011,j-i+.064,.311,.171,alum)
        for xx in np.arange(i+.669,j,.842):runnels(r,xx,-.002,e,.408,1.276,brindle,4)
    recess(mid,u-l,H,e,1.701,brindle[1],sign)
    for level in (H,79.057,82.061,85.036,88.051):
        bar(mid,.738,level,u-l,1.578,.21,spandrel[1])
        if level>87.2:continue
        with frame(mid,1.301,0):
            framed(-open_w*.49,open_w*.49,level+.122,1.34 if level<78. else 2.539,r,2,lead,.221,cool[1],(.479,),False)
        if level>78.:
            for t in (.291,.868):beam((l,.254,level+t),(u,.254,level+t),.021,alum)

def sash(a,b,z,h,n,r,blue_blind=False):
    pitch=(b-a)/n
    recess((a+b)*.5,b-a,z,z+h,.274,lead,void)
    for j in range(n):
        u=a+j*pitch;v=u+pitch;x=(u+v)*.5
        skin(u,v,z,z+h,r.choice(cool+pane),.202)
        top=blue_blind and (6<=j<=8 or 13<=j<=15)
        cloth=r.choice(shades) if top else r.choice(drape)
        ht=r.choice([.574,.801,.73]) if top else r.choice([0.,0.,0.,.134,.394,.874])
        if ht>.016:
            skin(u+.03,v-.04,z+h*(1.-ht),z+h-.04,cloth,.178)
            bar(x,.153,z+h*(1.-ht),pitch-.027,.071,.035,alum)
            if not top and ht>.31:
                for y in np.arange(z+h*(1.-ht),z+h-.04,.038):bar(x,.131,y,pitch-.071,.027,.014,tarnished)
        for dz in ((.286,.668) if j%3==0 and not blue_blind else (.451,)):
            bar(x,.072,z+h*dz,pitch,.164,.048,alum)
        for t in (0,h):bar(x,.062,z+t,pitch,.092,.054,silverwhite)
        if j in (3,11) and not blue_blind:
            bar(x,.043,z+h*.719,.321,.121,.316,lead)
            beam((x,-.033,z+h*.719),(x,-.067,z+h*.719),.119,iron,12)
        if j%4==0:runnels(r,u+.117,-.009,z-.067,.19,.654,brindle)
    for j in range(n+1):
        xx=a+j*pitch
        bar(xx,.036,z+h/2,.126,.259,h+.03,r.choice(band))
        bar(xx,-.072,z+h/2,.092,.083,h+.044,silverwhite)
    for t in (z-.041,z+h+.047):
        bar((a+b)/2,-.026,t,b-a+.146,.232,.082,band[2])
        bar((a+b)/2,-.131,t-.046,b-a+.163,.064,.029,lead)

def low_strip(w,z,r,gaps,base=72.767,ht=.988):
    """Infill between two dark header slots uses soldier bricks.
    Keep the masonry behind both short ribbons and actual openings."""
    last=0.
    for i,(a,b,n) in enumerate(gaps):
        if b>w+.001:raise ValueError(('Ada lower strip',w,a,b))
        skin(last,a,base,base+ht,warmred[4])
        if n==0:
            recess((a+b)/2,b-a,base,base+ht,.233,brindle[4],iron)
            for x in (a-.094,b+.09):
                for q in range(4):
                    bar(x,-.004,base+ht*(q+.5)/4,.067,.016,ht/4-.009,brindle[(i+q)%6])
        else:
            framed(a,b,base,ht,r,n,alum,.264,r.choice(cool),(.464,),True,alum,weight=.039)
            bar((a+b)*.5,.082,base+ht-.024,b-a,.167,.067,tarnished)
        last=b
    skin(last,w,base,base+ht,warmred[3])
    skin(0,w,z,base,warmred[2])
    skin(0,w,base+ht,L1,warmred[3])
    for x in np.arange(.247,w,.281):
        runnels(r,x,-.003,r.uniform(71.894,72.151),r.uniform(.094,.31),.397,brindle,5)
    bar(w*.5,-.006,base+ht+.119,w,.022,.226,r.choice(warmred))

def lab(w,z,e,r):
    slot=[]
    # Groups and their short vents appear together at street height.
    # Estimate clearances from the 19.75 m measured end-to-end width.
    lengths=[2,3,4,3,2]
    gap=.608;u=.475
    pitch=(w-2*u-(len(lengths)+1)*gap)/sum(lengths)
    for n in lengths+[0]:
        for x in (u+.126,u+.452):slot.append((x-.052,x+.052,0))
        u+=gap
        for k in range(n):
            x=u+.5*pitch
            slot.append((x-.416,x+.416,1))
            u+=pitch
    low_strip(w,z,r,slot)
    for kk,h in enumerate((L1,L2)):
        sash(.071,w-.065,h,LH,19,r,not kk)
        skin(0,.071,h,h+LH,warmred[1]);skin(w-.065,w,h,h+LH,warmred[2])
        skin(0,w,h+LH,L2 if not kk else e,warmred[4])
    for x in np.arange(.067,w,.494):
        if r.random()>.251:runnels(r,x,-.002,e+.27,r.uniform(.092,.556),r.uniform(.411,1.231),moss,7)
    for x in [1.146,4.362,12.33,15.363]:
        bar(x,-.022,L1+LH+.402,.169,.101,.212,brindle[2])
        beam((x,-.066,L1+LH+.402),(x,-.104,L1+LH+.402),.044,cast)
    campus_plate(w-.417,74.561,.561)
def front(j,k,w,z,e,r):
    if j==0 and k==5:tower(w,z,e,r)
    elif j==2 and k==3:lab(w,z,e,r)
    elif j==2 and k in (2,4):
        skin(0,w,z,L1,warmred[6])
        for h in (L1,L2):
            d=1.086 if k==2 else min(w*.47,6.214)
            l,u=(w-d,w-.072) if k==2 else (.069,d)
            skin(0,l,h,h+LH,warmred[4]);skin(u,w,h,h+LH,warmred[5])
            sash(l,u,h,LH,max(1,round(u-l)),r)
            skin(0,w,h+LH,L2 if h==L1 else e,warmred[4])
        if k==2:
            letters('Ada Lovelace',w*.393,-.061,76.648,w*.488,.345,alabaster)
            letters('Building',w*.297,-.057,76.311,w*.326,.347,alabaster)
            bar(w*.49,-.068,75.39,.296,.233,.194,lead)
    elif j==0 and k in (4,6):
        a=max(0,w-8.909) if k==4 else .039
        b=w-.054 if k==4 else min(w,9.173)
        if z>82.93:return False
        start=max(80.077,z+.136)
        skin(0,w,z,start,warmred[3])
        for h in [start,83.113,86.089]:
            skin(0,a,h,h+1.544,warmred[2]);skin(b,w,h,h+1.544,warmred[3])
            sash(a,b,h,1.544,max(1,round((b-a)/1.179)),r)
            skin(0,w,h+1.544,e if h>86. else 86.089 if h>83. else 83.113,warmred[3])
    elif j==3 and k in (0,7,8):skin(0,w,z,e,warmred[4])
    else:return False
    return True
