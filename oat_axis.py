"""Former Baptist College, 43 Woodland Road (OSM 265348914), and
1 University Walk (265348915). Local oblique grid s south along the
life-size east face of the chapel, d west to Woodland Road, heights AOD.
There is a different building numbered 45 immediately to the south.
Keep it separate. Meter-level DSM evidence and photography in field_notes.
"""
from math import hypot,atan2,pi,dist
from walk_axis import Edge

COLLEGE=265348914
HOUSE=265348915
CAMPUS=(COLLEGE,HOUSE)
# Finished masonry plane, not the projecting corner turrets.
PLANE=Edge((-323.598,373.246),(-331.773,387.149))
def pt(s,d):return PLANE.point(-s,-d)
def local(x,y):
    a,b=PLANE.local(x,y)
    return -a,-b
def edge(a,b):return Edge(pt(*a),pt(*b))
def west(a,b,d):return edge((a,d),(b,d))
def east(a,b,d):return edge((b,d),(a,d))
def north(s,a,b):return edge((s,a),(s,b))
def south(s,a,b):return edge((s,b),(s,a))
def course(x=0.,d=0.):return *pt(x,d),0.,PLANE.a-pi
# Corners of the administration building, before setting out bay windows.
WEST=20.162
STAIR_N=-6.755
STAIR_W=16.285
END=-17.188
SIDE=9.582
CHURCH_END=.937
CHURCH_F=79.683
CHURCH_R=82.063
TOWER=84.231
FAR=29.993
# Faces read with their course (positive s) decreasing from left to right
# when seen across the road on the east.
LOW=(9.291,16.137,-3.964,9.182)
HIGH=(18.548,29.521,-4.028,13.538)
NO1=(38.596,48.371,-4.232,1.196)
DOOR=37.223
PAVILION=75.553
# North entrance and southern service entrance break the original line.
# Survey way 1156160858 (and 859,860 for the service wall).
GARDEN=((48.371,-4.232),(52.945,-4.402),(71.834,-5.828),(73.906,-5.90),
    (69.40,11.7),(59.871,48.31),(59.103,48.211),(30.89,39.537),(2.64,29.51),
    (-15.521,21.931),(-19.121,20.419),(-24.99,17.47),(-30.61,14.196),
    (-34.99,11.27),(-36.72,9.884))
# Local corners of the bay facing Woodland Road.
PARLOUR=((20.949,WEST),(21.027,22.973),(22.927,25.257),
         (27.349,25.279),(29.314,22.944),(29.373,WEST))
# local survey points where lower courses above paths differ from bare DTM
def dist_to(a,b):return dist(pt(*a),pt(*b))
