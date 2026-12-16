"""Receding rain on the climb. All coordinates are in the road survey plane.
The chip field is shared by paint, wearing course and bituminous joint. The
look is independent of the camera, of the object batching and of UV seams.
"""
def surface(s):
    import park_grade as ax
    from shaders import _set
    q=s.vec('SUBTRACT',s.p,(ax.ox,ax.oy,0.))
    along=s.vec('DOT_PRODUCT',q,(ax.a,ax.b,0.))
    off=s.vec('DOT_PRODUCT',q,(ax.b,-ax.a,0.))
    edge=s.math('ABSOLUTE',off)
    plan=s.call(s.node('CombineXYZ','Station and transverse offset',True),along,off,0.)
    influence=s.mul(s.mask(along,75.6,87.2),s.gain(along,375.6,384.1,1,0),
                    s.gain(edge,5.95,8.75,1,0))
    # A separate return climbs Great George Street. Rotate the grain,
    # wheel tracks and water film together. Avoid any off-axis shear at
    # the transition. Both strength functions vanish at the switch.
    station=s.mul(off,-1.)
    cross=s.add(along,-179.528,s.mul(.004765,station))
    span=s.math('ABSOLUTE',cross)
    on=s.mul(s.math('GREATER_THAN',station,12.41),s.math('LESS_THAN',span,8.125))
    wetzone=s.mul(s.mask(station,12.86,22.4),s.gain(station,190.,211.,1.,0.),
                  s.gain(span,4.784,7.81,.842,0.))
    influence=s.math('MAXIMUM',influence,wetzone)
    along=s.add(along,s.mul(on,s.math('SUBTRACT',station,along)))
    off=s.add(off,s.mul(on,s.math('SUBTRACT',cross,off)))
    plan=s.call(s.node('CombineXYZ','Climb and side road',True),along,off,0.)
    # Road camber and porosity guide the wetness. Use the actual colour
    # of the worn aggregate, not a second black reflection over the whole road.
    bend=s.noise((.074,.553,1.),4,.623,plan,'Wash following the fall')
    smear=s.noise((.558,7.413,1.),4,.617,plan,'Direction of travel')
    drift=s.add(s.mul(bend,.338),s.mul(smear,.078),-.208)
    seat=s.math('ABSOLUTE',s.add(off,.178,drift))
    rut=s.math('ABSOLUTE',s.add(s.math('ABSOLUTE',s.add(seat,-1.843)),-.782))
    path=s.gain(rut,.055,.586,1.,0.,'Repeated wheel paths')
    # Sub-centimetre stone tops merge into the general tone as the street
    # recedes. Keep the lower-frequency glints independent of the scan.
    grit=s.warp(plan,79.62,.0064,2)
    pebble=s.node('TexVoronoi','Stone tips • 8–16 mm',feature='F1',voronoi_dimensions='2D')
    _set(pebble,'Vector',grit);_set(pebble,'Scale',68.3)
    chip=pebble.outputs['Color']
    granule=s.gain(pebble.outputs['Distance'],.142,.487,1.,0.)
    mica=s.noise(94.31,2,.587,plan,'Crushed fines')
    pits=s.mask(s.add(s.mul(pebble.outputs['Distance'],.45),s.mul(mica,.55)),.555,.673)
    tooth=s.add(s.mul(granule,s.gain(chip,.27,.71,.261,1.)),s.mul(mica,.386),s.mul(pits,-.312))
    return influence,plan,along,off,path,bend,smear,tooth,pits

def dryout(s,q,wet,water):
    u,p,a,d,w,b,h,t,g=q
    # A steep climb retains its moisture between stones. Away from the
    # sumps it does not support broad pools. Weather attribute allows the
    # portrait scene to remain dry.
    drying=s.node('Attribute','Hours after the shower',True,attribute_type='VIEW_LAYER',
                  attribute_name='Bristol drying').outputs['Fac']
    margin=s.mask(s.math('ABSOLUTE',d),3.487,4.564)
    level=s.add(.521,s.mul(wet,.226),s.mul(b,.191),s.mul(h,.094),
                s.mul(w,.043),s.mul(margin,-.142),-.113)
    moisture=s.mul(level,s.gain(drying,0.,1.,1.,.068))
    mid=s.mul(s.mask(a,137.3,171.1),s.gain(a,262.2,288.7,1.,0.))
    # Old wet patches read well against the Great George junction in
    # M02. Their width does not constrain flaking at the paint edges.
    fraction=s.mul(u,s.gain(mid,0.,1.,1.,.283))
    return s.mix(fraction,wet,moisture),s.mul(water,s.mix(fraction,1.,s.gain(margin,0.,1.,.023,.619)))

def finish(s,q,k,col,height,film,wet,water,aged):
    u,p,a,d,w,b,h,t,g=q
    clump=s.noise((16.328,33.41,1.),3,.585,p,'Islands of wet gravel')
    lost=s.noise((1.543,3.676,1.),4,.626,p,'Pore density')
    pair=s.add(s.mul(clump,.716),s.mul(lost,.194),s.mul(b,.090))
    pale=s.mul(s.gain(t,.164,.979,.528,1.781),s.gain(pair,.391,.628,.522,1.536))
    varied=s.gain(g,0.,1.,1.,.567)
    track=s.gain(w,0.,1.,1.023,.926)
    old=s.gain(aged,0.,1.,1.,.914)
    # Small clusters of pale stones in a soft binder. Let a few flats
    # catch light over several pixels, rather than adding screen grain.
    flats=s.mask(s.add(s.mul(clump,.882),s.mul(h,.118)),.573,.683)
    salt=s.gain(t,.28,.67,.29,1.)
    col=s.tone(col,s.mix(u,1.,s.mul(pale,varied,track,old,1.141)))
    col=s.mix(s.mul(flats,u,salt,.414),col,'B1AFA6','Exposed pale flints')
    height=s.add(height,s.mul(u,t,.397))
    # The water plane bridges much of the pinhole bump at grazing angles.
    # Leave the tops dry and break up the film over porous resurfacing.
    fill=s.add(s.mul(wet,.843),s.mul(h,.127),s.mul(b,.094),s.mul(t,-.558),
               s.mul(s.mask(t,.31,.79),-.135),s.mul(w,.127),s.mul(aged,-.054),.432,
               s.gain(pair,.383,.618,.469,-.552),s.mul(flats,-.131))
    if k=='asphalt.refill':
        fill=s.add(s.mul(fill,.806),s.mul(film,.398))
    mid=s.mul(s.mask(a,142.,172.),s.gain(a,254.,289.,1.,0.))
    fill=s.mix(s.mul(mid,.746),fill,film)
    return col,height,s.mix(u,film,fill)

def paint(s,q,k,mask,tint):
    u,p,a,d,w,b,h,t,g=q
    strips=s.noise((.398,3.047,.5),4,.62,p,'Earlier coats left by the kerb')
    salt=s.noise((1.319,31.4,.5),3,.643,p,'Paint broken along grooves')
    flake=s.add(s.gain(strips,.346,.627,-.029,.079),s.gain(salt,.31,.69,-.035,.042),
                s.mul(w,.019),s.mul(g,.094),s.mul(t,.027))
    pale=.882
    if k in ('marking.ochre','marking.faded'):
        # Both stripes erode, but not at matching sites.
        flake=s.add(flake,.019,s.mul(s.mask(h,.493,.725),.027))
        pale=(.687,.708,.774)
    if k=='marking.new':
        flake=s.mul(flake,.416)
        pale=.96
    if k=='marking.chalk':
        old=s.mul(s.mask(a,334.,342.),s.gain(a,364.,370.,1.,0.),
                  s.mask(s.math('ABSOLUTE',d),2.227,2.564))
        flake=s.add(flake,s.mul(old,.079))
    # Key guides at the island keep a continuous centre to each dash.
    if k in ('marking.chalk','marking.new'):
        flake=s.mul(flake,s.gain(a,361.,370.,1.,.528))
    return s.add(mask,s.mul(u,flake)),s.mix(u,tint,s.tone(tint,pale))

def tar(s,k):
    """Exposed crack, torn feathering, and remnants of tar overband."""
    u,p,a,d,w,b,h,t,g=surface(s)
    x=s.math('ABSOLUTE',s.node('Attribute','Edge of split',attribute_name='Paint margin').outputs['Fac'])
    band=k=='road.seal'
    sap=s.noise(6.654,4,.632,p,'Weathered binder')
    form=s.add(x,s.mul(sap,.622),s.mul(t,.464),s.mul(g,.287),-.493)
    core=s.gain(form,.039,.614 if band else .394,1.,0.)
    mix=s.mask(form,.648,.985)
    shade=s.tone(s.tint,s.gain(core,0,1,1.487,.303 if not band else .732),s.gain(t,.113,.831,.671,1.267))
    n=s.relief(s.add(s.mul(t,.192),s.mul(core,-.645 if not band else .177)),.714,.0062,label='Break through the chips')
    s.base(shade,s.gain(t,.17,.891,.481,.712),ior=1.47,normal=n)
    s.coat(.46 if band else .146,.263,normal=n)
    trans=s.call(s.node('BsdfTransparent','Ragged edges',True),1.)
    s.final=s.call(s.node('MixShader','Split in the top layer'),mix,s.final,trans)
