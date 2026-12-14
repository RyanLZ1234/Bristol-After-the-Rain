"""Park Street roof survey. Install immediately before terrace.build().
All distances in metres in the frame of each individual party wall plot.
Ridge heights from city.json, revised massing, and sources in rooftops_refs.txt.
"""
from math import pi,hypot,atan2
from random import Random
from kit import frame, face, mesh, box, cyl, beam
import terrace as t

_original = getattr(t,'_original_park_roof',t.roof)
_excluded={352139899,263601063,436318796,436318793,292008217,217601549,
           724180495,295034133,1379193377,160205288}
_flat={553633781,277783073,277783074,277783078,265348912,277783075,
       190054084,553633782,190054103,296347557,190054104,190054105,
       190054108,190054080,414502922}
_gallery={277783064,191952473,191952471,190054112}
_pantile={190054085,511355833,190054086,190054088,296347556,190054090,
          190054091,186312017,186312047,186312024,186312033,186310130,
          186310153,186312026,186312025,186312028,296347558}
_mansard=_pantile|{190054092,190054093,190054095,190054096,190054097,
                   186312014,186312043,186310108,186312046,186312018,
                   186312036,186312021,186312020,186312031,186312034,
                   186312041,186312030,190054109,190054081,190054101}
_hip={186312029,277783063}
def build():
    t._original_park_roof=_original
    t.roof=roof

def strip(x,width,a,b,offset,thick,mat):
    y,z=a
    dy,dz=b[0]-y,b[1]-z
    with frame(x,y,z,roll=atan2(dz,dy)):
        box(0,hypot(dy,dz)*.5,offset,width,hypot(dy,dz)+.015,thick,mat)

def pantiles(w,a,b,r,base):
    # Rounded, overlapping clay courses on the exposed street-facing pitch.
    # A continuous underlay closes the deck behind the sloped tile ends.
    length=hypot(b[0]-a[0],b[1]-a[1])
    nc,nr=max(2,round((w-.27)/.246)),max(2,round(length/.328))
    verts=[];polys=[];mats=[]
    colors=[base]*12+[t.M(c,'slate') for c in ('774533','9C5F44','634133','714336')]
    with frame(.135,a[0],a[1],roll=atan2(b[1]-a[1],b[0]-a[0])):
        for k in range(nr):
            y0=length*k/nr
            y1=length*(k+1)/nr+.017
            for j in range(nc):
                material=r.choice(colors)
                start=len(verts)
                for u,z in [(0,.018),(.39,.014),(.69,.055),(.86,.056),(1,.023)]:
                    x=(j+u)*(w-.27)/nc
                    verts.extend([(x,y0,z+.012),(x,y1,z-.004)])
                for v in range(start,start+8,2):
                    polys.append((v,v+2,v+3,v+1))
                    mats.append(material)
        mesh(verts,polys,mats)

def dormer(x,y,z,w,h,r):
    # Retain a recessed reveal in front of the leadwork and a double-hung sash.
    with frame(x,y,z):
        d=r.uniform(1.16,1.37)
        box(0,.5*d,h*.5,w,d,h,t.LEAD)
        glass=r.choice(t.GLAZES)
        timber=r.choice([t.WHITE,t.IVORY,t.WHITE,t.SILL])
        box(0,-.025,h*.49,w-.126,.064,h-.15,t.INK)
        box(0,-.064,h*.502,w-.205,.023,h-.202,glass)
        for sign in (-1,1):
            xx=sign*(w*.5-.085)
            box(xx,-.077,h*.495,.086,.119,h-.067,timber)
            for b in (.11,.61):
                box(sign*(w*.5+.008),b,h*.5,.025,.031,h,t.LEAD)
        for f in [0.066,.494,.938]:
            box(0,-.095,h*f,w-.125,.069,.065,timber)
        for u in ([-.16,.16] if r.random()<.61 else [0]):
            box(u*(w-.19),-.094,h*.5,.023,.033,h-.173,timber)
        box(0,-.092,.059,w+.073,.263,.074,t.IVORY)
        box(0,.5*d-.052,h-.012,w+.106,d+.245,.079,timber)
        box(0,.5*d-.075,h+.044,w+.174,d+.312,.051,t.LEAD)
        box(0,-.219,h+.014,w+.178,.043,.064,t.IRON)

def stack(x,y,height,r,weathered,several,aerial):
    pots= r.choice([4,5,5,6]) if several else r.choice([2,3,4])
    d=pots*.343+.17
    wall=r.choice([weathered,t.SILL,t.M('A49B88','render'),t.M('BFB298','render')])
    top=r.choice([t.BRICK,t.BRICK,t.SOOT,t.M('64443A','brick')])
    with frame(x,y,0):
        box(0,0,height*.5-.055,.58,d,height+.11,wall)
        box(0,0,height-.208,.63,d+.052,.055,t.SOOT)
        box(0,0,height-.094,.692,d+.133,.188,top)
        # Stepped oversailing masonry courses below the flaunching.
        box(0,0,height-.122,.724,d+.16,.037,top)
        box(0,0,height-.496,.608,d+.021,.024,t.SOOT)
        box(0,0,height+.015,.724,d+.152,.053,t.SOOT)
        # Mortar haunching. Black recessed throats, thick red-clay rims, buff repairs.
        box(0,0,height+.058,.46,d-.012,.081,t.KERB)
        pot=t.M(r.choice(['804831','945B40','734533','764D3A']),'trim')
        base=.064+height
        nominal=r.uniform(.384,.565)
        for k in range(pots):
            yy=(k-(pots-1)/2)*.343
            ht=nominal*r.uniform(.91,1.11)
            glaze=pot if r.random()<.873 else t.M('C9955F','trim')
            cyl(0,yy,base+ht*.5,.148,ht,glaze,10,.111)
            cyl(0,yy,base+ht*.14,.152,.033,glaze,10)
            cyl(0,yy,base+ht-.014,.126,.056,glaze,10)
            cyl(0,yy,base+ht+.016,.092,.006,t.INK,10)
            if r.random()<.044:
                for j in range(3):
                    cyl(0,yy,base+ht+.038+j*.055,.086,.065,t.SOOT,8)
                    cyl(0,yy,base+ht+.069+j*.055,.138,.023,glaze,10)
        if aerial:
            for zz in (height-.518,height-.239):
                box(0,-.5*d-.035,zz,.075,.155,.034,t.IRON)
            with frame(0,-.5*d-.076,height,r.uniform(-1.19,.667)):
                cyl(0,0,.447,.017,2.23,t.LEAD,6)
                box(0,0,1.519,.025,1.42,.022,t.IRON)
                for j in range(8):
                    box(0,-.62+j*.174,1.531,.66-j*.038,.016,.019,t.LEAD)

def plant(w,d,r):
    # Low post-war ventilator housings with repeated rows of louvres.
    if w<2.4:return
    with frame(w*r.uniform(.434,.581),d*r.uniform(.583,.819),0,r.choice((0,0,pi/2))):
        box(0,0,.063,2.12,1.26,.126,t.KERB)
        box(0,0,.443,1.89,1.14,.64,t.LEAD)
        box(0,0,.762,1.94,1.21,.066,t.SILL)
        box(0,-.583,.437,1.756,.031,.51,t.INK)
        for k in range(6):
            box(0,-.62,.236+k*.076,1.778,.078,.027,t.LEAD)
        for x in ((-.465,.465) if r.random()<.8 else (0.,)):
            cyl(x,0,.807,.365,.047,t.IRON,12)
            cyl(x,0,.844,.113,.047,t.LEAD,8)
            for j in range(5):
                box(x,0,.842,.725,.016,.018,t.LEAD,pi*j/5)
    if w>5.4:
        for j in range(2):
            xx=1.1+j*.61
            cyl(xx,d*.39,.5,.169,1.,t.LEAD,9)
            cyl(xx,d*.39,.966,.224,.081,t.IRON,10)
        if r.random()<.52:
            for j in range(6):
                cyl(.245+j*(w-.49)/5,.77,.505,.023,1.01,t.LEAD,6)
            for zz in [.574,1.003]:box(w*.5,.77,zz,w-.43,.045,.044,t.LEAD)

def cheek(x,pts,m):
    # Coped fire wall above the common rafter line, solid rather than a tube.
    for a,b in zip(pts,pts[1:]):
        y,z=a;v,h=b
        verts=[(u,p,q) for u in (x-.078,x+.078) for p,q in
               ((y,-.053),(v,-.053),(v,h+.181),(y,z+.181))]
        mesh(verts,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),
                    (2,3,7,6),(3,0,4,7)],m)
        strip(x,.208,a,b,.207,.063,t.SOOT)
        strip(x,.401,a,b,.034,.041,t.LEAD)

def roof(w,d,h,rise,r,m,i,hero=True):
    if not hero or i in _excluded or t.TERRACE[i][0]!='P':
        return _original(w,d,h,rise,r,m,i,hero)
    r=Random(i+5274)
    p=t.TERRACE[i][-1]
    west=p[1][1]>p[0][1]
    mansard=i in _mansard
    pantile=i in _pantile
    d=min(d,15.84)
    with frame(0,0,h):
        parapet=r.uniform(.416,.663) if i not in _gallery else .633
        box(.5*w,.024,parapet/2,w,.326,parapet,m)
        box(.5*w,.019,parapet+.025,w,.39,.066,t.SOOT)
        box(.5*w,.017,parapet+.072,w-.014,.415,.063,t.SILL)
        box(.5*w,.317,.028,w,.281,.056,t.LEAD)
        box(.5*w,d-.126,.122,w,.221,.251,m)
        box(.5*w,d-.126,.267,w,.281,.062,t.KERB)
        if i in _flat:
            box(w/2,d/2,.045,w-.34,d-.686,.081,t.M('53504C','slate'))
            plant(w,d,r)
            return
        if d<2.9:return
        u=.459 if d<4 else r.uniform(.781,1.132)
        v=d-.207
        # Recess the roof behind the cornice and drain the gutter into a lead box.
        if u>.6:
            box(.5*w,.5*(u+.446),.014,w-.08,u-.378,.039,t.LEAD)
            for x in (.102,w-.102):
                box(x,u/2,.5*parapet,.174,u,parapet,m)
                box(x,u/2,parapet+.044,.213,u,.088,t.SOOT)
        mid=.5*(u+v)
        slate=t.M(r.choice(['454649','514E4C','57585C','494848','535253']),'slate')
        clay=t.M(r.choice(['734533','69463A','8B4D34','65473B']),'slate')
        deck=clay if pantile else slate
        # Edge mansards can be partly hidden from the 1 m DSM by the parapet.
        # Preserve eaves, allow a minimum shoulder to clear a small attic sash.
        peak=max(rise,1.771 if mansard else 1.05)
        if i in _hip:
            cut=min(w*.34,d*.32)
            mesh([(0,u,-.02),(w,u,-.02),(w,v,-.02),(0,v,-.02),
                  (cut,mid,peak),(w-cut,mid,peak)],
                 [(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],slate)
            for x,xx in [(0,cut),(w,w-cut)]:
                for y in (u,v):beam((x,y,.01),(xx,mid,peak),.081,t.LEAD,7)
            beam((cut,mid,peak),(w-cut,mid,peak),.093,t.SOOT,8)
            return
        double=(west and d>8.85) or (d>13.18 and i not in _gallery)
        prof=[(u,.028)]
        if i in _gallery:
            prof += [(u+2.08,peak-.16),(mid,peak),(v-1.9,peak-.144)]
        elif double:
            a=(u+mid)/2
            b=(v+mid)/2
            if mansard:prof.append((u+min(1.31,.57*peak),peak*.778))
            prof += [(a,peak),(mid,.173),(b,peak*r.uniform(.805,.994))]
        elif mansard:
            run=min((v-u)*.234,peak*.615)
            prof += [(u+run,peak*.744),(mid,peak),(v-run,peak*.746)]
        else:prof += [(mid,peak)]
        prof.append((v,.036))
        for k,(a,b) in enumerate(zip(prof,prof[1:])):
            y,z=a;yy,zz=b
            face([(0,y,z),(w,y,z),(w,yy,zz),(0,yy,zz)],deck)
            if k==0 and pantile:pantiles(w,a,b,r,deck)
            elif k==0 or (mansard and k==len(prof)-2):
                count=max(1,round(hypot(yy-y,zz-z)/.269))
                for j in range(count):
                    f=j/count
                    box(.5*w,y+(yy-y)*f,z+(zz-z)*f+.003,w-.25,.031,.021,slate)
            if k:
                if z>zz and z>prof[k-1][1]:
                    beam((0,y,z+.039),(w,y,z+.039),.093,clay if pantile else t.LEAD,9)
                else:
                    box(w/2,y,z+.031,w,.16,.068,t.LEAD)
        cheek(.081,prof,m)
        if w>1.12:cheek(w-.081,prof,m)
        if w<2.18:return
        if mansard or i in _gallery or (peak>1.51 and r.random()<.294):
            n=1 if w<4.49 else 2 if w<9 else 3
            width=min(r.uniform(1.226,1.571),w/n*.55)
            ht=min(r.uniform(1.345,1.535),peak*.644)
            spacing=r.uniform(.879,1.023)
            for j in range(n):
                x=.5*w+(j-.5*(n-1))*w/n*spacing
                if i==186312031 and j==0:continue
                dormer(x,u-.086,.237,width,ht,r)
        if i in _gallery:
            x=.387 if west else w-.387
            if i in (191952473,190054112):stack(x,mid,peak+.628,r,m,True,False)
            return
        # Single common party stack, seen as a staggered row from the bottom of the hill.
        x=.328 if west else w-.328
        if i!=186312031:
            stack(x,min(d*.42,3.15),peak+r.uniform(.592,1.185),r,m,
                  mansard or r.random()<.36,r.random()<.244)
        if d>8 and r.random()<.587:
            stack(x,d*.756,peak+r.uniform(.258,.773),r,m,False,False)
        if d>7.5:
            # The base of the vent always extends down to the roof slab.
            x=w*r.uniform(.385,.58)
            y=d*.773
            z=next(a[1]+(b[1]-a[1])*(y-a[0])/(b[0]-a[0]) for a,b in zip(prof,prof[1:]) if a[0]<=y<=b[0])
            cyl(x,y,.5*(z+.624),.098,z+.624,t.IRON,8)
            cyl(x,y,z+.649,.153,.049,t.LEAD,8)
