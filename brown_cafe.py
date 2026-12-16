"""Exterior furniture and persistent planting in the two flanking pockets.
Low grey-green troughs across two bays leave the left door accessible.
"""
from brown_terrace import *
from walk_leaves import sprig as foliage
cushion=m('Library / old canvas','505149','fabric')
stripe=m('Library / rolled canvas hem','4A4D51','fabric')
soil0=m('Library / terrace soil','4B4136','soil')
tubs=colours('Library / tub exterior','3E4342 393F3E 383735 535754 626862','paint')
olive=colours('Library / olive foliage','667358 5E684D 776F5A 77866A 77805D 979576 808673 69764F 545C42 666F4E','leaf')
coleus=colours('Library / winter troughs','718148 6F7B57 63754F 4C6240 36462E 425333 516834','leaf')
orange=colours('Library / last petals','CB804F B7846C D19B53 A35039 B85142 E7D693 C4A866','leaf')
bark1=m('Library / olive tree','756246','bark')
table=m('Library / hardwood table','847260','paint')

def canopy(x,y,r,yaw):
    half=1.622
    top=2.889
    edge=2.413
    with frame(x,y,LIP,yaw):
        cyl(0,0,.038,.401,.076,pepper,14)
        cyl(0,0,1.455,.046,2.89,slateiron,9)
        for z in (.128,1.851,2.224,top,top+.058):
            cyl(0,0,z,.086,.076,slateiron,10)
        # Square roof, central cap and eased seams where the fabric pulls
        # between ribs. An underside arm joins each corner to the collar.
        for j in range(4):
            with frame(0,0,0,j*pi/2):
                for side in (-1.,1.):
                    v=[];f=[]
                    for k in range(12):
                        u=.084+.916*k/11.
                        for t in range(11):
                            w=t*.1
                            z=(1-u)*top+u*edge-.071*sin(w*pi)*sin(u*.72*pi)-.03*sin(u*pi)
                            v.append((side*half*w*u,-half*u,z))
                            if k and t:
                                a=len(v)-1
                                quad=(a-12,a-11,a,a-1)
                                f.append(quad[::-1] if side>0 else quad)
                    mesh(v,f,hanging[r.choice([1,2,3])])
                    tip=(half*side,-half,edge-.009)
                    if side==1:
                        beam((0,0,top-.082),tip,.019,slateiron,7)
                        beam((0,0,1.875),(half*.433,-half*.433,top-.25),.018,slateiron,6)
                        beam((0,0,1.892),(0,-half*.607,top-.354),.014,slateiron,6)
                    for p in (0.,1.):
                        strand([(s*p*side*half,-s*half,(1-s)*top+s*edge-.028*sin(s*pi)) for s in np.linspace(.062,1.,9)],.009,stripe)
                # The gold type follows the nearly flat lower valance, with
                # a narrow gap for rolled seams at the four corners.
                beam((0,0,top-.065),(0,-half,edge-.018),.016,slateiron,6)
                v=[];f=[]
                for k in range(33):
                    u=k/16.-1.
                    sag=.063*sin(abs(u)*pi)*sin(.72*pi)
                    q=half*u
                    for i in range(3):
                        v.append((q,-half+.009*sin(7*u)+.004*i,edge+.012-sag-i*(.111-.062*sag)))
                    if k:
                        a=len(v)-3;f.extend([(a-3,a-2,a+1,a),(a-2,a-1,a+2,a+1)])
                mesh(v,f,hanging[3])
                strand(v[2::3],.009,stripe)
                label('· BROWNS ·',0,-half-.013,edge-.123,.195,brass0,0,1.164,'Roman')
                for u in (-1.247,-.584,.584,1.247):
                    t=edge-.092-.042*abs(u)
                    beam((.0,-.117,top-.105),(u,-half+.075,t+.077),.006,pepper,5)
                    sphere(u,-half+.075,t,.021,.024,.028,decoration,6,4)
        box(0,0,top-.044,.342,.341,.039,hanging[2])
        sphere(0,0,top+.077,.067,.067,.062,bluegrey,7,5)

def furniture(x,y,r):
    with frame(x,y,LIP):
        cyl(0.,0.,.747,.548,.053,table,24)
        cyl(0.,0.,.716,.549,.026,slateiron,24)
        for t in range(-5,6):
            if t==0:continue
            a=.0831*t
            w=2*math.sqrt(.293-a*a)
            bar(0,a,.774,w,.004,.003,soffit)
        for k in range(4):
            a=k*pi*.5+r.uniform(-.18,.17)
            with frame(.87*sin(a),-.87*cos(a),0,a):
                with frame(.0,r.uniform(-.021,.121),0,r.uniform(-.17,.17)):
                    box(.0,0,.442,.427,.391,.054,cushion)
                    for j in range(-4,5):
                        u=j*.051
                        beam((u,-.165,.461),(u,-.264,.902),.006,ironwork,6)
                    beam((-.214,-.264,.902),(.214,-.264,.902),.014,ironwork,7)
                    for side in (-1,1):
                        for sg in (-1,1):
                            beam((.218*side,.217*sg,0.),(.18*side,.143*sg,.436),.012,ironwork,7)
                        beam((side*.183,-.157,.426),(side*.211,-.264,.909),.013,ironwork,7)

def pot(x,y,z,r,size=1.,spec='olive'):
    tall=spec in ('olive','fig')
    with frame(x,y,z):
        high=(.55 if tall else .456)*size
        w=.234*size
        paint=r.choice(tubs)
        # Foot ring sits on the flags even under the two jamb pots.
        cyl(0.,0.,.0092,w*.741,.0208,tubs[2],34,w*.758)
        cyl(0.,0.,high*.48,w*.753,high*.96,paint,38,w)
        cyl(0.,0.,high*.91,w*1.02,high*.144,r.choice(tubs),38,w*1.06)
        cyl(0.,0.,high*.954,w*.94,high*.086,soil0,38)
        cyl(0.,0.,high*.978,w*1.045,.012,tubs[1],38,w*1.036)
        cyl(0.,0.,high*.845,w*1.014,.009,tubs[3],38,w*1.025)
        # The rolled lip is a ring. A solid cylinder here would bury the soil.
        lip=[(w*.922,high*.989),(w*.922,high+.018),(w*.955,high+.023),
             (w*1.041,high+.021),(w*1.063,high+.011),(w*1.062,high*.979)]
        pts=[];polys=[]
        for i in range(38):
            a=i*tau/38.
            pts.extend((co*cos(a),co*sin(a),ht) for co,ht in lip)
            j=i*len(lip);t=((i+1)%38)*len(lip)
            for k in range(len(lip)-1):
                polys.append((j+k,j+k+1,t+k+1,t+k))
        mesh(pts,polys,paint)
        local=random.Random(round(x*1e4+3451*y))
        for k in range(37):
            a=local.random()*tau
            rad=w*(.69+.224*local.random() if k<19 else .84*local.random())
            sphere(rad*cos(a),rad*sin(a),high*.997,local.uniform(.004,.012),.006,.004,
                   local.choice([soil0,soil0,bark1,olive[0]]),5,3)
        if tall:
            shoulder=high+(.781 if spec=='olive' else .419)*size
            k=r.uniform(-.051,.065)
            mid=shoulder-.293*size
            beam((0,0,high*.936),(k,.009,mid),.027*size,bark1,7,.016*size)
            beam((k,.009,mid),(k*.37,-.019,shoulder+.208),.017,bark1,6,.008)
            for j in range(17 if spec=='olive' else 10):
                a=j*2.356+r.uniform(-.324,.386)
                extent=r.uniform(.097,.242)*size
                du,dv=cos(a)*extent,sin(a)*extent
                t=shoulder+size*(.468*j/16-.226)+.043*cos(a*3)
                elbow=(k+du*.614,dv*.491,t-.138)
                beam((k,.009,mid),elbow,r.uniform(.004,.011),bark1,5,.005)
                beam(elbow,(du,dv,t),.005,bark1,5,.002)
                for u in (.4,1.):
                    pos=(k*(1-u)+u*du,dv*u,t-.129*(1-u))
                    if u<1:beam(elbow,pos,.0037,bark1,5,.0024)
                    foliage(*pos,r,
                            olive if spec=='olive' else coleus,r.uniform(.48,.853)*size,spec=='olive')
            beam((k*.37,-.019,shoulder+.196),(k*.37,-.019,shoulder+.342),.0078,bark1,6,.002)
            for i in range(4):foliage(k*.37,-.019,shoulder+.238+.033*i,r,olive,.761)
        else:
            import seam_growth as growth
            if spec=='box':
                root=(.0,.0,high-.044)
                tip=(.007*math.sin(x),.002,high+.151)
                beam(root,tip,.019,bark1,10,.0092)
                beam((.0,.0,high-.019),(.0,.0,high+.041),.024,bark1,10,.016)
            for i in range(19):
                a=i*2.455
                d=r.uniform(.013,w*.841)
                u=d*cos(a);v=d*sin(a)
                if spec=='grass':growth.herb(r,(u,v,high-.004),r.uniform(1.469,2.573),a,True)
                else:
                    b0=(0.,.0,high+.016+.066*(i%4)/3)
                    b1=(u*.49+.012*sin(a),v*.4-.009*cos(a),high+.084+.018*cos(a))
                    b2=(u,v,high+.183-d*.317+.024*sin(i*1.72))
                    beam(b0,b1,.0087,bark1,6,.0058)
                    beam(b1,b2,.0063,bark1,6,.0031)
                    foliage(*b2,r,coleus,.726)
                    if i%2:
                        shoot=(u*1.15,v*1.17,high+.039+.059*abs(cos(a)))
                        beam(b1,shoot,.0049,bark1,6,.0022)
                        foliage(*shoot,local,coleus,.538)
def trough(x,r):
    y=-.344;z=POD
    w=1.215
    box(x,y,z+.212,w,.491,.424,fern)
    box(x,y,z+.419,w+.032,.526,.062,tubs[1])
    box(x,y,z+.451,w-.064,.457,.018,soil0)
    for a in (x-w*.5+.032,x+w*.5-.032):
        box(a,y-.248,z+.22,.042,.028,.348,tubs[4])
    for j in range(21):
        t=j/21.*tau
        u=x+r.uniform(.075-w*.46,w*.47)
        v=y+.166*sin(2.46*j)
        k=r.uniform(.06,.243)
        beam((u,v,z+.451),(u,v,z+.477+k),.004,bark1,5)
        foliage(u,v,z+.431+k,r,coleus,r.uniform(.486,.898))
        if r.random()<.587:
            for i in range(5):
                a=j+tau*i/5
                sphere(u+.022*cos(a),v+.022*sin(a),z+.483+k,.023,.022,.018,r.choice(orange),5,3)
def easel(x,y,r,yaw):
    g=here(x,y)+.008
    with frame(x,y,g,yaw):
        for side in (-1,1):
            with frame(0,0,.939,.0,0,side*.276):
                box(0,.0,-.459,.596,.036,.878,ironwork)
                for a in (-1,1):box(a*.306,.0,-.483,.037,.063,.994,ironwork)
                box(.0,.036*side,-.454,.508,.029,.711,greymat)
                if side<0:
                    label('BROWNS',0,-.059,-.21,.093,brass0,0,.454,'Roman')
                    label('BRASSERIE    &    BAR',0,-.061,-.303,.032,ivory,0,.43,'Sans')
                    label('BREAKFAST',.0,-.062,-.423,.061,tablet,0,.42,'Roman')
                    label('LUNCH',.0,-.062,-.509,.061,tablet,0,.42,'Roman')
                    label('DINNER',.0,-.062,-.594,.061,tablet,0,.42,'Roman')
                    for z0 in (-.348,-.668):bar(.0,-.057,z0,.344,.011,.005,brass0)
        beam((-.341,0,0),(.341,0,.0),.025,ironwork,7)

def build():
    r=random.Random(991603)
    batch('13 · Canopies and furniture')
    for sign in (-1,1):
        for k in range(2):
            x=CP+sign*(6.341+k*4.078)+r.uniform(-.126,.067)
            y=-2.007+r.uniform(-.029,.042)
            canopy(x,y,r,r.uniform(-.064,.051))
            furniture(x,y,r)
    batch('14 · Pots and railing troughs')
    for x in (CP,CP+FP):
        for s in (-1,1):trough(x+s*.622,r)
    for s in (-1,1):
        pot(CP+s*1.137,-2.981,LIP,r,1.094,'grass')
        pot(CP+s*1.914,-2.822,LIP,r,.906,'box')
        pot(CP+s*5.064,-3.429,LIP,r,1.105)
        pot(CP+s*9.128,-3.49,LIP,r,1.136)
        pot(CP-FP+s*1.161,2.292,POD,r,1.032,'fig')
    easel(10.348,-6.257,r,-.362)
