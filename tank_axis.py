"""Tankard's Close. OSM coordinates in metres from E358500 N173000.
s follows University Walk, d positive towards Biomedical Sciences. Edge
coordinates below face outwards from each individual building.
"""
from walk_axis import Edge,WALK,LEFT_FRONT
from math import dist,atan2,hypot,sin,cos
from bisect import bisect_right

BIO=-3923859
ADA=41180601
STORE=729752004
HOOD=1160692342
FACE=Edge((-116.364,376.926),(-116.843,319.283))
LAB=Edge((-116.049,415.317),(-116.319,382.342))
TOWER=Edge((-119.189,382.365),(-119.233,376.949))
SHIELD=Edge((-134.112,315.621),(-137.103,312.687))
MATH=Edge((-136.12,370.5),(-137.672,381.814))
AD=Edge((-131.663,382.99),(-134.344,402.554))
FIRE=Edge((-129.152,355.387),(-130.922,368.314))
NORTH=Edge((-136.161,403.77),(-152.139,402.467))
END=Edge((-167.631,278.289),(-176.366,287.562))
SERVICE=Edge((-130.15,352.192),(-130.564,355.198))
WING=Edge((-135.525,311.084),(-138.775,307.907))

# Measured railing returns, canopy position and brick apron corners.
# The slot behind the flyover has two long wall edges. Do not use the
# ramp itself as a terrain break, or it fills the court to pavement level.
RAILS={
 224639279:[(-117.394,353.811),(-117.363,357.559),(-117.47,359.784),(-119.038,371.943),(-119.073,372.722),(-118.938,373.076),(-118.623,373.374),(-118.358,373.472),(-116.392,373.456)],
 224639281:[(-118.425,342.486),(-118.954,342.346),(-119.401,342.049),(-119.782,341.429),(-121.324,338.083),(-124.134,333.457)],
 224639283:[(-109.883,421.595),(-110.842,422.392),(-111.867,422.835),(-114.182,423.532),(-114.578,423.58),(-114.995,423.483),(-115.337,423.297),(-118.865,420.189),(-123.372,416.211),(-123.877,415.581),(-124.231,414.772),(-124.463,413.695),(-124.493,412.583),(-120.55,383.266),(-120.332,382.775),(-120.105,382.506),(-119.779,382.37),(-119.189,382.365)],
 1160692282:[(-125.133,331.931),(-119.828,328.139),(-116.771,328.125)],
 1160692283:[(-124.134,333.457),(-119.443,330.16),(-118.903,329.978),(-118.569,329.964),(-118.425,342.486)],
 1160692288:[(-134.552,322.131),(-129.756,326.619),(-127.513,328.98),(-125.133,331.931)]}
GARDEN=[(-181.331,298.113),(-175.786,302.372),(-175.101,302.922),(-174.366,303.495),(-168.674,307.975),(-148.002,325.767),(-134.717,336.758),(-146.442,348.244),(-150.66,350.67)]
SCREEN=[(-133.562,339.529),(-132.429,341.222),(-131.343,343.17),(-130.324,345.487),(-129.606,347.46),(-129.018,349.602),(-128.508,352.49)]
FLIGHT_A=Edge((-132.689,320.537),(-130.273,322.897))
FLIGHT_B=Edge((-128.886,324.265),(-125.166,327.916))
BRIDGE=[(-124.627,332.694),(-119.494,329.093),(-117.576,329.088),(-117.514,342.545)]
STAIRS={1160692275,1160692277,1160680138}
ENTRANCE=71.667
DOOR=ENTRANCE+7*.136
COURT=68.128
ALANDING=71.828
ADOOR=ALANDING+15*.136
APRON=71.943
NBASE=72.118
NTOP=NBASE+11*.148
CROWN=71.793
CROSS=267.61

# Limits of bitmac at each side. The traffic axis stays on the OSM line.
# Parking is on the left only. Its depth follows the available width
# between the garden wall and the one-way running lane.
WEST=[(253.,2.73),(265.,2.73),(268.78,2.73),(273.25,3.82),(282.27,4.137),
 (284.27,4.324),(286.44,5.939),(291.519,6.246),(300.27,6.191),
 (311.22,5.658),(320.37,4.948),(325.38,5.214),(334.761,5.31),(343.19,5.221),
 (346.45,5.19),(353.61,5.28),(362.07,5.573),(371.94,5.393),(376.462,5.29),
 (395.316,5.296),(399.74,4.099),(403.43,2.73),(409.,2.73)]
EAST=[(255.,2.73),(301.,2.73),(310.71,2.126),(323.97,1.997),
 (334.819,1.862),(344.974,1.594),(351.861,1.635),(365.737,1.847),
 (383.14,1.938),(394.151,2.031),(400.536,2.22),(404.49,2.73),(409.,2.73)]
def offset(s,side):
    row=EAST if side>0 else WEST
    k=min(max(bisect_right(row,(s,1.e4))-1,0),len(row)-2)
    a,h=row[k];b,H=row[k+1]
    # Piecewise Hermite, monotonicity limited at sharp turn-ins.
    t=max(0.,min(1.,(s-a)/(b-a)))
    def grad(i):
        if i==0 or i==len(row)-1:return 0.
        p,q=row[i-1];x,y=row[i];k,l=row[i+1]
        a=(y-q)/(x-p);b=(l-y)/(k-x)
        return 2*a*b/(a+b) if a*b>0 else 0.
    return h+(H-h)*(3-2*t)*t*t+(b-a)*t*(1-t)*(grad(k)*(1-t)-grad(k+1)*t)


# Terrain drops across these walls, NOT in the street or across the bridge.
# Each line is ordered from left to right as viewed from the pavement.
WELL_A=[FACE.point(34.458,-.344),*RAILS[224639281],*RAILS[1160692288][::-1],
        FLIGHT_A.point(-.043,.11),(-129.128,316.94),(-124.18,311.414),(-116.198,318.884)]
WELL_B=[FACE.point(23.106,-.292),*RAILS[224639279][:-1],FACE.point(3.473,-.29)]
WELL_C=[*RAILS[224639283],(-115.572,382.288),(-115.584,414.957),(-109.146,414.891)]
BRICK_DOOR=Edge((-175.101,302.922),(-175.621,303.816))
STAIRS.update((1160692285,257126827))
# Yard heights refer to the walking surface, not the road grid.
YARD=71.784
TOWER_BASE=71.679
RAMP_BASE=71.521
GATE=71.901
N1=1.242
N2=10.788
NSTEP=.33
def northern(x):
    # Most of the path between flights is almost flat.
    return NBASE+.148*min(6.,max(0.,(x-N1)/NSTEP))+.148*min(5.,max(0.,(x-N2)/NSTEP))


CANT=Edge((-149.862,304.884),(-131.073,284.576))
STAIRS.add(89374510)


# Kerbside crossings visible in front of the curved wall, its service
# door and the accessible ramp. s, side, half-width, flare and depth.
DROPS=[(323.951,-1,.852,.594,.836),(344.211,-1,.972,.705,.816),(336.682,1,.984,.672,.823)]
# Path 89374510 has 29 treads and meets 1160692296 at x=11.347.
# Staggered shallow landings absorb the measured fall of the hillside.
CANT_RISE=.176
CANT_TOP=72.139
CANT_FOOT=65.802
CANT_HALF=2.072
CANT_RUNS=((.063,5,.681),(3.922,5,.704),(7.973,4,.669),
           (12.994,5,.784),(17.792,5,.783),(22.774,5,.805))
CANT_STEPS=tuple(x+k*p for x,n,p in CANT_RUNS for k in range(n))
CANT_PITCH=(CANT_TOP-CANT_FOOT-29*CANT_RISE)/CANT.w
def cant_z(x):
    return CANT_TOP-CANT_PITCH*x-CANT_RISE*bisect_right(CANT_STEPS,x)
def aisle(x,d):
    # Same surface as the intermediate landing at its junction. Blend
    # towards the crossfall of the existing path by the far building.
    t=d-CANT_HALF
    f=(t/7.884)**2
    return CANT_TOP-CANT_PITCH*x-14*CANT_RISE+.002+.022*t+f*(.097-.133*(x-10.578))
def ramp_center(x):
    return 1.7748+(1.8147-1.7748)*(x-34.4559)/(46.9787-34.4559)
