"""Markings and street furniture stationed along individual Bristol routes.
Each trace retains the measured junctions. d is positive to driver's right.
"""
from north_street import *
from north_course import route,Course,ROUTES
from road_paint import Finish,pins,busbox
from road_type import towards,along as paint_along
from road_skin import Joined,Inlay,FILM,COURSE,asphalt
def open_runs(a,b,omit):
    cursor=a
    for u,v in sorted(omit):
        if cursor<u-.156:yield cursor,min(b,u)
        if v>cursor:cursor=v
        if cursor>=b:return
    if b-cursor>.156:yield cursor,b

class Plan:
    def __init__(self,key,c,shared):
        self.c=c;self.chain=route(key);self.name=key;self.r=Random(sum(map(abs,ROUTES[key])))
        self.map=self.chain.world
        self.length=self.chain.size
        self.mark=Joined('Markings | '+key,joins=shared)
        self.posts=[]
        self.signals=[]
        self.signal_bases=[]
    def draw(self,points,width,m=None):
        self.mark.stroke(points,width,m or self.c.white,transform=self.map)
    def dot(self,s,d,w,h,m):
        self.mark.patch([(s+a*w*.5,d+b*h*.5) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]],m,transform=self.map)
    def line(self,a,b,d=0,width=.098,mark=None,on=0,gap=0):
        if on:self.mark.dashes(a,b,d,width,on,gap,mark or self.c.white,self.map)
        else:self.mark.strip(a,b,d,width,mark or self.c.white,transform=self.map)
    def yellow(self,a,b,side,skip=(),depth=.179,build=True,single=False,marks=0,seats=()):
        # Check for real side-road mouths and widening when breaking the lines,
        # not just gaps in the OSM centre trace. Avoid painted lines across a kerb.
        omit=list(skip)
        for s in np.arange(a,b+.01,.366):
            x,y,z,u,v,w=self.chain.at(s)
            xx,yy,zz=self.map((s,side*(w+.15)))
            xx1,yy1,zz1=self.map((s,side*(w-.392)))
            if asphalt().height(xx,yy,zz)!=None or asphalt().height(xx1,yy1,zz1)==None:
                omit.append((s-.19,s+.19))
        for start,end in open_runs(a,b,omit):
            if end-start<.568:continue
            k=side
            paint=self.r.choice([self.c.ochre,self.c.straw,self.c.ochre])
            for t in ([0] if single else [0,.147]):
                # Only interrupt the kerb-side stripe at iron gully frames.
                # These are not ends of a restriction and have no end bars.
                for u,v in open_runs(start,end,seats if not t else ()):
                    self.line(u,v,lambda s:k*(self.chain.at(s)[5]-depth-t),.066,paint)
            for s in [start,end]:
                d=self.chain.at(s)[5]-depth
                self.draw([(s,k*(d+.076)),(s,k*(d-.23))],.059,paint)
            if marks and end-start>8.:
                for s in np.arange(start+3.5,end-.659,marks):
                    w=self.chain.at(s)[5]
                    for k0 in (0.,.183):
                        self.draw([(s+k0,k*(w-.533)),(s+k0,k*(w-.034))],.068,self.c.straw)
    def bay(self,a,b,side,dist=2.05):
        outer=self.chain.at((a+b)*.5)[5]-.095
        pins(self.mark,a,b,side*(outer-dist),side*outer,self.c.white,.075,.559,.585,True,self.map)
    def stop(self,a,b,side,centres,pad=False):
        outer=self.chain.at((a+b)*.5)[5]-.19
        if pad:self.mark.course(a-.38,b+.31,side*(outer-2.76),side*(outer+.154),self.c.oxide,transform=self.map)
        busbox(self.mark,self.c,a,b,side,side*(outer-2.541),centres,side*outer,transform=self.map)
    def words(self,text,s,d,e,w=2.29,h=1.47,m=None):
        towards(self.mark,text,s,d,e,w,h,m or self.c.white,.16,self.map)
    def arrow(self,s,d,forward=1,turn=0):
        def pt(a,b):return s+forward*a,d+forward*b
        base=[(-2.143,0),(.23,0)]
        if turn:
            base.extend([(.455,.086*turn),(.69,.34*turn),(.786,.669*turn)])
            self.draw([pt(x,y)for x,y in base],.154)
            tri=[(.297,.491*turn),(.766,1.171*turn),(1.287,.493*turn)]
        else:
            self.draw([pt(-2.164,0),pt(.593,0)],.172)
            tri=[(.431,-.422),(1.691,0),(.431,.422)]
        self.mark.patch([pt(x,y) for x,y in tri],self.c.white,transform=self.map)
    def bike(self,s,d,e=1):
        # Longitudinally stretched marking. t follows travel, n across.
        def pt(a,b):return s+e*1.75*a,d+e*b
        def dash(points,w=.063):self.draw([pt(x,y)for x,y in points],w)
        for x in (-.346,.346):
            dash([(x+.201*sin(a),.191+.21*cos(a))for a in np.linspace(0,tau,20)],.071)
        dash([(-.332,.176),(-.21,-.154),(-.043,.166),(-.332,.176)])
        dash([(-.205,-.144),(.188,-.174),(-.043,.166),(.188,-.174),(.346,.186)])
        dash([(.182,-.154),(.143,-.309),(.286,-.327)])
        dash([(-.224,-.135),(-.261,-.254)])
        dash([(-.369,-.248),(-.136,-.248)],.078)
    def speed(self,s,d,e):
        self.words('20',s,d,e,1.381,1.762)
        self.draw([(s+1.421*sin(a),d+1.168*cos(a))for a in np.linspace(0,tau,33)],.119)
    def giveway(self,s,l,r,e=-1):
        for k in (0,.303):
            for a in np.arange(l,r-.04,1.19):
                self.draw([(s+e*k,a),(s+e*k,min(a+.604,r))],.18)
        mid=(l+r)*.5;w=min(.698,(r-l)*.371)
        self.draw([(s+e*1.064,mid-w),(s+e*1.064,mid+w),(s+e*2.493,mid),(s+e*1.064,mid-w)],.112)
    def crossing(self,s,a,b,wide=3.35,zig=0,two=True):
        c=self.c
        for side in (-1,1):
            x=s+side*wide*.5
            for d in np.arange(a+.279,b-.119,.704):self.dot(x,d,.162,.116,c.pale)
            edge=s+side*(wide*.5+1.627)
            left,right=(a+.26,-.014)if side<0 and two else ((.014,b-.26)if two else (a+.23,b-.23))
            if two or side<0:self.draw([(edge,left),(edge,right)],.212,c.renewed)
            if zig>0:
                for centre in [a+.491,b-.491,0.]:
                    self.draw([(edge+side*(.249+j*1.786),centre+(-.212 if j%2 else .212))for j in range(zig+1)],.102,c.white)
            self.signals.append((s,side))
    def lattice(self,a,b,d0,d1,m,step=2.59):
        for d in [d0,d1]:self.line(a,b,d,.099,m)
        for s in (a,b):self.draw([(s,d0),(s,d1)],.107,m)
        length=d1-d0
        for u in np.arange(a-length,b,step):
            low=max(u,a);high=min(u+length,b)
            if high-low<.126:continue
            for direction in [-1,1]:
                p=d0 if direction>0 else d1
                self.draw([(low,p+direction*(low-u)),(high,p+direction*(high-u))],.085,m)
    def segregation(self,a,b,side,d,posts=True,omit=()):
        for u,v in open_runs(a,b,omit):
            if v-u<1.875:continue
            self.line(u,v,d*side,.134,self.c.renewed)
            if posts:
                n=max(1,round((v-u)/3.46))
                self.posts.extend((u+.613+(v-u-1.226)*j/n,d*side)for j in range(n+1))
            for s in np.arange(u+5.86,v-2.978,25.612):
                w=self.chain.at(s)[5]
                self.bike(s,(w+d)*.5*side,-side)
    def apply(self):
        if self.mark.f:self.mark.commit()
        if self.posts or self.signals or self.signal_bases:setgroup(TOWN,self.name+' / cycle wands and signal heads')
        for s,d in self.posts:
            x,y,z=self.chain.here(s,d)
            if not road(x,y):continue
            with frame(x,y,z,self.chain.yaw(s)):wand(self.r)
        for x,y,rot,side in self.signal_bases:
            with frame(x,y,floor_z(x,y),rot):signal(side)
        for s,side in self.signals:
            w=self.chain.at(s)[5]
            for dr in (.48,.83,1.34,1.71):
                x,y,z=self.chain.here(s,side*(w+dr))
                if not road(x,y):
                    with frame(x,y,z,self.chain.yaw(s)+(pi*.5 if side<0 else -pi*.5)):
                        signal(side)
                    break

wand_body=m('Wand elastomer','212526','rubber')
pearl=m('Retroreflective stripes','E7E6DE','paint')
lens_red=m('Signal lamp','A32716','paint')
lens_amber=m('Signal amber','BE761F','paint')
lens_green=m('Signal lantern','278055','paint')
black=m('Signal posts','31322F','iron')
def wand(r):
    with frame(0,0,0,r.uniform(-.038,.038),r.uniform(-.047,.037),r.uniform(-.031,.042)):
        # Low rubber island is bolted through the line, post at the centre.
        box(0,0,.042,.721,.152,.09,wand_body)
        for j in (-.345,.345):
            cyl(j,0,.042,.078,.089,wand_body,10)
            cyl(j,0,.096,.018,.014,strap,7)
        for u in (-.279,.279):box(u,0,.092,.061,.131,.016,pearl)
        cyl(0,0,.154,.068,.178,wand_body,10,.052)
        cyl(0,0,.518,.052,.679,wand_body,10,.044)
        for z in (.516,.756):cyl(0,0,z,.052,.113,pearl,10,.05)
        cyl(0,0,.867,.053,.046,wand_body,10,.041)
def signal(side):
    cyl(0,0,1.776,.067,3.761,black,9)
    cyl(0,0,.361,.119,.819,black,9,.102)
    cyl(0,0,3.711,.067,.144,strap,9,.038)
    box(0,-.13,3.16,.534,.207,1.096,black)
    bar(0,-.218,3.16,.48,.068,1.025,pearl)
    bar(0,-.262,3.16,.422,.056,.977,iron)
    for j in range(3):
        z=3.476-.319*j
        beam((0,-.284,z),(0,-.352,z),.129,ruby_case,16)
        beam((0,-.359,z),(0,-.372,z),.103,[lens_red,strap,wand_body][j],16)
        box(0,-.387,z+.124,.264,.211,.023,wand_body)
    box(side*.086,-.077,1.088,.179,.16,.254,gold)
    bar(side*.089,-.159,1.088,.139,.039,.187,black)
    sphere(side*.088,-.19,1.016,.028,.016,.028,chrome,8,4)
ruby_case=m('Traffic signal enclosure','262727','paint')
def triangle(c,joins):
    import triangle_mark
    triangle_mark.draw(c,joins)
def campus(c,joins):
    p=Plan('University Road',c,joins)
    # The eastern side has two separate slots either side of the
    # gateway. The long uphill slot continues around the cycle stand.
    # The steep section outside Geography does not have a central arrow.
    for side,skip in [(-1,[(97.503,123.33),(158.,184.),(197.5,229.61)]),(1,[(34.,53.706),(66.923,75.983),(181.,215.55)])]:
        p.yellow(7.36,246,side,[(a-.144,b+.146) for a,b in skip]+([(92.389,119.539),(135.039,144.411)] if side>0 else []),depth=.318,seats=[(85.913,86.581)] if side>0 else ())
        for u,v in skip:p.bay(u,v,side,2.034)
    p.line(7.67,58.812,0,.086,c.white,1.87,4.427)
    p.giveway(7.46,.023,3.774,1)
    p.giveway(245.23,-3.798,3.719,-1)
    import campus_gates
    campus_gates.markings(p)
    p.speed(168.9,.658,1)
    p.apply()
    p=Plan('Woodland Road',c,joins)
    # Uphill cycle lane is on the right of this downhill centre trace.
    for a,b in [(6.99,52.33),(57.65,139.32),(146.11,197.216)]:
        p.line(a,b,2.874,.099,c.white,3.254,1.761)
        p.yellow(a,b,1,depth=.341,single=True)
        for s in np.arange(a+7.958,b-1.62,36.):p.bike(s,3.501,-1)
    slots=[(11.,48.5),(66.27,92.78),(100.51,154.87),(166.38,183.24)]
    for a,b in slots:p.bay(a,b,-1,2.151)
    p.yellow(5.9,214.62,-1,slots,depth=.345)
    # Opposing parking and bus bays in the lower cutting. Keep the paint
    # inside the second row of setts, including at the short driveway.
    for a,b in [(214.94,243.86),(257.18,279.63)]:
        pins(p.mark,a,b,2.082,4.092,c.white,.072,.584,.537,True,p.map)
    p.yellow(212.,286.68,1,[(214.84,244.03),(257.,279.72)],depth=.361,single=True)
    p.yellow(214.68,289.32,-1,[(222.86,247.74)],depth=.362,single=True)
    repaired=mat('Cantocks Close / bus wheel paths','4E4B4C','asphalt')
    p.mark.course(223.04,247.62,-3.93,-1.806,repaired,transform=p.map)
    busbox(p.mark,c,222.86,247.74,-1,-1.497,[235.106],-4.053,transform=p.map)
    p.line(214.24,290.12,.012,.091,c.white,2.287,3.294)
    for sign,back in ((-1,289.45),(1,286.86)):
        p.yellow(back,317.93,sign,depth=.348)
        p.mark.course(292.12,307.78,sign*2.682,sign*3.878,c.brick,transform=p.map)
        p.line(288.62,311.46,sign*2.689,.091,c.white,1.204,.684)
        p.bike(296.126 if sign<0 else 302.01,sign*3.296,-sign)
    p.speed(108.91,-1.373,1);p.speed(109.352,1.316,-1)
    p.giveway(323.26,-3.912,-.316)
    p.apply()
    p=Plan('Tyndall',c,joins)
    # East junction is stop-controlled. The central line dies at the
    # end of the mouth. Along the hill only the interrupted bay boundary
    # survives. Reference 2025-09 at St Michael's Hill, 2024-10 elsewhere.
    p.draw([(5.64,.08),(5.64,4.142)],.294)
    p.words('STOP',8.38,1.976,-1,2.412,1.584)
    p.line(5.63,16.96,.017,.113,c.white,1.241,1.538)
    # Keep the full stripe and its shoulders on the asphalt beyond the
    # 274 mm twin gutter. The inspection near rack41-court previously
    # saw only little yellow rectangles at the sett joints.
    busbox(p.mark,c,137.384,162.817,1,1.224,[148.777],3.728,transform=p.map)
    bays=[(21.626,43.853),(80.734,118.717),(174.106,204.017)]
    for a,b in bays:p.bay(a,b,1,1.922)
    p.yellow(5.938,207.163,1,[(137.28,162.98)]+[(a-.184,b+.132)for a,b in bays],depth=.346)
    p.yellow(5.9,207.031,-1,depth=.346)
    import tyndall_cycles
    tyndall_cycles.markings(p)
    p.apply()
    p=Plan('Fort Lodge',c,joins)
    import lodge_paint
    lodge_paint.drive(p)
    p.apply()
    p=Plan('Walk',c,joins)
    import walk_paint
    walk_paint.walk(p)
    p.apply()
    p=Plan('Cantocks mouth',c,joins)
    p.yellow(5.414,56.131,-1,depth=.238)
    p.yellow(5.699,56.331,1,depth=.238)
    p.giveway(5.104,.015,2.495,1)
    p.apply()
    for key in ['Cantocks','Royal Fort']:
        p=Plan(key,c,joins)
        for side in (-1,1):p.yellow(4.,p.length-3.,side,single=key=='Cantocks')
        p.giveway(5.33,-.188,1.842,1)
        p.apply()

def row(c,joins):
    p=Plan('Perry and Park Row',c,joins)
    # Measured across the through road. Woodland's approach is oblique.
    p.lattice(-7.101,5.587,-2.981,3.107,c.ochre,3.527)
    for side in (-1,1):
        p.yellow(7.73,331.12,side,[(150.3,175),(322.4,331.33)],marks=7.638)
        p.segregation(17.22,150.1,side,3.109,True,[(98.68,109.46),(121.133,131.76),(142.13,151.23)] if side>0 else [])
        p.segregation(182.196,322.262,side,3.217,True,[(264.2,270.)] if side==-1 else [])
        p.line(9.65,15.18,side*3.092,.112,c.white,1.,.62)
        p.line(175.33,182.139,side*3.133,.122,c.white,1.,.67)
    p.crossing(164.19,-4.59,4.658,3.411,5)
    p.crossing(338.75,-2.38,2.355,3.682,3,False)
    for a,b in [(9,149.1),(191.28,318.17)]:p.line(a,b,.009,.094,c.white,3.002,4.917)
    p.words('KEEP',179.182,-1.593,1,2.509,1.223)
    p.words('CLEAR',181.082,-1.592,1,2.638,1.242)
    p.words('KEEP',145.741,1.43,-1,2.419,1.463)
    p.words('CLEAR',143.132,1.43,-1,2.571,1.463)
    for u in (64.493,297.265):
        p.speed(u,-1.515,1);p.speed(u+1.521,1.554,-1)
    p.apply()
    p=Plan('Lower Park Row',c,joins)
    for side in [-1,1]:p.yellow(8.856,138.61,side)
    p.line(9.67,134.82,-1.062,.114,c.white,2.209,1.605)
    p.giveway(8.186,-.963,2.222,1)
    for s in (23.156,51.885,91.13,126.71):
        p.bike(s,-1.683,1)
        p.arrow(s+.324,.474,-1)
    p.apply()
    p=Plan('St Michaels Hill',c,joins)
    for side in [-1,1]:p.yellow(61.,428.,side)
    for u,v in [(71.,116.),(139.,174.),(186.,367.),(386.,406.)]:
        p.line(u,v,0.,.097,c.white,2.198,4.651)
    p.crossing(430.21,-3.636,3.571,3.593,4)
    p.bike(78.,-3.37,1)
    p.speed(143.,-1.92,1);p.speed(140.,1.84,-1)
    p.apply()
    p=Plan('Colston',c,joins)
    for side in [-1,1]:p.yellow(6.486,228.55,side)
    p.line(117.81,217.,-.18,.102,c.white,2.,4.156)
    p.apply()
def build():
    c=Finish();joins=defaultdict(list)
    triangle(c,joins);campus(c,joins);row(c,joins)
    print('Triangle and campus arranged on the current asphalt',flush=True)
