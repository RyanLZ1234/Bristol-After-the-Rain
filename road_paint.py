"""Street by street marking plans, positive stations uphill from Unity Street.

Sources and limitations in road_markings.txt. Road paint is independent of the
traffic, leaves and inspection lids. Stationing is not the apparent centre of
the lanes. A left-hand bay moves the traffic line east on College Green.
"""
from math import hypot,ceil
from road_skin import (Inlay,edge,line,scale,plus,profile,world,local,
                       sd,smooth,at,COURSE,FILM,STUD,asphalt)
from road_type import along,towards,across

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
        self.brick=mat('Stop pad  /  exposed aggregate on the viaduct','7F483F','asphalt.bus')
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
    from street_curve import returned
    for k in [.185,.185+width*2.]:
        layer.stroke(returned(coords,k),width,material,transform=at)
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
             limit=None,stop=True,mouth=None):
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
                end=t+j*num*1.995
                if mouth and (j,off) in mouth:
                    end,pieces=mouth[j,off]
                    zag(layer,v,end,f,pieces,paint,off,.213,off!=j,False)
                else:zag(layer,v,end,f,pieces,paint,off,.213,off!=j)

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
    yellow(lane,-27.84,-3.841,1,m.ochre,.062,start=True)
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

def turn_left(layer,paint):
    # Viewed from Unity Street. The exit lane bends to the driver's left
    # before the stop line. The turn and shaft share a mitred seam.
    def xy(x,d):return (-.501+.083*(d-7.7)+x,d)
    bend=[(.125,12.936),(.125,9.221),(.108,8.946),(.039,8.731),(-.091,8.551),
          (-.224,8.396),(-.389,8.301),(-.553,8.301)]
    layer.stroke([xy(x,y) for x,y in bend],.275,paint)
    # Two separate swept tips so the point has a concave rear notch.
    tip=xy(-1.201,8.301)
    p=xy(-.554+.083*.141,8.160)
    q=xy(-.554-.083*.141,8.442)
    for a,b in [(xy(-.257,7.644),p),(p,q),(q,xy(-.357,8.958))]:
        layer.patch([tip,a,b],paint,weights=[-1.,1.,1.])

def unity(m):
    lane=Inlay('Inlay • Unity Street  /  stop bar and left turn')
    return_lines(lane,[(-3.84,4.6,0,-1),(-3.309,4.696,.349,-.937),(-2.852,4.976,.667,-.745),
            (-2.526,5.399,.884,-.464),(-2.373,5.909,.997,-.106),(-1.913,10.22,.997,-.106),
            (-1.749,11.96,1,0),(-1.618,15.078,1,0),(-1.59,19.142,1,0)],m.ochre)
    return_lines(lane,[(5.27,4.466,0,-1),(4.667,4.599,-.416,-.91),(4.172,4.969,-.763,-.646),
            (3.872,5.51,-.957,-.289),(3.821,6.124,-.994,.123),(4.34,10.22,-.994,.123),
            (4.515,11.96,-1,0),(4.711,15.21,-1,0),(4.81,20.1,-1,0)],m.ochre)
    # 3 Unity St, September 2025. Octagonal sign, solid bar, no-right-turn
    # roundel and a direction arrow. The STOP *word* is on St George's Road.
    lane.stroke([(-2.472,4.417),(.739,4.417)],.294,m.renewed)
    lane.dashes(.876,3.756,4.385,.126,.528,.385,m.white)
    turn_left(lane,m.renewed)
    lane.stroke([(.734,4.647),(.857,5.913),(1.043,7.61)],.095,m.white)
    lane.stroke([(1.207,9.012),(1.467,11.14)],.095,m.white)
    lane.stroke([(1.578,13.078),(1.643,16.308)],.095,m.white)
    lane.stroke([(1.651,18.376),(1.645,20.885)],.095,m.white)
    lane.commit()
    import unity_lane
    unity_lane.paint(m)
    cross=Inlay('Inlay • Frogmore  /  studs and controlled area')
    # The channel at the small side-road mouth continues the through kerb.
    def limit(t,j):return min(4.601,edge(t,1))-.21*max(0,min(1.,1.-abs(t+3.25)/3.)) if j>0 else edge(t,-1)
    cc=profile((-4,.045),(4,-.061),(16.58,-.134),(23,-.104),(32.9,-.059))
    # The two buff stopping pads cover approach halves. The strip
    # between the stud rows is unpainted, as in the original long view.
    cross.course(-3.684,14.435,lambda a:edge(a,-1)+.085,cc,m.biscuit)
    cross.course(18.742,40.284,cc,lambda a:edge(a,1)-.085,m.biscuit)
    crossing(cross,m,16.58,cc,span=4.137,n=(8,9),approach=1.91,limit=limit,
             mouth={(-1,1):(4.325,5),(1,-1):(32.633,7)})
    cross.commit()

def plan():
    m=Finish()
    green(m)
    unity(m)
    bridge_north(m)

def bridge_north(m):
    # The southbound cage and the all-day rank share a constrained carriageway.
    # The bus must clear its last transverse pin before the zigzags at the bridge.
    cage=Inlay('Inlay • P2  /  head of viaduct')
    # The September 2025 views from Park House and no. 11 show a red pad,
    # one stencil and weathered buff surfacing continuing beside the bay.
    inner=profile((40.30,1.51),(46.60,1.562),(54.24,1.638),(64.56,1.764))
    curb=lambda s:edge(s,1)-.229
    cage.course(40.308,64.616,inner,plus(curb,.134),m.brick)
    cage.course(40.308,58.142,-.071,plus(inner,-.009),m.biscuit)
    busbox(cage,m,40.34,64.58,1,inner,[45.316],curb,transform=sd)
    cage.commit()
    ranks=Inlay('Inlay • Park Street  /  two taxi ranks')
    def taxi(a,b,side,places,width):
        kerb=lambda t:edge(t,side)
        ranks.strip(a,b,plus(kerb,-side*.211),.098 if side<0 else .072,m.ochre)
        rank(ranks,m,a,b,side,plus(kerb,-side*width),places)
    # Short white bay by the parapet. The first yellow pin is opposite
    # the black service door, not halfway across the ironwork.
    pins(ranks,32.996,40.263,lambda t:edge(t,-1)+2.079,lambda t:edge(t,-1)+.167,
         m.white,.052,.592,.884)
    taxi(40.374,57.961,-1,[45.49,53.866],2.037)
    taxi(67.084,84.394,1,[71.312,80.618],2.215)
    ranks.commit()
    junction=Inlay("Inlay • St George’s Road  /  returns")
    yellow(junction,58.105,62.45,-1,m.ochre,start=True)
    # Keep the tangent cap clear of the steep recess on the opposite side.
    return_lines(junction,[(64.74,4.781,0,-1),(65.135,4.887,.417,-.909),
              (65.586,5.143,.681,-.732),(66.145,5.714,.728,-.676),
              (66.517,6.078,.526,-.85),(66.833,6.191,.21,-.977)],m.ochre)
    yellow(junction,71.4,84.52,-1,m.ochre)
    return_lines(junction,[(62.451,-4.33,0,1),(63.004,-4.436,.38,.925),(63.482,-4.748,.705,.709),
                    (63.806,-5.219,.923,.385),(63.927,-5.778,1,.016),(64.122,-17.8,1,.016)],m.ochre)
    return_lines(junction,[(71.399,-4.298,0,1),(70.832,-4.413,-.385,.923),(70.351,-4.737,-.704,.71),
                    (70.034,-5.222,-.925,.38),(69.928,-5.792,-1,-.016),(70.12,-17.8,-1,-.016)],m.ochre)
    junction.stroke([(67.016,-4.415),(69.942,-4.398)],.296,m.renewed)
    across(junction,'STOP',lambda d:68.477-.016*(d+5),-10.816,1,2.014,1.637,m.white)
    junction.stroke([(67.064,-4.579),(67.126,-7.441)],.108,m.renewed)
    junction.commit()
    centre=Inlay('Inlay • Park Street  /  viaduct to St George’s')
    axis=profile((33.,-.056),(42.,-.062),(54.,-.021),(69.,.018),(83.9,.053))
    centre.dashes(39.011,84.45,axis,.105,3.89,1.941,m.white,transform=smooth)
    centre.commit()
