"""University Road: the two gates and the Pennant elevations of the courtyard.
The slender stair turrets belong to two different buildings. Render them in the
round. All dressed openings, tracery and quoins accept grazing views.
"""
from north_fabric import *
from north_street import wall_run,guard,floor_z
rust=m('Gothic mixed red sandstone','876551','stone.pennant')
brown=m('Worn pale limestone','C1A37B','stone.bath')
light=m('Ochre carved mouldings','C7A77A','stone.bath')
ruby=m('Molten iron gate','302D2E','iron')
sill=m('Lichen on the stone caps','988362','stone.coping')
leadlight=colours('Old lights','646361 484749 585957 494E52 5C6364 5F6261 646566 555B5D','window')
rib=m('Leaded pane','53514C','iron')
crust=m('Pennant sandstone plinth','756252','stone.rubble')
def course(x,y,z,w,t,h,colour=light):
    bar(x,y,z,w,t,h,colour)
    if h>.118:bar(x,y-.033,z-.5*h,w+.05,t+.061,.061,sill)
def blocks(x,y,z,Z,side,stone=light,size=.281):
    n=max(1,round((Z-z)/size))
    for k in range(n):
        w=.372 if k%2 else .201
        bar(x+side*w/2,y,z+(k+.5)*(Z-z)/n,w,.126,(Z-z)/n-.008,stone)
def stone_lights(x,y,w,z,Z,n,r,style=1,transom=.623,grid=False):
    """Deep recessed sash in an ashlar surround with fine tracery heads."""
    with frame(x,y,0):
        h=Z-z
        bar(0,.023,(z+Z)/2,w+.273,.186,h+.256,brown)
        bar(0,-.073,(z+Z)/2,w+.015,.044,h+.012,void)
        course(0,-.092,z-.072,w+.428,.36,.147,sill)
        course(0,-.063,Z+.102,w+.363,.307,.139,light)
        pitch=w/n
        for j in range(n):
            x0=(j+.5-n*.5)*pitch
            span=pitch-.079
            rise=min(.469,.39*span) if style and h>1.17 else 0.
            gl=r.choice(leadlight)
            skin(x0-span/2,x0+span/2,z+.018,Z-rise,gl,-.108)
            if rise:
                arch_fill(x0,-.11,Z-rise,span/2,rise,gl,12,.189)
                mould(x0,-.154,Z-rise,span/2,rise,.078,.139,light,12,.189)
                if style==2:
                    for u in [-1,1]:
                        mould(x0+u*span*.203,-.181,Z-rise,span*.16,rise*.45,.035,.071,light,8,.08)
                    mould(x0,-.183,Z-rise+.437*rise,span*.121,rise*.309,.027,.075,light,8,.109)
            if grid:
                nx=max(1,int(span/.188));ny=max(1,int((h-rise)/.248))
                for t in range(1,nx):bar(x0+(t/nx-.5)*span,-.12,(z+Z-rise)*.5,.011,.017,h-rise,rib)
                for t in range(1,ny):bar(x0,-.12,z+(h-rise)*t/ny,span,.016,.011,rib)
        for j in range(n+1):
            X=w*(j/n-.5)
            bar(X,-.146,(z+Z)*.5,.104,.206,h+.046,light)
            bar(X,-.258,(z+Z)*.5,.058,.057,h-.046,brown)
        if transom and h>1.05:
            bar(0,-.177,z+h*transom,w,.193,.093,light)
            bar(0,-.228,z+h*transom-.041,w+.053,.139,.049,brown)
def cusp(x,y,z,r,w=.028,stone=light):
    p=[(x+r*cos(a)*(1+.19*cos(4*a)),y,z+r*sin(a)*(1+.19*cos(4*a))) for a in np.linspace(0,tau,25)]
    for a,b in zip(p,p[1:]):beam(a,b,w,stone,5)
def archpair(x,y,z,w,h,r,door=False):
    with frame(x,y,z):
        radius=w*.5;b=h-radius*1.08
        for i in (-1,1):
            u=i*(radius+.14)
            column(u,-.137,-.139,b+.16,.129,light)
        if door:
            bar(0,-.063,b*.5,w,.206,b,oak)
            for t in range(1,11):
                bar((t/11-.5)*w,-.177,b/2,.018,.023,b,strap)
            for t in (.281,b-.274):bar(0,-.214,t,w*.937,.088,.083,ruby)
            for i in (-1,1):sphere(i*.104,-.244,1.087,.039,.056,.046,brass,8,4)
        else:
            skin(-radius,radius,0,b,r.choice(leadlight),-.103)
            bar(0,-.171,b*.5,.089,.192,b+.063,light)
            for t in np.arange(.169,b,.227):bar(0,-.125,t,w,.016,.013,rib)
        arch_fill(0,-.106,b,radius,h-b,r.choice(leadlight),16,.331)
        for i in range(2):
            mould(0,-.149-i*.019,b,radius+i*.105,h-b+i*.097,.122,.19+i*.11,light,16,.331)
        for sign in [-1,1]:
            mould(sign*radius*.497,-.183,b,radius*.463,radius*.544,.068,.146,light,12,.27)
        cusp(0,-.204,b+.672*radius,radius*.205,.034)
        bar(0,-.166,-.08,w+.315,.356,.152,sill)
def rose_oriel(x,y,z,w,h,r,n=3):
    """Stone oriel. Three pierced faces on a corbelled base."""
    a=w*.307
    outline=[(-.50*w,0),(-a,-w*.182),(a,-w*.182),(.5*w,0)]
    prism([(x+xx,y+yy)for xx,yy in outline],z,z+h,rust)
    for k,(u,v) in enumerate(zip(outline,outline[1:])):
        width=dist(u,v)
        with frame(x+u[0],y+u[1],z,atan2(v[1]-u[1],v[0]-u[0])):
            skin(0,width,0,h,brown,-.028)
            stone_lights(width*.5,-.049,width-.263,.415,h-.796,n if k==1 else 1,r,2,.636)
            for i in (.02,.165,h-.437,h-.096):course(width/2,-.038,i,width+.094,.203,.131)
            for x0 in np.arange(.238,width-.144,.342):
                bar(x0,-.082,h-.265,.126,.079,.183,stain)
    for k in range(3):
        a0=1-k*.12
        prism([(x+xx*a0,y+yy*a0) for xx,yy in outline],z-.118*k-.138,z-.118*k+.041,sill if k==0 else light)
def corbie(w,z,h,r):
    face([(0,-.022,z),(w,-.022,z),(w/2,-.022,z+h)],rust)
    for sign in (-1,1):
        u=w*(.5+sign*.25)
        with frame(u,-.075,z+h*.5,0,sign*atan2(h,.5*w)):
            box(0,0,.082,hypot(w*.5,h)+.162,.399,.178,light)
            box(0,-.016,.198,hypot(w*.5,h)+.231,.474,.076,sill)
    stone_lights(w*.5,-.061,.589,z+.26,z+min(1.393,h-.79),1,r,1,0)
    finial(w/2,-.048,z+h,.884)
def finial(x,y,z,h):
    for q,k,v in ((.035,.139,.069),(.155,.103,.157),(.282,.187,.102),(.419,.106,.136),(.546,.155,.111),(.846,.087,.46)):
        cyl(x,y,z+q*h,k*h,v*h,light,8,.025*h if q>.8 else None)
    sphere(x,y,z+.728*h,.141*h,.141*h,.13*h,brown,8,4)
def needle(x,y,z,e,rad,cap,r,mode=""):
    from campus_masonry import rubble_strip,rainpipe,crown
    # The limestone half-quoins follow the eight faces round the corner.
    with frame(x,y,0,pi/8):
        cyl(0,0,(e+z)*.5,rad,e-z,rust,8)
        d=rad*cos(pi/8);w=2*rad*sin(pi/8)
        for i in range(8):
            a=pi/8+i*pi/4
            with frame(d*cos(a),d*sin(a),0,a+pi/2):
                if mode:
                    rubble_strip(r,-w/2,w/2,-.012,z,e,'red',.207)
                for s in (-1,1):
                    blocks(s*(w*.5+.041),-.012,z,e,-s,light,.374 if rad>1.8 else .337)
                bar(w*.5,-.02,(z+e)*.5,.118,.105,e-z,brown)
                if mode=='reeves':
                    # A stair turret is lit by a spiral of slit lights, not
                    # the full-height windows of the Albert Fry tower.
                    if i in (0,2,3,5,6):
                        for zz in (60.877,65.863,70.686):
                            u=zz+((i+3)%8)*.358
                            if u+1.01>e-.286:continue
                            bar(0,-.078,u+.47,.463,.172,1.257,light)
                            bar(0,-.169,u+.47,.163,.052,.941,void)
                            bar(.031,-.204,u+.475,.082,.046,.897,r.choice(leadlight))
                            for h0 in (u-.062,u+1.017):bar(0,-.154,h0,.459,.177,.11,brown)
                elif i in (1,3,4,5,6,7):
                    for k in range(3):
                        u=z+1.451+k*(e-z-1.19)/3
                        if u+.86>e-.6:continue
                        half=w*.184
                        stone_lights(0,-.057,half*1.742,u,min(u+2.711,e-.844),1,r,2,0,True)
                if cap:
                    pediment(0,-.061,e+.483,w*.946,.898,brown)
                    slit(0,-.156,e+.384,w*.397,.648,ruby)
        for zz in (z+.61,z+1.08,z+(e-z)*.371,z+(e-z)*.7,e-.362,e+.059):
            cyl(0,0,zz,rad+.117,.163,light,8)
            cyl(0,0,zz-.106,rad+.154,.052,sill,8)
        if cap:
            cyl(0,0,e+.347,rad+.039,.705,rust,8)
            cyl(0,0,e+cap*.5+.437,rad+.173,cap,sill,8,.114)
            for k in range(8):
                a=k*pi/4
                beam(((rad+.14)*cos(a),(rad+.14)*sin(a),e+.553),(.11*cos(a),.11*sin(a),e+cap+.434),.043,light,6)
            finial(0,0,e+cap+.43,1.09)
        else:
            cyl(0,0,e+.307,rad,.598,rust,8)
            for k in range(8):
                a=pi/8+k*pi/4
                box(d*cos(a),d*sin(a),e+.713,w*.512,.396,.463,rust,a+pi/2)
                box(d*cos(a),d*sin(a),e+.954,w*.568,.451,.084,light,a+pi/2)
def grace_side(w,z,e,n,r,yard):
    skin(0,w,z,e,rust)
    pitch=(w-.96)/n
    for j in range(n):
        x=.48+pitch*(j+.5)
        if yard:
            stone_lights(x,-.072,pitch*.741,64.951,68.841,3,r,2,.63,True)
            stone_lights(x,-.014,pitch*.740,61.825,63.388,3,r,0,.576)
        else:
            for i in range(2):
                stone_lights(x,-.018,pitch*.713,60.474+5.093*i,64.073+4.903*i,3,r,1,.59,True)
        if j:
            bar(x-pitch*.5,-.042,(z+e)*.5,.277,.139,e-z,rust)
            if j%3==1:pipe(x-pitch*.5,z,e-.472,material=zinc)
    for zz in (61.58,64.34,64.484,69.375,70.88):course(.5*w,-.081,zz,w+.041,.212,.083)
    if yard:parapet(w,e-.196,sill,rust,.449)

def grace(r):
    from campus_masonry import rubble_strip,rainpipe,crown,tooth,parapet_grid
    needle(-11.504,4.09,59.344,74.813,1.575,3.321,r,"reeves")
    # Gabled projecting front with two square piers and a stone oriel.
    with frame(-16.246,3.542,0,-pi/2):
        w=10.918
        skin(0,w,57.819,71.164,rust,-.047)
        corbie(w,70.526,3.814,r)
        for xx in (1.019,w-1.021):
            bar(xx,-.216,64.61,2.034,.367,14.18,rust)
            rubble_strip(r,xx-.947,xx+.947,-.402,59.139,71.063,'red',.222)
            for t in (60.231,61.491,65.759,69.849,71.069):course(xx,-.371,t,2.09,.284,.189)
            for k in (-1,1):blocks(xx+k*1.009,-.386,59.15,71.14,-k)
            parapetX=xx-.956
            with frame(parapetX,-.264,0):parapet(1.912,71.081,sill,rust,.357)
        for t in (60.193,61.252,64.648,65.017,69.517,70.114):course(w*.5,-.16,t,w-3.329,.293,.139)
        for j in range(3):
            xx=w*.5+(j-1)*2.082
            archpair(xx,-.141,61.698,1.86,2.741,r)
            if j!=2:stone_lights(xx,-.121,1.631,59.614,61.16,2,r,0,.672)
            else:archpair(xx,-.153,59.081,1.55,2.131,r,True)
        for xx in (3.383,7.531):column(xx,-.383,59.441,4.027,.184,light)
        rose_oriel(w*.5,-.147,65.146,5.79,4.938,r,3)
        for xx in (2.577,w-2.577):stone_lights(xx,-.079,.72,65.566,69.255,1,r,2,.645)
        for xx in (1.963,8.961):
            rainpipe(xx,-.566,59.236,70.981,r,True,hoppers=(65.557,))
            tooth(xx,-.49,70.667,.45)
        parapet_grid(w*.5,-1.221,69.757,3.47,.389,12,r)
        for xx in (.166,w-.167):
            with frame(xx,0,0,pi/2):
                crown(1.455,0,71.132,2.941,.437,r,.846)
        # Deep boundary with a mitred corner. Railings turn at the gate.
        wall_run((.012,-2.082,57.511,60.759),(8.67,-2.082,57.482,59.57),.358,rust,sill)
        guard((.012,-2.082,60.835),(8.67,-2.082,59.646),.941,.017,.143)
        wall_run((8.67,-2.082,57.513,59.57),(8.67,-.452,57.513,59.584),.354,rust,sill)
        for xx in (8.78,10.82):
            pier(xx,-1.964,58.761,2.41,.46,crust,sill)
        for xx in (.34,4.53,8.62):
            h=60.74-(xx/8.67)*1.19
            box(xx,-2.09,h-.537,.562,.546,1.94,crust)
            box(xx,-2.091,h+.469,.63,.611,.147,sill)
    with frame(-10.128,8.063,0,-pi/2):
        rubble_strip(r,.021,2.799,-.034,60.171,70.976)
        for h in (61.522,64.279,64.464,69.506,70.849):
            course(1.382,-.017,h,2.89,.213,.124,sill)
        crown(1.388,-.07,70.95,2.81,.416,r,.751)
        rainpipe(1.206,-.212,60.224,69.504,r,False,hoppers=(64.524,69.619))
    # Yard approach on the higher grade.
    for yy in (4.45,7.92):
        pipeX=-10.272
        cyl(pipeX,yy,65.104,.054,11.416,strap,9)
    with frame(-12.518,3.547,0,pi):
        for xx in (.642,2.419):
            stone_lights(xx,-.086,1.208,61.463,64.596,1,r,2)
            stone_lights(xx,-.084,1.208,65.67,69.532,1,r,2)
    with frame(-10.12,6.063,0,-pi/2):
        stone_lights(0,-.138,1.29,65.701,69.312,1,r)
    # Bridged wall extremity.
    for zz in (64.211,65.092,70.779):box(-11.241,5.271,zz,1.903,.328,.152,light)

def frywest(r):
    from campus_masonry import rubble_strip,rainpipe,crown,tooth,parapet_grid,stair
    needle(-52.411,1.914,61.039,78.951,2.569,0,r,"albert")
    with frame(-50.596,11.793,0,-pi/2):
        w=8.368
        skin(0,w,61.923,75.653,rust,-.058)
        for j in range(3):
            # Flanking paired lights stop on a solid knee wall.
            xx=w/2+(j-1)*2.339
            if j==1:archpair(xx,-.149,63.091,2.142,3.423,r,True)
            else:
                archpair(xx,-.149,63.761,2.142,2.753,r,False)
                rubble_strip(r,xx-1.112,xx+1.111,-.059,62.115,63.674,'wet')
                wall_run((xx-1.161,-1.033,61.663,63.397),(xx+1.164,-1.033,61.652,63.411),.489,rust,sill)
                from north_gardens import branch,leaves
                for t in np.arange(xx-.826,xx+.932,.142):branch(t,-1.02,63.516,r,leaves,1.068)
        for x1,x2 in ((.18,1.511),(6.871,8.255)):
            rubble_strip(r,x1,x2,-.078,66.97,75.636)
        parapet_grid(w/2,-.954,71.132,2.819,.472,11,r)
        for xx in (.289,w-.289):
            rainpipe(xx,-.381,62.281,75.193,r,True,hoppers=(71.434,))
            tooth(xx,-.294,75.182,.73)
        for j in (-1,1):
            column(w/2+1.156*j,-.416,62.86,2.613,.168,light)
            stone_lights(w/2+3.079*j,-.079,1.472,67.465,70.483,2,r,2)
        rose_oriel(w/2,-.089,67.048,4.547,4.408,r,3)
        stone_lights(w/2,-.063,4.322,72.153,74.67,5,r,2,.578,True)
        corbie(w,75.482,3.904,r)
        for t in (63.02,66.89,71.284,75.346):course(w/2,-.088,t,w+.22,.388,.201,sill)
        for x in (0.19,w-.19):blocks(x,-.126,62.09,75.43,1 if x<4 else -1)
        stair(w/2,-.189,63.18,4,2.764,1.568,.712,r)
        for side in (-1,1):
            xx=w/2+1.605*side
            wall_run((xx,-.405,61.384,63.876),(xx,-2.073,61.21,62.909),.347,rust,sill)
            pier(xx,-2.074,62.173,1.086,.414,rust,sill)
            for j in range(27):branch(xx+r.uniform(-.2,.2),-2.074+r.uniform(-.151,.156),63.381+r.uniform(0,.272),r,leaves,1.347)
def gate():
    import campus_gates
    campus_gates.gate()
    campus_gates.island()
    import school_apron
    school_apron.build()

def facade(i,j,k,w,z,e,r):
    if i==792991348:
        if k in (8,10):grace_side(w,z,e,6 if k==10 else 8,r,k==10)
        else:skin(0,w,z,e,rust)
        return True
    if i==414723534 and ((j==1 and k>=4) or (j==0 and 4<=k<=16)):
        skin(0,w,z,e,rust)
        return True
    if i==784449668 and j==7 and 15<=k<=22:
        skin(0,w,z,e,rust)
        return True
    return False
def ornaments(p):
    i=p['i'];r=Random(i+745)
    if i==792991348:grace(r)
    if i==414723534:
        import campus_geography
        campus_geography.south(p,r)
    if i==784449668:
        frywest(r)
        import north_fry
        north_fry.build()
