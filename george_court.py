"""Great George Street. Northern paired houses, gate piers and side streets.
The eaves across 12-18 are continuous despite the hillside, unlike the
stepping smaller houses opposite.
"""
from george_fabric import *
from george_paty import BLUE,lampblack,pine,darkred,water,header
from paving_stone import level,ground_bvh
import george_steps as gs

C=(100.077,109.412,118.768,128.127,137.453)
STONE=colours('Great George / pale limestone','BAA786 BCAA8C C2AB87 BDA781 B9A58C','stone.paty')
rock=m('Opus / wall','897963','stone.rubble')
dress=m('Gateways / pale limestone','B5A484','stone.rustic')
WING=m('Great George / dark red brick','7F4D40','brick')
SIDE=m('Brandon / red gables','774331','brick.school')
stone_gate=m('Stone pier / cap','847965','stone.coping')
painted=m('49 / sill','CEC5AF','stone.bath')
whitehead=m('49 / scroll','C4BEAB','paint')
blue_grey=m('49 / door','423F3D','paint')
Z=38.614
def entry(A,x,i,dep,r):
    width=1.301
    H=Z+2.056
    A.open(x,width,Z-.026,H,dark,.273,.634,trim=lintel)
    panel(x,.119,Z,width-.07,2.048,[lampblack,BLUE,pine,darkred][i])
    harp(x,.108,H,width,.637,creamy)
    mould(x,-.032,H,.667,.648,.117,.155,lintel)
    for s in [-1,1]:
        bar(x+s*.774,-.048,Z+1.107,.157,.218,2.337,lintel)
        bar(x+s*.769,-.069,H,.272,.244,.103,dado2)
        bar(x+s*.787,-.089,Z+2.513,.294,.317,.515,freestone)
    bar(x,-.192,Z+2.902,2.102,.574,.159,lintel)
    box(x,-.091,Z-.064,1.689,.643,.14,tread)
    label(str(12+2*i),x,.048,Z+1.672,.108,brass,0,.291,'Roman')
    if i in (0,3):
        n=7 if i==0 else 2
        for j in range(n):
            h=Z-j*.154
            y=-.543-j*.334
            box(x,y,h-.831,1.957,.342,1.528,rock)
            box(x,y,h-.079,2.013,.364,.141,r.choice(cut))
        for k in [-1,1]:
            u=x+1.011*k
            fence((u,-.319,Z),(u,-.594-(n-1)*.334,Z-.154*(n-1)),.974,.145,iron,0)
dado2=m('Gateways / weathered foot','97836A','stone.bath')

def block(i):
    r=Random(17611+i)
    a,b=C[i],C[i+1]
    w=b-a;d=13.621 if i in [0,3] else 15.688
    dep=16.362 if i in [0,3] else 17.116
    body=STONE[i]
    e=47.931
    setgroup(GC,'No. '+str(12+i*2)+'  /  Great George Street court')
    with frame(*gg.xy(b,dep),0,gg.theta+pi):
        control('Great George Street '+str(12+2*i),w/2,0,Z)
        A=Ashlar(w,34.33,e,body)
        for j in range(3):
            x=(j+.5)*w/3
            if j==[2,1,1,0][i]:entry(A,x,i,dep,r)
            else:
                georgian(A,x,1.566,39.113,41.233,4,r,'cornice' if i==0 else 'west')
                georgian(A,x,1.403,36.207,38.057,4,r,'',cols=2)
            georgian(A,x,1.502,42.203,44.366,4,r,'cornice' if i in (1,2) else 'ear')
            georgian(A,x,1.476,45.476,46.987,3,r,'west')
        A.finish()
        bar(w/2,-.041,38.404,w,.398,.316,dress)
        for h,t,q,M in [(41.721,.22,.331,coping),(41.826,.106,.468,dress),(47.444,.12,.247,dress),
                        (47.593,.158,.62,lintel),(47.768,.166,.741,coping)]:
            bar(w/2,-.024,h,w+.073,q,t,M)
        for x in [.17,w-.167]:
            bar(x,-.058,44.711,.336,.204,5.515,lintel)
            bar(x,-.106,41.946,.448,.299,.186,dress)
            bar(x,-.106,47.371,.419,.298,.138,dress)
        if i in (0,3):
            for x in [w/3,2*w/3]:bar(x,-.028,44.729,.261,.104,5.455,dress)
            outlet((w-.491 if i==0 else .474),-.237,36.452,47.44,.027)
        parapet_cap(w/2,w,.123,47.731,.823,.33,body)
        water(w,48.55,3,1.49,42.202,45.476,r)
        if i in (1,2):
            box(w/2,-.962,Z-1.746,w+.019,2.076,3.466,rock)
            bar(w/2,-2.017,Z-.461,w+.051,.092,.247,stone_gate)
            for j in range(3):
                X=(j+.5)*w/3
                if j==1:continue
                bar(X,-2.073,Z-.956,1.114,.074,.674,dark)
                bar(X,-2.079,Z-.592,1.339,.177,.112,tread)
                for u in range(9):box(X+(u-4)*.124,-2.127,Z-.949,.026,.037,.721,iron)
            box(w/2,-.958,Z-.224,w+.058,2.183,.432,basecourse)
            for j in range(6):
                box((j+.5)*w/6,-1.012,Z-.048,w/6-.007,2.046,.096,r.choice(cut))
            for h,W,L,M in [(41.479,2.243,.252,lintel),(41.688,2.328,.194,body),(41.863,2.425,.12,coping)]:
                box(w/2,-1.081,h,w+.042,W,L,M)
            for j in range(5):
                x=(j+.51)*w/5
                column(x,-1.789,Z,2.773,.146,lintel)
                for s in [-1,1]:
                    with frame(x+s*.174,-1.917,Z+2.675,pi/2):
                        beam((-.083,0,0),(.142,0,0),.094,archstone,12)
                        beam((-.111,0,0),(-.078,0,0),.053,shell,10)
            balusters(w,-2.079,41.894)
            for j in range(5):
                H=Z-.158*j
                box(w/2,-2.213-.349*j,H-1.167,2.496,.392,2.312,rock)
                box(w/2,-2.261-.349*j,H-.034,2.539,.362,.086,cut[(j+2)%6])
        with frame(w,d,0,pi):
            B=Ashlar(w,34.33,47.972,STONE[(i+2)%4])
            for j in range(3):
                x=(j+.5)*w/3
                for z,h in ((39.121,1.988),(42.162,2.122),(45.227,1.667)):
                    georgian(B,x,1.41,z,z+h,4,r)
            B.finish()
            bar(w/2,-.073,47.677,w,.432,.294,dress)
        for k in (0,1):
            with frame(w if k else 0,0 if k else d,0,pi/2 if k else -pi/2):
                B=Ashlar(d,34.327,48.071,body)
                if (i==0 and k==1) or (i==3 and k==0):
                    for x in (.231*d,.52*d,.826*d):
                        for h0,h in [(39.121,1.971),(42.172,2.124),(45.327,1.519)]:
                            georgian(B,x,1.302,h0,h0+h,4,r)
                    bar(d/2,-.086,47.61,d,.424,.238,coping)
                B.finish()
        box(w/2,d/2,47.959,w+.131,d+.143,.164,lead)
        hips(w/2,d*.499,48.012,w-.343,d-.364,48.741,2.065,roofing[3])
        for y in [3.811,d-3.811]:
            chimney(w-.466,y,47.896,1.678,.639,1.265,body,3,pi/2)

archstone=m('Court / limestone','AA987B','stone.bath')
def fz(t,v):
    x,y=gg.pos(t,v)
    p=level(x,y,gg.grade(t)+.176,('concrete','paving','asphalt','grass'),3.611)
    if p is None:raise ValueError(('Court outside land',t,v))
    return p
def walls():
    r=Random(114127)
    setgroup(GC,'Garden court  /  piers, railings and ashlar upstands')
    # Centre island and gravelled return behind the existing turning head.
    for t,v in [(104.074,8.146),(109.021,8.146),(126.984,8.146),(131.892,8.146)]:
        with frame(*gg.pos(t,v),fz(t,v),gg.theta+pi):
            box(0,0,.571,.759,.759,2.707,STONE[2])
            for h,w,d,M in [(.133,.924,.298,rock),(.293,.967,.122,stone_gate),
                    (1.741,.836,.206,lintel),(1.901,.916,.184,coping),(2.042,1.111,.107,stone_gate)]:
                box(0,0,h,w,w,d,M)
            with frame(0,0,0,pi/4):
                cyl(0,0,2.238,.684,.297,dress,4,.367)
    def wall(a,b):
        n=max(1,round(dist(a,b)/2.13))
        pt=np.linspace(a,b,n+1)
        for p,q in zip(pt,pt[1:]):
            h=fz(*p);H=fz(*q)
            x=gg.pos(*p);X=gg.pos(*q)
            slope((*x,h-.647),(*X,H-.647),.566,2.31,rock)
            slope((*x,h+.529),(*X,H+.529),.673,.128,r.choice(cut),.006)
            fence((*x,h+.556),(*X,H+.556),1.024,.139,iron,wet=1)
    for a,b in [((97.146,8.227),(104.079,8.146)),((109.018,8.146),(126.99,8.146)),
                ((131.884,8.146),(146.169,8.334))]:
        wall(a,b)
    import north_gardens as green
    pool={}
    for j in range(57):
        if j<18:t,v=r.uniform(96.56,100.1),r.uniform(8.843,16.99)
        elif j<36:t,v=r.uniform(137.437,145.734),r.uniform(8.914,17.112)
        elif j<46:t,v=r.uniform(104.425,108.626),r.uniform(13.579,14.818)
        else:t,v=r.uniform(127.981,133.575),r.uniform(13.571,14.811)
        k=r.randrange(8);sz=r.uniform(.88,1.549)
        green.instance(pool,k,'Pier / border planting %02d'%k,(*gg.pos(t,v),fz(t,v)),(sz,sz,sz*1.132),r.random()*tau,lambda:green.plant(k%6,r))

def corner():
    # Two storeys and a lower lean-to behind No 49. The east end already
    # belongs to the previous Park Street build. Do not cover that return.
    w=6.047;d=7.863
    r=Random(656842955)
    setgroup(GC,'No. 49  /  back lane return')
    with frame(*gg.xy(35.971,7.541),0,gg.theta+pi):
        A=Ashlar(w,27.93,37.491,WING)
        for j in range(3):
            x=(j+.513)*w/3
            if j==1:
                A.open(x,1.365,30.064,32.646,dark,.193,.16,trim=painted)
                panel(x,.087,30.117,1.312,2.462,blue_grey,True)
                mould(x,-.034,32.663,.681,.172,.211,.228,painted,14)
                for u in [-1,1]:bar(x+u*.739,-.077,31.356,.238,.237,2.562,painted)
                for k in range(2):box(x,-.137-k*.373,30.026-.164*k,1.89,.519,.171,cut[3])
                label('49',x,-.043,32.101,.123,brass)
            else:
                georgian(A,x,1.169,30.872,32.699,4,r,'west',.144)
            georgian(A,x,1.198,34.019,36.099,4,r,'key',.091)
        A.finish()
        for h,d0,t,M in [(30.219,.211,.327,painted),(33.568,.328,.225,painted),
            (33.742,.216,.114,painted),(36.88,.367,.297,painted),(37.286,.339,.168,coping)]:
            bar(w/2,-.047,h,w+.244,d0,t,M)
        outlet(.339,-.223,29.738,36.978,.76)
        with frame(0,d,0,-pi/2):
            A=Ashlar(d,27.939,37.499,WING)
            for j in range(4):
                x=(j+.483)*d/4
                georgian(A,x,1.29 if j!=2 else .78,34.039,36.131,4,r,'west',.137)
                if j!=1:georgian(A,x,1.155,31.091,32.878,4,r,'key',.131)
            A.finish()
            for h,L in [(33.553,.224),(36.837,.28),(37.24,.163)]:
                bar(d/2,-.058,h,d+.214,.325,L,painted)
            for x in (.389,d-.678):outlet(x,-.223,29.752,37.11,.199)
        box(w-.054,d/2,32.673,.122,d,9.627,WING)
        box(w/2,d-.054,32.673,w,.122,9.627,WING)
        box(w*.5,d*.5,37.468,w,d,.173,lead)
        hips(w*.5,d*.5,37.541,w-.148,d-.116,39.359,1.533,roofing[1])
        chimney(w-.567,d-.897,37.372,1.273,.711,2.059,WING,3)
        # A single line from the masonry return of No 1. Both small
        # brackets lie on the brick piers outside the sash openings.
        for x,y,z,dir in [(1.968,0.,36.123,-1),(.627,-15.604,35.873,1)]:
            box(x,y+dir*.061,z,.151,.159,.286,oldiron)
            for h in [-.093,.096]:cyl(x,y+dir*.146,z+h,.018,.037,tar,7)
            beam((x,y,z+.063),(x,y+dir*.267,z),.031,tar)
            beam((x,y,z-.119),(x,y+dir*.255,z),.021,tar)
            sphere(x,y+dir*.266,z,.051,.054,.052,patina,9,6)
        line=[]
        for j in range(37):
            u=j/36
            line.append((1.968-1.341*u,-.264-15.073*u,36.123-.629*sin(u*pi)-.25*u))
        for a,b in zip(line,line[1:]):beam(a,b,.013,tar,7)
def villas():
    r=Random(219374)
    setgroup(GC,'Brandon Villas  /  red brick corner')
    with frame(*gg.xy(159.241,16.693),0,gg.theta+pi):
        w=11.253;d=6.951
        A=Ashlar(w,38.74,51.29,SIDE)
        for j in range(2):
            for l in range(3):
                georgian(A,1.45+j*3.034,1.406,42.33+l*3.036,44.17+l*3.036,4,r,'key',.169)
        A.finish()
        for i in [0,1]:
            with frame(w if i else 0,0 if i else d,0,pi*.5 if i else -pi*.5):
                B=Ashlar(d,38.684,51.314,SIDE)
                for j in range(2):
                    for l in range(3):georgian(B,1.928+j*3.063,1.178,42.316+l*3.014,44.211+l*3.014,3,r,'key',.162)
                B.finish()
                bar(d/2,-.091,51.181,d+.343,.486,.261,coping)
        box(w*.5,d,44.39,w,.057,13.76,SIDE)
        box(w/2,d/2,51.34,w+.21,d+.22,.323,tread)
        hips(w/2,d/2,51.495,w+.271,d+.3,53.739,2.603,roofing[1])
        with frame(6.044,-5.609,0):
            W=w-6.044;D=5.682
            for i in range(3):
                n=W if i==0 else D
                with frame(*[(0,0),(W,0),(0,D)][i],0,[0,pi*.5,-pi*.5][i]):
                    A=Ashlar(n,38.728,50.66,WING)
                    for j in range(2):
                        x=n*(j+.5)/2
                        if i==0 and j==1:
                            A.open(x,1.325,41.618,43.916,dark,.218,.572)
                            panel(x,.097,41.659,1.264,2.222,BLUE)
                            mould(x,-.093,43.898,.67,.58,.194,.243,new,18)
                            harp(x,.109,43.917,1.229,.573,creamy)
                            for k in range(6):box(x,-.26-k*.362,41.537-k*.141,1.719,.479,.237,cut[k])
                        else:georgian(A,x,1.468,42.024,44.078,4,r,'west',.198)
                        for l in (0,1):
                            georgian(A,x,1.473,45.141+l*2.876,47.038+l*2.876,4,r,'key',.177)
                    A.finish()
                    for h in (44.613,50.596):bar(n*.5,-.02,h,n+.28,.438,.182,painted)
            box(W/2,D/2,50.648,W+.109,D+.148,.149,lead)
            hips(W/2,D/2,50.724,W+.123,D+.242,53.331,1.446,roofing[1])
            chimney(.371,D-.631,50.612,1.829,.744,3.711,WING,4,pi/2)
            outlet(.287,-.231,40.36,50.639,.412)
def build():
    for i in range(4):block(i)
    walls()
    corner()
    villas()
