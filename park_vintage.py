"""Two tenancies in the stepped frontage of 35–37 Park Street.

OSM 277783074 gives a single front. Datum and roof shared with terrace.py.
Approximate the visible risers and step in fascia, not the full pavement
fall, between units. Shopfit based on Sept 2025, not a current listing.
"""
from kit import *
from random import Random
import footing, terrace as t, great_george as gg, park_sash as ps, shopcraft as sc

PALE=t.M('DFDED5')
BLACK=t.M('232528')
RUBBER=t.M('343638')
HONEY=t.M('BD874C','wood')
YELLOW=t.M('F4DA2C')
GLAZE=t.M('C4D8D7','clear')

def bench(x):
    """Two simple wood stools. Feet are cut individually to the slope."""
    y=-.768
    z=footing.here(x,y)+.387
    for sign in (-1,1):
        u=x+.356*sign
        for side in (-1,1):
            v=y+side*.105
            foot=footing.here(u,v)-.016
            box(u,v,(foot+z-.058)*.5,.069,.051,z-.058-foot,HONEY)
        box(u,y,z-.057,.084,.308,.045,HONEY)
        box(x,y+sign*.103,z-.116,.825,.025,.093,t.WOOD)
        for a in (-1,1):
            beam((u,y+a*.122,z-.106),(u,y+a*.127,z-.106),.008,t.IRON,7)
    for i,col in enumerate(('B98349','A17345','B27E4C')):
        box(x,y+(i-1)*.102,z-.019,.978,.096,.038,t.M(col,'wood'))

def display(x,w,base,h,j,k,r):
    # A row of jackets on a rail among the existing display figures.
    with frame(x,-.019,base):
        if (k,j) in ((0,2),(1,0),(1,1)):
            z=min(1.84,h-base-.457)
            beam((-.5*w,-.184,z),(.5*w,-.184,z),.018,t.LEAD,8)
            n=round(w/.194)
            for i in range(n):
                a=w*((i+.5)/n-.5)
                bottom=r.uniform(.432,.853)
                col=r.choice(t.STOCK)
                beam((a,-.193,z),(a,-.188,z-.121),.006,t.IRON,5)
                t.vpoly([(a-.088,bottom),(a+.088,bottom+.02),(a+.081,z-.189),
                         (a,z-.098),(a-.1,z-.186)],-.287+r.uniform(-.072,.049),-.109,col)
        else:
            t.display(0,w-.157,h-base-.16,r,'clothes','Vintage')
    t.panel(x,-.391,(base+.327+h)*.5,w-.019,h-base-.327,GLAZE)
    if k==1:
        for i,letter in enumerate(('TH','Ri','FT')[j]):
            v=x+(i-.5)*.794
            with frame(v,-.404,h-.741+.077*sin(j*3+i*6.21),pitch=r.uniform(-.104,.084)):
                label(letter,0,0,0,r.uniform(1.12,1.345),t.M('D5AD75'),max_width=.797,font='Carved')
        if j==2:label('C O W',x+.25,-.405,base+.815,.21,PALE,font='Sans')

def entrance(a,d,h,k):
    w=d-a
    x=(a+d)*.5
    lo=max(footing.here(u,-.423) for u in (a,d))+.024
    top=min(lo+2.316,h-.128)
    for u in (a,d):
        box(u,-.203,(h+lo)*.5,.109,.456,h-lo+.051,BLACK)
        box(u,-.397,(h+lo)*.5,.052,.109,h-lo+.061,PALE if not k else RUBBER)
    box(x,-.223,lo-.16,w+.045,.535,.319,t.KERB)
    box(x,-.417,lo-.021,w+.045,.221,.046,t.SILL)
    box(x,-.151,(top+h)*.5,w,.327,h-top,RUBBER)
    if k:
        sc.panel_door(x,-.083,lo,w-.111,top-lo,BLACK)
        label('37',x,-.218,top-.314,.197,PALE,font='Roman')
        box(x,-.45,h+.321,.759,.063,.687,t.IVORY)
        for sign in (-1,1):
            with frame(x+.102*sign,-.488,h+.274,pitch=-sign*.138):
                box(0,0,0,.114,.016,.458,BLACK)
        box(x,-.486,h+.499,.286,.021,.121,BLACK)
    else:
        # A dark recessed entrance with one angled leaf on the left jamb.
        t.panel(x,-.016,(lo+top)*.5,w-.019,top-lo,t.M('161918'))
        label('35',x,-.363,top+.066,.129,t.IVORY,font='Roman')
        with frame(a+.053,-.365,lo,.41):
            box(.389,0,.119,.788,.062,.238,RUBBER)
            t.panel(.398,-.029,(top-lo+.22)*.5,.792,top-lo-.24,GLAZE)
            for xx in (0,.79):box(xx,0,(top-lo)*.5,.068,.079,top-lo,BLACK)
            box(.397,0,top-lo-.041,.786,.075,.078,BLACK)
            box(.687,-.054,1.128,.038,.053,.522,t.BRASS)

def shop(w,b,k):
    r=Random(32591+k)
    top=b-.753
    base=footing.here(w*.511,-.51)-.009
    x=.5*w
    box(x,-.194,b-.369,w-.017,.406,.761,BLACK)
    box(x,-.404,b-.372,w-.124,.041,.651,YELLOW)
    for d,h,t0 in ((.477,top+.031,.061),(.524,b-.036,.069),(.47,b-.106,.024)):
        box(x,-d*.5,h,w-.012,d,t0,RUBBER)
    label('T H R I F T    S T O R E' if k else 'T H E    V I N T A G E',
          x-.336*k,-.435,b-.387,.624,BLACK,max_width=w-.469-.885*k,font='Sans',outline=.004)
    left=.147;right=w-1.177 if k else w-1.623
    d=(right-left)/3
    low=footing.here(.018,-.4)-.257
    box((left+right)*.5,-.195,(base+low+.322)*.5,right-left,.409,base+.322-low,BLACK)
    box((left+right)*.5,-.297,base+.296,right-left,.312,.065,PALE)
    box((left+right)*.5,-.008,(top+base+.318)*.5,right-left,.013,top-base-.318,t.M('373737'))
    for j in range(3):
        display(left+(j+.5)*d,d,base,top,j,k,r)
    for j in range(4):
        u=left+j*d
        box(u,-.312,(top+base+.316)*.5,.062,.213,top-base-.294,PALE)
        box(u,-.425,(top+base+.316)*.5,.029,.024,top-base-.313,t.IVORY)
    for u in (.058,w-.053):
        box(u,-.207,(low+top)*.5,.115,.427,top-low,BLACK if k else PALE)
        box(u,-.264,base-.29,.119,.372,1.104,BLACK)
    entrance(right,w-.119,top,k)
    if k:
        for u in (.685,1.764):bench(u)
    for j in range(3):
        box(left+(j+.5)*d,-.219,top-.087,d-.105,.063,.041,t.IVORY)

def make(w,e):
    r=Random(277783074+371)
    m=ps.front_wall(35,t.M('BAAB92','stone'),e)
    span=w*.5
    fw=1.359
    xs=[span*(j+.5)/3 for j in range(3)]
    for k in range(2):
        b=3.553+.343*k
        with frame(k*span,0,0):
            shop(span,b,k)
            # Both sets of 3 x 2 sashes follow the shop step. The capping
            # remains one architectural line below the actual tiled roof.
            for upper in (0,1):
                shift=.306*k
                start=6.963+shift if upper else b
                end=e if upper else 6.963+shift
                z=(7.408 if upper else 4.218)+shift
                h=1.711 if upper else 2.108
                gg.reveal(span,start,end,[(x,fw,z,z+h) for x in xs],m)
                for x in xs:
                    t.sash(x,z,fw,h,r,t.IVORY,rows=1)
            x=.143 if k else .117
            box(.052,-.161,(b+e-.371)*.5,.101,.039,e-.371-b,t.M('B6A58D','trim'))
            for n in range(8):
                curr=lambda f:(x+.018*cos(f*1.414),-.204,b+.024+(e-b-.354)*f/8)
                beam(curr(n),curr(n+1),.009,RUBBER,6)
                u,v,a=curr(n)
                box(u,-.179,a,.046,.071,.03,t.LEAD)
    t.cornice(w*.5,w,e,t.SILL,False)
    box(w*.5,-.178,e-.437,w,.168,.083,t.M('A69376','trim'))
    box(w*.5,-.193,e-.493,w,.167,.031,t.M('746B5F','trim'))
