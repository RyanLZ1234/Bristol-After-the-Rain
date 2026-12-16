"""Gabled entrance and connecting arcade of the Museum Lecture Theatre.
Project the carved window heads through the brick skin. The street doors
have returns and the iron gates leave the timber doors well behind them.
"""
from lecture_fabric import *
from lecture_hall import GABLE,EDGE
from school_gable import arc_rose
import lecture_gate as lg

def shroud(x,y,b,w,h,d,mat0):
    for side in (-1.,1.):
        bar(x+side*w*.5,y+d*.5,b+h*.5,.137,d,h,mat0)
        box(x+side*w*.48,y+.079,b+.181,.247,.389,.398,mat0)
        course(x+side*w*.498,y+.065,b+.383,.23,.279,.092,shade)
def pickets(u,v,b,Z,n,c):
    for k in range(n+1):
        x=(k/n-.5)*u
        box(x,v,(Z+b)*.5,.022,.024,Z-b,c)
        cyl(x,v,Z+.053,.028,.134,c,5,.001)
    for h in (b+.076,b+.622,b+.709,Z-.216,Z-.127):
        bar(0,v-.007,h,u+.024,.04,.023,c)
    for s in (-1.,1.):
        bar(s*.501*u,v-.004,(Z+b)*.5,.044,.054,Z-b+.122,c)
        for h in (b+.436,Z-.024):
            for k in (-1,1):
                path=[]
                for j in np.linspace(0,1,25):
                    a=(j*2.48-.49)*pi
                    r0=.104-.082*j
                    path.append((s*(u*.5-.087+r0*cos(a)),v-.004,h+k*.05+k*r0*sin(a)))
                strand(path,.01,c)
def paired(r):
    # Carved two-centred arch with an inner cinquefoil profile.
    b=54.285
    base=56.281
    w=1.982
    for side in (-1.,1.):
        x=side*.506
        bar(x,.864,55.309,1.043,.172,2.324,r.choice(timber))
        arch_fill(x,.761,56.421,.495,.726,oak,24,.49)
        mould(x,.733,56.421,.434,.662,.076,.173,oak,26,.51)
        for i in range(9):
            u=x+(i-4)*.101
            bar(u,.701,55.32,.094,.038,2.049,r.choice([timber[-1],timber[-2],timber[-3]]))
        for z in (54.665,55.731,56.289):
            bar(x,.661,z,.911,.048,.069,cooper)
            for k in (-.35,-.177,.017,.179,.354):sphere(x+k,.623,z,.015,.019,.015,iron,6,5)
        arch_fill(x,.704,56.327,.418,.636,bronce,18,.513)
        bar(x,.657,55.937,.281,.051,.139,turquoise0)
        with frame(x,.092,b+.087):pickets(.967,0.,0.,2.133,7,cooper)
    box(0,1.661,55.678,2.414,1.453,3.542,course_dark)
    spandrel(0,-.15,base,.952,1.248,58.372,bed,.409,.997)
    shroud(0,-.224,b,2.008,base-b,1.052,sandstone)
    for side in [-1.,1.]:
        box(1.136*side,.547,56.431,.382,1.291,3.893,sand[1])
        box(1.224*side,-.112,54.253,.372,.586,.549,shade)
        for j in range(11):
            bar(1.115*side,-.158,56.351+j*.182,.36,.017,.176,r.choice(sand))
    for i in range(4):
        ring=1.005+.096*i
        crown_arc(0,-.151-.082*i,base,ring*2,1.198+i*.131,.271,quarry,r,.392,28,.128)
        for side in (-1,1):
            bar(ring*side,-.116-.073*i,55.301,.142,.296,1.997,r.choice(quarry))
            course(ring*side,-.14-.073*i,54.51,.248,.289,.198,sill)
    for sign in (-1,1):
        mould(sign*.84,-.212,base,.154,.277,.059,.161,light,14,.204)
        mould(sign*.573,-.216,base+.297,.162,.281,.065,.103,light,14,.261)
        beam((sign*.69,-.225,base+.032),(sign*.643,-.205,base+.429),.038,brown,7)
        beam((sign*.469,-.236,base+.357),(sign*.396,-.196,base+.677),.038,light,7)
    mould(0,-.231,base+.539,.412,.584,.077,.126,sandstone,24,.522)
    for u in (-.494,.494):box(u,.376,b-.138,.981,1.572,.304,capstone)
    for j in range(7):
        x=(j-3)*.284
        g=here(x,-.418)
        bar(x,-.269,(b+g)*.5-.027,.285,.323,max(.102,b-g+.082),r.choice(courses))
turquoise0=m('Colman / waypoint','427163','paint')

def traceried(r):
    # Five lancets in a common frame, stopped inner arches and cusps.
    b=59.317
    step=.617
    W=5*step
    skin(-W*.5,W*.5,b,61.631,glasswall,-.083)
    for j in range(5):
        x=(j-2)*step
        top=61.611
        bar(x,-.116,(b+top)*.5,.578,.042,top-b,r.choice(umberlight))
        arch_fill(x,-.131,top,.307,.636,r.choice(umberlight),21,.371)
        for dz in np.arange(b+.221,top,.244):
            bar(x,-.155,dz,.603,.017,.011,rib)
        for dx in (-.17,0.,.17):
            bar(x+dx,-.159,(b+top)*.5,.009,.018,top-b,rib)
        for z in (59.872,60.667,61.444):bar(x,-.176,z,.632,.047,.029,iron)
        mould(x,-.217,top,.29,.578,.049,.167,light,20,.441)
        for side in (-1,1):
            mould(x+side*.184,-.24,top-.042,.088,.133,.027,.104,brown,8,.247)
        if j<4:
            u=x+step*.5
            # Spandrel over the cusp; greenish lead glass in the lobe.
            arch_fill(u,-.118,62.283,.294,.587,r.choice(umberlight),18,.358)
            bar(u,-.136,62.34,.561,.047,.57,glasswall)
            arc_rose(u,-.21,62.395,.195,.236,light)
            mould(u,-.149,62.377,.283,.421,.092,.245,sandstone,22,.471)
            for z in (62.286,62.435):bar(u,-.202,z,.388,.014,.013,rib)
            bar(u,-.211,62.376,.014,.018,.443,rib)
    for k in range(6):
        x=(k-2.5)*step
        cyl(x,-.197,60.472,.041,2.314,light,10)
        if k in (0,5):bar(x,-.108,60.887,.136,.26,3.419,r.choice(quarry))
        for z in (b+.055,61.46,61.546):
            cyl(x,-.193,z,.071,.054,brown,9)
    water(r,-1.644,1.644,-.107,59.233,.144,.368)
    for j in range(5):
        x=(j-2)*.62
        bar(x,-.133,58.702,.592,.053,.494,r.choice(groundstone))
        mould(x,-.219,58.668,.251,.259,.067,.109,r.choice(quarry),14,.426)
        for s in (-1,1):
            bar(x+s*.278,-.185,58.564,.061,.141,.276,brown)
            mould(x+s*.131,-.225,58.649,.105,.104,.031,.073,brown,8,.041)
        bar(x,-.237,58.704,.046,.095,.21,brown)
        bar(x,-.206,58.55,.545,.068,.039,light)

def gable(r):
    batch('07 · Five lights')
    with frame(.5*(GABLE+EDGE),0,0):
        for sign in (-1,1):
            box(1.641*sign,1.987,58.044,1.027,4.039,10.66,bed)
            broken(r,1.172*sign if sign>0 else -2.133,2.133 if sign>0 else -1.172,-.072,53.819,58.268,.206,'wall')
        box(0,1.955,61.398,4.22,3.936,6.348,bed)
        paired(r)
        water(r,-2.142,2.142,-.027,58.317,.125,.382)
        broken(r,-1.733,1.733,-.05,61.632,64.028,.08,'tile')
        traceried(r)
        for sign in (-1,1):
            x=1.898*sign
            box(x,.073,59.269,.468,.536,10.801,bed)
            broken(r,x-.232,x+.231,-.203,53.939,64.562,.363,'cut',[(x-.136,.813)])
            course(x,-.031,54.471,.564,.691,.191,shade)
            bar(x,-.152,54.222,.595,.641,.464,groundstone[3])
            for h in (58.33,59.193,63.928,64.417,64.639):course(x,-.019,h,.557,.694,.153,capstone if h>64.6 else light)
        # Gabled front and back with a true pitched connecting ridge.
        z=64.097
        top=67.679
        for d in (-.037,3.956):
            face([(-2.019,d,z),(2.019,d,z),(0,d,top)],bed)
            for k in range(19):
                h=z+.181*k
                w=2.008*(1-(h+.157-z)/(top-z))
                broken(r,-w,w,d-.011,h,h+.177,.181,'ash')
        for j,x in enumerate((-.341,0.,.341)):
            h=65.956 if j==1 else 65.574
            bar(x,-.097,(64.152+h)*.5,.214,.077,h-64.152,glasswall if j==1 else sand[5])
            arch_fill(x,-.143,h,.116,.337,umberlight[j] if j==1 else sand[4],14,.355)
            mould(x,-.173,h,.112,.319,.05,.097,sandstone,16,.421)
            for side in (-1,1):
                bar(x+side*.133,-.149,(64.152+h)*.5,.056,.082,h-64.152,sandstone)
            for z0 in np.arange(64.258,h-.083,.301):bar(x,-.155,z0,.194,.018,.011,rib if j==1 else capstone)
        water(r,-.562,.562,-.118,64.066,.106,.215)
        for sign in (-1,1):
            with frame(2.172*sign,0. if sign>0 else 3.91,0.,sign*pi/2):
                box(1.971,.17,61.679,3.969,.384,5.701,bed)
                broken(r,.0,3.9,-.021,58.937,61.296,.193,'ash')
                broken(r,.0,3.9,-.024,61.291,63.79,.083,'tile')
                broken(r,.0,3.9,-.025,63.791,64.487,.209,'ash')
                for u in (.267,3.433):
                    bar(u,-.097,61.866,.377,.324,5.203,r.choice(sand))
                    course(u,-.097,64.505,.483,.433,.204,shade)
                for u in (1.5,2.798):
                    bar(u,-.105,60.123,.453,.179,1.829,sandstone)
                    bar(u,-.201,60.079,.247,.061,1.731,glasswall)
                    mould(u,-.218,60.91,.143,.236,.063,.139,sandstone,14,.46)
                    bar(u,-.176,63.947,.117,.067,.407,shade)
                water(r,-.051,3.993,-.041,64.542,.139,.327)
            with frame(1.011*sign,1.964,(top+z)*.5,0,sign*atan2(top-z,2.027)):
                box(0,0,.013,4.225,4.191,.123,slate)
                for d in (-2.04,2.09):
                    box(0,d,.078,4.368,.283,.253,sandstone)
                    box(0,d,.226,4.396,.324,.059,shade)
                for k in range(15):box((k-7)*.277,0,.084,.016,4.02,.021,lead)
        for u in np.linspace(.036,3.88,15):
            beam((0,u,67.726),(0,u,68.093),.014,cooper,5)
            if u<3.7:
                for h in (67.749,68.094):beam((0,u,h),(0,u+.273,h),.018,cooper,6)
                beam((0,u,67.748),(0,u+.273,68.087),.011,cooper,5)
                beam((0,u,68.087),(0,u+.273,67.748),.011,cooper,5)


def trim_workshop(q):
    # Recess the flat storage block by 2.59 m. The arcade occupies the
    # front strip and has open cut-outs above the brickwork. Original
    # adjoining corner at the former museum remains unchanged.
    def inward(x,y,z):
        i,j=ax.gallery(*ax.local(x,y))
        if i<39.07 and j<.055:
            x,y=ax.museum(i,j+2.597)
        return (x,y,z)
    roof=[[inward(*a)for a in tri]for tri in q['roof']]
    walls=[list(b)for b in q['walls']]
    for j in range(3):
        w=walls[j]
        w[:2]=inward(*w[:2],0.)[:2]
        w[2:4]=inward(*w[2:4],0.)[:2]
    return dict(q,walls=walls,roof=roof)
def bridge(r):
    batch('08 · Triple arcade')
    xs=(29.803,32.481,35.153)
    a=28.129
    b=39.04
    # Single-storey linking aisle with a surviving parapet and repeating
    # triangular apertures. The campaign marks are recessed into the door.
    box((a+b)/2,1.426,58.139,b-a,2.697,.179,capstone)
    box((a+b)/2,1.529,58.277,b-a,2.327,.134,deck)
    for k in range(9):box(a+.689+k*1.201,1.399,58.356,.045,2.119,.034,lead)
    last=a
    for i,x in enumerate(xs):
        w=1.892
        y=-.013
        u=x-w/2
        b0=(53.967,53.745,53.547)[i]
        spring=55.968
        height=1.323
        # Solid piers alternating with real reveals.
        box((last+u)*.5,1.263,55.215,u-last,2.54,5.884,bed)
        broken(r,last,u,-.018,52.922,55.961,.169,'wall')
        broken(r,last,u,-.022,55.937,58.105,.081,'tile')
        spandrel(x,-.024,spring,.948,height,58.129,redbed,.4,1.699)
        for n in range(12):
            lo=spring+.179*n;hi=lo+.173
            if lo>=58.047:break
            col=bandred if n in (3,8)else tilewarm
            for j in range(9):
                low=-.951+j*.212
                high=low+.206
                t=max(0,min(abs(low),abs(high))-.034)/.95
                curve=spring+1.403*math.sqrt(max(0.,1.-t*t))*(1-.4*t)
                if curve<lo:bar(x+low+.103,-.034,lo+.084,.206,.031,.164,r.choice(col))
        for j in range(3):
            crown_arc(x,-.119-j*.046,spring,w+j*.126,height+j*.083,.319,quarry,r,.387,20,.076)
        for side in [-1,1]:
            t=x+side*w*.5
            for k in range(3):
                bar(t+side*(.044+k*.062),-.078-.036*k,(b0+spring)*.5,.071,.209,spring-b0+.028,r.choice(sand))
            if i==1:
                for j in range(12):bar(t+side*.036,.751,b0+.106+.172*j,.074,1.711,.171,r.choice(groundstone))
            course(t+side*.072,-.14,b0+.021,.284,.319,.124,shade)
        for xx in [x-.981,x+.981]:
            z1=here(xx,-.169)-.176
            bar(xx,-.129,.5*(b0+.097+z1),.293,.29,b0+.097-z1,groundstone[1])
        # Glazed tympanum above the doors with a T-shaped fanlight.
        bar(x,.149,55.929,w,.133,.115,cooper)
        arch_fill(x,.013,spring,w*.5,height,r.choice(umberlight),28,.409)
        for u0 in (-.711,-.374,0.,.374,.711):
            high=spring+height*math.sqrt(1-(u0/.946)**2)*(1-.409*abs(u0/.946))
            bar(x+u0,.003,(spring+high)*.5,.026,.044,high-spring,zincdark)
        for h0 in (56.319,56.798):
            bar(x,-.018,h0,1.554 if h0<56.5 else 1.136,.052,.019,rib)
        if i!=1:
            bar(x,.043,(spring+b0)*.5,w,.099,spring-b0,cooper)
            for sign in [-1.,1.]:
                xx=x+sign*.447
                box(xx,-.031,(spring+b0)*.5,.879,.084,spring-b0-.096,eccles)
                for k in range(5):
                    bar(xx+(k-2)*.167,-.085,(spring+b0)*.5,.013,.019,spring-b0-.148,cooper)
                bar(xx,-.091,b0+.164,.812,.033,.201,footscrape0)
            latch(x+.081,-.091,b0+1.027)
            if i==2:
                sphere(x,-.121,55.693,.157,.047,.157,signWhite,16,8)
                bar(x-.421,-.128,54.876,.591,.027,.597,signWhite)
                bar(x-.421,-.15,55.139,.592,.029,.069,tagRed)
                for k,s in enumerate(('Geographical','Sciences','Lecture theatre')):
                    label(s,x-.421,-.157,54.973-k*.103,.067,cooper,0,.541,'Sans')
            else:
                for sign in (-1,1):
                    bar(x+sign*.421,-.097,b0+.625,.819,.029,1.083,distemper)
                    for j in range(4):bar(x+sign*.421,-.115,b0+.911+j*.053,.281+.055*j,.008,.008,cooper)
        else:
            # Clear space to the rear doors. No flat strip in the doorway.
            for sign in (-1,1):
                u0=x+sign*.466
                bar(u0,1.543,b0+.956,.922,.161,1.954,distemper)
                for k in (-1,1):
                    bar(u0+k*.19,1.442,b0+1.36,.317,.049,.839,glasswall)
                    bar(u0+k*.19,1.432,b0+.481,.342,.052,.713,r.choice(timber))
                bar(u0,1.408,b0+1.472,.809,.036,.041,sandstone)
                latch(x+sign*.117,1.331,b0+.891)
        # A level landing extending into the entrance.
        box(x,.844,b0-.403,w+.034,2.127,.813,capstone)
        for j in range(4):
            box(x,.035+j*.406,b0+.004,w-.014,.399,.044,r.choice(courses))
        last=x+w*.5
    box((last+b)*.5,1.207,55.211,b-last,2.638,5.788,bed)
    broken(r,last,b,-.131,52.532,55.997,.187,'wall')
    broken(r,last,b,-.134,55.951,58.124,.081,'tile')
    rainpipe(36.803,-.394,here(36.803,-.255),58.186,r,False,hoppers=(57.587,))
    # The smaller infilled lancet belongs to the junction with the old
    # museum. Its oculus and cusped leaves sit above two blank panels.
    with frame(37.802,-.225,0):
        bar(0,-.007,55.241,1.188,.239,5.439,bed)
        for i in (-1,1):
            bar(.259*i,-.141,54.621,.467,.063,2.375,signWhite)
            mould(.256*i,-.181,55.751,.229,.392,.083,.098,sandstone,20,.479)
        bar(0,-.201,54.732,.089,.126,2.619,sandstone)
        arch_fill(0,-.174,55.757,.588,1.253,groundstone[4],26,.52)
        crown_arc(0,-.228,55.728,1.052,1.156,.232,quarry,r,.438,26,.109)
        bar(0,-.214,56.272,.449,.088,.474,rib)
        arc_rose(0,-.296,56.287,.196,.277,light)
        course(0,-.111,53.414,1.338,.42,.184,shade)
    water(r,a,b,-.048,58.196,.176,.371)
    last=a
    for x in xs:
        xmin=x-.888
        box((last+xmin)/2,.062,58.643,xmin-last,.243,.791,bed)
        for k in range(5):
            xx=x+(k-2)*.36
            bar(xx-.174,.049,58.484,.072,.242,.551,sandstone)
            mould(xx,.046,58.546,.133,.197,.07,.271,r.choice(quarry),12,.728)
            spandrel(xx,-.041,58.544,.134,.202,59.022,sand[0],.728,.221)
        bar(x+.889,.051,58.489,.084,.233,.517,sandstone)
        last=x+.91
    box((last+b)/2,.067,58.654,b-last,.26,.795,bed)
    water(r,a,b,.071,59.082,.124,.39)
    # Close at the corner where the block steps back.
    box(38.934,1.141,54.897,.293,2.68,4.966,groundstone[2])
    # Workshop behind, its front kept well back beyond the pierced parapet.
    for x in (31.064,34.057):
        bar(x,2.365,59.511,1.352,.385,1.496,shade)
        grille(x,2.141,58.86,60.156,1.095,r,.306)
        course(x,2.191,58.804,1.418,.537,.142,groundstone[4])
    box(38.994,1.118,56.526,.111,2.71,7.839,bed)
footscrape0=m('Colman / worn threshold','585852','metal')
