"""Park Street, even side. September 2025 reference from the street.
The party line at 28 follows 30, closing a 2 m interruption in the footprint data.
Shop interiors, merchandise and individual signs are original approximations.
"""
from kit import *
from math import *
import terrace as t
import corner

NUMBERS={190054088:26,296347556:28,190054090:30,190054091:32,190054092:34,190054093:36,190054095:38}
# name, fascia, joinery, letters, face
SIGNS={
    26:('Chai Thai','272729','E59C65','FFF5E1','Roman'),
    28:('DIAMOND KEBAB','C7C6BF','526B79','BB2422','Sans'),
    30:('HOMEWARES STORE','CD1F1E','AA2625','FAF6ED','Sans'),
    32:('The Juke Box','191C1E','242727','DDD1B2','Roman'),
    34:('RENGEN LETTINGS','134589','213D62','F3F4F1','Light'),
    36:('Hobgoblin Music','1B418E','183D85','E7B64F','Carved'),
    38:('nomad','CFD0CA','ADB0B0','141819','Sans')}
_original=getattr(corner,'_base_replace',corner.replace)
def build():
    row=t.TERRACE[296347556]
    up=t.TERRACE[190054090][-1]
    p=[up[1],row[-1][1],row[-1][2],up[2]]
    t.TERRACE[296347556]=(row[0],row[1],'Diamond Kebab',*row[3:5],p)
    corner._base_replace=_original
    corner.replace=replace

def front(w,b,h,r,m,num):
    # The reveal is built up from solid side pieces and a sill, with the
    # glass recessed by 14 cm. An occasional half-lowered blind sits behind it.
    import park_sash
    m=park_sash.front_wall(num,m,h)
    d=w/3
    ww=1.111 if num!=38 else 1.061
    lights=[(b,b+.654,7.165,7.848),(7.848,8.477,10.485,h)]
    if num in (32,34):
        lights=[(b,4.548 if num==32 else 4.815,6.736 if num==32 else 6.938,7.712),
                (7.712,8.352 if num==32 else 8.441,10.169,h)]
    for base,bottom,top,end in lights:
        for j in range(4):
            wid=(d-ww)*(.5 if j in (0,3) else 1)
            x=j*d+(wid/2 if j==0 else -wid/2 if j==3 else 0)
            box(x,-.064,(base+end)*.5,wid,.156,end-base,m)
        for j in range(3):
            x=(j+.5)*d
            for lo,hi in ((base,bottom),(top,end)):
                box(x,-.064,(lo+hi)*.5,ww,.156,hi-lo,m)
            t.sash(x,bottom,ww,top-bottom,r,t.WHITE,rows=1 if num in (36,38) else 3,
                   lower_lights=3 if num==32 and base==b else 2)
            # Edges of the aperture are cut directly into the wall.
    for z,y,hh,depth,c in [(h-.193,-.122,.137,.224,m),(h-.095,-.163,.077,.327,t.SILL),(h-.032,-.186,.053,.392,t.SOOT)]:
        box(w/2,y,z,w,depth,hh,c)
    if num in (32,34):
        from park_trade import lower_east
        lower_east(w,b,h,num)
    # Rainwater hopper, collars and short mitred bend at shop level.
    xx=.131
    for a,v in ((-.52,b-.373),(b-.373,b+.19),(b+.19,h-.521)):
        low=-.524 if a<=b-.372 else -.228
        high=-.228 if v>b else -.524
        beam((xx,low,a),(xx,high,v),.056,t.IRON,9)
    cyl(xx,-.232,h-.396,.098,.256,t.IRON,9,.171)
    beam((xx,-.232,h-.29),(xx,-.233,h),.074,t.IRON)
    for k in range(6):
        y=-.524 if k<2 else -.228
        z=.625+k*1.943
        cyl(xx,y,z,.074,.082,t.IRON,10)
        box(xx,y+.067,z,.125,.151,.054,t.COPPER)

def guitar(x,y,z,r):
    oak=r.choice((t.WOOD,t.M('863726'),t.M('C78440'),t.IRON))
    for dz,a in ((0,.171),(.199,.139)):sphere(x,y,z+dz,a,.067,a,oak,13,6)
    box(x,y,z+.529,.054,.068,.731,t.WOOD)
    box(x,y-.043,z+.529,.046,.018,.731,t.INK)
    beam((x,y-.051,z+.145),(x,y-.081,z+.145),.063,t.INK,16)
    box(x,y-.077,z-.029,.109,.019,.024,t.IVORY)
    box(x,y,z+.931,.09,.058,.136,oak)
    for k in range(3):box(x,y,z+.89+.045*k,.124,.027,.013,t.LEAD)
    for k in range(8):box(x,y-.055,z+.322+.056*k,.056,.008,.008,t.BRASS)
    for k in (-1,1):box(x+k*.013,y-.081,z+.452,.003,.005,.943,t.IVORY)

def showroom(w,b,num,r,c):
    # Shadowed recess, back shelf, ceiling, fittings and returns.
    wall=t.M('866749','render') if num in (26,28,36) else t.M('7D7B74','render')
    shoplight(w/2,.153,b-1.146,w*.829,w*({36:10.3,28:6.9,30:7.8,32:2.64,34:4.3}.get(num,5.6)),
              (1,.713,.442) if num in (26,28,32,36) else (.938,.938,.912),.175)
    box(w/2,1.385,1.563,w,.178,3.585,wall)
    box(w/2,.684,b-.728,w,1.458,.176,t.SOOT)
    box(w/2,.644,-.105,w,1.502,.223,t.KERB)
    for x in (.142,w-.142):box(x,.654,1.472,.288,1.423,4.225,wall)
    for k in range(3):
        x=w*(.189+k*.31)
        beam((x,.674,2.665),(x,.674,b-.636),.016,t.IRON,6)
        cyl(x,.674,2.639,.184,.227,t.BRASS,12,.061)
        cyl(x,.674,2.51,.142,.051,t.FIRE,12)
    if num==36:
        for k in range(8):
            x=w*(.284+k*.061)
            guitar(x,.347,.974+r.random()*.299,r)
            beam((x,.347,1.972),(x,.347,2.782),.01,t.IRON,5)
            if k%3:
                t.panel(x,.227,.889,.121,.073,t.IVORY)
                box(x,.223,.901,.076,.008,.018,t.SOOT)
        box(w*.555,.547,.762,w*.751,.635,.109,t.WOOD)
    if num in (30,32,38):
        for j in range(3):
            z=.641+j*.479
            box(w/2,1.021,z,w-.41,.454,.059,t.WOOD)
            for k in range(15):
                x=.614+k*(w-1.199)/14
                hh=r.uniform(.19,.391)
                m=r.choice(t.STOCK)
                if num==32:
                    cyl(x,.834,z+.154,.051,.267,m,8)
                    cyl(x,.834,z+.313,.026,.123,m,8)
                else:
                    box(x,.896,z+hh/2,.332,.273,hh,m)
                    t.panel(x,.755,z+hh*.63,.206,.061,t.IVORY)
    if num in (26,28):
        for k in range(3):
            x=1.374+k*1.915
            t.panel(x,1.263,1.89,1.677,.923,t.INK)
            for j in range(7):
                t.panel(x,1.254,2.188-j*.098,r.uniform(.914,1.491),.021,t.IVORY)
            with frame(x,.66,0):t.display(0,1.611,2.717,r,'restaurant','')
    if num==34:
        for k in range(3):
            x=w*.681+k*.872
            beam((x,.063,.495),(x,.063,2.821),.009,t.LEAD,5)
            for j in range(3):
                z=.912+j*.672
                box(x,.052,z,.594,.046,.479,t.WHITE)
                t.panel(x,.025,z+.039,.531,.271,r.choice(t.STOCK))
                for l in range(2):t.panel(x,.019,z-.139-l*.032,.417,.009,t.INK)

def bins(w,slope):
    for k in range(5):
        x=w*(.413+k*.112)
        base=(.5*w-x)*slope+.069
        c=(t.INK,t.LEAD,t.M('266364'),t.IVORY,t.IRON)[k]
        cyl(x,-.927,base+.328,.194,.645,c,13,.265)
        cyl(x,-.927,base+.699,.282,.099,c,13)
        cyl(x,-.927,base+.768,.254,.074,c,13,.165)
        box(x,-.927,base+.824,.193,.063,.049,t.IRON)
        t.panel(x,-1.184,base+.534,.145,.081,t.IVORY)


def store(w,b,r,num,slope):
    word,band,frame_col,letter,font=SIGNS[num]
    band=t.M(band); c=t.M(frame_col); gold=t.M(letter)
    edge=b-.903
    showroom(w,b,num,r,c)
    import shopcraft
    if shopcraft.special(w,b,num,r,slope):return
    shopcraft.supplement(w,b,num,r,slope)
    box(w/2,-.142,b-.45,w,.568,.912,band)
    for z,depth,h,m in ((b-.071,.507,.112,c),(b-.013,.54,.035,t.LEAD),(edge+.041,.473,.051,c)):
        box(w/2,-depth/2,z,w,depth,h,m)
    if num==26:
        cx=w*.27;cz=b-.349
        for k in range(5):
            a=k*(2*pi/5)+pi*.5
            x=cx+.146*cos(a); z=cz+.146*sin(a)
            beam((cx,-.46,cz),(x,-.46,z),.032,gold,7,.09)
    if num==36:
        # Blue fascia surrounding a warm gold recessed panel.
        box(w*.5,-.451,b-.452,w*.861,.052,.68,gold)
        gold=c
    label(word,w*(.561 if num==26 else .54 if num==30 else .5),-.489,b-(.345 if num==26 else .439),.576 if num==26 else .726 if num not in (30,34) else .617,gold,max_width=w*(.516 if num==26 else .741 if num==30 else .819),font=font)
    for dx in (.207,w-.143):
        box(dx,-.193,1.386,.298,.476,3.976,c)
        box(dx,-.207,.099,.355,.499,.578,t.IRON)
        box(dx,-.223,edge-.117,.375,.499,.221,c)
    doorleft=num in (28,30,36,38)
    doorx=1.028 if doorleft else w-.976
    sill=(w*.5-doorx)*slope+.041
    doorw=1.274
    glass=t.M('89A49F','clear')
    for x in (doorx-doorw*.5,doorx+doorw*.5):
        box(x,-.117,1.351,.119,.563,3.971,c)
        box(x,.491,1.564,.089,.792,3.307,c)
    box(doorx,.254,sill-.29,doorw,.867,.576,t.KERB)
    box(doorx,.143,sill-.031,doorw,1.193,.077,t.SILL)
    for k in [-1,1]:
        box(doorx+k*.507,.112,sill+1.081,.093,.152,2.184,c)
        box(doorx+k*.507,-.081,sill+.134,.155,.241,.234,c)
    box(doorx,.113,sill+.314,1.047,.194,.613,c)
    box(doorx,.003,sill+.313,.836,.052,.414,band)
    box(doorx,.109,sill+2.162,1.046,.191,.098,c)
    t.panel(doorx,.111,sill+1.369,.984,1.598,glass)
    box(doorx-.377,-.074,sill+1.117,.046,.071,.459,t.BRASS)
    for height in (.921,1.306):
        beam((doorx-.377,-.084,sill+height),(doorx-.377,.117,sill+height),.016,t.BRASS)
    t.panel(doorx,.922,sill+1.187,1.081,2.449,t.DEEP)
    box(doorx,-.169,sill+2.287,doorw,.394,.128,c)
    daylight=edge-sill-2.356
    t.panel(doorx,.012,sill+2.34+daylight/2,doorw,daylight,t.GLAZES[3])
    if num==36:
        t.arch(doorx,-.381,sill+2.271,.465,.543,.106,c,15,.272,False)
        for k in range(1,6):
            a=pi*k/6
            beam((doorx,-.194,sill+2.304),(doorx+.48*cos(a),-.194,sill+2.284+.447*sin(a)),.018,t.IVORY,6)
    else:
        label(str(num),doorx,-.224,sill+2.348+daylight*.47,.248,t.WHITE,font='Sans')
    a=doorx+.717 if doorleft else .343
    u=w-.288 if doorleft else doorx-.717
    if num==32:a=2.464
    width=u-a
    x=(a+u)/2
    box(x,-.104,-.009,width,.469,1.092,c)
    box(x,-.153,.549,width,.598,.085,t.LEAD)
    box(x,-.137,2.519,width,.449,.081,c)
    t.panel(x,.014,(edge+2.519)/2,width,edge-2.519,t.GLAZES[2])
    if num==32:
        box(a+width*.5,-.288,edge-.416,width,.198,.123,c)
        for j in range(1,12):box(a+width*j/12,-.267,edge-.201,.046,.107,.374,c)
    count=3 if num in (30,32,36) else 4
    for j in range(count+1):
        sx=a+width*j/count
        box(sx,-.214,edge*.5,.059,.239,edge,c)
        if j==count:continue
        sw=width/count
        xx=sx+sw/2
        t.panel(xx,-.124,1.519,sw-.018,1.982,glass)
        box(xx,-.342,.237,sw-.138,.061,.304,band)
        if num==36:
            t.arch(xx,-.373,2.348,.493,sw*.415,.083,c,13,.211,False)
            for k in (-1,1):box(xx+k*.449*sw,-.267,1.495,.086,.224,1.811,c)
            box(xx,-.255,1.591,.038,.049,2.048,c)
            for z in (1.217,1.902):box(xx,-.255,z,sw-.104,.058,.033,c)
        else:
            box(xx,-.243,edge-.267,.045,.127,.512,c)
    if num==30:
        t.awning(w/2,w-.581,edge-.01,t.M('C92424','fabric'),'HOMEWARES STORE',t.WHITE)
        # Merchandise is modelled from the street survey in shopcraft.
    if num==36:
        x=w-.733
        beam((x,-.293,b-.032),(x,-1.431,b-.032),.029,t.IRON,8)
        for y in (-.706,-1.246):
            beam((x,y,b-.044),(x,y,b-.338),.016,t.IRON,6)
        box(x,-.977,b-.557,.133,.867,.583,band)
        for s in (-1,1):
            with frame(x,-.977,b-.557,s*pi*.5):
                for k,txt in enumerate(('MUSIC','SHOP')):
                    label(txt,0,-.084,.117-k*.231,.24,t.WHITE,max_width=.722,font='Narrow')

def replace(i,p,z,mini,h,r,occupied):
    if i not in NUMBERS:return _original(i,p,z,mini,h,r,occupied)
    num=NUMBERS[i]
    (x,y),(u,v)=p[:2]
    w=hypot(u-x,v-y)
    a=atan2(v-y,u-x)
    m=t.M('E8E5DA' if num==30 else 'F0EBDE','render') if num in (30,32) else t.M({26:'C2AF8E',28:'CBB798',34:'B8A583',36:'C6B292',38:'C3AE8B'}[num],'stone')
    h=11.894 if num!=38 else 10.822
    b=3.963 if num!=36 else 4.075
    depth=t.inscribed(p)
    slope=(roadheight(x,y)-roadheight(u,v))/w
    high=next(q['ridge'] for q in city['buildings'] if q['id']==i)-z
    with frame(x,y,z,a):
        pp=t.local_coords(p)
        front_wall=[(1.393*pp[-1][0]/pp[-1][1],1.393),(w+1.393*(pp[2][0]-w)/pp[2][1],1.393)]
        prism(front_wall+pp[2:],mini-z,b,m)
        if num==38:
            from chambers import cut
            depth=7.42
            prism(cut(pp,depth,True),b,h,m)
            low=cut(pp,depth)
            prism(low,b-.02,28.18-z,t.LEAD)
            for x0 in (.16,w-.16):
                box(x0,9.368,28.278-z,.237,3.86,.31,t.SILL)
            with frame(w,depth,0,pi):
                for x0 in [w*.262,w*.679]:
                    for f in [4.761,7.909]:
                        t.sash(x0,f,1.13,1.887,r,t.IVORY,rows=1)
                box(w/2,-.117,h-.099,w,.265,.158,t.SOOT)
            for k in range(2):
                box(1.158+3.161*k,9.41,28.352-z,1.417,1.127,.329,t.LEAD)
                box(1.158+3.161*k,9.41,28.531-z,1.319,1.065,.047,r.choice(t.GLAZES))
            high=36.62-z
        else:prism(pp,b,h,m)
        front(w,b,h,r,m,num)
        store(w,b,r,num,slope)
        t.roof(w,depth,h,max(1.342,high-h),r,m,i,True)
    for (x,y),(u,v) in zip(p[1:],p[2:]+p[:1]):
        if num==38 and (u,v)==tuple(p[0]):continue
        alpha=atan2(v-y,u-x)
        if occupied((x+u)/2+.315*sin(alpha),(y+v)/2-.315*cos(alpha),i):continue
        with frame(x,y,z,alpha):
            t.sidewall(hypot(u-x,v-y),28.20-z if num==38 else h,r,m,0,base=max(-4.32,min(0.,ground((x+u)/2,(y+v)/2)-z)))
    return True
