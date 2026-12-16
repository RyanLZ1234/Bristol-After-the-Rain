"""The lower street has its own tapered channel and linework. Runs under
the footpath mesh, not on top of the viaduct. See bridge_grade.py.
"""
from kit import *
import viaduct as v,bridge_grade as g,streetlife as st
from road_skin import Street,Inlay
from road_paint import Finish
from functools import lru_cache
def sides():
    # Recover the actual exposed edges even where the lower OSM street
    # changes direction between Frog Lane and the centre of Frogmore Street.
    import parkbed
    D=parkbed.land()
    ex,ey,ez=[],[],[]
    for name in ('underpass','asphalt'):
        f=D[name+'F'];V=D[name+'V'];p=g.local(V)
        E=np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1)
        e,n=np.unique(E,axis=0,return_counts=True)
        s=e[n==1];q=p[s].mean(1)
        lines=s[(q[:,0]>27.5)&(q[:,0]<42.)&(q[:,1]>-49.)&(q[:,1]<21.)&(V[s[:,0],2]<15.)]
        for a,b in lines:
            if abs(p[a,1]-p[b,1])<1.e-4:continue
            ex.append(p[[a,b],0]);ey.append(p[[a,b],1]);ez.append(V[[a,b],2])
    ex,ey,ez=map(np.array,(ex,ey,ez))
    def crossing(y,j):
        ok=(ey.min(1)<=y)&(ey.max(1)>y)
        a,b=ey[ok].T; u=(y-a)/(b-a)
        a,b=ex[ok].T;x=a+u*(b-a)
        a,b=ez[ok].T;z=a+u*(b-a)
        sel=np.argmax((x-g.centre(y))*j)
        if np.ptp(x)<3.2 or np.ptp(x)>7.18:raise ValueError(('road mouth',y,j,x))
        return np.array((x[sel],y,z[sel]))
    return {j:np.array([crossing(y,j) for y in np.r_[np.linspace(-47.519,-33.261,80)[:-1],np.linspace(-33.261,16.34,276)]])for j in (-1,1)}
def kerbs(data):
    v.group('Frogmore • granite edging')
    # Match separate road and sidewalk elevations. Seal the former
    # open gap without bringing an underpass ray up to Park Street.
    for j,curve in data.items():
        for i,(p,q) in enumerate(zip(curve,curve[1:])):
            if p[1]>9.144 or q[1]<-9.144:continue
            def section(t):
                x,y,z=t
                return [(x+j*o,y,z+h) for o,h in [(-.012,-.082),(-.012,.104),(.011,.129),(.138,.13),(.174,.121),(.174,-.068)]]
            a,b=section(p),section(q)
            m=v.split[((i-79)//5+1)%5]
            faces=[(k,6+k,6+k+1,k+1) for k in range(5)]
            if j==-1:faces=[t[::-1] for t in faces]
            mesh(a+b,faces,m)
            if (i-79)%5==1:
                st._chain([(x,y,z+.001 if k>0 else z) for k,(x,y,z) in enumerate(a[:5])],.0022,v.joint,4)
def refuge():
    # White and black bollards below the bridge. The red-brown channel
    # between kerb and island is the cycle bypass.
    v.group('Frogmore • island and priority arrow')
    skin=Street(('underpass','asphalt'))
    with frame(33.831,-12.411,0.,-1.422):
        def road(x,y):
            p=g.world(33.831+x*cos(-1.422)-y*sin(-1.422),-12.411+x*sin(-1.422)+y*cos(-1.422),12.5)
            h=skin.height(*p)
            if h is None:raise RuntimeError(('island off road',p))
            return h
        p=[(-1.818,-.211),(-1.698,-.36),(1.395,-.356),(1.819,-.18),(1.842,.168),(1.63,.338),(-1.758,.335),(-1.869,.19)]
        z=road(0,0)
        for i,(a,b) in enumerate(zip(p,p[1:]+p[:1])):
            A=(*a,road(*a)+.117);B=(*b,road(*b)+.117)
            face([(a[0],a[1],A[2]-.173),(b[0],b[1],B[2]-.173),B,A],v.split[i%5])
            face([(0,0,z+.121),A,B],v.M('island infill','817E72','concrete'))
            beam(A,B,.011,v.coping,7)
        for x in [-1.591,1.537]:
            with frame(x,0,road(x,0)):
                st._lathe(0,0,[(.091,.079),(.244,.074),(.363,.066),(.692,.066),(.834,.071),(.852,.067),(.889,.054)],
                      [v.rib,v.iron,v.white,v.iron,v.rib,v.iron],12)
                box(0,.069,.753,.047,.017,.116,st.signred if x>0 else v.white)
        pole(z)
def pole(z):
    with frame(0,0,z):
        cyl(0,0,1.68,.042,3.253,st.bare,12)
        cyl(0,0,.536,.069,.904,v.iron,12)
        with frame(0,0,2.489,pi/2):
            st._plate(0,-.057,0,.699,.064,.916,.032,v.rib)
            st._plate(0,-.097,0,.686,.019,.897,.023,v.white)
            st._plate(0,-.111,0,.637,.016,.856,.016,st.roadblue)
            for x,j,m in [(-.128,1,v.white),(.139,-1,st.signred)]:
                h=.35 if j==1 else .233
                box(x,-.123,-.04,.069,.016,h*1.456,m)
                st._chain([(x-.104,-.134,j*(h-.113)),(x,-.134,j*h),(x+.102,-.134,j*(h-.113))],.034,m,7)
            for m,w,q in [(v.rib,.361,.075),(st.signred,.35,.097),(v.white,.281,.119)]:
                beam((0,q-.018,0),(0,q,0),w,m,36)
            for j,m in [(-1,st.signred),(1,v.iron)]:
                x=.123*j
                box(x,.127,0,.041,.021,.38,m)
                st._chain([(x-.069,.135,j*.114),(x,.135,j*.192),(x+.069,.135,j*.114)],.025,m,6)
        box(.412,.024,3.297,.902,.047,.06,v.rib)
        box(.687,.032,3.233,.296,.14,.083,st.bare)
        box(.683,.031,3.186,.261,.117,.023,st.cream)
def inlays(data):
    skin=Street(('underpass','asphalt'))
    lower=Inlay('Frogmore road  /  narrow channel',skin)
    m=Finish()
    def pos(p):return g.world(*p)
    from street_curve import fair_tail,sweep
    for j,curve in data.items():
        P=sweep(fair_tail(curve,.661),.164,.028,.043)
        for base in (.187,.302):
            def offset(y):
                r=min(1.,max(0.,(-y-10.28)/4.))
                return base+.106*r*r*(3-2*r)
            lower.stroke([(x-j*offset(y)*v,y+j*offset(y)*u,z) for x,y,z,u,v in P],.053,m.straw,transform=pos)
    east=[(x-.479,y,z)for x,y,z in data[1] if -14.43<y<-10.321]
    lower.stroke(east,.769,m.brick,.00072,transform=pos)
    lower.commit()
def build():
    data=sides()
    with frame(*g.O,0,g.THETA):
        kerbs(data);refuge()
    inlays(data)
    import edge_detail
    edge_detail.build(data)
