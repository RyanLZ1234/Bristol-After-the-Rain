"""Laboratory ranges on the east side of Tankard's Close, Oct 2024.
OSM relation 3923859, part 5. Brick spandrels are continuous across
several openings. Straight lines run through the bay centres in world
space. Nothing depends on the lens used to check the street.
"""
from tyndall_fabric import *
from tank_axis import *
from walk_queens import dressed,bulb,industrial
from north_street import floor_z
from north_cap import plant,monitor,ac
commons=colours('Tankard / warm wirecut','9E6948 9A6846 98654C 986A4C 9A6B4A 946344 9F6F51 9C6B48','brick.tank')
pressed=colours('Ada / wirecut','964D3C 8F4A39 944C3E 8E4739 934E3B 8E4434 8E4639','brick.ada')
biscuit=colours('Tankard / bath','B59975 BDA685 BAA17D CCAC82 B5A081 B89D74 C3A783','stone.tank')
palejoint=colours('Tankard / porous render','CCB4A5 C9AF9F CDB3A1 C8B09E C2A697','render')
earth=colours('Tankard / dark Flemish headers','725043 704B38 734B3C 794D36 765343 80533E','brick.tank')
washed=colours('Tankard / drips','786D59 A0937D 948270 817768 928675','stone.soiled')
drape=colours('Tankard / screens','8C9195 A3A6A7 969087 707274 968679 B2B3AB 989486 87847D 616C70','fabric')
cool=colours('Tankard / lab windows','485053 464C51 4B5254 3C4B50 474D56 475355 4B545E 4E524F','window')
alum=m('Tankard / aluminium','A4A4A0','metal')
tarnished=m('Tankard / unwashed frames','7D807D','metal')
opal=m('Tankard / enamel hood','292F34','paint')
plinth=m('Tankard / basement plinth','645C53','stone.tread')
plum=m('Tankard / estate sign','57385E','paint')
soffit_wood=colours('Tankard / planed soffit','956F4E A4764F 97683F 8F6646 98724E','paint')
green=colours('Tankard / dark stone piers','303C37 344139 3C4945 364344','stone.tank')
mahogany=m('Tankard / mahogany','5D3526','paint')
hardwood=m('Tankard / wet oak','6F3C27','paint')
pvc=colours('Tankard / exit','9CA09F B0B1AB A5A7A5 B2B4AF','paint')
whitepipe=m('Tankard / ventilation','969B9C','metal')
LABSTART=23.103
LABEND=34.456
LEVELS=(69.412,73.488,77.564,81.64,85.716)

def cap(q):
    # The OSM roof has two inner courts. Run coping around each loop,
    # then set plant on the +92.407 felt alone. Preserve low wings.
    r=Random(826779)
    for a,b,x,y,l,g0,g,g1,covered,*rest in q['walls']:
        w=hypot(x-a,y-b)
        if w<.045 or covered>=92.279:continue
        with frame(a,b,92.407,atan2(y-b,x-a)):
            box(w*.5,.125,.138,w+.031,.264,.315,commons[3])
            box(w*.5,.119,.291,w+.096,.319,.067,biscuit[4])
            box(w*.5,.225,.094,w+.053,.122,.204,lead)
    with frame(*FACE.place()):
        # Separate housing roofs are traced against the 1 m DSM. The
        # corrugated sheets, fans and individual seams are estimates.
        for a,b,y,Y,h in [(-24.9,-9.39,4.39,8.38,95.373),(-8.33,11.57,5.445,11.263,96.158),
                           (22.626,37.85,3.856,8.84,95.794),(38.56,51.07,3.372,6.937,95.893),
                           (51.68,56.967,5.739,10.28,95.732)]:
            with frame((a+b)/2,(y+Y)/2,92.407):
                plant(b-a,Y-y,h-92.407,r,True)
            for k in np.arange(a+.54,b-.39,2.799):
                box(k,y-.119,93.938,.134,.172,2.875,zinc)
            for xx in (a+.679,b-.863):
                cyl(xx,Y-.466,h+.211,.187,.467,whitepipe)
                cyl(xx,Y-.466,h+.461,.216,.077,lead,12,.157)
        for a,b in ((12.623,17.337),(18.269,21.798)):
            with frame((a+b)*.5,7.946,92.407):monitor(b-a,3.282,1.413,r)
        for x in (-35.063,-32.082,-29.813,-27.336):
            with frame(x,6.531,92.407):ac(1.948,2.379,2.537,r)
        for x in [-34.56,-24.,-5.9,10.43,17.6,27.4,39.9,54.1]:
            box(x,.965,92.493,.092,.742,.17,zinc)
        beam((-37.37,.965,92.602),(55.47,.965,92.602),.046,lead,12)

def light(a,b,z,h,r,narrow=False,opening=False,blind=None,transoms=False):
    # The thinner returns frame four small operable lights, either side
    # of one large pane with a high ventilator.
    c=(a+b)*.5;w=b-a
    recess(c,w,z,z+h,.227,biscuit[0],void)
    if narrow or w<1.636:pieces=[a,c,b] if w>.994 else [a,b]
    else:pieces=[a,a+w*.211,b-w*.211,b]
    base=r.choice(cool+pane)
    shade=r.choice(drape)
    if blind is None:blind=r.choice([0.,0.,0.,.073,.157,.19,.391,.61,.872,.94])
    tip=r.choice((0,len(pieces)-2))
    for j,(u,v) in enumerate(zip(pieces,pieces[1:])):
        side=len(pieces)==4 and j!=1
        levels=(0.,.242,.491,.753,1.) if side else ((0,.239,.752,1.) if transoms else (0.,.753,1.) if h>1.54 else (0.,1.))
        c0=.5*(u+v)
        for k,(s,t) in enumerate(zip(levels,levels[1:])):
            tone=r.choice(cool) if s>.73 and r.random()<.64 else base
            skin(u,v,z+s*h,z+t*h,tone,.197)
        if blind>.022:
            low=z+(1.-blind)*h+r.uniform(-.031,.022)
            skin(u+.018,v-.018,low,z+h,shade,.173)
            bar(c0,.169,low+.009,v-u-.032,.021,.022,tarnished)
            if blind>.482 and r.random()<.339:
                for q in np.arange(low+.046,z+h-.019,.051):
                    bar(c0,.159,q,v-u-.035,.014,.012,shelf[1])
        for u0 in levels:
            bar(c0,.139,z+u0*h,v-u+.013,.089,.052,alum)
        if opening and tip==j and side:
            with frame(c0,.098,z+.753*h,0,0,-.261):
                ht=h*.258
                bar(0,0,-ht*.5,v-u-.024,.036,ht,cool[1])
                for m0 in (-1,1):box((v-u-.042)*.5*m0,-.024,-ht*.5,.029,.044,ht,silver)
                box(0,-.018,-ht,v-u,.045,.039,chrome)
        bar(c0,.076,z+.753*h,v-u+.026,.047,.026,tarnished)
    for j,u in enumerate(pieces):
        thick=.071 if j in (0,len(pieces)-1)else .059
        bar(u,.119,z+h/2,thick,.144,h+.027,alum)
        bar(u,.04,z+h/2,thick*.532,.032,h+.013,chrome)
        if h>1.47:
            for p in (.231,.787):bar(u,.023,z+p*h,.038,.034,.049,lead)
    bar(c,.018,z-.058,w+.067,.23,.107,biscuit[2])
    bar(c,-.097,z-.117,w+.101,.109,.046,washed[3])
    bar(c,.081,z+h+.057,w+.05,.191,.101,biscuit[0])
    if r.random()<.731:
        runnels(r,r.choice([a+.039,b-.039]),-.003,z-.121,r.uniform(.057,.216),r.uniform(.189,1.051),earth,4)

def duct(x,z,r):
    y=-.349
    for q in [.03,.231,.309]:beam((x,-q,z),(x,-q-.028,z),.146,lead,14)
    beam((x,.112,z),(x,y,z),.12,whitepipe,14)
    pts=[(x,y-.193*sin(a),z-.193*(1-cos(a)))for a in np.linspace(0,pi/2,8)]
    pts.append((x,y-.193,z-.369))
    for k,(a,b) in enumerate(zip(pts,pts[1:])):beam(a,b,.123,whitepipe,14)
    u,v,w=pts[-1]
    cyl(u,v,w,.134,.059,alum,16)
    cyl(u,v,w-.033,.108,.019,iron,16)
    runnels(r,x-.069,-.004,z-.089,.283,.996,earth)

def steel_exit(x,w,z,h,r,slits=2,hood=False):
    recess(x,w,z,z+h,.297,washed[2],dark)
    mat=r.choice(pvc)
    for side in (-1,1):
        xx=x+side*w*.25
        bar(xx,.245,z+h*.5,w*.5-.039,.061,h-.046,mat)
        bar(xx,.166,z+.139,w*.5-.066,.04,.203,tarnished)
        for i in range(slits):
            a=xx+(.5+i-.5*slits)*min(.298,w*.409/slits)
            bar(a,.181,z+h*.611,.169,.072,h*.51,lead)
            bar(a,.138,z+h*.611,.132,.033,h*.491,cool[0])
        xx=x+.115*side
        for dz in (.885,1.227):beam((xx,.219,z+dz),(xx,.098,z+dz),.018,iron)
        cyl(xx,.084,z+1.054,.021,.405,chrome)
        cyl(xx,.084,z+1.054,.017,.31,iron,10)
    for xx in (x-w/2,x+w/2):box(xx,.092,z+h*.5,.076,.272,h+.061,alum)
    box(x,.093,z+h,w+.095,.263,.117,lead)
    box(x,-.019,z-.018,w+.083,.411,.041,washed[0])
    if hood:
        box(x,-.853,z+h+.37,w+1.042,1.926,.136,opal)
        box(x,-1.802,z+h+.379,w+1.089,.101,.196,opal)
        for side in (-1,1):
            beam((x+side*.457*w,-1.541,z+h+.393),(x+side*.457*w,.031,z+h+1.32),.021,lead)
            cyl(x+side*.49,-.76,z+h+.291,.139,.035,bulb)

def bay_row(a,b,z,e,n,r,special=None,short=False):
    pitch=(b-a)/n
    for j in range(n):
        u=a+j*pitch;v=u+pitch
        # Wide piers between paired lights. The four spandrels keep the
        # same bond and the head band stops only at major masonry joints.
        l=u+(.386 if j==0 else .427 if j%2==0 else .159)
        h=v-(.392 if j==n-1 else .427 if (j+1)%2==0 else .159)
        x=(l+h)*.5;w=h-l
        if special and special.get('bank'):
            # Brickwork returns far down the descending garden. Short bays
            # at the foot of the hill become a full basement storey.
            skin(u,v,z,65.028,plinth)
            if j>2:
                skin(u,l,65.028,68.781,commons[(j+1)%6])
                skin(h,v,65.028,68.781,commons[(j+1)%6])
                skin(l,h,65.028,65.588,earth[2])
                skin(l,h,68.146,68.781,commons[4])
                light(l,h,65.588,2.558,r,True,False,.096)
                for dx in (l-.093,h+.088):
                    bar(dx,-.046,66.906,.15,.125,2.65,biscuit[j%6])
            else:
                skin(u,v,65.028,68.781,commons[j%6])
            bar(x,-.044,65.491,pitch,.2,.112,washed[1])
        else:skin(u,v,z,68.781,plinth)
        for k,level in enumerate(LEVELS):
            if k==0 and ((1,j) in (special or {}) or (j in (0,2) and (special or {}).get('north'))):
                skin(u,v,68.781,70.481,earth[1])
                continue
            base=68.781 if k==0 else LEVELS[k-1]+2.777
            if k==1 and ((k,j) in (special or {}) or (j in (0,2) and (special or {}).get('north'))):base=70.481
            stop=level+2.777
            if k==1 and special and special.get('north') and j==0:
                side_doors(u,v,base,stop,r)
                continue
            if k==1 and special and special.get('north') and j==2:
                exit_slot(u,v,base,stop,r)
                continue
            if k==0 and special and special.get('court'):
                skin(u,v,base,stop,commons[1]);continue
            if k==1 and (special or {}).get('tower')==10:
                skin(u,v,base,73.944,commons[2])
                skin(u,v,73.944,75.107,palejoint[1])
                skin(u,l,75.107,stop,biscuit[0]);skin(h,v,75.107,stop,biscuit[1])
                bar(x,-.027,75.146,w+.115,.226,.227,biscuit[4])
                framed(l,h,75.253,stop-75.253,r,4,alum,.178,cool[4],(),False,weight=.077)
                continue
            door=(special or {}).get((k,j))
            if door:
                sill,width,kind=door
                a0=x-width*.5;b0=x+width*.5
                top=sill+2.443
                skin(u,a0,base,stop,commons[1])
                skin(b0,v,base,stop,commons[2])
                skin(a0,b0,base,sill,commons[5])
                skin(a0,b0,top,stop,commons[4])
                steel_exit(x,width,sill,2.443,r,1 if kind=='slit' else 2)
                if stop>top+.471:framed(a0+.041,b0-.041,top+.202,stop-top-.293,r,3,alum,.172,None,(),False)
                continue
            sill=level-.011
            height=2.613
            if k==1 and (special or {}).get("tower")==14:
                sill=73.334
                height=2.772
            if k==0:height=2.497
            # Exposed strip of wall continues below each band of windows.
            skin(u,v,base,sill,commons[(j//3+2*k)%len(commons)])
            skin(l,h,sill+height,stop,r.choice(commons))
            bar(x,-.044,sill-.119,pitch,.223,.057,washed[1])
            for g,G in [(u,l),(h,v)]:
                bar((g+G)/2,.086,(sill+stop)*.5,G-g-.001,.188,stop-sill,r.choice(biscuit))
                for v0 in range(5):
                    bar((g+G)/2,-.014,sill+.276+v0*.557,G-g-.003,.018,.552,r.choice(biscuit))
                for dz in (.873,1.84):
                    bar((g+G)/2,-.004,sill+dz,G-g,.013,.009,washed[4])
            light(l,h,sill,height,r,short,r.random()<.105,transoms=j%6==3)
            if not short and k in (1,2,3) and (j+k*3)%7==2:
                duct(u+.053,sill+.356,r)
        base=LEVELS[-1]+2.777
        tone=commons[(j//3+3)%len(commons)]
        if j%3 in (0,2) and not short:
            l=x-.776;h=x+.776
            skin(u,v,base,89.719,tone)
            skin(u,l,89.719,91.247,tone)
            skin(h,v,89.719,91.247,tone)
            skin(u,v,91.247,e,tone)
            light(l,h,89.719,1.528,r,True)
        else:skin(u,v,base,e,tone)
        if j%3==1:
            runnels(r,x+1.32,-.001,e-.041,.43,1.76,earth,7)
            if j%5==1:line_rain(v-.023,-.094,68.075,e-.46,.037)
        if j%3==0:
            bar(u+.036,-.011,90.517,.024,.049,3.755,earth[3])


def door_leaf(x,w,z,h,r,hand):
    # Three pairs, each with a vertical pull and a metal kick plate.
    bar(x,.685,z+h*.5,w-.024,.042,h-.028,r.choice(cool[:3]))
    for side in (-1,1):bar(x+side*(w-.104)*.5,.624,z+h*.5,.099,.137,h,mahogany)
    for dz,H in ((.141,.276),(.827,.093),(1.497,.071),(h-.069,.144)):
        bar(x,.627,z+dz,w-.076,.138,H,hardwood)
    for i in (-.155,.155):bar(x+i,.64,z+h*.5,.038,.077,h-.09,mahogany)
    bar(x,.541,z+.091,w-.048,.029,.151,lead)
    edge=x-hand*(w*.5-.151)
    for dz in (.859,1.307):beam((edge,.601,z+dz),(edge,.411,z+dz),.016,chrome)
    cyl(edge,.397,z+1.083,.024,.517,brass,12)
    for dz in (.177,1.052,2.134):cyl(x+hand*w*.466,.547,z+dz,.016,.117,brass,8)
def foyer(a,b,z,e,r):
    h=DOOR
    lint=75.61
    w=b-a
    # As-built proportions from the mapped canopy. Landing to the south
    # remains accessible from all three doors and the return ramp.
    c=(a+b)*.5
    skin(a,b,z,h,plinth,.929)
    recess(c,w,h,lint,.909,washed[2],dark)
    n=3
    pitch=3.052;start=a+.314
    for j in range(4):
        x=start+pitch*j
        for k in range(5):
            box(x,.254,h+(k+.5)*.601,.548,.812,.593,r.choice(green))
        box(x,.187,h+.096,.593,.831,.207,plinth)
        box(x,.245,lint-.127,.612,.835,.232,green[1])
        if j==3:continue
        m=x+.5*pitch
        for side in (-1,1):door_leaf(m+side*.498,.981,h,2.319,r,side)
        for side in (-1,1):
            bar(m+side*1.129,.675,h+1.164,.269,.091,2.32,cool[2])
            bar(m+side*1.013,.617,h+1.164,.068,.126,2.32,mahogany)
        bar(m,.597,h+2.356,2.529,.181,.092,hardwood)
        for u in range(4):
            bar(m+(u-1.5)*.619,.667,h+2.661,.604,.046,.493,cool[2])
            bar(m+(u-2.)*.619,.618,h+2.661,.043,.133,.526,mahogany)
        if j==1:
            bar(m+.411,.538,h+1.649,.217,.023,.27,paper)
            for l in range(3):bar(m+.411,.524,h+1.724-l*.042,.151,.012,.012,plum)
    for j in range(4):
        x=start+pitch*j
        if j>0:bar(x,-.173,h+1.234,.257,.021,.135,white)
    # Recessed side screen and automatic entrance on the level route.
    x=start+3*pitch+.274
    bar((x+b)/2,.676,h+1.494,b-x,.236,2.991,green[2])
    bar((x+b)/2,.531,h+1.494,b-x-.163,.064,2.712,mahogany)
    bar((x+b)/2,.491,h+1.456,b-x-.237,.043,2.274,cool[0])
    for dz in (.712,1.388,2.124):
        bar((x+b)/2,.453,h+dz,b-x-.194,.089,.062,mahogany)
    bar(x+.042,.231,h+1.086,.136,.415,.192,tarnished)
    bar(x+.042,.017,h+1.086,.114,.015,.175,paper)
    box(c,-.337,75.692,w+.216,2.556,.182,opal)
    for t in np.arange(a+.034,b+.024,.116):
        box(t,-.327,75.577,.113,2.382,.079,r.choice(soffit_wood))
    for j in range(3):
        x=start+(j+.5)*pitch
        cyl(x,-.561,75.533,.212,.048,opal,20)
        cyl(x,-.561,75.505,.196,.053,bulb,20)
    for j in (-1,1):
        bar(c+j*w/2,-.333,75.686,.167,2.659,.292,opal)
    bar(c,-1.63,75.686,w+.267,.12,.326,opal)
    bar(c,-1.701,75.83,w+.291,.05,.044,lead)
    bar(c,-1.701,75.539,w+.233,.028,.021,strap)
    for v in (.588,.651,.714,.777):bar(c,-1.699,75.+v,w+.249,.039,.019,tarnished)
    bar(c,-.266,75.82,w+.147,2.559,.043,lead)
    # Light rendered upper centre retreats slightly behind spandrels.
    y=.201
    for x in (a,b):
        face([(x,-.005,75.73),(x,y+.024,75.73),(x,y+.024,e),(x,-.005,e)],biscuit[1])
    with frame(a,y,0):
        for side in (-1,1):
            x=.336 if side<0 else w-.336
            dressed(x-.29,x+.29,75.858,e-.357,r,biscuit,.54,.64,-.053)
        for j in range(3):
            u=j*w/3.;v=u+w/3.;i=u+(.976 if j==0 else .121);l=v-(.959 if j==2 else .121)
            z0=75.732
            for k,t in enumerate([77.564,81.64,85.716,89.738]):
                ht=2.632 if k<3 else 1.743
                skin(u,v,z0,t,palejoint[0])
                skin(u,i,t,t+ht,palejoint[0])
                skin(l,v,t,t+ht,palejoint[0])
                light(i,l,t,ht,r,opening=(j==1 and k==2))
                z0=t+ht
                if k==0 and j==0:
                    runnels(r,l-.117,-.009,t-.144,.299,1.49,washed)
            skin(u,v,z0,e,palejoint[0])
            bar((u+v)*.5,-.194,89.54,v-u,.749,.137,biscuit[2])
        bar(w*.5,-.243,e-.206,w+.128,.916,.381,washed[4])
        bar(w*.5,-.674,e-.166,w+.187,.173,.209,biscuit[0])

def gallery(w,z,e,r,n,low=False):
    pad=APRON+.286 if low else TOWER_BASE+.026
    l=.503;h=w-.495
    a=pad+2.917 if low else pad+1.326
    t=88.716 if low else 91.866
    for i,j in ((0,l),(h,w)):
        dressed(i,j,z,e,r,biscuit,.61,1.36)
        bar((i+j)/2,-.058,a+.044,j-i+.035,.126,.183,biscuit[5])
    skin(l,h,z,pad,earth[1])
    skin(l,h,t,e,commons[3])
    x=w/2.
    if low:
        triport(l,h,pad,2.477,r,True)
        skin(l,h,pad+2.477,a,washed[4])
        box(x,-.311,pad+2.555,w-.116,.787,.164,opal)
        box(x,-.703,pad+2.572,w-.071,.111,.124,lead)
        for side in (-1,1):
            bar(x+side*1.91,-.119,pad+2.238,.231,.313,.276,lead)
            box(x+side*1.91,-.178,pad+2.242,.19,.227,.219,white)
            cyl(x+side*.836,-.421,pad+2.449,.139,.035,bulb)
            runnels(r,x+side*1.876,-.004,pad+2.088,.093,.537,washed,6)
            runnels(r,x+side*1.673,-.001,pad+1.912,.109,.684,washed,5)
    else:dressed(l,h,pad,a,r,biscuit,.38,1.32)
    ceiln=4 if low else 5
    for k in range(ceiln):
        t0=a+(t-a)*k/ceiln;t1=a+(t-a)*(k+1)/ceiln
        framed(l,h,t0,t1-t0,r,n,alum,.194,r.choice(cool),(.254,.77),False,weight=.051)
        bar(x,.019,t0+.069,h-l+.063,.145,.12,alum)
        if k!=0:
            bar(x,.083,t0+.247,h-l-.031,.067,.422,tarnished)
    for i in np.linspace(l,h,n+1):
        bar(i,.002,(a+t)*.5,.053,.126,t-a,chrome)
    bar(x,-.139,a-.018,h-l+.207,.491,.154,biscuit[4])
    bar(x,-.107,t+.039,h-l+.203,.46,.166,biscuit[5])
    for i in [l+.193,h-.069]:runnels(r,i,-.009,t+.063,.146,.466,washed)

def front(k,w,z,e,r):
    if k==7:
        # The secondary escape in the north slot has a short steel link.
        bay_row(0,LABSTART,z,e,6,r,{'north':True})
        foyer(LABSTART,LABEND,z,e,r)
        bay_row(LABEND,w,z,e,6,r,{(0,4):(68.18,2.164,'slit')})
    elif k in (5,12):
        gallery(w,z,e,r,3 if k==12 else 5,k==12)
    elif k in (4,6,11,13,1,2):
        if k in (4,6,11,13):
            width=.423 if k in (4,6) else .298
            dressed(0,width,z,e,r,biscuit,.597)
            dressed(w-width,w,z,e,r,biscuit,.596)
            low=74.979 if k in (11,13) else 73.011
            top=88.698 if k in (11,13) else 91.866
            dressed(width,w-width,z,low,r,biscuit,.479,1.251)
            skin(width,w-width,top,e,commons[1])
            n=4 if k in (11,13) else 5
            for j in range(n):
                h=(top-low)/n
                framed(width,w-width,low+j*h,h,r,1 if w<2.51 else 2,alum,.167,cool[1],(.267,.773),False,weight=.055)
            bar(w*.5,-.039,low-.033,w-2*width+.135,.297,.1,washed[1])
        else:skin(0,w,z,e,commons[2])
    elif k==3:bay_row(0,w,z,e,9,r)
    elif k in (0,8,9,10,14,15,16,25):
        n=max(1,round(w/3.714))
        bay_row(0,w,z,e,n,r,{'court':True,'tower':k} if k in (10,14) else {'bank':True} if k==15 else None,short=w<3.26)
        if k==15:
            for j in (3,6):
                u=w*(j+.5)/n;h=67.695
                bar(u,-.196,h,1.291,.273,.748,washed[3])
                bar(u,-.317,h,1.107,.118,.681,lead)
                for t in np.arange(h-.307,h+.31,.079):
                    box(u,-.391,t,1.11,.108,.041,zinc)
    else:return False
    return True

def fold(w,z,e,r):
    # Eight metal folding leaves. Two separate rows of lights below
    # the solid ashlar, unlike the long horizontal bays on the return.
    h=71.495
    a=2.293;b=10.493;t=h+6.896
    skin(0,w,z,h,commons[1])
    for x,X in ((0,a),(b,w)):
        dressed(x,X,h,t+.179,r,biscuit,.574,1.149)
        skin(x,X,z,h-.013,earth[2],-.005)
    dressed(0,w,t,e,r,biscuit,.478,1.203)
    box(w/2,-.134,81.801,w+.061,.422,.174,biscuit[3])
    for u in (t+.277,e-.132):
        box(w/2,-.051,u,w+.017,.243,.081,washed[1])
    recess((a+b)/2,b-a,h,t,.458,washed[2],iron)
    for j in range(8):
        pitch=(b-a)/8.;x=a+(j+.5)*pitch
        with frame(x,.338,h,.037*(-1)**j):
            box(0,0,(t-h)/2,pitch-.022,.092,t-h-.032,pvc[j%2])
            for u in (-1,1):bar(u*pitch*.441,-.066,(t-h)/2,.093,.083,t-h-.024,tarnished)
            for l,L in [(1.133,2.575),(4.674,6.192)]:
                bar(0,-.061,(l+L)*.5,pitch-.242,.05,L-l+.095,lead)
                bar(0,-.102,(l+L)*.5,pitch-.298,.036,L-l+.022,cool[j%3])
                for side in (-1,1):
                    bar(side*pitch*.343,-.136,(l+L)*.5,.051,.068,L-l+.094,alum)
            for v in (1.029,2.719,3.364,4.584,6.297):
                bar(0,-.064,v,pitch-.067,.078,.062,alum)
            for v in (.276,2.937,4.157,6.577):cyl(pitch*.475,-.128,v,.039,.206,lead)
            if j in (3,4):bar((3.5-j)*.621,-.166,.996,.032,.186,.207,chrome)
            if j%2:runnels(r,-.22,-.052,1.018,.208,.623,washed,4)
    box((a+b)/2,.096,h-.03,b-a+.082,.719,.061,lead)
    box((a+b)/2,.027,t+.061,b-a+.357,.501,.227,alum)
    for x in [a+.21,b-.21]:box(x,-.201,t+.041,.199,.136,.226,lead)
    for v in (a-.38,b+.34):
        box(v,-.037,h+1.297,.222,.155,.37,lead)
        box(v,-.121,h+1.297,.184,.019,.323,pvc[3])


def triport(a,b,z,h,r,double=False):
    """The central leaf on the south porch has two thin vision strips."""
    w=b-a;p=w/3.
    recess(.5*(a+b),w,z,z+h,.274,biscuit[1],void)
    for j in range(3):
        x=a+(j+.5)*p
        bar(x,.208,z+h*.5,p-.012,.089,h-.045,pvc[1 if j==1 else 2])
        for dx in ((-.222,.225) if double and j==1 else (.096 if j==1 else -.056,)):
            y=x+dx
            bar(y,.143,z+h*.54,.187,.061,h*.732,lead)
            bar(y,.116,z+h*.54,.163,.031,h*.704,pane[3])
        bar(x,.166,z+.046,p-.091,.052,.059,steel_grey)
        if double:
            runnels(r,x-.337,.161,z+h-.054,.066,.319,powder,6)
            runnels(r,x+.39,.162,z+h-.051,.081,.236,powder,4)
            for i in range(16):
                X=x+r.uniform(-.423,.413);H=z+r.uniform(.057,.601)
                runnels(r,X,.161,H,.048,r.uniform(.017,.087),powder if i%4 else washed,3)
        if j<2:
            c=x+(.324 if j==0 else -.318)
            bar(c,.114,z+1.022,.064,.164,.193,chrome)
            beam((c-.028,.026,z+1.044),(c+.068,.026,z+1.044),.018,chrome)
    bar((a+b)/2,.081,z+h+.029,w+.05,.185,.159,tarnished)
    bar((a+b)/2,.061,z+.002,w+.011,.377,.014,washed[1])

powder=colours('Tankard / enamel and chalk','A7A297 B7B5AC B3AFA2 938E84 AEADA5 B9B6AA','paint')
steel_grey=m('Tankard / base strip','6D675E','metal')
def side_doors(u,v,base,stop,r):
    x=u+.279;X=v-.477
    skin(u,v,base,TOWER_BASE,plinth)
    dressed(u,x,TOWER_BASE,stop,r,biscuit,.443,.531)
    dressed(X,v,TOWER_BASE,stop,r,biscuit,.534,.516)
    triport(x,X,TOWER_BASE+.005,2.184,r)
    low=TOWER_BASE+2.267
    light(x,X,low,stop-low,r,False,False,.0)
    bar(u+.153,-.061,72.671,.112,.144,.187,lead)
    for h in (72.639,72.713):bar(u+.153,-.138,h,.057,.027,.044,white)
    runnels(r,x+.048,-.012,TOWER_BASE+.363,.252,.257,washed)
def exit_slot(u,v,base,stop,r):
    # Door is at laboratory floor height, up the small stair over the
    # light well, with opal sidelights and a fanlight, not a blind bay.
    x=.5*(u+v)
    start=72.579;level=73.437
    skin(u,v,base,start,commons[4])
    for a,b in ((u,x-.536),(x+.536,v)):
        skin(a,b,start,level,commons[1])
        q=.369 if a==u else .126
        t=b-.369 if b==v else b-.126
        skin(a,a+q,level,stop,biscuit[1])
        skin(t,b,level,stop,biscuit[3])
        framed(a+q,t,level,stop-level-.02,r,1,alum,.16,window,(.32,.61,.798))
    recess(x,1.072,start,stop,.188,washed[0],void)
    bar(x,.104,start+1.078,1.017,.093,2.151,pvc[1])
    bar(x+.417,.034,start+1.067,.047,.081,.13,lead)
    with frame(x,0,start+2.189):
        framed(-.536,.536,0,stop-start-2.189,r,1,steel_grey,.16,window,(.435,),False)
    bar(x,-.083,start-.011,1.138,.571,.036,lead)
