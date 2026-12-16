"""Triangle West U3, Berkeley Place fork and Queen's Road.
No external geometry, textures or transit data used at runtime.
"""
from north_fabric import *
from north_street import floor_z,road
from north_course import route
import streetlife,kit
navy=m('Shelter / vitreous blue','1C3650','paint')
gab=m('Shelter / rail','777676','metal')
reflect=m('Island / yellow reflector','E2B02C','paint')
poly=m('Island / cast resin','B8AB8B','render')
arrow=m('Island / DfT green','235C44','paint')

def z(x,y):
    A,B,Z=kit._stack[-1]@Vector((x,y,0.))
    return floor_z(A,B)-Z

def u3():
    # The route maps are offset rather than centred on the glazing.
    # Seat rails are parallel to the footway, but each leg has its own foot.
    span=6.516
    xx=np.linspace(-span/2,span/2,6)
    for x in xx:
        b=z(x,.581)
        box(x,.581,(b+2.317)*.5,.061,.087,2.427-b,gab)
        box(x,.581,b+.052,.139,.152,.127,iron)
        box(x,.581,b+.216,.119,.144,.291,navy)
        bar(x,-.041,2.294,.072,1.619,.103,gab)
        beam((x,.566,1.989),(x,-.616,2.298),.031,gab,8)
    for a,b in zip(xx,xx[1:]):
        x=(a+b)*.5;w=b-a
        bot=max(z(a,.583),z(b,.583))+.208
        box(x,.581,(bot+2.272)*.5,w-.063,.024,2.272-bot,clear)
        for zz in [bot,2.24]:box(x,.583,zz,w,.066,.042,gab)
        for s in (1.128,1.548):
            for u in np.linspace(-.549,.549,13):
                bar(x+u,.554,s,.03,.012,.028,white)
        if abs(x)<.2:
            for t in (-.343,.343):
                with frame(x+t,.521,1.512):streetlife._timetable(.631,1.012)
    box(0,-.052,2.371,span+.275,1.711,.088,iron)
    for y in (-.871,.751):
        box(0,y,2.402,span+.371,.169,.179,navy)
        box(0,y,2.466,span+.381,.178,.023,gab)
        box(0,y,2.298,span+.344,.156,.046,iron)
    for x in (-3.35,3.35):box(x,-.052,2.388,.13,1.762,.176,navy)
    bar(-1.143,-.938,2.389,1.616,.048,.175,navy)
    label('Triangle West    U3',-1.143,-.966,2.385,.125,white,max_width=1.463,font='Sans')
    for x in (-1.543,1.543):
        h=z(x,.038)+.498
        for s in [-1.212,0.,1.212]:
            g=z(x+s,.114)
            box(x+s,.114,(g+h)/2,.061,.081,h-g+.072,iron)
            box(x+s,.114,g+.021,.177,.163,.058,iron)
            box(x+s,.109,h-.048,.044,.465,.041,gab)
            beam((x+s,.259,h-.089),(x+s,.419,h+.418),.022,iron,6)
        for y in (-.141,-.041,.059,.159,.259):
            with frame(x,y,h+y*.112,roll=.127):
                box(0,0,0,3.035,.089,.052,navy)
        for zz in (.23,.34,.452):
            box(x,.297+zz*.234,h+zz,3.036,.063,.096,navy)
    # Litter bin behind the end post, deliberately short of the through path.
    with frame(-3.847,.469,z(-3.847,.469)):
        box(0,0,.362,.424,.404,.769,navy)
        for s in (-1,1):box(.173*s,0,.793,.057,.357,.241,navy)
        box(0,0,.894,.481,.468,.101,navy)
        bar(0,-.207,.627,.237,.018,.037,brass)
        label('LITTER',0,-.222,.541,.056,white,font='Sans')

def island():
    from north_mark import signal
    # The footway is the clipped paving polygon, not a second pad laid
    # above it. Align fittings to the red coursing and keep ramps free.
    for x,y in [(-643.411,181.884),(-644.42,181.548),(-648.201,182.634)]:
        assert not road(x,y)
    with frame(-643.411,181.884,floor_z(-643.411,181.884),1.385):
        box(0,0,.018,.431,.451,.078,iron)
        box(0,0,.492,.328,.327,.904,poly)
        beam((-.001,-.164,.942),(0,.164,.942),.164,poly,14)
        for a in (0,pi/2,-pi/2):
            with frame(0,0,0,a):
                bar(0,-.166,.441,.279,.02,.488,reflect)
                bar(0,-.176,.748,.227,.017,.049,paper)
                bar(0,-.187,.749,.061,.015,.022,iron)
                for t in (-1,1):
                    bar(t*.117,-.18,.439,.017,.016,.448,gold)
        for i in (-1,1):box(i*.159,0,.114,.018,.269,.114,basecourse)
    x,y=-644.42,181.548
    with frame(x,y,floor_z(x,y),1.281):
        signal(-1)
    x,y=-648.201,182.634
    with frame(x,y,floor_z(x,y),1.343):
        for dx in (-.64,.64):
            h=z(dx,0.)
            cyl(dx,0,(3.257+h)/2,.039,3.383-h,iron,9)
        box(0,.006,2.678,1.573,.092,1.168,chrome)
        bar(0,-.044,2.678,1.526,.026,1.132,paper)
        for zz in (2.396,2.947):box(0,.085,zz,1.497,.034,.057,lead)
        for x0,y0,X,Y in [(-.62,2.684,.62,2.684),(.318,2.246,.595,2.518),(.595,2.518,.591,2.39),(.595,2.518,.464,2.518)]:
            beam((x0,-.075,y0),(X,-.075,Y),.023,iron,6)
        bar(.312,-.086,3.06,.463,.041,.179,blue)
        label('M5 N',.312,-.114,3.056,.126,white,max_width=.432,font='Sans')
        label('A38',-.237,-.091,3.058,.148,arrow,font='Sans')
        label('300 yds   A4044',-.047,-.091,2.826,.119,iron,font='Sans')
        label('Brunel’s Three',-.145,-.091,2.524,.121,iron,max_width=.868,font='Sans')
        label('in One',-.319,-.091,2.386,.118,iron,font='Sans')
    for key,x,y,yaw in [('fork',-645.935,180.394,1.18),('takeaway',-539.58,176.016,-3.232)]:
        if not road(x,y):streetlife.prop(x,y,floor_z(x,y),yaw,'lamp',9306)
