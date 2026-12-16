"""Great George Street furnishings. Street View, September 2025, for
the forecourt. Placements on either side are inferred between field views.
"""
from george_fabric import *
from george_steps import lamp,ironwork,blackened,raspberry,cyan
from george_pave import shelf
import streetlife as life

def seat(t,v):
    z=shelf(t,v)
    if z is None:raise ValueError(('No support for street furniture',t,v))
    return z+.00877
def pitch(t,v,d=.52):
    a=seat(t,v-d);b=seat(t,v+d)
    return (a+b)/2,-atan2(b-a,2*d)

def hoop(t,v):
    # The stands are vertical even where the paving rises beneath them.
    h=max(seat(t,v-.387),seat(t,v+.387))+.714
    with frame(*gg.pos(t,v),0,gg.theta-pi/2):
        for s in [-1,1]:
            x=s*.387
            z=seat(t,v+x)
            cyl(x,0,(z+h-.06)*.5,.0265,h-z+.06,blackened,11)
            cyl(x,0,z+.001,.063,.043,ironwork,10)
            life._arc(s*.3,0,h,.087,0 if s==1 else pi*.5,pi*.5 if s==1 else pi,
                      blackened,.0265,7)
            cyl(x,0,h-.222,.0277,.083,patina,10)
        beam((-.30,0,h+.087),(.30,0,h+.087),.0265,blackened,10)
def board(t,v,rot,events):
    x,y=gg.pos(t,v)
    a=gg.theta+pi+rot
    ux,uy=cos(a),sin(a)
    def foot(i,j):
        return seat(*gg.loc(x+i*ux-j*uy,y+i*uy+j*ux))
    h=seat(t,v)+(1.116 if events else .974)
    w=.311 if events else .258
    trim=life.cream if events else life.wood
    green=m('Cafe / chalkboard','2B3B34','paint')
    face0=life.cream if events else green
    with frame(x,y,h,a):
        for s in (-1,1):
            for j in (-1,1):
                k=w*s
                q=foot(k,.245*j)-h
                beam((k,.245*j,q-.005),(k,0,.042),.026,trim,6)
                beam((k,.245*j,q-.005),(k,.233*j,q+.039),.029,film,6)
            beam((k,-.157,-.648),(k,.157,-.648),.009,patina,5)
        beam((-w-.03,0,.031),(w+.03,0,.031),.032,patina,9)
        for j in (0,pi):
            with frame(0,-.003*cos(j),0,j,0,-atan(.245/(h-seat(t,v)))):
                box(0,-.004,-.398,2*w-.027,.032,.794,face0)
                box(0,-.024,-.784,2*w+.008,.025,.041,trim)
                if events:
                    label('St George’s',0,-.028,-.129,.079,green,0,.508,'Roman')
                    label('B R I S T O L',0,-.028,-.199,.043,green,0,.364)
                    box(0,-.024,-.444,.512,.004,.349,raspberry)
                    face([(-.255,-.029,-.338),(.254,-.029,-.565),(.254,-.029,-.273),(-.255,-.029,-.273)],cyan)
                    label('WHAT’S ON',0,-.033,-.439,.062,creamy,0,.451)
                    label('Tickets  •  Café',0,-.026,-.694,.052,green,0,.422)
                else:
                    label('Café',0,-.026,-.167,.123,creamy,0,.353,'Roman')
                    label('O P E N',0,-.026,-.337,.066,creamy,0,.37)
                    label('Coffee & cake',0,-.026,-.517,.053,creamy,0,.396,'Roman')
                    label('↑',0,-.026,-.673,.082,creamy,0,.145)
def build():
    life._init()
    setgroup(GC,'Street  /  standards and cast bases')
    for t,v,h in [(42.26,4.18,4.23),(64.614,4.21,4.34),(80.047,4.173,4.324),
                  (104.184,4.18,4.381),(133.23,4.118,4.29),(162.59,4.218,4.365)]:
        with frame(*gg.pos(t,v),seat(t,v),gg.theta+.019):
            lamp(h)
            for z,w,b,mat0 in [(1.68,.05,.027,creamy),(.37,.124,.019,oldiron)]:
                cyl(0,0,z,w+.017,b,mat0,14)
            for a in (-1,1):
                for b in (-1,1):
                    cyl(.151*a,.151*b,.017,.019,.081,oldiron,6)
    setgroup(GC,'Street  /  Sheffield stands and bicycles')
    for t,v in [(67.034,4.723),(75.466,4.854)]:hoop(t,v)
    for t,v,s,i in [(74.222,4.948,-1,9),(76.793,4.813,1,5)]:
        z,fall=pitch(t,v)
        with frame(*gg.pos(t,v),z+.006,gg.theta-s*pi*.5,s*fall):
            life._bike(i)
    setgroup(GC,'Street  /  concert and café easels')
    board(68.516,6.98,.703,True)
    board(65.431,4.681,1.424,False)
