"""Flights, return slopes and window trenches on University Walk.
All footprint offsets use positive d out from the stone. The terrain breaks
and stair check use the same anchors in walk_axis. See field_notes_t41.txt.
"""
from walk_axis import *
from tyndall_ground import plate,box,bar,beam,cyl,frame,tau,pi,ceil,cos,sin,atan2
from tyndall_ground import iron,strap,stainless,zinc,tact,treads,m
from tyndall_ground import wet,runoff,damp,coping,mortar,basecourse,chrome,lead
from tyndall_ground import setgroup,KERB,Random,label,paper,alabaster,floor_z
from north_street import guard
from walk_queens import common,pressed,weather,cream
from north_fabric import colours
from math import dist,sqrt
import numpy as np
edge=m('Queen’s / stair yellow','D8AE4E','paint')
bad=m('Queen’s / missing paint','887342','concrete')
silt=colours('Queen’s / seepage','525046 57503D 5E6046 686144 5E5D4F 5F5947','stone.tread')
slip=colours('Queen’s / buff bars','B79960 BAA369 AA905F B5A377 B6A17A B19A70','concrete')
pecks=colours('Queen’s / granite risers','7D7670 77736A 747265 827A6C 787164 6F665B','stone.tread')

def deck(points,z,thick,colour,side=None):
    plate([(x,-d,z(x,d) if callable(z) else z)for x,d in points],thick,colour,side)
def rect(x,X,d,D,z,t,col,side=None):
    deck([(x,d),(X,d),(X,D),(x,D)],z,t,col,side)
def tube(a,b,r,col,cap=False):
    x,d,z=a;X,D,Z=b
    beam((x,-d,z),(X,-D,Z),r,col,8)
    if cap:
        for xx,yy,zz in [a,b]:cyl(xx,-yy,zz,.028,.036,col,8)
def line(a,b,z,Z,h=.979,col=iron,open_rail=False,lower=False):
    u,d=a;v,D=b;w=dist(a,b)
    if w<.056:return
    count=max(1,ceil(w/1.487))
    pitch=w/count
    with frame(u,-d,0.,atan2(d-D,v-u)):
        for j in range(count+1):
            at=z+(Z-z)*j/count
            x=j*pitch
            if open_rail:
                cyl(x,0,at+h*.467,.023,h*1.07,col,10)
                cyl(x,0,at+.032,.059,.074,col,8)
            else:
                box(x,0,at+h*.467,.047,.047,h*1.133,col)
                box(x,0,at+.029,.072,.072,.077,col)
                box(x,0,at+h+.024,.055,.055,.039,col)
            if j==count:break
            if not open_rail:
                n=ceil(pitch/.115)
                for k in range(1,n):
                    xx=x+k*pitch/n
                    bar(xx,.002,z+(Z-z)*xx/w+h*.493,.016,.023,h-.093,col)
        for top,f in ([(h,.026),(.672,.016)] if open_rail else [(h,.019),(h-.149,.012),(.082,.015)]):
            beam((0,0,z+top),(w,0,Z+top),f,col,10 if open_rail else 6)
        if lower:beam((0,0,z+.351),(w,0,Z+.351),.014,strap,8)
def warn(x,X,d,D,z,r,rotated=False):
    # Corduroy paving. Thin strips are slip-resistant ribs on the tile,
    # kept continuous across the mortar lines by a common origin.
    n=max(1,round((X-x)/.4));kmax=max(1,round((D-d)/.4))
    w=(X-x)/n;l=(D-d)/kmax
    for j in range(n):
        a=x+j*w;b=a+w
        for k in range(kmax):
            u=d+k*l;v=u+l
            col=r.choice(slip)
            rect(a+.003,b-.003,u+.003,v-.003,z,.042,col)
            for h in range(8):
                if rotated:
                    t=a+w*(h+.5)/8
                    rect(t-.011,t+.011,u+.009,v-.009,z+.005,.011,col)
                else:
                    t=u+l*(h+.5)/8
                    rect(a+.009,b-.009,t-.011,t+.011,z+.005,.011,col)
def rim(a,b,z,r):
    x,d=a;X,D=b;length=dist(a,b);n=max(1,round(length/.571))
    with frame(x,-d,z,atan2(d-D,X-x)):
        for j in range(n):
            l=length*j/n;h=length*(j+1)/n
            box((l+h)*.5,0,-.014,h-l-.002,.052,.032,edge)
            for _ in range(r.randrange(2,9)):
                u=r.uniform(l+.006,h-.006)
                v=r.uniform(-.02,.017)
                box(u,v,.0027,r.uniform(.008,.059),.012,.0022,r.choice([pecks[0],bad,edge]),r.uniform(-.11,.11))
            # Thin irregular damp below the arris. Rectangular quads here
            # catch the sun like little steel staples along the whole flight.
            if r.random()<.82:
                from tyndall_fabric import runnels
                runnels(r,r.uniform(l+.047,h-.047),-.0016,-.028,.193,.105,tones=silt,n=4)

def central(r):
    setgroup(KERB,'Queen’s Building / chamfered steps and landings')
    with frame(*HALL.place()):
        left=-1.578
        for j in (2,1,0):
            d=1.334+j*.428
            x=2.378+j*.428
            # Mitred return runs from projecting nose back to stone base.
            z=DOOR-j*(DOOR-PAD)/3
            diag=.225+j*.236
            outline=[(left,-.098),(x,-.098),(x,d-diag),(x-diag,d),(left,d)]
            deck(outline,z-.036,z-PAD+.252,r.choice(pecks),pecks[4])
            deck(outline,z,.052,r.choice(treads),r.choice(pecks))
            for a,b in zip(outline[1:-1],outline[2:]):rim(b,a,z,r)
            for u in (-.89,.238,1.239):
                rect(u-.002,u+.002,max(0,d-.428),d-.031,z+.0009,.004,runoff[2])
        warn(-1.47,2.113,.491,1.228,DOOR+.002,r)
        warn(-1.471,2.692,2.513,3.293,PAD+.019,r)
        warn(3.331,4.119,.034,1.497,PAD+.021,r,True)
        # Model the two runs separately. A 1.27 m return provides the turn.
        turn=TURN
        rect(-7.79,-6.472,.012,2.659,turn,.511,treads[1],pecks[1])
        for x,X,d,D,u,v in [(-6.48,left,.012,1.336,turn,DOOR),(-6.48,RAMP_END,1.337,2.659,turn,EXIT)]:
            def top(y):return u+(y-x)*(v-u)/(X-x)
            rect(x,X,d,D,lambda t,q:top(t)-.025,.493,pecks[1])
            for j in range(6):
                a=x+j*(X-x)/6;b=x+(j+1)*(X-x)/6
                rect(a+.002,b-.002,d,D,lambda t,q:top(t),.074,r.choice(treads))
        # End the bottom flight on a level, unobstructed quarter turn.
        # Otherwise the outer rail traps the user against the last step.
        rect(RAMP_END,left,1.337,2.754,EXIT,.216,treads[3])
        for a,b,z,Z in [((-7.787,.09),(-7.787,2.632),turn,turn),
                          ((-7.792,.128),(-6.468,.128),turn,turn),
                          ((-7.792,2.629),(-6.468,2.629),turn,turn),
                          ((-6.488,2.628),(RAMP_END-.093,2.628),turn,lower(RAMP_END-.093)),
                          ((-6.49,.128),(left,.128),turn,DOOR),
                          ((-6.449,1.331),(left,1.331),turn,DOOR)]:
            line(a,b,z,Z,.984)
        for d,stop,Z in [(.176,left,DOOR),(1.271,left,DOOR),(1.381,RAMP_END,EXIT),
                         (2.564,RAMP_END-.093,lower(RAMP_END-.093))]:
            tube((-6.467,d,turn+.931),(stop,d,Z+.931),.021,iron)
            tube((stop,d,Z+.931),(stop,d,Z+.756),.021,iron)
        rect(-7.814,-6.452,2.549,2.733,turn+.096,.521,damp[4])
        rect(-6.5,RAMP_END-.052,2.574,2.717,lambda t,q:lower(t)+.074,.483,damp[3])

def east_height(x,d):
    # Join the final two sloping panels to the adjacent sawn flags.
    z=EAST_DOOR-.046*(d-1.672)
    factor=max(0.,min(1.,(d-3.262)/1.06))
    return z+factor*(floor_z(*LEFT.point(x,4.352))+.0078-(EAST_DOOR-.046*2.65))

def returns(r):
    setgroup(KERB,'Queen’s Building / recessed stair at the west wing')
    with frame(*RIGHT.place()):
        rect(-.014,3.882,-.052,1.949,WEST_DOOR,.691,treads[2],pecks[0])
        for j in range(3):
            end=2.221+j*.322
            z=WEST_DOOR-j*(WEST_DOOR-WEST_PAD)/3
            rect(2.108,3.953,end-.329,end,z,.674,r.choice(treads),r.choice(pecks))
            rect(2.115,3.944,end-.066,end+.019,z+.001,.047,pecks[4])
        warn(2.156,3.824,1.341,2.121,WEST_DOOR+.002,r)
        for x in [2.11,3.913]:
            line((x,1.907),(x,2.849),WEST_DOOR,WEST_PAD,.934,iron,True)
            tube((x,2.849,WEST_PAD+.934),(x,3.129,WEST_PAD+.934),.026,iron)
            tube((x,3.129,WEST_PAD+.934),(x,3.129,WEST_PAD+.117),.026,iron)
            if x>3.:line((x,.133),(x,1.936),WEST_DOOR,WEST_DOOR,.934)
        line((.117,1.899),(2.115,1.899),WEST_DOOR,WEST_DOOR,.987)
        line((.117,.166),(.117,1.899),WEST_DOOR,WEST_DOOR,.987)
    setgroup(KERB,'Queen’s Building / slope to east connection')
    with frame(*LEFT.place()):
        rect(-.044,3.482,-.043,1.679,EAST_DOOR,.531,treads[3],pecks[1])
        for j in range(5):
            a=1.672+.53*j
            if j<3:
                rect(.067,1.868,a+.002,a+.529,east_height,.487,treads[j])
            else:
                xs=[.067,.291,.634,.965,1.265,1.487,1.868]
                for l,h in zip(xs,xs[1:]):
                    rect(l,h,a+.002,a+.529,east_height,.487,treads[j])
        line((1.846,1.686),(3.455,1.686),EAST_DOOR,EAST_DOOR)
        for x in (.093,1.851):line((x,1.669),(x,4.291),EAST_DOOR,east_height(x,4.291),.932,iron,True)


def trench(axis,a,b,d,base,colour,r,rail=.948,short=False):
    """Close both ends of a light well. Exterior coping follows the
    pavement in the long direction, separately from the floor inside."""
    with frame(*axis.place()):
        depth=.278 if not short else .243
        def top(x):
            return floor_z(*axis.point(x,d+.284))+(.139 if not short else .287)
        n=max(3,round((b-a)/1.082))
        for j in range(n):
            l=a+(b-a)*j/n;u=a+(b-a)*(j+1)/n
            z,Z=top(l),top(u)
            def roof(x):return z+(Z-z)*(x-l)/(u-l)
            rect(l-.001,u+.001,d-depth*.5,d+depth*.5,lambda x,v:roof(x)-.055,
                 max(z,Z)-base+.441,colour)
            rect(l+.003,u-.003,d-depth*.5-.023,d+depth*.5+.024,lambda x,v:roof(x),.078,r.choice(wet))
            # Stained splash patch behind the plinth, not a full black band.
            if r.random()<.69:
                x=r.uniform(l+.125,u-.125)
                bar(x,-d-depth*.5-.003,roof(x)-.108,.057,.02,.082,r.choice(silt))
            if short and j%2==1:
                tube(((l+u)/2,d+.131,(z+Z)*.5-.146),((l+u)/2,d+.146,(z+Z)*.5-.146),.025,iron)
        for x in [a,b]:
            h=top(x)
            rect(x-depth*.5,x+depth*.5,.013,d+.029,h-.069,h-base+.424,colour)
            rect(x-.018-depth*.5,x+.018+depth*.5,.006,d+.043,h,.086,coping)
            line((x,.033),(x,d),h,h,rail)
        n=max(1,round((b-a)/2.076))
        for k in range(n):
            x=a+(b-a)*k/n;X=a+(b-a)*(k+1)/n
            line((x,d),(X,d),top(x),top(X),rail)
        if not short:
            rect(a+.114,b-.114,.026,d-depth*.5,base+.061,.12,runoff[2])
            # The shade arms have shoes and dowels set into the bottom.
            p=(HALL.w*.5-7.745-.471)/6.
            x0=-HALL.w*.5 if a<0 else 7.745
            for j in range(6):
                for dx in (-1.327,1.327):
                    x=x0+.2355+(j+.5)*p+dx
                    if a+.159<x<b-.159:
                        tube((x,1.389,base+.041),(x,1.389,BASE+.125),.027,iron)
                        cyl(x,-1.389,base+.098,.074,.088,strap)
                        tube((x,1.39,BASE-.016),(x,d,BASE-.016),.027,iron)
            for j in range(n):
                x=a+(b-a)*(j+.55)/n
                rect(x-.142,x+.142,d-.531,d-.31,base+.073,.051,iron)
                for k in range(6):
                    u=x-.115+.045*k
                    bar(u,.42-d,base+.074,.021,.199,.009,strap)

def build():
    r=Random(577832)
    central(r);returns(r)
    setgroup(KERB,'Queen’s Building / basement walks and railings')
    for a,b in SPANS:trench(HALL,a,b,1.871,68.314,pressed[0],r)
    trench(RIGHT_FRONT,1.027,25.243,.715,69.339,common[1],r,.867,True)
