"""Street-facing joinery. Local y increases into wall, local z in metres.

Only the original PS commercial bays participate. The portico and carved
stone openings keep their own surrounds. The western row survey and some
individual shutter settings are described in field_notes_t41.txt. Curtain
colours, wear, partial openings and cloth are illustrative.
"""
from random import Random
from math import sin,cos,pi
import re
from mathutils import Vector
import kit
from kit import box,beam,mesh,face,mat
import park_grade as pg
from road_section import world

# Opening width, low sill, low head, high sill, high head. Heights relative
# to the origin of the building, with top lights set down from each cornice.
WEST={
 55:(1.102,5.017,7.090,3.92,1.962),
 57:(1.069,5.278,7.199,3.720,1.872),
 59:(1.146,5.086,7.157,3.717,1.911),
 61:(1.087,5.443,7.529,3.623,1.887),
 63:(1.064,5.412,7.527,3.556,1.792),
 65:(1.125,5.106,7.289,3.742,1.842)}
# Storey treatments are grouped by address, not independently assigned
# the same distribution to every light. Read from left to right outside.
# Each one is (type, fractions from head, shutter lifts in metres).
DRAPES={
 32:(('f',(.033,.057,.012),(.0,.196,.0)),('c',(.16,.50,.14),(0,0,0))),
 34:(('v',(.94,.16,.34),(0,0,0)),('v',(.57,.73,.69),(0,0,0))),
 35:(('r',(.01,.27,.42,.1,.08,.15),(0,0,0,0,0,.1)),('f',(.64,.04,.17,.15,.31,.12),(0,0,0,0,0,0))),
 36:(('d',(.54,.14,.22),(.21,.42,0)),('r',(.06,.18,.16),(0,0,.07))),
 38:(('r',(.22,.56,.0),(0,0,.15)),('d',(.40,.08,.30),(0,0,0))),
 55:(('v',(.11,.89,.23),(.54,0,.071)),('d',(.39,.09,.73),(.48,0,.181))),
 57:(('r',(.26,.39,.22),(0,0,0)),('r',(.01,.19,.11),(.08,0,0))),
 59:(('c',(.36,.97,.11),(0,0,0)),('v',(.11,.21,.15),(.26,0,.18))),
 61:(('c',(.12,.53,.19),(0,0,0)),('f',(.03,.61,.07),(0,.054,0))),
 63:(('c',(.96,.44,.33),(0,.04,0)),('c',(.15,.69,.54),(.067,0,0))),
 65:(('r',(.64,.33,.71),(0,0,0)),('c',(.85,.33,.72),(0,0,.29))),
 73:(('r',(.04,.03,.16),(0,0,.071)),('f',(.25,.04,.1),(0,0,0))),
 75:(('c',(.09,.01,.1),(0,0,0)),('r',(.22,.083,.08),(0,0,0))),
 76:(('c',(.98,.99,.98),(0,0,0)),('c',(.77,.99,.8),(0,0,0))),
 77:(('r',(.06,.02,.01),(0,0,0)),('v',(.22,.15,.182),(0,0,0))),
 78:(('v',(.99,.28,.37),(0,0,0)),('v',(.52,.45,.52),(0,.193,0))),
 79:(('v',(.82,.59,.77),(0,0,0)),('v',(.21,.29,.48),(0,0,0))),
 81:(('c',(.1,.19,.79),(0,0,0)),('r',(.04,.13,.12),(0,0,.031))),
 83:(('v',(.02,.55,.87),(.102,0,0)),('v',(.81,.91,.78),(0,0,0))),
 84:(('c',(.07,.51,.06),(0,0,0)),('v',(.4,.03,.02),(0,0,0))),
 86:(('r',(.247,.595,.66),(0,0,0)),('v',(.5,.6,.41),(0,0,.044))),
}
OPENINGS=[]
HEADS={}
def front_wall(num,m,h):
    HEADS[kit._current[1]]=float((kit._stack[-1]@Vector((0,0,h))).z)
    tone,kind=kit._mats[m]
    tone={34:'B9A386',36:'BAA98E',55:'D4CABB',57:'E7E2D9',59:'E4E0D6',61:'B79C78',63:'BFA485',65:'CFBEA0',75:'C1B394',77:'EBE6DC'}.get(num,tone)
    if kind=='render':family='render.park'
    elif num in (61,63,65,78):family='stone.renewal'
    else:family='stone.shop'
    return colour(tone,family)
def colour(tone,k='paint'):
    return mat('Over the shops / '+k+' / '+tone,tone,k)

def profile(x,w,yz,m):
    n=len(yz)
    V=[(u,y,z) for u in (x-w/2,x+w/2) for y,z in yz]
    F=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
    F += [(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    if sum(y*v-z*u for (y,z),(u,v) in zip(yz,yz[1:]+yz[:1]))<0:F=[f[::-1] for f in F]
    mesh(V,F,m)

def shade(x,b,w,h,r,typ,depth,bright,which):
    # Narrow return at back of frame. The surfaces are visible through
    # the external bars. Keep each room's treatment correlated.
    if depth<.022:return
    import terrace as t
    l=x-w/2;u=x+w/2;top=b+h
    m=colour(r.choice(('B6B4A9','ACAFAE','C9C5B9','C3C2BD') if bright
                      else ('747E83','8B8985','787874','747774','777F86')),'fabric')
    if typ=='c':
        gap=max(.013,(1-depth)*w)
        start=r.uniform(.03,.97)
        if which in (61,63,81):start=r.choice((.02,.85,.98))
        for a,d in ((l,l+start*(w-gap)),(l+start*(w-gap)+gap,u)):
            if d-a<.028:continue
            n=max(4,round((d-a)/.024))
            V=[]
            drift=r.uniform(-.037,.036)
            for i in range(n+1):
                p=i/n;phase=p*(d-a)*68
                y0=-.018+.0058*sin(phase)+.0017*cos(phase*.815)
                v=a+(d-a)*p
                V.extend([(v,y0,top),(v+.43*drift,y0-.0011,b+.44*h),(v+drift,y0+.002,b+.012*cos(phase))])
            mesh(V,[(j,j+1,j+4,j+3) for i in range(n) for j in (3*i,3*i+1)],m)
    else:
        L=h*depth
        if typ=='v' and L>.1:
            nr=round(L/.032)
            angle=r.uniform(.39,1.37)
            dy=.013*cos(angle);dz=.019*sin(angle)
            # Several blinds partially open. Leave a real line of sight
            # between their slats and preserve the opening at the bottom.
            for k in range(nr):
                z=top-(k+.5)*L/nr
                face([(l,-.021-dy,z-dz),(u,-.021-dy,z-dz),(u,-.021+dy,z+dz),(l,-.021+dy,z+dz)],m)
            for v in (l+.128,u-.128):box(v,-.036,top-L/2,.005,.003,L,colour('A9A596'))
        else:
            t.panel(x,-.016,top-L/2,w,L,m)
            if typ=='d':
                for i in range(int(w/.069)):box(l+.069*(i+.5),-.022,top-L/2,.048,.009,L,m,.194)
        box(x,-.023,top-L,w,.018,.024,colour('8B8883'))
        if L>.138:box(x,-.021,top-.048,w,.018,.053,colour('99988F'))

def leaf(x,l,t,w,y,c,g,cols,lights,header,rail,outline):
    # A real sliding pair, top leaf in the outside track. Each pane
    # has a small putty fillet cut to its clear dimensions.
    import terrace as te
    az=l+rail;ez=t-header;inner=w-.087
    te.panel(x,y+.008,(az+ez)/2,inner+.019,ez-az+.018,g)
    for s in (-1,1):
        box(x+s*(w-.045)/2,y,(l+t)/2,.045,.039,t-l,c)
        box(x+s*(w-.096)/2,y-.014,(az+ez)/2,.010,.013,ez-az,outline)
    for z,H in [(l+rail/2,rail),(t-header/2,header)]:
        box(x,y,z,w-.09,.041,H,c)
    for j in range(1,cols):
        box(x+inner*(j/cols-.5),y-.006,(az+ez)/2,.02,.022,ez-az,c)
    for j in range(1,lights):
        box(x,y-.005,az+(ez-az)*j/lights,inner,.022,.022,c)
    for j in range(cols):
        for k in range(lights):
            a=x+inner*(j/cols-.5)+.009
            d=x+inner*((j+1)/cols-.5)-.009
            o=az+(ez-az)*k/lights+.009
            p=az+(ez-az)*(k+1)/lights-.009
            v=[(a,o),(d,o),(d,p),(a,p)]
            v1=[(a+.006,o+.007),(d-.006,o+.007),(d-.006,p-.007),(a+.006,p-.007)]
            mesh([(u,y-.012,z) for u,z in v]+[(u,y+.004,z) for u,z in v1],
                 [(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],outline)

def sill(x,b,w,r,num):
    # Projecting weathered stone. Slanted wash, drip groove below, a
    # slightly broken front arris. Vary with the parcel and its exposure.
    w+=.125 if num in (34,32,55,57,59,61,63,65,73,75,77,79,81) else .17
    top=b+.003
    c=colour('BBB4A3' if num in (32,55,57,59,77,83,76,85) else r.choice(('948773','AB9B82','938574','AA9B82')),'trim')
    y=r.uniform(-.266,-.241)
    if num in (32,34,35,73,75,77,79):
        y-=.051 if num!=75 else .089
        c=colour('D2CDC2' if num in (32,77,79) else 'A99679' if num in (35,75) else 'B4AA9B','trim')
        # Extra projecting nosing and a continuous light lower arris.
        box(x,-.158,b-.104,w-.047,.212,.042,colour('A59A86','trim'))
        box(x,y+.046,b-.037,w+.021,.106,.029,colour('CBC4B3' if num!=75 else 'BFB18F','trim'))
    profile(x,w,[(y+.008,top-.097),(y+.041,top-.097),(y+.046,top-.086),(y+.056,top-.086),(y+.06,top-.097),(-.031,top-.097),(-.031,top),(y+.007,top-.023),(y,top-.028),(y,top-.085)],c)
    m=colour('635C52','trim')
    if r.random()<.67:
        for j in range(r.randint(2,6)):
            u=x+r.uniform(-.46,.46)*w;v=r.uniform(.006,.105)
            z=top-.026 if r.random()<.5 else top-.087
            face([(u-v/2,y-.0004,z),(u+v/2,y-.0004,z-.003),(u+.03*v,y-.0004,z+(.011 if z<top-.076 else -.016))],m)
    box(x,y+.033,b-.094,w-.078,.021,.008,m)

def flat_head(x,w,z,num,r):
    # Shallow joints in the painted lintel, in the plane of the wall.
    y=-.14384 if num in (32,34) else -.15597
    paint=num in (32,77,79)
    joint=colour('B3AC9D' if paint else '8C806E','trim')
    lintel=colour('DAD7CD' if paint else 'BAAF9A' if num!=75 else 'B9AE89','trim')
    width=w+.205
    if num in (32,34):
        box(x,y+.002,z+.185,width,.008,.005,joint)
    else:box(x,y+.006,z+.094,width,.013,.188,lintel)
    box(x,y-.001,z+.009,w+.039,.027,.018,joint)
    for side in (-1,1):
        u=x+side*width/2
        beam((u,y-.0011,z+.003),(u,y-.0011,z+.186),.0037,joint,5)
    if num in (34,35,75):
        for p in (-.312,-.107,.107,.312):
            u=x+p*width
            beam((u,y-.0011,z+.012),(u+.083*p,y-.0011,z+.189),.0032,joint,5)

def fit(x,b,w,h,c,g,cols,lights):
    import terrace as t,shopcraft as sc
    name=kit._current[1];m=re.match(r'^PS (\d+)',name)
    if not m:return False
    num=int(m.group(1));T=kit._stack[-1]
    P=T@Vector((x,0,b));s,d=pg.loc(P.x,P.y)
    if not (72<=s<=362 and 7.49<abs(d)<10.817):return False
    nx,ny,nz=T@Vector((x,-1,b));u,v=pg.loc(nx,ny)
    if d*(v-d)>=-7.34:return False
    OPENINGS.append((name,num,round(s,4),d,P.z,w,h,u-s,v-d))
    upper=P.z-world(s)[2]>7.36
    if num==35:upper=b>7.21
    idx=sum(1 for old in OPENINGS if old[0]==name and abs(old[4]-P.z)<.24)-1
    r=Random(round(s*54111)^round(P.z*6361)^num)
    tone=colour(('E2DCCE','D8D7D0','CED0CB','DDDCD4')[num%4]) if r.random()<.18 else c
    if num in (33,35) and 'Territo' not in name:tone=colour('B4AB99' if num==35 else '605A50')
    if num in (35,36,38,57,59,79) or num in (77,86) and not upper:cols=1
    if num in (57,59,77,86) and upper:cols=3 if num!=57 or idx==2 else 1
    if num==55:cols=2
    settings=DRAPES.get(num)
    if settings:
        typ,levels,raises=settings[int(upper)]
        depth=levels[idx%len(levels)];lift=raises[idx%len(raises)]
    else:
        typ=('d','v','r','c','f')[(num+int(upper)*2)%5]
        depth=r.choice((.0,.022,.068,.092,.127,.213,.29,.47,.58,.73,.88))
        lift=r.choice((.071,.133,.184,.25,.39)) if r.random()<.094 else 0
    bright=num in (32,34,59,63,76,78,81,83,86) or num%5 in (1,4) or r.random()<.26
    if num==35 and abs(b-(7.714 if upper else 4.524))<.035:
        typ='r';depth=((.959,.974,.913),(.983,.946,.962))[int(upper)][idx%3]
        lift=0;bright=True
    # The original window material is the back of an optical recess.
    # Thin outer panes sit ahead of it, in the two separate tracks.
    backing=colour(r.choice(('434846','545454','474A4B','414753','404244','303538','3B4142')),'fabric')
    t.panel(x,-.004,b+h/2,w+.009,h+.006,backing if kit._mats.get(g,('',''))[1]=='window' else g)
    shade(x,b+.034,w-.064,h-.067,r,typ,depth,bright,num)
    top=b+h
    y=-.076 if num in (32,34,36,38,61,63,65,55,75) else -.081
    sub=colour('8A8170' if num in (55,61,63,65) else 'B9B9AE')
    # Interior bead, parting bead and outer stop. Recess the assembly
    # well behind the cut ashlar face, particularly at the shallow heads.
    for sign in (-1,1):
        xa=x+sign*(w-.032)/2
        box(xa,y,b+h/2,.034,.115,h,sub)
        box(xa,y-.054,b+h/2,.037,.014,h,tone)
        box(xa-sign*.02,y+.001,b+h/2,.009,.008,h,sub)
    for z0 in (b+.014,top-.017):box(x,y,z0,w-.062,.111,.029,tone)
    if num in (32,34,35,73,75,77,79):
        flat_head(x,w,top,num,r)
    equal=lights==3 and not upper
    ratio=.58 if equal else .498
    if upper and cols>1 and num in (32,34,61,63,73,75,77,78,81,83,84,86):ratio=.613
    joint=b+h*ratio
    border=colour('D4CDBF') if tone in (t.WHITE,t.IVORY) else tone
    if num in (55,61,63,65):border=colour('B6B09D')
    outer=colour('A3A7A4','sash.pane')
    leaf(x,joint-.019,top-.027,w-.061,y-.025,tone,outer,cols,
         (2 if upper else 3 if num in (61,75) else 2) if cols>1 else 1,.042,.037,border)
    leaf(x,b+.03+lift,joint+.024+lift,w-.061,y+.022,tone,outer,cols,
         (3 if equal or num in (61,75) and not upper else 2) if cols>1 else 1,.028,.062,border)
    box(x,y-.05,joint-.009,w-.069,.016,.021,sub)
    if lift>.02:
        box(x,y+.008,b+.048+lift,w-.068,.032,.038,sub)
        t.panel(x,-.008,b+.02+lift*.5,w-.065,lift-.008,colour('252723'))
    sill(x,b,w,r,num)
    if num in (35,73,75,77,79):
        import shaders
        shaders.runoff(t.panel,x,b,w,0,front=-.1566)
    return True
