"""Coordinates shared by the Unity Street facades, the street and QA.
All dimensions are in local BNG, z AOD. Lots 435067904 and 1308339942
divide one composition at no.3. Retain both legal footprints at the rear.
"""
from math import hypot,atan2
from pathlib import Path
import json,numpy as np
from functools import lru_cache
# OSM way, frontage start, frontage end
PARCELS={1:(292008213,0,1),3:(435067904,3,2),4:(435067907,2,1),
         5:(511355832,1,2),6:(511355831,4,5),7:(511355830,1,2),
         8:(1308339941,3,0),9:(511355829,7,8)}
EXTRA=1308339942
# Modelled first floor band, parapet, front ridge, back ridge, doorway.
LEVELS={1:(20.658,28.199,31.132,31.137,17.242),
        3:(20.659,27.791,27.538,27.568,16.315),
        4:(20.637,28.129,31.002,30.382,16.435),
        5:(19.837,27.661,29.658,29.614,15.891),
        6:(19.307,27.091,28.961,28.842,15.231),
        7:(18.759,26.531,28.256,28.039,14.788),
        8:(17.843,25.468,27.184,27.313,13.868),
        9:(17.237,25.319,26.964,26.709,13.492)}
@lru_cache(None)
def lots():
    from sys import modules
    source=modules.get('kit')
    data=source.city if source else json.loads(Path(__file__).with_name('city.json').read_text(encoding='utf8'))
    return {b['id']:np.asarray(b['pts'],dtype=float) for b in data['buildings']}
@lru_cache(None)
def shape(no):
    i,k,j=PARCELS[no];p=lots()[i];a=p[k];b=p[j];ps=[p]
    if no==3:
        q=lots()[EXTRA]
        b=q[2];ps.append(q)
    w=hypot(*(b-a));x,y=(b-a)/w
    T=np.array([[x,y],[-y,x]])
    return a,atan2(y,x),w,T,[(p-a)@T.T for p in ps]
def world(no,x,y,z):
    a,t,w,M,q=shape(no)
    X,Y=a+np.array([x,y])@M
    return float(X),float(Y),float(z)
def terrain(no,x,y):
    from road_skin import footway
    X,Y,Z=world(no,x,y,LEVELS[no][-1])
    z=footway().height(X,Y,Z)
    if z is None:
        z=footway().height(X,Y,Z-.91)
    if z is None:raise ValueError((no,x,y,X,Y,Z))
    return z
def entrance(no):
    w=shape(no)[2]
    return w*(.5 if no==3 else .838 if no==8 else .143 if no==9 else .155 if no==4 else .183)
def depth(no):
    # Ignore rear stair projections when defining the two roof pitches.
    return {1:12.24,3:12.01,4:11.78,5:11.54,6:11.523,7:11.223,8:11.337,9:11.093}[no]
