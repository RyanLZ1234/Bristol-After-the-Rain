"""Roof returns, chimneys and plant. Lidar-derived placement with
interpretative, editable geometry in the local axes of each building.
"""
from north_fabric import *
from north_domain import CACHE
from collections import defaultdict
from north_royal import Ashlar
cabinets=colours('Roof housings','737777 706B68 888780 9C9F9F A2A8A7 555F62 999A94 777679','metal')
surrounds=colours('Exposed roofing','696660 7F7973 777B7A 605F58 75736A 7C7469','concrete')
leadwork=m('Lead flues','878C8B','metal')
clad=m('Chemistry / buff brick','B98961','brick')
plaster=m('Off-white terracotta','C6B79C','trim')
night=m('Anodised channels','2E3438','metal')
slateblue=m('Blue skylights','525D64','window')
@lru_cache(None)
def rows():
    data=defaultdict(list)
    for key,j,pts in json.loads((CACHE/'skyline.json').read_text(encoding='utf8')):
        data[key].extend(pts)
    return data
def table(w,d,h,cl):
    box(0,0,h*.496,w,d,h+.02,cl)
    box(0,0,h-.025,w+.112,d+.112,.079,lead)
    box(0,0,.059,w+.179,d+.179,.139,strap)
def plant(w,d,h,r,upper=False):
    col=r.choice(cabinets)
    table(w,d,h,r.choice(surrounds) if upper else col)
    if h>.65:
        # Louvred covers behind the top of the weather screen.
        for j,(x,y,a,span) in enumerate([(0,-d*.5,0,w),(w*.5,0,pi/2,d),(0,d*.5,pi,w),(-w*.5,0,-pi/2,d)]):
            with frame(x,y,0,a):
                if span>.89:
                    b=span-.447
                    z=h-.214
                    t=max(.254,h-.912)
                    bar(0,-.017,(z+t)*.5,b,.052,z-t,strap)
                    for zz in np.arange(z-.022,t,-.076):bar(0,-.062,zz,b,.06,.043,lead)
                if upper:
                    for v in np.arange(-span*.5+.12,span*.5-.06,1.769):
                        bar(v,-.054,h*.5,.127,.181,h,col)
        if upper:
            box(0,0,h+.021,w-.239,d-.233,.094,r.choice(felt))
            if h>2 or w>6:
                for a in np.linspace(-w*.5+.33,w*.5-.33,round(w/.62)):box(a,0,h+.077,.019,d-.24,.039,zinc)
def ac(w,d,h,r):
    table(w,d,h,r.choice(cabinets))
    n=max(1,min(3,round(w/d)));rad=min(.422,.361*d,.382*w/n)
    for j in range(n):
        x=(j+.5-n/2)*w/n
        cyl(x,0,h+.01,rad,.057,iron,12)
        cyl(x,0,h+.059,rad*.248,.057,chrome,8)
        for u in range(6):
            box(x,0,h+.068,rad*1.982,.018,.024,zinc,u*pi/6)
    for z in np.arange(.242,h-.166,.097):
        bar(0,-.5*d-.024,z,w-.241,.061,.027,lead)
def monitor(w,d,h,r):
    H=max(.224,h-.38*d)
    table(w,d,H,zincdark)
    face([(-w*.5,-d*.5,H),(w*.5,-d*.5,H),(w*.5,0,h),(-w*.5,0,h)],slateblue)
    face([(w*.5,d*.5,H),(-w*.5,d*.5,H),(-w*.5,0,h),(w*.5,0,h)],r.choice([slateblue,glass]))
    for X in (w/2,-w/2):face([(X,-d*.5,H),(X,d*.5,H),(X,0,h)],anthracite)
    for x in np.linspace(-w*.5,w*.5,max(2,round(w/.722))):
        for side in (-1,1):
            beam((x,side*d*.5,H),(x,0,h),.039,zincdark,5)
    box(0,0,h,w+.116,.111,.077,zinc)
def funnel(w,d,h):
    # Four broad lead-clad, spirally seamed funnels, not a forest of
    # generic stacks. Heights follow the local peaks with a low stone cap.
    r=.442*min(w,d);H=h*.445
    table(w+.733,d+.657,H,clad)
    cyl(0,0,H+.187,r*1.085,.429,plaster,24)
    cyl(0,0,(H+h)*.5,r,h-H,leadwork,24,r*.824)
    cyl(0,0,h-.113,r*.851,.237,silver,24)
    cyl(0,0,h+.004,r*.746,.019,dark,24)
    for a in np.arange(14)*tau/14:
        last=None
        for t in np.arange(9)/8:
            ang=a+t*.931
            b=r*(1.-.176*t)
            pt=b*cos(ang),b*sin(ang),H+t*(h-H)
            if last:beam(last,pt,.037,zinc,5)
            last=pt
    for u in np.linspace(-r*.488,r*.488,5):box(u,0,h+.044,.054,r*1.238,.041,lead)
def build(p):
    r=Random(p['i']+95264)
    for kind,x,y,z,w,d,h in rows().get(p['i'],[]):
        if p['i']==-3923859 and abs(z-93.94)<.01:
            # New parapet and stepped plant room on the west crossing.
            # Keep the original lidar peaks of the remaining installations.
            if -24.9<x<-14. and -28.<y<41.5:continue
            h+=z-92.407
            z=92.407
        a=0.
        if d>w:w,d=d,w;a=pi/2
        with frame(x,y,z,a):
            if kind=='shaft':funnel(w,d,h)
            elif kind=='stack':
                chimney(0.,0.,.005,min(2.365,w),min(.755,d),max(.424,h-.405),r.choice(bricks),min(5,max(2,round(w/.477))))
                box(0,0,.046,min(2.387,w)+.235,min(.755,d)+.236,.131,lead)
            elif kind=='light':monitor(w,d,h,r)
            elif kind=='air':ac(w,d,h,r)
            else:plant(w,d,h,r,kind=='upper')
    if p['i']==48570557:carpark()
def parapets(p,q,c):
    typ,e,t,k,z=q['profile']
    if k!='flat' or typ in ('frytower','tower','link','tank','service','canopy','belfry','queens','atrium') or q['area']<24.:return
    height=.432 if typ not in MODERN else .297
    for a,b,x,y,l,g0,g,g1,covered,*rest in q['walls']:
        w=hypot(x-a,y-b)
        if w<.053 or covered>=t-.196:continue
        with frame(a,b,t,atan2(y-b,x-a)):
            box(w*.5,.104,height/2,w+.087,.257,height+.036,c.wall)
            box(w*.5,.116,height+.031,w+.106,.314,.091,lead if typ in MODERN else coping)
            box(w*.5,.264,.068,w+.085,.107,.178,strap)
            if typ in ('senate','nano','biomed','chemhigh','synthetic','lab','chem','extension','parking','life','queenwest') and w>3.32:
                railing(.074,w-.074,.141,height,height,.75,.016,1.245,zincdark)


def chemistry(k,w,z,e,r):
    """Cantock's Close. The long curve is split by brick bays at
    mapped offsets. Stock brick, lead spandrels and deep black returns."""
    W=Ashlar(w,z,e,clad)
    riser=k in (33,38,43,48,52)
    corner=k in (56,57,58,59,60,61,62,63,64,67,68,69,70)
    stair=k in (2,6,10,72)
    if k==66:
        for j in range(5):
            for s in (61.481,65.392,69.309,73.242):
                if s>z:W.open(w*(j+.5)/5,.664,s,s+1.601,r.choice(pane),.281)
            X=w*(j+.5)/5
            if j in (1,3):
                with frame(X,-.021,75.634,0,0,pi*.5):
                    cyl(0,0,0,.462,.171,night,22)
                    cyl(0,0,.112,.385,.087,glass,22)
    elif w>1.465:
        for j,u in enumerate([55.511,59.661,63.638,67.611,71.566]):
            if u<z+.057:continue
            A=u+.021;B=u+2.618
            if riser:
                if j!=1:continue
                width=.814;A=u+.759
            else:
                width=w-.519 if not corner else w-.162
            D=.287 if stair else .176
            W.open(w/2,width,A,B,r.choice(pane),D,trim=clad)
            x=w*.5
            upper_lights(x,D-.056,A,B,width,max(2,round(width/.926)),night,.084)
            bar(x,D-.048,B-.566,width,.065,.041,night)
            bar(x,-.042,A-.038,width+.101,.331,.073,coping)
            if not stair and not riser and not corner and (28<=k<=55 or w>4.13):
                bar(x,.026,B+.685,w+.029,.157,1.25,zinc)
                for v in np.arange(.103,w-.043,.391):bar(v,-.093,B+.691,.033,.083,1.224,lead)
            if stair and j==4:
                bar(x,-.223,74.549,w+.305,.762,.126,lintel)
    for h,H in [(59.16,.143),(74.89,.13),(76.17,.248)]:
        if h>z and (not riser or h>75):bar(w*.5,-.099,h,w+.089,.377,H,plaster)
    W.finish()

def carpark():
    """Lines and concrete upstands on the different roof decks."""
    for z,y,Y in [(49.25,-5.61,40.56),(35.49,-43.52,-9.53)]:
        n=int((Y-y)/2.443)
        for x in (-17.44,-2.9,2.19,15.914):
            u=1 if x in (-17.44,2.19) else -1
            box(x,((y+Y)/2),z+.015,.113,Y-y,.025,stain)
            for j in range(n):
                a=y+j*(Y-y)/n
                box(x+u*2.261,a,z+.012,4.514,.085,.022,white)
                box(x+u*.748,a+.92,z+.079,.185,1.25,.161,stain)
        for x in [-18.46,19.11]:
            for j in range(4):
                yy=y+3.19+j*(Y-y-6.)/3
                cyl(x,yy,z+2.007,.053,4.022,lead,8)
                box(x,yy,z+4.02,1.115,.241,.126,zincdark)
    for x in (-5.778,3.384):
        box(x,24.432,49.527,2.009,6.411,.608,surrounds[2])
        box(x,24.432,49.871,1.764,6.227,.107,dark)
        for d in np.arange(-2.91,3.02,.229):box(x,24.432+d,49.933,1.823,.052,.064,silver)
