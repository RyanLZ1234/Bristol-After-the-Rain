"""Segmental paving laid over the dropped crossings.
Apertures, closures and service plates are cut on the same terrain as
the triangles walked by the camera. The access covers are estimates.
"""
from math import sin,cos,pi
from random import Random
import bridge_grade as g
from road_skin import clip,footway,Inlay
from foot_paving import material

def build():
    from kit import mat
    R=Random(196387)
    from paving_stone import Course,stone,sand,cuts as boundaries,subtract,clean
    warm=[stone(v) for v in ('796F61','756855','82786A','7C7268','766C5E','756A5A','897765')]
    cool=[stone(v) for v in ('767168','81786D','767065','7D7569','837771','837D71','776D64')]
    light=[stone(v) for v in ('978979','917E70','958676','8C7D70','A18B73','987D6B')]
    ash=[stone(v) for v in ('756B5E','85776E','786D64','635C55')]
    soil=sand('7A715F');gap=sand('493F30')
    seam=sand('373128')
    frame=mat('Duct cover • iron edge','554F4A','iron')
    lead=mat('Duct cover • zinc','837D6F','metal')
    oxide=mat('Duct cover • oxidised hinge','845537','rust')
    lid=mat('Duct cover • concrete insert','89867A','foot.block')
    s=footway()
    def project(p):return g.world(p[0],-p[1],17.943)
    for j,side in [(-1,'Restore'),(1,'Pizzarova')]:
        tiles=Inlay('Pavers • Unity Street  /  '+side+' crossing',s)
        course=Course("Solids • corner of "+side,413967+j)
        from seam_growth import Colony
        def exposure(X,Y):
            x,y=g.local((X,Y));y=-y
            joint=(abs(y-7.363)<.084 and j>0) or (abs(y-8.48+.047*x)<.091 and j<0)
            bollard=any((x-q)**2+(y-t)**2<.066 for q,t in ((4.23,7.65),(5.38,5.68),(7.72,5.61),(-3.1,6.8),(-4.8,5.09)))
            return .677 if bollard else .49 if joint else .317 if y>8.689 else .028
        seeds=Colony(side,200178+j,exposure=exposure)
        course.wet=exposure
        if j==-1:
            # A course against the stone flags. A fan of warm-brown repairs
            # meets a cooler, more sheltered field in front of the door.
            reg=(-7.696,-1.845,4.29,8.873)
            cuts=[(-.047,-1.,8.479),(.789,-1.,13.27)]
        else:
            reg=(3.522,9.452,4.233,9.743)
            cuts=[(.452,-1.,6.221)]
        start,end,north,south=reg
        def area(points,m,z,trim=True):
            if trim:
                for line in cuts:
                    points=clip(points,line)
                    if len(points)<3:return
            tiles.patch(points,m,z,project)
        def rect(a,b,c,d,m,z=.0033,trim=True):
            if b-a>.002 and d-c>.002:
                area([(a,c),(b,c),(b,d),(a,d)],m,z,trim)
        rect(*reg,soil,.00178)
        # Project the back edge of the small stones on the curved kerb
        # haunch instead of allowing squared-off corners to show in front.
        from crossing_ramps import strings
        from street_curve import sweep
        line=strings()[int(j>0)]
        sidecuts=[]
        for sx,sy,_,u,v in sweep([(x,y,0.) for x,y in line],step=.282,limit=.041,turn=.137):
            if sx<start-1.541 or sx>end+1.541 or sy>south+.48:continue
            sidecuts.append((v,-u,-v*sx+u*sy-.0778))
        panels=([(4.914,6.573,.817,.617,-.022,False),(5.823,6.989,.457,.362,-.065,True),
                 (7.515,8.191,.534,.416,-.04,False)] if j>0 else
                [(-6.412,5.461,.531,.416,.009,True),(-3.433,7.724,.356,.437,.088,False)])
        tools=[]
        for x,y,W,D,A,T in panels:
            if T:continue
            v=sin(A);u=cos(A)
            box=[(x+a*u-b*v,y+a*v+b*u) for a,b in
                 [(-W/2,-D/2),(W/2,-D/2),(W/2,D/2),(-W/2,D/2)]]
            tools.append(list(boundaries(box)))
        if j>0:tools.append(list(boundaries([(3.949,7.299),(9.465,7.299),(9.465,7.428),(3.949,7.428)])))
        h=.1062;w=.2124
        def place(a,b,c,d):
            a=max(a,start);b=min(b,end);c=max(c,north);d=min(d,south)
            if b-a<.019 or d-c<.02:return
            a+=R.uniform(.0011,.0024);b-=R.uniform(.0012,.0026)
            c+=R.uniform(.001,.0023);d-=R.uniform(.001,.0024)
            x=(a+b)*.5;y=(c+d)*.5
            band=warm if j<0 else cool
            if (j<0 and x<-5.35 and y<7.067) or (j>0 and 5.239<x<6.319 and 5.043<y<7.41):
                band=light
            if R.random()<.037:band=ash
            m=R.choice(band)
            ring=[(a,c),(b,c),(b,d),(a,d)]
            for plane in cuts+sidecuts:
                ring=clip(ring,plane)
                if len(ring)<3:return
            pieces=[ring]
            for tool in tools:pieces=[cut for poly in pieces for cut in subtract(poly,tool)]
            sinks=.00183*sin(x*2.344+y)*cos(y*2.786-x*.415)
            for p in pieces:
                poly=[project(pt)[:2] for pt in p]
                course.put(poly,17.931,m,.00626+sinks,.159,.0236,mark=seeds.look)
        # Short stretcher courses against the swept kerbs. Beyond the drain,
        # alternate perpendicular pairs in a 2:1 herringbone field.
        split=6.431 if j<0 else 7.34
        edge=start if j<0 else end
        join=start+10*w if j<0 else end-10*w
        h0=min(join,edge);h1=max(join,edge)
        for i in range(20):
            a=h0+i*h
            for k in range(-1,28):
                c=north+(k+.5*(i%2))*w
                place(a,a+h,c,min(c+w,split))
        for a0,b0,c0 in ([(join,end,north),(start,join,split)] if j<0 else
                         [(start,join,north),(join,end,split)]):
            ni=round((b0-a0)/h)+2;nj=round((south-c0)/h)+2
            for iy in range(-1,nj):
                for ix in range(-1,ni):
                    o=(ix-iy)%4
                    if o not in (0,3):continue
                    a=max(a0,a0+ix*h);b=min(b0,a0+(ix+1+(o==0))*h)
                    c=max(c0,c0+iy*h);d=min(south,c0+(iy+1+(o==3))*h)
                    place(a,b,c,d)
        # Drain strip. Keep the inlet and the two bordering cuts separate.
        if j>0:
            y=7.364
            rect(3.989,9.451,y-.069,y+.068,seam,.00533)
            for n in range(12):
                x=4.008+n*.455
                c=R.choice(ash)
                rect(x,x+.45,y-.065,y-.018,c,.00716)
                rect(x,x+.45,y+.012,y+.064,c,.00716)
                if n in (2,5,7,9):
                    for k in range(15):
                        xx=x+.016+k*.03
                        rect(xx,xx+.009,y-.018,y+.012,frame,.00569)
        # Galvanised frames with inset pavers. Their joints continue under
        # the smaller frame. The services cover has a split concrete lid.
        def cover(x,y,w,d,angle,inset):
            def patch(a,b,c,k,m,z):
                u=cos(angle);v=sin(angle)
                area([(x+s*u-t*v,y+t*u+s*v) for s,t in [(a,c),(b,c),(b,k),(a,k)]],m,z+(.00676 if inset else .00237),False)
            a=w*.5;b=d*.5
            if not inset:
                patch(-a,a,-b,b,frame,.0059)
                for side in (-1,1):
                    patch(-a+.019,a-.019,-b+.019 if side<0 else .004,
                          -.004 if side<0 else b-.019,lid,.00652)
                patch(-a+.033,a-.033,-.004,.004,seam,.00679)
            for t in (-1,1):
                u=t*a;v=t*b
                patch(u-.017,u+.017,-b-.012,b+.012,gap,.0066)
                patch(-a,a,v-.017,v+.017,gap,.00664)
                patch(u-.006,u+.006,-b,b,frame,.00698)
                patch(-a,a,v-.006,v+.006,lead,.00706)
                for k in (-1,1):
                    u=t*(a-.042);v=k*(b-.044)
                    patch(u-.019,u+.019,v-.014,v+.014,oxide if k<0 and t<0 else frame,.00738)
                    patch(u-.011,u+.011,v-.006,v+.006,seam,.00794)
            if not inset:
                for v in (-.175,.175):
                    patch(-.06,.06,v-.018,v+.018,frame,.00691)
                    patch(-.041,.041,v-.011,v+.011,gap,.00724)
        for p in panels:cover(*p)
        course.finish()
        tiles.commit()
        seeds.build()
