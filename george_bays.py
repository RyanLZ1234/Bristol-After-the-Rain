"""The small-plot terrace upslope of the Georgian House museum. Canted
two-storey bays are cut into the façade at every return. Reversed curves
and small horizontal shoulders are swept in stone above the brick arches.
"""
from george_fabric import *
from george_paty import heel,bridge,oldred,grilles
BRASS=m('Great George / old brass','9F8547','metal')
butter=colours('Yellow facing brick','AC9169 AA926F B79E78 9A855F B19370 AA8E69 A28E65','brick.school')
frames=colours('Bay / previous joinery','D2C7AC DAD6C7 C5B9A8 E1DBC7 D9CFBF BCB4A3 DDD1BF','paint')
paint=colours('Bay / mineral paint','CDBD9D CBBB9F BCA488 CBB997 998264 C4AB91 BFAA83','stone.rustic')
doors=colours('Bay / enamel','263F41 48363B 5B5F60 38312E 324235 264653 A89E8A','paint')
railcoat=m('Area / black','303232','iron.forged')
corn=m('Area / flags','70665A','stone.coping')
crown=m('Bay / keys','A9987E','stone.coping')
TRACES=(46.718,47.321,47.873,48.35,48.875,49.406,50.0)
def ledge(w,z,M):
    for h,d,t,matl in [(0.,.302,.14,M),(.117,.349,.062,coping),(-.123,.233,.131,M)]:
        bar(w/2,-.032,z+h,w+.046,d,t,matl)
def segment(A,x,b,Z,w,framecolour,r,blind=0.,transom=False):
    A.open(x,w,b,Z,r.choice(pane),.184,trim=framecolour)
    h=Z-b;H=Z-.582 if transom else (Z+b)*.5
    for s in (-1,1):
        a=x+s*(w*.5-.037)
        bar(a,.111,(b+Z)*.5,.078,.131,h-.018,framecolour)
    for q in [b+.052,H,Z-.052]:bar(x,.097,q,w,.09,.104 if q==H else .071,framecolour)
    if blind:
        hi=b+blind*(H-b)
        bar(x,.153,(b+hi)*.5,w-.086,.039,hi-b,blindmat)
        for k in range(round((hi-b)/.042)):
            bar(x,.133,b+.019+k*.042,w-.088,.022,.008,beige)
    bar(x,-.036,b-.049,w+.168,.252,.102,M_sill)
beige=m('Terrace / beige','B6AC99','paint')
blindmat=m('Terrace / behind','887F70','fabric')
M_sill=m('Terrace / old sills','A59783','stone.bath')
def curve(p,q,u,v,n=7):
    P,Q,U,V=map(np.array,(p,q,u,v))
    return [tuple(P*(1-t)**3+3*Q*t*(1-t)**2+3*U*t*t*(1-t)+V*t**3) for t in np.arange(1,n+1)/n]
def ogee(w,z,body,M):
    # A continuous perimeter. Vertical drops are real stone faces.
    path=[(0.,z),(.312,z)]
    path+=curve(path[-1],(.812,z),(.731,z+.737),(1.247,z+.737))
    path+=[(1.247,z+1.012),(1.694,z+1.012)]
    path+=curve(path[-1],(1.809,z+1.631),(2.725,z+1.39),(2.731,z+2.072),10)
    path.extend([(2.731,z+2.158),(w*.5,z+2.158)])
    path+=[(w-x,h) for x,h in path[-2::-1]]
    # Extrude its full return back to the roof. Split at the central axis
    # to avoid slivers at the two ledges under the parapet.
    for (a,b),(u,v) in zip(path,path[1:]):
        if u-a>.0001:
            face([(a,0,z-.146),(u,0,z-.146),(u,0,v),(a,0,b)],body)
            face([(a,.345,z-.146),(a,.345,b),(u,.345,v),(u,.345,z-.146)],body)
        face([(a,0,b),(u,0,v),(u,.345,v),(a,.345,b)],body)
        slope((a,.146,b+.058),(u,.146,v+.058),.48,.123,corn,-.023)
        slope((a,.157,b+.139),(u,.157,v+.139),.521,.046,coping,-.017)
    for s in (-1,1):
        x=w/2+s*(w/2-.21)
        box(x,.092,z+.127,.443,.433,.404,crown)
        box(x,.079,z+.319,.487,.467,.081,corn)
    bar(w/2,-.018,z+.493,.188,.087,.61,grey)
    for i in range(3):bar(w/2-.05+.05*i,-.079,z+.497,.018,.057,.505,tar)
    box(w/2,.108,z+2.207,.938,.527,.123,corn)
def window_bay(idx,z,z1,z2,r):
    M=paint[idx]
    bx=2.062
    points=[(bx-1.742,.011),(bx-.989,-.998),(bx+.989,-.998),(bx+1.742,.011)]
    # The outside is three genuinely inclined window planes and complete side reveals.
    for j,(a,b) in enumerate(zip(points,points[1:])):
        w=dist(a,b)
        with frame(*a,0,atan2(b[1]-a[1],b[0]-a[0])):
            A=Ashlar(w,z-.46,z2-.085,M)
            col=frames[idx];n=2 if j==1 else 1
            for k in range(n):
                x=w*(k+.5)/n
                width=w/n-.153 if n==2 else w-.273
                for t,top,i in [(z+.441,z1-.51,0),(z1+.359,z2-.427,1)]:
                    segment(A,x,t,top,width,col,r,
                            (0. if i or idx in (1,4) else [1.,.755,.902,.61,.888,.671,.92][idx]),True)
            A.finish()
            for h in (z1,z2-.041):ledge(w,h,M)
            bar(w/2,-.028,z+.25,w,.167,.173,M)
            bar(w/2,-.023,z-.111,w,.133,.097,M)
            if j==1:
                A=Ashlar(w,z-4.443,z-.461,basecourse)
                segment(A,w/2,z-2.306,z-.774,w-.573,r.choice([frames[idx],graphite]),r)
                for u in range(7):
                    box(w/2+(u-3)*.176,-.049,z-1.542,.024,.044,1.526,railcoat)
                A.finish()
            else:skin(0,w,z-4.443,z-.461,basecourse)
    prism(points,z2-.076,z2+.072,coping)
    prism(points,z2+.072,z2+.087,lead)
def waste(x,y,z,mark,r):
    M=r.choice(bincol)
    with frame(x,y,z,r.uniform(-.231,.269)):
        a=.246;b=.308
        p=[(s*a,t*b) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        mesh([(u*f,v*f,h) for h,f in ((.141,.807),(.987,1.)) for u,v in p],
             [(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],M)
        box(0,0,.977,.546,.651,.088,M)
        box(0,.01,1.045,.501,.592,.061,M)
        beam((-.26,.341,1.001),(.264,.341,1.001),.021,iron)
        for s in [-1,1]:
            beam((s*.115,.166,.126),(s*.238,.166,.126),.123,dark,12)
            box(s*.17,-.184,.096,.049,.053,.211,M)
        label(str(mark),0,-.325,.742,.137,cream_white,0,.239)
bincol=colours('Refuse','343738 242C26 293334 2C3030','paint')
cream_white=m('Bin / paint','C4C4AF','paint')

def main(idx):
    mark=9+idx*2
    a=86.344+6.182*idx
    w=6.182
    dep=7.974+.0951*idx
    d=12.171
    Z=TRACES[idx]
    z=heel(a+4.827)+(.491,.564,.459,.584,.537,.495,.532)[idx]
    z1=z+3.409;z2=z1+3.314
    # Do not equate the roof with the stepped Dutch parapet.
    r=Random(491+mark);body=butter[idx];M=paint[idx]
    setgroup(GC,'No. '+str(mark)+'  /  Canted bay and stepped gable')
    with frame(*gg.xy(a,-dep),0,gg.theta):
        control('Great George Street '+str(mark),4.863,-.028,z)
        x=4.89
        A=Ashlar(w,z-5.655,z1,M)
        A.gaps.append((.366,3.728,z-3.924,z1))
        A.open(x,1.217,z,z+2.881,dark,.206)
        panel(x,.143,z,1.176,2.268,doors[idx])
        bar(x,.113,z+2.59,1.187,.078,.562,glassdoor)
        bar(x,.064,z+2.247,1.208,.081,.091,frames[idx])
        bar(x,-.043,z-.033,1.31,.447,.084,cut[1])
        for s in [-1,1]:
            bar(x+s*.613,.054,z+1.426,.071,.127,2.852,frames[idx])
            for j in range(9):
                l=x+s*.86
                bar(l,-.035,z+.037+j*.396,.412,.142,.384,M)
            bar(x+s*.72,-.087,z+1.44,.182,.207,2.918,M)
        bar(x,-.034,z+2.943,1.73,.201,.124,M)
        box(x,-.021,z+3.141,.273,.245,.204,iron)
        sphere(x,-.156,z+3.117,.11,.11,.086,alabaster,8,4)
        label(str(mark),x,.037,z+1.579,.084,BRASS,max_width=.266)
        if idx in (0,2,5):
            for n in range(2):
                b=z+1.225-.258*n
                bar(4.012,-.14,b,.353,.237,.214,graphite)
                bar(4.012,-.28,b+.031,.249,.057,.031,BRASS)
        A.finish()
        # Rank of painted ashlar ground storeys behind the projecting bays.
        for h in [z1]:
            bar(w/2,-.04,h,w,.28,.207,M)
            bar(w/2,-.076,h+.142,w,.381,.105,coping)
        ht=z2+2.783
        C=Ashlar(w,z1,ht,body)
        C.gaps.append((.365,3.762,z1,z2-.092))
        segment(C,4.874,z1+.372,z2-.741,1.08,frames[idx],r)
        bar(4.874,-.061,z2-.653,1.373,.177,.184,crown)
        for s in [-1,1]:
            u=w*.5+s*.588
            H=z2+2.006
            C.open(u,1.032,z2+.316,H,r.choice(pane),.123,.246,trim=M)
            sash(u,.937,z2+.374,H,.12,r,frames[idx],nx=1,ny=2,arch=.247)
            mould(u,-.038,H,.53,.261,.142,.172,M,15)
            for n in (-1,1):bar(u+n*.566,-.028,z2+1.201,.107,.122,1.757,M)
        C.finish()
        bar(w*.5,-.046,z2+.237,2.757,.284,.143,M)
        for x0 in (.131,w-.131):
            for j in range(17):
                bar(x0,-.024,z1+(j+.5)*(ht-z1)/17,.249,.187,(ht-z1)/17-.011,crown if j%3 else M)
        ogee(w,ht+.143,body,M)
        window_bay(idx,z,z1,z2,r)
        frontbase=ht-.371
        # Pitched slate meets the back of the parapet and steps at party lines.
        ridge=Z
        for side,y in enumerate([.097,d]):
            face([(0,y,frontbase),(w,y,frontbase),(w,d*.414,ridge),(0,d*.414,ridge)][::1-2*side],r.choice(roofing))
            for X in (.092,w-.092):
                slope((X,y,frontbase+.044),(X,d*.414,ridge+.076),.226,.159,oldred)
                slope((X,y,frontbase+.174),(X,d*.414,ridge+.193),.287,.092,lead)
        beam((0,d*.414,ridge),(w,d*.414,ridge),.089,lead,9)
        for k in (0,1):
            X=w if k else 0.
            side=oldred
            face([(X,0,z-6.366),(X,d,z-6.366),(X,d,frontbase),(X,d*.414,ridge),(X,0,frontbase)][::2*k-1],side)
            if not k and idx==0:
                with frame(0,d,0,-pi*.5):
                    for v in [z+.526,z1+.682]:
                        bar(d*.387,-.068,v+.951,1.177,.174,2.081,archstone3)
                        sash(d*.387,.986,v,v+1.886,-.143,r,frames[0],2,3)
            bar(X,-.024,z-1.862,.235,.365,3.79,basecourse)
        bar(w/2,.019,frontbase-.098,w,.337,.262,dark)
        chimney(w-.359,d*.503,frontbase-.153,2.426,.687,ridge-frontbase+1.199,oldred,5,pi/2)
        if idx%3:chimney(w-.361,d*.866,frontbase-.342,1.384,.687,ridge-frontbase+.359,oldred,3,pi/2)
        with frame(w,d,0,pi):
            C=Ashlar(w,z-6.366,frontbase,oldred)
            for i,X in enumerate([1.441,w-1.654]):
                for l,b in enumerate([z-2.861,z+.449,z1+.376,z2+.267]):
                    segment(C,X,b,b+(1.714 if l>1 else 1.932),1.411,frames[idx],r)
            C.finish()
            bar(w/2,-.041,frontbase-.031,w,.357,.21,lead)
            outlet(w-.182,-.114,z-3.489,frontbase)
        outlet(3.917,-.14,z-1.743,z2-.126,.018,frames[idx] if idx in [0,1,3] else tar)
        bridge(a,w,dep,4.89,1.171,z,r,True)
        if idx in (0,1,2,4,5):
            x0=[3.668,5.855,3.773,0.,5.89,3.764,0.][idx]
            gy=6.091-dep-gg.zero(a+x0)-.662
            waste(x0,gy,heel(a+x0)+.01,mark,r)
            if idx==2:waste(3.046,gy+.097,heel(a+3.046)+.013,mark,r)
archstone3=m('Bay / ashlar','8E785D','stone.ashlar')
def build():
    for i in range(7):main(i)
