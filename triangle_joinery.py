"""Street-level joinery, thresholds and upper sashes for the Triangle.
XY is local to a surveyed wall with the exterior facing -Y. Z is AOD.
"""
from north_fabric import *
from north_street import floor_z
import kit
chalk=m('Triangle / chalk lettering','F4F0E6','paint')
coffee=m('Triangle / black shop','272728','paint')
carbon=m('Triangle / rain streaked black','282929','iron')
drab=m('Triangle / wet plinth','585757','concrete')
bronze=m('Triangle / mullion','695239','metal')
bird=m('Triangle / smoke and rain','706659','stone.soiled')
silk=colours('Triangle / curtain','ABA393 989184 C6C7BB D8D3C6 C1B8A5 91857B C3B8A3','fabric')
darkpanes=colours('Triangle / shop panes','303238 282B2C 2D3434 383937 353633 2E3030','window')
pallet=colours('Triangle / groceries','A34332 7F8335 C9AE64 C1A475 692A34 405529 305050 AE722D','matte')
golden=m('Triangle / ochre paint','CE9132','paint')
wrought=m('Triangle / black cable','262625','rubber')
dry=m('Triangle / fresh paint','DDDAD3','render')
fiber=m('Triangle / washed plaster','BFB5A5','render')
mercury=m('Triangle / sill rain','948979','stone.coping')
def here(x,y=-.238):
    a,b,_=kit._stack[-1]@Vector((x,y,0))
    return floor_z(a,b)
def strand(coords,rad=.012,shade=wrought):
    for p,q in zip(coords,coords[1:]):
        if dist(p,q)>.001:beam(p,q,rad,shade,5)
def drape(a,b,z,Z,y,r,sag=.127,count=1):
    n=max(3,round((b-a)/.374))
    for j in range(count):
        h=j*.028
        s=sag*r.uniform(.67,1.31)
        v=[(a+(b-a)*t,y-.025*sin(pi*t)-h,z+h+(Z-z)*t-s*4*t*(1.-t))for t in np.linspace(0,1,n+1)]
        strand(v,.009 if j else .014)
    for x,H in [(a,z),(b,Z)]:
        box(x,y*.5,H,.041,abs(y)+.033,.097,iron)
        box(x,y,H,.052,.055,.066,strap)

def sill(x,w,z,stone):
    bar(x,-.061,z-.094,w+.304,.326,.173,stone)
    bar(x,-.122,z-.009,w+.343,.281,.052,stone)
    bar(x,-.189,z-.183,w+.213,.032,.019,mercury)
    for s in (-1.,1.):
        xx=x+s*(w*.5+.041)
        bar(xx,-.039,z-.205,.162,.185,.139,stone)
        bar(xx,-.027,z-.295,.094,.123,.064,stone)
def sash(x,w,z,Z,r,stone=alabaster,style='stool',panels=1,rows=1,shade=False,reveal=.219,frame0=white):
    a=x-w*.5;b=a+w;H=Z-z
    metal=frame0
    gt=r.choice(pane[:8]);d=reveal
    recess(x,w,z,Z,d,stone,gt)
    if shade or r.random()<.249:
        fall=(shade if isinstance(shade,float) else r.choice((.213,.214,.32,.61,.898,.954)))
        panel=r.choice(silk)
        skin(a+.019,b-.018,Z-H*fall,Z-.01,panel,d-.007)
        bar(x,d-.017,Z-H*fall,w-.057,.014,.027,lead)
        if fall>.65 and r.random()<.6:
            for t in np.arange(Z-H*fall+.028,Z-.05,.037):
                bar(x,d-.012,t,w-.073,.011,.006,bone)
    split=z+H*.498
    for k,(low,high) in enumerate([(z,split+.027),(split-.017,Z)]):
        y=d-(.091 if k else .052)
        upper_lights(x,y,low,high,w,panels,metal,.025)
        for j in range(1,rows):
            bar(x,y-.014,low+j*(high-low)/rows,w,.032,.022,metal)
        for X in (a+.026,b-.026):bar(X,y,(low+high)*.5,.056,.074,high-low,metal)
    for X in (a+.014,b-.014):bar(X,d-.116,(z+Z)/2,.036,.101,H,metal)
    if style=='bare':return
    if style=='brick':
        face([(a-.063,-.021,Z),(b+.063,-.021,Z),(b+.274,-.021,Z+.277),(a-.274,-.021,Z+.277)],stone)
        for t in (-.382,-.134,.134,.382):
            beam((x+(w+.114)*t,-.027,Z),(x+(w+.549)*t,-.027,Z+.269),.005,mercury,5)
        bar(x,-.049,z-.09,w+.212,.219,.154,stone)
        bar(x,-.086,z-.037,w+.243,.223,.063,stone)
        return
    sill(x,w,z,stone)
    if style=='stool':return
    for X in (a-.083,b+.083):
        bar(X,-.036,(z+Z)/2,.166,.122,H+.093,stone)
        bar(X,-.088,(z+Z)/2,.103,.041,H,stone)
    bar(x,-.043,Z+.124,w+.339,.191,.267,stone)
    bar(x,-.104,Z+.266,w+.581,.264,.107,stone)
    bar(x,-.136,Z+.326,w+.642,.281,.038,coping)
    if style=='pediment':pediment(x,-.126,Z+.362,w+.603,.32,stone)

def floors(w,z,e,n,levels,r,body,stone,style='dressed',columns=1,rows=1,wide=.471,margin=.132,blinds=()):
    spacing=(e-z-.202)/levels
    pitch=(w-2*margin)/n
    for j in range(levels):
        low=z+spacing*j
        high=low+spacing
        sl=low+min(.847,spacing*(.217 if j==0 else .236))
        Z=high-min(.716,spacing*(.172 if j==0 else .208))
        if j==levels-1:Z-=.193
        skin(0,w,low,sl,body)
        skin(0,w,Z,high,body)
        prev=0.
        for i in range(n):
            x=margin+(i+.5)*pitch
            width=min(1.824,pitch*wide)
            skin(prev,x-width*.5,sl,Z,body)
            sash(x,width,sl,Z,r,stone,style if j==0 or style!='pediment' else 'dressed',columns,rows,
                 blinds[(j*n+i)%len(blinds)] if blinds else False)
            prev=x+width*.5
        skin(prev,w,sl,Z,body)
        if j and style not in ('brick','stool'):
            bar(w*.5,-.041,low-.017,w,.142,.087,stone)
    skin(0,w,e-.202,e,body)
    for Z,Y,d,h,material in ((e-.242,-.072,.236,.203,stone),(e-.089,-.145,.39,.126,stone),(e-.023,-.191,.509,.061,coping)):
        bar(w*.5,Y,Z,w+.032,d,h,material)
    if style=='pediment':dentils(w,-.111,e-.394,stone,.31,.178,.117)

def menu(x,y,z,w,h,r,light=False):
    """Small changeable boards and clipped notices, stopping short of invented small print."""
    b=paper if light else iron
    k=coffee if light else chalk
    box(x,y,z,w,.02,h,b)
    bar(x,y-.013,z+h*.31,w*.678,.009,h*.078,r.choice(pallet))
    for i in range(6):
        u=w*r.uniform(.356,.631)
        bar(x-w*.377+u*.5,y-.015,z+h*(.127-.074*i),u,.008,h*.018,k)
        bar(x+w*.291,y-.015,z+h*(.127-.074*i),w*.11,.008,h*.023,k)
    for j in (-1.,1.):box(x+w*j*.454,y-.013,z+h*.425,.023,.016,.023,brass)

def frame_fill(a,b,z,Z,sp,paint,r,panels=1,trans=.316,door=False,mun=0,handles=False):
    # Back of the opening, a kick plate & drip rail are separate battens.
    w=b-a;x=(a+b)/2;h=Z-z;y=sp-.061
    recess(x,w,z,Z,sp,paint,r.choice(darkpanes))
    for j in range(panels+1):
        X=a+.034+(w-.068)*j/panels
        bar(X,y,z+.5*h,.072,.131,h,paint)
    for zz in (z+.061,Z-.033):bar(x,y,zz,w,.119,.083,paint)
    if .14<trans<h*.7:
        bar(x,y,Z-trans,w,.126,.064,paint)
        if mun:
            for j in range(1,mun):
                X=a+w*j/mun
                bar(X,y-.019,Z-trans/2,.025,.043,trans,paint)
    if door:
        bar(x,y,z+.132,w,.106,.131,paint)
        bar(x,y-.067,z+.128,w-.117,.046,.097,silver if paint!=iron else zincdark)
        for j in ([-1,1]if panels==2 else [-1]):
            X=x+j*(.093 if panels==2 else w*.364)
            metal=brass if handles else chrome
            for h0 in (.818,1.231):bar(X,y-.098,z+h0,.025,.127,.026,metal)
            cyl(X,y-.153,z+1.022,.017,.461,metal,9)
        if r.random()>.631:
            menu(x+w*.211,y-.018,z+1.389,.164,.196,r,True)
    else:
        bar(x,-.052,z-.034,w+.065,.228,.108,paint)
        bar(x,-.106,z+.021,w+.073,.175,.037,paint)

def door(a,b,base,Z,paint,r,rise=.078,panels=1,sp=.387,top=.291,handles=False):
    x=(a+b)*.5;w=b-a
    d1=here(a+.02,-.132);d2=here(b-.02,-.132)
    t=max(d1,d2)+rise
    if Z-t<1.843: t=max(d1,d2)+.029
    skin(a,b,base,t,drab)
    frame_fill(a,b,t,Z,sp,paint,r,panels,top,True,handles=handles)
    height=t-min(d1,d2)
    n=max(1,ceil((t-.5*(d1+d2))/.183))
    run=(n-1)*.304+(.174 if rise>.147 else .096)
    for j in range(n):
        Y=-run+j*.304
        depth=sp+.021-Y if j==n-1 else .304
        low=here(x,Y)-.159
        high=t-(n-1-j)*height/n
        box(x,Y+depth*.5,(high+low)/2,w+.021,depth+.003,high-low,tread)
        box(x,Y-.007,high-.019,w+.031,.041,.041,coping)
    return t

def shopfront(w,bottom,head,paint,r,parts,*,plinth=None,ledge=.624,trans=.342,rise=.077,recess0=.327,stone=basecourse,handles=False):
    """Bay weights, then W=display, D=single door, T=double, X=solid, V=screen."""
    widths=[p[0]for p in parts]
    scale=(w-.176)/sum(widths)
    x=.088;result=[]
    for frac,form in parts:
        pitch=frac*scale;a=x+.063;b=x+pitch-.063
        X=(a+b)/2;W=b-a
        side=here(x)
        skin(x,a,bottom,head,paint)
        skin(b,x+pitch,bottom,head,paint)
        bar(x,-.053,(bottom+head)/2,.135,.212,head-bottom,paint)
        bar(x,-.096,head-.136,.167,.231,.183,paint)
        bar(x,-.067,(side+head)/2,.067,.207,head-side+.175,paint)
        if form in ('D','T'):
            H=door(a,b,bottom,head,paint,r,rise,2 if form=='T' else 1,recess0,trans,handles)
        elif form=='X':
            H=here(X)
            skin(a,b,bottom,head,stone)
        else:
            H=max(here(a),here(b))+.251 if plinth is None else plinth
            if plinth is None:H=max(H,here(w/2)+ledge)
            skin(a,b,bottom,H,paint if form!='S' else stone)
            bar(X,-.049,H-.142,W,.152,.195,paint)
            if H-here(X)>.377:
                bar(X,-.036,(bottom+min(H-.216,here(X)+.267))/2,W,.116,min(H-.216,here(X)+.267)-bottom,stone)
            count=1 if len(form)==1 else int(form[1:])
            frame_fill(a,b,H,head,.182,paint,r,count,trans,mun=2*count if form.startswith('W') else 0)
            if form=='V':
                menu(X,.093,H+.62,.432,.671,r)
        result.append((X,W,H))
        x+=pitch
    for X in (.039,w-.039):
        bar(X,-.066,(bottom+head)/2,.123,.206,head-bottom,paint)
    bar(w-.087,-.077,(bottom+head)/2,.113,.168,head-bottom,paint)
    return result

def board(x,w,z,Z,tint,letters=None,ink=chalk,typeface='Sans',size=.476,depth=.29):
    h=Z-z
    bar(x,-depth*.459,(z+Z)/2,w,depth,h,tint)
    for t in (z+.01,Z-.012):bar(x,-depth*.639,t,w+.027,depth*.876,.071,tint)
    bar(x,-depth*.669,Z+.027,w+.062,depth*.973,.031,lead)
    if letters:label(letters,x,-depth-.008,z+h*.509,size,ink,max_width=w*.919,font=typeface)
def disc(x,z,radius,paint,mat0,letters=''):
    for dz in (0,.231):
        box(x,-.131,z+radius+dz+.057,.067,.291,.075,iron)
    strand([(x,-.251,z+radius+.048),(x,-1.036,z+radius+.048)],.023)
    strand([(x,-.151,z+radius+.31),(x,-.681,z+radius+.056)],.019)
    for s in (-1,1):
        with frame(x,-.658,z,s*pi/2):
            beam((0,0,0),(0,-.041,0),radius,mat0,32)
            beam((0,-.041,0),(0,-.052,0),radius-.031,paint,32)
            if letters:label(letters,0,-.064,0,radius*.411,mat0,max_width=radius*1.627,font='Roman')
    for y in (-.769,-.552):cyl(x,y,z+radius+.016,.02,.161,iron,7)
def flex(x,z,length,colour):
    box(x,-.113,z,.113,.277,.142,iron)
    strand([(x,-.19,z),(x,-length+.11,z+.053),(x,-length,z-.029),(x,-length,z-.091)],.024,colour)
    cyl(x,-length,z-.131,.129,.102,colour,12,.063)
    cyl(x,-length,z-.189,.108,.016,paper,12)
