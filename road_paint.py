"""Street by street marking plans, positive stations uphill from Unity Street.

Sources and limitations in road_markings.txt. Road paint is independent of the
traffic, leaves and inspection lids. Stationing is not the apparent centre of
the lanes. A left-hand bay moves the traffic line east on College Green.
"""
from math import hypot,ceil
from road_skin import (Inlay,edge,line,scale,plus,profile,world,local,
                       sd,smooth,at,COURSE,FILM,STUD,asphalt)
from road_type import along,towards

class Finish:
    def __init__(self):
        from kit import mat
        self.white=mat('Thermoplastic  /  worn traffic white','E3DFD1','marking.chalk')
        self.renewed=mat('Thermoplastic  /  renewed crossing','E9E6DC','marking.new')
        self.ochre=mat('Thermoplastic  /  restricted','EABF48','marking.ochre')
        self.straw=mat('Thermoplastic  /  faded cab rank','DABE73','marking.faded')
        self.bus=mat('Thermoplastic  /  stop cage','F0CE64','marking.ochre')
        self.biscuit=mat('HFS  /  buff aggregate','94806A','asphalt.buff')
        self.oxide=mat('Stop pad  /  red aggregate','984B3B','asphalt.red')
        self.pale=mat('Pedestrian crossing  /  inset square','CDC9B9','marking.new')

def yellow(layer,a,b,side,material,width=.062,start=False,end=False,kerb=None):
    r=kerb or (lambda k:edge(k,side))
    offsets=[.185,.185+width*2.]
    for off in offsets:
        layer.strip(a,b,plus(r,-side*off),width,material,step=.43)
    for s,cap in ((a,start),(b,end)):
        if cap:
            t=s+(.5*width if s==a else -.5*width)
            d=scale(r,s)
            layer.stroke([(t,d-side*(offsets[0]+.61*width)),(t,d-side*(offsets[1]-.61*width))],width,material)

def return_lines(layer,coords,material,width=.062):
    # Control points are on the kerb centre. The first point is on the
    # low-station branch running away from the junction, or vice versa.
    for k in [.185,.185+width*2.]:
        axis=[(s+u*k,d+v*k) for s,d,u,v in coords]
        layer.stroke(axis,width,material)
def giveway(layer,a,b,d,material,centre=None,sign=1):
    for step in (0,.278):
        t=d+sign*step
        x=a
        while x<b-.09:
            layer.stroke([(x,t),(min(x+.585,b),t)],.186,material)
            x+=.88
    if centre is not None:
        # A hollow, inverted triangle follows the exit lane, not the through road.
        x=centre
        a=d+sign*1.26;b=d+sign*3.438
        out=[(x,a),(x-.706,b),(x+.706,b)]
        inn=[(x,a+sign*.51),(x-.484,b-sign*.151),(x+.484,b-sign*.151)]
        for i in range(3):
            layer.patch([out[i-1],out[i],inn[i],inn[i-1]],material,weights=[-1.,-1.,1.,1.])
def pins(layer,a,b,inner,kerb,material,width=.082,on=.60,gap=.60,split=True,transform=smooth):
    span=abs(b-a);n=max(1,round((span-on)/(on+gap)))
    step=(span-on)/n
    layer.dashes(a,b,inner,width,on,step-on,material,transform)
    for s in (a,b):
        j=s+width*.5*(1 if s==a else -1)
        near=scale(inner,j)
        target=scale(kerb,j)
        side=1 if target>near else -1
        if split:
            layer.stroke([(j,near+side*width*.584),(j,near+side*.584)],width,material,transform=transform)
            layer.stroke([(j,target-side*.59),(j,target)],width,material,transform=transform)
        else:layer.stroke([(j,near+side*width*.584),(j,target)],width,material,transform=transform)

def zag(layer,start,end,centre,count,white,phase=1,amp=.207,cap=False,cap_end=True):
    pts=[]
    for i in range(count+1):
        t=start+(end-start)*i/count
        d=scale(centre,t)
        pts.append((t,d+phase*(1 if i%2==0 else -1)*amp))
    layer.stroke(pts,.102,white,transform=smooth)
    for k,flag in ((start,cap),(end,cap_end)):
        if not flag:continue
        d=scale(centre,k)
        shift=(1 if k==end else -1)*(1 if end>start else -1)
        u=k+.072*shift
        layer.stroke([(u,d-.292),(u,d+.292)],.106,white,transform=smooth)

def crossing(layer,m,s,axis=0,span=4.,n=(8,8),approach=1.93,centres=None,
             limit=None,stop=True):
    """Signal-controlled crossing. Stop lines on approach halves only.
    A terminal bar on the departure-side zig-zag, two transverse rows of
    individual flush studs. No broad zebra stripes at a signal crossing.
    """
    paint=m.renewed
    if limit is None:limit=lambda s,j:edge(s,j)
    for j,num in zip((-1,1),n):
        row=s+j*span/2
        left,right=[limit(row,side)-.262*side for side in (-1,1)]
        count=ceil((right-left)/.595)+1
        for k in range(count):
            d=left+(right-left)*k/(count-1)
            h=.060
            layer.patch([(row-h,d-h),(row-h,d+h),(row+h,d+h),(row+h,d-h)],m.pale,STUD)
        stopline=row+j*approach
        if stop:
            layer.stroke([(stopline,scale(axis,stopline)+j*.01),(stopline,limit(stopline,j)-j*.185)],.223,paint)
        t=stopline+j*.148
        if num:
            centre=axis if centres is None else centres[0 if j<0 else 1]
            zag(layer,t,t+j*num*1.995,centre,num,paint,j,.211)
            for off in (-1,1):
                f=lambda a:limit(a,off)-off*.527
                v=t if off==j else row+j*.5
                pieces=num if off==j else num+1
                zag(layer,v,t+j*num*1.995,f,pieces,paint,off,.213,off!=j)

def busbox(layer,m,a,b,side,inner,centres,back=None,text_offset=None,transform=smooth):
    # One cage, several stopping positions. Faded dashed lip and heavier clearway.
    curb=back if back is not None else (lambda t:edge(t,side)-side*.228)
    layer.strip(a,b,curb,.174,m.bus,transform=transform)
    pins(layer,a,b,inner,plus(curb,-side*.094),m.bus,.102,.62,.58,False,transform)
    d=text_offset if text_offset is not None else lambda x:(scale(curb,x)+scale(inner,x))*.5
    for loc in centres:
        for word,fac,span in [('BUS',1,1.564),('STOP',-1,2.019)]:
            towards(layer,word,loc-side*fac*1.277,d,-side,span,1.57,m.bus,.158,transform)
def rank(layer,m,a,b,side,inner,labels):
    def r(s):return edge(s,side)-side*.381
    pins(layer,a,b,inner,r,m.straw,.061,.527,.565)
    for t in labels:along(layer,'TAXIS',t,plus(inner,-side*.329),side,1.642,.375,m.straw,.118)

TAXI=profile((-90,-2.491),(-79,-2.435),(-72,-2.211),(-67.2,-2.152),(-65.55,-2.26),(-64.55,-2.342),(-63.4,-2.397),
             (-58,-2.604),(-53.5,-2.762),(-51.9,-2.798))
P1=profile((-52,-1.859),(-48.6,-1.917),(-46.8,-1.89),(-43.8,-1.775),
           (-41.2,-1.62),(-39.2,-1.476),(-37.7,-1.44),(-34.6,-1.376),
           (-31.1,-1.382),(-27.12,-1.324),(-23,-1.388),(-17.6,-1.463),(-10.5,-1.552))
CENTRE=profile((-92,0),(-85,.16),(-77,.845),(-66,1.218),(-60.31,1.138),(-54.8,.998),
               (-51.8,.833),(-49.9,.796),(-44.8,.629),(-41.28,.613),(-38.5,.653),
               (-36.55,.696),(-33.4,.688),(-30.6,.744),(-27.65,.874),(-24.2,1.078),
               (-19,.851),(-12,.537),(-6,.17),(-3,-.013),(7,-.081),(14,-.122))
def green(m):
    lane=Inlay('Inlay • College Green  /  TAXIS')
    # Two restricted lines and the yellow rank beside the Green.
    outer=profile((-93,-4.60),(-81,-4.6),(-73,-4.526),(-68.8,-4.313),(-66.4,-4.206),
                  (-64.1,-4.366),(-60.4,-4.549),(-56.3,-4.601),(-51.8,-4.606))
    yellow(lane,-92.,-51.86,-1,m.ochre,.056,end=True,kerb=outer)
    rank(lane,m,-83.565,-51.991,-1,TAXI,[-73.539,-63.174,-54.836])
    yellow(lane,-84.33,-48.69,1,m.ochre,.061,end=True)
    pins(lane,-48.56,-27.97,2.296,4.423,m.white,.065,.586,1.437)
    yellow(lane,-27.84,-3.861,1,m.ochre,.062,start=True)
    lane.commit()
    pad=Inlay('Inlay • P1  /  College Green')
    curb=profile((-52,-4.364),(-48,-4.339),(-42,-4.267),(-38,-4.14),
                 (-33,-4.098),(-26,-4.14),(-19,-4.24),(-10,-4.323))
    pad.course(-51.722,-9.82,plus(curb,-.142),plus(P1,.009),m.oxide,transform=smooth)
    busbox(pad,m,-51.696,-9.849,-1,P1,[-42.46,-33.286,-20.65],curb,
           profile((-45,-2.978),(-42,-2.952),(-39,-2.836),(-32,-2.729),(-22,-2.814),(-17,-2.89)))
    yellow(pad,-9.72,-3.711,-1,m.ochre,.062,start=True,end=True)
    pad.commit()
    centre=Inlay('Inlay • College Green  /  traffic line')
    for a,b in [(-92.108,-88.748),(-86.681,-83.309),(-81.17,-77.769),(-75.615,-72.012),
                (-69.96,-66.297),(-64.071,-60.309),(-58.116,-54.731),(-52.906,-49.838),
                (-48.011,-44.715),(-43.547,-41.128),(-39.515,-36.521),(-34.971,-32.887),
                (-30.95,-28.573),(-27.414,-23.417),(-21.97,-17.97),(-16.494,-12.48),(-10.92,-6.91)]:
        centre.strip(a,b,CENTRE,.105,m.white,transform=smooth)
    centre.commit()

def unity(m):
    lane=Inlay('Inlay • Unity Street  /  give way and returns')
    return_lines(lane,[(-3.84,4.6,0,-1),(-3.309,4.696,.349,-.937),(-2.852,4.976,.667,-.745),
            (-2.526,5.399,.884,-.464),(-2.373,5.909,.997,-.106),(-1.913,10.22,.997,-.106)],m.ochre)
    return_lines(lane,[(5.27,4.466,0,-1),(4.667,4.599,-.416,-.91),(4.172,4.969,-.763,-.646),
            (3.872,5.51,-.957,-.289),(3.821,6.124,-.994,.123),(4.34,10.22,-.994,.123)],m.ochre)
    giveway(lane,-2.332,.663,4.473,m.white,-.598)
    lane.stroke([(.737,4.668),(.857,5.913),(1.043,7.61)],.095,m.white)
    lane.stroke([(1.207,9.012),(1.467,11.14)],.095,m.white)
    lane.commit()
    cross=Inlay('Inlay • Frogmore  /  studs and controlled area')
    # The channel at the small side-road mouth continues the through kerb.
    def limit(t,j):return min(4.601,edge(t,1))-.21*max(0,min(1.,1.-abs(t+3.25)/3.)) if j>0 else edge(t,-1)
    cc=profile((-4,.045),(4,-.061),(16.58,-.134),(23,-.104),(32.9,-.059))
    crossing(cross,m,16.58,cc,span=4.137,n=(8,6),approach=1.91,limit=limit)
    cross.commit()

def plan():
    m=Finish()
    green(m)
    unity(m)
