"""Fry, the return at Woodland Road and the geography court.
Window and pier counts use the OSM jogs resolved against site views.
Parts, not full plots, sit on different basement and landing levels.
"""
from campus_masonry import *
from north_course import route
from north_street import TOWN
from north_gardens import branch,leaves,fallen
import kit

def vent(x,y,z,w,h):
    bar(x,y,z,w,.045,h,strap)
    for u in np.arange(-.42*w,.44*w,.052):bar(x+u,y-.036,z,.012,.031,h,brown)
    for v in np.arange(-.375*h,.41*h,.054):bar(x,y-.039,z+v,w,.018,.012,sill)

def stained_panel(x,w,z,h,r,y=-.099):
    # Pale parapet above a basement window darkens in the runoff line.
    with frame(x,y,z):
        stone0=m('Fry / damp spandrel '+str(z),'C0A177','stone.fry' if z<69 else 'stone.fry.north')
        bar(0,0,h*.5,w,.181,h,stone0)
        bar(0,-.092,.031,w,.025,.061,r.choice(soot))
        for j in range(4):
            u=(j-1.5)*w*.238
            box(u,-.112,h*.5,.043,.058,h,stone0)
        vent(0,-.203,h*.573,min(w*.181,.492),.361)

def splay(w,z,e,r,k):
    # No repeated stock Gothic windows at the octagonal re-entrant bay.
    centre=k==29
    skin(0,w,z,e,jointer)
    rubble_strip(r,0,w,0,z,e)
    n=3 if centre else 1
    for a,b,style in [(62.66,66.641,1),(68.196,71.315,2)]:
        stone_lights(w*.5,-.036,w-.344,a,b,n,r,style,.501,True)
    for t in (62.294,71.547,72.639):
        course(w*.5,-.137,t,w+.073,.337,.19,sill)
    for xx in (.135,w-.139):
        blocks(xx,-.046,z,72.227,1 if xx<w*.5 else -1,brown,.269)
        tooth(xx,-.104,71.439,.482)
    if centre:
        for t in (62.063,67.215):vent(w*.5,-.065,t,.282,.183)
        for k in range(3):
            xx=w*.5+(k-1)*.366
            bar(xx,-.137,72.119,.343,.16,.751,brown)
            for v in (-.178,.005,.183):
                bar(xx,-.234,72.123+v,.171,.035,.166,strap)
                cusp(xx,-.275,72.121+v,.071,.019,sill)
        course(w*.5,-.166,72.621,1.247,.341,.14)
    crown(w*.5,-.083,e-.187,w,.398,r,1.201)

def woodland(k,w,z,e,r):
    if k in (28,29,30):return splay(w,z,e,r,k)
    skin(0,w,z,e,jointer)
    if k in (7,11,15,19,24,37):
        span=w-.475;columns=3
        if k in (24,37):span-=.258
        rubble_strip(r,0,w,0,z,e,'red',.201)
        if k in (7,11,15,19):
            if k in (7,11,15):
                stone_lights(w*.5,-.043,span,58.353,60.947,3,r,0,.562,True)
            # Vertically coupled windows. Solid damp panel on the lintel.
            stone_lights(w*.5,-.07,span,61.415,64.188,columns,r,0,.52,True)
            stained_panel(w*.5,span+.104,64.323,1.843,r)
            stone_lights(w*.5,-.069,span,66.438,71.25,columns,r,2,.623,True)
            for t in (61.181,66.277,71.693):course(w*.5,-.09,t,w+.062,.268,.177,sill)
        else:
            for j,(a,b) in enumerate([(62.529,66.533),(67.583,71.414)]):
                stone_lights(w*.5,-.073,span,a,b,columns,r,1 if j==0 else 2,.557,True)
        crown(w*.5,-.163,e-.237,w,.498,r,1.346)
        if k in (19,11):rainpipe(.114,-.294,z+.21,e-.347,r,True,hoppers=(66.264,))
    elif k in (9,13,17,21,26,33):
        rubble_strip(r,0,w,0,z,e,'red',.194)
        for zz in (61.148,61.42,66.241,71.66,73.515,e-.161):
            course(w*.5,-.12,zz,w+.102,.388,.147,r.choice(ash))
        if k in (13,17,21,33):
            tooth(w*.5,-.241,71.592,.641)
            bar(w*.5,-.23,71.224,w*.415,.161,.422,r.choice(soot))
    elif k in (27,31):
        rubble_strip(r,0,w,0,z,e)
        for u,t in ((62.65,66.574),(68.271,71.224)):
            stone_lights(w*.5,-.07,w-.272,u,t,1,r,1,.634,True)
        crown(w*.5,-.089,e-.157,w,.374,r,1.219)
    else:
        if w>1.:rubble_strip(r,0,w,0,z,e)
        for t in (61.117,66.248,71.633,e-.191):
            if t>z:course(w*.5,-.076,t,w+.043,.229,.11)

def north(k,w,z,e,r):
    # Quiet post-fire elevation. The top floor is faced in buff ashlar.
    skin(0,w,z,e,jointer)
    if k in (27,31,35,36,37,38,39,40,44,48,52,56,60):
        if w<2:return
        n=2 if w>5.15 else 1
        for a,b in [(z,65.932),(68.99,70.286),(73.287,74.255)]:
            if b>a:rubble_strip(r,0,w,0,a,b)
        bar(w/2,-.029,76.254,w,.123,4.236,ash[1])
        pitch=w/n
        for j in range(n):
            X=(j+.5)*pitch
            for sign in (-1,1):
                a0=X+sign*(pitch*.5-.164)
                rubble_strip(r,a0-.166,a0+.166,0,65.461,74.24)
            for l,(a,b) in enumerate([(65.799,69.204),(70.478,73.571),(74.993,77.251)]):
                span=min(3.296,pitch-.653)
                cols=2 if span<2.102 else 3 if span<3.007 else 4
                if k==40 and l==1:span=1.728;cols=2
                if k==40 and l==0:span=2.17;cols=3
                stone_lights(X,-.047,span,a,b,cols,r,0,.699 if l<2 else 0)
                if l<2:vent(X,-.049,a-.457,.158,.092)
            if z<63.841:stone_lights(X,-.087,pitch-.759,63.113,64.917,3,r,0,.588,True)
        if k in (38,40,44,52,60,35):
            rainpipe(.138,-.327,z+.081,e-.238,r,True,hoppers=(69.392,74.364))
    else:
        if w>.401:rubble_strip(r,0,w,0,z,74.131)
        bar(w*.5,-.034,76.241,w,.105,4.391,r.choice(ash))
    for t in [65.242,69.735,74.274,74.473,78.238]:
        if t>z:course(w*.5,-.08,t,w+.046,.241,.119,sill if t<75 else light)

def flank(k,w,z,e,r):
    # Long north wing near the side entrance. The middle storey has four
    # tall round heads. Only the topmost level has cusped trefoils.
    skin(0,w,z,e,jointer)
    if k in (57,61,65,71,75,79,83):
        for a,b in [(z,63.708),(66.638,67.932),(71.154,72.15),(74.756,75.641)]:
            if b>a:rubble_strip(r,.01,w-.01,0,a,b)
        for x in (.137,w-.137):
            rubble_strip(r,x-.136,x+.136,0,z,e)
        for a,b,style,grid in [(63.513,66.637,0,True),(67.758,71.228,1,False),(72.397,74.984,2,False)]:
            stone_lights(w*.5,-.056,w-.369,a,b,4 if w>3.48 else 3,r,style,.578,grid)
            if a>72:continue
            for j in range(13):
                X=(j+.5)*w/13.
                with frame(X,-.057,b+.338-.134*(j/6-1)**2,0,(j/6-1)*.384):
                    bar(0,0,0,w/13-.009,.086,.382,r.choice(stonework))
            vent(w*.5,-.142,b+.341,.319,.225)
        if k in (57,65,79):rainpipe(.052,-.263,z+.112,e-.117,r,True,hoppers=(66.883,71.781))
        crown(w*.5,-.059,e-.218,w,.493,r,1.11)
    elif k in (47,48,50,54):
        rubble_strip(r,0,w,.003,z,e)
        n=3 if w>4.3 else 1
        for j in range(n):
            x=(j+.5)*w/n
            for level,(a,b) in enumerate([(63.533,66.776),(67.833,71.124),(72.418,74.946)]):
                if k==50 and j==1 and level==0:
                    bar(x,-.021,64.474,1.388,.153,2.829,strap)
                    bar(x,-.136,64.138,1.237,.101,2.097,edge)
                    box(x,-.212,64.111,.416,.07,.043,chrome)
                    stone_lights(x,-.041,1.225,65.548,66.711,2,r,1,0)
                    continue
                stone_lights(x,-.061,w/n-.499,a,b,2 if w/n>1.58 else 1,r,2 if level==2 else 1,.54,level>0)
                if level==1:stained_panel(x,w/n-.536,71.29,.955,r)
            if w>4.3:
                for t in (-1.,1.):
                    X=x+t*.5*w/n
                    bar(X,-.341,68.921,.491,.829,11.93,rust)
                    rubble_strip(r,X-.244,X+.244,-.756,63.336,74.969)
                    for h in (63.432,66.932,71.927,74.886):course(X,-.431,h,.54,.911,.116,sill)
    elif k in (55,59,63,69,73,77,81):
        rubble_strip(r,0,w,0,z,e)
        tooth(w*.5,-.174,e-.631,.814)
    else:skin(0,w,z,e,rust,-.003)
    for t in (63.235,67.392,71.937,75.442):
        course(w*.5,-.076,t,w+.017,.244,.145,sill)

def court(i,k,w,z,e,r):
    # Sills break where the court steps back. Relief bands alternate with
    # plain spandrels across the inner geography wall.
    skin(0,w,z,e,jointer)
    east=i==757461945
    n=1 if w<5.47 else 2 if w>7.55 else 1
    if w<1.521:
        rubble_strip(r,0,w,0,z,e)
        for t in (64.283,68.409,72.449,e-.241):course(w/2,-.043,t,w+.048,.284,.237,sill)
        if w>.499:rainpipe(w/2,-.256,z+.1,e-.186,r,True,hoppers=(68.402,))
        return
    x=.5*w;stonewidth=w/n-.661
    levels=[(62.143,63.995),(65.162,68.113),(69.339,72.173),(73.451,76.226)] if east else [(62.94,66.234),(67.803,70.573),(72.013,75.119)]
    ornament=east and k in (16,20)
    for j in range(n):
        X=(j+.5)*w/n
        for sign in (-1,1):
            u=X+sign*(w/n-.337)*.5
            bar(u,-.051,(z+e)/2,.338,.183,e-z,rust)
            blocks(u+sign*.166,-.097,z,e,-sign,light,.304)
        b=z
        for level,(lo,hi) in enumerate(levels):
            if lo>b+.029:rubble_strip(r,X-w/n*.5+.15,X+w/n*.5-.15,0,b,lo)
            nn=max(1,min(6,round(stonewidth/.975)))
            stone_lights(X,-.082,stonewidth,lo,hi,nn,r,2 if level>0 else 1,.595,level==0)
            if ornament and level<3:
                band=hi+.652
                bar(X,-.074,band,w/n-.306,.157,.757,chalkstone)
                t=max(3,round((w-.548)/.674))
                for h in range(t):
                    xx=X+(h+.5-t*.5)*(w-.522)/t
                    bar(xx,-.156,band,.53,.174,.571,sill)
                    cusp(xx,-.243,band,.196,.038,brown)
                    sphere(xx,-.266,band,.077,.079,.085,light,9,4)
            elif level>0 and level!=len(levels)-1:vent(X,-.115,hi+.614,.347,.142)
            b=hi
    for lo,hi in levels:
        course(x,-.086,lo-.243,w+.058,.325,.192,brown)
        course(x,-.084,hi+.212,w+.066,.327,.182,sill)
    if w>3.41 and not ornament:rainpipe(w-.159,-.293,z,e-.257,r,True,hoppers=(68.548,72.714))
    crown(x,-.084,e-.282,w,.411,r,.963)
    if ornament:
        for t in (.239,w-.233):tooth(t,-.229,e-.806,1.)

def handles(i,j,k,w,z,e):
    if i==784449668:
        fun=None
        if j==6 and k>=7:fun=woodland
        if j==4 and 27<=k<=60:fun=north
        if j==7 and 46<=k<=83:fun=flank
        if fun:
            fun(k,w,z,e,Random(i+256*j+k))
            return True
    if (i==757461945 and j==1 and k>=14) or (i==784449668 and j==7 and 24<=k<=40):
        court(i,k,w,z,e,Random(i+231*j+k))
        return True
    return False
