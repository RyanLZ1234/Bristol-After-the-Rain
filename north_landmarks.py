"""Identifying elevations, entrances and roof features of the university hill.
Use OSM-boundary-local coordinates or rotated BNG axes, not view-dependent cards.
"""
from north_fabric import *
def browns(w,z,g,e,c,r):
    # Wide Venetian Gothic loggia on a raised terrace.
    g=52.183
    n=7;pitch=w/n
    skin(0,w,z,g+.092,freestone)
    skin(0,w,g+.092,e,labs[1],.512)
    for j in range(n):
        x=(j+.5)*pitch;radius=pitch*.438
        for tier in [0,1]:
            low=g+.116 if not tier else g+6.934
            rise=3.996 if not tier else 3.23
            b=radius if not tier else radius*.781
            archH=b*(1.1 if not tier else 1.28)
            if tier or j not in (2,3,4):
                skin(x-b,x+b,low,low+rise,r.choice(pane),.062)
                upper_lights(x,.027,low,low+rise,2*b,3,iron,.072)
                for k in range(1,5):bar(x,-.007,low+rise*k/5,b*2,.065,.047,zincdark)
            else:
                skin(x-b,x+b,low,low+rise,void,.393)
                for k in (-1,1):bar(x+k*.238,.301,low+1.243,.105,.173,2.561,oak)
            y=.061 if tier or j not in (2,3,4) else .36
            arch_fill(x,y,low+rise,b,archH,r.choice(pane) if y<.1 else dark,18,pointed=.197)
            for k in range(3):mould(x,-.141+k*.039,low+rise,b+.103*k,archH+.104*k,.112,.456+k*.105, [lintel,new,coping][k],16,.197)
            for sign in [-1,1]:
                xx=x+sign*(b+.128)
                column(xx,-.111,low,rise+.039,.185 if tier else .23,new)
                if tier:bar(xx,.142,low+rise*.48,.324,.701,rise+.16,baths[0])
        if j==3:label('B R O W N S',x,-.24,g+3.468,.451,gold,0,pitch-.555,'Roman')
        for u in (-.833,.833):cyl0=x+u;box(cyl0,-.014,g+6.53,1.14,.207,.669,lintel)
    for h,ext,depth in [(6.058,.144,.44),(6.817,.134,.462),(12.42,.238,.601),(12.702,.112,.766)]:
        bar(.5*w,-.114,g+h,w+.187,depth,ext,stain if h<6.1 else new)
    dentils(w,-.153,g+12.283,lintel,.324,.277,.199)
    # Stone balusters and gate posts. Deck and stairs follow actual street side.
    box(w*.5,-1.337,g-1.772,w,2.74,3.517,rubble[3])
    box(w*.5,-1.337,g-.103,w+.086,2.87,.213,tread)
    box(w*.5,-1.337,g-.347,w+.061,2.817,.129,coping)
    for j in range(13):box(w*(j+.5)/13,-2.723,g-1.571,.308,.14,2.321,pennant)
    # Follow the sloping Queen's Road pavement. Last riser dives into the street.
    for j in range(13):
        yy=-2.691-(j+.5)*.293
        zz=g+.017-j*.178
        box(w*.5,yy,zz-1.441,6.221,.303,2.882,tread)
        box(w*.5,yy-.142,zz-.022,6.246,.056,.051,coping)
    for s in (-1,1):
        xx=w*.5+s*3.028
        for k in (0,4,8,12):
            x=xx
            cyl(x,-2.734-k*.293,g+.47-k*.178,.034,1.12,iron,8)
        beam((xx,-2.659,g+.981),(xx,-6.301,g-1.215),.046,iron)
        a=w/2+3.291 if s==1 else .11;b=w-.11 if s==1 else w/2-3.291
        for u in np.linspace(a,b,4):pier(u,-2.651,g-.226,1.287,.428,freestone,coping)
        for u in np.linspace(a+.185,b-.185,24):
            cyl(u,-2.6,g+.338,.068,.444,lintel,8,.122)
            cyl(u,-2.6,g+.709,.122,.301,lintel,8,.075)
        for k in (.122,.899):box((a+b)/2,-2.621,g+k,b-a,.287,.163,coping)
        for xx in ((a+b)*.5-1.48,(a+b)*.5+1.48):
            cyl(xx,-1.384,g+1.324,.028,2.64,iron,8)
            cyl(xx,-1.384,g+2.558,1.403,.386,iron,8,.082)
            cyl(xx,-1.384,g+2.315,1.401,.109,iron,8)
            label('BROWNS',xx,-2.701,g+2.32,.138,gold,0,.963,'Roman')
def facade(p,q,j,k,w,z,g,c,r,wall):
    if p['i']==175421900:
        import north_cap
        north_cap.chemistry(k,w,z,q['profile'][1],r)
        return True
    if p['i']==36991063 and j in (0,1,8):
        import north_physics as hp
        if j==0:hp.tower(k,w,z,q['profile'][1],r)
        else:hp.historic_wing(w,z,q['profile'][1],r,j,k)
        return True
    if p['i']==36990934 and c.typ=='fort':
        import north_royal
        north_royal.villa(k,w,z,q['profile'][1],r);return True
    if p['i'] in (792991348,414723534,784449668):
        import north_gothic
        if north_gothic.facade(p['i'],j,k,w,z,q['profile'][1],r):return True
    if c.typ=='browns' and 24<w<27 and j==0:
        browns(w,z,g,q['profile'][1],c,r);return True
    return False

def ornaments(p):
    if p['i']==36991063:
        import north_physics
        north_physics.ornaments()
    if p['i']==36990934:
        import north_royal
        north_royal.ornaments()
    if p['i'] in (792991348,414723534,784449668):
        import north_gothic
        north_gothic.ornaments(p)
