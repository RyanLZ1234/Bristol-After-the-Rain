"""Browns, the former City Museum and Library. The lower workshop and
lecture theatre on the back lot keep their separate wall-cut profiles.
"""
from brown_lane import *

def build(p):
    with frame(ref.X,ref.Y,0.,ref.A):
        with frame(0.,D,0.,-pi/2):
            west()
        import brown_loggia
        brown_loggia.build()
        import brown_terrace
        brown_terrace.build()
        import brown_cafe
        brown_cafe.build()
        import brown_roof
        brown_roof.build()
