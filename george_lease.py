"""Tree bays and street occupancy on Great George Street.
The T40 generated car centres and 11 road-centred OSM trunks are replaced
together. Centres and crown radii interpreted from the dated field views.
"""
from math import pi
from george_grade import *

TREES=[(43.64,4.69,12.62,4.88),(56.393,4.809,15.72,6.51),(78.94,4.834,17.31,6.112),
       (91.51,4.761,15.37,6.73),(103.09,4.84,13.814,4.651),(112.362,4.723,16.52,5.726),
       (123.1,4.679,15.816,6.93),(134.61,4.74,16.248,5.969),(147.244,4.918,14.49,5.392),
       (161.17,5.124,15.781,5.44),(203.28,4.873,14.213,5.693)]
GARDEN=[(45.643,12.38,9.38,3.58),(49.417,24.145,13.29,5.197),
        (56.877,15.804,9.713,3.566),(61.712,24.14,13.473,4.916),
        (84.34,17.64,10.62,4.272),(90.564,11.374,9.89,4.473),
        (93.46,25.94,12.454,5.672),(88.52,37.83,13.735,5.572),
        (84.314,59.67,14.37,5.302),(94.41,49.04,13.73,4.633)]
def old_tree(x,y):
    t,v=loc(x,y)
    import brandon
    return (41<t<207 and 1.65<v<5.83) or brandon.reserved(t,v)
def plant(poles,surface):
    from mathutils import Vector
    for t,v,h,r in TREES+GARDEN:
        x,y=pos(t,v)
        q=surface.ray_cast(Vector((x,y,95.)),Vector((0,0,-1)),130.)[0]
        if q is None:
            raise ValueError(('Tree lacks standing surface',t,v,x,y))
        poles.append((x,y,q.z,h,r,'pollard' if v<6 else 'garden'))

    import brandon
    brandon.plant(poles,surface)

# Use the wells between trees, leaving sight lines through the gates.
PARKED=[(19.819,-2.502,1,'car'),(25.989,-2.457,1,'van'),(29.96,2.459,-1,'car'),
        (46.521,-2.418,1,'car'),(49.431,4.595,-1,'suv'),(53.111,-2.489,-1,'car'),
        (61.223,4.524,-1,'car'),(83.603,4.589,1,'car'),(96.814,4.555,-1,'suv'),
        (93.6,-2.469,-1,'car'),(99.381,-2.444,1,'car'),(106.654,-2.493,1,'car'),
        (119.64,-2.458,1,'car'),(128.563,-2.454,1,'suv'),(140.127,4.61,-1,'car'),
        (153.611,4.573,-1,'suv'),(159.08,-2.463,1,'car'),
        (174.411,-2.465,-1,'car'),(192.144,-2.49,1,'car')]
def actors(park):
    import brandon
    brandon.vehicles(park)
    for i,(t,v,sgn,kind) in enumerate(PARKED):
        park(*pos(t,v),theta+.004765+(pi if sgn<0 else 0.),kind,3161+i)
