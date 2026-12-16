"""September border on the City Hall corner, behind the Park St crossing.
No two flower heads have identical rays. Stems start on the rendered turf.
"""
from kit import *
import harris_grade as g
def build():
    from road_skin import Street
    turf=Street(('grass',));R=random.Random(801264)
    def greens(s):return mat('Lawn / '+s,s,'leaf')
    stems=mat('Lawn / Furrowed stalk','6B7735','matte')
    foliage=[greens(s) for s in ('46551D','53672B','6B7930','677B39','394D1D','535A24')]
    spent=greens('AC8B41')
    blade=[greens(s) for s in ('A77521','D4A525','EDB723','DF9C20','F6CA3B')]
    brown=mat('Lawn / Ripening disc','482D16','matte')
    seeds=mat('Lawn / Sunflower seeds','775223','matte')
    def leaf(root,length,a,slope,clr):
        W=length*R.uniform(.21,.4);w=R.uniform(-.1,.19)
        with frame(*root,a,slope):
            pts=[(0,0,0.)]
            for i,t in enumerate((.21,.47,.774)):
                h=length*(.162*sin(pi*t)-.215*t*t)
                for j in (-1,0,1):
                    pts.append((t*length,j*W*(.81,1.,.679)[i],h+W*(abs(j)*(.18+w*j))))
            pts.append((length,0,-.215*length))
            mesh(pts,[(0,1,2),(0,2,3),(1,4,5,2),(2,5,6,3),(4,7,8,5),(5,8,9,6),(7,10,8),(8,10,9)],clr)
    def flower(base,H,a,ri,late):
        lean=R.uniform(-.18,.244);slip=R.uniform(-.09,.094)
        with frame(*base,a):
            p=(0,0,-.046)
            for i in range(1,11):
                u=i/10.
                q=(lean*u-.211*u**4,slip*u-.018*sin(u*pi*2),u*H)
                beam(p,q,.0121-.004*u,stems,5)
                if 2<=i<=9:
                    angle=i*2.399+slip*2.
                    end=(q[0]+.097*cos(angle),q[1]+.097*sin(angle),q[2]+R.uniform(-.011,.082))
                    beam(q,end,.0043,stems,4)
                    leaf(end,R.uniform(.203,.334)*min(1,H*.67),angle,R.uniform(.01,.7),spent if i==2 and late else R.choice(foliage))
                p=q
            with frame(*p,R.uniform(-.36,.36),0,R.uniform(.51,1.36) if late else R.uniform(-.26,.498)):
                sphere(0,0,0,ri,.032,ri,brown,13,5)
                sphere(0,-.026,0,ri*.77,.014,ri*.77,seeds,10,4)
                count=R.randint(12,19) if not late else R.randint(5,10)
                for i in range(count):
                    with frame(0,0,0,0,(i+R.uniform(-.2,.2))*tau/count):
                        end=ri*R.uniform(1.46,1.9)
                        w=ri*R.uniform(.109,.264)
                        mesh([(ri*.73,-.006,0),(ri*1.25,.004,-w),(ri*1.27,-.016,0),(ri*1.25,.004,w),(end,R.uniform(-.032,.04),0)],
                             [(0,1,2),(0,2,3),(1,4,2),(2,4,3)],R.choice(blade) if not late else spent)
    def at(x,y):
        X,Y,_=g.world(x,y,0)
        h=turf.height(X,Y,17.951)
        return None if h is None else (X,Y,h)
    setgroup('College Green | Council House','Harris  /  A late summer border')
    for k,(u,v) in enumerate([(11.19,10.8),(12.18,11.92),(13.714,13.49),(14.28,14.86),(14.73,16.597),(12.783,17.514),(11.89,19.07),(9.87,18.4)]):
        for i in range(R.randint(4,8)):
            x=u+R.uniform(-.661,.672);y=v+R.uniform(-.714,.691)
            p=at(x,y)
            if p:flower(p,R.uniform(1.28,2.55),R.uniform(-1.296,1.813),R.uniform(.067,.116),R.uniform(0,1)<.37)
        for i in range(16):
            p=at(u+R.uniform(-1.02,1.01),v+R.uniform(-.878,.841))
            if p:
                for j in range(6):
                    leaf(p,R.uniform(.159,.412),j*1.071+R.random(),R.uniform(-1.044,-.418),R.choice(foliage))
    setgroup('College Green | Council House','Harris  /  Tufts at the lawn edge')
    for i in range(2100):
        x=R.uniform(7.363,15.919);y=R.uniform(9.783,20.016)
        p=at(x,y)
        if not p:continue
        if i%3 and y>11.096 and x<14.586:continue
        X,Y,Z=p
        for j in range(6):
            a=R.uniform(0,tau);f=.018
            width=R.uniform(.002,.006);h=R.uniform(.036,.173);lean=R.uniform(.014,.065)
            c=cos(a);s=sin(a)
            u=X+c*f;v=Y+s*f
            face([(u+s*width,v-c*width,Z-.009),(u-s*width,v+c*width,Z-.009),(u+lean*c,v+lean*s,Z+h)],R.choice(foliage))
