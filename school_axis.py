"""Medical School wall and Museum Lecture Theatre, local axes in metres.
s runs downhill along the gable. d positive inside Geography. The lecture
theatre (x, y) frame follows OSM 36990873 from its north gate to the three
arches on OSM 97655812. Both use national datum for vertical measurements.
"""
from math import cos,sin,atan2,pi
GEO=-.3281219
C,S=cos(GEO),sin(GEO)
A=GEO-pi/2
def world(s,d):
    x=d-17.811
    y=-s-5.004
    return -442+C*x-S*y,282+S*x+C*y
def local(x,y):
    a=x+442
    b=y-282
    return S*a-C*b-5.004,C*a+S*b+17.811
M=atan2(-6.8093,27.3749)
V,W=cos(M),sin(M)
def join(x,y):return (10.1397+V*x-W*y,-2.7179+W*x+V*y)
def museum(x,y):return world(*join(x,y))
def gallery(s,d):return V*(s-10.1397)+W*(d+2.7179),-W*(s-10.1397)+V*(d+2.7179)
def parapet(s):
    # The basement void is wider at the low end of the pavement.
    return -.908-.171*s if s<5.7 else -1.8827-.041*(s-5.7)
def coping(s):return 57.438-.0751*s
def lip(s):return 56.929-.062*(s-4.99)
STREET=-1.787
FLOOR=56.036
MAINDOOR=58.767
LAND=58.002
