"""Domestic fronts used by the university on lower Woodland Road.

The two upper cants are from the polygon survey. The other bays, dormers
and openwork iron verandas are reconstructed from the street views. Wall
directions increase downhill. Roofs retain the mapped rear outline.
"""
from north_fabric import *
from wood_profile import HOUSES
from campus_masonry import (jointer,ash,rainpipe,rubble_strip,stonework,soot,beading,
    signWhite,crust,split)
from triangle_joinery import strand
from north_course import route
from north_street import along
IDS={p[0] for p in HOUSES}
FRAME=(295167543,175457431)
pointing=m('Woodland / weathered pointing','837061','stone.rubble')
tiles=colours('Woodland / red hanging tiles','873F31 A0543E 914635 9C503F 7F4232 A6563B','tile.clay')
stone=colours('Woodland / window mullions','CFA768 B59870 C1A370 DEBF8B C9AC7D CEB38D C4A478 C0A476 B09469 C3A779 B6A686 C0A277 BCA072 CBAF7F B49871','stone.portland')
wrought=colours('Woodland / veranda paint','E1DFD7 DBDBD3 47453D 393D37 B4AEA3 DCD9CD CBCAC6 3C403D','metal')
doorleaf=colours('Woodland / door panels','283B47 233746 9A9385 8A867C 222C64 1D252B 20523E 2E423B 334237 1D5441 303B73 1C3061 182C5F 1A2F55 253969','paint')
hue=colours('Woodland / sash paint','DADACF D5D4CA DBDBCF C9C6B6 E6E1D7','paint')
oldblue=m('Woodland / blue brackets','61799A','paint')
sides={295167543:9,175457431:5,175457429:5,295305458:2,295305460:3,295305457:1,295305464:3}

def cut(points,axis,sign):
    result=[]
    if not points:return result
    a=points[-1];p=sign*axis(a)
    for b in points:
        q=sign*axis(b)
        if (p<0)!=(q<0):
            result.append(a+(b-a)*(p/(p-q)))
        if q>=0:result.append(b)
        a,p=b,q
    return result

def roof(p,q):
    i=p['i']
    j=next(j for j,H in enumerate(HOUSES) if H[0]==i)
    _,k,right,S,T,d,g,G=HOUSES[j]
    x,y,X,Y=q['walls'][k][:4]
    orig=np.array([x,y])
    u=np.array([X-x,Y-y]);u/=np.linalg.norm(u)
    n=np.array([-u[1],u[0]])
    kind,base,top,shape,_=q['profile']
    eave=g+([7.506,7.487,7.612,7.514,7.076,7.03,7.141,7.014,6.982,6.968,6.971,7.05,7.012,6.986,6.923][j])
    front=4.37 if j<2 else 5.735 if j<6 else 5.012
    rear=front+5.43
    def along(p):return (p-orig)@n
    def level(d):
        return eave+(top-eave)*max(0.,min(d/front,(rear-d)/(rear-front)))
    def pt(p):return (*p,level(along(p)))
    polys=[];edges=[];ridge=[]
    for tri in q['roof']:
        coords=[np.asarray(v[:2],float)for v in tri]
        for a,b in ((-1000.,0.),(0.,front),(front,rear),(rear,1000.)):
            seg=cut(cut(coords,lambda xy:along(xy)-a,1),lambda xy:along(xy)-b,-1)
            if len(seg)<3:continue
            for v in seg:
                if abs(along(v)-front)<.001:ridge.append((v-orig)@u)
            for k in range(1,len(seg)-1):
                verts=[pt(seg[t])for t in [0,k,k+1]]
                if min(dist(verts[t],verts[t-1])for t in range(3))>.0003:polys.append(verts)
    for f in q['walls']:
        P,Q=np.array(f[:2]),np.array(f[2:4])
        a,b=along(P),along(Q)
        marks=[0.,1.]
        if abs(a-b)>.002:
            marks.extend((t-a)/(b-a) for t in (0.,front,rear)if min(a,b)<t<max(a,b))
        marks=sorted(marks)
        for s,t in zip(marks,marks[1:]):
            A=P+s*(Q-P);B=P+t*(Q-P)
            edges.append((*pt(A),*pt(B)))
    if ridge:
        a=orig+n*front+u*min(ridge);b=orig+n*front+u*max(ridge)
        along0=(*a,top);along1=(*b,top)
        beam(along0,along1,.117,clay,9)
        if j<2 or j%2==0:
            with frame(x,y,top,atan2(*u[::-1])):
                chimney(max(ridge)-.392,front-.188,-.609,.792,.53,1.739,bricks[0],2)
    return dict(q,roof=polys,profile=(kind,eave,top,'hip',g),spine=[],gables=edges,ridges=[])

def panel(a,b,z,Z,r,kind='red',plain=False):
    if b-a<.018 or Z-z<.016:return
    skin(a,b,z,Z,pointing)
    if not plain:
        if b-a>.318 and Z-z>.25:
            from wood_masonry import run
            run(a,b,z,z,Z,Z,0.,r,.714,kind=='wet')
        else:rubble_strip(r,a,b,0.,z,Z,kind,.147)
def bands(w,z,finish):
    for dy,dx,h,deep,material in ((-.022,.011,.212,.124,finish),(-.093,.124,.059,.113,lintel),(-.068,-.124,.041,.149,finish)):
        bar(w/2,dy,z+dx,w+.016,deep,h,material)

def sash(x,z,w,h,r,finish,fan=False,glaze=None):
    reveal=r.uniform(.124,.169)
    paint=r.choice(hue)
    recess(x,w,z,z+h,reveal,finish,glaze or r.choice(pane))
    base=.903 if not fan else .791
    top=z+h*base
    tx=z+h*(.501 if not fan else .417)
    for sign in (-1,1):
        bar(x+sign*(w*.5-.032),reveal-.019,z+h*.5,.067,.069,h,paint)
        bar(x+sign*(w*.5+.047),-.008,z+h*.5,.116,.093,h,finish)
    for t,b in [(z+.02,.067),(tx,.072),(z+h-.029,.063)]:
        bar(x,reveal-.052,t,w,.069,b,paint)
    if fan:
        bar(x,reveal-.057,top,w,.084,.077,paint)
        for q0 in np.arange(x-w*.5+.09,x+w*.5-.061,.087):
            bar(q0,reveal-.004,(z+h+top)*.5,.009,.011,z+h-top-.061,strap)
    if r.random()<.383:
        shade=r.choice(shelf)
        H=r.uniform(.071,.82)
        skin(x-w*.5+.038,x+w*.5-.039,z+h-h*H,z+h-.043,shade,reveal-.012)
    elif r.random()<.469:
        curtain=r.choice(shelf[2:])
        for sign in (-1,1):
            t=r.uniform(.07,.214)
            bar(x+sign*(w-t)*.5,reveal-.014,z+h*.5,t,.012,h-.126,curtain)
            for k in range(3):bar(x+sign*(w-t*(.331+k*.551))*.5,reveal-.02,z+h*.5,.021,.016,h-.128,r.choice(shelf[2:]))
    for top0,hh in [(z-.044,.114),(z+h+.067,.159)]:
        bar(x,-.034,top0,w+.211,.161,hh,finish)
    bar(x,-.069,z-.099,w+.245,.185,.044,stain)


def bayface(w,n,b,g,e,finish,r,side=False):
    mid=g+(e-g)*.49
    panel(0,w,b,g+.028,r,'wet')
    bands(w,g+.138,finish)
    pitch=(w-.126)/n
    for base,top,fan in ((g+.535,mid-.52,True),(mid+.557,e-.354,False)):
        panel(0,w,base-.257,base-.044,r)
        for k in range(n):
            x=.063+pitch*(k+.5);t=pitch-(.195 if not side else .198)
            panel(x-pitch*.5,x-t*.5,base,top,r,'red',True)
            panel(x+t*.5,x+pitch*.5,base,top,r,'red',True)
            sash(x,base,t,top-base,r,finish,fan)
        for x in (.028,w-.028):
            bar(x,0,(top+base)*.5,.157,.164,top-base+.286,finish)
    panel(0,w,mid-.481,mid+.47,r,'red')
    for x in np.linspace(.044,w-.044,n+1):
        bar(x,-.031,mid,.151,.159,.866,finish)
    for z in (g+.445,mid-.399,mid+.399,e-.229):bands(w,z,finish)
    skin(0,w,e-.169,e,soot[0])
    bar(w*.5,-.082,e-.08,w+.09,.242,.071,lead)

def edge_lace(a,b,y,S,T,col,r,plain=False):
    w=hypot(b-a,T-S)
    angle=-atan2(T-S,b-a)
    with frame(a,y,S,0,angle):
        box(.5*w,0,.013,w+.084,.153,.146,col)
        box(.5*w,-.081,.058,w+.101,.056,.066,lead)
        box(.5*w,-.095,-.055,w+.051,.059,.058,col)
        if not plain:
            count=max(3,round(w/.167))
            d=w/count
            for j in range(count):
                x=(j+.5)*d
                # Rounded drop and tiny fret at the foot of each scallop.
                box(x,-.026,-.095,d*.93,.067,.081,col)
                beam((x,-.061,-.121),(x,.013,-.121),d*.446,col,10)
                if j%2==0:beam((x,-.075,-.133),(x,-.058,-.133),.019,strap,8)

def gable(x,w,y,z,h,r,j,attic=False):
    with frame(x,y,z):
        b=w/2
        finish=stone[j]
        face([(-b,0,0),(b,0,0),(0,0,h)],r.choice(bricks))
        # Real overlapping clay slips clipped to the raking bargeboards.
        count=max(3,round(h/.104))
        for k in range(count):
            t=k*h/count;u=b*(1.-(t+.036)/h)
            a=-u
            while u-a>.024:
                end=min(a+r.uniform(.196,.245),u)
                if u-end<.075:end=u
                bar((a+end)*.5,-.017,t+.046,end-a-.008,.064,h/count-.008,r.choice(tiles))
                a=end
        if attic:
            with frame(0,-.214,0):
                h0=min(1.041,h*.518)
                sash(0,.201,.983,h0,r,finish,False)
                for X in (-.553,.553):bar(X,-.021,.755,.129,.19,1.278,finish)
                bar(0,-.036,.127,1.384,.262,.126,finish)
        elif j not in (7,8):
            if j==13:
                for direction in (-1,1):
                    strand([(direction*1.009*t*t,-.082,.066+t*.977) for t in np.linspace(0,1,10)],.041,finish)
                beam((0,-.086,.064),(0,-.086,h-.131),.045,finish,7)
            else:
                with frame(0,-.075,h*.417,0,pi*.25):
                    box(0,0,0,.479,.093,.479,finish)
                for k in range(4):
                    a=k*pi*.5+.785
                    beam((.053*cos(a),-.133,h*.417+.053*sin(a)),(.053*cos(a),-.12,h*.417+.053*sin(a)),.044,dark,8)
        end=min(4.811,h*1.8+.99)
        for a,c,S,T in [(-b-.116,0,-.044,h),(0,b+.116,h,-.044)]:
            face([(a,-.177,S),(c,-.177,T),(c,end,T),(a,end,S)],r.choice(roofing))
            face([(a,0,S),(a,end,S),(c,end,T),(c,0,T)],dark)
            edge_lace(a,c,-.144,S,T,oldblue if j==14 else hue[(j+1)%5],r,j<4)
            for d in np.arange(.11,end,.333):
                beam((a,d,S-.013),(c,d,T-.013),.022,roofing[3],5)
        for k in (-1,1):
            face([(k*b,.005,0),(k*b,end,.014),(k*b,end,-.219),(k*b,.005,-.21)],strap)
            beam((k*b,-.177,-.081),(k*b,end,-.081),.081,iron,8)
        beam((0,-.165,h),(0,end,h),.095,clay,8)
        if j%3!=2:
            cyl(0,-.102,h+.126,.042,.231,strap,7,.026)
            sphere(0,-.102,h+.237,.041,.042,.068,iron,8,4)
            cyl(0,-.101,h+.307,.033,.121,iron,6,.002)

def bay(x,w,b,g,e,r,j,simple=False):
    # Jamb plans vary by house pair. The ground floor carries its own
    # stone division where the later veranda spans two different bays.
    depth=1.279 if j in (2,3) else 1.184
    cant=.582 if j<10 or j>=12 else .232
    front=w-2*cant
    n=2 if j<10 or j>=12 else 3
    if simple:e=g+(e-g)*.49-.153
    with frame(x,0,0):
        pts=[(-w*.5,.013),(-front*.5,-depth),(front*.5,-depth),(w*.5,.013)]
        prism(pts,b-.436,g+.09,basecourse)
        for k,(a,c) in enumerate(zip(pts,pts[1:])):
            u,v=a;X,Y=c
            with frame(u,v,0,atan2(Y-v,X-u)):
                t=dist(a,c)
                if simple:
                    panel(0,t,b,g+.506,r)
                    n0=n if k==1 else 1
                    for ix in range(n0):
                        sash(t*(ix+.5)/n0,g+.54,t/n0-.229,e-g-.856,r,stone[j],True)
                    bands(t,e-.154,stone[j])
                else:bayface(t,n if k==1 else 1,b,g,e,stone[j] if j!=5 else white,r,k!=1)
        if not simple:
            # Rectangular returns behind the eaves of a canted bay.
            face([(a,c,e)for a,c in pts],lead)
            box(0,-depth*.5,e-.096,w-.029,depth+.109,.198,lead)
            gable(0,w+.128,-depth-.076,e-.019,min(w*.557,1.989),r,j,j<4)
        else:prism(pts,e-.062,e+.029,lead)


def curl(x,y,z,rx,rz,sign,flip,col):
    spiral=[]
    for k in range(14):
        t=k/13.;a=2.66*pi*t
        spiral.append((x+sign*sin(a)*(1.-.831*t)*rx,y,z+flip*cos(a)*(1.-.831*t)*rz))
    strand(spiral,.013,col)

def iron_lace(x,X,y,z,metal,j):
    w=X-x
    for t,H in ((.057,.052),(.923,.033),(.973,.052)):
        box((x+X)/2,y,z+t,w,.051,H,metal)
    num=max(2,round(w/.69))
    for k in range(num+1):
        X0=x+w*k/num
        box(X0,y,z+.503,.029,.033,.973,metal)
        if k==num:break
        if j==14:
            for dx in (.017,.212,.366,.51):
                if dx>.99*w/num:continue
                strand([(X0+dx+offset,y,z+rise)for offset,rise in [(0,.061),(0,.361),(.073,.514),(0,.59),(0,.962)]],.013,metal)
        else:
            for sign in (-1,1):
                for flip in (-1,1):
                    cx=X0+(w/num)*.5+sign*w/num*.277
                    curl(cx,y,z+.497+flip*.236,w/num*.245,.183,sign,flip,metal)
                strand([(X0+(w/num)*(.5+sign*.178*cos(phi)),y,z+.497+.328*sin(phi)) for phi in np.linspace(0,tau,15)],.013,metal)
            beam((X0+.5*w/num,y-.028,z+.512),(X0+.5*w/num,y+.028,z+.512),.048,metal,6)

def canopy(a,b,g,E,r,j,short=False):
    metal=wrought[[0,0,1,1,4,0,2,3,2,2,5,6,0,0,5][j]]
    d=1.194 if j>3 else 1.294
    h=g+(E-g)*.49
    w=b-a;X=(a+b)*.5
    box(X,-d*.5,h-.094,w,d+.062,.208,stain)
    box(X,-d*.5,h-.026,w+.021,d+.109,.072,lead)
    box(X,-d-.054,h-.147,w+.039,.058,.163,hue[1])
    for rr in np.linspace(a+.127,b-.12,max(3,round(w/.441))):
        box(rr,-d*.5,h-.223,.052,d,.08,r.choice(wrought[:2]))
    iron_lace(a+.063,b-.063,-d+.017,h,metal,j)
    for sign,x in ((1,a+.058),(-1,b-.058)):
        cyl(x,-d,h+(E-h)*.5,.028,E-h+.018,metal,8)
        for t in (.091,.915,E-h-.328):cyl(x,-d,h+t,.049,.072,metal,8)
        if j<4 or j>=10:
            cyl(x,-d,g-.154+.5*(h-g),.037,h-g+.067,metal,8)
            cyl(x,-d,g+.214,.061,.653,metal,8)
            cyl(x,-d,g+.58,.074,.098,metal,8)
        for top in (E-.245,h-.304) if j>=10 or j<4 else (E-.245,):
            if top<h and j<10:continue
            for dx,dz in ((.161,.354),(.39,.228),(.569,.181)):
                curl(x+dx*sign,-d,top-dz,.147,.147,sign,-1,metal)
    if j>=10 and j<14:
        for top in (E-.379,h-.296):
            strand([(X+.482*w*cos(t),-d,top-.841+.794*sin(t))for t in np.linspace(0,pi,18)],.031,metal)
    else:
        for x,X0 in ((a+.083,a+.97),(b-.083,b-.97)):
            beam((x,-d,E-.75),(X0,-d,E-.207),.026,metal,7)
    box(X,-d*.5,E-.102,w+.125,d+.257,.148,roofing[3])
    edge_lace(a-.028,b+.028,-d-.125,E-.165,E-.165,metal,r,j in (2,3))
    if j>=10 or j==5:edge_lace(a+.021,b-.021,-d-.059,h-.211,h-.211,metal if j!=14 else oldblue,r)

def porch(a,b,x,base,g,e,r,j):
    finish=stone[j]
    mid=g+(e-g)*.49
    w=min(1.116,(b-a)-.359)
    sides=.635 if j in (2,3) else 0.
    W=w+2*sides
    A=x-W/2;B=x+W/2
    z=g+.01
    H=min(2.871,mid-g-.387)
    panel(a,A,base,e,r)
    panel(B,b,base,e,r)
    panel(A,B,base,z,r,'wet')
    panel(A,B,z+H,mid+.056,r)
    panel(A,B,mid+.073,e,r)
    with frame(0,-.042,0):
        recess(x,w,z,z+H,.194,finish,dark)
        leaf=doorleaf[j]
        dw=w-.112
        bar(x,.16,z+1.094,dw,.066,2.204,leaf)
        for dx in (-1,1):
            bar(x+dx*w*.5,.034,z+H*.5,.107,.184,H,white if j in (2,3)else r.choice(hue))
            for z0 in np.arange(z+.162,z+H-.112,.312):
                bar(x+dx*(W/2+.097),-.035,z0,.168 if int((z0-g)/.308)%2 else .261,.148,.295,r.choice(ash))
            for t,t0 in [(.489,.626),(1.444,1.074)]:
                a0=x+dx*dw*.238
                bar(a0,.117,z+t,dw*.414,.028,t0,strap if j in (2,3) else leaf)
                bar(a0,.099,z+t,dw*.342,.024,t0-.139,r.choice(pane) if j in (2,3) else leaf)
                if j in (2,3):
                    for h in np.arange(t-t0*.5+.165,t+t0*.5-.066,.177):
                        bar(a0,.078,z+h,dw*.364,.025,.027,leaf)
        bar(x,.127,z+(H+2.216)*.5,w-.081,.017,H-2.213,r.choice(pane))
        for t in (2.203,H-.017):bar(x,.063,z+t,w,.094,.074,white)
        for sign in (-1,1):
            cx=x+sign*dw*.238
            for height,H0 in ((.491,.603),(1.477,1.077)):
                for d0 in (-1,1):
                    bar(cx+d0*dw*.193,.087,z+height,.027,.038,H0,leaf)
                    bar(cx,.087,z+height+d0*H0*.5,dw*.405,.034,.026,leaf)
        bar(x,.074,z+.91,.336,.047,.084,brass)
        sphere(x+dw*.39,.053,z+1.102,.042,.066,.043,brass,8,5)
        box(x,-.066,g-.027,W+.349,.388,.091,tread)
        box(x,-.023,z+H+.119,W+.402,.226,.211,finish)
        bar(x+.303+W*.5,-.087,z+1.476,.084,.062,.174,iron)
        if sides:
            for sign in (-1,1):sash(x+sign*(w+sides)*.5,z+.393,sides-.132,H-.399,r,finish,True)
    # Set the upper French casements into their own forward return.
    with frame(0,-.284,0):
        n=2 if j<4 or j==14 else 1
        t=.707 if n==2 else .981
        for k in range(n):sash(x+(k-(n-1)*.5)*(t+.08),mid+.117,t,e-mid-.625,r,finish)
        if j==14:
            for k in range(2):sash(a+1.32+k*.862,mid+.141,.71,e-mid-.678,r,finish)
    if j<4:
        with frame(x,-.11,e-.044):
            box(0,.635,.673,1.381,1.511,1.546,stain)
            with frame(0,-.342,0):sash(0,.149,.983,1.247,r,lintel)
            gable(0,1.624,-.241,1.468,.737,r,j)
    canopy(a,b,g,e,r,j)


def front(p,q,j,k,f,w,b,random0):
    if j or p['i'] not in IDS:return False
    i=p['i']
    locations=[(idx,H)for idx,H in enumerate(HOUSES) if H[0]==i]
    idx,first=locations[0]
    e=q['profile'][1]
    r=Random(i*89+k+1946)
    z=first[6]
    if k==sides.get(i):
        # The street corner has irregular purple rubble and a single
        # vertical stack of windows behind the chimney breast.
        party=i in (295305457,295305464)
        door=w*.614 if i in (295305458,175457431)else w*.372
        x=door;W=1.18
        if w>6.9 and not party:
            panel(0,x-W*.5,b,e,r)
            panel(x+W*.5,w,b,e,r)
            Z=b
            for t in (z+1.086,z+4.691):
                panel(x-W*.5,x+W*.5,Z,t,r)
                sash(x,t,W,1.837,r,stone[idx])
                Z=t+1.837
            panel(x-W*.5,x+W*.5,Z,e,r)
        else:panel(0,w,b,e,r)
        for x in (.13,w-.13):
            for t in np.arange(z-.996,e-.121,.281):bar(x,-.033,t,.348 if int(t/.278)%2 else .235,.148,.27,r.choice(ash))
        for t in (z+.144,z+3.679):bands(w,t,stone[idx])
        bar(w/2,-.031,e-.077,w+.065,.125,.17,lead)
        rainpipe(.408,-.158,b+.261,e,r,False)
        return True
    if i in FRAME:
        if k in ((11,12,13) if i==FRAME[0] else (1,2,3)):
            bayface(w,2 if k in (12,2)else 1,b-.199,z,e,stone[idx],r)
            if k==12 or k==2:
                gable(w*.5,w+1.444,-.091,e,1.953,r,idx,True)
            return True
        if k in (10,4):
            panel(0,w,b,e,r);return True
    if k!=first[1]:return False
    # The surveyed street station and the opening share one axis. Only
    # the wall, and never the flight, rotates into the surveyed footprint.
    for m0,(j,H) in enumerate(locations):
        _,k,turn,s,t,d,g,gate=H
        a=m0*w/len(locations);c=(m0+1)*w/len(locations)
        qx,qy,_=route('Woodland Road').world((gate,-d))
        door=((qx-f[0])*(f[2]-f[0])+(qy-f[1])*(f[3]-f[1]))/w
        E=e-(.365 if len(locations)>1 and m0 else .0)
        if E<e:panel(a,c,E,e,r)
        bottom=min(b,g-1.672)
        if i in FRAME:
            porch(a,c,door,bottom,g,E,r,j)
        else:
            wide=3.434 if j<4 else 3.208 if j<10 else 3.384
            if j==14:
                # Bonheur: short bay on the left under an uninterrupted
                # veranda. The right-hand two-storey gable has blue lace.
                turn=True
                bay(a+1.813,3.036,bottom,g,E,r,j,True)
            width=min(wide,c-a-2.661)
            x=(c-.339-width*.5) if turn else (a+.339+width*.5)
            lo,hi=(a,x-width/2) if turn else (x+width/2,c)
            if door-1.24<lo:lo=min(door-.808,lo)
            if door+1.24>hi:hi=max(door+.808,hi)
            porch(lo,hi,door,bottom,g,E,r,j)
            panel(a if not turn else hi,lo if not turn else c,bottom,E,r)
            bay(x,width,bottom,g,E,r,j)
            a0=a+.159 if not turn else c-.159
            for zz in np.arange(g-.744,E-.156,.287):
                bar(a0,-.037,zz,.267 if int(zz/.288)%2 else .349,.155,.274,r.choice(ash))
        if not turn or len(locations)==1:
            x=c-.102 if not turn else a+.102
            rainpipe(x,-.174,g-.509,E,r,j%3==0,hoppers=(g+3.572,))
        bar((a+c)*.5,-.054,E-.114,c-a+.027,.176,.173,lead)
    return True
