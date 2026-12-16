"""Pack the saved, evaluated street geometry for a self-contained WebGL walk.
Blender -b work/versions/v2-t32.blend -P walk_export.py -- work/walk32
There is no external client library or round-trip to a hosting service.
This is a derivative for navigation. Never write to the input blend file.
"""
from pathlib import Path
import sys,os,json,math,time,collections
import bpy,numpy as np
sys.path.insert(0,os.getcwd())
from mathutils import Vector
from scene import xyz
T0=time.monotonic()
def info(*args):print('[walk]',round(time.monotonic()-T0,2),*args,flush=True)
def q(a):return np.asarray(a,dtype='f8').round(6).tolist()
def rgb(col):
    def part(c):return max(0,min(255,round(255*(12.92*c if c<.0031308 else 1.055*c**(1/2.4)-.055))))
    return list(map(part,col[:3]))
def read(data,field,columns,dtype):
    arr=np.empty(len(data)*columns,dtype=dtype)
    data.foreach_get(field,arr)
    return arr.reshape((-1,columns)) if columns>1 else arr
def encode_normals(n):
    e=n[:,:2]/np.maximum(1e-6,np.abs(n).sum(axis=1,keepdims=True))
    neg=n[:,2]<0
    e[neg]=(1.-np.abs(e[neg,::-1]))*np.where(e[neg]<0,-1.,1.)
    t=np.clip(np.round(e*126+128),1,255).astype('<u2')
    return t[:,0]+256*t[:,1]
def segtype(name,collection,istext):
    if istext:return 7
    if collection in ('Campus  /  Walkable levels','Frogmore  /  Walkable levels','City Hall  /  Walkable levels'):return 3
    if name.startswith('PS 40a '):return 11
    if name.startswith('WMB '):return 12
    if 'National Grid' in name:
        if 'Underpass' in name or 'Underfoot' in name:return 2
        if name.startswith('Water'):return 8
        return 1
    if 'interpeak loading' in name:return 3
    if collection.startswith(('Canopy','Great George  |  London planes','12  /  Royal Fort & planting')):return 9
    if collection.startswith(('06  /','08  /  Distant')):return 10
    if collection=='Street | Walkers':return 4
    if collection.startswith('Transport  |'):return 5
    if collection.startswith('01  /'):return 6
    return 0
def run(path):
    path.mkdir(parents=True,exist_ok=True)
    sc=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
    src=Path(bpy.data.filepath)
    mats=list(bpy.data.materials)
    families=['matte','paint','stone','stone.parade','stone.repointed','trim','render','brick','slate','metal','window',
              'glass','clear','plate.glass','busglass','iron','verdigris','rust','asphalt','paving','paving.green','concrete',
              'marking','leaf','bark','grass','glow','fabric','carpaint','rubber','water','chrome','opal','mineral','flaking',
              'sootfall','render.viaduct']
    lut={m:i for i,m in enumerate(mats)}
    palette=[];plated=[]
    for m in mats:
        family=m.get('surface_family','matte')
        if family=='shelter.glass':family='clear'
        if family=='foot.block':family='concrete'
        if family=='sash.pane':family='plate.glass'
        if family in ('stone.rubble','stone.pennant','brick.harris'):family='brick'
        if family in ('stone.portland','stone.bath','stone.coping','stone.shop','stone.renewal','stone.bed','stone.paty'):family='stone.parade'
        if family in ('stone.rustic','stone.tread','stone.kerb'):family='stone'
        if family.startswith('brick.'):family='brick'
        if family in ('render.park','render.wash'):family='render'
        if family in ('foot.channel','foot.slab'):family='paving'
        if family=='foot.sand':family='concrete'
        if family=='bark.plane':family='bark'
        if family in ('gully.iron','iron.forged'):family='iron'
        if family in ('road.seal','road.split','gully.seal'):family='rubber'
        if family=='tile.clay':family='slate'
        if family.split('.')[0] in ('asphalt','marking'):family=family.split('.')[0]
        if family in ('stone.ashlar','stone.soiled','stone.leached'):family='stone.parade'
        if family in ('stone.split','stone.vermiculated'):family='stone.repointed'
        palette.append(rgb(m.diffuse_color)+[families.index(family) if family in families else 0])
        plated.append(int(family in ('plate.glass','clear','busglass')))
    plated=np.asarray(plated,dtype='u1')
    cameras=[]
    for mark in sorted(sc.timeline_markers,key=lambda m:m.frame):
        ob=mark.camera
        if not ob or mark.frame>100:continue
        p=ob.matrix_world.translation;d=ob.matrix_world.to_3x3()@Vector((0,0,-1))
        cameras.append([mark.frame,ob.name,q(p),q(d),round(ob.data.lens,4),round(ob.data.shift_y,5)])
    road=[q(xyz(i)) for i in range(-200,381)]
    lights=[[*q(ob.matrix_world.translation),round(ob.data.energy,1),*rgb(ob.data.color)]
            for ob in sc.objects if ob.type=='LIGHT' and ob.data.type=='AREA' and not ob.hide_render]
    h={'v':2,'src':src.stem,'at':sc.name,'families':families,'colours':palette,'cameras':cameras,
       'road':road,'lights':lights,'instances':[],'chunks':[],'sourcePolygons':sum(len(m.polygons) for m in bpy.data.meshes)}
    if bpy.data.collections.get('Campus  /  Walkable levels'):
        import campus_check,parkbed as geo
        campus,span=campus_check.run(route_only=True)
        h['campus']=q(campus);h['extent']=round(span,6)
        # Viewer-only inspection views. Do not disturb the saved camera
        # bindings, calibrated keyframes, or shot numbers in the blend.
        for code,name,where,look,lens in [
            (101,'Park Row  /  College gates',0,(18.28,-29.3,45.69),21),
            (102,'University Gate  /  Lower court',11.5,(4.49,-27.775,52.365),17),
            (103,'Woodland steps  /  Lower flight',25.42,(18.316,-47.663,46.896),19),
            (104,'Merchant Venturers  /  Upper stair',47.719,(2.961,-54.25,50.97),18),
            (105,'Woodland Road  /  Landing',73.411,(-13.41,-54.598,55.521),18),
            (106,'Woodland Road  /  Looking down',70.951,(2.411,-58.664,50.151),20),
            (107,'Woodland Road  /  Street',87.338,(-24.279,-53.978,60.22),21)]:
            p=Vector(campus[round(where/span*(len(campus)-1))]);p.z+=1.68
            target=Vector((*geo.world(*look[:2]),look[2]))
            cameras.append([code,name,q(p),q((target-p).normalized()),lens,0.])
    if bpy.data.collections.get('Frogmore  /  Walkable levels'):
        import bridge_check
        from inspection import GROUPS
        route,span=bridge_check.run(route_only=True)
        h['bridge']=q(route);h['bridgeExtent']=round(span,6)
        # Keep the saved camera list intact. WebGL bookmarks are also used
        # for switching from an inspection view to a standing eye position.
        for code,name,group,key in [
            (108,'Park Street  /  Pizzarova','side40','entry'),
            (109,'Park Street  /  Ironwork','side40','east-walk'),
            (110,'City Hall  /  Descent','under40','east-dip'),
            (111,'Frog Lane  /  Stonework','under40','lane-foot'),
            (112,'Under the viaduct  /  Girders','under40','gallery'),
            (113,'Frogmore Street  /  Refuge','side40','rain'),
            (114,"Frogmore Street  /  Sergio’s",'frog40','restaurant'),
            (115,'Central Chambers  /  Arcades','frog40','orders'),
            (116,'Frogmore Street  /  Half landing','frog40','turn')]:
            _,p,target,lens,shift=next(row for row in GROUPS[group] if row[0]==key)
            cameras.append([code,name,q(p),q((Vector(target)-Vector(p)).normalized()),lens,shift])
    if bpy.data.collections.get('10  /  Royal Fort'):
        h['district']=True
        import north_walk
        h['walks']=north_walk.tours(road[-1])
        from inspection import GROUPS
        from north_street import support
        h['stills']={}
        surveys=[
            ('george41','court','Great George Street  /  Plane trees'),
            ('george41','portico','St George’s Bristol  /  Concert hall'),
            ('george41','down','Great George Street  /  Downhill'),
            ('hill41','post','Brandon Hill  /  Postbox'),
            ('hill41','porch','31 Great George Street'),
            ('hill41','iron','Brandon Hill  /  Park gate'),
            ('villas41','crown','Charlotte Street South  /  Crest'),
            ('villas41','return','Charlotte Street South  /  Villas'),
            ('walk41','nomad','Park Street  /  Nomad'),
            ('street41','tea','Park Street  /  Boston Tea Party'),
            ('street41','island','Park Street  /  Wills crossing'),
            ('ring41','arcade','Triangle  /  Arcade'),
            ('ring41','browns','Queens Road  /  Browns'),
            ('ring41','south','Triangle South'),
            ('ring41','row','Park Row  /  East'),
            ('ring41','perry','Perry Road'),
            ('camp41','geog','University Road  /  Geography'),
            ('camp41','arch','Woodland Road  /  Arch'),
            ('fort41','portal','Fry Building  /  Portal'),
            ('fort41','lawn','Royal Fort Gardens  /  Lawn'),
            ('fort41','pediment','Royal Fort House  /  Portico'),
            ('camp41','tower','H. H. Wills Physics Laboratory'),
            ('tyn41','physics','University Walk  /  Physics'),
            ('tyn41','senate','Tyndall Avenue  /  Senate House'),
            ('camp41','queens','University Walk  /  Engineering'),
            ('ring41','michael','St Michael’s Hill'),
            ('sky41','precinct','University precinct  /  Plan'),
            ('sky41','fort','Royal Fort  /  Above the gardens'),
            ('sky41','triangle','Triangle  /  Above the roofs'),
            ('triangle41','knoops','Triangle South  /  East end'),
            ('triangle41','takeaway','Triangle South  /  Taka Taka'),
            ('triangle41','brick','Berkeley Crescent'),
            ('triangle41','palm','Byron Place  /  Coconut Tree'),
            ('triangle41','channel','Byron Place  /  Channel stones'),
            ('triangle41','curve','Triangle South  /  Doolally'),
            ('triangle41','heights','Clifton Heights  /  Tower'),
            ('berkeley41','junction','Berkeley Place  /  Crossing'),
            ('triangleWest','brass','Clifton Heights  /  Brass Pig'),
            ('triangle41','suit','Triangle West  /  Tailor’s windows'),
            ('triangle41','daisy','Triangle West  /  Daisy’s'),
            ('triangle41','gallery','Queen’s Road  /  Gallery'),
            ('triangle41','canopy','Queen’s Road  /  Glass canopy'),
            ('triangle41','arch','Queen’s Road  /  U2'),
            ('triangle41','shops','Queen’s Road  /  Shopfronts'),
            ('triangle41','blue','Queen’s Road  /  North west'),
            ('routes41','bus','Queen’s Road  /  Bus stop'),
            ('sash41','vintage','Park Street  /  Vintage'),
            ('sash41','rengen','Park Street  /  Rengen'),
            ('sash41','boston','Park Street  /  Boston Tea Party'),
            ('sash41','thrift','Park Street  /  Thrift'),
            ('sash41','chain','Park Street  /  Lights'),
            ('sash41','tea','Park Street  /  Tea rooms')]
        for code,(group,key,name) in enumerate(surveys,117):
            _,p,target,lens,shift=next(row for row in GROUPS[group] if row[0]==key)
            direction=(Vector(target)-Vector(p)).normalized()
            if group in ('camp41','fort41','tyn41','ring41'):
                p=(*p[:2],support(*p[:2])+1.645)
            cameras.append([code,name,q(p),q(direction),round(lens,5),shift])
            h['stills'][str(code)]=group+'-'+key
    packets=h['chunks']
    stream=open(path/'all.geom','wb')
    counts=collections.Counter()
    def packet(V,N,F,C,Tier,kind,instance,alpha):
        # Split without changing the source triangles, using a local origin
        # for each packet. Material and split-normal indices are independent.
        if not len(F):return
        if len(F)>56000:
            half=len(F)//2
            for a in (slice(None,half),slice(half,None)):
                packet(V,N,F[a],C[a],Tier[a],kind,instance,alpha)
            return
        keys=(F.astype('i8')<<16)+C[:,None]
        uniq,idx=np.unique(keys.ravel(),return_inverse=True)
        if len(uniq)>65534:
            half=len(F)//2
            for a in (slice(None,half),slice(half,None)):
                packet(V,N,F[a],C[a],Tier[a],kind,instance,alpha)
            return
        vid=uniq>>16;mm=uniq&65535
        v=V[vid];lo=v.min(0);hi=v.max(0)
        dims=hi-lo
        xyz16=np.rint((v-lo)*65535/np.maximum(.000001,dims)).clip(0,65535).astype('<u2')
        # SoA and first difference coding keeps compressed length low.
        attr=np.vstack((xyz16.T,mm,N[vid])).astype('<u2')
        attr[:,1:]-=attr[:,:-1].copy()
        off=stream.tell()
        stream.write(attr.tobytes())
        order=np.argsort(Tier,kind='stable')
        indices=idx.reshape((-1,3))[order].ravel().astype('<u2')
        indices[1:]-=indices[:-1].copy()
        stream.write(indices.tobytes())
        cnt=np.bincount(Tier,minlength=5).cumsum().tolist()
        packets.append([off,len(v),q(lo),q(dims),cnt,int(kind),int(instance),int(alpha)])
        counts['vertices']+=len(v);counts['triangles']+=len(F)
    batches=collections.defaultdict(list);seen=set()
    def bulk(V,N,F,C,tier,kind,instance):
        # Repeat trees use one shared payload. The city beyond the walking
        # boundary has coarser batches, nearby shops have shorter cull ranges.
        if instance<0:
            size={1:108.,6:55.,10:184.,9:48.,4:19.,5:28.,7:20.}.get(kind,26.)
            cent=(V[F[:,0],:2]+V[F[:,1],:2]+V[F[:,2],:2])/3.
            ij=np.floor(cent/size).astype('i4')
            cell=((ij[:,0]+500)*1000+ij[:,1]+500)*2+plated[C]
        else:cell=plated[C]
        order=cell.argsort(kind='stable');loc=cell[order]
        spl=np.flatnonzero(loc[1:]!=loc[:-1])+1
        for ids in np.split(order,spl):
            if not len(ids):continue
            item=int(cell[ids[0]])
            use=F[ids]
            rows,inv=np.unique(use.ravel(),return_inverse=True)
            chunks=(V[rows],N[rows],inv.reshape(-1,3).astype('i4'),C[ids],tier[ids])
            if instance>=0:
                packet(*chunks,kind,instance,item&1)
            else:batches[(kind,item)].append(chunks)
    objects=[o for o in sc.objects if not o.hide_render and o.type in ('MESH','FONT')]
    bymesh=collections.defaultdict(list)
    for o in objects:
        if o.type=='MESH':bymesh[o.data].append(o)
    for k,o in enumerate(objects):
        if k%400==0:info('source',k,len(objects),len(batches))
        text=o.type=='FONT'
        col=o.users_collection[0].name if o.users_collection else ''
        kind=segtype(o.name,col,text)
        iid=-1
        if not text and len(bymesh[o.data])>1:
            if o.data in seen:continue
            seen.add(o.data);iid=len(h['instances'])
            h['instances'].append([q(np.array(obj.matrix_world)[:3].ravel()) for obj in bymesh[o.data]])
        if text:
            owner=o.evaluated_get(dg)
            m=owner.to_mesh()
        else:m=o.data
        try:
            if not m or not len(m.vertices) or not len(m.loop_triangles):continue
            V=read(m.vertices,'co',3,'f')
            F=read(m.loop_triangles,'vertices',3,'i')
            if text:
                # The material on an evaluated font mesh is a depsgraph
                # copy. Resolve the original slot, never a palette default.
                mi=lut[o.active_material] if o.active_material else 0
                C=np.full(len(F),mi,dtype='u2')
            elif len(m.materials)<2:
                mi=lut[m.materials[0]] if len(m.materials) and m.materials[0] else 0
                C=np.full(len(F),mi,dtype='u2')
            else:
                slots=np.array([lut.get(mat,0) for mat in m.materials],dtype='u2')
                C=slots[read(m.loop_triangles,'material_index',1,'i')]
            # Blender type is still editable in the source. Its front face is
            # sufficient in the viewer, including real counters and holes.
            if text:
                face=V[F,2].min(axis=1)>-1.e-7
                if np.any(face):F=F[face];C=C[face]
            A=np.array(o.matrix_world,dtype='f')
            if iid<0:V=V@A[:3,:3].T+A[:3,3]
            if kind in (4,5):
                normals=read(m.vertices,'normal',3,'f')
                if iid<0:normals=normals@np.linalg.inv(A[:3,:3])
                N=encode_normals(normals)
            else:N=np.zeros(len(V),dtype='u2')
            tri=V[F];u=tri[:,1]-tri[:,0];v=tri[:,2]-tri[:,0]
            def len2(t):return np.einsum('ij,ij->i',t,t)
            area2=np.sqrt(len2(np.cross(u,v)))
            lng=np.sqrt(np.maximum(len2(v-u),np.maximum(len2(u),len2(v))))
            # Cull exact zero-area triangles before any quantisation.
            valid=area2>2.e-9
            if kind==7:rank=np.maximum(.071,lng*.87)
            else:
                rank=np.sqrt(area2)+.128*lng
                if kind==4:rank*=3.5
                if kind==5:rank*=1.68
                if kind in (1,2,3,8) or o.name.startswith('Inlay •'):
                    # Small parts of one clipped character or dash must change together.
                    # Otherwise the road appears to eat its markings with distance.
                    rank[:]=5.
                if kind==9:rank*=1.74 if iid<0 else 3.
            tier=(4-np.searchsorted([.032,.088,.207,.572],rank)).astype('u1')
            if iid>=0:
                # Keep the crowns coherent. Branch fragments and twig tips
                # can be reduced independently of the larger silhouettes.
                if o.data.name.startswith('Spray'):
                    values=np.arange(len(F),dtype=np.uint32)*2654435761
                    tier=np.minimum(tier,np.searchsorted([.16,.34,.66,.89],(values>>20)/4096.).astype('u1'))
                elif len(F)<4200:tier=np.minimum(tier,1)
            if valid.any():bulk(V,N,F[valid],C[valid],tier[valid],kind,iid)
            counts['render_triangles']+=int(valid.sum())*(len(bymesh[o.data]) if iid>=0 else 1)
        finally:
            if text:owner.to_mesh_clear()
    info('batches',len(batches),'instances',len(h['instances']))
    for key in sorted(batches):
        kind,item=key
        sub=batches[key]
        V=[];N=[];F=[];C=[];tier=[];n=0
        for a,b,c,d,e in sub:
            V.append(a);N.append(b);F.append(c+n);C.append(d);tier.append(e)
            n+=len(a)
        packet(*(np.concatenate(A) for A in (V,N,F,C,tier)),kind,-1,item&1)
    stream.close()
    h['stats']=dict(counts)
    h['bytes']=(path/'all.geom').stat().st_size
    info('saved',len(packets),counts,round(h['bytes']/2**20,1),'MiB',len(cameras),'bookmarks')
    (path/'manifest.json').write_text(json.dumps(h,separators=(',',':'),ensure_ascii=False),encoding='utf8')
if __name__=='__main__':
    run(Path(sys.argv[sys.argv.index('--')+1]).resolve())
