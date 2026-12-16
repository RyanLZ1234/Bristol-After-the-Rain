"""Bristol after rain / metered procedural surface library for Blender 5.3.

No UV maps, unpacked image dependencies or linked node libraries. Distances
are in metres. One pigment and a shared, editable graph per finish.
Optional Poly Haven scans from maps/ are packed on load (CC0). These use
their measured height channels, not tangent normals requiring a UV atlas.
"""
import bpy
import os

PARK = (-.622, .783, 0)
GREEN = (-.878, .480, 0)
MAPS=os.path.join(os.path.dirname(os.path.abspath(__file__)),'maps')
TRACE_SHELTERED_DIRT=True  # Extra Cycles ray queries. Keep disabled for viewport and mobile GPUs.


def _colour(v):
    if not isinstance(v, str):
        return tuple(v[:3]) + (1,)
    h = v.strip().strip('#')
    if len(h) == 3:
        h = ''.join(c+c for c in h)
    def lin(i):
        c = int(h[i:i+2], 16)/255
        return c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4
    return tuple(lin(i) for i in [0, 2, 4]) + (1.,)


def _set(n, i, a):
    if isinstance(a, bpy.types.NodeSocket):
        n.id_data.links.new(a, n.inputs[i])
    else:
        if n.inputs[i].type == 'RGBA':
            a = (a, a, a, 1) if isinstance(a, (float,int)) else _colour(a)
        if n.inputs[i].type == 'VECTOR' and isinstance(a, (float,int)):
            a = (a,a,a)
        n.inputs[i].default_value = a


def _place(graph, output):
    """Layered DAG layout. Keep artist controls visible and fold arithmetic."""
    from collections import defaultdict
    from functools import lru_cache
    net = defaultdict(list)
    for link in graph.links:
        net[link.from_node].append(link.to_node)
    @lru_cache(None)
    def depth(n):
        return max([1+depth(m) for m in net[n]] or [0])
    cols = defaultdict(list)
    for n in graph.nodes:
        cols[depth(n)].append(n)
    x = 0
    for level in sorted(cols):
        group = cols[level]
        if level:
            x -= max(n.width for n in group)+78
        y = sum(62 if n.hide else 335 for n in group)*.5
        for n in group:
            n.location = x,y
            y -= 74 if n.hide else (490 if n.type in {'TEX_NOISE','TEX_BRICK'} else 375)
            n.select=False
    graph.nodes.active = output


class Surface:
    def __init__(self, tree):
        self.t = tree
        tree.interface.new_socket(name='Pigment',in_out='INPUT',socket_type='NodeSocketColor')
        tree.interface.new_socket(name='Surface',in_out='OUTPUT',socket_type='NodeSocketShader')
        self.tint = tree.nodes.new('NodeGroupInput').outputs[0]
        self.out = tree.nodes.new('NodeGroupOutput')
        self.geo = self.node('NewGeometry','World metres').outputs
        self.p = self.geo['Position']
        self.island = self.geo['Random Per Island']
        self.bs = self.node('BsdfPrincipled','Surface / rain film')
        self.bs.width = 250
        self.final = self.bs.outputs[0]
        self.base(self.tint, .7)

    def node(self, kind, label='', fold=False, **attrs):
        n=self.t.nodes.new('ShaderNode'+kind)
        for k,v in attrs.items():
            setattr(n,k,v)
        n.label=label
        n.hide=fold
        n.width=max(n.width, min(245, len(label)*6+60))
        return n

    def call(self, n, *args, out=0):
        for i,a in enumerate(args):
            if a is not None:
                _set(n, i, a)
        return n.outputs[out]

    def set(self, key, value):
        _set(self.bs, key, value)

    def base(self, col, rough=.7, metal=0, ior=1.485, normal=None):
        for key,v in (('Base Color',col),('Roughness',rough),('Metallic',metal),('IOR',ior),('Normal',normal)):
            if v is not None:
                self.set(key,v)

    def coat(self, amount, rough, ior=1.334, normal=None):
        self.set('Coat Weight',amount)
        self.set('Coat Roughness',rough)
        self.set('Coat IOR',ior)
        if normal is not None:
            self.set('Coat Normal',normal)

    def math(self, op,*args, label=''):
        return self.call(self.node('Math',label,True,operation=op),*args)

    def mul(self,*args):
        x=args[0]
        for y in args[1:]:
            x=self.math('MULTIPLY',x,y)
        return x

    def add(self,*args):
        x=args[0]
        for y in args[1:]:
            x=self.math('ADD',x,y)
        return x

    def vec(self,op,*args,label=''):
        return self.call(self.node('VectorMath',label,True,operation=op),*args,out=1 if op in ('DOT_PRODUCT','LENGTH') else 0)

    def mix(self,k,a,b,label='',op='MIX'):
        return self.call(self.node('MixRGB',label,True,blend_type=op),k,a,b)

    def tone(self, source, *gains):
        for g in gains:
            source=self.mix(1,source,g,op='MULTIPLY')
        return source

    def gain(self,a,b,c,d,e,label=''):
        return self.call(self.node('MapRange',label,not label,clamp=True),a,b,c,d,e)

    def mask(self,a,b,c,label=''):
        return self.gain(a,b,c,0,1,label)

    def noise(self,scale,detail=2,rough=.58,p=None,label='',colour=False,dist=0):
        p=self.p if p is None else p
        if not isinstance(scale,(float,int)):
            p=self.vec('MULTIPLY',p,scale)
            scale=1
        n=self.node('TexNoise',label,not label)
        for key,v in [('Vector',p),('Scale',scale),('Detail',detail),('Roughness',rough),('Distortion',dist)]:
            _set(n,key,v)
        return n.outputs[1 if colour else 0]

    def warp(self, p, freq, amount, detail=2, label=''):
        d=self.noise(freq,detail,.64,p,label,True)
        offset=self.vec('MULTIPLY',self.vec('SUBTRACT',d,.5),amount)
        return self.vec('ADD',p,offset)

    def relief(self,h,strength=.3,dist=.005,normal=None,label=''):
        n=self.node('Bump',label,not label)
        for key,v in [('Strength',strength),('Distance',dist),('Height',h),('Normal',normal)]:
            if v is not None:
                _set(n,key,v)
        return n.outputs[0]

    def project(self, p=None, axis=None):
        """Horizontal streets use the survey bearing. Else unwrap relative to
        a gravity level line so one course remains level on oblique façades."""
        p=self.p if p is None else p
        if axis is not None:
            a=axis
            b=(-a[1],a[0],0)
        else:
            n=self.geo['True Normal']
            a=self.vec('CROSS_PRODUCT',(0,0,1),n)
            a=self.vec('NORMALIZE',self.vec('ADD',a,(.000001,0,0)),label='Along the eaves')
            b=self.vec('CROSS_PRODUCT',n,a,label='Up the face')
        return self.call(self.node('CombineXYZ','Metres / face space',True),self.vec('DOT_PRODUCT',p,a),self.vec('DOT_PRODUCT',p,b),0)

    def block(self, uv,w,h,m,cl,cr,cm,label,offset=.5):
        n=self.node('TexBrick',label,offset=offset,offset_frequency=2,squash=1,squash_frequency=2)
        self.call(n,uv,cl,cr,cm,1.,m,.76,0.,w,h)
        return n.outputs[0],n.outputs[1]

    def image(self,stem,channel,p,span=1,box_blend=None):
        path=os.path.join(MAPS,stem+'_'+channel+'.jpg')
        im=bpy.data.images.load(path,check_existing=True)
        cs='sRGB' if channel=='diff' else 'Non-Color'
        if im.colorspace_settings.name!=cs:
            im.colorspace_settings.name=cs
        if not im.packed_file:
            im.pack()
        if span!=1:
            p=self.vec('MULTIPLY',p,1/span)
        n=self.node('TexImage',stem+' / '+channel,image=im,interpolation='Linear')
        if box_blend is not None:
            n.projection='BOX'
            n.projection_blend=box_blend
        return self.call(n,p)

    def wash(self,col,im,mean,k):
        # Preserve the chosen pigment. Divide out the neutral scan albedo.
        return self.mix(k,col,self.tone(im,1/mean),op='MULTIPLY')

    def shadow(self, distance, low):
        n=self.node('AmbientOcclusion','Deposits in sheltered recesses',True,samples=2)
        _set(n,'Distance',distance)
        return self.gain(n.outputs[1],.12,1,low,1)

    def finish(self):
        _set(self.out,0,self.final)
        _place(self.t,self.out)


def scanned(stem):
    return all(os.path.isfile(os.path.join(MAPS,stem+'_'+ch+'.jpg')) for ch in ('diff','disp'))


def _wall(s,k):
    is_trim=k=='trim'
    is_brick=k in ('brick','brick.harris','brick.school')
    is_render=k=='render'
    light=k in ('stone.repointed','stone.parade','stone.ashlar','stone.leached','stone.soiled','stone.split','stone.vermiculated','stone.pennant') or is_render
    col=s.tint
    p=s.p
    if k in ('stone.portland','stone.fry','stone.fry.north'):
        # Course joints are geometry. Do not impose an ashlar grid over
        # turned drums, moulded frames or radial arch stones.
        light=True
        chisels=s.noise((34.,34.,111.),4,.58,label='Limestone tooling')
        bean=s.noise(16.5,4,.67,label='Fossil shell flecks')
        pits=s.mask(bean,.639,.692,'Oolitic voids')
        col=s.tone(col,s.gain(pits,0,1,1.,.71),s.gain(chisels,.272,.707,.86,1.07))
        n=s.relief(s.add(s.mul(chisels,.6),s.mul(pits,-.81)),.45,.004,label='Dressed Portland stone')
    elif k in ('stone.split','stone.vermiculated'):
        # Individual stones already have a modelled draft and a worn arris.
        # Keep the tooling in real units even on radial bays and plinths.
        uv=s.project(s.warp(p,24,.019,3,'Mason’s tool deflection'))
        if k=='stone.vermiculated':
            cell=s.node('TexVoronoi','Vermiculation / raised web',feature='DISTANCE_TO_EDGE',voronoi_dimensions='2D')
            _set(cell,'Vector',uv)
            _set(cell,'Scale',14.8)
            _set(cell,'Randomness',.972)
            chisel=s.noise(36,3,.69,uv)
            rise=s.gain(s.add(cell.outputs['Distance'],s.mul(chisel,.263)),.216,.307,1,0)
            col=s.tone(col,s.gain(rise,0,1,.238,1.133))
            n=s.relief(rise,.692,.017,label='Recessed stone pockets')
        else:
            frac=s.noise((5.7,10.3,1),6,.683,uv,'Split limestone')
            lift=s.gain(frac,.309,.69,-.041,1)
            col=s.tone(col,s.gain(frac,.36,.62,.628,1.277))
            n=s.relief(lift,.671,.029,label='Riven faces')
    elif k=='stone.pennant':
        # Narrow, oblong Pennant courses at the viaduct, with patches of
        # failed pointing. The capitals and arch stones are separate solids.
        uv=s.project(s.warp(p,7,.035,5,'Drift of coursed Pennant'))
        unit,joint=s.block(uv,.384,.158,.012,(.671,.638,.602),(1.24,1.239,1.27),.45,'Rough beds')
        grain=s.noise(27,5,.71,uv,'Broken stone face')
        chips=s.noise((9.1,25.7,2.1),4,.679,uv,'Flakes along the bedding')
        mortar=s.mask(s.add(joint,s.mul(grain,.218)),.27,.81)
        col=s.tone(col,unit,s.gain(grain,.278,.675,.55,1.39),s.gain(chips,.294,.661,.759,1.14))
        col=s.mix(mortar,col,s.tone(s.tint,(.536,.582,.548)),'Dark lime joints')
        n=s.relief(s.add(s.mul(mortar,-.727),s.mul(grain,.463),s.mul(chips,.55)),.977,.027,label='Eroded beds')
        n=s.relief(s.noise(72,3,.656),.571,.0056,n,'Lifted laminations')
    elif k=='stone.rubble':
        # Irregular local red rubble. Mix worn faces and recessed pointing
        # before the shared, height-dependent weathering of the wall.
        uv=s.project(s.warp(p,19,.055,4,'Chipped stone edges'))
        grid=s.vec('MULTIPLY',uv,(3.347,6.494,0))
        def cells(mode):
            node=s.node('TexVoronoi','Rubble / '+mode,feature=mode,voronoi_dimensions='2D')
            _set(node,'Vector',grid)
            _set(node,'Scale',1)
            _set(node,'Randomness',.93)
            return node.outputs
        edge=cells('DISTANCE_TO_EDGE')['Distance']
        pigment=cells('F1')['Color']
        grain=s.noise(21,4,.67,uv)
        rock=s.mask(s.add(edge,s.mul(grain,.147)),.089,.149,'Recessed lime')
        crust=s.gain(pigment,.19,.84,.531,1.59)
        col=s.mix(rock,'A28B75',s.tone(col,crust,s.gain(grain,.294,.69,.582,1.241)))
        n=s.relief(s.add(rock,s.mul(grain,.48),s.mul(crust,.36)),.697,.028,label='Rough sandstone rubble')
    elif k in ('stone.ashlar','stone.leached','stone.soiled'):
        uv=s.project(s.warp(p,12,.006))
        unit,joint=s.block(uv,.566,.278,.0035,(.812,.792,.756),(1.139,1.122,1.124),.57,'Limestone / narrow joints')
        col=s.tone(col,unit)
        n=s.relief(s.add(s.mul(joint,-.79),s.mul(unit,.135)),.487,.007,label='Dressed blocks')
    elif k.startswith('stone') and scanned('large_sandstone_blocks'):
        # Repoint the central three courses, omitting the ornamental bedding
        # and cornice bands at either edge of this particular CC0 scan.
        uv=s.project(s.warp(p,5,.012))
        xyz=s.node('SeparateXYZ','Cut stone / ground datum',True)
        _set(xyz,0,uv)
        u,v=xyz.outputs[:2]
        row=s.mul(v,1/1.207)
        u=s.add(s.mul(u,1/1.93),s.mul(s.math('FLOOR',row),.381966))
        v=s.add(s.mul(s.math('FRACT',row),.615),.184)
        st=s.call(s.node('CombineXYZ','Quarry / shifted bays',True),u,v,0)
        scan=s.image('large_sandstone_blocks','diff',st)
        depth=s.image('large_sandstone_blocks','disp',st)
        col=s.wash(col,scan,.092,.245 if light else .53)
        n=s.relief(depth,.34 if light else .49,.018,label='Cut faces and recessed mortar')
    elif is_brick or k.startswith('stone'):
        uv=s.project(s.warp(p,8,.008 if is_brick else .016))
        if k=='brick.harris':
            chips,joint=s.block(uv,.321,.059,.0033,(.568,.45,.361),(1.346,1.361,1.388),.92,'Thin pressed brick / wide stretchers')
            col=s.mix(joint,s.tone(col,chips),'A19787','Pale flush joint')
        elif k=='brick.school':
            # Fine red facing brick. Give repaired joints a different
            # hue without covering courses under every carved opening.
            chips,joint=s.block(uv,.222,.0746,.0036,(.721,.662,.571),(1.161,1.186,1.202),.921,'Victorian red facings')
            repair=s.mask(s.noise((.46,.46,.576),4,.56,uv),.587,.641,'Patches of new lime')
            lime=s.mix(repair,'775844','AE9681')
            col=s.mix(joint,s.tone(col,chips),lime,'Fine recessed pointing')
        elif is_brick:
            chips,joint=s.block(uv,.225,.075,.005,(.54,.42,.35),(1.46,1.32,1.21),1,'Fired clay • 215 × 65 mm')
            col=s.mix(joint,s.tone(col,chips),'918471','Lime pointing')
        else:
            chips,joint=s.block(uv,.631,.293,.0057,(.57,.56,.54),(1.31,1.22,1.09),.42,'Dressed freestone')
            col=s.tone(col,chips)
        # Recess the mortar and give individual courses unequal relief.
        h=s.add(s.mul(joint,-.90),s.mul(chips,.145))
        n=s.relief(h,.62,.009,label='Recessed beds and perps')
    else:
        n=None
    if k in ('render','trim','brick','brick.harris','brick.school'):
        stone='grey_plaster_03' if is_render else 'gravel_concrete_04'
        if scanned(stone):
            coord=s.project(s.warp(p,.381,.482,4)) if is_render else s.project(p)
            span=2.83 if is_render else 1.54
            strength=.126 if is_render else (.39 if is_trim else .48)
            scan=s.image(stone,'diff',coord,span)
            col=s.wash(col,scan,.274 if is_render else .173,strength)
            n=s.relief(s.image(stone,'disp',coord,span),.41,.006,n,'Sand and porosity')
    damp=s.noise(.39,5,.63,label='Deposited salts / damp')
    blot=s.noise(3.5,4,.67,label='Weathered patches')
    run=s.noise((8.2,8.2,.42),4,.64,label='Persistent rain streaks')
    drip=s.mask(s.add(s.mul(run,.73),s.mul(damp,.27)),.507,.661,'Runoff and graphite stains')
    scour=s.noise(71 if not is_trim else 97,2,.65,label='Worn sand grain')
    n=s.relief(blot,.4,.009,n)
    n=s.relief(scour,.32,.003,n,'Uneven mineral surface')
    if is_render:
        patch=s.mask(s.add(s.mul(blot,.55),s.mul(damp,.45)),.568,.588,'New and old render')
        col=s.mix(patch,col,s.tone(col,(.81,.77,.69)))
    if k=='brick.harris':
        # Pressed brick weathers by variation in the firing. Avoid black
        # vertical streaks in the middle of otherwise sheltered fields.
        col=s.tone(col,s.gain(blot,.32,.66,.926,1.063),s.gain(damp,.32,.66,.87,1.12))
        drip=s.mul(drip,.193)
    elif k=='brick.school':
        col=s.tone(col,(.911,.838,.763),s.gain(blot,.32,.67,.916,1.081),s.gain(damp,.3,.66,.871,1.11))
        drip=s.mul(drip,.47)
    elif light:
        col=s.tone(col,s.gain(blot,.32,.66,.86,1.11),s.gain(damp,.32,.66,.83,1.15))
    elif is_trim:
        col=s.tone(col,s.gain(blot,.3,.68,.76,1.14),s.gain(damp,.32,.66,.81,1.11))
    else:
        col=s.tone(col,s.gain(blot,.32,.66,.66,1.17),s.gain(damp,.33,.65,.53 if not is_render else .69,1.2))
    col=s.tone(col,s.gain(scour,.29,.72,.75,1.18),s.gain(s.island,0,1,.93,1.07))
    col=s.mix(drip,col,s.tone(col,(.65,.66,.63) if light else (.33,.36,.37)), 'Coal dust / rain shadow')
    datum=s.node('Attribute','Pavement elevation AOD',attribute_name='Bristol street level').outputs['Fac']
    level=s.call(s.node('SeparateXYZ','Absolute level',True),s.p,out=2)
    height=s.math('SUBTRACT',level,datum)
    from mineral_finish import masonry
    col,n,band=masonry(s,k,col,n,height,blot,damp,scour,run)
    if k in ('stone.soiled','stone.leached'):
        high=s.node('Attribute','Wall head',attribute_name='Bristol drip datum').outputs['Fac']
        depth=s.math('SUBTRACT',high,level)
        trail=s.noise((5.36,5.36,.413),5,.61,label='Dust washed over coping')
        jet=s.noise((41.3,41.3,2.97),3,.642,label='Feathering and rivulets')
        broad=s.gain(trail,.405,.651,.067,1.)
        fall=s.gain(s.add(depth,s.mul(blot,.173),s.mul(jet,.117),s.mul(broad,-.796)),.18,1.13,1.,0.,'Seasonal wash')
        if k=='stone.leached':
            # Persistent runnels under a failed gutter, against a clean
            # wall. Vary width, age and travel before dissolving at the toe.
            gust=s.noise((3.08,3.08,.17),4,.623,label='Deep runoff')
            path=s.add(s.mul(gust,.53),s.mul(trail,.24),s.mul(jet,.14),s.mul(damp,.09))
            broad=s.gain(path,.432,.591,.019,1.03,'Broken coal streaks')
            toe=s.add(depth,s.mul(blot,.564),s.mul(jet,.393),s.mul(gust,-2.324),s.mul(broad,-.869))
            fall=s.gain(toe,-.32,1.364,1.,0.,'Fanning below joints')
        stain=s.mul(fall,s.gain(depth,0,.106,.861,1),s.gain(jet,.265,.676,.35,1.024),s.gain(scour,.27,.66,.617,1.),broad)
        col=s.mix(stain,col,s.tone(col,(.133,.151,.148)),'Runoff beneath coping')
        n=s.relief(jet,.27,.003,n)
    if k in ('stone.fry','stone.fry.north'):
        # Ochre salts spread upwards from the transom. The damp front
        # follows the pore field, with no opaque polygons over the stone.
        foot=64.323 if k=='stone.fry' else 71.29
        reach=1.843 if k=='stone.fry' else .955
        rise=s.math('SUBTRACT',level,foot)
        streak=s.noise((7.19,7.19,.37),5,.579,label='Spandrel / vertical wash')
        jet=s.noise((43.,43.,2.73),4,.589,label='Spandrel / capillaries')
        soil=s.gain(streak,.33,.68,.04,.874)
        low=s.gain(s.add(rise,s.mul(soil,-.631*reach),s.mul(jet,-.362)),
                   -.217,.41*reach,1.,0.,'Bath stone / salt line')
        stain=s.mul(s.gain(soil,0,1,.421,.923),s.gain(jet,.314,.688,.348,1.),low)
        col=s.mix(stain,col,s.tone(col,(.297,.179,.109)),'Oxide / damp ledge')
        n=s.relief(jet,.266,.003,n)
    if k=='stone.portland':
        smoke=s.noise((.89,.92,.54),5,.71,label='Sheltered black crust')
        clean=s.noise((3.6,3.6,.283),6,.63,label='Narrow scoured tracks')
        load=s.add(s.mul(smoke,.67),s.mul(blot,.18),s.mul(clean,.335),s.mul(scour,.107))
        scratch=s.noise(24,4,.616,label='Broken crust / exposed grain')
        load=s.add(load,s.mul(scratch,.188),s.mul(s.gain(height,.126,4.86,1.,0.),.052))
        dirt=s.mask(load,.772,.878,'Uneven sulphation')
        col=s.mix(dirt,col,s.tone(col,(.251,.235,.212)),'Gypsum darkened by soot')
        edge=s.gain(height,.152,2.473,.821,0)
        growth=s.mask(s.add(s.mul(clean,.66),s.mul(blot,.321),s.mul(damp,.145)),.56,.72)
        col=s.mix(s.mul(edge,growth),col,s.tone(col,(.49,.574,.277)),'Biological staining at the foot')
        col=s.mix(s.mul(s.mask(clean,.639,.703),.54),col,s.tone(s.tint,(1.,.978,.953)),'Rain-washed arrises')
    if k=='stone.pennant':
        stain=s.mask(s.add(s.mul(run,.64),s.mul(damp,.24),s.mul(blot,.195)),.553,.711)
        col=s.mix(stain,col,s.tone(col,(.359,.398,.342)),'Cold seepage from iron deck')
        alga=s.mul(s.gain(height,.014,1.16,.763,0),s.mask(blot,.413,.638))
        col=s.mix(alga,col,s.tone(col,(.48,.63,.422)),'Green damp at paving')
    if k.startswith('stone') and k not in ('stone.split','stone.vermiculated','stone.ashlar','stone.leached','stone.soiled','stone.rubble','stone.pennant','stone.portland'):
        # Locally inserted ashlar repairs, tied to gravity and returning around corners.
        uv=s.project(s.warp(s.p,12,.007))
        cell=s.vec('MULTIPLY',uv,(1/.664,1/.304,0))
        row=s.call(s.node('SeparateXYZ','Bed',True),cell,out=1)
        offset=s.call(s.node('CombineXYZ','Stagger',True),s.mul(s.math('FLOOR',row),.5),0,0)
        cell=s.vec('ADD',cell,offset)
        piece=s.call(s.node('TexWhiteNoise','Stone replacements',True),s.vec('FLOOR',cell))
        joint=s.vec('ABSOLUTE',s.vec('SUBTRACT',s.vec('FRACTION',cell),.5))
        edge=s.node('SeparateXYZ','Lime bed',True)
        _set(edge,0,joint)
        reveal=s.gain(s.math('MAXIMUM',*edge.outputs[:2]),.482,.499,1,0)
        if k=='stone.parade':
            mortar=s.mul(s.gain(s.math('MAXIMUM',*edge.outputs[:2]),.484,.497,0,1),s.gain(scour,.32,.67,.36,.91))
            col=s.tone(col,s.gain(piece,.03,.92,.892,1.102))
            col=s.mix(mortar,col,s.tone(col,(.566,.593,.621)),'Shadow under individual beds')
            n=s.relief(s.mul(mortar,-1),.364,.006,n,'Hairline mortar and flush joints')
            eaves=s.node('Attribute','Capping datum',attribute_name='Bristol cornice').outputs['Fac']
            drop=s.math('SUBTRACT',eaves,level)
            soot=s.mul(s.gain(s.add(drop,s.mul(run,.53)),.956,1.484,1,0),s.mask(drop,-.153,.265),s.gain(blot,.32,.724,.28,.89))
            col=s.mix(soot,col,s.tone(col,(.41,.418,.396)),'Protected ledge below cornice')
        patch=s.mul(reveal,s.mask(piece,.953,.975),s.mask(height,.45,1.44),s.mask(blot,.253,.52))
        col=s.mix(s.mul(patch,.47),col,s.tone(s.tint,(1.19,1.144,1.087)),'Recently replaced stone')
        n=s.relief(patch,.22,.004,n)
    if not is_trim and TRACE_SHELTERED_DIRT:
        col=s.tone(col,s.shadow(.49,.34))
    rough=s.gain(s.add(blot,s.mul(drip,.17),s.mul(band,.197)),.36,.72,.82,.449)
    s.base(col,rough,normal=n)
    s.coat(s.mul(.331,band),.199,normal=n)


def _flaking(s,k):
    # The lime coat on no.53 is substantially lost below the second sash band.
    # Evaluate height in AOD to keep the failing course continuous across piers.
    z=s.call(s.node('SeparateXYZ','AOD of limewash',True),s.p,out=2)
    mid=s.mul(s.gain(z,35.17,35.49,0,1),s.gain(z,37.72,38.39,1,0))
    concentration=s.add(s.mul(mid,.117),s.mul(s.gain(z,35.53,36.87,1,0),.049))
    broad=s.noise((.862,.862,1.52),4,.592,label='Limewash blisters')
    salt=s.noise(7.7,5,.691,label='Crystalline edges')
    fine=s.noise(63.,2,.655,label='Unbound aggregate')
    layer=s.add(s.mul(broad,.54),s.mul(salt,.317),s.mul(fine,.143),concentration)
    bare=s.mask(layer,.592,.612,'Broken lime coat')
    pale=s.mul(s.mask(layer,.569,.58),s.gain(layer,.588,.601,1,0))
    runs=s.noise((5.4,5.4,.391),4,.604)
    col=s.tone(s.tint,s.gain(broad,.198,.783,.697,1.259))
    col=s.mix(bare,col,s.tone('806C58',s.gain(salt,.246,.752,.47,1.357)),'Exposed basecoat')
    col=s.mix(pale,col,'CDC2A9')
    col=s.tone(col,s.gain(runs,.313,.693,.64,1.113),s.gain(fine,.291,.689,.611,1.217))
    n=s.relief(s.add(s.mul(bare,-.347),s.mul(salt,.243),s.mul(fine,.113)),.55,.011,label='Crumbling arris')
    s.base(col,s.gain(fine,.3,.71,.64,.915),normal=n)

def _viaduct(s,k):
    z=s.call(s.node('SeparateXYZ','Redevelopment line',True),s.p,out=2)
    drip=s.noise((3.515,3.515,.186),5,.653,label='Water from the capping')
    tide=s.gain(z,22.23,27.211,0,1)
    blot=s.noise((.565,.565,.437),5,.621)
    pits=s.noise(17,4,.727)
    rough=s.noise(104,3,.648)
    patch=s.mask(s.add(s.mul(pits,.347),s.mul(blot,.537),s.mul(rough,.16)),.634,.656,'Detached top coat')
    stains=s.mask(s.add(s.mul(tide,.193),s.mul(drip,.76),s.mul(blot,.151)),.612,.829,'Streaks')
    col=s.tone(s.tint,s.gain(blot,.267,.721,.496,1.226),s.gain(pits,.292,.683,.55,1.31),s.gain(rough,.263,.741,.5,1.647))
    col=s.mix(s.mul(patch,.705),col,'CBB698')
    col=s.mix(s.mul(stains,.75),col,'3F3935')
    n=s.relief(s.add(s.mul(patch,-.521),s.mul(pits,.328),s.mul(rough,.17)),.647,.016,label='Damaged roughcast')
    s.base(col,s.gain(rough,.32,.67,.58,.92),normal=n)

def _bedded(s,kind):
    # The slate and joint pattern is already built. Shade only cleavage,
    # salts, drainage and the different exposure of old and re-laid faces.
    wash=s.noise(.547,4,.565,label='Slow damp patches across courses')
    z=s.call(s.node('SeparateXYZ','',True),s.p,out=2)
    # Up-slope in the plane of the face, crossed with a level course.
    across=s.vec('CROSS_PRODUCT',s.geo['True Normal'],(0,0,1))
    along=s.vec('DOT_PRODUCT',s.p,s.vec('NORMALIZE',across))
    uv=s.call(s.node('CombineXYZ','',True),along,z,0.)
    drip=s.noise((3.06,.38,1.),4,.61,p=uv,label='Flow down the pitch')
    grain=s.noise((14.,17.,83.),3,.61,label='Split along bedding')
    chips=s.noise(127.,2,.668)
    damp=s.add(s.mul(wash,.613),s.mul(drip,.348),s.mul(grain,.134))
    weather=s.mask(s.add(s.mul(wash,.44),s.mul(drip,.27),s.mul(grain,.361)),.608,.702,'Bloom along runs')
    film=s.gain(damp,.36,.664,.044,.641)
    col=s.tone(s.tint,s.gain(damp,.346,.73,1.43,.514),
               s.gain(grain,.217,.774,.696,1.276),s.gain(s.island,.0,1.,.885,1.11))
    col=s.mix(s.mul(weather,.58),col,'78724D')
    n=s.relief(s.add(grain,s.mul(chips,.201)),.416,.004,label='Cleft face')
    s.base(col,s.gain(damp,.36,.71,.594,.356),normal=n)
    s.coat(film,.236,normal=n)

def _roof(s):
    uv=s.project(s.warp(s.p,3,.009))
    grain=s.noise(41,2,.56)
    broad=s.noise(1.46,3,.57,label='Water and lichen')
    patina=s.mask(broad,.6,.73)
    if scanned('roof_slates_02'):
        st=s.vec('MULTIPLY',uv,(1/7.23,1/4.71,1))
        slates=s.image('roof_slates_02','diff',st)
        h=s.image('roof_slates_02','disp',st)
        col=s.tone(s.tint,s.gain(slates,.047,.53,.25,1.94))
    else:
        chips,joint=s.block(uv,.276,.187,.0038,(.47,.48,.5),(1.27,1.25,1.24),.25,'Double-lapped slate')
        col=s.tone(s.tint,chips,s.gain(grain,.29,.72,.73,1.28))
        y=s.call(s.node('SeparateXYZ','',True),uv,out=1)
        overlap=s.math('FRACT',s.mul(y,1/.187))
        h=s.add(s.mul(joint,-.79),s.mul(chips,.22),s.mul(overlap,-.76))
    col=s.mix(s.mul(patina,.56),col,'615C40')
    normal=s.relief(h,.72,.031,label='Feet of the slates')
    normal=s.relief(grain,.23,.004,normal)
    s.base(col,s.gain(broad,.3,.7,.28,.64),normal=normal)
    s.coat(s.gain(broad,.39,.60,.45,.11),.16)


def _drainage(s):
    # Longitudinal wear and the side gutter belong to the actual street.
    # The porosity mask lingers after the mirror at the surface disappears.
    def attr(key):return s.node('Attribute',key,attribute_name=key).outputs['Fac']
    off=attr('Signed offset / m')
    low=attr('Drain / lower')
    unity=attr('Drain / Unity')
    drift=s.noise(.146,3,.62,label='Driver wander')
    d=s.math('ABSOLUTE',s.add(off,s.mul(drift,.692),-.346))
    one_way=attr('Drain / Orchard')
    centre=s.add(2.02,s.mul(low,-1.957),s.mul(unity,-.38),s.mul(one_way,-1.581))
    tyre=s.math('ABSOLUTE',s.add(s.math('ABSOLUTE',s.math('SUBTRACT',d,centre)),-.769))
    sweep=s.gain(tyre,.062,.567,1.,0.,'Traffic lanes')
    margin=s.add(d,s.mul(low,1.728),s.mul(unity,.46),s.mul(one_way,1.592))
    gutter=s.mul(s.mask(margin,3.415,4.171),s.gain(margin,4.717,4.993,1.,0.))
    crown=s.gain(d,.179,1.235,1.,0.)
    # World-space directional chatter, attenuated at steep cambers.
    ground=s.project(s.p,PARK)
    along=s.noise((.387,5.361,1.),4,.56,ground,'Shear of passing tyres')
    other=s.noise((5.33,.321,1.),3,.682,ground,'Side street traffic')
    shear=s.mix(s.math('MAXIMUM',unity,low),along,other)
    large=s.noise(.197,4,.562,label='Sheltered damp')
    pools=s.noise(.822,3,.54,s.warp(s.p,2.61,.127,3),label='Local depressions')
    macro=s.noise(3.912,3,.618,label='Capillary edges')
    slope=s.vec('DOT_PRODUCT',s.geo['True Normal'],(0.,0.,1.))
    level=s.mask(slope,.9967,.99976,'No sheet water on a steep grade')
    # Water clings in chips beyond shrinking margins of a connected pool.
    score=s.add(s.mul(large,.314),s.mul(pools,.406),s.mul(macro,.084),s.mul(shear,.196),
                s.mul(sweep,-.042),s.mul(gutter,.090),s.mul(crown,-.019),s.mul(low,-.022))
    wet=s.mask(s.add(s.mul(large,.521),s.mul(score,.479)),.259,.72,'Pores still damp')
    water=s.mul(level,s.mask(score,.609,.661,'Surface tension / pool edge'))
    # The linked portrait scene is a second meteorological observation.
    # The same street geometry remains shared. No photoplate or per-camera
    # material overrides are needed in either scene.
    drying=s.node('Attribute','Hours after the shower',True,attribute_type='VIEW_LAYER',
                  attribute_name='Bristol drying').outputs['Fac']
    wet=s.mul(wet,s.gain(drying,0.,1.,1.,.069))
    water=s.mul(water,s.gain(drying,0.,.8,1.,0.))
    return wet,water,macro,sweep

def _ravelling(s):
    """An exposed stone or fracture can pass through the traffic paint.
    Drop Z deliberately, since the upper layer is above the binder."""
    plan=s.project(s.p,(.911739,-.410767,0))
    older=s.noise(.358,5,.591,plan,'Age of resurfacing')
    seam=s.noise((.821,2.13,1.),4,.628,plan,'Areas of binder loss')
    loose=s.noise(16.53,4,.679,plan,'Ravelled shoulders')
    torn=s.noise(74.41,3,.627,plan,'Exposed gravel')
    wear=s.add(s.mul(older,.357),s.mul(seam,.36),s.mul(loose,.211),s.mul(torn,.072))
    raw=s.mask(wear,.504,.601,'Unsealed islands')
    pit=s.mul(raw,s.mask(s.add(s.mul(torn,.584),s.mul(loose,.416)),.523,.648))
    return raw,pit,plan

def _asphalt(s,k='asphalt'):
    import park_weather as rain
    wet,water,macro,sweep=_drainage(s)
    region=k in ('asphalt','asphalt.refill')
    if region:
        hill=rain.surface(s)
        weight=hill[0]
        wet,water=rain.dryout(s,hill,wet,water)
        sweep=s.mix(weight,sweep,hill[4])
    grain=s.noise(58,3,.62,label='Open aggregate')
    fines=s.noise(181,1,.56)
    # Repair cuts in the direction of traffic, spaced independently of the
    # mirror-like rain film. Only isolated cells receive replacement tarmac.
    # Vary the position of saw cuts between adjacent runs of road works.
    # Full lines of rectangular repairs across adjoining lanes look stamped.
    uv=s.project(s.warp(s.warp(s.p,.365,.173,2),13,.062,3),PARK)
    cells=s.vec('MULTIPLY',uv,(.325,.584,0))
    row=s.call(s.node('SeparateXYZ','Trench offsets',True),cells,out=1)
    dx=s.mul(s.math('FLOOR',row),.618034)
    cells=s.vec('ADD',cells,s.call(s.node('CombineXYZ','',True),dx,0,0))
    idx=s.vec('FLOOR',cells)
    sample=s.call(s.node('TexWhiteNoise','Utility works',True),idx)
    patch=s.mask(sample,.941,.945)
    if region:patch=s.mul(patch,s.gain(weight,0.,1.,1.,.017))
    dist=s.vec('ABSOLUTE',s.vec('SUBTRACT',s.vec('FRACTION',cells),.5))
    sides=s.node('SeparateXYZ','',True)
    _set(sides,0,dist)
    edge=s.math('MAXIMUM',sides.outputs[0],sides.outputs[1])
    seams=s.mul(s.mask(edge,.486,.496),patch)
    # Most fractures are submerged or partly sealed. The near-black joint
    # width and individual chips stay independent of the water normal.
    torn=s.warp(s.p,2.1,.38,4)
    vn=s.node('TexVoronoi','Hairline frost splitting',feature='DISTANCE_TO_EDGE',voronoi_dimensions='2D')
    _set(vn,'Vector',torn)
    _set(vn,'Scale',.82)
    brittle=s.noise(.546,5,.58,label='Older exposures and patches')
    crack=s.mul(s.gain(vn.outputs[0],.0008,.0041,1,0),s.mask(macro,.452,.607),
                s.mask(brittle,.436,.609))
    body=s.tint
    if k in ('asphalt.red','asphalt.buff','asphalt.bus'):
        # Applied aggregate loses colour first on the wheel paths, then in
        # small isolated islands at the joint with the underlying macadam.
        edge=s.math('ABSOLUTE',s.node('Attribute','Laid edge',attribute_name='Paint margin').outputs['Fac'])
        p=s.project(s.p,GREEN if k=='asphalt.red' else PARK)
        polish=s.noise((.48,4.2,1.1),4,.664,p,'Tyre pick-up')
        loss=s.add(s.mul(polish,.37),s.mul(grain,.37),s.mul(macro,.26),
                   s.mul(sweep,.064),s.mul(s.mask(edge,.926,.996),.09))
        loss=s.gain(loss,.512,.684,.029,.828)
        if k=='asphalt.bus':
            # Two exposed, lengthwise tracks where southbound buses dock.
            # Signed paint margins run from -1 at the dashed line to +1 at
            # the channel. Carry the scuff through all the clipped triangles.
            attr=s.node('Attribute','Bus pad width',attribute_name='Paint margin').outputs['Fac']
            wandering=s.noise((.264,1.68,.9),3,.582,p,'Tyre drift')
            track=s.math('ABSOLUTE',s.add(attr,.022,s.mul(wandering,.22),-.11))
            twin=s.math('ABSOLUTE',s.add(track,-.635))
            pitting=s.noise((.932,13.,2.),3,.637,p,'Worn out resin')
            tread=s.gain(twin,.031,.197,.81,.0,'Two bus wheel tracks')
            loss=s.math('MAXIMUM',loss,s.mul(tread,s.gain(pitting,.319,.61,.11,1)))
        body=s.mix(loss,s.tint,'464547')
    col=s.tone(body,s.gain(grain,.24,.72,.41,1.64),s.gain(fines,.25,.72,.57,1.45),s.gain(macro,.29,.7,.836,1.143))
    col=s.tone(col,s.gain(patch,0,1,1,.75),s.gain(seams,0,1,1,.51),s.gain(crack,0,1,1,.24),s.gain(wet,0,1,1.21,.589),s.gain(sweep,0,1,1,.876))
    h=s.add(s.mul(grain,.57),s.mul(fines,.16),s.mul(seams,-.5),s.mul(crack,-.66))
    dry=s.gain(wet,0,1,.646,.319)
    if scanned('asphalt_01'):
        # Use intact asphalt as the field. Shift the coarse, lighter
        # aggregate where a trench has been refilled along a different pass.
        chart=s.project(s.warp(s.p,1.217,.129,3),(.428,.9038,0))
        p=s.mix(patch,chart,s.vec('MULTIPLY',uv,.619))
        fine=s.image('asphalt_01','diff',p,1.784)
        chips=s.image('asphalt_01','disp',p,1.784)
        col=s.mix(.952,col,s.tone(fine,(9.92,12.35,15.87)),op='MULTIPLY')
        h=s.add(s.mul(h,.749),s.mul(chips,2.89))
    if scanned('asphalt_02'):
        axis=(-PARK[1],PARK[0],0)
        st=s.project(s.warp(s.p,.43,1.062,3),axis)
        st=s.vec('MULTIPLY',st,(.365,.325,1))
        photo=s.image('asphalt_02','diff',st)
        relief=s.image('asphalt_02','disp',st)
        # The original scan carries two conspicuous long splits. Restrict
        # them to unrelated islands so they cannot tile down the whole hill.
        old=s.mul(s.mask(s.add(brittle,s.mul(macro,.167)),.558,.731),
                  s.gain(patch,0.,1.,1.,.055))
        amount=s.gain(old,0.,1.,.053,.908)
        col=s.wash(col,photo,.111,amount)
        h=s.add(s.mul(h,.822),s.mul(relief,amount,.69))
        if os.path.isfile(os.path.join(MAPS,'asphalt_02_rough.jpg')):
            grain_map=s.image('asphalt_02','rough',st)
            dry=s.mul(dry,s.mix(amount,.966,s.gain(grain_map,.54,.92,.75,1.14)))
    raw,pit,plan=_ravelling(s)
    aged=s.mul(raw,s.gain(patch,0.,1.,1.,.221))
    if scanned('worn_asphalt'):
        gritUV=s.warp(s.warp(plan,.246,.724,3),2.354,.063,3)
        loose=s.image('worn_asphalt','diff',gritUV,1.903)
        pits=s.image('worn_asphalt','disp',gritUV,1.903)
        replacement=s.tone(body,s.tone(loose,(17.825,25.151,35.73)),
                           s.gain(wet,0,1,1.379,.816),s.gain(grain,.294,.726,.571,1.397))
        col=s.mix(s.mul(aged,.858),col,replacement,'Stone where the binder is gone')
        h=s.add(h,s.mul(aged,s.add(s.mul(pits,2.048),-1.633)))
    col=s.tone(col,s.gain(aged,0.,1.,.936,1.252),s.gain(pit,0.,1.,1.,.248))
    h=s.add(h,s.mul(pit,-.799))
    # On raw tarmac the diffusely wet fraction is much larger than the
    # sheet of standing water. Small stones continue to show through it.
    grit=s.mask(s.add(s.mul(fines,.39),s.mul(grain,.61)),.582,.688)
    col=s.mix(s.mul(grit,.19),col,'7E7D76','Pale chips and road grit')
    tangent=s.project(s.p,PARK)
    tort=s.noise((.312,3.597,1.),4,.669,tangent,'Wipe along traffic')
    col=s.tone(col,s.gain(tort,.213,.742,.887,1.087),s.gain(water,0,1,1.,.736))
    film=s.add(s.mul(wet,.993),s.mul(sweep,-.069),s.mul(macro,.076),s.mul(aged,-.321))
    if k=='asphalt.refill':
        # A utility trench is coarser, recedes at the sealed edges and
        # dries more quickly along the crown. Follow the width of the cut.
        edge=s.math('ABSOLUTE',s.node('Attribute','Width of reinstatement',attribute_name='Paint margin').outputs['Fac'])
        seal=s.mask(s.add(edge,s.mul(grain,.062),s.mul(fines,.036)),.971,1.039)
        knot=s.noise(37.21,4,.643,label='Cold-lay aggregate')
        dark=s.gain(knot,.217,.429,.241,1.)
        col=s.tone(col,dark,s.gain(seal,0,1,1.,.494),s.gain(knot,.381,.641,.862,1.273))
        film=s.add(s.mul(film,.527),s.mul(seal,.326))
        h=s.add(h,s.mul(seal,-.446),s.mul(knot,.512))
    if region:
        col,h,film=rain.finish(s,hill,k,col,h,film,wet,water,aged)
    normal=s.relief(s.noise(.831,3,.556),.202,.008,label='Binder and ruts')
    normal=s.relief(h,s.gain(water,0,1,.689,.136),.009,normal,'Aggregate')
    n0=s.relief(s.noise(2.46,3,.529),.185,.0051,label='Clear water surface')
    n0=s.relief(s.noise(38.9,2,.538),.092,.00062,n0,'Air movement')
    n1=s.relief(h,.49,.0046,normal,'Reflections on damp stones')
    # Clarity is reserved for the depressions, not the entire downhill road.
    # Use one index-matched water coat, with the weaker substrate underneath.
    if region:
        n2=s.relief(s.noise((.47,2.718,1.),4,.641,hill[1]),.384,.0172,label='Deformation on the incline')
        n2=s.relief(hill[7],.417,.00361,n2,'Rain on exposed stone')
        n1=s.mix(weight,n1,n2)
    refl=s.vec('NORMALIZE',s.mix(water,n1,n0))
    color_rough=s.gain(dry,.211,.811,.422,.758)
    s.base(col,color_rough,ior=1.438,normal=normal)
    s.set('Specular IOR Level',.258)
    strength=s.math('MAXIMUM',water,s.gain(film,.234,.732,.018,.813))
    brdf=s.gain(film,.211,.777,.471,.207)
    if region:
        brdf=s.mix(weight,brdf,s.gain(film,.327,.985,.534,.136))
        strength=s.mix(weight,strength,s.gain(film,.266,.856,.026,.921))
    rough=s.mix(water,brdf,s.gain(grain,.24,.671,.058,.129))
    s.coat(strength,rough,normal=refl)

def _tar(s,k):
    from park_weather import tar
    tar(s,k)

def _thermoplastic(s,k):
    import park_weather as rain
    wet,water,macro,sweep=_drainage(s)
    hill=rain.surface(s)
    wet,water=rain.dryout(s,hill,wet,water)
    side=s.math('ABSOLUTE',s.node('Attribute','Paint edge',attribute_name='Paint margin').outputs['Fac'])
    edge=s.mask(side,.634,.949,'Ragged edge')
    grain=s.noise(119,2,.58,label='Glass bead grain')
    pit=s.noise(39.6,3,.623,label='Adhesion at the aggregate')
    patch=s.noise(3.9,4,.591,label='Worn patches')
    threshold={'marking.chalk':.607,'marking.new':.648,'marking.ochre':.589,'marking.faded':.555,'marking.primrose':.504,'marking.drive':.492}[k]
    mask=s.add(s.mul(grain,.19),s.mul(pit,.436),s.mul(patch,.296),s.mul(macro,.078),
               s.mul(sweep,.034),s.mul(edge,.116),s.mul(s.noise(1.13,4,.671),.073),-.022)
    if k in ('marking.primrose','marking.drive'):
        broad=s.noise(.697,4,.623,label='Previous coats lost at driveways')
        cross=s.node('Attribute','Across the carriageway',attribute_name='Signed offset / m').outputs['Fac']
        along=s.node('Attribute','Downhill distance',attribute_name='Longitudinal / m').outputs['Fac']
        weather=s.call(s.node('CombineXYZ','Position of an old stripe',True),cross,along,0.)
        coat=s.noise((4.667,.613,1.),3,.631,weather,'Separate wear along double lines')
        age=s.noise((.643,.219,1.),3,.561,weather,'Older and newer sections')
        mask=s.add(mask,s.gain(broad,.387,.63,-.051,.034),s.mul(edge,.027),
                   s.gain(coat,.36,.664,-.054,.044),s.gain(age,.368,.62,-.039,.056))
        if k=='marking.drive':
            # Near the carriageway the outer stripe is lost in patches
            # between the tyre paths and at the carriage entrance. Short
            # runs of paint laid at a different date survive between them.
            track=s.noise((8.19,.962,1.),5,.62,weather,'Breaks in the second coat')
            flake=s.noise(17.3,4,.636,label='Paint peeling from aggregate')
            mask=s.add(mask,s.gain(track,.393,.589,-.067,.116),
                       s.gain(flake,.32,.688,-.045,.034),s.mul(pit,-.159),.069)
    raw,lost,_=_ravelling(s)
    mask=s.add(mask,s.mul(raw,.051),s.mul(lost,.124),-.038 if k!='marking.new' else -.024)
    mask,colour=rain.paint(s,hill,k,mask,s.tint)
    chip=s.mask(mask,threshold-.021,threshold+.051,'Chips and exposed stones')
    binder=s.mix(chip,colour,'4B4843')
    body=s.tone(binder,s.gain(wet,0,1,1.014,.727),s.gain(grain,.28,.72,.649,1.256),
                s.gain(patch,.355,.662,1.01,.825))
    rough=s.gain(wet,0,1,.562,.311)
    normal=s.relief(s.add(s.mul(chip,-.635),s.mul(grain,.29),s.mul(edge,-.31)),
                      s.gain(water,0,1,.64,.075),.00315,label='Polymer lip')
    s.base(body,rough,ior=1.495,normal=normal)
    s.coat(s.gain(wet,0,1,.091,.564),s.gain(water,0,1,.279,.099),
           normal=s.relief(macro,.082,.004,normal))
    # True interruptions in the film. Wet carriageway below stays continuous.
    through=s.mask(mask,threshold+.003,threshold+.046)
    transparent=s.call(s.node('BsdfTransparent','Tar visible below',True),1.)
    s.final=s.call(s.node('MixShader','Lost flakes'),through,s.final,transparent)

def _paving(s,k):
    unit=k=='foot.block'
    paving=k.startswith('paving')
    marking=k=='marking'
    col=s.tint
    wave=s.noise(.88,4,.68,label='Mottled wetting')
    gravel=s.noise(79,2,.61,label='Sand and grit')
    stains=s.noise(7.6,3,.67)
    wet=s.mask(wave,.442,.603)
    n=None
    if paving:
        uv=s.project(s.warp(s.p,8,.012,3),GREEN if k=='paving.green' else PARK)
        chips,joint=s.block(uv,.738,.456,.007,(.67,.66,.64),(1.34,1.29,1.2),.19,'Yorkstone flags')
        col=s.tone(col,chips)
        n=s.relief(s.add(s.mul(joint,-.72),s.mul(chips,.22)),.84,.012,label='Chamfered slabs')
    if marking:
        wet,water,_,sweep=_drainage(s)
        worn=s.mask(s.add(s.mul(gravel,.68),s.mul(stains,.32),s.mul(sweep,.071)),.529,.646)
        col=s.mix(worn,col,'423E3B')
    elif scanned('concrete_floor_02'):
        st=s.project(s.warp(s.p,.53,.38),PARK if paving else None)
        scan=s.image('concrete_floor_02','diff',st,2.27)
        col=s.wash(col,scan,.174,.19 if unit else .51 if paving else .44)
        n=s.relief(s.image('concrete_floor_02','disp',st,2.27),.48,.012,n)
    if unit:
        col=s.tone(col,s.gain(stains,.3,.7,.92,1.101),s.gain(gravel,.28,.72,.873,1.156),s.gain(wet,0,1,1.02,.77))
    else:col=s.tone(col,s.gain(stains,.3,.7,.71,1.23),s.gain(gravel,.28,.72,.65,1.26),s.gain(wet,0,1,1.06,.59))
    n=s.relief(stains,.25,.006,n)
    n=s.relief(gravel,s.gain(wet,0,1,.43,.13),.0038,n)
    s.base(col,s.gain(wet,0,1,.65,.32),normal=n)
    if marking:
        s.coat(s.gain(wet,0,1,.19,1),s.gain(water,0,1,.201,.049))
    else:
        s.coat(s.gain(wet,0,1,.098,.671),s.gain(wet,0,1,.295,.124))


def _glazing(s,k):
    trails=s.noise((25,25,4.3),3,.64,label='Drained droplets')
    wash=s.gain(trails,.297,.715,.056,.135)
    if k=='window':
        # Visual parallax through opaque panes. Refract the view through the
        # outer leaf, then sample a virtual second plane behind the glazing.
        ray=s.vec('REFRACT',s.vec('SCALE',s.geo['Incoming'],None,None,-1),s.geo['Normal'],None,.716)
        room=s.vec('ADD',s.p,s.vec('SCALE',ray,None,None,.97),label='Parallax / behind glass')
        xyz=s.node('SeparateXYZ','Recessed shop and sash',True)
        _set(xyz,0,s.project(room))
        x,z=xyz.outputs[:2]
        f=s.add(x,s.mul(s.island,2.3))
        drape=s.noise((7.6,7.6,.52),2,.62,room,label='Curtain folds')
        draw=s.mask(s.math('SINE',s.mul(f,3.15)),.59,.72)
        curtain=s.mul(draw,s.mask(s.island,.36,.48))
        depth=s.noise((.75,.75,.51),2,.63,room)
        louvre=s.mask(s.math('SINE',s.mul(z,87.2)),-.2,.32)
        blind=s.mul(s.mask(s.island,.78,.86),s.gain(louvre,0,1,.31,1))
        col=s.tone(s.tint,s.gain(depth,.21,.74,.24,1.23),s.gain(s.island,.1,.88,.64,1.23))
        col=s.mix(curtain,col,s.tone('554938',s.gain(drape,.3,.74,.23,1.54)))
        col=s.mix(blind,col,'655A47','Slatted blinds')
        from street_glass import sash
        sash(s,trails,col)
    elif k=='sash.pane':
        # Individual thin exterior pane, separate from the sliding timber leaf.
        from street_glass import sheet
        n,rough,r,mark=sheet(s,trails,False)
        s.base((.949,.957,.964),rough,1.,1.526,n)
        through=s.tone((.984,.979,.963),s.gain(mark,0,1,1.,.884))
        clear=s.call(s.node('BsdfTransparent','Thin daylight pane'),through)
        s.final=s.call(s.node('MixShader','Single glazed sash'),r,clear,s.final)
    elif k=='plate.glass':
        from street_glass import storefront
        storefront(s,trails)
    elif k=='shelter.glass':
        # A real box has two interfaces. The transmitted ray stays parallel
        # in this thin-pane approximation, so do not apply total internal
        # reflection to the exit face as if the ray were inside the glass.
        rain=s.noise((42,42,1.47),4,.571,label='Water drags on safety glass')
        thin=s.mask(rain,.576,.713)
        marks=s.mul(thin,s.mask(trails,.399,.65))
        n=s.relief(s.noise((1.728,1.728,1.017),2),.093,.006,label='Bowed plate')
        n=s.relief(marks,.151,.00048,n,'Residual droplets')
        s.base((.902,.948,.995),s.gain(marks,0,1,.033,.116),1.,1.51,n)
        dot=s.math('ABSOLUTE',s.call(s.node('VectorMath','View angle',True,operation='DOT_PRODUCT'),n,s.geo['Incoming'],out=1))
        degree=s.gain(dot,0,1,1,0)
        f=s.add(.0396,s.mul(.9604,s.math('POWER',degree,5.)))
        pass_tint=s.mix(s.add(.032,s.mul(marks,.211)),1.,s.tint)
        trans=s.call(s.node('BsdfTransparent','Laminated safety screen',True),pass_tint)
        s.final=s.call(s.node('MixShader','Air / plate / air'),f,trans,s.final)
    elif k=='clear':
        # Single, thin shelter glazing. Give the shadow ray the tint too.
        s.base((.008,.011,.012),wash,.86,1.52)
        s.set('Base Color',(.74,.78,.81,1))
        trans=s.call(s.node('BsdfTransparent','Pale blue edge'),s.mix(.092,1.,s.tint))
        f=s.call(s.node('Fresnel','Angle-dependent reflection',True),1.52)
        s.final=s.call(s.node('MixShader','Shelter / toughened glass'),f,trans,s.final)
    else:
        s.base(s.tone(s.tint,.86),wash,.22,1.51)
        s.coat(.36,.081,1.51)
        if k=='busglass':
            trans=s.call(s.node('BsdfTransparent','Interior pass'),(.91,.97,1))
            s.final=s.call(s.node('MixShader','Smoked safety glass'),.42,s.final,trans)


def _metal(s,k):
    mist=s.noise(117,2,.64,label='Fine mist')
    broad=s.noise((5.6,5.6,1.7),3,.66,label='Oxidation and abrasion')
    if k in ('chrome','carpaint'):
        alloy=k=='chrome'
        col=s.tone(s.tint,s.gain(mist,.32,.65,.9,1.1))
        s.base(col,s.gain(mist,.28,.72,.096 if alloy else .181,.24 if alloy else .31),.92 if alloy else .29)
        s.coat(.69 if alloy else .94,s.gain(mist,.38,.67,.048,.128),1.46)
        return
    rubbed=s.add(s.mul(broad,.68),s.mul(mist,.32))
    if k=='rust':
        scale=s.noise(24,3,.63)
        col=s.tone(s.tint,s.gain(broad,.29,.68,.32,1.6),s.gain(scale,.32,.7,.41,1.33))
        col=s.mix(s.mask(rubbed,.55,.688),col,'AF6840')
        n=s.relief(scale,.6,.008)
        n=s.relief(mist,.48,.004,n)
        s.base(col,s.gain(scale,.28,.67,.27,.77),s.gain(rubbed,.51,.64,.46,.12),normal=n)
        return
    painted=k=='paint'
    metal=k=='metal'
    col=s.tone(s.tint,s.gain(broad,.32,.7,.8,1.1),s.gain(mist,.28,.71,.81,1.13))
    if not painted:
        corrosion=s.mask(rubbed,.648 if not metal else .7,.722 if not metal else .746)
        col=s.mix(corrosion,col,'69402A','Oxide exposed at chips')
    n=s.relief(mist,.18 if painted else .28,.0011 if painted else .0021)
    s.base(col,s.gain(rubbed,.32,.69,.21,.53),.69 if metal else (.05 if painted else .32),normal=n)
    s.coat(.29 if painted else .24,.178)


def _plant(s,k):
    if k=='bark':
        furrow=s.noise((8,8,1.3),4,.68,label='Bole ridges')
        flecks=s.noise(59,3,.66)
        lichen=s.mask(s.noise(2.2,3,.62),.552,.694)
        col=s.tone(s.tint,s.gain(furrow,.29,.69,.31,1.59),s.gain(flecks,.29,.72,.59,1.51))
        col=s.mix(s.mul(lichen,.65),col,'67684E')
        n=s.relief(furrow,.79,.044)
        n=s.relief(flecks,.48,.01,n)
        s.base(col,.74,normal=n)
        return
    field=s.noise(.57,4,.6,label='Open and shaded areas')
    fleck=s.noise(4.8,3,.61)
    if k=='leaf':
        col=s.tone(s.tint,s.gain(s.island,0,1,.47,1.47),s.gain(field,.31,.7,.52,1.36),s.gain(fleck,.28,.76,.63,1.47))
        col=s.mix(s.mul(s.mask(fleck,.57,.724),.24),col,'958242')
        s.base(col,s.gain(fleck,.3,.68,.37,.73))
        s.set('Specular IOR Level',.28)
        # Diffuse transmission steepens to gold against a bright sky. Keep
        # paths cheap for the bigger tree stands.
        tr=s.call(s.node('BsdfTranslucent','Light behind leaves'),s.tone(col,(1.42,1.64,1)))
        s.final=s.call(s.node('MixShader','Leaf cuticle',True),.22,s.final,tr)
        return
    lawn=k=='grass'
    grain=s.noise((122,86,19) if lawn else 43,2,.64,label='Fine turf' if lawn else 'Crumb structure')
    col=s.tone(s.tint,s.gain(field,.31,.66,.61,1.25),s.gain(fleck,.3,.68,.69,1.32),s.gain(grain,.26,.71,.21,1.81))
    if lawn:
        col=s.mix(s.mul(s.mask(field,.53,.68),.49),col,s.tone('77633E',s.gain(grain,.26,.73,.23,1.56)))
    n=s.relief(grain,.56,.014,label='Coarse grass or earth')
    s.base(col,.83 if lawn else s.gain(field,.3,.7,.49,.84),normal=n)
    s.set('Specular IOR Level',.12 if lawn else .29)


def _runoff(s,k):
    # Faces are triangles. Their barycentric edge fade makes the falloff
    # independent of which end the builder chose as the leading vertex.
    a=s.node('SeparateXYZ','Triangle / sill jets',True)
    _set(a,0,s.geo['Parametric'])
    x,y=a.outputs[:2]
    z=s.math('SUBTRACT',1,s.add(x,y))
    f=s.mask(s.math('MINIMUM',z,s.math('MINIMUM',x,y)),.008,.137)
    fingers=s.noise((24,24,1.68),3,.62,label='Individual mineral streaks')
    speckles=s.noise(101,1,.63)
    weight=s.mul(f,s.gain(fingers,.357,.661,.017,.394),s.gain(speckles,.23,.77,.34,.917))
    if k=='mineral':
        weight=s.mul(weight,.64)
    # An absorptive deposit, no new specular lobe or extra shadow.
    s.base(s.tint,.92)
    s.set('Specular IOR Level',.01)
    lamp=s.node('LightPath','Direct light',True)
    fac=s.mul(weight,s.math('SUBTRACT',1,lamp.outputs['Is Shadow Ray']))
    # Untinted fibre at the edges. The initial 0.8 colour of a new
    # transparent closure would print the whole polygon on the stone.
    tr=s.call(s.node('BsdfTransparent','Thin wash',True),1.)
    s.final=s.call(s.node('MixShader','Absorptive stain',True),fac,tr,s.final)


def runoff(panel,x,b,w,style,front=-.152):
    """Porous stone below a real projecting sill, expressed in façade space."""
    from random import Random
    import kit
    from mathutils import Vector
    pt=kit._stack[-1] @ Vector((x,0,b))
    rng=Random(round(pt.x*100)*123457 ^ round(pt.y*100)*61719 ^ round(pt.z*100))
    jet=kit.mat('Park Street • condensed soot','3F3C35','sootfall')
    haze=kit.mat('Park Street • dissolved iron','704D32','mineral')
    if rng.random()<.229:
        return
    for side in (-1,1):
        if rng.random()<.158:continue
        lip=x+side*(.5*w+rng.uniform(.018,.086))
        n=rng.choice((1,1,2,2,3))
        for j in range(n):
            width=rng.uniform(.023,.069) if j else rng.uniform(.037,.115)
            depth=rng.uniform(.103,.457) if j else rng.uniform(.158,.648)
            ax=lip-side*j*rng.uniform(.058,.117)
            y=front-j*.0007
            m=jet if rng.random()<.79 else haze
            kit.face([(ax-width*.5,y,b-.058),(ax+rng.uniform(-.033,.033),y,b-depth-.072),(ax+width*.5,y,b-.056)],m)


def _other(s,k):
    if k in ('puddle','water'):
        pool=k=='water'
        waves=s.noise((3.9,11.1,1) if pool else (2.4,1.1,1),3,.52,label='Light breeze / runoff')
        n=s.relief(waves,.33 if pool else .22,.009 if pool else .006)
        if pool:
            n=s.relief(s.noise((8,46,1),2,.53),.24,.002,n)
        s.base(s.tone(s.tint,.56),.077 if pool else .059,.107 if pool else .019,1.334,n)
    elif k=='opal':
        s.base(s.tint,.324,.017)
        s.set('Emission Color',s.tint)
        s.set('Emission Strength',.097)
    elif k=='glow':
        s.base(s.tint,.29,.03)
        s.set('Emission Color',s.tint)
        s.set('Emission Strength',2.55)
    elif k in ('fabric','rubber'):
        textile=k=='fabric'
        g=s.noise(236 if textile else 99,1,.57)
        col=s.tone(s.tint,s.gain(g,.23,.77,.72,1.19))
        s.base(col,.81 if textile else .53,normal=s.relief(g,.3,.0015))
        if textile:
            s.set('Sheen Weight',.15)
            s.set('Sheen Tint',s.tint)
    else:
        s.base(s.tint,.68)


def _verdigris(s,k):
    # Both the oxidised sheet and worn folds use the same world coordinates.
    grain=s.noise((1.38,1.38,.23),4,.64,label='Copper salts / runoff',dist=.36)
    grains=s.noise(72,3,.63,label='Pitting')
    bloom=s.noise(.43,5,.53,label='Sheltered areas',dist=.75)
    patch=s.noise((.304,.219,.133),4,.644,label='Unequal exposure to wind and salt',dist=.25)
    streak=s.noise((7.82,7.82,.43),4,.588,label='Leached seams')
    wear=s.mask(s.add(s.mul(bloom,.42),s.mul(grain,.26),s.mul(grains,.083),s.mul(patch,.237)),.561,.664,'Worn oxide')
    col=s.tone(s.tint,s.gain(grain,.26,.76,.68,1.22),s.gain(grains,.31,.72,.81,1.16))
    col=s.mix(s.mul(.431,s.mask(patch,.466,.701)),col,'9B9D68','Yellow-green deposits')
    col=s.mix(wear,col,'705634','Brown copper emerging at broken patina')
    col=s.tone(col,s.gain(patch,.31,.76,.68,1.17),s.gain(streak,.28,.74,.74,1.104))
    n=s.relief(s.noise(4,2,.54),.29,.009,label='Sheet waviness')
    n=s.relief(grains,.27,.0016,n,'Pits in green film')
    s.base(col,s.gain(grain,.25,.77,.34,.63),s.gain(wear,0,1,.14,.76),normal=n)
    s.coat(s.gain(bloom,.25,.75,.055,.259),.216,normal=n)

from mineral_finish import flags as _flags,stone as _granite,casting as _casting,mastic as _mastic
from mineral_finish import compacted as _compacted,limewash as _limewash
from windfall import material as _windfall
from clay_roofs import material as _pantile
from school_fabric import fabric as _dressed
from plane_bark import material as _maple
from george_stone import stone as _paty
from park_lime import wall as _parade_wall
from walk_masonry import wall as _walk,grit as _grit
from oat_material import weather as _oat
SURFACES = {
    'roof.laid':_bedded,
    'brick.oat':_oat,'brick.oat.face':_oat,'brick.oat.mortar':_oat,'stone.oat':_oat,
    'road.grit':_grit,'brick.walk':_walk,'stone.walk':_walk,
    'brick.tank':_walk,'stone.tank':_walk,'brick.ada':_walk,
    'stone.shop':_parade_wall,'stone.renewal':_parade_wall,'render.park':_parade_wall,
    'stone.fry':_wall,'stone.fry.north':_wall,
    'stone.paty':_paty,'stone.rustic':_paty,
    'bark.plane':_maple,
    'brick.facing':_dressed,'stone.bed':_dressed,'stone.coping':_dressed,
    'stone.bath':_dressed,'stone.tread':_dressed,
    'windfall':_windfall,'gully.iron':_casting,'gully.seal':_mastic,'tile.clay':_pantile,
    'foot.slab':_compacted,'foot.sand':_compacted,
    'stone.kerb':_granite,'foot.channel':_flags,
    'marking.chalk':_thermoplastic,'marking.new':_thermoplastic,
    'marking.ochre':_thermoplastic,'marking.faded':_thermoplastic,
    'marking.primrose':_thermoplastic,'marking.drive':_thermoplastic,
    'road.split':_tar,'road.seal':_tar,
    'asphalt.red':_asphalt,'asphalt.buff':_asphalt,'asphalt.bus':_asphalt,
    'stone.rubble':_wall,'stone.pennant':_wall,'stone.split':_wall,'stone.ashlar':_wall,'stone.vermiculated':_wall,'stone.soiled':_wall,'stone.leached':_wall,
    'flaking':_flaking,'render.viaduct':_viaduct,
    'verdigris':_verdigris,
    'stone':_wall,'stone.repointed':_wall,'stone.parade':_wall,'trim':_wall,'brick':_wall,'render':_wall,'render.wash':_limewash,
    'brick.harris':_wall,'brick.school':_wall,'brick.lime':_limewash,'stone.portland':_wall,
    'slate':lambda s,k:_roof(s),'asphalt':lambda s,k:_asphalt(s),'asphalt.refill':_asphalt,
    'paving':_flags,'paving.green':_flags,'marking':_paving,'concrete':_flags,'foot.block':_flags,
    'glass':_glazing,'window':_glazing,'busglass':_glazing,'clear':_glazing,'sash.pane':_glazing,'plate.glass':_glazing,'shelter.glass':_glazing,
    'paint':_metal,'chrome':_metal,'carpaint':_metal,'iron':_metal,'metal':_metal,'rust':_metal,
    'iron.forged':_dressed,
    'grass':_plant,'soil':_plant,'bark':_plant,'leaf':_plant,
    'sootfall':_runoff,'mineral':_runoff,
    'water':_other,'glow':_other,'opal':_other,'rubber':_other,'matte':_other,'fabric':_other,'puddle':_other,
}


def material(name,color,kind='matte'):
    kind=kind.lower()
    if kind=='paving' and any(x in name.lower() for x in ('green','college')):
        kind='paving.green'
    if kind=='stone' and name.startswith('PS /') and _colour(color)[0]>.406:
        kind='stone.repointed'
    if kind not in SURFACES:
        kind='matte'
    group_name='Bristol • '+kind.replace('.',' / ').title()
    tree=bpy.data.node_groups.get(group_name)
    if tree is None:
        tree=bpy.data.node_groups.new(group_name,'ShaderNodeTree')
        s=Surface(tree)
        SURFACES[kind](s,kind)
        s.finish()
    m=bpy.data.materials.new(name)
    m.diffuse_color=_colour(color)
    m['surface_family']=kind
    if not m.node_tree:
        m.use_nodes=True
    t=m.node_tree
    t.nodes.clear()
    out=t.nodes.new('ShaderNodeOutputMaterial')
    out.location=(240,160)
    g=t.nodes.new('ShaderNodeGroup')
    g.node_tree=tree
    g.width=250
    g.location=(-130,150)
    g.inputs[0].default_value=_colour(color)
    g.select=False
    out.select=False
    t.nodes.active=g
    t.links.new(g.outputs[0],out.inputs[0])
    if kind in ('busglass','clear','sash.pane','plate.glass','shelter.glass'):
        m.surface_render_method='DITHERED'
    return m


def atmosphere(sc, intensity=.23, scale=1250., colour='B4C4D6', bloom=.063):
    """Optional camera-independent airlight using Cycles' anti-aliased Mist.

    scale is in metres, colour is sRGB hex or a scene-linear RGB tuple.
    Keep the first 8 metres of air clear. At 400 m the default haze mixes
    just 7.2% pearl-blue light. The glow's clamp affects its energy only.
    """
    key='Bristol • Silver air'
    mist=sc.world.mist_settings
    mist.start=8.
    mist.depth=max(1.,scale)
    mist.falloff='LINEAR'
    mist.use_mist=True
    layer=sc.view_layers[0]
    layer.use_pass_mist=True
    sc.render.use_compositing=True
    nt=bpy.data.node_groups.get(key) or bpy.data.node_groups.new(key,'CompositorNodeTree')
    nt.nodes.clear()
    if not nt.interface.items_tree:
        nt.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    if hasattr(sc,'compositor_effects'):
        effect=sc.compositor_effects.get(key) or sc.compositor_effects.new(key)
        effect.node_group=nt
        effect.enable_for_render=True
        effect.enable_for_preview=False
    else:
        sc.compositing_node_group=nt
    def node(kind,x,y,label):
        n=nt.nodes.new(kind)
        n.location=x,y
        n.label=label
        n.width=209
        n.select=False
        return n
    r=node('CompositorNodeRLayers',-1040,300,'Street and sky')
    r.scene=sc
    r.layer=layer.name
    blur=node('CompositorNodeBlur',-755,-38,'Soften glass boundaries')
    _set(blur,'Image',r.outputs['Mist'])
    _set(blur,'Size',(2.,2.))
    amount=node('ShaderNodeMath',-471,-38,'Airlight • far distance')
    amount.operation='MULTIPLY'
    _set(amount,0,blur.outputs[0])
    _set(amount,1,min(1.,max(0.,intensity)))
    tint=node('ShaderNodeMix',-143,265,'Moist air • silver blue')
    tint.data_type='RGBA'
    _set(tint,0,amount.outputs[0])
    _set(tint,6,r.outputs['Image'])
    _set(tint,7,_colour(colour))
    a=tint.outputs[2]
    if bloom>0:
        light=node('CompositorNodeGlare',154,216,'Optical scatter • lamps')
        _set(light,'Image',a)
        _set(light,'Type','Fog Glow')
        _set(light,'Quality','High')
        _set(light,'Threshold',1.61)
        _set(light,'Smoothness',.20)
        _set(light,'Strength',bloom)
        _set(light,'Size',.28)
        _set(light,'Clamp',True)
        _set(light,'Maximum',4.)
        a=light.outputs['Image']
    out=node('NodeGroupOutput',452,220,'Developed negative')
    _set(out,0,a)
    return nt
