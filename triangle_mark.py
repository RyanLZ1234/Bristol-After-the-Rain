"""One-way Clifton Triangle. Details approximated from Sept/July 2025.
Preserve the already-painted east mouth. Positions are section metres.
"""
from north_mark import *
from north_kerbs import survey
from park_repairs import zig
from road_skin import profile

seal=mat('Clifton / trench seal','363436','road.seal')
chase=mat('Clifton / binder joint','433F39','road.seal')
faded=m('Fretted ochre','C9AA68','marking.faded')
chalk=m('Old hot-applied white','C7C2B7','marking.chalk')
dressed=m('Patch in buff high friction surface','AA987E','asphalt.buff')

def crossing(p,s,wide=3.69,zigzags=0,asl=False):
    """Project both edges of a signal crossing from the dropped kerbs.
    Keep the signal poles on the wings and outside the tactile approach.
    """
    x,y,z,u,v,w=p.chain.at(s)
    pair=sorted(survey(street()['ramps']),key=lambda r:hypot(r[0]-x,r[1]-y))[:2]
    a,b=sorted([((a-x)*u+(b-y)*v+s,(a-x)*v-(b-y)*u) for a,b,*_ in pair],key=lambda p:p[1])
    assert -7<a[1]<-3 and 3<b[1]<7 and max(abs(t[0]-s) for t in (a,b))<.77,(s,a,b)
    # Two rows of inset studs follow the skew on Queen's Road.
    def cut(d):return a[0]+(b[0]-a[0])*(d-a[1])/(b[1]-a[1])
    l=a[1]+.242;r=b[1]-.242
    n=round((r-l)/.716)
    for direction in (-1,1):
        for d in np.linspace(l,r,n+1):
            p.dot(cut(d)+wide*.5*direction,d,.145,.102,p.c.pale)
    stop=(a[0]+b[0])*.5-wide*.5-1.495
    p.draw([(stop,l),(stop,r)],.213,p.c.renewed)
    if asl:
        p.draw([(stop-4.09,l+1.38),(stop-4.09,r)],.21,p.c.white)
        p.bike(stop-1.997,-.049)
        p.line(stop-4.09,stop,l+1.38,.124)
    if zigzags:
        for direction in (-1,1):
            for d in (l+.174,(l+r)*.5,r-.194):
                edge=s+direction*(wide*.5+1.891)
                pts=[(edge+direction*j*1.841,d+(-.183 if j%2 else .183))
                     for j in range(zigzags+1)]
                p.draw(pts,.094)
    for xx,yy,U,V,side,_ in pair:
        # Both pairs face incoming one-way traffic. Set them just to the
        # side of the walking axis, including at the narrow splitter.
        for k in (-1.592,1.592,-1.443,1.443):
            dx=xx+k*U-.489*V*side;dy=yy+k*V+.489*U*side
            if road(dx,dy):continue
            p.signal_bases.append((dx,dy,p.chain.yaw(s)-pi*.5,side))
            break
        else:raise ValueError(('signal has no seat',s,xx,yy))

def edge(p,x0,x1,d,shade,w=.068,dual=True):
    for t in ((0.,.145) if dual else (0.,)):
        p.line(x0,x1,lambda s:d(s)+t*(1 if d(s)<0 else -1),w,shade)
    for s in (x0,x1):
        sign=copysign(1,d(s))
        p.draw([(s,d(s)+.04*sign),(s,d(s)-.212*sign)],w,shade)

def finish(p):
    if len(p.signal_bases)!=len([r for r in p.signal_bases if not road(r[0],r[1])]):
        raise ValueError('A signal base projects into a carriageway')
    print('Triangle signals',p.name,len(p.signal_bases),[(round(x,2),round(y,2))for x,y,*_ in p.signal_bases])
    p.apply()

def queens(c,joins):
    p=Plan('Queens',c,joins)
    crossing(p,72.62,3.911,6)
    crossing(p,230.033,3.834,5)
    p.stop(143.86,183.19,-1,[155.54,173.48],True)
    for u,v in ((13,57),(99,142),(183,206),(245,312)):
        p.line(u,v,-.29,.096,c.white,2.204,4.765)
    p.line(145,182,.16,.099,c.white,2.14,4.72)
    p.yellow(12,303,-1,[(58,87),(143.86,183.19),(216,246)])
    p.yellow(21,303,1,[(58,87),(103,136),(145,190),(216,246)])
    p.bay(103,136,1,2.063)
    p.bay(145,190,1,2.04)
    for s in (39,106,187.68,251):p.bike(s,-4.244 if s<207 else -3.192)
    p.speed(120.29,-2.359,1)
    for u in (193.21,272.82,298.61):
        p.arrow(u,-1.884)
        p.arrow(u,1.341 if u<209 else 1.947,1,1 if u>270 else 0)
    finish(p)

def south(c,joins):
    p=Plan('Triangle S',c,joins)
    # Bus cage closes before the cycle lane opens. This is the upstream
    # part inside the north overlay, not the earlier Berkeley approach.
    p.stop(45.97,66.53,-1,[52.13,62.89])
    p.line(66.58,89.19,-2.71,.113,c.white,1.12,1.191)
    p.bike(75.871,-3.395)
    p.line(62.287,88.51,.961,.092,c.white,2.18,4.244)
    p.yellow(66.79,89.03,-1)
    p.yellow(66.79,89.03,1)
    crossing(p,96.763,3.915,0,True)
    p.line(101.16,114.176,.85,.098,c.white,1.776,3.679)
    # Kerbside loading is confined to the northern side. The southern
    # channel courses have to fit between the granite and the yellow.
    p.bay(118.809,156.478,1,2.181)
    p.bay(171.131,186.17,1,2.177)
    p.yellow(115.64,221.66,1,[(118.779,156.501),(171.117,186.183)])
    edge(p,116.154,158.311,lambda s:-4.209,c.ochre)
    edge(p,172.318,210.852,profile((172.31,-4.212),(199.1,-4.198),(204.84,-4.046),(210.853,-4.001)),c.straw)
    # Two scarcely perceptible cold joints and the meandering trench edge
    # are broken deliberately before the turn lane; no through centre line.
    seqs=[
      ((114.341,.213),(123.411,.277),(131.427,.031),(144.116,.135),(152.771,.109),(156.074,-.126)),
      ((158.144,-.086),(162.31,-.262),(168.7,-.169),(177.13,-.226),(183.664,.122)),
      ((127.377,-3.203),(135.004,-3.222),(139.848,-3.044),(140.449,-.512)),
      ((168.271,1.821),(177.642,1.943),(179.124,1.566),(180.725,1.442)),
      ((195.182,-2.131),(203.772,-2.475),(204.124,-2.332),(208.316,-2.665))]
    for j,seq in enumerate(seqs):
        p.draw(list(zig(seq,p.r,.446 if j<2 else .673,.138)),.026 if j<2 else .016,seal if j%2 else chase)
    p.line(187.46,215.114,.119,.11,c.white,1.922,3.514)
    p.words('TURN',194.181,2.31,1,1.986,1.688)
    p.words('RIGHT',197.758,2.313,1,2.388,1.66)
    p.arrow(203.514,2.31,1,1)
    p.arrow(207.411,-2.158)
    p.arrow(215.131,2.322,1,1)
    # Southern fork into Berkeley Place. Diverging leads into the narrow island.
    p.draw([(213.28,-1.864),(218.471,-2.514),(222.237,-3.128),(225.86,-3.826),(229.33,-4.269)],.144)
    p.draw([(218.471,-2.514),(222.292,-3.742),(226.28,-5.479),(229.302,-7.068)],.144)
    for a,y,width in ((223.641,-3.859,.456),(225.584,-4.538,1.03),(227.618,-5.076,1.636)):
        p.draw([(a-.419,y+.415*width),(a+.524,y-.433*width)],.143,chalk)
    crossing(p,233.996,3.32)
    finish(p)

def west(c,joins):
    p=Plan('Triangle W',c,joins)
    # Observed grey stop and worn yellow, not a red lane like Queen's Road.
    busbox(p.mark,c,15.871,42.519,-1,-2.593,[30.094],-5.083,transform=p.map)
    p.bay(6.091,35.863,1,2.219)
    paint_along(p.mark,'LOADING',24.193,2.742,1,2.91,.426,chalk,.147,p.map)
    paint_along(p.mark,'ONLY',21.584,2.742,1,1.731,.426,chalk,.147,p.map)
    p.line(3.54,58.61,-1.777,.107,c.white,1.89,3.82)
    p.line(4,63.318,1.79,.108,c.white,2.096,3.91)
    p.mark.course(49.09,70.678,-3.724,3.724,c.biscuit,transform=p.map)
    p.mark.course(70.681,79.643,-3.729,3.731,dressed,transform=p.map)
    for d in (-3.569,0,3.579):p.arrow(50.388,d,1,1 if d>0 else 0)
    for side in (-1,1):p.yellow(3,108,side,[(15,43)]*(side==-1)+[(6,36)]*(side==1)+[(66,98)])
    p.line(99.5,177.69,0,.097,c.white,2.113,4.72)
    crossing(p,83.212,3.643,6)
    finish(p)

def draw(c,joins):
    queens(c,joins)
    south(c,joins)
    west(c,joins)
