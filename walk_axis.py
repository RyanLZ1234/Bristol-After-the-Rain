"""Survey anchors on the Queen's Building (OSM relation 2343323).
Coordinate d is OUT from the wall. Blender modelling frames use y=-d.
The two entrance widths are independent of the curve of University Walk.
"""
from math import atan2,hypot,cos,sin
class Edge:
    def __init__(self,a,b,centred=False):
        x,y=a;u,v=b
        self.w=hypot(u-x,v-y)
        self.a=atan2(v-y,u-x)
        self.u=(u-x)/self.w;self.v=(v-y)/self.w
        self.x=(x+u)*.5 if centred else x
        self.y=(y+v)*.5 if centred else y
    def point(self,x,d):
        return self.x+x*self.u+d*self.v,self.y+x*self.v-d*self.u
    def local(self,x,y):
        a=x-self.x;b=y-self.y
        return a*self.u+b*self.v,a*self.v-b*self.u
    def rect(self,x,X,d,D):
        return [self.point(a,b) for a,b in ((x,d),(x,D),(X,D),(X,d))]
    def place(self):
        return (self.x,self.y,0.,self.a)

WALK=[1306937828,4315922,4315921]
QUEEN=-2343323
HALL=Edge((-194.879,262.811),(-254.373,268.428),True)
RIGHT=Edge((-255.946,267.295),(-257.961,270.061))
RIGHT_FRONT=Edge((-252.83,274.41),(-268.475,295.849))
LEFT=Edge((-190.824,264.09),(-193.618,261.466))
LEFT_FRONT=Edge((-176.366,287.562),(-195.797,269.37))
WORKS=Edge((-276.784,302.846),(-279.34,306.337))
PAD=70.091
DOOR=PAD+.402
WEST_PAD=70.083
WEST_DOOR=WEST_PAD+.410
EAST_DOOR=70.422
BASE=70.026
SPANS=((-29.34,-8.07),(7.76,28.306))


def setback(s):
    """Metres to pull in the offside kerb along the narrow west range."""
    def ease(x):
        x=max(0.,min(1.,x));return x*x*(3.-2.*x)
    return (1.105-.694*ease((s-156.1)/18.77))*ease((s-151.99)/4.18)*ease((180.11-s)/5.8)


# The two saplings are anchored to the paving orientation and stay clear
# of the lowered ramps and the loading door. Width is the soil square.
PITS=[(26.364,4.467,1.319),(-23.637,4.431,1.437)]


# The mapped lower line (1156113855) turns outwards, N of the nosing.
RAMP_END=-2.972
TURN=PAD+.177
EXIT=PAD+.010
def lower(x):
    return TURN+(EXIT-TURN)*min(1.,max(0.,(x+6.48)/(RAMP_END+6.48)))
