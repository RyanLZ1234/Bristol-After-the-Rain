"""Arched entrances, iron work and limestone strapwork."""
from oat_fabric import *
def archway(x,z,w,h,arch,r,*,y=.0,t=.341,lip=.227,plain=False,pointed=0.):
    # h is the springing height above threshold.
    z0=z+h;a=w*.5
    def curve(t):return x+a*cos(t),z0+arch*sin(t)*(1-pointed*abs(cos(t)))
    for j in range(32):
        u,v=curve(pi*(j+1)/32);U,V=curve(pi*j/32)
        for d in [y,y+t]:
            face([(u,d,v),(U,d,V),(U,d,z0+arch+.118),(u,d,z0+arch+.118)],r.choice(ash) if plain else tooled[5])
        face([(u,y,v),(u,y+t,v),(U,y+t,V),(U,y,V)],r.choice(stock))
    mould(x,y-.033,z0,a,arch,lip,.144,tooled[0],32,pointed)
    mould(x,y-.102,z0,a+.019,arch+.019,.035,.063,honey[1],32,pointed)
    if not plain:
        for s,H in ((.117,.061),(.187,.031)):
            mould(x,y-.103,z0,a+s,arch+s,H,.101,r.choice(tooled),32,pointed)
        for m0 in (-1,1):
            side=x+(a+lip*.5)*m0
            box(side,y-.082,z0,lip+.107,.258,.091,r.choice(tooled))
            box(side,y-.079,z0-.08,lip+.054,.22,.082,r.choice(stock))
            box(side,y-.091,z+.163,lip+.066,.207,.326,r.choice(tooled))
    for m0 in (-1,1):
        u=x+m0*a
        n=max(3,round(h/.438))
        for j in range(n):
            l=z+h*j/n
            W=lip+(.112 if j%2 and not plain else .004)
            v=u+m0*W*.5
            piece(v-W*.5,v+W*.5,y-.102,y+t+.027,l,l+h/n-.003,r.choice(tooled),r)
        for off in (.032,lip-.059):bar(u+m0*off,y-.098,z+h/2,.049,.079,h,r.choice(honey))
def leafgate(x,z,w,h,arch,r,y=.12,pointed=0.,double=False,red=False):
    skin(x-w/2,x+w/2,z,z+h,void,y+.044)
    arch_fill(x,y+.044,z+h,w/2,arch,void,28,pointed)
    n=16 if double else 11
    tone=shutters
    for j in range(n):
        u=(j+.5)*2/n-1
        H=h+arch*sqrt(1-u*u)*(1-pointed*abs(u))-.014
        bar(x+w*u*.5,y,z+H/2,w/n-.004,.079,H,r.choice(tone))
    for j in (.19,.72):
        for sign in ([-1,1] if double else [1]):
            f=x+(sign*w*.25 if double else .0)
            a=w*.5 if double else w
            bar(f,y-.063,z+h*j,a-.033,.038,.081,strap)
            for k in range(1,8):
                sphere(f-a*.5+k*a/8,y-.084,z+h*j,.014,.013,.014,iron,6,4)
    box(x+w*(.068 if double else .338),y-.066,z+.978,.076,.049,.182,strap)
    sphere(x+w*(.068 if double else .338),y-.123,z+.994,.033,.05,.033,brass)
def grille(x,y,z,w,h,mat=strap):
    for p in (.124,.283,h-.264,h-.055):bar(x,y,z+p,w,.048,.042,mat)
    for k in range(1,10):
        u=x+(k-5)*w/10
        bar(u,y,z+h*.5,.024,.029,h,mat)
        cyl(u,y,z+h+.056,.027,.108,mat,7,.002)
        if k%2:
            hoop(u,y-.036,z+h-.155,.073,.077,.013,.022,mat,N=14)
    for sign in (-1,1):box(x+sign*w*.5,y,z+h*.5,.062,.058,h+.071,mat)
def strapwork(x,y,z,w,r):
    n=max(2,round(w/.62));W=w/n
    for v in (0.,.497):
        course_stone(x-w/2-.084,x+w/2+.084,y-.029,z+v,.074,r,honey,.937,y+.184)
    for j in range(n+1):
        t=x+(j-n/2)*W
        box(t,y+.061,z+.283,.089,.179,.544,r.choice(tooled))
        box(t,y+.061,z+.487,.142,.212,.088,r.choice(stock))
        if j==n:break
        u=t+W/2
        hoop(u,y+.069,z+.283,.099,.102,.048,.123,r.choice(tooled),N=21)
        for s in (-1,1):
            for d in (-1,1):
                beam((u+s*W*.43,y+.067,z+.283+d*.207),
                      (u+s*.082,y+.071,z+.283+d*.097),.034,r.choice(tooled),8)
def medallion(x,y,z,radius,r,colour=dark):
    pts=[(x+radius*cos(tau*i/32),y,z+radius*sin(tau*i/32))for i in range(32)]
    face(pts,colour)
    hoop(x,y-.046,z,radius-.021,radius-.021,.083,.121,r.choice(honey))
    hoop(x,y-.066,z,radius+.06,radius+.06,.027,.135,r.choice(tooled))
    for i in range(4):
        a=i*pi/2
        box(x+(radius+.068)*cos(a),y-.067,z+(radius+.068)*sin(a),.142,.176,.148,r.choice(honey))
    for i in (-1,0,1):bar(x,y-.02,z+i*radius*.451,radius*1.844,.043,.026,mull[0])
def tower_entry(E,x,z,r):
    # Pier columns and the over-door inscription face the north forecourt.
    w=1.943;h=2.046;v=.433
    archway(x,z,w,h,v,r,t=.486,lip=.268,pointed=.137)
    leafgate(x,z,w,h,v,r,y=.246,pointed=.137,double=True)
    for a in (-1,1):
        u=x+a*1.421
        piece(u-.232,u+.232,-.684,-.042,z,z+.331,r.choice(stock),r)
        column(u,-.374,z+.308,2.564,.165,tooled[0])
        for j in range(15):
            t=j*tau/15
            beam((u+.156*cos(t),-.374+.156*sin(t),z+.652),(u+.138*cos(t),-.374+.138*sin(t),z+2.521),.012,honey[2],6)
        box(u,-.15,z+2.796,.356,.327,.171,r.choice(ash))
        bar(x+1.102*a,.127,z+1.062,.079,.053,2.102,strap)
    piece(x-1.826,x+1.826,-.707,.082,z+2.864,z+3.169,r.choice(tooled),r)
    course_stone(x-1.912,x+1.912,-.802,z+3.155,.139,r,stock,.904,.11)
    label('F O U N D E D    1 6 7 9',x,-.713,z+3.028,.174,vapor,0.,2.718,'Serif')
    strapwork(x,-.734,z+3.279,3.611,r)
    for u in [x-1.992,x+1.991]:
        box(u,-.17,z+2.167,.149,.232,.132,iron)
        sphere(u,-.247,z+2.294,.124,.124,.119,alabaster,27,17)
    box(x-2.061,-.036,z+1.464,.531,.097,.74,wine)
    label('UNIVERSITY',x-2.061,-.087,z+1.659,.052,white,0.,.455,'Serif')
    label('OF BRISTOL',x-2.061,-.087,z+1.591,.051,white,0.,.455,'Serif')
    label('43',x-2.061,-.09,z+1.36,.215,white)
    piece(x-1.809,x+1.809,-.873,.459,z-.394,z+.013,r.choice(stock),r)
    piece(x-1.162,x+1.162,-.971,.129,z-.053,z+.038,r.choice(honey),r)
    # Splayed stone under the nosing runs into the actual court level.
    piece(x-1.128,x+1.128,-.944,-.762,z-.341,z-.048,r.choice(ash),r)
    for j in range(12):
        if j in (5,6):continue
        u=x+(j-5.5)*.153
        for h0 in (.196,.936,1.263,1.667,1.861):
            sphere(u,.194,z+h0,.017,.021,.017,iron,7,4)
    box(x,.186,z+.988,.022,.055,1.959,iron)
    for u in (x-.116,x+.116):
        hoop(u,.118,z+1.016,.059,.069,.015,.024,brass,N=15)
        sphere(u,.151,z+1.089,.022,.054,.023,brass)
    control('Baptist / 1679 door',x,-.501,z+.027)
