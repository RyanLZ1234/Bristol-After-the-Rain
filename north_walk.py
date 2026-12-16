"""Walking lines for the Blender survey and offline viewer.
Coordinates follow the same distance/offsets as the measured roads.
The exported navgrid (not a DEM prediction) determines the final ground.
"""
from north_course import route
from math import dist,ceil
import numpy as np

def lined(key,start,end,offsets,step=4):
    course=route(key)
    a,b=zip(*offsets)
    return [course.world((s,float(np.interp(s,a,b))))[:2]for s in np.linspace(start,end,ceil(abs(end-start)/step)+1)]

def smooth(controls,spacing=.1):
    # Corner cutting twice. Keep the exact Wills connection at both ends.
    path=np.array(controls,dtype=float)[:,:2]
    for k in range(3):
        a,b=path[:-1],path[1:]
        middle=np.stack([a*.75+b*.25,a*.25+b*.75],axis=1)
        path=np.vstack((path[0],middle.reshape(-1,2),path[-1]))
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
    n=round(s[-1]/spacing)
    st=np.linspace(0,s[-1],n+1)
    return dict(extent=round(float(s[-1]),4),xy=np.round(np.stack([np.interp(st,s,q) for q in path.T],axis=1),5).tolist())

def triangle(start):
    origin=start[:2]
    points=[origin,(-403.56,156.73),(-410.179,158.517)]
    points+=lined('Triangle S',0,242,[(0,.25),(58,.18),(84,-.48),(119,-1.21),(176,-.821),(205,.19),(233,.64),(242,.57)])
    points+=[(-650.964,199.605)]
    points+=lined('Triangle W',1.8,88,[(0,.46),(10,-.81),(20,-.81),(37,.024),(58,.42),(83,.28)])
    points+=[(-643.482,293.822),(-641.439,298.658),(-639.282,300.837)]
    points+=lined('Queens',63,316,[(63,.32),(102,-.582),(149,-1.11),(190,-.19),(229,-.147),(249,-1.373),(260,-1.376),(276,-.107),(316,.28)])
    points+=[(-419.69,168.243),(-413.97,166.119),(-407.92,162.824),(-403.277,158.479),origin]
    return smooth(points)


def tours(start):
    return dict(triangle=dict(**triangle(start),
        name='Triangle',title='Wills　—　Triangle　—　Queen’s Rd',
        key='Y',colour='#efa971',ids=[128,129,130,*range(146,163)],
        stops=[(0,'Wills'),(136,'Berkeley'),(235,'Byron Pl'),(286,'Clifton'),(442,'Canopy'),(527,'Browns')],
        captions=[(0,'Wills Memorial Building'),(38,'Triangle South'),(157,'Berkeley Crescent'),
                  (185,'Byron Place'),(247,'Berkeley Place'),(260,'Clifton Heights'),
                  (306,'Triangle West'),(363,'Queen’s Road'),(419,'Queen’s Road  /  Gallery'),
                  (514,'Bristol Museum & Art Gallery'),(564,'Park Street  /  Wills')],
        # View offsets in route order, independent of direction. Positive = right.
        look=[(0,0,7),(26,-6,4),(84,-9,3),(129,-16,4),(166,-6,5),(206,-16,3),
              (232,14,3),(249,7,6),(267,-11,10),(277,-26,19),(291,13,5),
              (313,7,6),(336,3,3),(361,0,4),(394,-5,4),(431,-18,9),(464,-9,7),
              (484,16,5),(503,8,4),(536,-14,14),(559,-10,14),(611,-8,12),(637,1,4),(652,0,2)]))
