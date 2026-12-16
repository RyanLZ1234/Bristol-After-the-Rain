"""Elevations of the hill: local phases, occupied shops, residential returns,
collegiate stone mullions and the steel / aluminium post-war laboratory stock.
"""
from north_fabric import *
from north_domain import plots
import re
# Storey counts and principal bay pitches from the field studies. Each
# footprint keeps its own floor datum around corners and into the courts.
FLOORS={'physics':5,'tower':5,'extension':6,'pavilion':6,'senate':6,'lab':0,'engineering':3,'queenwest':3,'queens':3,
    'life':5,'biomed':5,'fort':3,'arcade':4,'browns':2,'lecture':2,'nano':4,'sport':3,'chemhigh':6,'clinical':0,
    'fry':3,'geog':3,'grammar':2,'hall':2,'gothic':3,'clifton':14,'vestibule':1,'gym':2,'library':3,'belfry':2,
    'chapel':1,'atrium':3,'frytower':4,'cloister':1,'synthetic':5,'ada':3,'link':1}
PITCH={'physics':3.91,'tower':3.815,'extension':3.68,'pavilion':4.17,'senate':3.91,'lab':3.84,'engineering':4.12,
    'queenwest':4.29,'life':4.34,'biomed':4.04,'fort':3.11,'arcade':3.41,'browns':3.66,'lecture':4.8,'nano':3.21,
    'chemhigh':3.32,'fry':4.47,'geog':4.27,'grammar':4.52,'hall':5.13,'gothic':4.4,'clifton':2.97,'library':4.32,
    'belfry':3.27,'chapel':4.31,'atrium':3.83,'frytower':3.9,'cloister':3.91,'synthetic':4.02,'ada':3.96,'gym':5.45}
SHOP_TINT={249628873:'222324',227778369:'373935',257139073:'244E81',261007870:'394938',261007874:'2B2E2D',261007863:'423939',249628884:'E0DFD3',249628887:'56312D',249628902:'25343D',186164176:'16191A',261007877:'213846',270761115:'2C4136',1188184239:'143752',249628894:'E5DFD6',249628871:'AE9575',249628906:'772726',249628910:'3E566D',249628874:'303635',252983546:'25282D',218391386:'79211D'}
def edge_styles(w,typ,c,base,eave,cover,primary):
    if w<.41:return
    level=eave
    if typ in GOTHIC:
        bar(w/2,-.089,level-.497,w+.08,.261,.163,stain)
        bar(w/2,-.057,level-.346,w+.109,.324,.159,c.stone)
        if typ in ('frytower','belfry') or (primary and typ in ('gothic','fry','grammar','geog')):parapet(w,level,coping,c.wall,1.1 if typ in ('belfry','frytower') else .5)
        else:bar(w*.5,-.019,level-.056,w+.163,.313,.139,c.stone)
    elif typ in MODERN:
        bar(w/2,-.033,level-.048,w+.095,.197,.132,lead)
        if typ in ('senate','lab','engineering','biomed','clifton','extension','chemhigh'):
            bar(w/2,-.063,level-.283,w+.157,.302,.184,c.stone)
    elif typ=='service':bar(w*.5,-.057,level-.043,w+.095,.251,.105,lead)
    else:
        for dz,dep,h,m in ((-.521,.203,.114,stain),(-.387,.196,.191,c.stone),(-.205,.317,.186,c.stone),(-.086,.451,.071,coping),(-.034,.467,.041,lead)):
            bar(w/2,-dep*.35,level+dz,w+.071,dep,h,m)
        if primary and w>2.19 and typ in ('regency','arcade','browns','fort','office'):dentils(w,-.104,eave-.33,c.stone,.289)
def window_bay(x,w,z,Z,c,r,level,detail,accent=False,modern=False):
    typ=c.typ
    h=Z-z
    colour=r.choice(pane)
    reveal=.19 if not modern else .12
    stone=c.stone
    historic=typ in GOTHIC
    if historic:reveal=.264
    material=c.frame
    recess(x,w,z,Z,reveal,stone if historic else c.wall,colour)
    # Glazing is behind the wall plane. A fraction of the windows have
    # roller blinds between the glass and the sash.
    if not historic and r.random()<(.257 if modern else .15):
        top=r.choice([.19,.272,.45,.74,.875])
        skin(x-w*.49,x+w*.49,Z-h*top,Z-.009,r.choice(shelf),reveal-.012)
        bar(x,reveal-.021,Z-h*top,w*.978,.019,.024,lead)
    n=1
    if historic:
        n=max(1,min(5,round(w/.709)))
        if typ=='grammar' and w>2.32:n=4
        lights=w/n;d=min(.136,lights*.226)
        for j in range(n+1):
            u=x-w*.5+j*lights
            bar(u,-.006,(z+Z)/2,d if 0<j<n else d*1.36,.405,h+.097,stone)
            if detail:bar(u,-.188,(z+Z)/2,d*.55,.082,h+.06,stone)
        for j in range(n):
            u=x+((j+.5)/n-.5)*w;b=lights*.476
            if h>1.5:
                bar(u,.213,z+h*.483,lights,.082,.071,zincdark)
                if detail:
                    for v in (.227,.737):skin(u-b,u+b,z+h*v-.012,z+h*v+.012,strap,.219)
                    for sign in (-1,1):skin(u+sign*b*.342-.008,u+sign*b*.342+.008,z+.03,Z-.08,iron,.221)
            if typ in ('frytower','fry','hall','chapel','gothic','belfry','geog','almshouse') and h>1.42:
                hh=min(.7,h*.264,b*1.55)
                arch_fill(u,-.009,Z,b,hh,colour,n=8,pointed=.37)
                mould(u,-.071,Z,b,hh,.108,.239,stone,n=8,pointed=.37)
                if detail:
                    for side in [-1,1]:mould(u+side*b*.36,-.087,Z-.07,b*.275,hh*.45,.044,.054,stone,6,pointed=.15)
        bar(x,-.085,z-.085,w+.352,.394,.17,stone)
        bar(x,-.051,Z+.031,w+.29,.259,.11,stone)
        if h>2.1:
            bar(x,-.044,z+h*.596,w+.142,.297,.137,stone)
            bar(x,-.196,z+h*.596+.059,w+.163,.094,.038,stone)
        return
    if modern:
        n=min(6,max(1,round(w/(1.12 if typ not in ('biomed','chemhigh','lab') else .96))))
        upper_lights(x,.067,z,Z,w,n,material,width=.052 if n>1 else .041)
        if h>1.41:
            bar(x,.054,Z-min(.62,h*.29),w,.058,.048,material)
            if h>2.26:bar(x,.047,z+.423,w,.068,.051,material)
            if detail and r.random()<.19 and n>1:
                t=x+r.randrange(n)*w/n-w*.5+.057
                for k in range(6):bar(t+.43*w/n,.013,Z-.126-.065*k,.84*w/n,.037,.029,silver)
        bar(x,-.041,z-.045,w+.158,.215,.092,lead if typ in ('extension','pavilion','nano','ada','infill','synthetic') else c.stone)
        return
    if typ=='browns':material=zincdark
    n=3 if typ in ('fort','regency','villa','physics','tower') and detail else 2 if detail or w>1.47 else 1
    upper_lights(x,reveal*.59,z,Z,w,n,material,width=.028 if n>=3 else .045)
    bar(x,.082,z+h*.489,w+.037,.075,.072,material)
    if detail and h>1.31:
        for v in (.246,.735):skin(x-w/2,x+w/2,z+h*v-.014,z+h*v+.014,material,.088)
    if typ in ('regency','arcade','villa','browns','fort','tower','physics','arts','tudor') or detail:
        for s in [-1,1]:bar(x+s*(w/2+.054),-.035,z+h*.5,.12,.14,h+.128,stone)
        bar(x,-.049,Z+.087,w+.282,.176,.159,stone)
        if accent:
            if typ in ('arcade','fort','browns'):
                arch_fill(x,-.018,Z,w*.494,w*.456,colour)
                mould(x,-.076,Z,w*.497,w*.459,.134,.203,stone,10)
                bar(x,-.119,Z+w*.457,w*.172,.202,.253,stone)
            elif typ=='regency':pediment(x,-.141,Z+.231,w+.412,.317,stone)
            else:bar(x,-.083,Z+.213,w+.478,.257,.098,stone)
    else:bar(x,-.041,Z+.061,w+.177,.117,.144,stone)
    bar(x,-.058,z-.066,w+.349,.251,.127,stone)
    if detail:
        bar(x,-.121,z-.021,w+.38,.213,.056,coping)
        if accent:
            for s in [-1,1]:box(x+s*w*.411,-.091,z-.195,.159,.186,.179,stain)
def doorway(x,w,g,top,c,r,ornate=False):
    modern=c.typ in MODERN
    width=min(w-.13,2.8 if modern else 2.1 if ornate else 1.34)
    width=max(.51,width)
    h=min(top-g-.265,3.04 if modern or ornate else 2.49)
    if h<1.5:return
    colour=r.choice((oak,shop[2],shop[5],shop[7],shop[8]))
    skin(x-width*.5,x+width*.5,g,g+h,dark,-.005)
    leaves=2 if width>1.5 else 1
    for j in range(leaves):
        u=x+((j+.5)/leaves-.5)*width
        a=width/leaves
        bar(u,-.034,g+.428*h,a-.039,.087,.843*h,colour if not modern else anthracite)
        skin(u-a*.408,u+a*.408,g+(.105 if modern else .474)*h,g+h*.77,r.choice(pane),-.086)
        if not modern:
            for s in (-1,1):bar(u+s*a*.206,-.088,g+.245*h,a*.326,.034,h*.355,colour)
        bar(u+(.39 if j==0 else -.39)*a,-.127,g+1.1,.036,.073,.411,brass if not modern else chrome)
    skin(x-width*.47,x+width*.47,g+.856*h,g+.981*h,r.choice(pane),-.073)
    for s in (-1,1):bar(x+s*(width/2+.07),-.079,g+h*.5,.165,.237,h+.177,c.stone)
    bar(x,-.124,g+h+.094,width+.464,.311,.193,c.stone)
    if ornate and not modern:pediment(x,-.204,g+h+.155,width+.62,.435,c.stone)
    elif modern:bar(x,-.37,g+h+.104,width+.67,.856,.129,zincdark)
    steps(x,g+.016,width+.33,.274,2,.56)
def frontage(w,z,Z,c,r,text,i):
    """Signwritten fascia, stone stall-riser, recessed doorway and surrounds.
    Do not infer a business name from the building's street number."""
    tint=SHOP_TINT.get(i)
    colour=m('Shop '+tint,tint,'paint') if tint else c.fascia
    letters=iron if tint in ('E0DFD3','E5DFD6','AE9575') else gold if r.random()<.48 else paper
    height=Z-z
    panels=max(2,round((w-.34)/1.784));step=(w-.392)/panels
    door=r.choice((0,panels-1,panels//2))
    bar(w/2,-.075,z+height*.448,w-.031,.181,height*.972,colour)
    for j in range(panels):
        x=.196+step*(j+.5)
        if j==door:
            bar(x,-.18,z+height*.391,step-.086,.101,height*.786,dark)
            a=min(1.45,step-.132)
            skin(x-a*.435,x+a*.435,z+.203,Z-.918,r.choice(pane),-.239)
            for k in [-1,1]:bar(x+k*a*.443,-.27,z+height*.373,.075,.109,height*.747,colour)
            bar(x-a*.346,-.302,z+1.24,.039,.106,.538,brass)
            steps(x,z+.097,step-.04,.193,1,.402)
        else:
            skin(x-step*.5+.051,x+step*.5-.051,z+.452,Z-.869,r.choice(pane),-.185)
            bar(x,-.189,z+.389,step,.147,.102,colour)
            bar(x,-.196,Z-1.311,step,.088,.057,colour)
            if r.random()<.42:
                skin(x-step*.245,x+step*.285,z+.639,z+1.343,r.choice([shelf[3],blue,wine,shop[-1]]),-.19)
                for u in (.801,.845,.965,1.07,1.148):
                    skin(x-step*.208,x+step*r.uniform(.083,.227),z+u,z+u+.016,letters,-.197)
            if r.random()<.78:box(x,-.179,z+.208,step-.132,.088,.261,colour)
        bar(.196+step*j,-.218,z+height*.395,.116,.164,height*.825,colour)
    bar(w/2,-.2,Z-.485,w-.174,.276,.72,colour)
    bar(w/2,-.241,Z-.096,w+.059,.434,.116,coping)
    bar(w/2,-.262,Z-.872,w-.081,.279,.066,colour)
    for s in (.174,w-.174):
        pier(s,-.251,z-.106,height+.041,.295,colour,colour)
        if height>2.84:box(s,-.264,Z-.373,.364,.302,.368,colour)
    if text.strip() and w>2.51:
        if i==227778369 and w>12:
            for j,title in enumerate(['Local','Sainsbury’s','Sainsbury’s']):
                label(title,w*(j+.5)/3,-.348,Z-.494,.454,paper if j==0 else m('Tangerine','DF772B','paint'),0,w/3-.52,'Roman')
        else:
            label(text if len(text)>15 or r.random()<.41 else text.upper(),w/2,-.354,Z-.477,min(.49,w*.14),letters,0,w-.98,r.choice(['Roman','Light','Sans','Narrow']))
        if w>4.7 and r.random()<.405:
            x=w-.57;bar(x,-.522,Z-.153,.074,.836,.081,iron)
            box(x,-.724,Z-.534,.121,.436,.632,colour)
            for sign in [-1,1]:
                label(text[0].upper(),x+sign*.071,-.723,Z-.533,.291,letters,sign*pi/2,.373,'Roman')
    if i==249628873:
        for a in (0,w-.39):
            for k in range(10):bar(a+.195,-.403,z+.141+k*.282,.391,.052,.28,white if k%2 else iron)

def modules(p,q,f,m,w,typ):
    # Four to six sash groups per side on Royal Fort and variable sets of
    # leaded lancets between the mapped projecting piers on Woodland Road.
    n=max(1,round(w/PITCH.get(typ,2.73)))
    if typ=='fort':
        if w>14:n=5
        elif w>7:n=3
        elif w>=5:n=2
        else:n=1
    if typ=='senate' and 33<w<36:n=9
    if typ=='browns' and 24<w<28:n=7
    if typ=='physics' and w<3.7:n=1
    if typ in GOTHIC and w<5.4:n=1
    return n
def elevation(p,q,j,wall,k,c,r):
    a,b,u,v,bottom,g0,g,g1,covered,vault,court,door,main,rank,road=wall
    w=hypot(u-a,v-b)
    typ,eave,top,roof,datum=q['profile']
    if w<.001 or eave<=bottom:return
    entrance=(j,k)==tuple(p['front']);primary=entrance or main or (rank>7.4 and not court)
    detailed=bool(primary or p['landmark'] or (p['blue'] and w>=4.6 and rank>0))
    clearance=0 if covered<0 else covered
    with frame(a,b,0,atan2(v-b,u-a)):
        # The three-arch link is in front of the recessed workshop.
        if p['i']==97655812 and j==2 and k==0:
            skin(0,w,bottom,top,basecourse)
            return
        # Closures around accessible passages, roof plates and party walls.
        if typ=='frytower':
            skin(0,w,bottom,75.491,c.wall)
            return
        if typ=='tower' and k in (0,2,4,5,6,8,9,10,11,21):
            from north_physics import tower
            tower(k,w,bottom,98.832,r)
            return
        if p['i']==-2343323 and j==6 and k==10:
            import walk_queens
            walk_queens.hall(w,bottom,r)
            return
        if p['i']==-3923859 and j==5:
            import tank_labs
            if tank_labs.front(k,w,bottom,top,r):return
        if p['i']==41180601:
            import tank_west
            if tank_west.front(j,k,w,bottom,top,r):return
        if p['i']==-2343323 and j==19:
            import tank_return
            if tank_return.wall(k,w,bottom,top,r):return
        if p['i']==-2343323 and j==17 and k==1:
            import tank_labs
            tank_labs.fold(w,bottom,top,r)
            return
        if roof in ('flat','glass','deck') and top-eave>.001:
            skin(0,w,eave,top,c.wall)
            if w>.186:bar(w*.5,-.013,top-.028,w+.049,.183,.067,lead if typ in MODERN else coping)
        if p['i']==-2343323:
            import walk_wings
            if walk_wings.handles(j,k,w,bottom,eave,r):return
        if p['i']==36991063 and j>1:
            import tyndall_physics
            if tyndall_physics.elevation(j,k,w,bottom,eave,r):return
        if p['i']==296335300:
            import tyndall_life
            if tyndall_life.nano(k,w,bottom,eave,r):return
        if p['i']==177206393 and j in (2,3):
            import tyndall_life
            if tyndall_life.life(j,k,w,bottom,eave,r):return
        if p['i']==36991100:
            import tyndall_square
            if tyndall_square.library(k,w,bottom,eave,r):return
        if p['i'] in (256619337,256619338,1177096422):
            import tyndall_square
            if tyndall_square.careers(p['i'],k,w,bottom,eave,r):return
        if p['i']==36991067:
            import tyndall_west
            if tyndall_west.senate(j,k,w,bottom,eave,r):return
        if p['i']==36991088 and j==0:
            import tyndall_west
            if tyndall_west.hall(k,w,bottom,eave,r):return
        if typ in ('terrace','canopy','tank'):
            skin(0,w,bottom,eave,c.wall if typ=='terrace' else lead)
            if typ=='canopy' and w>1.09:
                n=max(1,round(w/3.98))
                for ix in range(n):
                    x=(ix+.1)*w/n;ground0=g0+(g1-g0)*x/w-.073
                    if eave>ground0:box(x,.09,(eave+ground0)/2,.116,.116,eave-ground0,zincdark)
            return
        import wood_villas
        if wood_villas.front(p,q,j,k,wall,w,bottom,r):return
        plain=typ=='service' or w<(.857 if typ in GOTHIC else 1.07)
        if typ=='physics' and w>=1.2:plain=False
        if typ in ('lecture','sport') and w>6:plain=False
        est=3.57 if typ in DRESSED else 3.28
        nl=FLOORS.get(typ,0)
        if not nl:
            try:nl=int(float(p['levels']))
            except (ValueError,TypeError):nl=0
        dh=eave-datum
        if not nl or dh/nl<2.31 or dh/nl>5.96:
            nl=max(1,round(dh/est))
        if typ=='link':nl=max(1,round(dh/3.57))
        if typ in ('chapel','hall','belfry'):nl={'hall':2,'belfry':3,'chapel':1}[typ]
        if typ=='senate':nl=6
        spacing=max(2.13,dh/nl)
        shopfront=bool(entrance and p['shop'] and w>2.08 and eave-g>2.85 and min(covered,vault)<0 and max(covered,vault)<g+.17 and typ not in ('browns','fort','clifton','forum','penthouse','annex') and (not p['landmark'] or typ in ('arcade','regency','studio')))
        if typ=='clifton':spacing=3.46
        # Some facades have a high ground floor, others a basement.
        l0=max(bottom,covered,vault)
        baseline=datum
        starts=[datum+spacing*level for level in range(nl)]
        if typ in ('chem','synthetic','biomed','engineering','queenwest','ada','gothic','fry','geog','lab','senate','villa') and g<datum-2.25:
            n=min(5,ceil((datum-g-1.2)/spacing))
            starts=[datum-i*spacing for i in range(n,0,-1)]+starts
        if typ=='link':g=bottom
        import triangle_shops,triangle_arcade
        if triangle_arcade.street(p,q,j,k,w,bottom,g):return
        if triangle_shops.facade(p,q,j,k,w,bottom,g,c,r,wall):return
        if p['i'] in (784449668,757461945):
            import campus_fry
            if campus_fry.handles(p['i'],j,k,w,bottom,eave):return
        if p['i']==36990934 and j in (0,1):
            import fort_house
            if fort_house.service(j,k,w,bottom,eave,r):return
        if plain or l0>=eave-1.37 or g>=eave-.56:
            skin(0,w,bottom,eave,c.wall)
            if typ=='service' and w>3.06 and rank>2. and eave>g+2.19:
                width=min(w*.8,3.11)
                skin((w-width)*.5,(w+width)*.5,g-.064,min(eave-.144,g+2.55),r.choice((iron,strap,lead)),-.034)
                for level in np.arange(g+.08,min(eave-.141,g+2.55),.117):skin((w-width)*.5,(w+width)*.5,level,level+.013,void,-.039)
            if w>.34 and typ in GOTHIC and g<eave-3.8:
                bar(w*.5,-.021,eave-.278,w+.057,.221,.182,c.stone)
                for zz in starts[1:]:
                    if zz>bottom:bar(w*.5,-.019,zz,w+.043,.249,.133,c.stone)
            return
        # Special fronts have architectural modules anchored to this wall.
        from north_landmarks import facade
        if facade(p,q,j,k,w,bottom,g,c,r,wall):return
        n=modules(p,q,wall,c,w,typ)
        modern=typ in MODERN
        firstZ=bottom
        if shopfront:
            z=min(eave-.1,max(datum+spacing,g+3.18))
            skin(0,w,bottom,z,c.wall)
            frontage(w,g-.105,z,c,r,p['shop'],p['i'])
            firstZ=z
        if main and door>0:door_ix=min(n-1,max(0,int(door*n/w)))
        elif entrance and typ not in ('link','service','gym','chemhigh','extension','cloister','lecture','parking') and w>2.66:door_ix=0 if n%2==0 else n//2
        else:door_ix=-1
        pad=min(w*.157,.331 if not modern else .185)
        if w>12:pad=.54
        if typ=='senate' and 33<w<36:pad=2.76
        if typ in ('extension','pavilion','life','nano','synthetic','clifton','link','atrium','chemhigh'):pad=min(.105,w*.1)
        pitch=(w-pad*2)/n
        # Do not repeat a door above a sloping yard, nor block a marked vault.
        closest=min(range(len(starts)),key=lambda i:abs(starts[i]-g))
        doorsill=g+.074
        if covered>g+.22 or vault>0 or shopfront or g>eave-2.:door_ix=-1
        for l,z in enumerate(starts):
            Z=starts[l+1] if l+1<len(starts) else eave
            z=max(firstZ,z);dh=Z-z
            if dh<1.58 or Z<=firstZ:continue
            # Blank wall below first visible window. Skylights on the gym
            # sit above an opaque plinth, not an inferred habitation floor.
            if typ in ('lecture','sport') and l>=1:continue
            if typ=='gym' and l<len(starts)-1:continue
            if typ=='cloister' and dh<2:continue
            base=z+min(.986,dh*.247)
            head=min(Z-.492,z+min(2.78,dh*.79))
            if modern:
                base=z+min(.879,dh*.232);head=Z-min(.819,dh*.194)
                if typ in ('atrium','vestibule','link','clifton','nano'):base=z+.149;head=Z-.223
                if typ=='gym':base=Z-1.62
                if typ in ('chem','biomed','lab'):head=Z-.515
                if typ=='senate' and l==len(starts)-1:head=Z-.497
            if typ in GOTHIC:
                head=Z-min(.981,.187*dh)
                if typ in ('chapel','belfry'):head-=.81
                if l==0:base+=.194
            if typ=='fort':
                head=min(Z-.639,z+2.98)
                if l==len(starts)-1:head-=.709
            if typ=='arcade' and l==1:head-=.257
            clearheight=head-base
            if base<=firstZ+.017 or clearheight<.58:continue
            skin(0,w,firstZ,base,c.wall)
            prev=0.
            for k0 in range(n):
                x=pad+(k0+.5)*pitch
                gg=g0+(g1-g0)*x/w
                if k0==door_ix and l==closest:continue
                if gg>head-.722 and typ!='link':continue
                width=min(1.46,pitch*.45) if not modern else pitch*.857
                if typ in GOTHIC:width=min(3.12,pitch*.683)
                if typ=='chapel':width=min(2.91,pitch*.578)
                if typ in ('fort','arcade','physics','tower','villa','arts','browns'):width=min(2.14,pitch*.612)
                if typ in ('extension','pavilion','life','nano','clifton','synthetic','link','atrium','vestibule','infill'):width=pitch-.152
                if typ in ('sport','lecture'):width=pitch-.21
                if typ=='frytower':width=min(3.12,pitch*.565)
                if typ=='belfry':width=min(1.11,pitch*.624)
                if typ=='parking':width=pitch-.221
                if typ=='chem':width=pitch*.733
                if typ=='senate':width=pitch-.404
                if typ in ('engineering','queenwest','biomed'):width=pitch-.61
                if width<.45:continue
                # Leave some secondary returns blank where masonry meets
                # the lower eaves of the adjoining house.
                if not detailed and not court and rank<-100 and typ not in MODERN and n<3 and w<3.68:continue
                skin(prev,x-width/2,base,head,c.wall)
                accent=detailed and l==1 and dh>2.88
                window_bay(x,width,base,head,c,r,l,detailed,accent,modern)
                prev=x+width/2
            skin(prev,w,base,head,c.wall)
            if l>0 and z>firstZ+.043:
                if typ in ('engineering','queenwest','senate','fort','regency','clifton','physics','tower','arcade','browns') or typ in GOTHIC:
                    bar(w/2,-.035,z-.086,w+.061,.195,.187,c.stone)
                    if typ in ('regency','arcade','fort','fry','geog','gothic'):bar(w/2,-.074,z-.016,w+.083,.235,.073,coping)
                    if typ=='queenwest':bar(w/2,-.034,z+.164,w,.128,.539,c.stone)
                elif typ in ('extension','pavilion','ada','nano','synthetic','clifton','chemhigh'):
                    bar(w/2,-.03,z,w,.117,.093,iron)
            firstZ=head
        skin(0,w,firstZ,eave,c.wall)
        if door_ix>=0:
            center=pad+(door_ix+.5)*pitch
            doorway(center,pitch*.861,doorsill,min(eave,starts[closest]+spacing),c,r,bool(main==2))
        if typ in ('extension','pavilion','ada','senate','biomed','chemhigh','life','clifton','nano','gym','office','synthetic','queenwest','engineering') and w>2.1:
            columncolour=deco if typ in ('extension','pavilion','biomed','clifton','queenwest','engineering') else c.wall
            for j0 in range(n+1):
                x=pad+pitch*j0;z=max(g0+(g1-g0)*x/w-.179,bottom)
                if typ=='senate' and j0 in (0,n) and pad>1.:continue
                b0=.118 if typ in ('life','synthetic','clifton','nano') else .279 if typ in ('extension','senate','biomed') else .184
                if eave-z>.68:bar(x,-.054,(z+eave)/2,b0,.196,eave-z,columncolour)
        if typ in GOTHIC and w>=3.69:
            for x in ([.191,w-.191] if w<6.4 else [pad+j*pitch for j in range(n+1)]):
                z=max(g0+(g1-g0)*x/w-.219,bottom)
                if eave>z+2.:
                    bar(x,-.151,(z+eave)*.5,.426,.426,eave-z,c.wall)
                    for k0 in starts:
                        if k0>z:bar(x,-.126,k0+.151,.452,.539,.216,c.stone)
                    bar(x,-.163,eave-.324,.513,.58,.288,c.stone)
        if typ=='sport':
            bar(w/2,-.557,eave-5.69,w,1.26,10.56,strap)
            for u in np.arange(.22,w-.19,.218):bar(u,-1.202,eave-5.54,.064,.131,10.37,lead)
        if typ=='balcony' and w>2.65:
            for z in starts[1:]:
                box(w/2,-.454,z,w,.975,.214,strap)
                railing(.031,w-.031,-.91,z,z,.94)
                for x in np.arange(.22,w,.0+2.62):cyl(x,-.903,z+1.54,.048,3.22,iron,8)
        # Skirting is tied to actual pavement, stepping at changes of grade.
        if covered<min(g0,g1) and vault<0 and not shopfront and typ!='link':
            t=max(1,ceil(abs(g1-g0)/.36))
            for j0 in range(t):
                x=w*(j0+.5)/t;grade=g0+(g1-g0)*x/w
                zz=min(eave-.14,grade+.256)
                if eave-zz>0 and (door_ix<0 or abs(x-pad-(door_ix+.5)*pitch)>w/t*.5+.85):
                    bar(x,-.024,zz-.251,w/t,.129,.502,basecourse if typ not in MODERN else stain)
                    bar(x,-.043,zz,w/t,.161,.057,coping)
        edge_styles(w,typ,c,g,eave,covered,primary)
        if not modern and w>3.56 and covered<g and vault<0 and r.random()<.65:
            pipe(w-.173,g1-.062,eave-.308,material=strap)
