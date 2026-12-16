"""Individual street-front fittings, Park Street 22–38. September 2025 survey.
The bowed display windows in Chambers are used here only as building kit.
Shop stock and display lighting are interpretive, not a merchandise inventory.
"""
from kit import *
import terrace as t, chambers as ch
INK=t.M('202326')
DUST=t.M('777369','metal')
CABLE=t.M('332F28','rubber')
GLASS=ch.GLASS
CREAM=t.M('F2EACF')
BLUE=t.M('122870')
BOLD=t.M('133783')
GOLD=t.M('DCC189')
SILVER=t.M('BDC2C3','metal')
def trim(x,y,z,w,h,m,tb=.041):
    for s in (-1,1):
        box(x+s*(w-tb)*.5,y,z,tb,.078,h,m)
        box(x,y,z+s*(h-tb)*.5,w,.078,tb,m)
def casing(w,b,c,m,edge=.949):
    h=b-edge
    box(w/2,-.12,b-edge*.5,w,.596,edge,m)
    for up,col,depth,thick in [(h-.018,INK,.493,.062),(h+.07,m,.512,.084),(b-.065,c,.524,.12),(b+.021,DUST,.573,.035)]:
        box(w/2,-depth*.5,up,w,depth,thick,col)
    for x in (.112,w-.112):
        box(x,-.157,h*.5-.136,.208,.476,h+.32,c)
        box(x,-.246,.136,.256,.424,.812,INK)
        box(x,-.242,h-.121,.264,.394,.162,c)
    return h
def panel_door(x,y,b,w,h,c,step=False):
    box(x,y+.063,b+h/2,w,.106,h,c)
    if step:box(x,y-.056,b-.059,w+.1,.757,.104,t.SILL)
    for side in [-.239,.239]:
        for k in range(3):
            z=b+.407+k*.661
            trim(x+side*w,y-.01,z,w*.413,.558,c,.034)

    for side in [-.5,.5]:box(x+side*w,y-.027,b+h*.5,.069,.113,h+.073,c)
    box(x,y-.014,b+1.012,.327,.065,.087,t.BRASS)
    box(x,y-.05,b+1.016,.268,.017,.051,t.SOOT)
    beam((x+.364*w,y-.021,b+1.212),(x+.364*w,y-.094,b+1.212),.046,t.BRASS,9)
def wire(p,drop,offset=.0,thick=.012):
    for a,b in zip(p,p[1:]):
        def point(q):return (a[0]*(1-q)+b[0]*q,a[1]*(1-q)+b[1]*q+offset,a[2]*(1-q)+b[2]*q-4*q*(1-q)*drop)
        for j in range(12):beam(point(j/12.),point((j+1)/12.),thick,CABLE,6)
        box(a[0],a[1]+.035,a[2],.046,.133,.063,t.IRON)

def utility(w,b,num,r):
    xx=w-.176
    if num in (26,28,30,34,36,38):
        wire([(.241,-.213,b+.153),(w*.363,-.211,b+.089),(w*.89,-.232,b+.293),(xx,-.241,b+.068)],r.uniform(.059,.288))
        if num in (28,34,36):
            wire([(.237,-.223,b+.17),(w*.507,-.21,b+.156),(xx,-.229,b+.101)],.126,-.019,.008)
        x=.164 if num==34 else xx
        box(x,-.217,b+.179,.123,.147,.306,DUST)
        for j in range(2):
            box(x+j*.061,-.26,b+.179,.038,.041,.278,t.SOOT)
        if num in (34,38):
            x=.326 if num==34 else w-.297
            beam((x,-.189,b+.132),(x,-.188,11.842),.012,CABLE,6)
            box(x,-.221,b+1.206,.254,.166,.295,t.M('956059') if num==38 else CREAM)
            box(x,-.309,b+1.126,.188,.031,.056,t.M('9B3633'))
    if num in (30,32):
        for x in [.548,w-.587]:
            beam((x,-.366,b+.04),(x,-.995,b+.173),.024,t.IRON,8)
            with frame(x,-1,b+.15,0,0,.178):
                box(0,0,0,.317,.135,.073,DUST)
                box(0,0,-.044,.253,.126,.017,t.IVORY)
def board(x,y,z,yaw,title):
    with frame(x,y,z,yaw):
        for s in [-1,1]:
            with frame(0,s*.112,.487,0,0,s*.236):
                box(0,0,0,.501,.036,.833,INK)
                for dx in [-.255,.255]:
                    box(dx,0,-.042,.043,.066,.982,t.WOOD)
                    box(dx,0,.406,.072,.076,.063,t.BRASS)
                for dz in [-.353,.389]:box(0,0,dz,.52,.041,.041,t.WOOD)
                with frame(0,0,0,0 if s==-1 else pi):
                    label(title,0,-.024,.221,.107,CREAM,font='Roman',max_width=.405)
                    for j in range(5):box(0,-.021,.046-j*.053,.31-.016*(j%3),.005,.007,CREAM)

def banner(w,b,y):
    # Folded yellow ribbon, elliptical baseline and short bevelled tails.
    x=w/2;v=b-.438;a=w*.219
    for s in (-1,1):
        t.vpoly([(x+s*.87*a,v-.21),(x+s*1.376*a,v-.145),(x+s*1.17*a,v-.021),
                 (x+s*1.358*a,v+.13),(x+s*.871*a,v+.102)],y+.038,y+.068,GOLD)
        t.vpoly([(x+s*.796*a,v-.174),(x+s*a,v-.231),(x+s*.895*a,v+.092)],y+.016,y+.038,t.COPPER)
    for j in range(40):
        q=-1+j*.05
        def P(f,u):return x+a*f,v+u-.149*f*f
        t.vpoly([P(q,-.17),P(q+.05,-.17),P(q+.05,.213),P(q,.213)],y,y+.044,GOLD)
    phrase='hobgoblin music'
    for j,letter in enumerate(phrase):
        if letter==' ':continue
        f=(j-7.)/8.33
        with frame(x+f*a,y-.012,v+.027-.149*f*f,0,.29*f/a):
            label(letter,0,0,0,.292,INK,font='Roman')
    label('www.hobgoblin.com',x,y+.033,b-.822,.152,CREAM,font='Roman')
    label('36',w*.091,y+.037,b-.473,.213,GOLD,font='Roman')
    for j,txt in enumerate(('Est.','1976')):
        label(txt,w*.897,y+.037,b-.349-j*.173,.193,GOLD,font='Roman')
def music(w,b,r,slope):
    h=casing(w,b,BOLD,BLUE,1.005)
    banner(w,b,-.488)
    right=w*.757
    # Five narrow painted bays (two half-glazed door leaves, three displays),
    # and the independent first-floor entrance under a radial fanlight.
    edges=[.19,w*.147,w*.261,w*.426,w*.592,right]
    z0=.5*w*slope
    for j,(a,q) in enumerate(zip(edges,edges[1:])):
        x=(a+q)*.5;ww=q-a;dh=(w*.5-x)*slope+.025
        bot=.68 if j>1 else z0+.365
        top=2.422
        ch.pane(a,q,h,BOLD,y=-.209,knee=bot)
        box(x,-.184,h-.041,ww,.174,.069,BLUE)
        if j<2:
            box(x,-.179,.197,ww-.06,.35,.77,BOLD)
            trim(x,-.344,bot-.182,ww-.085,.319,BLUE)
            label('36',x,-.397,bot-.186,.199,GOLD,font='Roman')
            cyl(x+.329*ww,-.362,1.284,.022,.242,t.BRASS)
        else:
            box(x,-.168,.088,ww,.322,1.027,BLUE)
            box(x,-.204,.632,ww,.378,.066,DUST)
        for k in range(1,3 if j>=2 else 2):
            xx=a+ww*k/(3 if j>=2 else 2)
            box(xx,-.27,(bot+top)/2,.033,.076,top-bot,BOLD)
        for k in range(1,4):
            box(x,-.27,bot+(top-bot)*k/4,ww,.069,.032,BOLD)
        box(a,-.243,(h+bot)*.5,.074,.167,h-bot+.039,BOLD)
        # Paired ogee tracery painted deep blue.
        for k in [-1,1]:
            cx=x+k*ww*.221
            for s in [-1,1]:
                def pt(f):return (cx+s*ww*.213*(1-.86*f*f-.14*f),-.286,top+.411*(.24*f+.76*math.sin(f*math.pi/2)))
                for l in range(7):beam(pt(l/7),pt((l+1)/7),.024,BOLD,6)
        box(x,-.269,top+.221,.042,.082,.442,BOLD)
        if j==0:
            for l in range(3):
                z=bot+.248+l*.377
                t.panel(x,-.315,z,.276,.304,CREAM)
                t.panel(x,-.318,z+.042,.231,.153,r.choice(t.STOCK))
                t.panel(x,-.319,z-.093,.198,.012,INK)
    # Separate blue service door, glazing above, a narrow painted notice board.
    wd=w-.177-right;x=right+wd/2
    floor=-.347*w*slope+.058
    box(x,-.133,1.033,wd,.309,3.34,BLUE)
    panel_door(x+.14,-.297,floor,wd*.68,2.349,BOLD,True)
    kx=right+wd*.145
    box(kx,-.344,1.953,.387,.079,.818,CREAM)
    for v in range(6):t.panel(kx,-.387,2.064-v*.051,.297,.011,DUST)
    t.arch(x,-.31,2.24,.479,wd*.476,.091,BOLD,19,.193,False)
    t.vpoly([(x+wd*.475*cos(j*pi/22),2.24+.481*sin(j*pi/22)) for j in range(23)],-.297,-.246,t.GLAZES[0])
    for k in range(1,8):beam((x,-.312,2.24),(x+wd*.462*cos(k*pi/8),-.316,2.24+.463*sin(k*pi/8)),.017,BOLD)
    # Hanging sign at the uphill end.
    x=.342
    for k in [0,1]:
        beam((x,-.18,b-.264+.583*k),(x,-1.13,b-.264+.583*k),.018,t.IRON)
    box(x,-.81,b-.011,.13,.691,.717,BLUE)
    for s in [-1,1]:
        with frame(x,-.81,b-.011,s*pi*.5):
            for k,n in enumerate(('MUSIC','SHOP')):label(n,0,-.077,.13-k*.26,.231,GOLD,font='Narrow')
    # In-use cardboard instrument cases, with cut handles and printed tape.
    for j in range(3):
        xx=right-.711+j*.262;z=(w*.5-xx)*slope+.034
        ht=[.817,1.016,.93][j]
        with frame(xx,-.641,z,(-.064,.104,.166)[j]):
            box(0,0,ht/2,.248,.341,ht,t.M(('B69269','BF9F7C','A78A6A')[j],'matte'))
            box(0,-.173,ht/2,.055,.009,ht,t.M('C8AC85'))
            box(0,-.179,ht-.107,.129,.013,.039,INK)
            t.panel(0,-.18,.389,.15,.149,CREAM)
            for l in range(6):box(-.048+l*.017,-.181,.408,.008,.006,.057,INK)

def storage(w,b,r,slope):
    # Nested, translucent-looking plastic boxes, bundles and hard lids.
    for j in range(6):
        x=w*.61+j*.415
        y=-.896+r.uniform(-.097,.073)
        z0=(w/2-x)*slope+.07
        with frame(x,y,z0,r.uniform(-.056,.047)):
            for k in range([3,5,4,6,5,3][j]):
                z=k*.21
                m=t.M(('B7C3C7','CAD2D1','B1BFC4','DADFD9')[(k+j)%4],'paint')
                box(0,0,z+.098,.383,.538,.189,m)
                box(0,0,z+.204,.417,.579,.028,SILVER if k%2 else t.WHITE)
                box(0,-.272,z+.146,.118,.021,.048,DUST if k==1 else t.IVORY)
                t.panel(-.068,-.272,z+.066,.101,.077,CREAM)
                for sign in (-1,1):box(sign*.162,-.27,z+.083,.014,.011,.155,t.IVORY)
    x=w*.423;y=-.95
    with frame(x,y,(w/2-x)*slope+.05):
        cyl(0,0,.872,.03,1.762,t.IRON)
        cyl(0,0,.073,.217,.077,INK,10)
        for s in range(4):
            with frame(0,0,0,s*pi/2):
                box(0,-.188,.963,.284,.035,1.481,SILVER)
                for j in range(10):
                    z=.353+j*.143
                    for dx in [-.068,.068]:
                        sphere(dx,-.226,z,.057,.027,.038,r.choice(t.STOCK+[t.DEEP,INK]),7,4)
                    box(0,-.23,z,.068,.022,.009,INK)
        label('SUNGLASSES',0,-.214,1.69,.061,CREAM,font='Narrow')
    for j,m in enumerate([t.M('C4384A'),t.M('366091'),t.M('DEBC49'),t.M('649765')]):
        x=w*.118+.083*cos(j*pi/2);z=b-.337+.125*sin(j*pi/2)
        sphere(x,-.496,z,.089,.014,.125,m,10,6)
        beam((x,-.481,z-.117),(w*.126,-.496,b-.689),.006,t.WHITE,5)
    label('Balloons   •   Phone Accessories   •   Household   •   DIY   •   Electrical   •   Stationery   •   Craft',w*.516,-.489,b-.739,.102,CREAM,font='Sans',max_width=w*.782)
def kebab(w,b,r,slope):
    steel=t.M('515E62');red=t.M('C62B18');navy=t.M('243763')
    h=casing(w,b,steel,steel,1.158)
    x=w*.676;ww=w*.612
    box(x,-.46,b-.565,ww,.086,1.058,CREAM)
    label('DIAM   ND',w*.592,-.523,b-.326,.553,red,font='Sans')
    label('KEBAB',w*.834,-.523,b-.795,.541,red,font='Sans',max_width=w*.237)
    for j,word in enumerate(('PIZZAS  •  KEBABS','BURGERS  •  CHICKEN')):
        label(word,w*.508,-.526,b-.733-j*.199,.193,navy,font='Sans',max_width=w*.258)
    xx=w*.633;zz=b-.32
    outline=[(xx-.223,zz+.064),(xx-.148,zz+.157),(xx+.139,zz+.157),(xx+.223,zz+.064),(xx,zz-.213)]
    t.vpoly(outline,-.536,-.5,t.M('90BBBD','metal'))
    for j,q in enumerate(outline):
        u=outline[j-1];beam((q[0],-.544,q[1]),(u[0],-.544,u[1]),.013,DUST,6)
        beam((q[0],-.548,q[1]),(xx,-.548,zz+.027),.007,CREAM,5)
    x0=.352*w
    box(x0/2,-.048,h*.5-.06,x0,.357,h+.255,steel)
    for j,m in enumerate([t.M('466747'),t.M('3C6079')]):
        xx=x0*(.267+.465*j)
        z0=(w*.5-xx)*slope+.035
        panel_door(xx,-.262,z0,x0*.379,2.188,m,True)
        trim(xx,-.222,2.561,x0*.399,.311,t.SILL)
    ch.pane(x0+.062,w-.183,h,steel,False,-.137,2,.588)
    for k in range(6):
        x=x0+.433+.691*k
        box(x,-.203,.854,.654,.034,.479,t.M('75402B'))
        for j in range(8):
            with frame(x,-.226,.855,0,2*pi*j/8):
                sphere(.137,0,0,.084,.024,.045,r.choice(t.STOCK),7,4)
    for k in range(4):
        x=w*.434+k*.935
        box(x,.087,2.3,.853,.035,.381,t.M('534232'))
        for j in range(6):t.panel(x,.065,2.432-j*.054,r.uniform(.38,.736),.012,CREAM)
def letting(w,b,r,slope):
    h=casing(w,b,BOLD,t.M('204291'),.904)
    l=w*.224;a=w*.349;d=w*.605
    box(l/2,-.197,h/2-.036,l-.07,.272,h+.419,DUST)
    ch.pane(.211,l-.115,h,SILVER,True,-.361)
    t.panel(l/2,-.376,1.522,l*.565,.874,t.GLAZES[2])
    box(l/2,-.436,b-.452,l,.122,.839,DUST)
    for v in (-.695,-1.198):
        beam((l*.5,v,b-.081),(l*.5,v,b+.132),.012,t.IRON,6)
    beam((l*.5,-.098,b+.131),(l*.5,-1.391,b+.131),.019,t.IRON,7)
    box(l*.5,-.96,b-.427,.107,.776,.713,CREAM)
    for a0 in (-1,1):
        with frame(l*.5+.058*a0,-.96,b-.423,a0*pi*.5):
            label('RENGEN',0,-.006,.051,.119,BLUE,font='Light')
            label('L E T T I N G S',0,-.006,-.095,.055,BLUE,font='Sans')
    label('RENGEN LETTINGS',w*.615,-.449,b-.463,.48,CREAM,font='Light',max_width=w*.659)
    ch.pane(l+.042,a,h,BLUE,y=-.182,knee=.489)
    ch.pane(a,d,h,BLUE,True,.121)
    ch.pane(d,w-.195,h,BOLD,y=-.176,knee=.667)
    for x in [a,d,w-.224]:
        box(x,-.237,h*.5,.135,.239,h,BOLD)
    for k,word in enumerate(('MARKETING SUITE','STUDIOS','APARTMENTS')):
        ww=(w-.22-a)/3;x=a+ww*(k+.5)
        box(x,-.297,h-.361,ww-.061,.102,.618,BOLD)
        label(word,x,-.359,h-.369,.129,CREAM,font='Light',max_width=ww*.918)
    x=(d+w-.215)*.5
    box(x,-.265,.762,w-.219-d,.105,.253,BOLD)
    label('QUALITY HOMES TO RENT',x,-.325,.759,.111,CREAM,font='Light')
    box(a-.431,-.321,1.065,.51,.134,.887,t.M('B34F4C'))
    t.panel(a-.431,-.393,1.411,.371,.171,CREAM)
    t.panel(a-.431,-.393,1.127,.281,.192,INK)
    board(a-.037,-.913,.107,.31,'TO LET')

def nomad(w,b,r,slope):
    gray=t.M('919897')
    h=casing(w,b,gray,t.M('848A8D'),.899)
    box(w*.51,-.466,b-.446,w*.513,.085,.689,t.WHITE)
    label('nomad',w*.509,-.531,b-.439,.511,INK,font='Light')
    box(w*.238,-.064,h/2,w*.385,.247,h+.326,gray)
    panel_door(w*.152,-.152,.231,.935,2.377,gray,True)
    box(w*.332,-.23,h*.529,.967,.082,h*.84,t.M('204569'))
    label('NOMAD',w*.331,-.279,h*.788,.157,CREAM,font='Light')
    for j in range(11):t.panel(w*.331,-.282,h*.677-.131*j,.717-j%3*.062,.016,t.IVORY)
    ch.pane(.442*w,w*.641,h,gray,True,.274)
    ch.pane(w*.646,w-.17,h,gray,False,-.166,1,.614)
    box(w*.805,-.21,.045,w*.344,.359,1.016,gray)
    box(w*.801,-.23,.579,w*.367,.366,.08,t.SILL)
def special(w,b,num,r,slope):
    place={36:music,34:letting,28:kebab,38:nomad}.get(num)
    utility(w,b,num,r)
    if place:place(w,b,r,slope)
    return bool(place)

def supplement(w,b,num,r,slope):
    if num==30:storage(w,b,r,slope)
    elif num==32:
        import footing
        for q,(a,d,m) in enumerate(((.415,1.423,t.M('AA2529')),(1.453,2.457,t.M('242321')))):
            u=(a+d)*.5
            base=max(footing.here(v,-.461) for v in (a,d))+.027
            box(u,-.114,(base+b-.872)*.5,d-a,.229,b-.872-base,t.INK)
            box(u,-.203,base-.166,d-a,.628,.332,t.KERB)
            box(u,-.345,base-.027,d-a,.407,.054,t.SILL)
            panel_door(u,-.364,base,d-a-.149,2.104,m)
            for v in (a+.035,d-.035):box(v,-.24,(base+b-.881)*.5,.073,.354,b-.881-base,m)
            ht=b-.905-base-2.112
            if ht>.02:
                box(u,-.185,base+2.112+ht*.5,d-a-.078,.183,ht,t.GLAZES[3])
                box(u,-.327,base+2.168,d-a,.101,.117,INK)
        for j in range(13):
            xx=2.584+j*.279
            cyl(xx,-.36,2.352,.019,.074,t.BRASS,6)
            sphere(xx,-.36,2.303,.035,.035,.045,CREAM,7,4)
    elif num==26:
        box(w*.355,-.46,b-.719,w*.574,.081,.181,INK)
        label('Thai Tea   •   Chai   •   Bubble Tea',w*.358,-.506,b-.722,.129,t.WHITE,font='Light')
        box(w*.452,-.209,1.879,w*.61,.042,1.461,t.M('BFA37B','fabric'))
        for k in range(5):box(w*(.145+.153*k),-.254,1.724,.036,.128,1.839,t.M('B35233'))
