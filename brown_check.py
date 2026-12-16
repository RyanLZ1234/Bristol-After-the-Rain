"""Reopened scene tests for 97655812 by both street names. A probe can
detect an error in the geometry. It is not a measurement on the real site.
"""
import os,sys
sys.path.insert(0,os.getcwd())
import bpy
import numpy as np
from school_check import FULL,Read,base,top,cast,compact
from brown_axis import xy,C,S,W,D
from brown_terrace import CP,FP,PRE,LIP,EDGE,TURN,UPPER,DL,DU,DOWN,LAND,lower,upperstep,POD,FLOOR
import brown_roof as hip
from brown_openings import WEST,FRONT,OC
from math import hypot
STAIR=PRE+'11'
SIDE=PRE+'12'
COVER=PRE+'15'
GALLERY=PRE+'08'
PAVER='Triangle paving / Old Museum forecourt'
def steps(b):
    for u in np.linspace(-EDGE+.192,EDGE-.191,37):
        x=CP+u
        for isup in (False,True):
            start=UPPER if isup else TURN
            delta=DU if isup else DL
            for j in range(1,6):
                z=upperstep(x,j) if isup else lower(x,j)
                for advance in (.078,.161,.25):
                    y=-start-delta*j+advance
                    a=xy(x,y)
                    h=top(STAIR,*a,z+.031,.145)
                    b.trace('stone treads and beds',h-z,-.024,.0023,compact(x,y))
                    b.trace('buried terrain',z-base(*a),.11,1.55,compact(x,y))
        a=xy(x,-DOWN-.097)
        street=base(*a)
        flag=top(PAVER,*a,street+.04,.05)
        b.trace('bottom riser',lower(x,5)-max(street,flag),.139,.218,compact(x,-DOWN))
        for y in (-2.49,-2.813,-3.335,-3.689):
            h=top(STAIR,*xy(x,y),LIP+.025,.152)
            b.trace('half landing',h-LIP,-.01,.004,compact(x,y))
    for x in np.linspace(CP-FP-.324,CP-FP+.326,9):
        for y in np.arange(-6.099,2.733,.032):
            p=xy(x,y)
            g=base(*p)
            if y< -DOWN:z=g
            elif y< -TURN:z=lower(x,int(np.ceil((-y-TURN)/DL)))
            elif y< -LAND:z=LIP
            elif y< -UPPER:z=upperstep(x,int(np.ceil((-y-UPPER)/DU)))
            else:z=POD
            h=cast(PRE,(*p,z+.23),limit=1.937)
            b.trace('walking clearance',h,2.,100.,compact(x,y))
    for x in np.arange(.728,W-.76,.134):
        if abs(x-CP)<EDGE+.58:continue
        for y in np.arange(-3.71,-.33,.1893):
            a=xy(x,y)
            b.trace('terrace terrain',LIP-base(*a),.089,1.784,compact(x,y))
            b.trace('side platform',top(SIDE,*a,LIP+.014,.126)-LIP,-.011,.001,compact(x,y))
    for y in np.linspace(.338,2.568,20):
        for x in (CP-FP,CP,CP+FP):
            a=xy(x,y)
            z=top(GALLERY,*a,POD+.026,.125)
            if x==CP-FP and y>1.646:
                b.trace('entrance mat',z-POD,.0178,.022,compact(x,y))
            else:
                b.trace('loggia floor',z-POD,-.066,.012,compact(x,y))
    # The fixed iron grille across the two right-hand doors is 30.5 mm
    # above the floor. Check it separately, from below, not as paving.
    for x in FRONT[3:5]:
        p=xy(x+.051,2.583)
        z=cast(GALLERY,(*p,POD+.011),limit=.16)
        b.trace('fixed grille clearance',z+.011,.029,.033,x)
def glazing(b):
    for x in (FRONT[0],FRONT[1],FRONT[5],FRONT[6]):
        for dx in (-1.117,-.776,-.416,.446,.762,1.103):
            a=xy(x+dx,-1.)
            s=cast(PRE,(*a,54.774),(-S,C,0),3.,True)
            b.trace('south glazing',s[0]-1.,.211,.412,(x+dx,s[1]))
    for x in WEST[1:8]:
        for dx in (-.527,-.326,.252,.44):
            z=OC-.299
            a=xy(-1.,D-x-dx)
            d,m=cast(PRE,(*a,z),(C,S,0.),limit=3.,info=True)
            b.trace('west oculus',d-1.,.135,.253,(x+dx,m))
            if m and not any(q in m[1]for q in ('reflected street','charcoal joints')):
                b.errors.append(('round light backing',(x+dx,z),m))
    for dx in (-1.063,-.421,.35,.709,.998):
        a=xy(-1.,D-WEST[8]-dx)
        b.trace('street corner west',cast(PRE,(*a,54.827),(C,S,0.),limit=3.)-1.,.251,.436,dx)
    for x in FRONT[2:5]:
        for dx in (-.724,-.38,.079,.483,.761):
            a=xy(x+dx,-.72)
            b.trace('arcade depth',cast(PRE,(*a,54.315),(-S,C,0),6.)-.72,2.74,3.31,(x,dx))

def roof(b):
    for x in np.arange(.779,W-.757,.2237):
        for y in np.arange(.835,D-.8,.2318):
            z=hip.slope(x,y)
            if z<hip.Z+.366:continue
            p=xy(x,y)
            h=top(COVER,*p,z+.308,.415)
            b.trace('joined roof planes',h-z,-.00024,.192,compact(x,y))
    pre=PRE+'18'
    for x,y,z,tag in [(17.477,21.94,59.723,'strip'),(23.984,22.147,60.76,'yard')]:
        l=4.827 if tag=='strip' else 1.5
        for v in np.linspace(y-l,y+l,39):
            h=top(pre,*xy(x,v),z+.26,.4)
            b.trace('ridge of '+tag+' light',h-z,.057,.068,compact(x,v))
    for x in (15.546,16.37,18.648,19.12,20.844):
        for y in np.arange(15.879,26.953,.187):
            g=top('97655812',*xy(x,y),61.28,3.1)
            b.trace('lower service deck',g-hip.COURT,-.00015,.071,compact(x,y))

def flags(b):
    # All top polygons, not just the last clipped polygon per slab. Work
    # from the re-opened scene. Use actual stored polygon vertex indices.
    n=0
    for ob in bpy.context.scene.objects:
        if ob.type!='MESH' or not ob.name.startswith(PAVER):continue
        n+=int(ob['Sett count'])
        layer=ob.data.attributes['Paving / fresh face'].data
        matrix=ob.matrix_world
        for item in ob.data.polygons:
            if min(layer[i].value for i in item.vertices)<.6:continue
            p=matrix@item.center
            gap=p.z-base(p.x,p.y)
            b.trace('apron cap',gap,.00008,.0131,compact(p.x,p.y))
    assert n==399,n

def run():
    b=Read()
    for test in (steps,glazing,roof,flags):test(b)
    for tag,samples in b.hits.items():
        print('BROWNS',tag,len(samples),'m',round(min(samples),6),round(max(samples),6),flush=True)
    print('Old City Museum',sum(map(len,b.hits.values())),'samples',len(b.errors),'exceptions','full' if FULL else 'pilot',flush=True)
    if b.errors:
        for tag in sorted(set(e[0] for e in b.errors)):
            err=[e for e in b.errors if e[0]==tag]
            print('FAIL',tag,len(err),err[:2],err[-1:],flush=True)
        raise AssertionError(b.errors[-2:])
if __name__=='__main__':run()
