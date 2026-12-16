"""30 Park Row. Seven levels, terracotta main storeys and undulating eaves.
Keeps both OSM undercrofts and the 1 m surface model's high points. The
parked-car access and side elevations are interpretive away from the views.
"""
from north_fabric import *
from north_street import along
from triangle_joinery import here
ID=105564923
CLAY=colours('Park Row / terracotta rainscreen','B45C42 AC5439 B05742 B96145 B75842 AF593B B8593D AC5139 A64E37 A9563B','tile.clay')
PANEL=colours('Park Row / roof storey','788184 758186 888F90 7B8284 848C90 6C7679','metal')
METAL=m('Park Row / satin galvanised metal','ADAEAB','metal')
FRAME=m('Park Row / rails','9DA1A2','metal')
POST=m('Park Row / edge members','787D7C','metal')
SHADOW=m('Park Row / sill channels','373337','metal')
BAND=m('Park Row / steel fascia','92999B','metal')
MID=m('Park Row / fire barriers','6C7274','metal')
SLATE=m('Park Row / roof sheet','686C6B','metal')
JOINT=m('Park Row / terracotta joint','7C4233','matte')
INFILL=m('Park Row / weathered panels','8A8D83','metal')
RED=m('Park Row / low boundary','765244','brick.school')
BASE=48.461;STEP=2.884;PENT=BASE+5*STEP
HALF=17.769
WIDTH=HALF*2
DEPTH=23.627
ORIGIN=(-.123,-.19)
def tiles(a,b,z,Z,r,shade):
    if b-a<.009:return
    skin(a,b,z,Z,JOINT,.002)
    count=max(1,round((Z-z)/.186))
    for k in range(count):
        t=z+(k+.5)*(Z-z)/count
        bar((a+b)/2,-.014,t,b-a-.002,.051,(Z-z)/count-.008,shade if r.random()<.861 else r.choice(CLAY))

def opening(x,w,z,h,r,n=1,main=False,grate=False):
    # Windows are returned into the ceramic face, with a genuinely
    # projecting reveal top and recessed rail.
    colour=r.choice(pane)
    recess(x,w,z,z+h,.165,POST,colour)
    for k in range(n):
        X=x+w*((k+.5)/n-.5)
        if k:bar(X-w*.5/n,.076,z+h*.5,.081,.157,h,FRAME)
        if r.random()<(.512 if main else .301):
            H=h*r.uniform(.157,.987)
            bar(X,.138,z+h-H*.5,w/n-.027,.023,H,r.choice(shelf))
        if r.random()<.28:
            dx=(w*.5/n-.141)*r.choice([-1,1])
            bar(X+dx,.126,z+h*.5,.196,.034,h-.038,r.choice(shelf))
        if grate:
            for k in range(8):bar(X,.048,z+h-.023-.033*k,w/n-.031,.089,.025,POST)
    for t in (-1,1):
        bar(x+t*w*.5,.018,z+h*.5,.077,.214,h+.071,FRAME)
        bar(x,-.031,z+h*(t+1)*.5,w+.122,.234,.057,POST if t>0 else METAL)
    if not main and not grate:bar(x,.027,z+h-.204,w,.107,.038,FRAME)
    if main:
        bar(x,.058,z+h-.442,w,.097,.058,FRAME)
        bar(x,-.073,z+.048,w+.057,.265,.094,FRAME)

def rail(P,Q,height,r):
    x,y,z=P;u,v,w=Q
    L=max(dist(P,Q),.008)
    with frame(x,y,z,atan2(v-y,u-x)):
        n=max(1,round(L/1.141))
        for j in range(n):
            xc=L*(j+.5)/n
            if r.random()<.19:
                box(xc,.014,height*.476,L/n-.06,.019,height*.687,INFILL)
            else:
                count=max(2,round(L/n/.099))
                for i in range(count):
                    q=L/n*(j+(i+.5)/count)
                    box(q,0,height*.493,.013,.016,height*.747,METAL)
        for j in range(n+1):box(j*L/n,0,height*.5,.042,.044,height+.016,POST)
        for t in (.098,.846,1.):box(L*.5,0,t*height,L+.031,.049,.034,METAL)

def gallery(x,w,z,r,top=False,depth=1.32):
    with frame(x,0,z):
        a=w/2
        path=[(-a,-.019),(-a,-depth*.75),(-a+.365,-depth),(a-.365,-depth),(a,-depth*.75),(a,-.019)]
        prism(path,-.184,-.041,MID)
        prism(path,-.053,.024,FRAME)
        for p,q in zip(path,path[1:]):
            rail((*p,.007),(*q,.007),1.064,r)
            along((*p,-.084),(*q,-.084),.07,.158,POST)
        for i in (-1,1):
            X=i*(a-.073)
            for y in (-.154,-depth*.711):
                cyl(X,y,STEP*.5-.11,.037,STEP+.135,POST,8)
                cyl(X,y,.11,.053,.124,METAL,8)
            beam((X,-depth*.696,-.146),(X,-.124,-.527),.037,POST,7)
        if top:
            for ix in np.linspace(-a,a,4):
                box(ix,-depth*.573,STEP-.241,.064,depth*1.194,.076,METAL)
                beam((ix,-depth*1.09,STEP-.244),(ix,-.072,STEP+.283),.022,POST,6)
            box(0,-depth*1.106,STEP-.243,w+.131,.053,.071,METAL)
            box(0,-depth*.614,STEP-.244,w+.131,.059,.054,METAL)
        if r.random()<.273:
            xx=r.choice((-1,1))*a*.769
            cyl(xx,-.658,.147,.121,.277,r.choice([lead,pot,brick0]),10,.19)
            for k in range(16):
                th=k*2.4;d=r.uniform(.044,.213)
                beam((xx,-.658,.212),(xx+d*sin(th),-.658+d*cos(th),r.uniform(.392,.774)),.019,greens,5,.003)
brick0=bricks[1]

def roof_z(x):
    t=(x+HALF)*5/WIDTH
    return 66.013-.268*cos(t*tau)-.021*cos(t*tau*2)
def longwall(w,r,back=False):
    bays=[(2.043,3.197),(5.104,1.423),(7.966,1.527),(10.862,3.218),(14.101,1.496),
          (16.548,1.484),(19.037,1.476),(21.486,1.476),(24.676,3.212),
          (27.734,1.557),(30.508,1.474),(33.486,3.189)]
    for j in range(5):
        z=BASE+j*STEP
        t=0
        for k,(x,W) in enumerate(bays):
            large=W>2.
            g=z+(.064 if large else .754);h=2.235 if large else 1.543
            material=r.choice(CLAY[:7])
            tiles(t,x-W*.5,z,z+STEP,r,material)
            tiles(x-W*.5,x+W*.5,z,g,r,material)
            tiles(x-W*.5,x+W*.5,g+h,z+STEP,r,material)
            opening(x,W,g,h,r,3 if large else 1,large)
            if large:gallery(x,W+.231,z+.038,r,j==4,1.305 if not back else 1.126)
            t=x+W*.5
        tiles(t,w,z,z+STEP,r,r.choice(CLAY))
        bar(w*.5,-.051,z,w+.166,.136,.061,FRAME)
        if j==0:
            bar(w*.5,-.089,z-.116,w+.216,.191,.262,BAND)
            bar(w*.5,-.117,z-.285,w+.277,.231,.062,MID)
    for x in (-.013,3.887,9.007,12.691,17.828,22.873,26.581,31.556,w+.037):
        bar(x,-.076,(BASE+PENT)*.5,.068,.133,PENT-BASE+.071,POST)
    bar(w*.5,-.146,PENT-.072,w+.315,.373,.332,FRAME)
    # Windows and solid metal panels share the same changing soffit.
    for j in range(25):
        a=w*j/25;b=w*(j+1)/25;x=(a+b)*.5
        A=roof_z(a-HALF);B=roof_z(b-HALF)
        tone=r.choice(PANEL)
        face([(a,0,PENT),(b,0,PENT),(b,0,B),(a,0,A)],tone)
        bar(x,-.039,PENT+.409,b-a-.036,.104,.497,tone)
        if (j%5)in (0,1,3,4):
            with frame(x,-.176,0):
                opening(0,b-a-.088,PENT+.761,1.438,r,1,False,j%5==0)
        box(a,-.11,(PENT+A)*.5,.067,.214,A-PENT,METAL)
    for h in (.122,.602,2.173):bar(w*.5,-.158,PENT+h,w+.078,.172,.075,METAL)
    railing(.043,w-.041,-.587,PENT+.061,PENT+.061,1.073,.014,.132,FRAME)
    box(w*.5,-.337,PENT+.066,w+.089,.804,.128,BAND)


def endwall(w,r,west):
    for j in range(5):
        z=BASE+STEP*j;t=0
        units=[(6.123,1.764),(12.311,1.168),(17.494,1.972)]
        if not west:units=[(4.159,1.373),(10.146,2.122),(15.935,1.182),(19.261,1.486)]
        for dx,W in units:
            door=W>1.69
            b=z+(.113 if door else .737);h=2.243 if door else 1.369
            tone=r.choice(CLAY)
            tiles(t,dx-W*.5,z,z+STEP,r,tone)
            tiles(dx-W*.5,dx+W*.5,z,b,r,tone)
            tiles(dx-W*.5,dx+W*.5,b+h,z+STEP,r,tone)
            opening(dx,W,b,h,r,2 if door else 1,door)
            if door:gallery(dx,W+.231,z+.053,r,j==4,.767)
            t=dx+W*.5
        tiles(t,w,z,z+STEP,r,r.choice(CLAY))
        bar(w*.5,-.052,z,w+.143,.118,.065,FRAME)
    for x in (2.662,8.801,13.954,20.574):
        bar(x,-.049,BASE+STEP*2.5,.036,.12,5*STEP,FRAME)
    H=roof_z(HALF)
    skin(0,w,PENT,H,MID)
    for k in range(11):
        x=(k+.5)*w/11
        with frame(x,-.193,0):
            opening(0,w/11-.147,PENT+.821,1.29,r,2)
        bar(x-w/22,-.106,(PENT+H)*.5,.083,.163,H-PENT,METAL)
    bar(w*.5,-.083,PENT,w+.112,.178,.314,FRAME)
    bar(w*.5,-.134,BASE-.086,w+.091,.191,.237,FRAME)

def podium(p,r):
    # The west passage is a vehicle route, the other has an open long
    # side. The original polygon data supplies each wall and soffit.
    q=p['parts'][0]
    for j,f in enumerate(q['walls']):
        x,y,X,Y=f[:4];w=hypot(X-x,Y-y)
        if w<.003:continue
        with frame(x,y,0,atan2(Y-y,X-x)):
            if f[9]>0:
                skin(0,w,f[9],BASE,BAND)
                if j==1:
                    for distance in np.linspace(.319,w-.332,4):
                        low=here(distance,.207)-.372
                        box(distance,.214,(48.31+low)*.5,.519,.556,48.31-low,POST)
                continue
            low=min(f[4],41.85)
            skin(0,w,low,BASE,RED if j in (5,6) else MID)
            if j in (3,9):
                visible=44.695 if j==3 else 42.494
                n=max(1,round(w/2.476))
                for k in range(n):
                    u=(k+.5)*w/n
                    with frame(u,-.253,0):
                        opening(0,w/n-.191,visible,2.979,r,2,True)
                    box(u-w/n/2.,-.086,(BASE+low)*.5,.198,.24,BASE-low,FRAME)
                    if j==9:bar(u,-.045,47.447,w/n-.161,.213,1.387,MID)
                bar(w*.5,-.166,visible-.081,w+.126,.366,.166,tread)
            if j==6:
                bar(w*.5,-.084,46.817,w+.141,.261,.197,tread)
                for x0 in np.arange(1.046,w,.218):
                    bar(x0,-.074,47.489,.121,.176,.948,POST)
    for sill,walls,roof in p['passages']:
        for x,y,X,Y in walls:
            face([(x,y,39.433),(x,y,sill),(X,Y,sill),(X,Y,39.433)],RED)
        for tri in roof:face([(x,y,sill)for x,y in tri[::-1]],MID)
def crown():
    # The curved profile runs across the north and south fascias. Sweep
    # it through the whole depth so roofs hold up in an aerial shot too.
    D=DEPTH*.5+1.12
    for a,b in zip(np.linspace(-HALF-.941,HALF+.941,122)[:-1],np.linspace(-HALF-.941,HALF+.941,122)[1:]):
        A=roof_z(a);B=roof_z(b)
        face([(a,-D,A+.122),(b,-D,B+.122),(b,D,B+.122),(a,D,A+.122)],SLATE)
        face([(a,D,A-.095),(b,D,B-.095),(b,-D,B-.095),(a,-D,A-.095)],FRAME)
        beam((a,-D,A+.134),(a,D,A+.134),.019,POST,5)
        for y in (-D,D):along((a,y,A+.012),(b,y,B+.012),.14,.24,METAL)
    for x in (-HALF-.941,HALF+.941):
        box(x,0,roof_z(x),.102,2*D,.261,METAL)
    for x in np.linspace(-HALF+.143,HALF-.159,23):box(x,0,roof_z(x)-.135,.103,2*D-.173,.157,METAL)

def garden():
    D=DEPTH*.5
    for a,b in [(-13.43,-3.537),(-1.113,13.68)]:
        w=b-a;h=44.994
        box((a+b)*.5,D+1.469,h-.707,w,2.96,1.307,RED)
        box((a+b)*.5,D+1.471,h-.022,w-.077,2.823,.061,greens)
        box((a+b)*.5,D+2.93,h,w+.115,.257,.118,tread)
        for z in (.173,.334,.498):
            beam((a,D+2.964,h+z),(b,D+2.964,h+z),.027,FRAME,7)
        for x in np.linspace(a+.016,b-.016,max(2,ceil(w/1.42))):
            beam((x,D+2.889,h),(x,D+3.055,h+.518),.039,FRAME,7)
        for x in (a,b):box(x,D+1.43,h,.21,2.97,.115,coping)
    for i in range(6):
        t=44.309+.136*i
        box(-2.325,D+2.813-i*.321,(43.65+t)*.5,2.46,.345,t-43.65,tread)
    box(-2.327,D+.534,44.548,2.459,1.169,.897,tread)
    for x in (-3.439,-1.197):
        for y,z in [(D+1.088,45.85),(D+2.907,45.137)]:
            cyl(x,y,z-.482,.037,1.046,FRAME,8)
        beam((x,D+1.088,45.85),(x,D+3.065,45.108),.032,FRAME,8)

def build(p,r):
    podium(p,r)
    with frame(*p['ctr'],0,p['angle']):
        with frame(*ORIGIN,0):
            for side in (-1,1):
                with frame(side*HALF,side*DEPTH*.5,0,pi if side>0 else 0):
                    longwall(WIDTH,r,side<0)
                with frame(side*HALF,-side*DEPTH*.5,0,side*pi*.5):
                    endwall(DEPTH,r,side<0)
            crown();garden()
            box(0,0,BASE-.01,WIDTH,DEPTH,.093,BAND)


def princes(p,r):
    """Low street canopy adjoining number 30. Only the roof and forecourt;
    shop and rear buildings are in the retained legacy region."""
    red=m('Park Row / enamelled fascia','AB2931','paint')
    snowy=m('Park Row / ceramic white','D9D8D0','paint')
    holder=m('Park Row / faded stainless','9FA3A4','metal')
    blue=m('Park Row / porcelain','26436B','paint')
    q=p['parts'][0];Z=q['profile'][2]
    for f in q['roof']:
        face([(x,y,Z+.412)for x,y,z in f],felt[0])
        face([(x,y,Z-.213)for x,y,z in f[::-1]],snowy)
    for j,f in enumerate(q['walls']):
        a,b,x,y=f[:4];w=hypot(x-a,y-b)
        with frame(a,b,0,atan2(y-b,x-a)):
            bar(w/2,0,Z+.083,w+.139,.126,.661,snowy)
            bar(w/2,-.064,Z+.106,w+.183,.117,.349,red)
            bar(w/2,-.103,Z+.376,w+.193,.109,.049,lead)
            for t in np.arange(.28,w,1.231):
                bar(t,-.123,Z+.116,.009,.003,.368,bricks[3])
            if j in (3,4):
                x=w*.782
                box(x,-.185,Z+.099,2.57,.188,.835,snowy)
                label('Esso',x,-.31,Z+.103,.591,red,0,1.713,'Sans')
                pts=[(x+cos(t)*.997,-.302,Z+.094+.388*sin(t))for t in np.linspace(0,tau,36)]
                for a1,b1 in zip(pts,pts[1:]):beam(a1,b1,.028,blue,7)
    with frame(*p['ctr'],0,p['angle']-pi):
        for j,x in enumerate((-5.074,.856,6.478)):
            for k,y in enumerate((-3.788,4.791)):
                g=here(x,y)
                with frame(x,y,0,pi*.5):
                    box(0,0,g-.148,3.487,1.382,.471,tread)
                    box(0,0,g+.092,3.44,1.334,.071,BASE_MATERIAL)
                    box(-.86,0,(Z+g)/2,.432,.447,Z-g,red)
                    box(-.86,0,g+.431,.473,.484,.798,FRAME)
                    box(-.86,0,g+2.789,.63,.68,.72,red)
                    for sign in (-1,1):
                        label(str(j*4+2*k+(1 if sign<0 else 2)),-.86,sign*.356,g+2.797,.269,white,pi if sign==1 else 0,.459,'Sans')
                    box(.265,0,g+.814,1.204,.78,1.398,snowy)
                    box(.265,0,g+.429,1.284,.803,.487,red)
                    box(.265,0,g+1.604,1.181,.846,.751,POST)
                    box(.265,0,g+2.043,1.502,.904,.209,red)
                    for sign in (-1,1):
                        box(.265,.437*sign,g+1.613,.562,.034,.348,anthracite)
                        for dx,col0 in ((-.197,greens),(-.023,red),(.527,strap),(.694,greens)):
                            box(dx,.454*sign,g+1.126,.132,.052,.166,col0)
                    for a in (-1.525,1.411):
                        for b in (-.482,.482):
                            cyl(a,b,g+.551,.056,.947,brass,10)
                            cyl(a,b,g+.794,.057,.144,iron,10)
                        beam((a,-.482,g+1.014),(a,.482,g+1.014),.052,brass,8)
                    box(0,0,Z-.236,2.548,.291,.074,white)
BASE_MATERIAL=m('Park Row / forecourt tray','6D6860','concrete')
