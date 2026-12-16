"""Nos 8 and 9 Unity Street, facing the paired doors. Field notes and
viewing stations are in field_notes_t40.txt. Levels refer to AOD.
The marked return of no. 9 along Denmark Avenue is built by orchard."""
import unity_site as site
import unity_front as f
from kit import box,mesh,cyl,beam,label,sphere,frame
from harris import block,cut
from math import pi,sin,cos
from random import Random

def surround(n,x,z,w):
    from college import ring
    pale=n==9
    top=z+2.311
    fan=top+(.481 if pale else .404)
    ivory=f.t.M('E7E0CC','paint')
    umber=f.t.M('826E53','stone.leached')
    lead=f.t.M('484639','metal')
    paint=f.t.M('B7B6A1' if pale else '1A3373','paint')
    hardware=f.t.M('6E6651' if pale else 'BB8F43','metal')
    # Cased door and six framed panels. The fanlights are dissimilar
    # under near-identical triangular hoods. No glazed shop opening.
    y=.133
    box(x,y+.041,(top+z)*.5,w+.023,.155,top-z,paint)
    for s in (-1,1):
        for A,D,T,M in ((.009,.179,.103,ivory),(-.047,.154,.032,f.cream),(.057,.164,.026,f.paper)):
            box(x+s*(w*.5+A),.017,(z+fan)*.5,T,D,fan-z+.067,M)
    for side in (-1,1):
        X=x+side*w*.227
        width=w*.384
        for L,H in ((.176,.745),(1.012,1.747),(1.897,2.158)):
            mid=z+(L+H)*.5
            box(X,y-.061,mid,width,.056,H-L,paint)
            for j in (-1,1):
                box(X+j*(width*.5-.011),y-.089,mid,.023,.029,H-L+.016,paint)
                box(X,y-.089,mid+(H-L)*.5*j,width,.028,.023,paint)
            box(X,y-.071,mid,width-.089,.058,H-L-.067,paint)
    box(x,.049,z+.889,.369,.031,.112,hardware)
    box(x,.028,z+.899,.331,.019,.067,f.ink if pale else f.bronze)
    box(x,.016,z+.919,.304,.003,.013,lead)
    cyl(x,.057,z+1.148,.011,.047,hardware,12)
    sphere(x,.004,z+1.126,.039,.052,.038,hardware,14,7)
    label(str(n),x,.048,z+1.816,.095,hardware,0,.092,'Roman')
    for Y in (z+.496,z+.984,z+1.597):
        box(x+w*.5-.047,.044,Y,.021,.033,.089,hardware)
    if pale:
        box(x+w*.5+.118,-.064,z+1.16,.103,.034,.246,lead)
        for k in range(6):box(x+w*.5+.118,-.081,z+1.19+k*.014,.084,.009,.005,f.steel)
        sphere(x+w*.5+.118,-.093,z+1.103,.015,.009,.015,f.steel,8,4)
    box(x,.118,(top+fan)*.5,w,.068,fan-top,f.reed)
    for h in (top,fan):box(x,.006,h,w+.106,.145,.071,ivory)
    if pale:
        a=w*.484
        for j in range(1,6):
            t=pi*j/6.
            beam((x+.143*cos(t),.014,top+.114*sin(t)),(x+a*cos(t),.014,top+.422*sin(t)),.011,ivory,8)
        f.strip(f.spring(x,top,.144,.114,16),.011,.031,.025,ivory)
        f.strip(f.spring(x,top,a,.426,32),.011,.035,.029,ivory)
    else:
        mid=(top+fan)*.5
        ring(x,.029,mid,.174,.016,ivory,24)
        for s in (-1,1):
            for k in (-1,1):
                points=[(x+s*(.163+.302*j/12),mid+k*(.172*sin(pi*j/12)**1.7)) for j in range(13)]
                f.strip(points,.029,.038,.024,ivory)
                f.strip([(x+s*.453,mid),(x+s*w*.5,mid+k*.181)],.029,.034,.024,ivory)
    # Projecting wooden hood and paired eroded Bath stone brackets.
    for s in (-1,1):
        u=x+s*(w*.5+.19)
        for j,(d,h,D,W) in enumerate(((-.286,.029,.111,.112),(-.256,.05,.134,.132),
               (-.101,.268,.182,.135),(.049,.072,.267,.186),(.103,.052,.299,.233),(.158,.041,.345,.287))):
            box(u,-D*.426,fan+.062+d,W,D,h,umber if j in (0,4) else f.old)
    for d,H,D,M in ((.118,.361,.331,umber),(.163,.391,.416,f.old),(.222,.373,.49,umber),(.299,.361,.53,lead)):
        f.strip([(x+s*(w*.5+.414),fan+d+(H if not s else 0.)) for s in (-1,0,1)],-.454*D,D,.058,M)
    # Back board and the small alarm below the ridge.
    cut([(x-.914,fan+.101),(x+.914,fan+.101),(x,fan+.497)],-.074,.015,f.light)
    cut([(x-.148,fan+.389),(x+.145,fan+.389),(x+.067,fan+.166),(x-.067,fan+.166)],-.177,-.071,f.cream)
    box(x,-.182,fan+.185,.129,.021,.05,lead)
    box(x,-.181,fan+.338,.138,.018,.031,f.t.M('97423A','paint'))
    return fan

def front(n,W,mt,low):
    ivory=f.cream
    from college_masonry import dressed
    x=site.entrance(n)
    band,top,_,_,z=site.LEVELS[n]
    pale=n==9
    r=Random(79331+n)
    width=1.187 if pale else 1.246
    a=x-.5*width;b=x+.5*width
    p=13.477 if pale else 13.914
    # The sill line is horizontal. Vary the plinth exposure with grade.
    Z=14.173 if pale else 14.716
    H=2.116 if pale else 2.177
    w=1.047 if pale else 1.119
    axes=(W*.466,W*.722) if pale else (W*.198,W*.482)
    intervals=[(a,b,None)]+[(X-w*.5,X+w*.5,j) for j,X in enumerate(axes)]
    cursor=0.
    for L,R,k in sorted(intervals):
        f.body(cursor,L,low,band,mt)
        if k is None:
            h=surround(n,x,z,width)
            f.body(a,b,h,band,mt)
            f.body(a,b,low,z-.026,f.deep)
        else:
            X=(L+R)*.5
            f.body(L,R,low,Z,mt)
            f.body(L,R,Z+H,band,mt)
            f.sash(X,Z,w,H,3,3,901+10*n+k,.149 if k else .323,join=f.cream)
            box(X,-.018,Z+H+.024,w+.121,.119,.046,f.paper)
            box(X,-.043,Z-.021,w+.134,.209,.043,f.cream)
        cursor=R
    f.body(cursor,W,low,band,mt)
    skirt=f.t.M('B7A499' if pale else 'D4C8AD','render.wash')
    for A,B in ((.0,a-.085),(b+.085,W)):
        block(A,B,-.037,.046,low,p,skirt)
        box((A+B)*.5,-.019,p+.004,B-A,.056,.022,f.paper)
    block(b+.085,b+.551,-.04,.036,p-.062,p+.259,skirt)
    if pale:
        box(W-.818,-.033,14.625,.993,.037,.173,f.ink)
        box(W-.818,-.054,14.625,.968,.011,.153,f.cream)
        label('UNITY ST',W-.817,-.061,14.625,.176,f.ink,0,.916,'Narrow')
        f.quoins(W,-1,p,top-.482,.311,False,f.bath)
        f.quoins(0.,1,p,top-.46,.272,False,f.bath)
        box(4.794,-.079,13.139,.182,.106,.284,f.iron)
        cyl(2.718,-.062,13.515,.021,.728,f.paper,12)
    # Slim recessed panel left over from an earlier door position.
    X=x+(1 if pale else -1)*(1.128 if pale else 1.279)
    for j in (-1,1):
        box(X+j*.39,.001,z+1.721,.016,.023,1.112,ivory)
        box(X,-.006,z+1.721+j*.55,.783,.012,.018,f.cream)
    portal=W*(.467 if pale else .515)
    y=p-.222
    box(portal,-.042,y,.415,.031,.211,f.grey)
    for i in range(6):
        for j in (-1,1):box(portal+(i-2.5)*.065,-.059,y+j*.046,.031,.019,.067,f.deep)
    # Worn, low doorstep on the corner, three rises on the upper side.
    m=f.t.M('857765','stone.tread');topcoat=f.t.M('9C907C','stone.tread')
    count=2 if pale else 3
    depth=.367 if pale else .879
    base=site.terrain(n,x,-depth)
    rise=(z-base)/count
    for k in range(count):
        span=width+.279+(count-1-k)*(.148 if pale else .05)
        h=base+(k+1)*rise
        d=-depth+(.301 if pale else .283)*k
        e=d+(.305 if pale else .285) if k<count-1 else .195
        dressed(x-span*.5,x+span*.5,d,e,base-.198 if k==0 else h-rise-.064,h,
            m if k%2 else topcoat,r,.0067,.008,.93,dish=.0087)
    if not pale:
        for side in (-1,1):
            U=x+side*(width*.5+.077)
            D=[(-.799,base+rise),(-.666,base+rise),(-.543,base+2*rise),(-.416,base+2*rise),(-.285,z),(-.151,z)]
            def topat(y):return z+.931+min(0.,y+.165)*.417
            for j,(d,v) in enumerate(D):
                h=topat(d)
                thick=.022 if j in (0,5) else .012
                box(U,d,(v+h)*.5,thick,.021,h-v+.054,f.iron)
                cyl(U,d,v,.025,.021,f.lead,11)
                if j:
                    beam((U,D[j-1][0],topat(D[j-1][0])),(U,d,h),.0198,f.iron,12)
            beam((U,-.154,z+.93),(U,.023,z+.93),.0198,f.iron,12)
