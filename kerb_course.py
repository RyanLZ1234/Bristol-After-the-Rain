"""Pennant edge course on the near streets, in National Grid metres.
Curvature and physical stone length are independent. The narrow head has
a rolled arris, locally broken by pitching and end damage. Both sides of
the street use the same original kerb strings, road to the right.
"""
from kit import *
from street_curve import sweep,bias,fair_tail
import bridge_grade as bg

CHAINS={76,77,79,86,87,99,104,105,109,110,115,120,122,137,144,151,157,163,164,189,150,153,168,169,180,188}

def granites():
    return [mat('Pennant granite  /  '+h,h,'stone.kerb') for h in
        ('898780','837F7A','817E74','928B7F','7B786E','79756D','968F80','928A81')]
def draw(seg,number,colours):
    from crossing_ramps import lip,local
    from park_grade import lip as park_lip
    import george_grade as gg
    # Divide the curve by a tape laid on the top edge. In particular, the
    # 130 mm source pins near area railings are not 130 mm-long kerbstones.
    rnd=random.Random(947256+number*51)
    grout=[mat('Kerb sand  /  '+c,c,'foot.sand') for c in
           ('756F60','7E796C','605E53','9F9480','58544A','948F7F')]
    chip=mat('Chisel shadow','69625B','stone.kerb')
    vertices=[];faces=[];mats=[];depth=[];station=[];wrap=[]
    def pack():
        if not faces:return
        # Retain the true bed and longitudinal coordinates on slopes.
        # The bedding planes in Pennant turn with the individual blocks.
        key=('01  /  Terrain & streets','Pennant granite  |  coursed '+str(number))
        setgroup(*key)
        mesh(vertices,faces,mats)
        obj=commit(key)
        for name,values in [('Pennant / depth',depth),('Pennant / chainage',station),('Pennant / wrap',wrap)]:
            attr=obj.data.attributes.new(name,'FLOAT','POINT')
            attr.data.foreach_set('value',np.asarray(values,dtype='f'))
        setgroup('01  /  Terrain & streets','Pennant granite  |  kerbstones')
        from park_grade import paint_attribute
        paint_attribute(obj,number,vertices)
        vertices.clear();faces.clear();mats.clear();depth.clear();station.clear();wrap.clear()
    def emit(pieces):
        if len(pieces)<2:return
        run=sweep(pieces,step=.361,limit=.041,turn=.044)
        if len(run)<2:return
        S=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(np.array(run)[:,:2],axis=0),axis=1))]
        stop=S[-1]
        if stop<.026:return
        def joint(t):
            r=random.Random(23573+number*137+round(t*3001.))
            w=r.choice([.00128,.00146,.00193,.00221,.00255,.00298,.00473,.00521])
            lean=r.uniform(-.018,.025)
            skew=r.uniform(-.035,.041)
            return w,lean,skew,r.choice(grout),r.uniform(.0012,.0057)
        def at(t):
            i=np.searchsorted(S,t)
            i=max(1,min(len(run)-1,i))
            return bias(run[i-1],run[i],(t-S[i-1])/(S[i]-S[i-1]))
        start=0.;count=0
        while start<stop-.004:
            heads=(.909,.925,.913,.893,.762,.854,.973,.582,.934,.915)
            if number in (76,104):
                s0,d0=local(at(start))
                if -6.18<s0<7.813 and 4.081<d0<9.136:
                    heads=(.314,.387,.414,.412,.291,.368,.449,.318,.323)
            b=min(stop,start+rnd.choice(heads))
            if stop-b<.244:b=stop
            left,right=joint(start),joint(b)
            c,d=start+left[0],b-right[0]
            if d-c<.012:break
            # Continuous short radius nosing, worn at different heights.
            delta=rnd.uniform(.0,.0046)
            shifts=[rnd.uniform(-.0025,.0028),rnd.uniform(-.0027,.0025)]
            marks=[c,*[t for t in S[np.searchsorted(S,c):np.searchsorted(S,d)]
                             if c+.012<t<d-.012],d]
            hit=rnd.random()<.216 and d-c>.3
            hollow=0.;mid=0.;half=.1
            if hit:
                mid=rnd.uniform(c+.102,d-.103)
                half=rnd.uniform(.023,.109);hollow=rnd.uniform(.004,.024)
                half=min(half,mid-c-.015,d-mid-.015)
                marks=[t for t in marks if abs(t-mid)>.94*half]
                marks=sorted(marks+[mid-half,mid-.32*half,mid+.195*half,mid+half])
            # Body and haunch remain below each visible stone. A 4-7 mm
            # joint ends at the bedding rather than opening to the sky.
            body=rnd.choice(colours)
            base=len(vertices)
            detailed=number in (79,109,110,115,120,122,76,86,104,144,151,157,163,189)
            if detailed:
                marks=[marks[0]]+[float(q) for p,w in zip(marks,marks[1:])
                       for q in np.linspace(p,w,ceil((w-p)/.076)+1)[1:]]
            N=15 if detailed else 8
            rad=random.Random(int(74935*(start+.0035))+73*number)
            # Most exposed faces are close to flush. Sometimes one plane
            # of the bedding has separated, most often on a short run
            # near an end. Cutting every stone into horizontal strips
            # reads as a repeating architectural moulding in raking light.
            finish=rad.choice([.029,.039,.047,.064,.081,.122,.153,.18,.752])
            planes=[rad.uniform(-.0017,.0011)*finish for _ in range(7)]
            score1=rad.uniform(.00021,.0053)*finish
            score2=rad.uniform(.0001,.0037)*finish
            lower=rad.uniform(.097,.332);upper=rad.uniform(.527,.813)
            edge_style=rad.uniform(.0047,.0253)
            pocket=rad.uniform(-.174,1.081)
            size=rad.uniform(.043,.236)
            az=rad.uniform(-.91,1.05)
            curve=rad.uniform(.038,.151)
            slant=rad.uniform(-.023,.023)
            scrape=rad.uniform(.001,.0074)*finish
            depth0=rad.uniform(.045,.897)
            lean=rad.uniform(-.0031,.00137)
            raking=rad.uniform(-.0027,.0017)
            offset=rad.uniform(-28,73)
            if detailed and d-c>.129:
                # The end softening occurs over a few millimetres. The
                # transverse sweep of the road is much coarser than that.
                marks=[c,c+.0076,*[x for x in marks[1:-1] if c+.0142<x<d-.0142],d-.0081,d]
            scallops=[]
            if detailed:
                # Shorter knocks than the wheel-strike above. They take a
                # slice out of the curved arris, not a length of the bed.
                weather=random.Random(937172+543*number+int(c*737.))
                for j in range(weather.choice([0,1,2,2,2,3,4,5])):
                    centre=c+(d-c)*weather.uniform(.026,.978)
                    width=weather.uniform(.014,.056)
                    scallops.append((centre,width,weather.uniform(.0014,.0103),weather.uniform(.66,1.42)))
                if number in (79,109,76,104,120,122):
                    marks=[marks[0]]+[float(t) for m,M in zip(marks,marks[1:])
                                      for t in np.linspace(m,M,ceil((M-m)/.0169)+1)[1:]]
            fray=rad.uniform(.00021,.00348)
            for i,t in enumerate(marks):
                x,y,z,U,V=at(t)
                f=(t-c)/(d-c)
                mis=shifts[0]*(1-f)+shifts[1]*f
                end=left[4] if not i else right[4] if i==len(marks)-1 else 0.
                u=(t-mid)/half
                lost=hollow*max(0.,1.-abs(u))**.59*max(.41,1.+az*u)
                nick=sum(z0*max(0.,1.-abs((t-pos)/width0)*(k if t>pos else 1.))**.693
                         for pos,width0,z0,k in scallops)
                lost+=nick
                fall=(lip(x,y) if number in (76,104) else 0.)+(park_lip(x,y) if number in (104,144,151,157,163,164,189) else 0.)
                if number==153:fall+=gg.gate_lip(*gg.loc(x,y))
                top=.1354+delta+.0012*sin(t*7.431)-end-fall
                if number in (79,109):
                    from road_skin import footway
                    s0,q=bg.local((x,y))
                    if abs(s0)<5.6 and -82.577<q<-23.424:
                        H=footway().height(x-.118*V,y+.118*U,z+.126)
                        if H is not None and -.061<H-z<.246:
                            target=H-z+.0058+delta*.629-end*.571
                            ratio=min(1.,(-q-23.424)/1.069,(82.577+q)/.598)
                            top+=ratio*(max(.047,target)-top)
                skin=min(edge_style*max(.31,1.+.226*sin(t*11.15+offset)+.26*sin(t*3.178)+
                         .117*sin(t*46.8+offset)+.063*sin(t*63.73))+.213*nick,top*.467)
                lost=min(lost,top*.28)
                h0=top-skin-lost
                split=[]
                if detailed:
                    centre=depth0+curve*sin(f*3.761+offset)
                    fragment=max(0.,1-abs((f-pocket)/size))**.491
                    for k,q in enumerate([.059,lower,lower+.054,.42,.481,upper,upper+.052,.93]):
                        relief=sin(t*9.62+offset)*.0149+rad.uniform(-.008,.008)
                        relief+=slant*(f-.5)+.012*sin(6.31*f+.711*k)
                        h=h0*(q+relief)
                        cut=fragment*(score1 if k==1 else score2 if k==5 else 0.)
                        cut+=scrape*max(0.,1.-abs(q-centre)/.24)*fragment
                        rake=(1.-q)*lean+q*raking
                        split.append((.076+planes[k%7]*fragment+rad.uniform(-.00036,.00041)-cut+rake,h))
                else:split=[(.076,h0*.478)]
                for j,(v,h) in enumerate([(.073,-.049),*split,(.076,h0),
                     (.076-skin*.259-lost*.381,top-skin*.396-lost*.381),(.076-skin*.917-lost,top-.0011-lost*.073),
                     (-.073,top),(-.088,top-.009),(-.083,-.019)]):
                    if 0<j<N-3:
                        h+=rad.uniform(-.00072,.00069)
                    r=v+mis+.00111*sin(23.71*t+j*.068)+rad.uniform(-.00066,.00069)
                    along=0.
                    if end:
                        gap,tilt,skew,_,_=left if not i else right
                        along=tilt*(h-.069)+skew*r
                        wear=fray*rad.uniform(.118,1.)*(.91 if j>0 else .18)
                        along+=(1. if not i else -1.)*wear
                        if 0<j<N-3:r-=wear*.486
                        along=max(-.0058,min(.0058,along))
                    vertices.append((x+r*V+along*U,y-r*U+along*V,z+h))
                    depth.append(top-h-end);station.append(t+along+offset)
                    # Unroll the surface over the arris. A light quartz
                    # grain can continue from the top to the exposed face.
                    wrap.append((.076-v)-(top-h))
                if i:
                    k=len(vertices)-2*N
                    for j in range(N):
                        l=(j+1)%N
                        faces.append((k+j,k+N+j,k+N+l,k+l))
                        mats.append(chip if j==N-5 and lost>.01 else body)
            n0=len(vertices)-N
            faces.extend([tuple(range(base,base+N)),tuple(range(n0+N-1,n0-1,-1))])
            mats.extend([chip,chip])
            # The grit-filled joint follows the vertical profile of both ends.
            if b<stop-.002:
                x,y,z,U,V=at(b)
                k=len(vertices)
                fall=(lip(x,y) if number in (76,104) else 0.)+(park_lip(x,y) if number in (104,144,151,157,163,164,189) else 0.)
                if number==153:fall+=gg.gate_lip(*gg.loc(x,y))
                gap,tilt,skew,M,worn=right
                z0=top-.00139
                r0=rad.uniform(.0724,.0754)
                inset=rad.uniform(.00041,.0047)
                sand=[(r0,-.037),(r0-inset,z0*.43),(r0,z0-min(.019,z0*.33)),
                      (r0-.012,z0-.0014),(.033,z0),(-.079,z0-.0017)]
                for h in (-gap-.009,gap+.009):
                    for v,l in sand:
                        h0=h+tilt*(l-.069)+skew*v
                        vertices.append((x+v*V+h0*U,y-v*U+h0*V,z+l))
                        depth.append(.136-l);station.append(t+offset);wrap.append((.076-v)-(.136-l))
                for j in range(len(sand)-1):
                    h=k+j+len(sand)
                    faces.append((k+j,h,h+1,k+1+j));mats.append(M)
            start=b;count+=1
            if len(faces)>31000:pack()
    # The source also contains closing chords across the stacked roadway.
    # They would be cross-traffic barriers. Keep the bridge exclusions.
    import row_public,parkbed
    pts=np.asarray(seg);xy=bg.local(pts)
    track=[]
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        x,y,z=a;u,v,w=b
        omit=23<xy[i,0]<36 and 8.91<abs(xy[i,1])<9.1
        if -369<x<-320 and 114<y<151:
            s,t=parkbed.local([(x+u)*.5,(y+v)*.5])
            if -10.4<s<19.74 and abs(t-row_public.track(s))<1.067:omit=True
        if omit:
            emit(track);track=[]
        elif hypot(x-u,y-v)>.003:
            if not track:track=[a]
            track.append(b)
    emit(track);pack()
