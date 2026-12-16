"""Sections for the stepped gardens on the east side of Woodland Road.

s increases downhill from Tyndall Avenue. The street datum comes from the
existing LiDAR trace. The first-floor landings and wall offsets below are
estimates from the mapped house lines, terrain and the two street views.
They are not surveyed thresholds. All heights are in metres AOD.
"""
# OSM way, street-facing wall, downhill half (door on left), s interval,
# distance back at threshold, threshold, approximate gate station
HOUSES=(
    (295167543,0,False,163.00,171.40,13.33,58.683,169.70),
    (175457431,0,True,171.40,179.80,13.69,58.038,173.04),
    (175457429,0,False,222.10,230.80,12.55,54.176,228.78),
    (295305458,1,True,230.80,238.90,12.77,53.446,232.67),
    (295305460,4,False,242.20,248.49,12.62,52.694,247.08),
    (295305460,4,True,248.49,254.80,12.76,52.314,249.94),
    (296100195,1,False,254.80,261.10,13.23,51.703,259.72),
    (296100196,1,True,261.10,267.20,13.36,50.964,262.47),
    (295305465,5,False,267.26,273.80,12.28,50.997,272.35),
    (295305463,0,True,273.80,279.90,12.26,50.254,275.18),
    (295305461,3,False,279.90,285.95,12.11,50.096,284.60),
    (295305461,3,True,285.95,292.00,12.01,49.543,287.32),
    (295305466,0,False,292.00,298.40,10.65,48.987,297.03),
    (295305457,0,True,298.40,304.70,10.54,48.197,299.80),
    (295305464,1,False,304.70,313.77,10.18,47.774,309.12),
)
STATIONS=(161.2,163.,177.,181.,182.9,210.,216.,222.,226.,229.,233.,238.,241.,244.,248.,255.,262.,268.,274.,280.,285.,289.,292.,295.,302.,309.,312.5,314.)
REVEAL=(.36,1.55,1.82,1.34,.05,.07,1.85,2.17,1.78,1.48,.87,.69,1.31,1.77,2.02,2.17,2.21,2.24,2.09,2.32,2.18,2.26,2.19,2.14,1.97,1.80,1.88,.07)
def bank(s):
    import numpy as np
    return np.interp(s,STATIONS,REVEAL)
