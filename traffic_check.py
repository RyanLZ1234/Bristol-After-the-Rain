"""Independent static-vehicle footprint and wheel-height regression check.
Blender command line: -P traffic_check.py -- run-id. No model is saved.
Using the generation ledger permits checking all tyres, including far roads.
"""
import sys,os
sys.path.insert(0,os.getcwd())
import activity
from vehicles import wheel_layout
from mathutils import Euler
from math import *
import csv
from mathutils.bvhtree import BVHTree
import numpy as np
from mathutils import Vector
ledger=[]
class Complete(Exception):pass
def add(x,y,z,t,k,i,s,roll=0,travel=None):
    hatch=k=='car' and i%5 in (0,2,4)
    typ='round' if i==22 else 'courier' if i==30 and k=='van' else 'hatch' if hatch else k
    L,w,u,v={'round':(2.125,.909,-1.224,1.285),'courier':(2.344,.952,-1.459,1.389),
        'van':(2.69,1.015,-1.666,1.596),'bus':(5.339,1.266,-2.996,2.899),
        'hatch':(2.16,.89,-1.213,1.357),'car':(2.404,.917,-1.302,1.446),
        'taxi':(2.428,.948,-1.371,1.514),'suv':(2.428,.964,-1.316,1.46)}[typ]
    R=np.array([[cos(t),sin(t)],[-sin(t),cos(t)]])
    box=np.array([x,y])+np.array([[a,b] for a in [-L,L] for b in [-w,w]])@R
    T=Euler((roll,-atan(s),t),'XYZ').to_matrix()
    u,v,w,rad=wheel_layout(k,i);tyres=[]
    for a in (u,v):
        for d in (-1,1):
            q=Vector((x,y,z))+T@Vector((a,d*(w-.046-.295*rad),(travel or {}).get((int(a>0),d),0)-.014))
            tyres.append((q[:2],q.z))
    ledger.append((str(i)+'.'+typ,x,y,z,R,box,tyres))
def done():raise Complete()
activity.flush=done
activity.vehicle=add
try:activity.build()
except Complete:pass
import parkbed
src=parkbed.land()
surfaces={k:BVHTree.FromPolygons(src[k+'V'].tolist(),src[k+'F'].tolist(),all_triangles=True) for k in ['asphalt','deck','paving','college','deckside','grass','concrete']}
def above(v):
    pts=[]
    for k,b in surfaces.items():
        p=b.ray_cast(Vector((*v,155)),Vector((0,0,-1)),225)[0]
        if p:pts.append((p.z,k))
    return max(pts) if pts else (0,'outside')
def sat(a,b):
    for d in list(a[4])+list(b[4]):
        u=a[5]@d;v=b[5]@d
        if u.min()>v.max() or v.min()>u.max():return False
    return True
table=[]
for a in ledger:
    name,x,y,z,_,bb,tyres=a
    coll=[b[0] for b in ledger if b is not a and abs(b[3]-z)<2.5 and sat(a,b)]
    state=[];gaps=[]
    for xy,h in tyres:
        q,k=above(xy)
        state.append(k);gaps.append(h-q)
    bad=sum(k not in ['asphalt','deck'] for k in state)
    row=[name,round(x,3),round(y,3),round(z,3),','.join(coll),bad,round(max(map(abs,gaps)),4),','.join(state),','.join('%.3f'%h for h in gaps)]
    table.append(row)
    if coll or bad or row[6]>.083:print(row)
code=sys.argv[-1] if '--' in sys.argv else 'current'
with open('checks/'+code+'-transport.csv','w',encoding='utf-8-sig',newline='') as f:
    wr=csv.writer(f)
    wr.writerow('id E N AOD overlap non_road_wheels max_dz surfaces offsets'.split())
    wr.writerows(table)
print('Traffic',len(ledger),'vehicles',sum(bool(a[4]) for a in table),'with body-envelope overlap;',sum(a[5] for a in table),'tyres off road,',sum(a[6]>.083 for a in table),'over 83 mm')
