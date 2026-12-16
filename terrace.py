"""Park Street and College Green. Building-by-building standing elevations in metres.
Survey massing and individually selected OSM facade edges; the shopfit, interior displays,
secondary elevations and roof furniture are interpretive. See terrace_refs.txt.
"""
from kit import *
from terrace_plan import TERRACE
from math import *
from functools import lru_cache
from random import Random

@lru_cache(None)
def M(c,k='paint'):
    return mat('PS / '+k+' / '+c,c,k)

def init():
    global INK,LEAD,IRON,COPPER,BRASS,WHITE,IVORY,FIRE,BRICK,SILL,TRIM,KERB,SOOT,SLATE,WOOD,DEEP,GLAZES,ASHLAR,PLASTER,SHOP,STOCK,VENETIAN
    INK=M('1B2023'); LEAD=M('656969','metal'); IRON=M('292928','iron')
    COPPER=M('74634D','rust'); BRASS=M('AF8A52','metal')
    WHITE=M('E1DBCE'); IVORY=M('C5C1B1'); FIRE=M('FFD096','glow')
    BRICK=M('915D44','brick'); SILL=M('ABA08C','trim'); TRIM=M('D1C6AF','trim')
    KERB=M('807C73','concrete'); SOOT=M('665E54','trim'); SLATE=M('504F51','slate')
    WOOD=M('84522F'); DEEP=M('0F1518','glass')
    GLAZES=[M(v,'window') for v in ['303839','3C454B','263032','313C42','3A3834','48453D']]
    ASHLAR=[M(v,'stone') for v in ['A69175','B8A686','A79D83','D2B887','DACDAE','9E8874','C3AD84','CAB990','9B8F7D']]
    PLASTER=[M(v,'render') for v in ['D1CCC2','DFDAD0','E9E3D4','D1CCBB','D8CDB7']]
    SHOP=[M(v) for v in ['202A2D','173A38','374443','2E383C','404445','213043','383634','7B3737','2B2D31','18344D','383C3F','CDC5B5','DEDACE']]
    STOCK=[M(v) for v in ['AB7141','8D4431','B2A988','677956','36464C','D4C09B','825C49','969B8A','683535','C88155','6B7059','B89D77']]
    VENETIAN=M('928779','metal')

init()
import shaders

def panel(x,y,z,w,h,m):
    a,b=x-w/2,x+w/2;c,d=z-h/2,z+h/2
    face([(a,y,c),(b,y,c),(b,y,d),(a,y,d)],m)

def vpoly(poly,y0,y1,m):
    v=[(x,y,z) for y in [y0,y1] for (x,z) in poly]
    n=len(poly)
    area=sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(poly,poly[1:]+poly[:1]))
    fs=[tuple(range(n)),tuple(range(n*2-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    if area<0:fs=[f[::-1] for f in fs]
    mesh(v,fs,m)

def arch(x,y,z,rise,r,wide,m,n=13,project=.089,keys=True):
    # Segmental archivolt with individual voussoirs and protruding key.
    for j in range(n):
        a=j*pi/n+.004;b=(j+1)*pi/n-.004
        key=keys and j==n//2
        def p(t,w):return x+(r+w)*cos(t), z+(rise+w)*sin(t)
        w=wide*(1.32 if key else 1)
        vpoly([p(a,0),p(a,w),p(b,w),p(b,0)],y-(.045 if key else 0),y+project,m)

def cornice(x,w,z,c,heavy=False):
    for dz,offset,h,m in [(-.28,.225,.115,c),(-.197,.284,.055,SOOT),(-.12,.31,.108,c),(-.035,.39,.07,c),(.018,.395,.03,LEAD)]:
        box(x,-offset/2,z+dz,w,offset,h,m)
    if heavy:
        n=max(1,round(w/.295))
        for k in range(n):
            box(x-w/2+(k+.5)*w/n,-.257,z-.304,.152,.088,.13,c)

def sash(x,b,w,h,r,c=WHITE,style=0,glass=None,front=True,rows=3,lower_lights=2):
    if front and hasattr(shaders, "runoff"):shaders.runoff(panel, x,b,w,style)
    # b = rough sill height, glazing is behind the dressing plane by 11 cm.
    t=b+h; mid=b+h*(.60 if lower_lights==3 else .49); z=(b+t)/2
    g=glass or r.choice(GLAZES)
    if front and style==0:
        import park_sash
        if park_sash.fit(x,b,w,h,c,g,rows,lower_lights):
            # Advance the plot seed exactly as before. Preserve all unrelated
            # roof furniture, shop displays and secondary entrances.
            if r.random()<.17:
                r.uniform(.1,.47)
                r.choice((IVORY,SILL,SOOT,VENETIAN))
            return
    panel(x,-.019,z,w+.018,h+.017,INK)
    panel(x,-.029,z,w-.085,h-.065,g)
    if front:
        for s in [-1,1]:
            box(x+s*(w/2-.048),-.078,z,.084,.10,h,c)
        for k in (b+.036, t-.034):
            box(x,-.071,k,w-.141,.094,.07,c)
        box(x,-.093,mid,w-.13,.082,.082,c)
        for j in range(1,rows):
            xx=x+w*(-.5+j/rows)
            panel(xx,-.054,z,.027,h-.137,c)
        if h>1.25 and rows>1:
            for hz in ((.20,.40,.80) if lower_lights==3 else (.24,.74)): panel(x,-.055,b+h*hz,w-.15,.029,c)
        # A lowered blind, behind the glazing bars.
        if r.random()<.17:
            bh=r.uniform(.1,.47)*h
            panel(x,-.035,t-.06-bh/2,w-.17,bh,r.choice((IVORY,SILL,SOOT,VENETIAN)))
            panel(x,-.039,t-.06-bh,w-.17,.027,INK)
        if style:
            for s in [-1,1]:box(x+s*(w/2+.068),-.153,z,.13,.09,h+.06,TRIM)
            box(x,-.148,t+.082,w+.283,.10,.18,TRIM)
            box(x,-.177,t+.177,w+.39,.16,.066,TRIM)
            if style==2:
                vpoly([(x-w*.65,t+.214),(x+w*.65,t+.214),(x,t+.49)],-.249,-.093,TRIM)
                vpoly([(x-w*.46,t+.244),(x+w*.46,t+.244),(x,t+.419)],-.252,-.247,SILL)
            elif style==3:
                # Mauretania's lively scrolled segmental hoods and leaf consoles.
                arch(x,-.31,t+.14,.235,w*.595,.086,TRIM,11,.17)
                for s in (-1,1):
                    box(x+s*w*.5,-.238,t+.036,.116,.152,.198,SILL)
                    for dx in (.39,.28,.17):
                        sphere(x+s*w*dx,-.244,t+.192+(.39-dx)*.31,.094,.075,.072,TRIM,6,4)
            elif style==4:
                vpoly([(x-.09,t+.036),(x+.09,t+.036),(x+.149,t+.263),(x-.149,t+.263)],-.258,-.128,WHITE)
        box(x,-.164,b-.038,w+.245,.214,.092,TRIM if style else SILL)
        panel(x,-.171,b-.101,w+.099,.045,SOOT)
    else:
        for xx in (-.47,.47):panel(x+xx*w,-.038,z,.074,h,c)
        for zz in (b+.041,t-.041,mid):panel(x,-.039,zz,w,.069,c)
        panel(x,-.040,z,.034,h,c)
        box(x,-.045,b-.05,w+.146,.143,.091,SILL)

def pipe(x,height,r,off=-.246):
    c=IRON if r.random()<.82 else LEAD
    cyl(x,off,height*.46,.054,height*.92,c,8)
    cyl(x,off,height*.92,.082,.16,c,8,.126)
    beam((x,off,height*.92),(x,off-.16,height-.24),.049,c)
    for j in range(1,max(2,round(height*.92/2))):
        z=j*2.
        cyl(x,off,z,.069,.077,c,8)
        box(x,off+.067,z,.14,.134,.049,COPPER)
    cyl(x,off,.42,.069,.84,IRON,8)

def rail(x,y,b,w,h=.89,c=IRON):
    n=max(2,round(w/.143))
    for j in range(n+1):
        xx=x+w*(j/n-.5)
        box(xx,y,b+h/2,.029,.029,h,c)
        if j%5==0:cyl(xx,y,b+h,.029,.152,c,6,.006)
    for z in [.11,h-.07,h]:box(x,y,b+z,w+.06,.054,.039,c)

def upper(w,b,t,nfloors,nbays,r,m,kind=0,c=WHITE,heavy=False,mod=False):
    # Solid wall sections with physically modelled openings, mouldings and rusticated lintels.
    oh=t-.69-b
    step=w/nbays
    fw=min(1.41,step*(.57 if not mod else .68))
    if kind==3:fw=min(1.4,step*.54)
    for j in range(nfloors):
        f=b+oh*j/nfloors
        span=oh/nfloors
        h=span*([.682,.581,.498][min(j,2)] if not mod else .59)
        z=f+span*(.139+j*.032)
        if kind in (2,3):h=min(h,span-.97)
        h=max(1.05,h)
        for k in range(nbays+1):
            wid=step-fw
            xx=k*step
            if k in (0,nbays):
                wid/=2
                xx+=wid/2*(1 if k==0 else -1)
            box(xx,-.072,f+span/2,wid,.156,span,m)
        typ=kind if j==0 or kind in (3,4) else min(kind,1)
        for k in range(nbays):
            x=(k+.5)*step
            for lo,hi in [(f,z),(z+h,f+span)]:
                if hi>lo+.001:box(x,-.072,(lo+hi)/2,fw,.156,hi-lo,m)
            sash(x,z,fw,h,r,c,typ,rows=2 if mod or (j==2 and h<1.45) else 3)
        if (kind or heavy) and j:
            box(w/2,-.177,f-.032,w,.126,.123,TRIM if kind!=3 else SILL)
    box(w/2,-.069,t-.345,w,.154,.69,m)
    cornice(w/2,w,t,TRIM if kind else SILL,heavy)
    if w>3.6:
        pipe(.165 if r.random()<.56 else w-.165,t,r)
    if kind==2 and w>=5:
        for x in [.064,w-.064]:
            box(x,-.157,(t+b)/2,.13,.115,t-b,TRIM)
            box(x,-.177,t-.482,.295,.154,.133,TRIM)
    if heavy:
        box(w/2,-.156,t-.694,w,.096,.086,SILL)



def awning(x,w,h,m,letter='',tint=None,striped=False):
    run=1.34
    drop=.53
    low=h-drop
    length=hypot(run,drop)
    for sign in (-1,1):
        xx=x+sign*(w/2-.078)
        beam((xx,-.39,h-.76),(xx,-.34-run,low+.015),.022,IRON)
        beam((xx,-.39,h+.025),(xx,-.34-run,low+.015),.022,LEAD)
    with frame(x,-.34-run/2,h-drop/2,roll=atan2(drop,run)):
        box(0,0,0,w,length,.047,m)
        if striped:
            n=max(1,round(w/.46))
            for i in range(n):
                panelx=-w/2+(i+.5)*w/n
                box(panelx,0,.025,w/(2*n),length,.006,M('C9BDA6','fabric'))
    box(x,-.35-run,low-.101,w,.05,.235,m)
    box(x,-.381-run,low-.196,w,.019,.022,tint or IVORY)
    if letter:label(letter,x,-.39-run,low-.08,.143,tint or WHITE,max_width=w*.91,font='Sans')

# Surveyed signs + visual palette. A missing shop designation keeps the bay unsigned.
PALETTE={
'PIZZAROVA':('D3B994','AD211F','Sans'), 'MAURETANIA':('28282B','D5B991','Carved'),
'Carhartt':('393634','CF9C54','Sans'), 'McQueens':('ECE7DD','282832','Carved'),
'Woodes':('484437','DBCAAA','Carved'), 'SOBEYS':('34332C','DFDDD8','Roman'),
'COSTA':('753337','FBF9F3','Sans'), 'Swoon':('17191B','CEAA60','Carved'),
'G A I L ’ s':('E2DED9','B13934','Light'), 'Insomnia Cookies':('30314B','E8BBB4','Sans'),
'Rengen Lettings':('254D79','E7E6DE','Sans'),'TESCO express':('DADCDD','AD2234','Sans'),
'Homewares Store':('434C55','F5ECD6','Roman'), 'London Camera Exchange':('193249','FBF3DB','Narrow'),
'The Juke Box':('232223','E5C4A2','Roman'), 'Wok to Walk':('B54D27','F5E2CC','Sans'),
'Diana Porter':('352F2A','DAD1BE','Light'),'Cass Art':('E3E1DD','20201B','Narrow'),
'Futon Company':('363030','D4B998','Sans'), 'MRS POTTS':('4B413A','DABDA0','Roman'),
'Stationery World':('D3D5D1','952D1B','Sans'),'THE LAST BOOKSHOP':('6E2720','D1B07A','Carved'),
'Finisterre':('313945','E6E7E8','Light'),'AS COLOUR':('262427','ECEBE7','Light'),
'Karwan':('302625','CDAC78','Roman'),'Taste of Napoli':('3B5346','ECE9E1','Italic'),
'YAKINORI':('6D2921','E4DCC0','Narrow'),'audio T':('272626','F3F0EA','Light'),
'JIMMY FAIRLY':('254184','E8E5D9','Sans'),'Bird & Blend':('2F7984','F7F3DE','Roman'),
'British Heart Foundation':('B52930','FBEEEA','Narrow'),'The Bagel Place':('96442A','F8E8CD','Sans'),
'Patagonia':('1E2529','DED4C8','Roman'),'Ace & Tate':('E1DBCE','333433','Sans'),
'Blank Street':('B5C9B5','173832','Sans'),'Jigsaw':('232F29','E7DDC8','Carved'),
"Boston Tea Party":('D6D4CB','2B2421','Narrow'),"Nando's":('262528','F7F3E3','Sans'),
'Gin & Juice':('184135','D5BC82','Italic'), 'cooshti':('212121','ECE8DC','Sans'),
'BRISTOL & BATH DISTILLERY':('2B3635','D4B784','Roman'),
}
# Retained stock is three dimensional, down to the sill, even in a very shallow reveal.
def display(x,w,h,r,trade,name):
    h=min(2.83,h)
    w=min(w,3.4)
    if w<.74:return
    lamp=FIRE if r.random()<.71 else IVORY
    if trade in ('cafe','restaurant','ice_cream','fast_food','bakery','bar','nightclub','pastry'):
        box(x,-.147,.95,w-.04,.205,.075,WOOD)
        panel(x,-.164,.51,w-.118,.78,r.choice((WOOD,INK,SOOT)))
        for j in range(min(5,round(w/.385))):
            xx=x+r.uniform(-.37,.37)*w
            cyl(xx,-.131,1.092,.063,.18,IVORY,7,.086)
            cyl(xx,-.131,1.203,.086,.053,r.choice((COPPER,BRICK,IRON)),7,.071)
        for dx in [-.263,.263]:
            xx=x+dx*w
            z=h-r.uniform(.38,.73)
            beam((xx,-.151,z),(xx,-.151,h),.012,INK,5)
            cyl(xx,-.151,z,.153,.181,BRASS,10,.053)
            cyl(xx,-.151,z-.104,.117,.038,lamp,8)
        # blackboards with chalk menu rulings
        if w>1.67:
            xx=x-.213*w
            panel(xx,-.078,1.65,.73,.82,INK)
            for j in range(8):
                panel(xx+r.random()*.045,-.081,1.91-j*.069,r.uniform(.29,.594),.011,IVORY)
    elif name=='London Camera Exchange':
        for row in range(3):
            zl=.79+row*.453
            box(x,-.168,zl,w-.069,.242,.044,LEAD)
            count=max(1,int(w/.409))
            for j in range(count):
                xx=x+w*((j+.5)/count-.5)
                box(xx,-.131,zl+.139,.267,.134,.164,IRON)
                box(xx-.035,-.137,zl+.246,.113,.098,.071,INK)
                beam((xx,-.202,zl+.132),(xx,-.246,zl+.132),.081,LEAD,12)
                beam((xx,-.236,zl+.132),(xx,-.29,zl+.132),.073,INK,12)
                beam((xx,-.298,zl+.132),(xx,-.304,zl+.132),.058,GLAZES[1],12)
                panel(xx,-.299,zl+.011,.154,.051,IVORY)
            if row==2:box(x,-.118,zl+.393,w*.923,.083,.026,FIRE)
    elif trade in ('clothes','shoes','sports','optician') or name in ('Guild','Patagonia','NOMAD'):
        box(x,-.151,.58,w-.08,.218,.12,SILL)
        for j in range(max(1,round(w/.84))):
            xx=x+w*((j+.5)/max(1,round(w/.84))-.5)
            c=r.choice(STOCK)
            legs=r.choice((INK,VENETIAN))
            for side in [-1,1]:
                beam((xx+side*.072,-.122,1.335),(xx+side*.092,-.122,.683),.078,legs,8,.053)
                sphere(xx+side*.092,-.173,.69,.069,.109,.052,IRON,7,4)
            vpoly([(xx-.19,1.236),(xx+.191,1.242),(xx+.171,1.569),(xx+.221,1.823),(xx+.089,1.922),(xx-.073,1.922),(xx-.22,1.835),(xx-.171,1.573)],-.216,-.048,c)
            for side in [-1,1]:
                beam((xx+side*.196,-.162,1.814),(xx+side*.258,-.154,1.452),.075,c,7,.052)
                beam((xx+side*.258,-.154,1.452),(xx+side*.236,-.194,1.309),.049,IVORY,7,.036)
            for zz in (1.551,1.65,1.749,1.848):panel(xx,-.222,zz,.017,.017,BRASS)
            cyl(xx,-.145,1.918,.059,.127,IVORY,8)
            sphere(xx,-.145,2.067,.097,.092,.132,IVORY,10,6)
    elif trade in ('books','stationery','convenience','supermarket','art','gift') or name in ('THE LAST BOOKSHOP','Ganesha Handicrafts','Cass Art','Bristol Fine Art'):
        n=max(2,round(w/.171))
        for j in range(3):
            zz=.62+j*.46
            box(x,-.151,zz,w,.211,.052,WOOD)
            for s in range(n):
                xx=x+w*((s+.5)/n-.5)
                hh=r.uniform(.236,.415)
                panel(xx,-.135-r.random()*.034,zz+hh/2,w/n*.955,hh,r.choice(STOCK))
                panel(xx,-.192,zz+hh*.71,w/n*.62,.019,WHITE)
    elif r.random()<.74:
        box(x,-.137,.677,w,.205,.16,r.choice((SOOT,IVORY,WOOD)))
        for j in range(max(1,round(w/.59))):
            xx=x+w*((j+.5)/max(1,round(w/.59))-.5)
            h2=r.uniform(.3,.76)
            box(xx,-.17,.75+h2/2,.287,.13,h2,r.choice(STOCK))
            panel(xx,-.25,.8+h2/2,.168,.068,IVORY)
        if w>1.25:
            panel(x,-.085,1.851,w*.48,.77,r.choice(STOCK))
            panel(x,-.093,1.915,w*.38,.066,IVORY)
            panel(x,-.093,1.813,w*.25,.024,IVORY)
    else:
        for i in range(10):
            panel(x,-.123,h-i*.087,w-.11,.062,VENETIAN)

def shop(w,b,r,name,trade,num,i,side=False):
    if name in PALETTE:
        c,fg,font=PALETTE[name];c=M(c);fg=M(fg)
    else:
        c=r.choice(SHOP);fg=r.choice([WHITE,IVORY,BRASS]) if c not in SHOP[-2:] else INK
        font=r.choice(['Roman','Carved','Narrow','Sans','Light','Sans'])
    ph=min(.885,b*.232);top=b-ph
    framecol=c if c not in SHOP[-2:] else INK
    if i==292008217:framecol=INK
    # Stall riser and recessed shopfront
    box(w/2,-.158,-.28,w,.336,1.25,framecol)
    box(w/2,-.169,.34,w,.363,.08,LEAD)
    panel(w/2,-.032,top/2,w,top+.03,r.choice(GLAZES+[DEEP]*4))
    box(w/2,-.19,b-ph*.5,w,.387,ph,c)
    for dz,d,h,m in [(b-.025,.491,.081,LEAD),(b-.113,.436,.061,c),(top+.072,.433,.072,c),(top+.032,.477,.021,fg)]:
        box(w/2,-d/2,dz,w,d,h,m)
    if name:
        size=min(.628,ph*.717) if len(name)<15 else .518
        if i==292008217 and not side:
            label('PIZZAROVA',w*.264,-.418,b-ph*.51,size,fg,max_width=w*.44,font=font)
            for j,t in enumerate(('PIZZA','BEER')):
                label(t,w*(.633+j*.24),-.418,b-ph*.51,size*.981,fg,max_width=w*.183,font='Narrow')
        else:label(name,w/2,-.414,b-ph*.51,size,fg,max_width=w*.891,font=font)
    if w<2.8:
        box(w/2,-.204,1.29,w*.79,.214,2.59,framecol)
        panel(w/2,-.321,1.79,w*.63,1.04,DEEP)
        box(w/2,-.323,.991,w*.493,.038,.061,BRASS)
        for k in (-1,1):box(w/2+k*w*.431,-.186,top*.443,.104,.374,top*1.151,framecol)
        return
    # One door per property; upper transoms follow a horizontal datum on the steep hill.
    n=min(7,max(2,round((w-1.08)/1.95)+1))
    d=r.choice([0,n-1,n//2])
    dw=1.172 if w>3.37 else 1.065
    widths=[dw if j==d else (w-dw)/(n-1) for j in range(n)]
    for xx in (0.,w):
        x=.106 if not xx else xx-.106
        box(x,-.21,top*.473,.216,.436,top*1.055,c)
        for z,h,dw0 in [(top-.113,.182,.304),(.41,.26,.288),(.599,.084,.301)]:
            box(x,-.284,z,dw0,.334,h,c)
        if i==292008217:
            for j in range(10):box(x,-.245,.13+j*.316,.314,.454,.292,SILL)
    xx=0
    for j,t in enumerate(widths):
        x=xx+t/2; z=top-.501
        if j==d:
            box(x,-.231,.093,t-.158,.52,.181,KERB)
            box(x,-.188,.376,t-.139,.14,.429,c)
            panel(x,-.144,(z+.582)/2,t-.143,z-.578,r.choice(GLAZES))
            panel(x,-.216,(z+.598)/2,t-.253,z-.619,M('BBD5DA','clear'))
            box(x,-.202,z-.061,t-.124,.091,.099,framecol)
            for sd in (-1,1):
                box(x+sd*(t/2-.118),-.196,(z+.19)/2,.074,.112,z-.19,c)
            box(x+t*.297,-.277,1.332,.03,.051,.511,BRASS)
            if num and not side:label(num,x,-.351,z+.207,.197,WHITE,max_width=t*.599,font='Roman')
            if r.random()<.5:
                panel(x-.196,-.23,1.529,.289,.215,IVORY)
                for dz in [1.503,1.559]:panel(x-.196,-.239,dz,.213,.016,INK)
        else:
            display(x,t-.136,z,r,trade,name)
            panel(x,-.321,(top+.35)/2,t-.048,top-.35,M('BBD5DA','clear'))
            # Occasional mirrored strips in the display glazing, not solid shuttered bays.
            if t>1.4:
                box(x,-.314,(top+z)/2,.042,.087,top-z,framecol)
            if r.random()<.43 and t>1.1:
                box(x,-.28,.804,.33,.028,.21,IVORY)
                panel(x,-.302,.828,.219,.038,INK)
            if i==292008217:
                for k in range(round(t/.232)):
                    panel(x-t*.5+(k+.5)*t/round(t/.232),-.332,.161,.142,.135,SILL)
        box(x,-.29,z,t,.135,.103,framecol)
        box(x,-.274,top-.11,t-.085,.079,.056,FIRE if r.random()<.24 else LEAD)
        if j:
            box(xx,-.197,top*.493,.118 if i!=292008217 else .219,.373,top*.998,framecol)
            box(xx,-.384,top*.492,.062,.036,top*.97,c)
        xx+=t
    if side:return
    # Short horizontal ledgers and two projecting gooseneck sign lamps.
    rb=Random(i*99+31)
    if w>4 and rb.random()<.47 and i not in (160205288,292008217):
        for lx in (.22,.78):
            xx=w*lx
            beam((xx,-.2,b+.221),(xx,-.623,b+.314),.016,IRON,6)
            beam((xx,-.623,b+.314),(xx,-.753,b+.213),.016,IRON,6)
            cyl(xx,-.758,b+.158,.121,.146,IRON,10,.037)
            cyl(xx,-.758,b+.084,.093,.015,FIRE if i%4==0 else IVORY,9)
    # Perpendicular shop blades on wrought brackets.
    if w>=4.2 and r.random()<.46 and i not in (292008217,160205288):
        xx=w-.48 if r.random()<.5 else .48
        zz=b+r.uniform(.083,.613)
        box(xx,-.824,zz,.049,1.31,.049,IRON)
        beam((xx,-.24,zz+.353),(xx,-1.132,zz),.019,IRON,6)
        box(xx,-.919,zz-.404,.115,.824,.639,c)
        for v in (-.596,-1.226):beam((xx,v,zz),(xx,v,zz-.148),.015,IRON,5)
        s=name.split(' ')[0] if name else num
        if s.lower()=='the' and len(name.split())>1:s=name.split()[1]
        if len(s)>7:s=s[:1].upper()
        for sign in (-1,1):
            if s:label(s,xx+sign*.068,-.919,zz-.403,.213 if len(s)>1 else .414,fg,sign*pi/2,.743,font=font)
    if i==160205288:
        for x in [w*.25,w*.75]:awning(x,w*.464,top+.14,M('AE2534','fabric'),'G A I L ’ s')
    elif i in [190054107,186310153,186312033,186312047,289453757,186312018] or r.random()<.056:
        awning(w/2,w-.456,max(3.36,top+.084),r.choice([M('C0AA87','fabric'),M('483631','fabric'),M('2C433E','fabric')]),striped=r.random()<.18)


def colonnade(w,b,r,shopname='COSTA',n=5,side=False):
    step=w/n
    pier=M('B9917D','trim') if shopname=='COSTA' else M('C0AA8A','trim')
    rad=step*.418
    rise=rad*.89
    y=b-.55-rise
    for j in range(n):
        x=(j+.5)*step
        panel(x,-.026,y*.5-.1,rad*2.12,y+.38,DEEP)
        for k in range(15):
            a=pi*k/15;t=pi*(k+1)/15
            face([(x,-.032,y),(x+rad*cos(a),-.032,y+rise*sin(a)),(x+rad*cos(t),-.032,y+rise*sin(t))],DEEP)
        arch(x,-.36,y,rise,rad,.171,pier,15,.373)
        if j>0 or shopname!='COSTA':
            display(x,step*.775,y-.18,r,'cafe','COSTA')
            panel(x,-.309,(y+.226)/2,step*.79,y-.226,M('CFD7D5','clear'))
            box(x,-.067,.307,step*.87,.162,.826,INK)
            for u in (-.33,.33):box(x+u*step,-.127,y*.5,.06,.09,y,INK)
            panel(x,-.135,y-.25,step*.82,.041,BRASS)
            panel(x,-.135,y-.169,step*.82,.037,BRASS)
        if j==n//2 or (n==4 and j==0):
            label(shopname,x,-.153,y+.254,.478,WHITE,max_width=step*.72,font='Sans')
    for j in range(n+1):
        x=j*step
        box(x,-.151,y*.5-.257,step*.156,.338,y+.52,pier)
        for z,wd,hh in [(y-.113,.219,.144),(y-.268,.187,.089),(.34,.222,.871),(.839,.23,.125)]:
            box(x,-.193,z,step*wd,.432,hh,pier)
    cornice(w*.5,w,b,TRIM,True)

# Park Street 7–11 is authored as one group by mauretania.py.

def freemasons(p,z,h,r,m):
    # #17–31, built 1821. Curved portico at Great George Street.
    x,y=p[0];w=dist(p[0],p[1])
    a=atan2(p[1][1]-y,p[1][0]-x)
    with frame(x,y,z,a):
        cx,cy=-4.782,2.046
        def wing(w,n,side=False):
            step=w/n
            box(w/2,-.128,.533,w,.28,3.221,SILL)
            for base,d,hh,mt in [(2.18,.37,.115,TRIM),(2.336,.35,.145,TRIM),(6.012,.31,.114,SILL),(7.093,.32,.218,TRIM),(7.315,.28,.09,SILL),(7.477,.244,.36,TRIM),(7.826,.335,.127,SILL)]:
                box(w/2,-d/2,base,w,d,hh,mt)
            for j in range(n):
                xx=(j+.5)*step
                sash(xx,2.587,1.495,2.881,r,IVORY,1)
                sash(xx,8.926,1.412,2.177,r,IVORY,0)
                if j in (1,n-2):box(xx,-.092,6.638,1.32,.21,.63,SILL)
            cornice(w/2,w,h,TRIM,True)
            if side:
                box(w/2,-.598,.5,w,1.113,.69,KERB)
                rail(w/2,-1.235,.739,w,.99)
        wing(w,8)
        with frame(-7.723,23.88,0,-pi*.5):
            wing(18.4,5,True)
        with frame(cx,cy,0):
            cyl(0,0,(h+7.54)/2,4.984,h-7.54,m,52)
            for zz,rad,height,mc in [(h-.02,5.14,.132,LEAD),(h-.15,5.104,.143,TRIM),(h-.36,5.036,.272,SILL),(7.682,5.13,.191,SILL),(7.54,5.19,.158,IRON),(7.315,5.136,.312,TRIM),(7.07,5.02,.16,SILL)]:
                cyl(0,0,zz,rad,height,mc,52)
            for j in range(4):
                ang=radians(-161+j*43)
                xx,yy=cos(ang)*4.38,sin(ang)*4.38
                cyl(xx,yy,4.05,.389,5.91,m,18,.301)
                for dz,rad,hh,mc in [(1.02,.567,.424,SILL),(1.283,.489,.124,TRIM),(1.39,.429,.103,TRIM),(6.438,.362,.117,SILL),(6.611,.423,.279,TRIM),(6.809,.529,.139,TRIM),(6.935,.563,.121,SILL)]:
                    cyl(xx,yy,dz,rad,hh,mc,14)
                for q in (-1,1):
                    beam((xx-.203,yy+q*.346,6.764),(xx+.203,yy+q*.346,6.764),.098,TRIM,10)
            for j in range(5):
                rad=5.56-j*.268
                # Curved steps only around the exposed entry sector.
                poly=[(0.,0.)]+[(rad*cos(radians(-175+t*6.5)),rad*sin(radians(-175+t*6.5))) for t in range(28)]
                prism(poly,-1,.137+j*.151,KERB)
                for index in range(1,len(poly)-1):
                    u,v=poly[index];iu,iv=poly[index+1];beam((u,v,.125+j*.151),(iu,iv,.125+j*.151),.024,SILL,5)
            with frame(0,0,0,-pi*.25):
                with frame(0,-2.761,0):
                    box(0,.294,3.892,4.91,.63,6.334,m)
                    for j in [-1,1]:
                        box(j*.656,-.121,2.32,1.293,.203,3.14,M('894124'))
                        for q in (1.63,2.628,3.542):
                            box(j*.656,-.23,q,.971,.05,.702,M('64301E'))
                            box(j*.656,-.27,q,.834,.047,.576,M('844A29'))
                        box(j*.162,-.322,2.326,.048,.068,.428,BRASS)
                        box(j*1.378,-.139,2.926,.155,.315,4.194,TRIM)
                    panel(0,-.09,4.414,2.572,.875,DEEP)
                    for j in range(10):panel(.262*(j-4.5),-.179,4.414,.037,.876,IRON)
                    box(0,-.188,4.918,3.291,.393,.237,TRIM)
                    box(0,-.149,5.166,3.512,.358,.15,SILL)
                    box(0,-.147,5.272,3.656,.391,.093,TRIM)
                    label('FREEMASONS’  HALL',0,-.394,4.91,.177,BRASS,max_width=2.763,font='Roman')
                with frame(0,-5.003,0):
                    sash(0,8.389,2.346,2.926,r,IVORY,1,rows=4)
                    arch(0,-.29,11.364,.235,1.484,.15,TRIM)
                    for xx in (-1.27,1.27):box(xx,-.159,9.862,.198,.263,3.153,TRIM)
        # Clerestory and historic rooflight set back behind parapet
        box(w*.37,13.8,h+.263,15.36,8.2,.862,LEAD)
        with frame(w*.37,13.8,h+.71):
            mesh([(-7.33,-3.73,0),(7.33,-3.73,0),(7.33,3.73,0),(-7.33,3.73,0),(-4.49,0,1.12),(4.49,0,1.12)],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],GLAZES[2])
            for j in range(13):
                xx=(j-6)*.739
                for k in [-1,1]:beam((xx,k*3.73,.019),(xx,0,1.14),.046,LEAD,5)


def roof(w,d,h,rise,r,m,i,hero=True):
    if d<2.34 or w<2.46 or rise<.41:return
    d=min(14,d)
    t=r.choice((SLATE,SLATE,SLATE,M('6B574B','slate'),M('744D3E','slate')))
    mansard=i in [190054085,511355833,190054088,296347556,190054090,190054091,190054092,190054093,190054095,190054096,190054097,186312046,186312018,186312036,186312020,186312021]
    hip=i in [186312029,186312031,186312026,436318796,277783063,160205288,291696832,292008217,277783075]
    ridge=rise
    edge=.245
    front=.219;rear=d-.134
    mid=(front+rear)/2
    if hip:
        cut=min(w*.36,d*.33)
        mesh([(0,front,h-.03),(w,front,h-.03),(w,rear,h-.03),(0,rear,h-.03),(cut,mid,h+rise),(w-cut,mid,h+rise)],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],t)
        beam((cut,mid,h+rise),(w-cut,mid,h+rise),.064,LEAD,7)
    else:
        profile=[(front,-.061)]
        if mansard:profile.append((front+.194*d,rise*.75))
        profile.append((mid,rise))
        if mansard:profile.append((rear-.194*d,rise*.75))
        profile.append((rear,-.061))
        for j,((y1,z1),(y2,z2)) in enumerate(zip(profile,profile[1:])):
            face([(0,y1,h+z1),(w,y1,h+z1),(w,y2,h+z2),(0,y2,h+z2)],t)
            if j>0:beam((0,y1,h+z1),(w,y1,h+z1),.068,LEAD,7)
            for xx in (.075,w-.075):beam((xx,y1,h+z1+.113),(xx,y2,h+z2+.113),.118,SOOT,5)
        face([(0,y,h+z) for y,z in profile],m)
        face([(w,y,h+z) for y,z in profile[::-1]],m)
        # Lead-cheeked dormers behind the coping line.
        if (mansard and rise>=1.314) or (r.random()<.235 and w>4.4 and rise>1.4):
            n=1 if w<5 else 2 if w<9 else 3
            for j in range(n):
                xx=w*(j+1)/(n+1)
                hh=min(rise*.91,1.72)
                dd=min(.323*d,2.41)
                yy=.619
                box(xx,yy+dd/2,h+hh*.469,1.41,dd,hh,LEAD)
                box(xx,yy+dd/2,h+hh+.012,1.528,dd+.211,.106,SLATE)
                with frame(xx,yy,h):sash(0,.137,1.092,hh-.283,r,IVORY,0,front=False)
    if not hero:return
    # Raised party stacks with stone ledges, chimney cowls and lead flashing.
    if w>3.4 and r.random()<.871:
        for k in range(1+(w>6 and r.random()<.28)):
            xx=.263 if k==0 else w-.324
            yy=mid+r.choice((-.18,.113))*(rear-front)
            count=r.choice([2,3,3,4,4,5])
            breadth=.313*count+.11
            ch=h+rise+r.uniform(.356,1.516)
            stack=r.choice((BRICK,SOOT,SILL,m))
            box(xx,yy,(h+ch)/2,.587,breadth,ch-h,stack)
            box(xx,yy,ch-.195,.641,breadth+.107,.091,SOOT)
            box(xx,yy,ch+.021,.694,breadth+.179,.129,SILL)
            for j in range(count):
                yc=yy+(j-(count-1)/2)*.313
                cm=r.choice([M('91563C','trim'),M('A36948','trim'),SOOT])
                ht=r.choice([.44,.569,.597])
                cyl(xx,yc,ch+ht/2+.064,.151,ht,cm,9,.097)
                cyl(xx,yc,ch+ht+.061,.127,.069,cm,9)
                cyl(xx,yc,ch+ht+.1,.084,.022,INK,8)
            if r.random()<.331:
                x2=xx+.281
                beam((x2,yy,ch-.223),(x2,yy,ch+1.65),.017,LEAD,5)
                beam((x2,yy-.73,ch+1.58),(x2,yy+.644,ch+1.58),.012,IRON,5)
                for u in range(6):
                    l=.334-.035*u
                    beam((x2-l,yy+.202*(u-3),ch+1.58),(x2+l,yy+.202*(u-3),ch+1.58),.01,LEAD,5)
    for j in range(r.randint(0,2)):
        xx=r.uniform(.28,.72)*w
        cyl(xx,d*.632,h+rise,.097,.886,LEAD,8)
        cyl(xx,d*.632,h+rise+.439,.14,.056,LEAD,8)

def local_coords(p):
    x,y=p[0]
    a=atan2(p[1][1]-y,p[1][0]-x)
    return [(cos(a)*(u-x)+sin(a)*(v-y),cos(a)*(v-y)-sin(a)*(u-x)) for u,v in p]
def inscribed(p):
    v=local_coords(p);w=v[1][0]
    def find(t):
        a=[y1+(y2-y1)*(t-x1)/(x2-x1) for (x1,y1),(x2,y2) in zip(v,v[1:]+v[:1]) if (x1<=t<x2 or x2<=t<x1)]
        return min((q for q in a if q>.1),default=0)
    return min(find(k*w) for k in [.049,.349,.672,.95])

def sidewall(w,h,r,m,lod=1,base=0,skip=0):
    # Typical rear returns and intervening side streets.
    if w<1.35 or h<2.59:return
    n=max(1,round(w/2.753))
    k=max(1,round((h-base-.32)/3.588))
    dh=(h-base-.32)/k
    for level in range(skip,k):
        sh=min(2.06,dh*.555)
        for j in range(n):
            if r.random()>(.925 if lod else .778):continue
            xx=(j+.5)*w/n
            sash(xx,base+level*dh+.74,min(1.178,w/n*.56),sh,r,r.choice([IVORY,IVORY,INK]),front=False)
    box(w/2,-.047,h-.13,w,.169,.197,SILL)
    if w>=4.3:
        pipe(.26,h,r,-.11)
        if lod and r.random()<.71:
            box(w*.52,-.115,h-.484,w,.246,.17,SOOT)
            box(w*.5,-.08,3.924,w,.189,.154,SILL)
    if w>3.1 and lod:
        box(w*.584,-.114,1.13,1.245,.146,2.347,INK)
        box(w*.584,-.21,1.019,.962,.074,2.047,r.choice(SHOP))
        box(w*.584,-.312,2.365,1.458,.626,.079,LEAD)
        box(w*.58,-.253,1.671,.659,.047,.46,DEEP)
        for j in range(r.randint(1,3)):
            x=.674+j*.543
            box(x,-.164,3.252,.443,.27,.477,LEAD)
            for t in range(5):panel(x,-.304,3.128+t*.053,.348,.025,INK)

def occupancy_checker():
    # Detect party walls before ornamenting side elevations.
    buckets={}
    for k,(*_,p) in TERRACE.items():
        for i in range(floor(min(q[0] for q in p)/18),floor(max(q[0] for q in p)/18)+1):
            for j in range(floor(min(q[1] for q in p)/18),floor(max(q[1] for q in p)/18)+1):
                buckets.setdefault((i,j),[]).append((k,p))
    def occupied(x,y,k):
        for i,p in buckets.get((floor(x/18),floor(y/18)),[]):
            if k==i:continue
            crossed=False
            for (x1,y1),(x2,y2) in zip(p,p[1:]+p[:1]):
                if (y1<=y<y2 or y2<=y<y1) and x1+(y-y1)*(x2-x1)/(y2-y1)>x:crossed=not crossed
            if crossed:return True
        return False
    return occupied

def build(only=None):
    init()
    H={b['id']:b for b in city['buildings']}
    occupied=occupancy_checker()
    # Ground differs from the local median along rising frontages, especially at the viaduct.
    for i,(street,num,name,trade,hero,p) in TERRACE.items():
        if i==263601063:continue  # upper volume authored with no.9
        if only and i not in only:continue
        if i==292008213:
            import unity_front
            unity_front.build()
            continue
        if i==435067904:continue  # the two halves of Arclight House share a pediment
        r=Random(i+13371)
        shell=H.get(i)
        (x,y),(u,v)=p[:2]
        a=atan2(v-y,u-x)
        w=hypot(u-x,v-y)
        z=roadheight((x+u)*.5,(y+v)*.5)+.132 if hero else ground(x,y)
        if i==217601549:z=roadheight(x,y)+.121
        mini=min([ground(*q) for q in p]+[z])-.79
        mass=(shell['eave']-z if shell else 12.4)
        high=(shell['ridge']-z if shell else 14.4)
        h=min(max(mass,high-2.29),high-.821)
        h=max(10.205,min(h,18.95)) if hero else min(17,max(5.2,h))
        if i==186310047:h=6.31
        if i==186310092:h=9.128
        if i in (186312031,186312034):h=12.468
        if i==217601549:h=32.606-z
        if i in (191952473,277783064,436318796,191952471,190054112):h=16.638
        if i in (190054085,190054086,511355833,190054088,296347556,190054090,190054091,190054092,190054093):h=11.894
        if i==291696832:h=12.793
        if i==291696836:h=10.742
        if i in (291696826,-22895109,-22895110):h=31.907-z
        if i==264390893:h=min(9.37,h)
        rise=min(3.08,max(.756,high-h))
        west=street=='P' and a>0
        group='03 • Park Street | West' if west else '04 • Park Street | East' if street=='P' else '02 • College Green | Shops'
        setgroup(group,('PS ' if street=='P' else 'CG ')+str(num)+'  ·  '+(name or 'Townhouse')+'  / '+str(i))
        m=r.choice(ASHLAR)
        if (r.random()<.394 and (street=='G' or west)) or i in (186312034,289453757,431578443,263601063,186312018,186312046,186312036,186312021,186312032,186312027,186312020,291696828,291696833,291696830,291696835,190054084,190054108):
            m=r.choice(PLASTER)
        if i in (217601549,291696832,292008217):m=M('C6B597','stone')
        if i in (190054104,190054109,190054105,190054107,190054108,190054084,190054080):m=PLASTER[i%5]
        if i in (190054088,190054090,190054091):m=ASHLAR[3]
        if i in (191952473,277783064,436318796,191952471,190054112,436318793):m=M('F8F5EC','render')
        if i==186312029:m=M('C4B594','stone')
        if i in (291696826,-22895109,-22895110):m=M('99775C','brick')
        if not hero:m=r.choice([BRICK,m,SILL])
        import corner,chambers,uphill,college_blocks,midstreet,great_george,charlotte,avenue,berkeley
        import parkrow,clifton
        if parkrow.replace(i,p,z,mini,h,r,occupied):continue
        if clifton.replace(i,p,z,mini,h,r,occupied):continue
        if berkeley.replace(i,p,z,mini,h,r,occupied):continue
        if avenue.replace(i,p,z,mini,h,r,occupied):continue
        if charlotte.replace(i,p,z,mini,h,r,occupied):continue
        if great_george.replace(i,p,z,mini,h,r,occupied):continue
        if midstreet.replace(i,p,z,mini,h,r,occupied):continue
        if college_blocks.replace(i,p,z,mini,h,r,occupied):continue
        if uphill.replace(i,p,z,mini,h,r,occupied):continue
        if chambers.replace(i,p,z,mini,h,r,occupied):continue
        if corner.replace(i,p,z,mini,h,r,occupied):continue
        if i==217601549:
            import lodge
            lodge.build(p,z,mini,r)
        elif i==352139899:
            import mauretania as maid
            maid.mauretania(p,z,mini,r)
            continue
        else:
            prism(p,mini,z+h,m)
            if hero:
                b=r.uniform(3.7,4.224)
                style=0
                nf=2 if h<14.504 else 3 if h<17.09 else 4
                nf=1 if h<8.1 else nf
                nb=max(1,round(w/2.52))
                c=r.choice([IVORY,WHITE,WHITE,INK,WHITE])
                heavy=False
                mod=False
                if i in (191952473,277783064,436318796,191952471,190054112):
                    b=4.31;style=2;heavy=True;c=WHITE
                if i in (186312034,186312041,186312030,186312050,186312038,186312025,186312031,296347558,186312028):
                    b=4.18;style=0;heavy=True;c=WHITE
                if i in (291696828,291696830,291696833,291696835):
                    nf=3;nb=2;style=1;b=3.67;c=IVORY
                if i in (291696832,289453757,431578443):
                    style=4;heavy=True;c=WHITE;b=4.627
                if i==291696832:nb=5
                if i in (292008217,160205288,186312029,263601063):
                    style=1;b=4.07;heavy=True
                if i==292008217:nb=4;nf=3;c=INK
                if i in (291696826,-22895109,-22895110):mod=True;nb=4;nf=4;style=0;c=INK
                if i in (168943369,291696827,291696834,94482853):heavy=True;style=1
                if i in (277783063,186312026,186312035,186312047,277783075):style=1;heavy=True
                if i==190054084:style=2;c=IVORY
                if i in (190054085,511355833,190054088,296347556,190054090,190054091,190054092,190054093):nb=3;nf=2;c=WHITE
                if w<2.:nb=1;style=0
                with frame(x,y,z,a):
                    if i==277783074:
                        import park_vintage
                        park_vintage.make(w,h)
                    else:upper(w,b,h,nf,nb,r,m,style,c,heavy,mod)
                    if i==291696832:colonnade(w,b,r)
                    else:
                        if i!=277783074:shop(w,b,r,name,trade,num,i)
                        if i==292008217:
                            for j in range(1,4):
                                xx=w*j/4
                                for k in range(10):box(xx,-.238,.144+k*.32,.316,.408,.296,SILL)
                        if i in (186312029,291696828,186312018,277783063):
                            box(w/2,-.459,b+.258,w-.271,.761,.166,SILL)
                            rail(w/2,-.809,b+.305,w-.288,.839)
                    if i in (191952473,277783064,436318796,191952471,190054112):
                        nb0=max(1,round(w/2.65))
                        for j in range(nb0):
                            xx=w*(j+.5)/nb0
                            arch(xx,-.458,b-1.826,.728,w/nb0*.418,.116,IVORY,13,.117)
                            for cside in (-1,1):
                                sx=xx+cside*(w/nb0*.418+.061)
                                box(sx,-.401,(b-2.182)/2,.101,.118,b-1.47,IVORY)
                                box(sx,-.403,b-1.811,.16,.165,.133,WHITE)
                    if i==186312031:
                        # store at the very top: simple stepped parapet, slim pair of flues
                        for j in [1.404,2.29]:
                            box(j,1.18,h+.804,.641,.792,1.807,SILL)
                    if i in (186312031,186312034,186312029,186312018,186312046,186312026,186312035,277783063,190054081,292008217,190054080):
                        box(w-.715,-.215,b+.471,1.354,.063,.279,WHITE)
                        label('PARK STREET',w-.715,-.256,b+.473,.154,INK,max_width=1.23,font='Narrow')
            d=inscribed(p)
            if d>2.41:
                with frame(x,y,z,a):roof(w,d,h,rise,r,m,i,bool(hero))
        for j,(P,Q) in enumerate(zip(p,p[1:]+p[:1])):
            if hero and j==0:continue
            if i==217601549 and j>=7:continue
            u,v=P;s,t=Q
            aa=atan2(t-v,s-u)
            ww=hypot(s-u,t-v)
            if ww<=1.26:continue
            if occupied((s+u)/2+.315*sin(aa),(t+v)/2-.315*cos(aa),i):continue
            local_h=h
            with frame(u,v,z,aa):
                if i in (436318796,436318793) and (j==1 or (i==436318793 and aa>.1 and aa<1.5)):
                    # Orange-lit return above the Frogmore Street drop; a broken stone band at each storey.
                    salmon=M('BC7A53','render')
                    th=16.638 if i==436318796 else local_h
                    box(ww/2,-.034,(th-2.12)/2,ww,.094,th+2.12,salmon)
                    for k in range(3):
                        zz=4.21+k*3.784
                        box(ww/2,-.149,zz,ww+.023,.337,.136,SILL)
                        if i==436318796:
                            with frame(0,-.082,0):sash(ww*.5,zz+.537,1.18,2.29 if k<2 else 1.96,r,IVORY,2 if k==0 else 1)
                    cornice(ww*.5,ww,th,TRIM,True)
                    panel(ww*.5,-.127,.77,ww-.416,5.58,DEEP)
                    for xx in [.163,ww-.163]:
                        box(xx,-.219,1.08,.267,.303,5.9,TRIM)
                        for k in range(10):box(xx,-.275,k*.466-.493,.331,.227,.409,SILL)
                    arch(ww*.5,-.276,2.232,1.562,ww*.423,.163,TRIM,15,.196)
                    # Deep timber entrance under a segmented fanlight.
                    wid=ww*.421;cx=ww*.5
                    wood=M('354347');mah=M('403932');honey=M('7C6447','window')
                    panel(cx,-.163,.999,wid*2.,2.29,GLAZES[1])
                    poly=[(cx,2.2)]+[(cx+wid*cos(j*pi/18),2.22+1.525*sin(j*pi/18)) for j in range(19)]
                    vpoly(poly,-.19,-.18,honey)
                    for j in range(1,12):
                        t=pi*j/12
                        beam((cx,-.219,2.197),(cx+wid*cos(t),-.219,2.232+1.528*sin(t)),.017,BRASS,6)
                    arch(cx,-.231,2.232,.55,wid*.355,.041,mah,11,.04,False)
                    box(cx,-.201,2.064,wid*2,.166,.278,wood)
                    box(cx,-.286,2.214,wid*2,.044,.038,BRASS)
                    for j in range(5):
                        xx=cx+wid*(j*.5-1)
                        box(xx,-.201,.802,.083,.082,2.284,wood)
                        if j<4:
                            xx+=wid*.25
                            box(xx,-.208,.213,wid*.46,.069,.74,wood)
                            box(xx,-.253,.262,wid*.404,.035,.46,LEAD)
                            for zz in [.51,1.484]:box(xx,-.213,zz,wid*.466,.047,.037,IVORY)
                    for d in [-1,1]:
                        box(cx+d*.087,-.281,1.016,.025,.036,.339,BRASS)
                    label('P A R K   S T R E E T',cx,-.29,2.066,.156,IVORY,max_width=ww*.66,font='Roman')
                elif i==292008217 and j in (1,2):
                    upper(ww,b,h,3,1 if j==1 else 2,r,m,1,INK,True)
                    shop(ww,b,r,'PIZZAROVA' if j==2 else '',trade,num,i,True)
                    if j==1:
                        # Chamfered entrance, glazed red-lit door under a small cap.
                        panel(ww*.5,-.335,1.578,ww*.73,2.411,M('473327','window'))
                        for sx in [.184,ww-.184,ww*.5]:box(sx,-.372,1.56,.061,.128,2.97,INK)
                        box(ww*.5,-.375,2.654,ww-.375,.117,.064,INK)
                        box(ww*.5,-.346,1.069,ww-.364,.161,.046,BRASS)
                        box(ww*.5,-.372,2.467,.921,.096,.054,M('D45C33','glow'))
                        label('2 - 4',ww*.5,-.409,b-.457,.277,M('7E2522'),font='Roman')
                elif i==186312031 and j in (2,3):
                    sidewall(ww,h,r,m,1,skip=1)
                    shop(ww,3.769,r,'JIMMY FAIRLY' if j==3 else '',trade,num,i,True)
                else:
                    dz=max(-7.15,min(0.,ground((s+u)/2,(t+v)/2)-z))
                    sidewall(ww,local_h,r,m,int(hero and ww>6.8),base=dz)
