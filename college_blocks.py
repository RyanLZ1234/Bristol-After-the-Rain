"""College Green's two continuous office fronts and stepped rear service plots.

The party polygons are kept for returns. Multi-shop fronts use one common
baseline (maximum perpendicular deviation 0.31 m) and surveyed AOD floor lines.
"""
from kit import *
import terrace as t, chambers as ch, shopcraft as fittings
from math import *
HOUSE=(94482853,291696834,291696827,291696837)
SOUTH=(-22895109,-22895110,291696826)
AUX=(291696836,264390893,380874321)
BATH=t.M('C4B49A','stone')
RIM=t.M('C5BCAB','trim')
FINS=t.M('CAC9BF','concrete')
RAIL=t.M('A0A3A0','metal')
WET=t.M('555A58','metal')
TEAL=t.M('798D8A','paint')
STEPS=t.M('77736B','concrete')
CREAM=t.M('ECE6D8')
GLASS=[t.M(c,'window') for c in ('6A7579','727C7E','657277','71808A','5A6069')]
PAV=t.M('736C64','paving')
def frameglass(x,y,z,w,h,r):
    # Steel casement with single opening vent, transom and blind.
    box(x,y,z,w,.072,h,t.IRON)
    t.panel(x,y-.041,z,w-.08,h-.092,r.choice(GLASS))
    for dx in (-1,1):box(x+dx*(w/2-.025),y-.053,z,.05,.092,h,RAIL)
    for v in [z-h/2+.015,z+.271*h,z+h/2-.026]:box(x,y-.061,v,w,.091,.047,RAIL)
    xx=x+r.choice([-.139,.139])*w
    bot=z-h*.5+.119;top=z+h*.277
    box(xx,y-.063,(top+bot)/2,.036,.079,top-bot,RAIL)
    if r.random()<.39:
        box(x+(w*.297 if xx<x else -w*.297),y-.055,z-.19,.055,.071,h*.761,RAIL)
    if r.random()<.281:
        ht=r.uniform(.113,.677)*h
        t.panel(x,y-.046,z+h*.465-ht*.5,w-.102,ht,r.choice([t.IVORY,t.SILL,TEAL,RAIL]))
        t.panel(x,y-.049,z+h*.462-ht,w-.096,.023,t.SOOT)
def curtain(w,house,band,top,r):
    # Vertical fins cross the floor slabs, sheet infill is set back between them.
    n=21 if house else 16
    left=2.422 if house else 7.356;right=w-(.521 if house else 1.834)
    floor=4 if house else 3
    cap=top-(.33 if house else 3.904)
    dy=(cap-band)/floor;step=(right-left)/n
    box(w/2,-.093,band-.625,w,.215,1.257,BATH)
    for dz,d,m in [(0,.481,RIM),(-.108,.374,t.SOOT),(-1.263,.231,t.SILL)]:box(w/2,-d/2,band+dz,w,d,.078,m)
    for j in range(n):
        x=left+(j+.5)*step
        for k in range(floor):
            v=band+dy*k+.134
            h=(dy-.29 if k==floor-1 and not house else dy*.603)
            frameglass(x,-.087,v+h/2,step-.126,h,r)
            if k<floor-1 or house:
                zz=v+h+(dy-h)*.46
                t.panel(x,-.079,zz,step-.071,dy-h-.058,TEAL)
                for l in range(1,5):
                    box(x+step*(l/5-.5),-.093,zz,.014,.031,dy-h-.077,WET)
                box(x,-.082,zz,step-.149,.042,.022,RAIL)
                box(x,-.081,v+h+.022,step,.099,.045,WET)
    for j in range(n+1):
        x=left+j*step
        box(x,-.189,(cap+band)/2,.171,.406,cap-band,FINS)
        for k in range(1,floor):
            box(x,-.394,band+dy*k,.157,.013,.019,t.SOOT)
    for v in [cap+.044,top-.211,top-.062]:box(w/2,-.241,v,w+.137,.551,.119,RIM)
    if not house:
        for j in range(10):
            x=left+(right-left)*(j+.5)/10
            frameglass(x,-.061,top-2.062,1.369,1.194,r)
            for s in (-1,1):box(x+.71*s,-.132,top-2.063,.071,.273,1.325,BATH)
            box(x,-.13,top-2.692,1.543,.295,.087,t.SILL)
        for j in range(4):
            v=band+1.644+3.121*j
            frameglass(3.159,-.135,v,2.569,3.075,r)
            box(3.159,-.226,v+.049,2.48,.092,.073,t.WHITE)
            box(3.159,-.223,v,.037,.093,3.072,RAIL)
        for x in [1.731,4.587]:box(x,-.14,band+6.35,.266,.321,12.58,BATH)
        label('39 – 43   College Green',3.187,-.236,band-.708,.362,t.M('736044','metal'),font='Roman',max_width=5.433)
    else:
        label('College House',3.222,-.251,band-.601,.54,t.INK,font='Italic',max_width=5.626)
    for j in range(2):
        x=.297+j*(w-.611)
        box(x,-.113,(top+band)*.5,.373,.272,top-band,BATH)
        for k in range(1,round((top-band)/.7)):t.panel(x,-.251,band+k*.7,.367,.014,t.SILL)
def solar(x,y,z,cols,rows,dx=1.46,dy=1.029):
    for i in range(cols):
        for j in range(rows):
            u=x+i*dx;v=y+j*dy
            for d in [-.305,.305]:box(u,v+d,z+.09,dx,.044,.177,WET)
            with frame(u,v,z+.212,0,0,.107):
                box(0,0,0,dx-.029,dy-.031,.077,RAIL)
                box(0,0,.041,dx-.088,dy-.083,.018,t.M('253947','carpaint'))
                for n in range(-2,3):box(n*dx*.152,0,.052,.004,dy-.112,.005,t.SILL)
                box(0,0,.052,dx-.11,.006,.006,t.SILL)
def kerb(a,b,z,ht,thick,m):
    d=dist(a,b)
    with frame(*a,z,atan2(b[1]-a[1],b[0]-a[0])):
        box(d/2,0,ht/2,d+.023,thick,ht,m)
        box(d/2,0,ht+.031,d+.046,thick+.091,.061,RIM)
def office_roof(L,w,house,top,deck,r):
    mat=t.M('868988' if house else 'A29E92','concrete')
    prism(L,top-.098,top,mat)
    for a,b in zip(L,L[1:]+L[:1]):kerb(a,b,top,.294,.159,t.SILL)
    # Setback stair heads and membrane joints, restrained to the roof edge.
    if house:
        box(3.044,11.203,top+1.403,3.659,9.812,2.895,BATH)
        box(3.044,11.203,38.968,3.843,9.988,.163,RAIL)
        for d in [-1,1]:
            box(3.044+d*1.796,11.203,39.11,.095,9.874,.176,t.SILL)
        solar(2.475,1.384,top,21,4,1.462,1.082)
        solar(6.556,6.759,top,18,5,1.448,1.016)
        for k in range(3):
            box(1.73,2.942+k*.681,top+.401,.536,.534,.713,fittings.DUST)
    else:
        # Roof follows the tapered west side above the entrance hall.
        # Explicit footprint, wound anticlockwise around the stair head.
        U=[(.721,.372),(6.248,.372),(6.248,11.61),(3.919,11.61)]
        prism(U,top-.051,37.604,BATH);prism(U,37.604,37.681,RAIL)
        for j in range(25):
            x=6.63+j*1.237
            box(x,6.78,top+.012,.022,12.069,.019,t.SILL)
        for y in (3.14,8.81):
            box(w*.58,y,top+.071,w*.772,.067,.148,WET)
            for j in range(7):box(7.433+j*4.313,y,top+.118,.138,.197,.241,t.LEAD)
    for y in (1.093,deck-1.325):
        for x in (w*.412,w*.752):
            cyl(x,y,top+.129,.109,.313,WET)
            cyl(x,y,top+.339,.156,.084,RAIL)

def tenant(i,w,b,r):
    steel=t.M('636A6F','metal')
    box(w*.5,2.331,b*.5,w,.179,b+1.021,t.M('534E46','render'))
    box(w*.5,1.,b-.067,w,2.757,.136,t.SILL)
    box(w*.5,1.,-.267,w,2.77,.613,t.KERB)
    for xx in (.097,w-.098):box(xx,.972,b/2-.428,.193,2.536,b+1.123,BATH)
    for k in range(round(w/1.21)):box(.611+1.21*k,.799,b-.153,.913,.135,.024,t.FIRE)
    shoplight(w/2,.376,b-.199,w*.824,w*4.68,(.97,.898,.751),.169)
    if i in (94482853,):
        # College House entry abutting the public road.
        ch.pane(.246,w-.198,b,steel,True,.376,3)
        box(w-.861,.118,b/2,1.037,.416,b,t.M('873D3C'))
        for k,a in enumerate('HOUSE'):label(a,w-.861,-.106,b-.421-.433*k,.321,t.WHITE,font='Sans')
        return
    if i in HOUSE:
        tesco=i==291696834;pastry=i==291696827
        frame_mat=t.M('78503A') if pastry else t.M('1E3B71') if tesco else t.M('294979')
        if pastry:
            box(w*.631,-.209,.317,w*.674,.391,1.437,t.M('BA886F','brick'))
            box(w*.631,-.194,1.051,w*.669,.479,.101,t.WOOD)
            box(w*.631,-.223,.088,w*.674,.423,.184,t.M('426961'))
            label('pipp',w*.614,-.246,b-.634,.398,CREAM,font='Light')
        if tesco:
            box(w/2,-.122,b-.277,w,.351,.571,t.IVORY)
            label('T E S C O',w*.438,-.318,b-.235,.408,t.M('C92838'),font='Roman')
            label('express',w*.578,-.318,b-.249,.286,t.M('144477'),font='Italic')
            for j in range(5):box(w*.369+j*.451,-.311,b-.477,.358,.023,.027,t.M('154C92'))
            x=w-1.013
            box(x,-.24,b*.5,1.572,.434,b-.147,frame_mat)
            box(x,-.446,1.284,.833,.206,.957,steel)
            t.panel(x,-.563,1.444,.515,.311,t.GLAZES[2])
            label('ATM',x,-.484,2.173,.174,CREAM,font='Sans')
            for s in [-1,1]:box(x+.362*s,-.569,1.289,.103,.071,.917,RAIL)
        if i==291696837:
            box(w/2,-.168,b-.407,w*.948,.319,.844,frame_mat)
            label('CHAYAN',w*.467,-.352,b-.415,.358,t.IVORY,font='Roman')
        for j in range(4):
            z=.467+j*.471
            box(w*.495,1.406,z,w-.978,.462,.048,steel)
            for k in range(round(w*2.357)):
                x=.617+k*(w-1.231)/max(1,round(w*2.357)-1)
                ht=r.uniform(.176,.341)
                box(x,1.342,z+ht/2,.318,.291,ht,r.choice(t.STOCK))
                box(x,1.191,z+ht*.496,.199,.016,.079,t.IVORY)
        a=w*.452 if tesco else w*.178
        d=1.163 if tesco else .611
        ch.pane(.183,a-d,b,frame_mat,False,-.104,max(0,round((a-d)/1.282)-1),.224)
        ch.pane(a-d,a+d,b,frame_mat,True,.366,1)
        ch.pane(a+d,w-.173,b,frame_mat,False,-.104,max(0,round((w-a-d)/1.308)-1),.251)
        return
    # The street falls over two metres along this block. Glazing and stepped
    # bases follow the public pavement; the office floors above stay level.
    n=2 if i!=SOUTH[0] else 3
    for k in range(n):
        a=w*k/n;d=w*(k+1)/n;x=(a+d)*.5;ww=d-a
        for xx in (a+.151,d-.144):box(xx,-.119,b*.5-.466,.306,.422,b+1.061,BATH)
        if i==SOUTH[0] and k==0:
            box(x,-.161,b*.5,ww-.436,.41,b,t.M('8F9387','trim'))
            ch.pane(a+.919,d-.916,b-.116,steel,True,-.387,2)
        else:
            ch.pane(a+.286,d-.286,b,steel,False,-.224,2,.419)
            if i==SOUTH[0] and k==1:
                box(x,-.124,b-.578,ww-.272,.442,1.177,t.SILL)
                label('IZAKAYA',x,-.376,b-.531,.417,t.INK,font='Sans')
                for j in range(8):box(a+.537+j*(ww-1.016)/7,-.26,1.146,.047,.086,2.231,t.WOOD)
            elif i==SOUTH[2]:
                label('Back in Action',x,-.254,2.888,.302,CREAM,font='Roman')
                box(x,.696,.46,ww*.665,.881,.611,r.choice(t.STOCK))
                box(x,1.116,.997,ww*.665,.265,.669,t.M('797764','fabric'))
                for side in (-1,1):box(x+ww*.311*side,.791,.693,.184,.996,.397,t.M('8A8B78','fabric'))
            else:
                box(x,-.11,b-.551,ww-.211,.381,1.211,t.M('AF967C'))
                if k%2==1:box(x,.266,b*.323,ww-.618,.081,b*.701,t.IVORY)
def block(i,ids,r):
    house=ids==HOUSE
    # Left edge of first and right edge of last frontage define the common plane.
    p0=t.TERRACE[ids[0]][-1];p1=t.TERRACE[ids[-1]][-1]
    origin=p0[0];end=p1[1];w=dist(origin,end)
    a=atan2(end[1]-origin[1],end[0]-origin[0])
    def local(v):
        x=v[0]-origin[0];y=v[1]-origin[1];return x*cos(a)+y*sin(a),y*cos(a)-x*sin(a)
    top=35.884 if house else 34.748
    band=22.292 if house else 21.641
    deck=12.832 if house else 13.47
    low=21.854 if house else 20.903
    p=t.TERRACE[i][-1]
    X=local(p[0])[0];U=local(p[1])[0];L=[(X,0),(U,0)]+[local(q) for q in p[2:]]
    z=roadheight(*[(x+y)*.5 for x,y in zip(p[0],p[1])])+.134
    with frame(*origin,0,a):
        prism(L,z-5.,z-.053,STEPS)
        prism(ch.cut(L,2.324),z-.064,low-.056,t.BRICK)
        prism(ch.cut(L,2.324),low-.056,low,STEPS)
        if i==94482853:
            mass=L
            prism(ch.cut(L,2.321),z-.161,band,BATH)
        else:mass=ch.cut(L,deck,True)
        prism(ch.cut(mass,2.258),low-.281,band-.466,BATH)
        prism(mass,band-1.223,top-.078,BATH)
        with frame(X,0,z):tenant(i,U-X,band-z-1.232,r)
        # Rear wall, stepped down to the roof of the delivery wing.
        rear=[v for v in mass if abs(v[1]-deck)<.001]
        if i==94482853:rear=mass[-2:]
        if len(rear)==2:
            v0,v1=rear
            with frame(*v0,0,atan2(v1[1]-v0[1],v1[0]-v0[0])):
                ww=dist(v0,v1)
                box(ww/2,-.017,(low+top)*.5,ww,.09,top-low,t.M('A78669','brick'))
                for k in range(round(ww/2.101)):
                    for j in range(4):
                        x=ww*(k+.5)/round(ww/2.101)
                        frameglass(x,-.159,low+1.672+j*3.324,1.371,1.982,r)
                for xx in (.238,ww-.238):
                    cyl(xx,-.201,(low+top)*.5,.069,top-low,WET,10)
                    for j in range(6):cyl(xx,-.201,low+.35+j*2.53,.088,.078,RAIL,10)
        if i==ids[0]:
            outline=[(0,0),(w,0)]+([local(q) for q in p1[2:]])+[local(q) for q in p0[2:]]
            L0=ch.cut(outline,deck,True)
            if house:
                prism(ch.cut(L,12.64),top-.101,top,RAIL)
            setgroup('02 • College Green | Shops','CG  /  '+('College House' if house else '39–43')+'  ·  continuous screens')
            curtain(w,house,band,top,r)
            office_roof(L0,w,house,top,deck,r)
            for j in [0,1]:
                # Return down the end wall to cover the entry recess.
                x=.067 if j==0 else w-.069
                box(x,1.244,z+1.25,.14,2.579,5.117,BATH)
    return True

def auxiliary(i,p,mini,r):
    if i==264390893:
        import frog_lane
        frog_lane.hall(p)
    a=atan2(p[1][1]-p[0][1],p[1][0]-p[0][0])
    L=t.local_coords(p)
    with frame(*p[0],0,a):
        if i==291696836:
            # Rising service roofs between the chapel and the modern block.
            for lo,hi,z in [(0,4.821,22.972),(4.821,9.156,24.106),(9.156,12.016,25.018),(12.016,15.11,25.946)]:
                part=ch.cut(ch.cut(L,lo-.07),hi,True)
                prism(part,mini,z-.101,t.BRICK)
                prism(part,z-.101,z,WET)
                for v,q in zip(part,part[1:]+part[:1]):kerb(v,q,z,.158,.136,t.SILL)
            for j in range(4):
                x=7.859+1.839*j
                box(x,7.14,24.368,1.337,1.916,.492,RAIL)
                box(x,7.14,24.626,1.278,1.808,.051,t.GLAZES[0])
                box(x,7.14,24.674,.063,1.886,.051,t.SILL)
            prism([(14.864,1.),(17.46,1.),(17.616,12.43),(14.839,12.43)],22.7,25.955,t.BRICK)
            box(16.228,6.653,26.061,2.78,11.533,.227,RAIL)
        elif i==264390893:
            prism(L,mini,22.637,t.BRICK)
            prism(L,22.637,22.769,t.M('665E58','slate'))
            for v,q in zip(L,L[1:]+L[:1]):
                kerb(v,q,22.768,.171,.132,t.KERB)
            frog_lane.plant(L)
        else:
            # Culver House. Low access strip on the Park Street side, continuous
            # brick mass across its eastern half with two roof enclosures.
            top=31.798
            rear=ch.cut(L,6.828)
            prism(L,mini,22.658,t.BRICK);prism(L,22.658,22.771,PAV)
            prism(rear,22.735,top-.118,t.M('A26348','brick'))
            prism(rear,top-.118,top,t.M('807361','concrete'))
            for v,q in zip(rear,rear[1:]+rear[:1]):
                kerb(v,q,top,.172,.157,BATH)
                ww=dist(v,q)
                if ww<2:continue
                with frame(*v,0,atan2(q[1]-v[1],q[0]-v[0])):
                    count=round(ww/2.421)
                    for j in range(count):
                        x=ww*(j+.5)/count
                        for level in range(3):frameglass(x,-.089,24.523+level*2.89,1.418,1.622,r)
                        if j%4==1:
                            box(x,0,31.669,1.806,.256,.126,RAIL)
                    for j in range(0,count,4):
                        xx=(j+.086)*ww/count
                        cyl(xx,-.188,27.262,.063,8.991,t.IRON,9)
            for x,wid,top2 in [(2.474,4.346,34.447),(32.1,7.184,35.041)]:
                y=14.869
                box(x,y,(top+top2)*.5,wid,8.624,top2-top,t.M('898983','metal'))
                box(x,y,top2+.052,wid+.173,8.807,.138,RAIL)
                for j in range(round(wid/.311)):
                    box(x-wid/2+j*.31,y,top2+.13,.027,8.732,.053,WET)
            for j in range(10):
                x=2.228+j*3.939
                box(x,3.711,22.79,.072,4.829,.025,t.IVORY)
                if j%3==0:box(x+1.181,5.644,22.921,1.34,.221,.282,STEPS)
            for j in range(6):
                xx=5.611+3.978*j
                cyl(xx,10.103,32.04,.136,.567,RAIL)
                cyl(xx,10.103,32.371,.206,.132,WET)
    return True

def replace(i,p,z,mini,h,r,occupied):
    if i in HOUSE or i in SOUTH:return block(i,HOUSE if i in HOUSE else SOUTH,r)
    if i in AUX:return auxiliary(i,p,mini,r)
    return False
