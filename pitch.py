"""Roofs on tapered four-sided plots, measured in metres AOD.
The runners, lead soakers, slate edge and ridge follow both party walls.
Station y is a distance along the centreline, not a guessed building depth.
"""
from kit import *
import terrace as t, rooftops as rt

class Pitched:
    def __init__(self,L,H,section,m):
        assert len(L)==4
        self.L=L
        self.w=L[1][0]
        self.H=H
        self.d=(L[-1][1]+L[2][1])*.5
        self.profile=[(a if a is not None else self.d,b) for a,b in section]
        self.wall=m
    def plan(self,x,y):
        w=self.w;u=x/w;v=y/self.d
        a,b=self.L[3],self.L[2]
        return x*(1-v)+v*(a[0]*(1-u)+b[0]*u),v*(a[1]*(1-u)+b[1]*u)
    def height(self,y):
        for (ay,az),(by,bz) in zip(self.profile,self.profile[1:]):
            if y<=by:return az+(bz-az)*(y-ay)/(by-ay)
        return self.profile[-1][1]
    def p(self,x,y,dh=0):return (*self.plan(x,y),self.height(y)+dh)
    def roof(self,r,pitches,party=(True,True),parapet=.132,clay=True):
        pts=self.profile;w=self.w;A=self.p;H=self.H
        # Each section closes independently. Edges return under the cap.
        for j,((s,z),(e,k)) in enumerate(zip(pts,pts[1:])):
            colour=pitches[j%len(pitches)]
            skin=t.M(colour,'slate')
            top=[A(0,s),A(w,s),A(w,e),A(0,e)]
            base=[(x,y,min(H-1.082,h-.104)) for x,y,h in top]
            mesh(base+top,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],
                 [self.wall,skin,self.wall,self.wall,self.wall,self.wall])
            for right,raised in enumerate(party):
                edge=right*w;x=edge+(.081 if not right else -.081)
                if raised:
                    left,right0=x-.086,x+.086
                    band=[A(left,s,parapet),A(right0,s,parapet),A(right0,e,parapet),A(left,e,parapet)]
                    mesh([(x0,y0,h-.271) for x0,y0,h in band]+band,
                         [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],self.wall)
                    beam(A(x,s,parapet),A(x,e,parapet),.101,t.SOOT,7)
                x0=.174 if not right else w-.174
                face([A(x0+dd,y,.066) for dd,y in [(-.075,s),(.075,s),(.075,e),(-.075,e)]],t.LEAD)
            if j>0:
                if z>k and pts[j-1][1]<z:
                    ridge=t.M('914E32','trim') if colour[0] in '89AB' else t.SOOT
                    beam(A(.043,s,.059),A(w-.043,s,.059),.083,ridge,10)
                    for n in range(1,round(w/.405)):
                        x=n*w/round(w/.405)
                        beam(A(x-.024,s,.059),A(x+.024,s,.059),.092,ridge,10)
                else:
                    for a,b in [(s-.184,s),(s,s+.184)]:
                        face([A(.049,a,.068),A(w-.049,a,.068),A(w-.049,b,.068),A(.049,b,.068)],t.LEAD)
            length=hypot(e-s,k-z)
            red=colour[0] in '89AB' and clay
            if red:
                self.tile(s,e,length,r,skin)
            elif abs(z-k)>.16:
                n=max(2,round(length/.265))
                for v in range(1,n):
                    y=s+(e-s)*v/n
                    beam(A(.18,y,.004),A(w-.18,y,.004),.012,t.M('615C59','trim'),4)
        for y,h in [pts[0],pts[-1]]:
            beam(A(.036,y,.014),A(w-.036,y,.014),.079,t.LEAD,10)
    def tile(self,a,b,length,r,col):
        w=self.w;vv=[];ff=[];mm=[]
        shades=[col]*13+[t.M(c,'slate') for c in ('754436','9F6049','8B4331','60463E','916657')]
        nx=round((w-.344)/.245);ny=round(length/.331)
        for j in range(ny):
            ay=a+(b-a)*j/ny;by=a+(b-a)*(j+1)/ny
            for i in range(nx):
                start=len(vv)
                tint=r.choice(shades)
                drop=r.uniform(-.006,.003)
                for u,d in [(0,.013),(.32,.016),(.70,.049),(.83,.046),(1,.013)]:
                    x=.172+(i+u)*(w-.344)/nx
                    vv.extend((self.p(x,ay,d+drop+.01),self.p(x,by,d+drop)))
                ff.extend((v,v+2,v+3,v+1) for v in range(start,start+8,2));mm.extend([tint]*4)
        mesh(vv,ff,mm)
    def dormer(self,x,y,breadth,h,r,split=1):
        # The lead roof runs on to the slope. Do not force a minimum sill
        # below the pitch to make dormers look smaller from the pavement.
        w=breadth
        z=self.height(y)+.049
        slope=(self.height(y+.15)-self.height(y-.15))/.30
        run=min(self.profile[1][0]-y+.022,(h+.06)/max(.12,slope))
        u,v=self.plan(x,y)
        with frame(u,v,z):
            box(0,run*.5,h*.5-.049,w,run,h+.098,t.LEAD)
            box(0,run*.5-.08,h-.016,w+.114,run+.235,.067,t.IVORY)
            box(0,run*.5-.073,h+.037,w+.128,run+.288,.052,t.LEAD)
            box(0,-.207,h+.014,w+.138,.043,.059,t.IRON)
            for si in (-1,1):
                box(si*(w*.5-.036),-.037,h*.5,.078,.112,h,t.WHITE)
                for k in range(max(1,round(run/.481))):
                    box(si*(w*.5+.004),.03+k*.472,h*.5,.018,.025,h,t.LEAD)
            for j in range(split):
                ww=(w-.073)/split
                t.sash((j+.5-.5*split)*ww,.047,ww-.018,h-.093,r,t.WHITE,front=False)
            box(0,-.093,.003,w+.081,.214,.093,t.SILL)
        a=y-.391;b=y+.109
        face([self.p(x-w*.54,a,.071),self.p(x+w*.54,a,.071),
              (u+w*.54,v+.065,z+.021),(u-w*.54,v+.065,z+.021)],t.LEAD)
        for side in (-1,1):
            pp=[self.p(x+side*(w*.5+f),q,.058) for f,q in [(-.019,b),(.124,b),(.124,y+run),(-.019,y+run)]]
            face(pp if side==1 else pp[::-1],t.LEAD)
    def stack(self,x,y,cap,r,several=True,aerial=False):
        a,b=self.plan(x,y);bottom=min(self.H-.771,self.height(y)-.305)
        with frame(a,b,bottom):
            rt.stack(0,0,cap-bottom,r,self.wall,several,aerial)
    def light(self,x,y,w,d):
        alpha=atan2(self.height(y+.15)-self.height(y-.15),.30)
        with frame(*self.p(x,y,.054),roll=alpha):
            box(0,0,0,w+.212,d+.247,.053,t.LEAD)
            box(0,0,.068,w,d,.156,t.IVORY)
            box(0,0,.162,w-.109,d-.119,.057,t.GLAZES[2])
            box(0,0,.193,.027,d-.102,.024,t.LEAD)
