"""Fit a single visible rim per flag, including where the grade changes.
The old paving cutter used full-depth bed joints to subdivide a high
curvature region. On a broad pavement that produced short false joints.
Use the substrate triangle planes to cut the bearing and top *inside*
one stone. All seams remain on the surveyed grid or an actual fracture.
"""
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
from paving_stone import Course,level,clean,metric,dist
from road_skin import footway

class Fitted(Course):
    def _body(self,ring,m,place,cx,cy,mark,flag):
        ref=place(cx,cy)[2]
        datum=level(cx,cy,ref,self.keys)
        th=max(.0048,min(.0107,ref-datum))
        # Retain a little differential settlement, bounded by the actual
        # bearing surface. Estimate it on the largest axis of each slab.
        lean_x=self.rand.uniform(-.0022,.0022)
        lean_y=self.rand.uniform(-.0022,.0022)
        def contact(x,y,d=0.):
            z=level(x,y,ref,self.keys)
            if z is None:raise ValueError(('flag outside apron',x,y))
            return (x,y,z+th+(x-cx)*lean_x+(y-cy)*lean_y+d)
        def densify(p):
            verts=[]
            for i,(x,y,t) in enumerate(p):
                a,b,c=p[(i+1)%len(p)]
                verts.append((x,y,t))
                if dist((x,y),(a,b))<.071:continue
                # Detect diagonal and crest transitions even on an otherwise
                # straight arris. One continuous joint, never a new cross bed.
                dx=a-x;dy=b-y
                q=[(x,y,0.),(a,b,1.),(a+dx*.001-dy*.001,b+dy*.001+dx*.001,1.)]
                probes={round(k,6)for pp in footway().shapes(q,ref,0.) for u,v,_,k in pp
                        if .024<k<.976 and abs((u-x)*dy-(v-y)*dx)<1e-6}
                last=0.
                for k in sorted(probes):
                    if (k-last)*dist((x,y),(a,b))>.019:
                        verts.append((x+k*dx,y+k*dy,t+(c-t)*k))
                        last=k
            return verts
        newring=densify(ring)
        super()._body(newring,m,contact,cx,cy,mark,flag)
        face=self.f.pop();self.m.pop()
        p=[self.v[i]for i in face]
        tri=tessellate_polygon([[Vector((x-cx,y-cy,0)) for x,y,z in p]])
        lookup={(round(x,6),round(y,6)):k for k,(x,y,z) in zip(face,p)}
        def corner(x,y,offset):
            key=(round(x,6),round(y,6))
            if key not in lookup:
                lookup[key]=len(self.v)
                self.v.append(contact(x,y,offset))
                self.col.append(.954)
                self.shelter.append(self.wet(x,y))
                if self.old:self.joints.append(.0)
            return lookup[key]
        count=0
        for iq in tri:
            q=[]
            for j in iq:
                x,y,z=p[j]
                q.append((x,y,z-contact(x,y)[2]))
            if metric([(x,y)for x,y,t in q])<0:q.reverse()
            for cell in footway().shapes(q,ref,.0):
                if abs(metric([(x,y) for x,y,z,t in cell]))<6.e-9:continue
                vs=tuple(dict.fromkeys(corner(x,y,t) for x,y,z,t in cell))
                if len(vs)<3:continue
                self.f.append(vs)
                self.m.append(m)
                count+=1
        if not count:raise ValueError(('no solid top',cx,cy))
