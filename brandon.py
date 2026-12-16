"""Charlotte Street South turn and upper limit of Great George Street.
All XY are in the street frame; placements documented in field_notes_t41.
"""

from math import sin,cos,pi
# Fresh cut-outs for the perpendicular parking layout. The several-trees'
# worth of relict planting bays remain part of the pavement.
DEEP=[(178.122,198.833,2.778),(205.347,212.698,2.623),
      (216.539,221.403,2.74),(224.765,230.286,2.813),
      (234.581,239.75,2.703),(243.295,248.694,2.64)]
# Heights are interpreted from September street photography. The filtered
# DSM on this hillside records only part of the crowns. Do not use it as
# an inventory of trees. OSM supplies the stems marked in the field log.
BOLES=[
 (201.511,-4.52,14.2,6.4),(205.093,-4.83,17.4,6.1),
 (214.363,4.336,16.01,6.2),(223.128,4.431,17.3,6.3),
 (226.169,-4.78,15.4,5.63),(232.22,4.152,18.9,7.412),
 (241.582,4.612,16.6,6.43),(246.367,-4.818,7.529,2.924),
 (252.764,5.176,18.11,6.514),(260.621,4.331,17.1,6.19),
 (263.316,-4.841,7.9,3.17),(269.187,4.674,13.49,5.492)]
PARK=[(178.81,27.68,11.871,5.86),(177.992,39.84,13.937,6.551),
      (179.74,52.26,13.541,6.538),(178.36,62.57,12.407,5.038),
      (179.13,15.97,10.9,5.6),(185.65,34.54,12.11,5.9),(180.26,46.2,12.49,6.07),
      (194.76,46.96,15.04,6.64),(212.26,38.02,13.45,6.74),(212.43,23.36,13.65,5.81),
      (232.4,28.82,14.19,6.95),(247.63,40.59,14.84,6.713),(266.87,30.26,11.417,5.39),
      (275.11,20.99,13.,6.4),(277.04,39.99,16.29,7.3),(282.65,14.19,14.88,7.316),
      (285.57,31.76,15.16,6.4),(289.02,1.48,15.54,7.49),(300.43,-2.11,13.46,5.7),
      (303.49,12.43,11.76,4.83),(303.24,33.57,11.68,5.407),
      (311.06,-10.26,13.54,6.53),(317.53,27.51,14.85,6.21),(322.09,45.2,12.401,5.76),
      (323.47,4.5,10.92,4.72),(298.071,-20.472,14.33,7.404)]
def reserved(t,v):
    return any((t-a)**2+(v-b)**2<2.13**2 for a,b,_,_ in BOLES+PARK)
def plant(poles,surface):
    from mathutils import Vector
    from george_grade import pos
    for i,(t,v,h,r) in enumerate(BOLES+PARK):
        x,y=pos(t,v)
        q=surface.ray_cast(Vector((x,y,97.)),Vector((0,0,-1)),147.)[0]
        if q is None:raise RuntimeError(('Brandon Hill footing',i,t,v))
        if i<len(BOLES):poles.append((x,y,q.z,h,r,"avenue" if h>9.8 else "sapling"))
        else:poles.append((x,y,q.z,h,r))
def vehicles(park):
    import brandon_climb
    brandon_climb.residents(park)
    from george_grade import pos,theta
    # Clear the kerb with the projecting bumpers, not just the tyres.
    # Leave room for the remaining narrow lane opposite the parallel bays.
    for i,(t,v,d) in enumerate([(180.38,3.737,89),(183.268,3.681,-92),(186.285,3.93,-91),
        (189.113,3.964,88),(195.781,3.746,-94),(209.579,3.581,-89),(219.317,3.923,-92),
        (227.446,3.723,89),(237.132,3.868,93),(247.051,3.793,91),(264.71,-2.303,179)]):
        park(*pos(t,v),theta+pi*d/180,'suv' if i in (1,5,7) else 'car',([3783,3786,3785,3780,3781,3784,3779,3787,3789,3792,3794][i]))


def throat(t,side):
    u=max(0.,min(1.,(t-269.771)/4.829))
    return side*(3.622-(2.096 if side<0 else 1.691)*u*u*(3.-2.*u))
