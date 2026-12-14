"""Gabled brick building behind the parapet of the Park Street viaduct.
The 1 m surface falls into a partly open lightwell within the OSM site.
"""
from kit import *
import terrace as t
from random import Random

def ghost_window(x,b):
    """A painted motif on the rough wall. Flush pigments rather than glass.
    Non-figurative fragmentary marks to indicate scale and overpainting.
    """
    blue=t.M('2B4990','paint');lead=t.M('A79F91','render')
    dark=t.M('514F48','render');black=t.M('302F2D','render')
    rnd=Random(246)
    with frame(x,0,b):
        # The artwork is indicated by a weathered stencil, not a photograph.
        t.panel(0,-.007,.858,.923,1.738,lead)
        t.arch(0,-.008,1.719,.126,.408,.048,lead,18,.008,False)
        for i in range(3):
            for j in range(4):
                t.panel((i-1)*.287,.0-.012,.236+j*.417,.248,.366,dark)
        t.panel(0,-.014,.013,1.011,.09,lead)
        # Graphic marks, coloured daubs and fine drips.
        for p,c in [
         ([(-.32,.19),(-.243,.62),(-.436,.89),(-.462,.78),(-.558,.78),(-.642,.94),(-.49,.91),(-.36,1.03),(-.16,.94),(-.052,.69),(-.168,.201)],black),
         ([(.115,.181),(.064,.462),(.089,.81),(.198,1.01),(.34,1.035),(.456,.768),(.365,.52),(.415,.19)],black),
         ([(.405,.07),(.43,-.548),(.473,-.77),(.389,-1.13),(.331,-1.643),(.435,-1.635),(.545,-1.047),(.54,-1.47),(.604,-1.795),(.731,-1.773),(.639,-1.41),(.79,-.817),(.792,-.601),(.64,-.653),(.494,-.50),(.463,.09)],black)]:
            face([(xx,-.017,zz) for xx,zz in p],c)
        for j,(a,z,k) in enumerate([(-.295,.742,'92475A'),(-.011,1.16,'395BAB'),(.293,.701,'98587B'),(.025,.543,'435B8C'),(.537,-.91,'ACA89A'),(-.129,.803,'A68B86')]):
            tint=t.M(k,'render')
            for d in range(15):
                u=a+rnd.gauss(0,.075);v=z+rnd.gauss(0,.087);s=rnd.uniform(.009,.093)
                face([(u+cos(i*tau/7)*s,-.02-j*.0003-d*.000012,v+sin(i*tau/7)*s*rnd.uniform(.61,1.32)) for i in range(7)],tint)
                if d%5==0:
                    drop=rnd.uniform(.09,.366)
                    t.panel(u,-.021-j*.0003,v-drop/2,.006,drop,tint)
        for j in range(23):
            xp=rnd.uniform(.312,.855);ht=rnd.uniform(.128,.868)
            t.panel(xp,-.018,-1.445-ht*.446,.007,ht,black)

def gable(p):
    origin=p[0];u=p[1]
    # Local X across the red gable, Y toward the back of Pizzarova.
    a=atan2(u[1]-origin[1],u[0]-origin[0]);w=dist(origin,u)
    r=Random(292008228)
    red=t.M('8B4635','brick');tile=t.M('595550','slate')
    render=t.M('958669','render');cream=t.M('D9CEB9','trim')
    brass=t.M('74614A','rust');stone=t.M('BBA683','trim')
    def sash(x,z,ht,ww=1.226):
        t.sash(x,z,ww,ht,r,t.WHITE,rows=3)
        for side in [-1,1]:box(x+.5*ww*side,-.083,z+ht*.5,.052,.106,ht+.042,cream)
        box(x,-.103,z-.071,ww+.226,.235,.114,stone)
        for j in range(9):
            s=(j-4)/4
            with frame(x+s*ww*.118,-.081,z+ht+.139+.093*(1-s*s),0,s*.178):
                box(0,0,0,ww*.118-.004,.133,.212,stone if not j else t.M('A5644A','brick'))
    def local(q):
        x=q[0]-origin[0];y=q[1]-origin[1]
        return x*cos(a)+y*sin(a),y*cos(a)-x*sin(a)
    L=list(map(local,p));print('Gable footprint',L,flush=True)
    setgroup('05  /  Backstreets','292008228  /  Frogmore red gable · window court')
    with frame(*origin,0,a):
        # Sloping service court behind a tall, narrow street range.
        d=5.733
        R=w+d*.155
        plan=[(0,0),(w,0),(R,d),(.88,d)]
        prism(L,10.34,17.924,t.KERB)
        prism(L,17.919,18.083,t.M('706458','concrete'))
        prism(plan,12.723,27.49,render)
        box(w*.5,-.052,20.07,w+.04,.201,14.84,red)
        # The street floor is blind black render, directly opposite the bridge.
        with frame(0,-.155,0):
            box(w*.5,-.039,15.183,w-.452,.101,4.729,t.M('302C32','render'))
            box(w*.5,-.091,17.552,w-.32,.173,.117,t.LEAD)
            for xx in (1.668,3.89,6.205):
                box(xx,-.098,16.718,.524,.114,.563,t.IRON)
                for j in range(8):box(xx,-.174,16.52+j*.057,.48,.101,.022,t.LEAD)
            for level,ht in [(18.958,2.057),(22.21,2.016),(25.112,1.911)]:
                for k in range(3):sash(w*(.191+.309*k),level,ht)
        t.vpoly([(0,27.375),(w,27.375),(w*.478,29.741)],-.158,.147,red)
        crest=w*.478
        apex=(crest+.461,d*.54,29.765)
        for a1,x2 in [(0,crest),(crest,w)]:
            bottom=0 if not a1 else w
            def h(x):return 27.406 if x!=crest else 29.765
            pts=[(a1,-.147,h(a1)),(x2,-.147,h(x2)),apex if x2==crest else (x2+.881,d,h(x2)),apex if a1==crest else (a1+.881,d,h(a1))]
            face(pts,tile)
            beam(apex,(bottom+.881,d,27.431),.066,t.LEAD,9)
            with frame((a1+x2)*.5,-.178,(h(a1)+h(x2))*.5,0,-atan2(h(x2)-h(a1),x2-a1)):
                box(0,0,0,hypot(x2-a1,h(x2)-h(a1))+.134,.221,.237,cream)
                box(0,-.067,.111,hypot(x2-a1,h(x2)-h(a1))+.184,.262,.066,t.LEAD)
        face([(.881,d,27.411),apex,(w+.881,d,27.411)],tile)
        beam((crest,-.14,29.773),apex,.088,t.LEAD,9)
        for sign in [-1,1]:
            x=.073 if sign<0 else w-.073
            box(x,-.071,26.149,.224,.245,3.479,red)
            box(x,-.09,27.873,.362,.317,.079,stone)
            cyl(x+.087*sign,-.124,20.31,.059,14.39,t.IRON,9)
            for z in range(14,28,2):cyl(x+.087*sign,-.124,z,.08,.071,brass,9)
        box(crest+.131,.522,29.645,1.662,.831,2.824,red)
        box(crest+.131,.522,31.062,1.735,.913,.126,t.SOOT)
        for k in range(3):cyl(crest-.386+k*.513,.523,31.139,.163,.026,t.INK,11)
        t.panel(crest,-.163,28.031,.366,.362,stone)
        # Exposed party return, damaged lime coating and external rainwater pipe.
        with frame(w,0,0,atan2(d,R-w)):
            wall=dist((w,0),(R,d))
            box(wall*.5,-.016,20.226,wall,.057,14.479,t.M('948565','render.viaduct'))
            with frame(0,-.046,0):
                ghost_window(wall*.461,20.994)
            for j in range(95):
                box(.046 if j%2 else .008,-.065,13.34+j*.15,.238 if j%2 else .109,.063,.147,red)
            cyl(wall-.801,-.132,20.399,.094,14.359,t.IRON,10)
            for j in range(6):cyl(wall-.801,-.132,14.738+j*2.281,.127,.069,brass,10)
            box(wall/2,-.083,27.396,wall,.223,.084,t.LEAD)
        # Rear return and lower service deck. No continuous 27 m slab over the void.
        rear=[(.886,d),(2.911,d),(3.621,9.368),(6.64,9.309),(7.953,10.327),(1.824,11.719)]
        prism(rear,17.862,27.476,render)
        prism(rear,27.476,27.546,t.LEAD)
        for j in range(3):
            x=3.176+j*1.044
            box(x,5.758,23.654,.746,.109,1.454,t.GLAZES[j])
            box(x,5.866,22.932,.856,.204,.087,cream)
        # Return into the roughcast wing next to 2–4, down to the service court.
        cheeks=[(7.328,5.62),(8.607,5.62),(9.349,10.327),(8.429,10.571),(7.851,10.304)]
        prism(cheeks,17.98,26.146,render)
        prism(cheeks,26.146,26.238,t.LEAD)
        for x in [4.831,8.179]:
            for yy in [6.768,7.923]:
                box(x,yy,19.964,.106,.123,3.79,t.IRON)
            beam((x,6.773,21.659),(x,7.935,20.517),.061,t.IRON,6)
        for z in [18.23,21.808]:
            box(6.552,7.291,z,3.67,1.451,.19,t.KERB)
            for j in range(8):cyl(4.712+j*.48,8.036,z+.615,.026,1.083,t.IRON,6)
            box(6.552,8.036,z+1.15,3.69,.044,.059,t.IRON)
        for j in range(14):box(4.553,6.255+j*.206,18.432+j*.246,1.063,.244,.104,t.IRON)
        for x in (4.04,5.083):
            beam((x,6.141,18.26),(x,9.031,21.768),.069,t.IRON,7)
            beam((x,6.141,19.33),(x,9.031,22.835),.029,t.IRON,7)
            for j in range(8):box(x,6.143+j*.411,18.799+j*.501,.048,.05,1.089,t.IRON)
