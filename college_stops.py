"""College Green Pa / Pb. Use the bay counts in the city shelter register.
The stop point is a boarding reference. Dimensions, the roof build-up, seats,
passengers and graphics are interpretations of the two roadside elevations.
"""
from kit import *
import kit,streetlife as st
from road_skin import footway
# Station, signed offset looking uphill, clear pitch plus frame, number of bays.
STOPS={'P1':(-22.8,-6.49,1.254,8),'P2':(46.34,6.22,1.217,4)}

def relative_level(x,y):
    X,Y,Z=kit._stack[-1]@Vector((x,y,0))
    value=footway().height(X,Y,Z)
    if value is None:raise ValueError(('shelter off paving',X,Y,Z))
    return value-Z

def blade(code,w,eave,ink,cream):
    """Two-faced projecting bus pictogram integrated into the roof extrusion."""
    with frame(-w/2-.098,-.38,eave+.26,pi/2):
        for x in (-.119,.119):box(x,0,-.14,.025,.029,.213,st.edge)
        st._plate(0,0,0,.416,.087,.352,.026,ink)
        for a in (0,pi):
            with frame(0,0,0,a):
                st._plate(0,-.045,0,.393,.005,.334,.021,st._m('142645','paint'))
                st._plate(0,-.052,.009,.133,.006,.154,.026,cream)
                st._plate(0,-.057,.02,.114,.006,.065,.01,ink)
                box(0,-.058,.066,.07,.005,.012,ink)
                for j in (-1,1):
                    box(.043*j,-.052,-.07,.021,.006,.034,cream)
                    beam((.043*j,-.055,-.037),(.043*j,-.061,-.037),.009,ink,9)
                box(0,-.054,-.113,.239,.007,.011,cream)

def case(mapcase,ink,white,al,blue):
    """Recessed snap-frame and a schematic rather than a copied timetable."""
    w=.711
    box(0,0,0,w+.03,.047,.947,al)
    box(0,-.026,0,w,.012,.923,ink)
    box(0,-.036,0,w-.016,.014,.907,white)
    for z in (-.462,.462):box(0,-.023,z,w+.024,.028,.018,st.zinc)
    for z in (-.24,.24):beam((.361,-.023,z),(.361,-.041,z),.007,ink,10)
    if not mapcase:
        box(0,-.045,.384,.665,.004,.086,blue)
        label('College Green',-.104,-.049,.381,.056,white,0,.366,'Sans')
        for j,x in enumerate([-.221,0,.221]):
            box(x,-.045,.285,.207,.004,.055,(st.signred,st.roadblue,blue)[j])
            for row in range(24):
                z=.229-row*.0266
                width=.192 if row%7==0 else .164 if (row+j)%4 else .141
                box(x-.091+width*.5,-.045,z,width,.003,.012 if row%7==0 else .006,blue if row%7==0 else st.bare)
    else:
        mint=st._m('43816A','paint')
        box(0,-.046,.356,.652,.004,.146,mint)
        label('Bristol',-.109,-.051,.351,.092,white,0,.32,'Sans')
        for side in (-1,1):
            for a in range(4):
                for j in range(5):
                    box(side*(.069+.067*a),-.045,-.29+.112*j+.016*a,.049,.003,.077,st._m('DDDACC','paint'),.0)
        for j,m in enumerate([blue,st.signred,mint,st.traffic]):
            u=-.274+.116*j
            y=-.049-.004*j
            pts=[(u,y,-.32),(u,y,-.204),(u+.122,y,-.079),(u+.122,y,.094),(u+.011,y,.205)]
            st._chain(pts,.006,m,6)
            for x,b,z in pts[::2]:beam((x,b,z),(x,b-.008,z),.014,m,9)
        for i in range(3):box(0,-.049,-.36-i*.019,.51-.056*i,.005,.006,al)
    # The visible case has a second skin of acrylic.
    box(0,-.073,0,w+.003,.004,.917,mat('Stop  /  laminated screen','CEDEDB','shelter.glass'))

def stand(code):
    st._init()
    key=kit._current
    _,_,pitch,n=STOPS[code];W=pitch*n
    ink=mat('Stop  /  polyester fascia','182129','paint')
    edge=mat('Stop  /  return of fascia','35424A','metal')
    zinc=mat('Stop  /  brushed mullions','A5AAA6','metal')
    al=mat('Stop  /  channels','858F92','metal')
    blue=mat('Stop  /  enamel slats','233957','paint')
    roof=mat('Stop  /  weathered standing seams','747F83','metal')
    lining=mat('Stop  /  soffit','9D9C91','paint')
    clear=mat('Stop  /  laminated screen','CEDEDB','shelter.glass')
    white=mat('Stop  /  ceramic','EBE9DC','paint')
    nodes=[j*pitch-W/2 for j in range(n+1)]
    middle=[v+.5*pitch for v in nodes[:-1]]
    eave=2.363 if code=='P1' else 2.341
    y0=-.952;y1=.823;mid=(y0+y1)*.5
    span=W+.455
    height=lambda y:eave+.037-.024*(y-mid)
    def shoe(x,y,H,tubular=False):
        h=relative_level(x,y)
        control('Stop %s foot %+.3f %+.3f'%(code,x,y),x,y,h)
        if tubular:
            cyl(x,y,(H+h)*.5,.041,H-h,zinc,14)
            for dz,r in ((h+.058,.057),(H-.031,.048)):
                cyl(x,y,dz,r,.091,al,14)
        else:
            box(x,y,(h+H)*.5,.057,.074,H-h,zinc)
            box(x,y,h+.07,.066,.083,.108,al)
            box(x,y,H-.09,.068,.087,.157,al)
            for z in [.193,.628,1.81,2.103]:
                beam((x,y-.038,z),(x,y-.043,z),.006,st.edge,7)
        box(x,y,h+.009,.137,.159,.028,al)
        for i in (-1,1):
            for j in (-1,1):cyl(x+i*.052,y+j*.062,h+.026,.008,.012,st.edge,6)
    # Flat roof with a 1:42 fall into a narrow folded rear gutter. A dark
    # horizontal trim hides the fall in a street-level elevation.
    for i,x in enumerate(nodes):
        shoe(x,.639,eave-.048)
        with frame(x,mid,height(mid)-.071,roll=-.024):
            box(0,0,0,.058,y1-y0,.078,al)
            box(0,0,.095,.031,y1-y0,.032,edge)
        if i in (0,n):
            box(x,.562,eave-.139,.076,.206,.139,edge)
        if i in (1,n-1):
            h=relative_level(x,.733)
            cyl(x,.733,(h+eave+.079)*.5,.024,eave-h-.071,al,10)
            for z in (.305,1.47,2.218):
                cyl(x,.733,z,.029,.024,zinc,10)
                box(x,.696,z,.048,.05,.026,al)
            beam((x,.733,h+.088),(x,.798,h+.037),.024,al,10)
    for i in ([2,6] if n==8 else [2]):
        x=nodes[i]
        shoe(x,-.787,eave-.039,True)
        box(x,-.79,eave-.084,.121,.229,.083,al)
    for j,x in enumerate(middle):
        with frame(x,mid,height(mid),roll=-.024):
            box(0,0,0,pitch-.004,y1-y0,.031,roof)
            box(0,0,-.022,pitch-.024,y1-y0-.032,.014,lining)
            if j%2==0:
                box(0,-.226,-.046,pitch*.713,.123,.046,al)
                box(0,-.226,-.073,pitch*.671,.092,.013,st.cream)
        bottom=relative_level(x,.639)+.161
        top=eave-.119
        box(x,.639,(bottom+top)*.5,pitch-.055,.011,top-bottom,clear)
        for h in (top,bottom):
            box(x,.639,h,pitch-.056,.048,.031,al)
            box(x,.626,h+(.016 if h==bottom else -.016),pitch-.058,.028,.006,st.rubber)
        for k in (-1,1):
            box(x+k*(pitch*.5-.031),.639,(top+bottom)*.5,.009,.028,top-bottom,edge)
        for i in range(15):
            u=x+(i-7)*(pitch-.126)/14
            for h in (.991,1.493):
                beam((u,.632,h),(u,.646,h),.009,white,7)
    for y in (y0,y1):
        box(0,y,eave,span,.065,.156,ink)
        box(0,y,eave+.074,span+.007,.073,.021,edge)
        box(0,y,eave-.074,span+.006,.072,.011,st.iron)
        for x in nodes[1:-1:2]:box(x,y,eave,.011,.07,.128,st.black)
    box(0,y1-.092,eave-.036,W,.172,.05,edge)
    for side in (-1,1):
        x=W*.5*side
        with frame(x+.095*side,mid,height(mid),roll=-.024):
            box(0,0,0,.196,y1-y0,.031,roof)
        box(side*(span-.047)*.5,mid,eave,.05,y1-y0,.156,ink)
        box(side*(span-.042)*.5,mid,eave+.075,.055,y1-y0,.018,edge)
        depth=1.387 if n==8 else .748
        front=.639-depth
        shoe(x,front,eave-.062)
        y=(front+.639)*.5
        bottom=relative_level(x,y)+.166
        top=eave-.119
        for h in [bottom,top]:box(x,y,h,.047,depth-.059,.031,al)
        box(x,y,(top+bottom)*.5,.011,depth-.068,top-bottom,clear)
        for h in [.991,1.493]:
            for i in range(int(depth/.082)-1):
                Y=.549-i*.082
                beam((x-.007,Y,h),(x+.007,Y,h),.009,white,7)
        for h in [.599,1.861]:box(x,front,h,.059,.077,.029,edge)
    blade(code,W,eave,ink,white)
    for i in ([3,4,5] if n==8 else [1,2]):
        with frame(middle[i],.608,1.45):case(i==4,ink,white,al,blue)
    # Suspended seats with a clear boarding bay towards the lower end.
    seats=([(-1.247,2.371), (1.254,2.37),(3.764,2.337)] if n==8 else [(-1.217,2.219),(1.217,2.219)])
    for j,(at,L) in enumerate(seats):
        top=relative_level(at,.246)+.461
        for x in (at-L*.404,at+L*.404):
            box(x,.327,top-.065,.042,.473,.065,al)
            box(x,.571,top-.146,.062,.068,.368,al)
            beam((x,.566,top-.303),(x,.121,top-.079),.019,zinc,8)
        for k in range(6):box(at,.088+.071*k,top-.022,L,.062,.044,blue)
        box(at,.058,top-.024,L,.025,.045,blue)
        for x in (at-L/2,at+L/2):
            box(x,.268,top-.023,.021,.436,.055,edge)
            st._chain([(x,.115,top-.022),(x,.115,top+.122),(x,.157,top+.165),
                       (x,.391,top+.165),(x,.453,top+.121),(x,.453,top-.029)],.014,al,8)
        if j==1:
            box(at,.476,top-.224,.433,.174,.334,al)
            box(at,.383,top-.224,.41,.019,.306,zinc)
            for k in range(4):box(at,.369,top-.301+k*.021,.288,.012,.008,st.edge)
        # Real hips, knees and ankles. Arms rest on a knee or hold a phone.
        guests=([[(.49,119),(-.484,108)],[(.157,141)],[(-.19,174)]] if n==8 else [[(-.328,192)],[(.02,218)]])
        for dx,i in guests[j]:
            subkey=('Street | Walkers','Seated  /  %s %d'%(code,i))
            setgroup(*subkey)
            with frame(at+dx,.269,top,-pi/2+(.071*(i%5-2))):
                st._waiting(i,0,relative_level)
            commit(subkey)
            setgroup(*key)
    waiting=[(-4.156,-.12,207,-1.246),(-3.218,.071,234,-1.864)] if n==8 else [(1.985,-.455,225,-2.46)]
    for x,y,i,a in waiting:
        subkey=('Street | Walkers','Waiting  /  %s %d'%(code,i))
        setgroup(*subkey)
        z=relative_level(x,y)
        with frame(x,y,z+.002,a):st._person(i,False,relative_level(.5,0)-relative_level(-.5,0))
        commit(subkey)
        setgroup(*key)
