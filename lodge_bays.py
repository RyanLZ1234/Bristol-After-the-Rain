"""Static parking on University Walk.
Only regular bays long enough for wheel and bumper clearance are filled.
Store station and off-centre distance in metres. Angles from route tangent.
"""
from math import pi
cars=[(32.156,-3.504,-1.123,882),
      (38.137,-3.706,pi-1.138,889),
      (44.093,-3.799,-1.163,894),
      (69.894,-4.588,pi-1.121,898),
      (79.21,-4.792,-1.144,903),
      (116.674,-4.925,pi-1.127,905)]

def build():
    from tank_passage import flyparking
    flyparking(cars,'West Walk')
