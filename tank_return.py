"""Laboratory facing Cantocks Steps, Queen's Building part 19.
The 80.4 m deck steps up at the north turret. The open lights over the
garden are taller and narrower than the strip windows elsewhere.
"""
from tank_landing import *
from walk_queens import common,pressed,cream,weather
from north_cap import monitor
from math import ceil
SHOP=Edge((-131.927,271.092),(-153.929,294.463))
ASH=80.414
TALL=82.694
PASS=70.986
THRESHOLD=69.292
upright=m('Cantocks / old bronze','776A52','metal')
framegold=m('Cantocks / old ash','938672','metal')
charcoal=m('Cantocks / fibre','413E36','paint')
soiled=colours('Cantocks / chimneys','785744 735447 644738 6A5142 71523D','brick.walk')
bottom=colours('Cantocks / skirt','554739 685747 534836 604A3A 51412F','stone.tread')
SILLS=((66.193,3.344),(71.372,3.126),(75.583,3.357))
def roof(q):
    return dict(q,profile=('engineering',ASH-.091,ASH,'flat',69.98),
                roof=[[(x,y,ASH)for x,y,t in tri]for tri in q['roof']])
def coping_range(a,b,h):
    if b-a<.029:return
    box((a+b)*.5,.116,h+.125,b-a+.025,.266,.326,common[2])
    box((a+b)*.5,.109,h+.283,b-a+.052,.364,.052,cream[1])
    bar((a+b)*.5,-.069,h+.262,b-a+.03,.076,.051,lead)
def head(q):
    r=Random(6597)
    # One raised, rectangular machine room. Its corners inherit the
    # narrow return 15 and the small gutter over wall 0.
    f=q['walls']
    p=lambda j:tuple(f[j][:2])
    cap=[p(16),p(0),Edge(p(0),p(1)).point(5.81,0),CANT.point(6.94,15.12),p(15)]
    face([(*xy,TALL)for xy in cap],felt[1])
    for j,(a,b) in enumerate(zip(cap,cap[1:]+cap[:1])):
        e=Edge(a,b)
        with frame(*e.place()):
            skin(0,e.w,ASH,TALL,common[2])
            coping_range(0,e.w,TALL)
            if j==0:
                bar(e.w*.5,-.023,81.984,e.w-.71,.21,.284,cream[1])
                for x in (.76,e.w-.76):
                    bar(x,-.091,80.816,.91,.215,.857,iron)
                    for i in range(8):bar(x,-.192,80.481+i*.093,.883,.107,.041,lead)
    for k,g in enumerate(f):
        if k in (15,16):continue
        edge=Edge(g[:2],g[2:4])
        with frame(*edge.place()):coping_range(5.826 if k==0 else 0.,edge.w,ASH)
    # The row of modest ridge vents is visible across both wings.
    with frame(*SHOP.place()):
        for j,x in enumerate((4.132,8.584,13.919,19.179,25.081)):
            with frame(x,5.682,ASH):monitor(3.583,2.579,1.302,r)
        for a in (8.979,22.862):
            with frame(a,8.68,ASH):plant(1.27,1.58,1.218,r)
def window(a,b,z,h,r,which):
    w=b-a;x=(a+b)*.5
    # Fine bronze mullions are set behind distinct pale reveals.
    reveal=.261 if which!=0 else .212
    recess(x,w,z,z+h,reveal,washed[3],r.choice(cool))
    bar(x,reveal-.056,z+h*.5,w-.041,.087,h-.047,r.choice(cool))
    if r.random()<.288:
        stop=z+h*r.uniform(.41,.95)
        bar(x,reveal-.117,(stop+z+h)/2,w-.083,.046,z+h-stop,r.choice(drape))
        bar(x,reveal-.143,stop,w-.089,.027,.041,flashing)
    for k,u in enumerate((a+.029,x,b-.029)):
        box(u,.087,z+h*.5,.051 if k==1 else .071,.152,h+.018,framegold)
        bar(u,-.002,z+h*.5,.019,.039,h,upright)
    for factor in (0.,.251,.554,.832,1.):
        bar(x,.087,z+h*factor,w,.177,.064 if factor in (0.,1.)else .042,framegold)
        bar(x,-.014,z+h*factor,w,.041,.027,upright)
    if r.random()<.148:
        x0=x+(w*.23)*r.choice((-1,1))
        bar(x0,-.072,z+h*.69,.276,.294,.286,lead)
        beam((x0,-.188,z+h*.69),(x0,-.309,z+h*.69),.12,tarnished,14)
    box(x,-.061,z-.061,w+.327,.387,.131,r.choice(cream))
    box(x,-.217,z-.041,w+.353,.127,.079,washed[0])
    for u in (a-.079,b+.071):
        bar(u,-.032,z+h*.5,.153,.094,h+.039,cream[1])
        for k in range(1,6):
            bar(u,-.083,z+h*k/6,.156,.016,.009,washed[3])
        runnels(r,u,-.002,z-.129,.131,r.uniform(.19,.667),soiled,6)
def layout(k,w,z,e,r):
    n={12:6,13:11,14:2,15:1,16:2}[k]
    pitch=(w-.578)/n
    for row,(low,h) in enumerate(SILLS):
        start=z if row==0 else sum(SILLS[row-1])
        if row==0 and k not in (12,13):continue
        if row==1 and k not in (12,13):start=z
        if start>low:continue
        if row==2:
            dressed(0,w,start,low,r,cream,.43,1.28)
            bar(w/2,-.031,start+.262,w+.011,.184,.137,cream[1])
            bar(w/2,-.091,start+.291,w+.052,.231,.04,weather)
        else:
            if row==1 and k==13:
                center=.289+10.5*pitch
                skin(0,w,start,PASS,common[3]);skin(0,center-.843,PASS,low,common[3]);skin(center+.843,w,PASS,low,common[3])
            else:skin(0,w,start,low,common[3])
            if row==0:skin(0,w,start,65.81,bottom[3],-.011)
            if row==1:
                bar(w*.5,-.038,low-.518,w,.135,.194,pressed[1])
        for j in range(n):
            x=.289+(j+.5)*pitch
            u=.289+j*pitch if j else 0.;v=u+pitch if j else .289+pitch
            if j+1==n:v=w
            if row==0 and k==13 and j>6:
                skin(u,v,low,low+h,common[1]);continue
            wide=1.786 if k==16 else 1.826 if k==15 else 1.428 if k==14 else 1.591 if row==2 else 1.516
            a=x-.5*wide;b=x+.5*wide
            if row==1 and k==13 and j==10:
                # Handed steel exit above the little return flight.
                a=x-.843;b=x+.843
                skin(u,a,low,low+h,common[1]);skin(b,v,low,low+h,common[1])
                steel_exit(x,1.686,PASS,2.487,r,1)
                skin(a,b,PASS+2.487,low+h,common[2])
                bar(x,-.154,PASS+2.726,2.146,.462,.128,lead)
                bar(x,-.411,PASS+2.703,.713,.124,.127,bulb)
                continue
            for l,H in [(u,a),(b,v)]:
                if row==2:dressed(l,H,low,low+h,r,cream,.482,1.17)
                else:skin(l,H,low,low+h,common[3])
            window(a,b,low,h,r,row)
        if row==2:dressed(0,w,low+h,low+h+.406,r,cream,.396,1.191)
        elif row==1:
            bar(w*.5,-.018,low+h+.113,w+.048,.163,.229,cream[2])
            bar(w*.5,-.072,low+h+.238,w+.061,.241,.043,cream[0])
    skin(0,w,79.346,e,common[2])
    for q in np.arange(.134,w,.621):runnels(r,q,-.004,e+.221,.243,r.uniform(.251,.941),soiled,7)
    if k in (12,13):
        for x in [pitch*n*.273+.289,pitch*n*.727+.289]:
            x=.289+round((x-.289)/pitch)*pitch
            zz=floor_z(*SHOP.point(x,.23)) if k==13 else 65.27
            cyl(x,-.153,(zz+e)*.5,.065,e-zz+.181,lead,12)
            for a in np.arange(zz+.392,e,1.322):
                box(x,-.117,a,.034,.247,.064,flashing)
                cyl(x,-.145,a,.079,.056,iron)
            runnels(r,x,-.011,zz+.643,.191,.639,bottom,6)
def upper_stair(r):
    # Short flight to the door on the north end of the eastern return.
    # Leave the 1.66 m path clear at the fork on the opposite side.
    x=26.665
    dx=.286;n=10
    rect(x+n*dx,31.838,-.023,1.362,PASS,1.85,granite[1],common[1])
    with frame(x,0,0,-pi*.5):
        rise=(PASS-69.458)/n
        for j in range(n):
            step(.018,1.386,-(j+1)*dx,-j*dx,69.458+rise*(j+1),r,.33+j*.067,True,True,pecks)
        gooseneck(1.238,0,-n*dx,69.458,PASS,n,cast,True)
    line((x+n*dx+.047,1.269),(31.668,1.269),PASS,PASS,.934,cast)
    line((31.67,1.269),(31.67,.097),PASS,PASS,.934,cast)
def wall(k,w,z,e,r):
    if 12<=k<=16:
        layout(k,w,z,e,r)
        if k==13:upper_stair(r)
        return True
    return False
