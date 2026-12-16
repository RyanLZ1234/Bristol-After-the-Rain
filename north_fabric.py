"""Material register and genuine reveal geometry for the university hill.
Local x runs along a CCW footprint, local y into the room, z in metres AOD.
All masonry, glazing and hardware are geometry in the city coordinate frame.
"""
from kit import *
from random import Random
from functools import lru_cache
def m(name,tone,kind='matte'):
    return mat('Precinct  |  '+name,tone,kind)
def colours(name,tones,kind):
    return [m(name+' '+str(j),tone,kind) for j,tone in enumerate(tones.split())]
baths=colours('Bath ashlar','BAA27E C2AD90 CAB591 B59F81 C8B596 BCAA8F','stone.ashlar')
rubble=colours('Pennant and red limestone','927865 856C5D 906C58 876E5E 796456','stone.rubble')
goths=colours('Brandon red and grey','956F5D 87695D 957967 8C7666 897466','stone.pennant')
bricks=colours('Domestic brick','854F3C 955F4C 84503F 905943 995E48 754D41','brick.school')
labs=colours('Laboratory brick','A37958 AD8361 9A7456 976E4D 916B50','brick')
renders=colours('Distemper','D1C7B6 C8C0AF B5A996 C7BCA7 DBCEBB D6CFBE A8A598 D4CBC3 E4DED3','render')
roofing=colours('Slates','4D5157 505051 47484C 504B49 53565C 46494D','slate')
felt=colours('Felt / weathering','656460 717270 565551 626162 656763','concrete')
sashes=colours('Joinery','DFDDD2 CBC9BF E1DAD0 C0BCB2 DAD6CF','paint')
shop=colours('Fascia','354740 374843 38373C 314146 524035 24262A 383633 283E48 27423B 4B3438 6C695E A69D8B 803836 B5A57A','paint')
pane=colours('Glazing','363E42 3A4246 42484B 343B3E 4C4E4B 474D50 3D4446 465051 394144 5B5D58','window')
shelf=colours('Blind','52504A 676761 706C64 94918A D0C7B7 8E877E 686561','fabric')
dark=m('Unlit reveal','222426','matte')
void=m('Undercroft','343435','matte')
iron=m('Wet iron','272A29','iron')
strap=m('Oxidised iron','3C3A34','iron')
lead=m('Blue lead','575958','metal')
zinc=m('Galvanised steel','8B8D89','metal')
chrome=m('Brushed nickel','BABAB8','metal')
silver=m('Anodised frames','969792','metal')
anthracite=m('Spandrels','424A50','metal')
zincdark=m('Anthracite mullions','3C4143','iron')
lintel=m('Weathered Bath dressings','B6A283','stone.bath')
new=m('Dressed Bath','C9B79A','stone.bath')
stain=m('Stained soffit','968168','trim')
deco=m('Portland dressings','C7BBA6','stone.portland')
white=m('Painted wood','DDD8CB','paint')
bone=m('Aged plaster','CBC0A6','trim')
alabaster=m('Lt limestone','CEB99B','stone.bath')
basecourse=m('Rough footings','6C6458','stone.rubble')
pennant=m('Wet shale','70685C','stone.pennant')
tread=m('Portland treads','9F9381','stone.tread')
coping=m('Runoff on lime coping','A59A87','stone.coping')
clay=m('Clifton ridge','985640','tile.clay')
pot=m('Upper flues','9B5A40','brick')
brass=m('Brushed brass','AF9260','metal')
gold=m('Shop letters','DBC398','paint')
paper=m('White letters','E1E0D8','paint')
blue=m('Campus blue','28445A','paint')
wine=m('Campus red','962E49','paint')
greens=m('Moss dark','3F512B','leaf')
grass=m('Roof garden','677344','grass')
window=m('Opal','8A8D85','window')
glass=m('Glass wing','495B5B','window')
sheet=m('Rainscreen','A4A5A2','metal')
freestone=m('Bath stone / old','B4A187','stone.soiled')
clear=m('Canopy glass','748485','shelter.glass')
terracotta=m('Sports centre','844934','brick.school')
oak=m('Panelled doors','544031','paint')
DRESSED={'physics','tower','pavilion','fort','regency','annex','arcade','library','queens','forum','senate','office','cloister'}
GOTHIC={'gothic','geog','grammar','fry','frytower','hall','chapel','belfry','almshouse'}
MODERN={'engineering','queenwest','lab','vestibule','chem','chemhigh','biomed','extension','studio','pavilion','lecture','life','office','clinical','senate','clifton','penthouse','nano','link','gym','sport','parking','ada','library','atrium','infill','synthetic','brewery','cloister'}
class Palette:
    def __init__(self,typ,i):
        r=Random(int(i)*7)
        self.typ=typ
        self.stone=r.choice([lintel,new,deco,alabaster])
        self.frame=r.choice(sashes)
        if typ in GOTHIC:
            self.stone=lintel if typ in ('geog','gothic','fry','frytower') else new
            self.wall=r.choice(goths) if typ not in ('chapel','belfry') else rubble[1]
            self.frame=strap
        elif typ in DRESSED:self.wall=r.choice(baths)
        elif typ in ('villa','tudor'):self.wall=r.choice(rubble)
        elif typ in ('brick','arts','balcony','sport','browns','brewery'):self.wall=r.choice(bricks)
        elif typ in ('stucco','pub','render','infill','lecture','life','clifton'):self.wall=r.choice(renders)
        elif typ in ('nano','penthouse','vestibule','atrium','link'):self.wall=anthracite
        elif typ in ('extension','ada','synthetic','chemhigh'):self.wall=anthracite
        elif typ in ('lab','chem','biomed','engineering','queenwest','clinical','gym'):self.wall=r.choice(labs)
        else:self.wall=basecourse
        self.trim=self.stone
        self.slate=r.choice(roofing)
        self.flat=r.choice(felt)
        self.fascia=r.choice(shop)
        if typ in MODERN:self.frame=silver if typ not in ('extension','pavilion','ada','nano','life','vestibule','atrium') else zincdark
        if typ=='browns':self.wall=labs[1];self.stone=new
        if typ=='fort':self.wall=baths[2];self.stone=new
        if typ=='senate':self.wall=baths[0];self.stone=lintel
        if typ=='biomed':self.wall=labs[4]
        if typ=='synthetic':self.wall=m('Chemistry / buff brick','B98961','brick')
        if typ=='queenwest':self.wall=labs[1];self.stone=deco
        if typ=='extension':self.stone=new
        if typ=='physics':self.wall=baths[3]
        if typ=='sport':self.wall=terracotta
        if typ=='fry':self.wall=goths[2]
        if typ=='chemhigh':self.frame=chrome
        if typ in ('stucco','render','pub'):self.stone=bone if r.random()<.49 else white
def skin(x,X,z,Z,material,y=0):
    if X-x>.0001 and Z-z>.0001:face([(x,y,z),(X,y,z),(X,y,Z),(x,y,Z)],material)
def bar(x,y,z,w,t,h,material):
    """A backed fillet. The rear is embedded in its substrate."""
    a=x-w/2;b=x+w/2;c=z-h/2;d=z+h/2
    v=y+t/2;u=y-t/2
    mesh([(a,u,c),(b,u,c),(b,u,d),(a,u,d),(a,v,c),(b,v,c),(b,v,d),(a,v,d)],
         [(0,1,2,3),(1,5,6,2),(3,2,6,7),(0,3,7,4),(0,4,5,1)],material)
def recess(x,w,z,Z,reveal,material,glazing):
    # True open wall with four returns and a deeply inset back.
    a=x-w/2;b=x+w/2;d=reveal
    mesh([(a,0,z),(b,0,z),(b,0,Z),(a,0,Z),(a,d,z),(b,d,z),(b,d,Z),(a,d,Z)],
         [(4,5,6,7),(1,2,6,5),(3,7,6,2),(0,4,7,3),(0,1,5,4)],
         [glazing,material,material,material,material])
def mould(x,y,z,r,h,w,depth,material,n=12,pointed=0.):
    """Swept architrave including bed and outer rim."""
    v=[];f=[]
    for j in range(n+1):
        a=j*pi/n
        for yy in (y+depth*.5,y-depth*.5):
            for m0 in (0.,w):
                v.append((x+(r+m0)*cos(a),yy,z+(h+m0)*sin(a)*(1-pointed*abs(cos(a)))))
        if j:
            b=4*j
            for l,k in ((2,3),(0,2),(3,1),(1,0)):f.append((b-4+l,b-4+k,b+k,b+l))
    f.extend([(0,1,3,2),(b,b+2,b+3,b+1)])
    mesh(v,f,material)
def arch_fill(x,y,z,r,h,material,n=12,pointed=0.):
    v=[(x+r*cos(a),y,z+h*sin(a)*(1-pointed*abs(cos(a)))) for a in [pi*k/n for k in range(n+1)]]
    face(v,material)
def dentils(w,y,z,material,spacing=.325,depth=.17,h=.14):
    n=max(1,round(w/spacing))
    for i in range(n):box(w*(i+.5)/n,y,z,w/n*.48,depth,h,material)
def pediment(x,y,z,w,h,material):
    a=x-w*.5;b=x+w*.5
    face([(a,y,z),(b,y,z),(x,y,z+h)],material)
    box(x,y-.013,z,w+.12,.22,.122,material)
    for sign in [-1,1]:
        with frame(x+sign*w*.25,y-.05,z+h/2,0,sign*atan2(h,.5*w)):
            box(0,0,0,hypot(w*.5,h)+.088,.24,.117,material)
            box(0,.012,-.085,hypot(w*.5,h)-.137,.18,.067,stain)
def pier(x,y,z,h,w,material,cap):
    box(x,y,z+h*.49,w,w*.74,h,material)
    for c,k,r in [(.05,1.35,.1),(.175,1.23,.15),(.287,1.12,.077),(h-.25,1.17,.107),(h-.132,1.27,.119),(h-.032,1.48,.083)]:
        box(x,y,z+c,w*k,w*.8*k,r,cap)
def quoin(x,z,Z,w,stone):
    n=min(68,max(1,round((Z-z)/.312)));h=(Z-z)/n
    for j in range(n):
        b=w*(1. if j%2 else .658)
        bar(x+copysign(b*.5,x or 1),-.058,z+(j+.5)*h,b,.123,h-.01,stone)
def chimney(x,y,z,w,d,h,body,count=2,angle=0):
    with frame(x,y,z,angle):
        box(0,0,h/2-.44,w,d,h+.96,body)
        box(0,0,h-.25,w+.093,d+.091,.091,body)
        box(0,0,h-.045,w+.159,d+.151,.124,coping)
        for j in range(count):
            xx=((j+.5)/count-.5)*w
            cyl(xx,0,h+.285,.154,.57,pot,9,.118)
            cyl(xx,0,h+.526,.137,.071,pot,9)
            cyl(xx,0,h+.569,.092,.016,dark,9)
def parapet(w,z,cap,pierstone,raised=.62):
    n=max(1,round(w/1.72));step=w/n
    box(w*.5,-.077,z+.122,w+.087,.32,.214,pierstone)
    box(w*.5,-.113,z+.238,w+.121,.421,.065,cap)
    for j in range(n):
        h=raised
        box(step*(j+.5),.006,z+.239+h/2,step*.53,.37,h,pierstone)
        box(step*(j+.5),.002,z+.246+h,step*.55,.43,.09,cap)
def pipe(x,z,Z,rad=.044,material=iron):
    if Z<z+.42:return
    cyl(x,-.082,(z+Z)*.5,rad,Z-z,material,8)
    for a in [z+.35,Z-.37,*np.arange(z+2.64,Z-1,3.04)]:cyl(x,-.082,a,rad*1.29,.065,material,8)
    cyl(x,-.097,Z-.17,rad*1.1,.27,material,8,rad*2.17)
def railing(x,X,y,z,Z,h,r=.017,spacing=.154,material=iron):
    w=X-x;n=max(1,round(w/spacing))
    for dz in (.105,h-.034):beam((x,y,z+dz),(X,y,Z+dz),r*1.42,material,6)
    # Square-section balusters and principal standards.
    for j in range(n+1):
        u=j/n;d=r*(3.8 if j%9==0 or j==n else 1.42)
        box(x+w*u,y,z+(Z-z)*u+h*.5,d,d,h+.021,material)
def steps(x,z,width,h,n,run,material=tread,y=0):
    """Descent from threshold z out into negative y."""
    if h<.025 or run<.09:return
    for j in range(n):
        zz=z-h*j/n
        box(x,y-(j+.5)*run/n,zz-h/n-.13,width,run/n+.013,2*h/n+.26,material)
        box(x,y-(j+1)*run/n,zz-.031,width+.016,.074,.062,coping)
def upper_lights(x,y,z,Z,w,panel,material,width=.042):
    for u in (-.5,.5):bar(x+u*(w-width),y,(z+Z)/2,width,.069,Z-z,material)
    for j in range(1,panel):bar(x+(j/panel-.5)*w,y,(z+Z)/2,width,.064,Z-z,material)
    for u in (z+.03,Z-.03):bar(x,y,u,w,.071,.061,material)
def slit(x,y,z,w,h,material):
    v=[(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h-.17),(x,y,z+h),(x-w/2,y,z+h-.17)]
    face(v,material)
def column(x,y,z,h,r,stone):
    cyl(x,y,z+h*.481,r,h*.912,stone,12,r*.86)
    for k,rr,t in ((.08,1.37,.16),(.206,1.19,.091),(.295,1.06,.092),(h-.38,1.01,.067),(h-.267,1.28,.18),(h-.159,1.39,.066)):
        cyl(x,y,z+k,r*rr,t,stone,12)
    box(x,y,z+h-.061,r*3.13,r*3.13,.134,stone)
