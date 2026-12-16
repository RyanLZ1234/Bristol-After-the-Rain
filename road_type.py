"""Hand drawn outlines for Bristol road stencils. Local x goes right, y up.
The ordinary kerbside legends and the stretched driver-facing legends share
the main skeleton. Letters are deliberately separate to allow repainting.
No font installation, triangulation module or raster decal necessary.
"""
from functools import lru_cache
from math import cos,sin,tau
from road_skin import sd,smooth,scale,FILM

def oval(x,y,r,s):
    return [(x+r*cos(k*tau/24),y+s*sin(k*tau/24)) for k in range(24)]
# Coordinates in a unit cap box with the bottom left at (0,0).
glyphs={
 'A':[[(0,0),(.37,1),(.63,1),(1,0),(.795,0),(.7,.275),(.30,.275),(.207,0)],
      [(.353,.431),(.5,.843),(.647,.431)]],
 'B':[[(0,0),(0,1),(.578,1),(.74,.989),(.842,.96),(.922,.904),(.966,.821),
       (.972,.709),(.951,.652),(.915,.6),(.857,.56),(.777,.53),(.887,.496),
       (.948,.442),(.985,.386),(1,.324),(1,.244),(.975,.16),(.904,.081),(.803,.029),(.635,0)],
      [(.211,.607),(.56,.607),(.666,.619),(.727,.646),(.757,.701),
       (.757,.756),(.738,.80),(.678,.837),(.587,.85),(.211,.85)],
      [(.211,.155),(.59,.155),(.699,.167),(.762,.211),(.785,.261),
       (.782,.338),(.748,.397),(.692,.431),(.591,.452),(.211,.452)]],
 'D':[[(0,0),(0,1),(.464,1),(.679,.971),(.819,.902),(.926,.793),(.98,.654),
       (1,.51),(.986,.352),(.926,.218),(.856,.129),(.743,.053),(.605,.011),(.485,0)],
      [(.20,.161),(.462,.161),(.618,.186),(.717,.256),(.77,.331),(.8,.5),
       (.77,.663),(.704,.765),(.599,.82),(.434,.842),(.2,.842)]],
 'E':[[(0,0),(0,1),(1,1),(1,.84),(.214,.84),(.214,.599),(.894,.599),(.894,.443),
       (.214,.443),(.214,.157),(1,.157),(1,0)]],
 'F':[[(0,0),(0,1),(1,1),(1,.84),(.221,.84),(.221,.573),(.888,.573),(.888,.415),(.221,.415),(.221,0)]],
 'H':[[(0,0),(0,1),(.2,1),(.2,.595),(.8,.595),(.8,1),(1,1),(1,0),(.8,0),(.8,.444),(.2,.444),(.2,0)]],
 'I':[[(0,0),(1,0),(1,1),(0,1)]],
 'K':[[(0,0),(0,1),(.195,1),(.195,.548),(.743,1),(.997,1),(.509,.593),(1,0),(.759,0),(.367,.46),(.195,.313),(.195,0)]],
 'L':[[(0,0),(0,1),(.228,1),(.228,.164),(1,.164),(1,0)]],
 'N':[[(0,0),(0,1),(.219,1),(.808,.304),(.808,1),(1,1),(1,0),(.786,0),(.193,.707),(.193,0)]],
 'O':[oval(.5,.5,.5,.508),oval(.5,.5,.297,.348)],
 'P':[[(0,0),(0,1),(.557,1),(.707,.988),(.843,.945),(.938,.87),(.989,.775),
       (1,.69),(.988,.603),(.958,.548),(.911,.493),(.861,.453),(.751,.41),(.612,.395),(.22,.395),(.22,0)],
      [(.22,.546),(.523,.546),(.645,.554),(.727,.587),(.769,.635),(.778,.7),(.764,.764),
       (.712,.813),(.64,.837),(.516,.845),(.22,.845)]],
 'S':[[(.942,.821),(.879,.896),(.774,.958),(.649,.994),(.48,1.006),(.323,.995),
       (.194,.96),(.087,.892),(.035,.812),(.022,.71),(.056,.626),(.114,.563),(.213,.515),
       (.382,.47),(.627,.426),(.732,.388),(.774,.342),(.78,.284),(.758,.232),(.692,.188),
       (.584,.16),(.455,.156),(.335,.173),(.233,.211),(.165,.278),(0,.193),
       (.073,.115),(.186,.046),(.32,.008),(.51,-.005),(.658,.004),(.796,.042),
       (.905,.1),(.973,.181),(1,.27),(.996,.344),(.966,.417),(.906,.48),
       (.793,.54),(.655,.58),(.407,.625),(.306,.656),(.257,.691),(.244,.744),
       (.262,.786),(.321,.827),(.426,.851),(.543,.853),(.646,.835),(.723,.796),(.774,.752)]],
 'T':[[(0,1),(1,1),(1,.836),(.609,.836),(.609,0),(.391,0),(.391,.836),(0,.836)]],
 'U':[[(0,1),(0,.35),(.016,.238),(.066,.143),(.15,.073),(.25,.028),(.376,0),(.5,-.005),
       (.624,0),(.75,.028),(.85,.073),(.934,.143),(.984,.238),(1,.35),(1,1),
       (.795,1),(.795,.399),(.782,.306),(.751,.246),(.695,.198),(.615,.167),
       (.5,.154),(.385,.167),(.305,.198),(.249,.246),(.218,.306),(.205,.399),(.205,1)]],
 'X':[[(0,0),(.381,.52),(.028,1),(.278,1),(.505,.68),(.735,1),(.983,1),(.624,.52),
       (1,0),(.751,0),(.5,.355),(.248,0)]],
 'Y':[[(.392,0),(.392,.398),(0,1),(.233,1),(.5,.576),(.766,1),(1,1),(.605,.398),(.605,0)]],
 '1':[[(0,.717),(0,.881),(.51,1),(1,1),(1,0),(.493,0),(.493,.823)]],
 '0':[oval(.5,.5,.5,.505),oval(.5,.5,.275,.349)],
}
# Curved G, R, W and 2 are needed in side street loading bays and speed rounds.
glyphs['R']=[glyphs['P'][0][:-2]+[(.72,.40),(1,0),(.75,0),(.46,.395),(.22,.395),(.22,0)],glyphs['P'][1]]
glyphs['G']=[[(.968,.804),(.825,.927),(.675,.987),(.499,1.008),(.301,.98),(.148,.893),(.052,.756),
              (0,.584),(0,.43),(.05,.247),(.139,.119),(.28,.025),(.476,-.006),(.681,.014),
              (.825,.076),(1,.189),(1,.539),(.545,.539),(.545,.388),(.801,.388),(.801,.26),
              (.713,.194),(.576,.152),(.438,.15),(.328,.186),(.252,.258),(.207,.362),(.196,.487),(.208,.637),
              (.254,.732),(.329,.804),(.47,.844),(.589,.838),(.717,.795),(.811,.717)]]
glyphs['W']=[[(0,1),(.159,1),(.313,.277),(.434,1),(.566,1),(.697,.277),(.844,1),(1,1),
              (.782,0),(.607,0),(.499,.662),(.384,0),(.211,0)]]
glyphs['2']=[[(0,0),(0,.178),(.619,.546),(.713,.612),(.767,.689),(.775,.754),(.734,.81),(.651,.847),
              (.519,.856),(.405,.844),(.283,.788),(.202,.689),(0,.747),(.067,.856),(.145,.922),
              (.26,.976),(.436,1.008),(.615,1),(.739,.982),(.856,.939),(.941,.878),(.989,.796),
              (1,.716),(.986,.646),(.951,.569),(.859,.487),(.739,.417),(.28,.156),(1,.156),(1,0)]]
widths=dict(A=.724,B=.628,D=.655,E=.59,F=.58,G=.704,H=.665,I=.151,K=.68,L=.549,
            N=.676,O=.719,P=.605,R=.64,S=.626,T=.623,U=.665,W=.919,X=.702,Y=.683)
# Narrow kerbside lettering, including the solo motorcycle spaces.
glyphs['M']=[[(0,0),(0,1),(.264,1),(.501,.353),(.736,1),(1,1),(1,0),(.832,0),
              (.832,.75),(.59,.105),(.41,.105),(.168,.75),(.168,0)]]
glyphs['C']=[[(.988,.769),(.905,.903),(.776,.975),(.612,1.004),(.437,1.002),
              (.261,.952),(.124,.848),(.036,.698),(0,.506),(.034,.307),(.123,.153),
              (.262,.047),(.434,.002),(.629,-.002),(.777,.028),(.91,.104),(1,.247),
              (.81,.309),(.744,.221),(.652,.172),(.523,.153),(.403,.175),(.306,.233),
              (.239,.348),(.211,.501),(.239,.652),(.302,.762),(.392,.821),(.495,.846),
              (.62,.837),(.706,.808),(.767,.752),(.811,.694)]]
widths.update(M=.801,C=.68)
widths.update({'1':.32,'0':.59,'2':.595})

@lru_cache(None)
def traps(ch):
    """Even-odd fill of bowls and counters. No strokes crossing themselves."""
    rings=glyphs[ch]
    edges=[(a,b) for r in rings for a,b in zip(r,r[1:]+r[:1]) if abs(a[1]-b[1])>1e-8]
    def xat(e,y):
        (x,a),(u,b)=e
        return x+(y-a)*(u-x)/(b-a)
    ys=sorted({round(y,7) for r in rings for x,y in r})
    parts=[]
    for a,b in zip(ys,ys[1:]):
        h=(a+b)*.5
        hits=sorted([e for e in edges if (e[0][1]<h)!=(e[1][1]<h)],key=lambda e:xat(e,h))
        assert len(hits)%2==0,ch
        for lo,hi in zip(hits[::2],hits[1::2]):
            # Tessellate long vertical stems at the same levels as their
            # neighbours. Bent baselines then leave no chords at a shoulder.
            steps=max(1,int((b-a)/.08+.9999))
            for j in range(steps):
                h0=a+(b-a)*j/steps;h1=a+(b-a)*(j+1)/steps
                parts.append(((xat(lo,h0),h0),(xat(hi,h0),h0),(xat(hi,h1),h1),(xat(lo,h1),h1)))
    return tuple(parts)
def stencil(layer,text,xy,width,height,material,spacing=.152,transform=smooth,lift=FILM):
    # xy(horiz, vertical) maps from the panel centre into (station,offset).
    w=width/(sum(widths[ch] for ch in text)+(len(text)-1)*spacing)
    start=-width*.5
    for ch in text:
        a=widths[ch]*w
        # One tangent per character. Complex counters cannot share a curved
        # baseline exactly if their horizontal seams have different knots.
        # Use identical affine coordinates in every trapezoid of that tile.
        c=transform(xy(start,0.))
        d=transform(xy(start+a,0.))
        top=transform(xy(start+a*.5,height*.5))
        bottom=transform(xy(start+a*.5,-height*.5))
        A=[(i,j-i,k-l) for i,j,k,l in zip(c,d,top,bottom)]
        def locate(x,y):return tuple(i+x*j+(y-.5)*k for i,j,k in A)
        for p in traps(ch):
            layer.patch([locate(x,y) for x,y in p],material,lift,lambda v:v)
        start+=a+w*spacing

def towards(layer,text,s,d,direction,width,height,material,spacing=.16,transform=smooth):
    def xy(x,y):
        a=s+direction*y
        return (a,scale(d,a)+direction*x)
    stencil(layer,text,xy,width,height,material,spacing,transform)
def along(layer,text,s,d,side,width,height,material,spacing=.147,transform=smooth):
    # On the left kerb, "T" comes first, top of the letter towards the kerb.
    def xy(x,y):
        a=s-side*x
        return a,scale(d,a)+side*y
    stencil(layer,text,xy,width,height,material,spacing,transform)

def across(layer,text,s,d,direction,width,height,material,spacing=.16):
    """Words on a side road running across the route. +1 travels to the right."""
    def xy(x,y):
        t=d+direction*y
        return scale(s,t)-direction*x,t
    stencil(layer,text,xy,width,height,material,spacing,sd)
