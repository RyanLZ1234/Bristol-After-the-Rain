"""One-storey garden lodge on the west drive, OSM 103009763.
The measured wall jogs define the three sides of the bay. The October
2024 southwest view is paired with the April 2016 garden approaches.
"""
from lodge_axis import *
from tyndall_fabric import *
from wood_masonry import clip,stone
from north_street import floor_z
from math import ceil
import kit

plum=colours('Lodge / plum','965E51 8E6251 805345 9A5F51 9D6859 8D6155 99533E 986752 7A534A 77574A','stone.split')
buff=colours('Lodge / limestone','9D826D 947661 A08170 B09177 997F6C AA8C7A B08C77 8F7464 93775D','stone.split')
shale=colours('Lodge / Pennant','786B62 89766C 89756B 79665D 867165 70685F 876B64 948374 857971 917C6B','stone.split')
moist=colours('Lodge / damp beds','654E3D 5E5444 564C40 695745 7C6354 514935 685842 756055','stone.split')
course=colours('Lodge / outcrop','AB9279 B0987F BDA38B 97816A A99276 A78972 AC8C76','stone.ashlar')
join=colours('Lodge / lime','776858 7D6D5E 726558 91816E 776A60 8D7E6F 6F6357 7F7365','stone.coping')
spall=colours('Lodge / calcareous slips','B09173 A28D74 BFA180 C1A87A BE9D71 AD916B C2A276','stone.split')
reveal=colours('Lodge / ochre','BCA57A C2A874 C8AD87 B49972 CAAB7E B49769 B19873','stone.ashlar')
mort=m('Lodge / open bed','605447','stone.soiled')
night=m('Lodge / door','20467D','paint')
night2=m('Lodge / worn indigo','2B5293','paint')
stock=colours('Lodge / sash','DEDACE E6DFD6 D5D3C8 DCD9D2','paint')
umber=m('Lodge / fascia oak','61503D','paint')
shade=m('Lodge / rain goods','353B33','iron')
bed_z=73.113
def joints(x,X,z,Z,r,leadrow=False,y=.002):
    if X-x<.005 or Z-z<.012:return
    width=X-x
    n=max(1,round(width/.771))
    for j in range(n):
        a=x+j*width/n;b=x+(j+1)*width/n
        box((a+b)*.5,y+.083,(z+Z)*.5,b-a-.002,.17,Z-z-.006,r.choice(course))

def rockwall(w,lo,hi,holes,r,datum,deep=.008):
    # One bed continues below the windows. Cut stone cells at the
    # reveal instead of starting a column of stones beside each window.
    # Each module includes its own mortar and a 19 cm wall return.
    h=lo;phase=r.uniform(-6.,8.);k=0
    rows=[(a,b,z,Z)for a,b,z,Z in holes]
    def cut(a,b):
        rim=sorted([lo,hi]+[val for _,_,z,Z in rows for val in (z,Z)if lo<val<hi])
        for l,t in zip(rim,rim[1:]):
            if t-l<.0001:continue
            spans=[(a,b)]
            for u,v,z,Z in rows:
                if l>=Z or t<=z:continue
                spans=[(q,f) for c,C in spans for q,f in [(c,min(u,C)),(max(v,c),C)]if f-q>.0001]
            for c,C in spans:
                bar((c+C)/2,.105,(l+t)/2,C-c,.197,t-l,join[2])
    cut(0.,w)
    def shape(t,z):
        return t,z+.0057*sin(5.104*t+.7*z)+.0034*cos(7.7*z+8.11*t+phase)+.0021*sin(23.093*t-2.344*z)
    while h<hi-.001:
        H=h+r.choice([.161,.183,.194,.213,.237,.257,.277,.298])*.945
        if H>hi-.073:H=hi+.018
        p=P=0.
        while p<w-.0001:
            wide=r.uniform(.205,.438)*r.choice((1.,1.,.78,1.31))
            q=p+wide;Q=q+r.uniform(-.043,.039)
            if max(q,Q)>w-.081:q=Q=w
            tri=[shape(p,h),shape(q,h),shape(Q,H),shape(P,H)]
            p,P=q,Q
            bits=[tri]
            if r.random()<.21:
                mid=(H+h)*.5;bits=[clip(tri,0,1,mid),clip(tri,0,-1,-mid)]
            for a,b,z,Z in rows:
                if Z<h-.019 or z>H+.019 or a>max(q,Q) or b<tri[0][0]-.05:continue
                out=[]
                for path in bits:
                    if len(path)<3:continue
                    band=clip(clip(path,-1.,0.,-a),1.,0.,b)
                    out+= [clip(path,1.,0.,a),clip(path,-1.,0.,-b),
                         clip(band,0.,1.,z),clip(band,0.,-1.,-Z)]
                bits=out
            for path in bits:
                if len(path)<3:continue
                if abs(sum(x*v-u*y for (x,y),(u,v) in zip(path,path[1:]+path[:1])))<.002:continue
                x=sum(u for u,v in path)/len(path)
                z=sum(v for u,v in path)/len(path)
                t=r.random()+.217*sin(phase+x*1.541-z)*cos(.753*x+z)+.103*cos(1.912*x+.659*z)
                table=plum if t<.399 else buff if t<.743 else shale
                if z<datum(x)+.156+r.uniform(-.081,.231) and r.random()<.826:table=moist
                if r.random()<.023:table=spall
                stone(path,.0042,r,r.choice(table),deep*(.434+1.62*r.random()**2))
        h=H;k+=1

def window(x,b,z,Z,r,n=3,projecting=False):
    # Set the two halves in different rebates. The sash bars stop at the
    # meeting rails, so depth reads from the gate or the oblique return.
    height=Z-z
    a=x-b*.5;c=x+b*.5
    arch=r.choice(reveal);s=r.choice(stock)
    pad=.098 if projecting else .146
    for sign in (-1.,1.):
        p=x+sign*(b+pad)*.5
        l=z
        for j in range(3):
            h=height*(j+1)/3+z
            box(p,.027,(h+l)*.5,pad,.135,h-l-.0036,arch if j==0 else r.choice(reveal))
            l=h
        bar(p-sign*(pad/2-.007),-.032,(z+Z)/2,.036,.079,height+.014,arch)
    box(x,.032,Z+.086,b+2*pad+.035,.154,.166,r.choice(reveal))
    bar(x,-.059,Z+.028,b+.041,.042,.044,r.choice(course))
    bar(x,-.056,z-.033,b+pad*2+.056,.231,.093,r.choice(reveal))
    bar(x,-.158,z-.041,b+pad*2+.06,.023,.039,lintel)
    for sgn in (-1,1):
        if r.random()<.82:runnels(r,x+sgn*b*.484,-.014,z-.071,.081,r.uniform(.169,.503),wet,3)
    recess(x,b,z,Z,.187,arch,dark)
    glass=r.choice(pane[1:8])
    for sign in (-1,1):
        box(x+sign*(b/2-.033),.093,.5*(z+Z),.064,.166,height,s)
        bar(x+sign*(b/2-.064),.049,.5*(z+Z),.019,.066,height,stock[0])
    for j in (0,1):
        u=z+height*j*.5;v=u+height*.5
        t=.105-.047*j
        skin(a+.032,c-.032,u+.019,v-.02,glass,t+.018)
        for h in (u+.022,v-.02):
            bar(x,t-.015,h,b-.097,.065,.044,s)
        bar(x,t-.017,.5*(u+v),b-.101,.028,.021,s)
        for q in range(1,n):
            bar(a+.051+(b-.102)*q/n,t-.017,.5*(u+v),.024,.041,v-u-.043,s)
    box(x,.035,z+.022,b,.139,.061,white)
    bar(x,.01,Z-.016,b,.123,.041,s)
def service_door(x,b,z,Z,r):
    # A narrow blue panelled door on the return behind the gate pier.
    recess(x,b,z,Z,.181,umber,night)
    bar(x,.038,Z-.022,b,.147,.079,lead)
    for t in [-1,1]:
        u=x+t*(b*.5-.044)
        bar(u,.038,(Z+z)*.5,.089,.153,Z-z,night)
    for j in range(4):
        h=z+.066+j*.533
        for a in [-1,1]:
            u=x+.217*a
            bar(u,.098,h+.212,.385,.083,.457,night2)
            bar(u,.044,h+.212,.314,.029,.38,night)
        bar(x,.054,h-.019,b-.077,.097,.068,night)
    bar(x,.046,z+1.032,.057,.089,2.036,night)
    for z0 in (z+.28,z+1.04,z+1.98):bar(x+b*.418,.0,z0,.043,.068,.089,brass)
    beam((x+.361,-.089,z+1.02),(x+.233,-.089,z+1.02),.022,brass,9)
    bar(x+.361,-.031,z+1.019,.056,.127,.163,brass)
    box(x,-.067,z-.034,b+.025,.418,.092,tread)
    for j in (-1,1):bar(x+.203*j,.007,z+2.024,.331,.059,.172,pane[0])
def drain(x,z,top,r):
    cyl(x,-.071,(z+top)*.5,.047,top-z,shade,10)
    for i in (z+.394,z+1.628,top-.41):
        cyl(x,-.071,i,.058,.044,strap,12)
        bar(x,-.048,i,.181,.042,.029,strap)
    beam((x,-.071,top-.12),(x,-.314,top+.091),.048,shade,10)
    beam((x,-.071,z+.207),(x,-.167,z+.11),.051,shade,10)

def house(r):
    # k5 through k9 face the Tyndall lawn. k10 is the southwest face.
    # The door is on the short return behind the broad stone pier.
    for k,(pt,other) in enumerate(zip(OUTLINE,OUTLINE[1:]+OUTLINE[:1])):
        ax=Edge(pt,other)
        w=ax.w
        high=76.993 if k in (0,1,2,11) else 76.851
        holes=[];entries=[]
        if k==3:entries=[(.5*w,1.026,THRESHOLD,76.563,0)]
        if k==5:entries=[(w*.539,1.079,SILL,HEAD,3)]
        if k in [6,7,8]:entries=[(w*.5,w-.198 if k!=7 else 1.052,SILL,HEAD,3 if k==7 else 2)]
        if k==9:entries=[(2.107,.997,SILL,HEAD,3),(6.192,1.044,SILL,HEAD,3)]
        if k==10:entries=[(2.714,1.067,SILL,HEAD,3),(5.162,.986,SILL,HEAD,3)]
        if k==4:entries=[(2.924,1.031,SILL,HEAD,3)]
        for x,b,z,Z,n in entries:holes.append((x-.5*b,x+.5*b,z,Z))
        ground=lambda x:floor_z(*ax.point(x,.09))
        with frame(*ax.place()):
            rockwall(w,bed_z,high,holes,r,ground)
            if k!=3:
                joints(0,w,75.017,75.129,r,y=-.019)
                if k in (6,7,8):joints(0,w,74.826,75.018,r,y=-.047)
            for x,b,z,Z,n in entries:
                if n:window(x,b,z,Z,r,n,k in (6,7,8))
                else:service_door(x,b,z,Z,r)
            if k in (1,4,5,9,10):
                x={1:8.841,4:1.304,5:5.497,9:4.97,10:7.002}[k]
                drain(x,ground(x)-.023,CORNICE,r)
            if k in (1,11):
                bar(w*.5,-.036,76.91,w+.048,.079,.155,stock[1])
                bar(w*.5,-.088,77.004,w+.061,.146,.061,lead)
            if k==5:
                x=w-.88
                bar(x,-.028,76.217,.208,.081,.177,iron)
                beam((x,-.021,76.217),(x,-.152,76.217),.086,iron,12)
                beam((x,-.144,76.217),(x,-.163,76.217),.067,chrome,12)
            if k==2:
                # Wrought guard under the overhanging eaves, shown from
                # the garden. This does not obstruct the entrance walk.
                for x in (w-1.595,w-.154):
                    box(x,-.206,75.563,.06,.053,2.614,iron)
                for z in (74.51,75.298,76.586):box(w-.874,-.19,z,1.468,.041,.037,iron)
                for j in range(1,round(1.441/.112)):
                    x=w-1.595+1.441*j/round(1.441/.112)
                    box(x,-.19,75.597,.018,.022,2.124,iron)
    from lodge_roof import shell
    shell(r)
def build(p,group,title,r):
    setgroup(group,title+' · west lodge' if p['i']==LODGE else title+' · shed')
    if p['i']==LODGE:house(r)
    else:
        from lodge_roof import shed
        shed(r)
