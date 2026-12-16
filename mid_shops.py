"""The second flight of the east terrace. Standing displays and folded doors."""
from kit import *
import terrace as t,shopcraft as sc
from midstreet import opening,rack
from random import Random
N=sc.INK;W=t.IVORY;WHITE=t.M('E8E6DB'); RED=t.M('BF302D'); V=t.M('193B38')
PAL={44:('antix','222329','17181B','E7E7DE','Italic'),
     46:('all in one','D9D3BF','62B4B5','BE3835','Sans'),
     48:('TASTE OF NAPOLI','473F39','303439','EBDEC6','Narrow'),
     50:('Mrs Potts','57585E','28262A','BCA567','Brush'),
     52:('168  ORIENTAL  MARKET','D33024','92201C','FFE291','Sans'),
     54:('socktopus','73B2D1','1E383C','171C24','Brush'),
     56:('G A T H E R','303535','425B4A','F2ECE7','Sans'),
     58:('O-BBQ','AFACA6','47484B','AC1A15','Sans'),
     60:('LAST  BOOKSHOP','DE5838','D85531','FCEEDD','Narrow'),
     62:('URBAN CREATION','2F3132','343336','BFBBAE','Sans'),
     64:('MARQUEE','E3DED6','212422','212422','Sans'),
     55:('R E I N A  |  B A R','282627','202128','EAE2D5','Light'),
     57:('Cooshti','212327','18191B','D4BC9B','Brush'),
     59:('Moltobuono!','B5AAA1','BCB2A4','533E33','Brush'),
     61:('RIP CURL','DDD5C7','282C2C','202225','Italic'),
     63:('stationery  WORLD','D2CDC7','CFCEBF','3A5185','Sans'),
     65:('audio T','241F20','30292A','E8E3DB','Light')}
def menu(x,y,z,tag,width=.653,height=.907):
    box(x,y,z,width,.05,height,N)
    label(tag,x,y-.037,z+.296,.148,sc.CREAM,font='Roman',max_width=width*.816)
    for j in range(7):
        t.panel(x-.064,y-.03,z+.13-j*.066,width*(.512+.111*(j%2)),.017,W)
        t.panel(x+width*.347,y-.03,z+.13-j*.066,.063,.017,W)

def canopy(w,x,z,d,m,logo,ink,fall=.426):
    R=atan2(fall,d);L=hypot(fall,d)
    with frame(x,-.437-d/2,z-fall/2,0,0,R):
        box(0,0,0,w,L,.041,m)
        for s in (-1,1):
            box(s*(w*.5-.052),0,-.041,.057,L,.053,t.LEAD)
        for j in range(1,round(w/.81)):
            box(w*(j/round(w/.81)-.5),0,.018,.021,L,.014,m)
    y=-.437-d
    beam((x-w/2,y,z-fall),(x+w/2,y,z-fall),.051,W)
    box(x,y,z-fall-.14,w,.052,.223,m)
    if logo:label(logo,x,y-.039,z-fall-.143,.172,ink,font='Sans',max_width=w*.846)
    for s in [-1,1]:
        a=x+s*(w*.5-.119);q=y+d*.37
        beam((a,-.393,z-.583),(a,q,z-fall-.064),.023,t.IRON,7)
        beam((a,q,z-fall-.064),(a,y,z-fall-.036),.023,t.IRON,7)
def herb(x,y,z,r,h=1):
    m=t.M('8B5B36','brick')
    cyl(x,y,z+.175*h,.136*h,.327*h,m,11,.207*h)
    cyl(x,y,z+.341*h,.219*h,.058*h,m,12)
    cyl(x,y,z+.353*h,.186*h,.035*h,t.SOOT,12)
    for k in range(16):
        p=k*2.39996
        a=(x,y,z+.369*h)
        b=(x+.172*h*cos(p),y+.17*h*sin(p),z+r.uniform(.626,.947)*h)
        beam(a,b,.008*h,V,5)
        for j in range(9):
            q=Vector(a).lerp(Vector(b),r.uniform(.246,1.057))
            e=Vector((cos(j*2.399),sin(j*2.399),r.uniform(-.883,.892)))*.155*h
            u=Vector((-e.y,e.x,r.uniform(-.04,.041)))*.226
            face([q,q+e*.594+u,q+e,q+e*.505-u],t.M(r.choice(['526A36','76934E','43542B','354832']),'leaf'))
def beer(x1,x2,r):
    for j in range(3):
        z=1.046+j*.431
        box((x1+x2)/2,1.969,z,x2-x1,.443,.049,t.WOOD)
        for k in range(15):
            x=x1+(k+.5)*(x2-x1)/15
            m=r.choice([t.M('324236'),t.M('653D29'),t.M('BF8E55'),t.M('425348')])
            cyl(x,1.768,z+.137,.065,.22,m,7)
            cyl(x,1.768,z+.291,.052,.115,m,7,.022)
            cyl(x,1.768,z+.358,.022,.041,t.BRASS,7)
            t.panel(x,1.701,z+.148,.079,.089,r.choice(t.STOCK+[W]))
    box((x1+x2)/2,.741,.577,x2-x1,.392,.904,t.M('745C4A'))
    box((x1+x2)/2,.741,1.079,x2-x1+.087,.611,.079,t.WOOD)
def railing(x,y,w,colour):
    for j in range(3):
        box(x,y,.177+j*.451,w,.057,.041,colour)
    for j in range(1+round(w/.131)):
        box(x-w/2+w*j/round(w/.131),y,.609,.018,.032,.881,colour)
    for k in (-1,0,1):box(x+w*k*.5,y,.515,.063,.061,1.108,colour)
def shelf(r,x,y,z,w,num):
    box(x,y,z,w,.32,.05,N)
    n=round(w/.169)
    for j in range(n):
        u=x-w/2+(j+.5)*w/n;h=r.uniform(.137,.297)
        c=r.choice(t.STOCK+[t.WHITE,t.IVORY,RED,V])
        if num==52 and j%3:
            cyl(u,y-.031,z+h/2+.024,.066,h,c,8)
            cyl(u,y-.031,z+h+.042,.046,.041,t.LEAD,8)
            t.panel(u,y-.11,z+h/2+.038,.081,.056,W)
        else:
            box(u,y-.031,z+h/2+.026,.151,.237,h,c)
            t.panel(u,y-.153,z+h*.592,.12,.033,N)
            t.panel(u,y-.154,z+h*.325,.083,.015,W)
def books(r,x,w,c,rows=3,display=None):
    for j in range(rows):
        z=.646+j*.35
        box(x,.332,z,w,.673,.061,c)
        n=round(w/.079)
        for k in range(n):
            u=x-w/2+w*(k+.5)/n
            col=r.choice(t.STOCK+[W,RED,t.M('2D4132'),t.M('423B57')])
            h=r.uniform(.188,.295)
            box(u,.298,z+h/2+.036,w/n-.006,.208,h,col)
            t.panel(u,.19,z+h*.86,w/n-.019,.021,W)
            if k%3==1:t.panel(u,.19,z+h*.375,w/n-.022,.013,t.BRASS)
        for u in (-w*.5,w*.5):box(x+u,.343,z+.194,.048,.575,.343,c)
    count=6 if display is None else display
    if display is not None:
        # The leaning display cards sit in a folded guide on the top shelf.
        box(x,.276,.626+rows*.35,w+.068,.58,.044,c)
        box(x,.033,.666+rows*.35,w+.046,.039,.057,c)
    for k in range(count):
        u=x-w*.41+k*w*.163 if display is None else x+w*((k+.5)/count-.5)
        with frame(u,.067 if display is None else .111,(.871 if display is None else .889)+rows*.35,0,0,-.185):
            box(0,0,-.088,.247,.048,.318,r.choice(t.STOCK))
            for j in range(3):t.panel(0,-.028,-j*.041,.182,.012,WHITE)
def streetcase(w,b,num,r):
    title,fc,cc,letters,font=PAL[num]
    fascia=t.M(fc);join=t.M(cc);fg=t.M(letters)
    h=sc.casing(w,b,join,fascia,.883)
    return h,join,fg,title,font
def fit(w,b,num,r,fall):
    if num in (61,63):
        from park_trade import window_shop
        return window_shop(w,b,num,r,fall)
    h,c,f,title,typ=streetcase(w,b,num,r)
    def legend(x,w,size=.554,y=-.449,z=b-.454):
        label(title,x,y,z,size,f,font=typ,max_width=w)
    if num in (44,46):
        off=1.491 if num==44 else 1.147
        if num==44:
            legend((w+off)*.5,3.352,.712)
            opening(.212,off,h,N,1,[0],.284)
            for k,ch in enumerate('GATSBYS'):label(ch,.47,-.353,2.573-k*.256,.244,WHITE,font='Sans')
            box(.71,-.492,b-.333,.971,.353,.647,t.M('7C2527'))
            opening(off+.127,w-.176,h,t.M('A47E53'),6,[2,3],.119,2.613)
            canopy(w-off-.12,(w+off)*.5,h+.027,.448,t.M('922329','fabric'),'antix     /     eat   drink   dance',W,.129)
            box((w+off)*.5,-.357,.115,w-off,.632,.127,t.SOOT)
        else:
            box(w/2,-.442,b-.39,w-.339,.077,.633,t.M('CBD2C9'))
            legend(w*.422,w*.452,.545,-.512)
            label('46',.552,-.522,b-.422,.414,t.LEAD,font='Sans')
            label('bar + restaurant',w-.943,-.512,b-.378,.188,f,font='Sans',max_width=1.471)
            opening(.202,off+.29,h,N,1,[0])
            label('KARWAN',.822,-.293,2.335,.174,W,font='Narrow',max_width=.81)
            opening(off+.311,w-.232,h,c,8,[0,1],.266,2.154)
            canopy(w-.511,w/2,h+.011,.955,t.M('5CA9A9','fabric'),'all in one',N,.316)
            railing(w*.667,-.72,w*.557,c)
        beer(off+.215,w-.283,r)
        return
    if num==48:
        legend(w*.629,w*.613,.611)
        sc.panel_door(1.018,-.191,.229,1.391,2.517,t.M('323840'))
        box(1.001,-.471,b-.434,1.665,.145,.834,t.M('30343A'))
        label('48',1.,-.555,b-.431,.601,t.IVORY,font='Sans')
        opening(1.978,w-.234,h,c,3,[0],.592,2.271)
        for k,word in enumerate(('PIZZA','GELATO','COFFEE')):
            label(word,2.832+1.662*k,-.288,2.635,.301,W,font='Italic',max_width=1.287)
        for j in range(3):shelf(r,5.287,.247,.649+.251*j,2.881,48)
        for k in range(5):
            z=.956+(.111 if k%2 else 0)
            box(3.917+k*.616,-.244,z,.53,.044,.37,W)
            t.panel(3.917+k*.616,-.269,z,.459,.278,r.choice(t.STOCK))
        sc.board(2.121,-1.08,(2.121-w/2)*fall-.012,.583,'COFFEE')
        for x in [4.528,5.998]:
            for d in [-.303,.303]:
                for dd in [-1.17,-.583]:
                    z=(x+d-w/2)*fall-.045
                    box(x+d,dd,(.859+z)/2,.032,.033,.859-z,N)
            box(x,-.877,.851,.716,.689,.035,t.WOOD)
    elif num==50:
        legend(w*.585,w*.597,.657)
        label('50',.868,-.479,b-.429,.504,t.BRASS,font='Roman')
        opening(.172,1.575,h,c,1,[0])
        opening(1.581,w-.232,h,c,4,[0],.582,2.461)
        canopy(w-1.73,w*.599,h+.041,1.237,t.M('B59389','fabric'),'Mrs Potts    •    Chocolate House',N)
        for k in range(5):
            x=2.978+k*.803
            cyl(x,.517,.719,.258,.074,t.LEAD,13)
            for j in range(3):cyl(x,.517,.826+j*.112,.219,.111,r.choice([t.M('60392C'),W,t.M('9D6857')]),13)
        railing(4.833,-.618,3.764,N)
    elif num==52:
        legend(w*.5,w*.817,.591)
        opening(.187,1.393,h,c,1,[0])
        opening(1.433,w-.19,h,c,5,[2],.338,2.53)
        # Folded in at the survey date. A narrow valance remains below the sign.
        canopy(w-.215,w*.5,h+.107,.287,t.M('D13B23','fabric'),'Oriental Market      •      Bristol',W,.096)
        for j in range(5):
            for x in [2.488,5.547]:shelf(r,x,.414,.414+j*.338,1.754,52)
        box(w-.793,-.245,1.155,1.042,.42,1.641,t.IRON)
        t.panel(w-.793,-.463,1.557,.705,.407,t.M('546263'))
        sc.board(2.273,-.974,(2.273-w/2)*fall-.016,.523,'MARKET')
        for x in (1.581,w-1.583):
            for d in (-.571,.571):
                beam((x+d,-.25,b+.037),(x+d,-.758,b+.32),.024,t.IRON,5)
            box(x,-.768,b+.325,1.876,.105,.063,t.IRON)
    elif num==54:
        legend(1.601,2.49,.568)
        opening(.193,3.103,h,c,2,[0],.342)
        for j in range(4):shelf(r,2.284,.359,.542+j*.361,1.223,54)
        # September 2025 boarding on the unit immediately down the hill.
        c0=t.M('BA8D59','trim')
        for k in range(4):
            x=3.764+k*.978
            box(x,-.418,b*.5,.961,.127,b+.092,c0)
            for s in (-.388,.388):
                for j in range(8):t.panel(x+s,-.488,.408+.472*j,.018,.019,N)
            if k>0:t.panel(x,-.486,1.834,.975,1.706,t.M('6F7276'))
        with frame(4.49,-.518,b+.621,-1.127):
            box(0,0,0,1.672,.056,.901,WHITE)
            label('TO LET',0,-.039,.167,.343,N,font='Sans',max_width=1.421)
            box(0,-.032,-.29,1.669,.029,.274,sc.BLUE)
    elif num==56:
        legend(.999,1.431,.207)
        opening(.216,w-.196,h,c,4,[3],.245,1.476)
        box(2.561,.618,.622,3.853,.72,.113,t.WOOD)
        for x in (1.211,2.028,3.617):herb(x,.611,.696,r,1.351)
    elif num==58:
        legend(w*.495,3.312,.674)
        label('KOREAN BBQ',w-.958,-.471,b-.671,.138,f,font='Sans')
        opening(.211,1.446,h,N,1,[0])
        opening(1.462,w-.193,h,c,4,[0],.567,1.935)
        beer(2.121,w-.369,r)
        box(5.289,-.418,2.647,3.319,.135,.417,WHITE)
        label('KOREAN BBQ BUFFET',5.289,-.495,2.647,.221,f,font='Narrow',max_width=3.126)
    elif num==60:
        legend(w*.5,w*.668,.723)
        opening(.19,1.759,h,c,1,[0],.153,2.322)
        opening(1.784,w-.191,h,c,4,[0],.623,2.322)
        for j in range(2):books(r,3.161+j*2.547,2.453,c,3)
        label('books',3.09,-.223,1.39,.567,WHITE,font='Italic')
        label('60',.981,-.228,2.574,.286,t.BRASS,font='Sans')
        for x in [.719,w-.719]:
            for k in range(5):box(x,-.475,b-.674+.077*k,.419-k*.023,.064,.067,r.choice(t.STOCK+[W]))
        for x in (2.469,5.202):label('SALE',x,-.249,2.578,.289,W,font='Italic')
    elif num==62:
        legend(w*.51,w*.79,.507)
        sc.trim(w/2,-.431,b-.435,w-.47,.664,c,.057)
        sc.panel_door(.861,-.189,.233,1.057,2.416,t.M('546575'))
        label('62',.861,-.281,2.367,.32,W,font='Sans')
        opening(1.611,w-.222,h,c,4,[3],.272,2.661)
        for k in range(4):herb(2.028+.815*k,.402,.226,r,1.667)
    elif num==64:
        legend(w*.502,w*.623,.44)
        label('COCKTAIL BAR & NIGHTCLUB',w*.508,-.466,b-.703,.137,N,font='Sans')
        opening(.216,2.62,h,c,2,[0,1])
        opening(2.673,w-.229,h,c,4,[],.213,2.587)
        railing(4.849,-.853,4.297,c)
        canopy(w-.514,w*.5,h+.049,.407,t.M('EDE8D3','fabric'),'MARQUEE      /      COCKTAIL BAR     &     NIGHTCLUB',N,.122)
        for k in range(4):
            x=3.227+k*1.079;label('MARQUEE',x,-.215,1.682,.161,W,font='Narrow',max_width=.761)
        beer(3.112,w-.399,r)
    else:
        legend(w*.458,w*.72,.602)
        opening(.234,w-.237,h,c,5,[3],.451,2.426)
        if num==55:
            railing(w/2,-.627,w-.704,N)
            beer(.543,w-.279,r)
            canopy(w-.543,w/2,h+.024,.403,t.M('2F2E2F','fabric'),'REINA / BAR',W,.107)
        if num==57:rack(2.663,.349,N,1.713)
        if num==59:menu(1.219,-.231,1.927,'MENU');beer(.322,w-.378,r)
        if num==65:
            for j in range(21):box(w/2,-.222,.319+.107*j,w-.446,.043,.023,t.LEAD)
