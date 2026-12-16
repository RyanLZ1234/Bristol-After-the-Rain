"""North campus street architecture. Real reveals before surface treatment.
All numbers in AOD. Individual elevations use x along the surveyed wall,
-y looking out. The stepped sill, return and wall use one rough opening.
"""
from north_fabric import *
precast=colours('Tyndall / exposed concrete','A39F93 A49E94 A8A194 A5A095 A19B8E 9D998C','concrete')
wet=colours('Tyndall / wet edge','726F64 848073 8C8678 968F80 8A8273 807971','stone.soiled')
runoff=colours('Tyndall / dark joints','534F48 665F54 69635A 757067 635F55','concrete')
stainless=m('Tyndall / satin metal','9F9F99','metal')
silicate=colours('Tyndall / Portland','C5B495 BFAA8A BCAA8B CAB899 C8B495 BEAA90','stone.bath')
midnight=m('Tyndall / gasket','272A2C','iron')
matt=m('Tyndall / reflective fascia','4A5056','paint')
copper=colours('Tyndall / chocolate bronze','67504B 634D49 604B45 604C49 67524E','metal')
chase=colours('Tyndall / warm anodised','736457 685C4E 6D5E50 60534A','metal')
pale=colours('Tyndall / titanium','C3C6C5 C5C7C4 C5C8C8 C7C8C7 BEC1BF C4C4C1','metal')
fibre=colours('Tyndall / reconstituted stone','BCBCB6 B9B8B2 C1C0B9 B8B9B1 C0BEB6','concrete')
red=colours('Tyndall / red brick','995848 9D5544 955044 935244 945743 965643','brick.school')
tile=colours('Tyndall / ceramic','A65D4D B16955 AA6354 AF6859 AC6554','tile.clay')
pewter=m('Tyndall / mullion','6F706C','metal')
cavity=m('Tyndall / soffit','514E4C','concrete')
def runnels(r,x,y,z,width,height,tones=wet,n=5):
    """Spurs of wash below one joint. Grain and length share a source."""
    for j in range(n):
        w=width*r.uniform(.058,.32);h=height*r.uniform(.21,1.)
        q=x+r.uniform(-.38,.38)*width
        drift=r.uniform(-.071,.071)*w
        yy=y-.00081*j
        rim=[(q+drift*t,yy,z-h*t)for t in (0,.27,.59,.93)]
        right=[(q+w*r.uniform(.63,1.02)*(1-t*.963)+drift*t,yy,z-h*t)for t in (1,.86,.38,0)]
        face(rim+right,r.choice(tones))
def cassette(a,b,z,e,r,tones,dx=1.056,dz=.554,y=0.,joint=.012,stagger=True):
    if b-a<.036 or e-z<.036:return
    skin(a,b,z,e,runoff[2],y+.018)
    rows=max(1,round((e-z)/dz))
    n=max(1,round((b-a)/dx));width=(b-a)/n
    for k in range(rows):
        l=z+(e-z)*k/rows;h=(e-z)/rows
        shift=.5 if stagger and k%2 else 0.
        for j in range(n+bool(shift)):
            x=max(a,a+(j-shift)*width);X=min(b,a+(j+1-shift)*width)
            if X-x<joint:continue
            bar((x+X)*.5,y+.024+r.uniform(-.003,.003),l+h*.5,X-x-joint,.052,h-joint,r.choice(tones))
def framed(a,b,z,h,r,cols=3,frame_mat=zincdark,reveal=.152,panel=None,belts=(.77,),sill=True,metal=lead,masonry=deco,vent=False,door=False,weight=.059):
    """Continuous pierced band with separate jamb channels and sub-sills."""
    w=b-a;c=(a+b)*.5
    if w<.084 or h<.07:return
    y=reveal
    recess(c,w,z,z+h,y,masonry,void)
    pitch=w/cols
    for j in range(cols):
        mid=a+(j+.5)*pitch
        colour=r.choice(pane) if panel is None else panel
        skin(mid-pitch/2+.008,mid+pitch/2-.008,z+.016,z+h-.013,colour,y-.016)
        if door and j in ((cols-1)//2,cols//2):
            side=mid+(.5*pitch-.099)*(1 if j<cols*.5 else -1)
            bar(mid,y-.076,z+.09,pitch-.083,.072,.149,metal)
            for dz in (.68,1.28):beam((side,y-.076,z+dz),(side,y-.197,z+dz),.013,chrome)
            beam((side,y-.197,z+.655),(side,y-.197,z+1.305),.016,chrome)
    for j in range(cols+1):
        x=a+j*pitch
        bar(x,y-.062,z+.5*h,weight*(1.232 if j in (0,cols)else 1.),.099,h+.02,frame_mat)
    for v in (0.,*belts,1.):
        bar(c,y-.059,z+v*h,w+.014,.09,weight,frame_mat)
    if vent:
        for zz in np.arange(z+h*.801,z+h-.028,.041):
            bar(c,y-.097,zz,w-.055,.049,.029,stainless)
    if sill:
        bar(c,-.016,z-.024,w+.075,.333,.074,metal)
        bar(c,-.173,z-.061,w+.091,.045,.042,metal)
def soffit(a,b,z,depth,panels,shade=lead,metal=zincdark,thick=.137):
    w=b-a;pitch=w/panels
    box((a+b)*.5,-depth+.066,z,w+.111,.177,thick,metal)
    for j in range(panels):
        x=a+(j+.5)*pitch
        box(x,-depth/2,z+.029,pitch-.015,depth+.021,thick*.52,shade)
    for j in range(panels+1):box(a+j*pitch,-depth/2,z-.041,.064,depth+.056,thick,metal)
def line_rain(x,y,z,Z,r=.048):
    cyl(x,y,(z+Z)*.5,r,Z-z,zincdark)
    for h in np.arange(z+.35,Z,3.114):
        cyl(x,y,h,r*1.28,.061,lead)
        beam((x,y,h),(x,.045,h),.019,zincdark)
