"""No 10 Unity Street, upper conversion and rear ranges.
Outside the front door d runs east towards Denmark Street and q runs
back into the block (x=-q, y=-d in the bridge frame). Absolute heights
are in metres AOD. See field_notes_t40.txt for evidence and inferences.
"""
from merchant_arch import *
from unity_college import cell,A,B,C,D
from denmark import Q,END,FACE,BACK
ALU=M('9CA7A8','metal')
ZINC=M('B7B8B5','metal')
DRIP=M('747D80','metal')
LIP=M('C7CAC5','metal')
STEEL=M('606B70','metal')
GASKET=M('323B3F','iron')
AQUA=M('91B2B8','window')
TINT=M('64868E','window')
RIB=M('95A7A4','paint')
FELT=M('747578','slate')
PAVE=M('A58A71','concrete')
PLINTH=M('604538','stone.soiled')
TERR=M('927C69','concrete')
TILE=M('BAAD97','concrete')
WASH=M('E4E0D6','render')
MOSS=M('5F6C38','grass')
CLAD=M('A6AFAD','paint')
SEED=6077

def stock():
    group('College  •  stepped classroom ranges and shop soffits')
    # Tie the retained facades to masonry backings. Never run a wall
    # through the four-metre-deep shop displays on the eastern flank.
    for a,b,q,h in A,B,C,D:
        u=min(b,75.731)
        cell(a,u,q+.514,12.087,10.296,31.711,RED)
        cell(a,b,q+.398,11.786,31.694,31.932,FELT)
        cell(a,b,q+.403,q+.52,31.857,h-.051,CLAY)
        if q==B[2]:
            cell(a,b,q+.444,9.652,31.751,h-.209,RED)
            cell(a+.013,b-.013,q+.41,9.657,h-.217,h-.183,LEAD)
        if u<b:cell(u,b,q+.429,9.392,10.297,31.794,RED)
    # Set back end stair, small machine room and main school block.
    cell(26.073,33.721,11.52,16.636,10.327,31.843,RED)
    cell(33.72,37.912,11.764,22.47,10.314,31.815,CLAY)
    cell(37.839,68.114,11.819,29.954,10.262,31.178,RED)
    cell(62.042,68.203,29.847,30.187,10.198,31.483,CLAY)
    cell(68.056,75.854,11.768,28.944,10.287,31.713,CLAY)
    cell(75.705,FACE-.581,9.313,Q,18.422,32.26,RED)
    cell(75.613,FACE-.292,9.273,Q,10.243,12.822,RED)
    cell(75.671,78.28,8.193,9.387,18.503,32.371,CLAY)
    cell(75.733,FACE-.31,9.32,Q,17.861,18.482,RED)
    # The last range steps twice towards the courtyard. At street level
    # leave a half landing between the shop and the projecting bay.
    cell(73.836,78.639,28.76,END,10.167,33.597,CLAY)
    cell(78.517,BACK-.561,Q+.058,END,18.463,33.721,RED)
    cell(78.491,BACK-.23,Q+.061,END,10.211,12.472,RED)
    cell(78.501,BACK-.31,Q+.041,END,17.899,18.469,CLAY)
    cell(78.282,BACK-.29,END-.292,END,11.217,18.787,RED)
    cell(75.531,78.729,Q-.239,Q+.21,10.391,18.791,RED)
    for l,r,h in [(28.82,36.15,30.644),(36.15,END,26.964)]:
        cell(68.602,74.206,l,r,10.463,h,RED)
        cell(68.121,74.04,l,r,h-.063,h+.057,FELT)
        cell(68.093,68.35,l,r,h,h+.367,CLAY)
        cell(68.048,68.379,l-.011,r+.02,h+.341,h+.446,LEAD)
        cell(68.114,74.1,r-.199,r,h-.36,h+.369,RED)
        cell(68.051,74.07,r-.212,r+.036,h+.361,h+.441,LEAD)
    for a,b,q,r,h in [(26.069,33.784,9.272,16.674,31.924),
            (33.668,37.96,9.619,22.47,31.889),(37.849,68.123,9.628,29.976,31.364),
            (68.069,79.419,9.329,28.877,32.341),(73.959,82.201,28.857,40.909,33.79)]:
        cell(a,b,q,r,h-.521,h,FELT)
    cell(38.763,68.239,8.75,14.441,31.316,31.93,ASH)
    cell(26.141,78.56,9.861,16.813,31.821,32.046,FELT)
    cell(37.839,68.166,14.397,26.452,31.279,32.038,FELT)
    cell(65.423,79.425,9.335,27.294,31.721,32.412,FELT)
    cell(74.048,79.384,24.338,29.093,32.224,32.512,DRIP)
    # Prevent sun from shining through the step against the corner.
    cell(77.617,78.213,8.028,9.374,31.57,32.561,FELT)
    cell(78.091,79.481,9.334,10.237,31.973,32.513,FELT)

def court_side():
    group('Red court  •  five tall classrooms and two-light upper sashes')
    a,b=37.812,62.207;w=b-a
    with frame(-30.458,-a,0,-pi/2):
        H=[]
        for i in range(5):
            x=3.715+i*4.48
            opening(H,x,18.909,24.023,2.93,3,971+i,high=True)
            opening(H,x,26.699,29.152,1.479,2,863+i,vented=False)
            # Deep, splayed jambs, a dark infill bay below the sill,
            # small airbricks and a pair of downpipes at each party pier.
            for j in [-1,1]:
                box(x+j*1.636,-.074,21.492,.255,.24,5.271,PALE)
                box(x+j*1.749,-.102,21.513,.064,.174,5.399,OLD)
                vent(x+j*.545,24.942,.331,1)
            box(x,-.071,20.026,3.193,.235,.139,PALE)
        for i in range(6):
            x=1.471+i*4.475
            block(x-.137,x+.137,-.131,.023,18.192,30.672,RED)
            box(x,-.163,30.488,.486,.394,.281,CLAY)
            drain(x,18.26,30.69,.269)
        wall(0,w,10.116,31.501,H,CLAY,0,.396)
        block(0,w,.428,.688,10.144,31.377,RED)
        block(0,w,-.095,.314,17.367,18.52,PLINTH)
        block(0,w,-.105,.311,18.502,18.68,WET)
        string(0,w,25.628,1)
        block(0,w,.177,.366,31.319,31.926,CLAY)
        block(0,w,-.013,.247,31.454,31.921,RED)
        block(-.034,w+.024,-.072,.395,31.91,32.022,LEAD)
    with frame(-30.921,-62.177,0,-pi/2):
        H=[]
        for i in range(2):
            for j in range(3):
                x=1.259+2.032*i
                opening(H,x,18.772+j*3.88,21.083+j*3.88,.827,1,618+j*2+i)
        wall(0,6.01,10.139,31.854,H,RED,0,.377)
        block(0,6.01,.399,.894,11.319,31.784,RED)
        block(-.011,6.024,-.062,.826,31.833,31.956,LEAD)
        for x in [.032,5.779]:drain(x,18.211,31.74)
    cell(62.161,62.558,29.874,30.874,11.841,31.835,RED)
    cell(67.8,68.171,29.93,30.821,11.416,31.819,RED)
    cell(37.815,38.091,29.717,30.447,11.231,31.787,CLAY)
    with frame(-30.782,-68.111,0,pi):
        H=[]
        for i in range(2):
            for j in range(3-i):
                opening(H,2.731+i*4.859,18.986+3.864*j,21.493+3.864*j,2.629,3,980+7*i+j)
        for a,b,h in [(0,5.368,30.639),(5.368,END-30.782,26.95)]:
            wall(a,b,10.166,h,[v for v in H if v[0]>a and v[1]<b],RED,0,.396)
            block(a,b,.437,.783,11.164,h-.013,RED)
            string(a,b,h-.316,1)
        for x in [1.074,5.095,9.869]:drain(x,18.334,30.644 if x<5.1 else 26.979)

def build():
    stock()
    court_side()
    # Retain the provisional massing of the recessed conversion separately.
    # The old full-depth contextual prisms went through the grocer's windows.
    group('Setback above retained front  •  provisional')
    for a,b,x,X,h in [(26.43,30.68,10.7,16.26,35.011),
               (30.51,38.32,10.617,16.592,38.215),
               (34.042,38.421,16.373,22.263,40.197),
               (38.092,64.972,10.638,15.19,38.102),
               (38.064,65.857,14.866,26.875,40.198),
               (64.547,78.72,10.49,23.341,38.286),
               (62.372,69.27,19.64,28.726,39.912),
               (69.135,79.03,25.78,28.726,39.871),
               (74.711,81.442,29.517,40.16,38.431)]:
        cell(a,b,x,X,31.12,h-.18,TINT if x<16 or x>22.32 else WASH)
        cell(a-.065,b+.073,x-.125,X+.086,h-.199,h,ALU)
