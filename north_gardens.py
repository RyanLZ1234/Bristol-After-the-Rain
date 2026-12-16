"""Royal Fort grounds, trees and planted edges. Builds linked meshes in metres.
Both shrubs and branches are 3-D throughout, with no camera-facing planes.
"""
from north_street import *
from north_domain import gardens
import kit
GARDEN='12  /  Royal Fort & planting'
bark=m('Coppice & hazel','514739','bark')
leaves=colours('Laurel and box','455233 37502C 4B5425 475631 35472C 596529 444C2A 353D21 666734 7C7631 736134 655123','leaf')
reed=colours('Pond reeds','8C7543 736541 695930 586135 59632B 534A28 53542B','leaf')
fallen=colours('Red oak','88582B 926333 906233 746132 554724 846737 6B3E1D 604627 7B603A','leaf')
bank=m('Lake bank','484433','stone.rubble')
def trees(source):
    rng=Random(87971)
    count=0
    # Berkeley Place. DSM heights are unreliable on the sparse winter
    # canopy. Use the two irregular banks visible behind the cycle stands.
    west=[(-662.82,156.861,7.27,4,.846),(-673.19,153.275,6.82,2,.843),
          (-653.972,156.57,10.366,3,1.094),(-649.61,154.173,10.592,5,.96),
          (-661.25,147.696,7.524,1,.971),(-678.449,141.27,10.38,4,.876),
          (-646.51,164.582,9.967,4,1.079),(-651.77,162.624,8.144,2,.847),
          (-655.934,160.26,6.731,5,.916),(-646.367,167.27,8.19,3,.794),
          (-669.699,190.39,4.57,1,.721),(-674.28,188.675,5.248,4,.834)]
    # Street trees in front of The Panoramic and the high garden
    # above the Cantocks Close turn. Preserve the earlier crown seeds.
    wood=[(-195.07,90.695,8.272,4,.827),(-189.701,91.39,7.519,5,.812),
          (-181.125,92.362,8.144,3,.817),(-174.357,93.205,7.731,4,.844),
          (-206.356,119.786,7.485,4,.847),(-276.989,188.439,11.147,5,.983),
          (-304.694,228.483,10.29,2,.964),(-292.426,213.159,8.972,3,.912),
          (-290.063,206.432,9.367,4,.947)]
    from tyndall_court import crowns
    from walk_axis import HALL,PITS
    walktrees=[(*HALL.point(x,d),5.78 if x>0 else 7.63,3 if x>0 else 2,.378 if x>0 else .721)for x,d,w in PITS]
    from tank_green import crowns as cant_trees
    near43={(-334.5,311.5),(-349.5,371.5),(-337.5,320.5),(-296.5,326.5),(-352.5,391.5)}
    for j,(x,y,h,k,fit) in enumerate(gardens()['crowns']+west+wood+crowns()+walktrees+cant_trees()):
        if k not in source:k=4
        if k not in source:continue
        if road(x,y):continue
        if (x,y) in near43 or abs(x+288.5)<.15 and abs(y-345.5)<.15 or abs(x+309.5)<.15 and abs(y-373.5)<.15:
            # Crown tips straddle the street. Their bases belong behind
            # the retaining wall, see lodge_plant.crowns. Preserve the
            # exact stream for the other sites.
            for _ in range(5):rng.random()
            continue
        origin,H,pivot=source[k]
        obj=bpy.data.objects.new('Hill %03d / winter crown'%j,origin.data)
        kit.coll(GARDEN).objects.link(obj)
        sn=h/H;sx=sn*rng.uniform(.76,1.14)*fit;sy=sn*rng.uniform(.77,1.09)*fit
        obj.rotation_euler=(rng.uniform(-.033,.033),rng.uniform(-.037,.037),rng.uniform(0,tau))
        obj.scale=(sx,sy,sn)
        z=floor_z(x,y)
        obj.location=Vector((x,y,z-.138))+obj.rotation_euler.to_matrix()@Vector((pivot.x*sx,pivot.y*sy,pivot.z*sn))
        obj['Indicative height']=h
        count+=1
    print('North planted crowns',count,flush=True)
def branch(x,y,z,r,col,scale=1.,dry=False):
    # Folded leaves in whorls; colour varies by shoot rather than point noise.
    coords=[];fs=[];ms=[]
    n=r.randrange(7,13)
    phi=r.random()*tau
    for i in range(n):
        a=i*2.39996+phi+r.uniform(-.42,.42);v=cos(a);u=sin(a)
        t=r.uniform(.34,.74)
        width=r.uniform(.29,.59)*scale*.094
        L=r.uniform(.86,1.46)*scale*.124
        dz=r.uniform(-.64,.48) if dry else r.uniform(-.55,.81)
        px=x+v*t*.126*scale;py=y+u*t*.126*scale;pz=z+r.uniform(-.046,.059)*scale
        k=len(coords)
        for b,d,c in [(0,0,0),(.39,-1.,.092),(.81,-.61,.071),(1,0,0),(.81,.61,.115),(.39,1.,.074),(.593,0,-.018)]:
            coords.append((px+L*b*v-width*d*u,py+L*b*u+width*d*v,pz+L*(dz*b+c)))
        fs.extend([(k,k+1,k+2,k+3,k+6),(k,k+6,k+3,k+4,k+5)])
        colour=r.choice(col)
        ms.extend((colour,colour))
    mesh(coords,fs,ms)
def plant(k,r):
    t=r.uniform(.95,1.16)
    colours=leaves[1:7] if k<4 else leaves[4:10] if k<6 else leaves[7:]
    v=r.uniform(.462,.691)
    for j in range(r.randrange(10,14)):
        th=(j+.213)*2.4;sn=sin(th);cs=cos(th)
        length=v*(r.uniform(.53,1.06) if j else .16)
        h=t*(1.-.451*(length/v)**2)*r.uniform(.86,1.08)
        b=(length*cs,length*sn,h)
        a=(length*cs*.553,length*sn*.553,h*.532)
        beam((.041*sn,.043*cs,-.165),a,.016,bark,5,.009)
        beam(a,b,.011,bark,5,.004)
        branch(*b,r,colours,1.14,k==6)
        for i in (-1,1):
            u=(a[0]-.164*i*sn,a[1]+.164*i*cs,h*.794)
            beam(a,u,.008,bark,4,.002)
            branch(*u,r,colours,r.uniform(.92,1.45),k==6)
        if j%2:branch(*a,r,colours,1.19)
    # Dark interior formed from multiple lobes with folded leaf clusters.
    for j in range(6):
        a=j*2.4
        branch(.15*cos(a),.15*sin(a),.534+.203*cos(2*a),r,colours,1.46)
def instance(pool,key,name,basepos,scale,turn,make):
    if key not in pool:
        group=(GARDEN,name)
        setgroup(*group)
        make()
        ob=kit.commit(group)
        if ob is None:return
        pivot=ob.location.copy()
        pool[key]=ob,pivot
    else:
        source,pivot=pool[key]
        ob=bpy.data.objects.new(name,source.data)
        kit.coll(GARDEN).objects.link(ob)
    ob.rotation_euler=(0,0,turn)
    ob.scale=scale
    ob.location=Vector(basepos)+ob.rotation_euler.to_matrix()@Vector(tuple(a*b for a,b in zip(pivot,scale)))
def planting():
    pool={};r=Random(63563)
    for j,(x,y,h,k) in enumerate(gardens()['shrubs']):
        if road(x,y):continue
        # Consume the same three randoms even where a doorway or a
        # path interrupts the hedge. Other precincts must stay unchanged.
        scale=(h*r.uniform(.736,1.314),h*r.uniform(.746,1.113),h)
        turn=r.random()*tau
        if -251.<x<-184. and 341.<y<403.:
            import north_royal
            a,b=north_royal.local(x,y)
            if -26.68<a<23.76 and -14.77<b<19.55:continue
        if -343.<x<-305. and 399.<y<451.:
            import lodge_plant
            if lodge_plant.replaced(x,y):continue
        from walk_leaves import west_wall,fine_plant
        q=west_wall(x,y)
        if q:
            axis,chain,offset=q
            high=min(h,1.739)
            offset=min(offset,-5.632-.727*high)
            X,Y,_=axis.world((chain,offset))
            trim=(scale[0]*high/h*.887,scale[1]*high/h*.921,high)
            instance(pool,('bank',k),'Fort banks / laurel '+str(k),(X,Y,floor_z(X,Y)-.093),trim,
                     turn,lambda:fine_plant(k,Random(79397+k)))
            continue
        z=floor_z(x,y)
        instance(pool,k,'Fort banks / coppice %d'%k,(x,y,z-.05),scale,turn,lambda:plant(k,Random(77356+k)))
    pool.clear()
    setgroup(GARDEN,'Pond / waterline & emergent plants')
    z=street()['pond'];p=gardens()['shore']
    for a,b in zip(p,p[1:]+p[:1]):
        d=dist(a,b)
        if d<.024:continue
        dx,dy=(b[0]-a[0])/d,(b[1]-a[1])/d
        for t in np.arange(0,d,.217):
            x=a[0]+dx*t;y=a[1]+dy*t
            if r.random()<.879:
                sphere(x,y,z+.014,r.uniform(.141,.263),r.uniform(.097,.26),r.uniform(.065,.145),r.choice([bank,mortar,pennant,basecourse]),6,3)
            if sin(x*.673-y*.362)<.119 or r.random()<.122:continue
            for j in range(r.randrange(7,22)):
                xx=x+r.uniform(-.464,.364);yy=y+r.uniform(-.379,.386);h=r.uniform(.195,.912)
                dx1=r.uniform(-.143,.126);dy1=r.uniform(-.199,.18)
                r0=r.uniform(.012,.026)
                face([(xx-r0,yy,z-.066),(xx+r0,yy+r0,z-.066),(xx+dx1,yy+dy1,z+h)],r.choice(reed))
                if j%7==0:
                    beam((xx,yy,z),(xx+dx1,yy+dy1,z+h),.0061,r.choice(reed),4)
                    cyl(xx+dx1,yy+dy1,z+h,.014,.105,bark,6)
    # Low grass fringe, clumps where the ground plate meets water.
    for j in range(1280):
        x=r.uniform(-257,-216);y=r.uniform(286.,323.)
        z=through(x,y,'grass')
        if z is None or z>street()['pond']+.552:continue
        for l in range(5):
            u=r.uniform(-.12,.12);v=r.uniform(-.13,.133)
            face([(x+u,y+v,z-.054),(x+u+.014,y+v+.005,z-.05),(x+u*1.35,y+v*1.35,z+r.uniform(.051,.278))],r.choice(reed))
    print('Shrub plots',len(gardens()['shrubs']),flush=True)

def hedge_piece(a,b,width,h,r,lush=True,tip=branch):
    x,y,z=a;X,Y,Z=b;w=hypot(X-x,Y-y)
    if w<.068:return
    with frame(x,y,0,atan2(Y-y,X-x)):
        # Core in shade; folded leaves sit in a strip lit from above.
        pts=[]
        for t,g in ((-.021,z),(w+.021,Z)):
            for dy,c in [(-.316,-.131),(-.369,.602),(-.294,.805),(.238,.837),(.346,.656),(.321,-.126)]:
                pts.append((t,width*dy,g+c*h))
        if tip==branch:
            mesh(pts,[tuple(range(6)),tuple(range(11,5,-1))]+[(i,i+6,(i+1)%6+6,(i+1)%6)for i in range(6)],leaves[4])
        else:
            # Discrete shoots instead of the planar core on small-leaf
            # banks. The added leaders connect them to the soil below.
            t=Random(round((x+y)*819))
            for u in np.arange(.037,w,.134):
                l=z+(Z-z)*u/w
                dy=t.uniform(-.16,.16);rise=h*t.uniform(.74,1.13)
                beam((u,0,l-.147),(u,dy,l+rise),.006,bark,4,.002)
                tip(u,dy,l+rise,t,leaves[1:6],t.uniform(.89,1.221))
                tip(u,.41*dy,l+.51*rise,t,leaves[1:6],1.18)
        n=max(1,round(w*(4.5 if lush else 2.95)))
        for j in range(n):
            u=(j+r.random())/n
            a0=u*w;z0=z+(Z-z)*u
            b0=r.uniform(-.376,.376)
            tip(a0,b0*width,z0+h*.875,r,leaves[:6],r.uniform(.831,1.414))
            if lush:
                for side in (-1,1):
                    for row in range(1+int(h/.348)):
                        level=(row+r.random())/(1+int(h/.348))
                        tip(a0+r.uniform(-.12,.12),side*width*r.uniform(.335,.476),z0+level*h*.876,r,leaves[1:7],r.uniform(1.06,1.59))
def masonry():
    r=Random(38290)
    import walk_wall,tank_axis
    fort_stones=Random(823247)
    replaced={1156160852,1156160859,1156160860,1160637735,1160637739,1160637742,1177096447,1177096448,1177096402,1177096403,1177096404,1177096405,1160637737}
    for i,kind,h,fence,pts in gardens()['walls']:
        if i in (1154644486,1154629925):continue
        fort=i==103009757
        is_fence=kind=='fence'
        rail=kind=='retaining_wall' and i not in (1156113852,1156113853,1154644530,1177096431)
        setgroup(GARDEN,('Royal Fort / ' if fort else '')+str(i)+'  ·  '+kind)
        stone=r.choice(split if fort or i in (1156160858,1156160845,1156325186,1156325175,1160637737) else limestone)
        if i in replaced or i in (1156113852,1156113853,1156113854):continue
        if i in tank_axis.RAILS:continue
        if fort and pts[0][0]>-176.103 and pts[0][1]<352.:continue
        width=.428 if fort else .259 if is_fence else .352 if rail else .312
        joints=[]
        previous=0.
        for j,(x,y) in enumerate(pts):
            a,b=pts[max(j-1,0)];c,d=pts[min(j+1,len(pts)-1)]
            norm=hypot(c-a,d-b)
            dx,dy=(d-b)/max(.01,norm),(a-c)/max(.01,norm)
            sides=[floor_z(x+t*dx,y+t*dy)for t in (-.5,0,.5)]
            avg=sides[1]
            base=min(sides)-.438
            if fort:
                # The roadside wall holds back the garden rather than behaving
                # as the outward face of a building in the same parcel.
                top=avg+(1.932 if y<359 else 1.206 if y<402 else .831)
                if walk_wall.frontage(x,y):top=walk_wall.sound(x,y,dx,dy)
            elif is_fence:top=max(sides)+.115
            elif kind=='retaining_wall':top=max(sides)+max(.073,h*.328)
            else:top=avg+h
            joints.append([x,y,base,top])
        for k,(p,q) in enumerate(zip(joints,joints[1:])):
            w=dist(p[:2],q[:2])
            if w<.021:continue
            x,y,z,t=p;X,Y,Z,T=q
            if i==1156160858 and k not in (2,3,4):continue  # oat_boundary
            if fort and x<-277.5 and y>329.14:continue  # lodge_walls
            if fort and walk_wall.frontage((x+X)/2,(y+Y)/2):
                # Let the final two planar lengths run through to the new
                # garden opening with the same broken bed as its far side.
                if -187.332<x<-176.103 and 294.25<y<302.18:continue
                walk_wall.length(p,q,fort_stones)
                continue
            if kind=='hedge':
                hedge_piece((x,y,z+.364),(X,Y,Z+.364),.814,1.58,r,False)
                continue
            wall_run(p,q,width,stone,coping,.103)
            if is_fence or rail:
                height=min(1.36,max(.885,h)) if is_fence else .871
                if fence=='chain_link' or i==445249017:
                    for h0 in (.225,.628,1.074):beam((x,y,t+h0),(X,Y,T+h0),.018,zinc,6)
                else:guard((x,y,t+.071),(X,Y,T+.071),height,.014,.17)
                if k%2==0:
                    cyl(x,y,t+.588,.042,1.132,iron,8)
                    cyl(x,y,t+1.152,.057,.051,strap,8)
            if fort:
                if y<346 or y>398 or sin(x*.35)>0:
                    hedge_piece((x,y,t+.098),(X,Y,T+.098),.512,.339+.15*cos(y*.069),r,y<351)
                if k%5==0:
                    box(x,y,(z+t)*.5,.52,.51,t-z+.08,stone,atan2(Y-y,X-x))
                    box(x,y,t+.118,.596,.55,.207,coping,atan2(Y-y,X-x))
            elif i in (1156160858,1156160845,1154644524,1154644525) and k%6==1:
                box(x,y,(z+t)*.5,.495,.392,t-z+.09,stone)
                box(x,y,t+.137,.565,.515,.179,coping)
    # Bristol Grammar hedge, using the public road axis and leaving the
    # entrances open. Piers, ashlar plinth and top grade vary with the hill.
    setgroup(GARDEN,'University Road / boundary and clipped hedge')
    from north_mark import Course
    path=Course([4315794])
    for sign,segments in [(-1,[(6,41),(49,63),(69,88),(100,118),(124,147)]),(1,[(75,99),(106,132)])]:
        for s,e in segments:
            run=[]
            for j,u in enumerate(np.linspace(s,e,ceil((e-s)/1.03)+1)):
                x,y,_=path.world((u,sign*6.762))
                if road(x,y):run=[];continue
                z=floor_z(x,y)
                top=z+(.696 if sign<0 else .473)
                q=(x,y,z-.884,top)
                if run:
                    p=run[-1]
                    wall_run(p,q,.394,split[3])
                    if sign<0:hedge_piece((*p[:2],p[3]+.044),(x,y,top+.044),1.106,1.467+.181*sin(u*.149),r)
                    else:guard((*p[:2],p[3]+.107),(x,y,top+.107),1.074,.015,.16)
                if j%6==0:
                    box(x,y,z+.239,.533,.521,1.026,split[4],path.yaw(u))
                    box(x,y,top+.176,.604,.592,.197,coping,path.yaw(u))
                run.append(q)
def staircases():
    """Individual treads, risers and handrail legs, not a texture on a slope."""
    r=Random(58829)
    cnt=0;treads=0
    from tyndall_steps import REPLACES
    from tank_axis import STAIRS
    for i,title,num,w,hrail,q in gardens()['steps']:
        if i in REPLACES or i in STAIRS or i in (1156113847,1156113856):continue
        if i==1160881608:continue  # custom flight, north_physics.entry
        pts=np.array(q,float)
        offset=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
        length=offset[-1]
        if length<.362:continue
        def station(s):
            x,y=(np.interp(s,offset,t)for t in pts.T)
            return float(x),float(y)
        origin=floor_z(*station(0));end=floor_z(*station(length))
        if abs(end-origin)<.104:continue
        if end<origin:
            pts=pts[::-1];offset=length-offset[::-1]
            origin,end=end,origin
        n=max(1,round((end-origin)/.169)) if not num else num
        n=max(1,min(n,ceil(length/.203)))
        if (end-origin)/n>.274:n=max(n,round((end-origin)/.188))
        if n>258:continue
        setgroup(GARDEN,str(i)+' · '+(title or 'Footpath')+'  /  steps')
        rail={}
        for j in range(n):
            a,b=j*length/n,(j+1)*length/n
            x,y=station(a);X,Y=station(b);u,v=X-x,Y-y;run=hypot(u,v)
            if run<.012:continue
            u/=run;v/=run
            z0=floor_z(x,y);z1=floor_z(X,Y)
            if road((x+X)/2,(y+Y)/2):continue
            plane=origin+(end-origin)*(j+1)/n
            z=max(z0,z1,.64*z1+.36*plane)+.038
            if z>z1+.368:z=max(z1+.183,z0+.062)
            d=max(z-z0,z-z1,.127)+.172
            with frame((x+X)/2,(y+Y)/2,z,atan2(Y-y,X-x)):
                box(0,0,-d*.5,run+.037,w,d,r.choice(flags))
                box(-run*.5-.014,0,-.031,.058,w+.032,.068,coping)
                if j==0 or j==n-1:box(-run*.5+.045,0,.003,.068,w-.035,.009,brass)
            treads+=1
            if hrail:
                for sign in (-1,1):
                    if j%max(1,round(1.254*n/length))!=0 and j!=n-1:continue
                    xx=x+v*(w*.5-.068)*sign;yy=y-u*(w*.5-.068)*sign
                    foot=floor_z(xx,yy)
                    head=max(z+.878,foot+.684)
                    if head>z+1.62 or abs(foot-z)>1.836:continue
                    cyl(xx,yy,(head+min(z,foot)-.135)*.5,.0251,head-min(z,foot)+.16,iron,7)
                    if sign in rail:
                        p0=rail[sign]
                        beam(p0,(xx,yy,head),.035,iron,7)
                        beam((p0[0],p0[1],p0[2]-.337),(xx,yy,head-.337),.018,iron,6)
                    rail[sign]=(xx,yy,head)
        cnt+=1
    print('Hill paths with risers',cnt,treads,flush=True)
def build():
    import lodge_iron,lodge_walls,lodge_plant
    lodge_iron.build()
    lodge_walls.build()
    lodge_plant.build()
    import oat_boundary,oat_court,oat_parking,oat_plant
    oat_boundary.build()
    oat_court.build()
    oat_parking.build()
    oat_plant.build()
    masonry()
    staircases()
    planting()
