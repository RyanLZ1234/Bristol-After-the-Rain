"""Late-season trees on the verge of College Green.
A separate, deterministic hierarchy of primary limbs and linked branchlets.
No cards, particle textures, or camera-facing geometry.
"""
from kit import *
import kit
from random import Random

GROUP='Canopy  |  College Green'
Z=Vector((0,0,1))
# Keyed to existing tree nodes. Locations rounded to the nearest millimetre
# in city.json; heights, spreads and seasonal density are artistic estimates.
PLOTS={(-155.787,-178.404):(12.69,5.82),(-149.710,-183.882):(13.92,6.347),
       (-144.002,-187.799):(14.17,6.592),(-128.066,-200.209):(14.732,7.911),
       (-123.24,-203.229):(12.33,5.48),(-115.751,-208.573):(10.11,4.619),
       (-311.433,-30.89):(18.731,5.467),(-321.436,-39.016):(18.454,5.917)}
def unit(phi):
    return Vector((cos(phi),sin(phi),0))
def leaves(idx):
    R=Random(6357+idx*761);U=R.uniform
    key=(GROUP,'Spray   /   %02d'%idx)
    setgroup(*key)
    twig=mat('Crown • thin shoot','635134','bark')
    pigments=['364828','44542A','53602A','59602B','666E30','70782F','777135','815F2E','965C2D'] if idx<4 else ['254525','314E27','4D5B2A','475B24','606135','565B25','8C7730']
    colours=[mat('Late September • '+p,p,'leaf') for p in pigments]
    vs=[];fs=[];ms=[]
    def leaf(p,phi,scale,hang):
        u=unit(phi);a=u.cross(Z)
        f=(u-Z*hang).normalized()*scale
        w=(a*U(.7,1.23)+Z*U(-.51,.51))*.427*scale
        rib=p+f*.502+Z*scale*.086
        k=len(vs)
        vs.extend([tuple(v) for v in [p,p+f*.282-w*.858,p+f*.626-w,rib,
                         p+f-Z*scale*.082,p+f*.641+w,p+f*.309+w*.933]])
        fs.extend([(k,k+1,k+2,k+3),(k+3,k+2,k+4,k+5),(k,k+3,k+5,k+6)])
        ms.extend([R.choice(colours)]*3)
    for j in range(19):
        phi=j*2.39996+U(-.463,.463)
        end=unit(phi)*U(.489,1.139)+Z*U(-.521,.714)
        if j==0:end=Z*.955
        half=end*.541+Z*U(.06,.236)
        beam((0,0,-.076),half,.0114,twig,5,.0076)
        beam(half,end,.0082,twig,5,.0034)
        for k in range(8):
            v=half.lerp(end,U(-.26,1.))
            az=phi+U(-1.796,1.796)
            q=v+unit(az)*U(.121,.38)+Z*U(-.216,.121)
            if k%2==0:beam(v,q,.0047,twig,4,.0014)
            for a in range(R.randint(6,10)):
                p=v.lerp(q,U(.097,1.056))
                leaf(p,az+2.39*a+U(-.553,.538),U(.097,.209),U(-.314,1.33))
    mesh(vs,fs,ms)
    ob=kit.commit(key)
    return ob,ob.location.copy()
def stand(poles):
    if not poles:return
    samples=[leaves(i) for i in range(7)];used=[0]*len(samples)
    bark=mat('Crown • rain-black bark','514642','bark')
    scar=mat('Crown • old saw cuts','908166','bark')
    poles=sorted(poles,key=lambda p:p[0]<-302)
    for n,pole in enumerate(poles):
        x,y,z,ht,spread,*mode=pole
        plane=bool(mode)
        clipped=plane and mode[0]=='pollard'
        bark=mat('Great George / shedding plates','867E6B','bark.plane') if plane else mat('Crown • rain-black bark','514642','bark')
        trunk=[]
        R=Random(4085+round(x*357)^round(y*261));U=R.uniform
        key=(('Great George  |  London planes' if plane else GROUP),('Plane' if plane else 'Green')+'  /  %02d  •  limbs'%n)
        setgroup(*key)
        root=Vector((x,y,z-.083));stem=[root];thick=U(.161,.253)*ht/12
        if clipped:thick=U(.216,.282)*ht/13
        trunk.append(thick)
        for j in range(13):
            dz=(j+1)*ht*.061
            q=root+Z*dz+unit(1.242)*dz*.07+unit(U(0,tau))*U(.021,.11)
            k=thick*(1-.848*(j/12)**1.299)
            if plane:trunk.append(k)
            else:beam(stem[-1],q,k*(1.532 if not j else 1.157),bark,13,k)
            stem.append(q)
            if j<3:
                a=unit(U(0,tau))
                beam(q-a*k*.39,q+a*k*1.028+Z*.143,.057,bark,8,.079)
                beam(q+a*k+Z*.141,q+a*k*1.06+Z*.146,.069,scar)
        if plane:
            from plane_bark import bole
            bole(stem,trunk,root,Random(n*2934+956),bark)
        for j in range(0 if plane else 8):
            a=unit(2.39*j)
            beam(root+a*.705,root+Z*.404,.051,bark,7,thick*.68)
        def spray(p,angle,amt):
            if plane and mode[0]=="sapling":amt*=.373
            k=R.randrange(7);orig,pivot=samples[k]
            ob=orig if not used[k] else bpy.data.objects.new('Green %02d   /   spray'%n,orig.data)
            if used[k]:coll(GROUP).objects.link(ob)
            used[k]+=1
            ob.rotation_euler=(U(-.376,.47),U(-.313,.449),angle)
            ob.scale=(amt,amt*U(.803,1.124),amt*U(.895,1.116))
            ob.location=p+ob.rotation_euler.to_matrix()@Vector(tuple(a*b for a,b in zip(pivot,ob.scale)))
        def arm(j,az,span,tip):
            v=stem[j]
            end=root+unit(az)*span+Z*tip
            mid=v.lerp(end,.468)+Z*U(.153,.564)+unit(az+1.57)*U(-.32,.32)
            base=U(.081,.129)*ht/13.
            beam(v,mid,base,bark,10,.626*base)
            beam(mid,end,base*.694,bark,8,.022)
            for k in range(5):
                side=1 if k%2 else -1
                q=mid.lerp(end,.226*k-.119)
                a=az+side*U(.575,1.813)
                m=q+unit(a)*U(.536,1.416)+Z*U(-.792,1.485)
                beam(q,m,.038,bark,6,.008)
                spray(m,a,U(.86,1.349))
            spray(end,az,U(1.23,1.643))
        for j in range(20):
            f=j/19;az=2.39996*j+n*.71+U(-.268,.268)
            span=spread*U(.63,.933)*(1.-.472*f*f)
            h=ht*(.352+.587*f)+U(-.622,.573)
            if plane and mode[0]=='sapling':
                h=max(4.8,ht*(.57+.401*f)+U(-.389,.42))
                arm(6+round(6*f),az,span*.778,h)
            elif plane and mode[0]=='avenue':
                h=max(7.28,ht*(.436+.479*f)+U(-.641,.737))
                arm(4+round(8*f),az,span,h)
            elif clipped:
                h=max(9.66+U(-.361,.419),ht*(.528+.404*f)+U(-.673,.692))
                # Raise the first load-bearing bough and leave a clear
                # sight line at the footway, including the lower shoots.
                arm(5+round(7*f),az,span,h)
            else:arm(3+round(9*f),az,span,h)
        # One asymmetrical group on the edge of the green, above the pavement.
        if abs(x+128.066)<.03:
            for d,t,h in [(.475,6.216,7.947),(.771,6.233,7.308),(.942,6.785,9.49)]:
                arm(5,d,t,h)
        if abs(x+144.002)<.03:
            for d,t,h in [(.746,9.805,13.472),(.947,9.319,12.441),(.499,10.229,13.312)]:
                arm(8,d,t,h)
        if abs(x+149.710)<.03:
            arm(9,.936,9.538,14.109)
        kit.commit(key)
    print('Green avenue',len(poles),'trunks,',sum(used),'linked sprays',flush=True)
