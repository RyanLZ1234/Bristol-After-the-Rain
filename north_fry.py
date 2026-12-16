"""Woodland Road south-east entrance, four-sided parapet and the raised
lecture court. Reconstruct the change of footprint above the oriel rather
than carrying the street-level OSM outline to the flag pole.
"""
from north_gothic import *
from north_physics import escutcheon
gate=m('Fry / recessed oak','553628','paint')
brindle=m('Fry / polychrome Carboniferous stone','9E7F65','stone.pennant')
dent=m('Fry / warmed limestone','C9A46B','stone.bath')
orn=m('Fry / worn tracery','AD8A57','stone.bath')
vane=m('Atrium / powder coated lattice','A7967C','metal')
foil=m('Atrium / support members','4F5454','metal')
court=m('Roof garden / stone','B0A995','stone.portland')
heath=colours('Court plants','50633C 3C542F 576E40 3E511C 8B7838 937F51 879058','leaf')

def fillet(x,y,z,h,mat0=light):
    box(x,y,z+h/2,.163,.184,h,mat0)
    cyl(x,y-.09,z+h/2,.067,h,orn,7)
    for u in [z+.159,z+h-.152]:
        box(x,y,u,.241,.238,.146,sill)
        box(x,y,u+.088,.253,.259,.043,mat0)
def grille(x,y,z,Z,w,n):
    span=w/n
    for j in range(n):
        u=x+(j-(n-1)*.5)*span
        slit(u,y,z,span*.728,Z-z,orn)
        course(u,y-.02,z-.097,span*.99,.197,.108)
        mould(u,y-.119,Z-.188,span*.344,.178,.042,.134,light,8,.18)
        bar(u+span*.418,y-.127,(Z+z)/2,.061,.167,Z-z,dent)
def portal(r):
    with frame(27.079,-.022,0,pi/2):
        # OSM follows the three sides of the vestibule, level 62.7.
        z=62.881
        with frame(0,-1.405,z):
            bar(0,-.021,1.362,2.18,.131,2.814,light)
            bar(0,-.09,1.087,1.647,.102,2.236,void)
            for s in [-1,1]:
                bar(s*.396,-.158,1.036,.758,.079,2.092,gate)
                for j in range(6):bar(s*(.087+j*.124),-.205,1.039,.013,.022,2.068,strap)
                for h in (.251,1.351,1.703):bar(s*.403,-.242,h,.71,.061,.066,ruby)
                sphere(s*.125,-.247,1.037,.042,.072,.045,brass)
                fillet(s*.909,-.147,-.213,2.633)
            arch_fill(0,-.151,2.088,.817,.375,void,18,.179)
            mould(0,-.171,2.079,.834,.375,.112,.213,dent,18,.172)
            stone_lights(0,-.055,1.631,2.563,3.796,4,r,0,0,True)
            arch_fill(0,-.149,3.766,.846,.787,leadlight[2],18,.195)
            for k in range(-3,4):
                v=k*.212
                bar(v,-.184,3.743+(.727-.986*v*v)*.5,.04,.079,.743-.986*v*v,light)
            mould(0,-.173,3.714,.87,.872,.119,.176,light,18,.221)
            course(0,-.054,4.795,2.681,.411,.24)
            for k in (-1,1):
                fillet(k*1.148,-.117,-.493,5.382)
                blocks(k*1.176,-.066,-.241,4.513,k*-1)
                bar(k*1.229,-.126,2.911,.22,.23,.372,ruby)
                box(k*1.229,-.321,2.953,.166,.254,.267,paper)
                cyl(k*1.229,-.31,3.142,.192,.139,iron,6,.083)
            steps(0,.004,2.389,.456,3,.902,y=-.114)
        # Upper oriel and two splayed reveals face different bearings.
        for a,b,u,v in [(-2.338,-.005,-1.653,-1.196),(1.634,-1.195,2.316,-.003)]:
            with frame(a,b,0,atan2(v-b,u-a)):
                w=hypot(u-a,v-b)
                bar(w/2,-.043,69.151,w,.129,12.66,dent)
                stone_lights(w/2,-.123,w-.43,64.233,66.983,2,r,2,.522,True)
                for h in (67.587,71.519):
                    stone_lights(w/2,-.134,w-.396,h+.334,h+3.114,2,r,2,.42,True)
                course(w/2,-.102,67.736,w+.055,.327,.191)
                grille(w/2,-.158,75.188,75.981,w,5)
        bar(0,-1.398,71.963,3.119,.218,8.43,brown)
        for x in (-1.524,1.524):
            fillet(x,-1.566,67.527,8.676)
            fillet(x*.942,-1.62,67.744,7.432,dent)
        for z,Z in [(68.381,70.751),(72.563,74.896)]:
            stone_lights(0,-1.642,2.712,z,Z,3,r,2,0,True)
            for i in (-1,0,1):cusp(i*.905,-1.826,Z-.097,.137,.026,light)
        for a,b,n in [(67.759,68.297,10),(70.959,72.301,9),(75.23,76.097,10)]:grille(0,-1.621,a,b,2.879,n)
        for h,d,t in [(67.509,.414,.224),(67.668,.351,.164),(70.914,.244,.123),(72.41,.211,.118),(75.087,.362,.172),(76.198,.44,.16)]:
            course(0,-1.672,h,3.424,d,t)
        box(0,-.811,76.008,3.224,1.663,.317,lead)
        # Buttress returns and projecting coping, including the crest.
        for sign in [-1,1]:
            x=sign*3.678+.117
            bar(x,-.027,73.457,.97,.671,21.685,brindle)
            blocks(x+.513*sign,-.32,62.432,83.791,-sign,sill,.342)
            course(x,-.139,74.882,1.077,.794,.193,sill)
            for h in [81.369,83.91]:
                course(x,-.221,h,1.153,.896,.138,sill)
                bar(x,-.186,h+1.252,.922,.667,2.287,dent)
                fillet(x,-.483,h+.016,2.282)
                cusp(x,-.595,h+1.709,.187,.046,orn)
            course(x,-.171,86.539,1.156,.989,.227,sill)
        stone_lights(0,-.089,.766,76.231,76.976,1,r,0,0)
        stone_lights(0,-.066,1.988,79.576,84.076,2,r,2,.458,True)
        mould(0,-.158,83.935,1.012,.453,.114,.218,light,18,.16)
        for sign in (-1,1):cusp(sign*.503,-.251,83.527,.198,.029,dent)
        for xx in (-2.279,2.279):
            for j in range(7):
                bar(xx+(j-3)*.278,-.21,84.311,.161,.271,.303,dent)
            beam((xx,-.091,84.651),(xx,-.771,84.824),.12,sill,7,.166)
            sphere(xx,-.731,84.81,.149,.137,.171,brown)
        bar(0,-.128,85.741,1.572,.411,1.892,sill)
        bar(0,-.273,85.758,1.316,.381,1.743,light)
        escutcheon(0,-.481,85.701,.841)
        course(0,-.138,86.721,1.773,.699,.128)


def tower(r):
    # From the projecting vestibule plinth up to the flag there are three
    # changes in section. The final parapet is a pierced crown.
    box(22.754,.129,80.122,8.646,8.362,9.498,brindle)
    box(22.755,.129,84.893,8.67,8.374,.079,lead)
    for j,(x,y,a,w) in enumerate([(18.42,-4.052,0,8.677),(27.077,-4.052,pi*.5,8.36),(27.077,4.31,pi,8.655),(18.432,4.31,-pi*.5,8.36)]):
        with frame(x,y,0,a):
            if j!=1:
                stone_lights(w*.499,-.089,2.218,79.544,83.973,2,r,2,.441,True)
                for xx in (.415,w-.405):
                    bar(xx,-.144,80.67,.735,.436,10.74,brindle)
                    fillet(xx,-.36,81.377,4.88)
            course(.5*w,-.194,84.866,w+.359,.701,.283,sill)
            box(w/2,.078,85.268,w,.483,.695,brindle)
            for ix in range(5):
                xx=.439+(w-.878)*ix*.25
                box(xx,.069,85.925,1.087,.479,.672,brindle)
                box(xx,.061,86.273,1.17,.621,.133,sill)
    cyl(25.866,3.113,87.762,.059,5.949,silver,10,.048)
    sphere(25.866,3.113,90.756,.068,.067,.069,brass)
    portal(r)
def cell(seed,points,poly):
    # Clip the host rectangle to bisectors in the plane of the atrium.
    x,y=seed
    for u,v in points:
        dx=u-x;dy=v-y
        if dx*dx+dy*dy<1.e-6:continue
        h=(u*u+v*v-x*x-y*y)/2
        out=[]
        for (a,b),(c,d) in zip(poly,poly[1:]+poly[:1]):
            p=a*dx+b*dy-h;q=c*dx+d*dy-h
            if p<=0:out.append((a,b))
            if (p<=0)!=(q<=0):
                t=p/(p-q)
                out.append((a+(c-a)*t,b+(d-b)*t))
        poly=out
    return poly
def atrium(r):
    # Screen cut to the extent of the curtain wall, partial openings below.
    with frame(-6.501,-4.291,63.221):
        w=21.291;h=11.972
        for xx in [0.,w]:
            box(xx,.053,h*.5,.297,.562,h+.128,foil)
        for ax in np.arange(.048,w-.1,2.13):
            box(ax,-.09,.5*h,.06,.246,h,foil)
        for y in [.209,h-.057]:
            box(w*.5,-.167,y,w,.584,.192,foil)
        ps=[]
        for j in range(6):
            for i in range(11):
                ps.append(((i+.5+r.uniform(-.425,.425))*w/11,(j+.5+r.uniform(-.439,.439))*h/6))
        for x,z in ps:
            p=cell((x,z),ps,[(0,0),(w,0),(w,h),(0,h)])
            a=sum(x0 for x0,y0 in p)/len(p)
            b=sum(y0 for x0,y0 in p)/len(p)
            frac=r.uniform(.847,.953)
            for (X,Z),(u,v) in zip(p,p[1:]+p[:1]):
                q=(a+(X-a)*frac,b+(Z-b)*frac)
                t=(a+(u-a)*frac,b+(v-b)*frac)
                mesh([(X,-.452,Z),(u,-.452,v),(t[0],-.411,t[1]),(q[0],-.411,q[1]),
                      (t[0],-.262,t[1]),(q[0],-.262,q[1]),(X,-.288,Z),(u,-.288,v)],
                      [(0,1,2,3),(3,2,4,5),(4,7,6,5)],[vane,foil,vane])
        for x in (4.279,16.934):
            box(x,-.312,1.338,2.793,.509,2.678,foil)
            for sign in (-1,1):
                bar(x+sign*.597,-.586,1.283,1.09,.068,2.424,glass)
                bar(x+sign*.102,-.669,1.063,.038,.098,.612,chrome)
            box(x,-1.093,2.836,3.311,2.421,.139,zincdark)
    for x in (2.491,6.629):
        box(x,-15.672,63.229,2.112,21.094,.115,court)
        for y in np.arange(-25.86,-5.72,.79):box(x,y,63.291,2.114,.019,.016,stain)
    for i,(x,y,W,D) in enumerate([(-2.3,-9.3,6.04,4.697),(10.69,-9.2,5.01,4.42),(-1.932,-19.42,5.452,9.02),(11.07,-19.81,5.286,7.737)]):
        box(x,y,63.391,W,D,.382,court)
        box(x,y,63.624,W-.232,D-.224,.096,grass)
        for _ in range(53):
            a=x+r.uniform(-.43,.43)*W;b=y+r.uniform(-.43,.43)*D
            sphere(a,b,63.671,r.uniform(.29,.696),r.uniform(.317,.584),r.uniform(.094,.348),r.choice(heath),8,5)
    railing(-6.537,14.84,-25.871,63.204,63.204,1.146,.016,.119)
def build():
    r=Random(412970)
    tower(r)
    atrium(r)
