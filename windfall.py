"""Windfall close to the drainage channel. Dimensions in metres.
A warped leaf lamina is supported on its edge, with a raised main rib,
irregular secondary veins and missing portions of its serrated margin.
"""
from math import pi,atan2,sin,cos,hypot,dist
from kit import mat,mesh,beam,frame
from functools import lru_cache

@lru_cache(None)
def shades():
    return ([mat('Plane leaf • '+h,h,'windfall') for h in
            ('876530','7E5724','74552D','AA702D','6A4A20','795231','7D6E36','947735','83501E','7D482B','865B28','93612D')],
            [mat('Plane leaf • '+h,h,'windfall') for h in
            ('935E30','977245','8E7140','AA7842','86653C')],
            [mat('Decayed margin • '+h,h,'windfall') for h in ('55351F','523919','634621','73422A','5B4628')])

def material(s,k):
    chlorosis=s.noise(51,3,.688,label='Patches of yellowing')
    starch=s.noise(183,3,.592,label='Loss of pigment')
    iron=s.mask(s.add(s.mul(chlorosis,.53),s.mul(starch,.47)),.565,.674)
    live=s.gain(s.island,0,1,.813,1.17)
    col=s.tone(s.tint,live,s.gain(chlorosis,.281,.726,.564,1.374),
               s.gain(starch,.316,.663,.734,1.14))
    col=s.mix(iron,col,s.tone('412C19',s.gain(starch,.278,.736,.412,1.219)),'Decay')
    n=s.relief(starch,.364,.0013)
    s.base(col,s.gain(chlorosis,.243,.731,.371,.613),normal=n)
    s.set('Specular IOR Level',.317)
    s.coat(.184,.293,normal=n)
    tr=s.call(s.node('BsdfTranslucent','Thin leaf'),s.tone(col,(1.34,1.217,.891)))
    s.final=s.call(s.node('MixShader','Wet lamina',True),.135,s.final,tr)

def plane(r,size,shred=False,support=None):
    body,veins,dead=shades()
    paint=r.choice(body)
    mid=r.choice(veins)
    rim=r.choice(dead)
    # Contour goes anticlockwise from the lower leaf sinus.
    knots=[(-.314,0.),(-.403,-.134),(-.388,-.263),(-.414,-.502),
           (-.372,-.468),(-.349,-.677),(-.175,-.439),(-.103,-.454),
           (-.139,-.737),(-.04,-.659),(.067,-.859),(.169,-.798),
           (.422,-.992),(.375,-.719),(.51,-.715),(.385,-.574),
           (.533,-.53),(.303,-.361),(.414,-.268),(.538,-.303),
           (.499,-.216),(.806,-.277),(.756,-.162),(1.061,.0)]
    knots+=[(x,-y) for x,y in reversed(knots[1:-1])]
    # Curling brown plane leaves, detached lobes, fragments of narrow
    # hornbeam leaves. Use one continuous contour even at the torn tip.
    narrow=r.random()<.336
    if narrow:
        knots=[]
        for j in range(36):
            t=pi+j*pi/18.
            w=(.343 if shred else .461)*(1. if j%2 else .857)
            knots.append((.261+.797*cos(t),w*sin(t)*(1.01-.418*cos(t))))
    # Unequal lobes. Fold the petiole down until it meets the road film.
    anchor=(-.127,.0)
    rot=r.uniform(-.56,.559)
    length=size*r.uniform(.807,1.327);width=size*r.uniform(.531,1.067)
    d=r.randrange(len(knots))
    edges=[]
    for j,(x,y) in enumerate(knots):
        broken=shred and min(abs(d-j),len(knots)-abs(d-j))<r.randrange(2,6)
        f=r.uniform(.412,.724) if broken else r.uniform(.926,1.047)
        edges.append((anchor[0]+(x-anchor[0])*f,y*f))
    # Star-shaped sectors prevent an overlapping fan at a deep notch.
    edges.sort(key=lambda p:atan2(p[1],p[0]-anchor[0]))
    tips={max(range(len(edges)),key=lambda k:edges[k][0])}
    for j in (-1,1):
        for a,b in ((-.56,-.143),(-.083,.69)):
            tips.add(max((i for i,(x,y) in enumerate(edges) if a<x<b),
                         key=lambda k:j*edges[k][1],default=0))
    twist=r.uniform(-.126,.109)
    curl=r.uniform(.043,.211) if r.random()<.417 else r.uniform(.016,.049)
    quirk=r.uniform(-.083,.103)
    crink=r.uniform(.019,.041)
    # The radial ridges are in the mesh. Even on the underside the leaf
    # casts a shadow on the pavement, not a flat alpha-card silhouette.
    def shape(x,y,f,rim=0.,vein=False):
        u=x*cos(rot)+y*sin(rot)
        w=.011+curl*u*u+twist*x*y+quirk*y*y*.426
        w+=crink*(.5+.5*sin(9.318*y+3.*x))*f
        w+=.056*(1.-f)+(.029 if vein else .0)*sin(f*2.721)
        w+=rim*r.uniform(-.023,.037)
        return (x*length,y*width,max(-.00061,w*size-.00184))
    n=len(edges)
    vs=[shape(*anchor,0)];F=[];M=[]
    rings=(.244,.458,.72,.907,1.)
    for j,f in enumerate(rings):
        for i,(x,y) in enumerate(edges):
            xx=anchor[0]+f*(x-anchor[0]);yy=f*y
            vs.append(shape(xx,yy,f,j==len(rings)-1,i in tips))
            a=1+n*j+i;b=1+n*j+(i+1)%n
            if not j:F.append((0,a,b))
            else:F.append((a-n,a,b,b-n))
            M.append(rim if j==len(rings)-1 and r.random()<.176 else paint)
    bottom=min(z for x,y,z in vs)
    # A soaked leaf moulds itself to the wearing face. Keep the middle
    # in contact even on a pitched slab. Limit sag across an open joint.
    if support:
        pressed=r.uniform(.091,.469) if r.random()<.74 else r.uniform(.621,1.186)
        vs=[(x,y,support(x,y)+.00021+max(0.,(z-bottom)*pressed-.00072)) for x,y,z in vs]
    else:vs=[(x,y,z-bottom-.00053) for x,y,z in vs]
    mesh(vs,F,M)
    tip=vs[0]
    stem=(-length*r.uniform(.591,1.127),width*r.uniform(-.259,.223),size*r.uniform(.014,.097))
    if support:stem=(stem[0],stem[1],support(*stem[:2])+stem[2]*.487+.00043)
    elbow=(.5*(tip[0]+stem[0]),stem[1]*.253,.5*(stem[2]+tip[2])+.00093)
    beam(stem,elbow,.000733,rim,5,.00066)
    beam(elbow,tip,.000676,mid,5,.000543)
    for i in tips:
        prev=tip
        for j in range(4):
            q=vs[1+n*j+i]
            radius=(.00036 if i!=min(tips) else .00028)*(1.-j*.197)
            beam(prev,q,radius,mid,4,radius*.789)
            prev=q
