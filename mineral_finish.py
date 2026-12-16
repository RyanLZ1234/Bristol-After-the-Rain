"""Gravity-driven dirt, exposed aggregate and separate wet/dry behaviour.
A porous slab keeps its colour longer than a continuous water film.
Everything is evaluated in metres and travels with the city, not the lens.
"""
def sheltered(s,loose,mottle,dist=.184):
    # Trace the walls and the nearest objects instead of using a dark band
    # of constant width or baking an occlusion pass into the image.
    dusty=s.shadow(dist,.08)
    return s.mul(s.gain(dusty,.32,.957,1.,0.),s.gain(mottle,.26,.61,.23,1.),
                 s.gain(loose,.29,.69,.34,1.))

def substrate(s,colour,stem,uv,scale,mean,strength,height=None,bump=.01,box_blend=None):
    """Normalise channels. A buff scan should not turn a grey kerb orange."""
    from shaders import scanned
    if not scanned(stem):return colour,height
    img=s.image(stem,'diff',uv,scale,box_blend)
    weight=tuple(1./v for v in mean)
    colour=s.mix(strength,colour,s.tone(img,weight),stem+' / mineral content',op='MULTIPLY')
    height=s.relief(s.image(stem,'disp',uv,scale,box_blend),.631,bump,height,stem+' / topography')
    return colour,height

def stone(s,k):
    from shaders import PARK,scanned
    up=s.vec('DOT_PRODUCT',s.geo['Normal'],(0,0,1))
    bed=s.noise((8.,11.,112.),3,.633,label='Laminated face')
    grain=s.noise(224.,3,.57,label='Exposed sand')
    flaws=s.noise(94.,2,.628,label='Small voids')
    patina=s.noise(4.136,5,.614,label='Curbside deposits')
    water=s.noise(1.12,4,.59,label='Drying curb')
    z=s.mask(up,.317,.886)
    rub=s.mul(s.mask(up,.074,.48),s.gain(up,.791,.962,1,0))
    dirt=sheltered(s,flaws,patina,.09)
    white=s.mul(s.mask(grain,.608,.729),.274)
    hole=s.mul(s.gain(flaws,.242,.337,1.,0.),s.gain(patina,.386,.55,0,1))
    damp=s.mask(s.add(water,s.mul(dirt,.122),s.mul(z,-.104)),.331,.687)
    col=s.tone(s.tint,s.gain(z,0,1,.868,1.018),s.gain(bed,.277,.678,.869,1.116),
               s.gain(patina,.34,.649,.772,1.073),s.gain(grain,.267,.733,.658,1.231),
               s.gain(damp,0,1,.979,.684))
    # Two continuous coordinates across both the side and the head.
    # No texture switch where the pavement turns down to the gutter.
    course=s.node('Attribute','Station',attribute_name='Pennant / chainage').outputs['Fac']
    ring=s.node('Attribute','Unrolled stone',attribute_name='Pennant / wrap').outputs['Fac']
    p=s.warp(s.call(s.node('CombineXYZ','Rolled Pennant',True),course,ring,0.),.794,.097,3)
    uv=s.vec('ADD',p,s.vec('MULTIPLY',s.island,(11.241,6.693,8.167)))
    col,n=substrate(s,col,'rock_surface',uv,.937,(.16,.12,.084),.886,None,.00297)
    col,n=substrate(s,col,'dirty_concrete',uv,1.997,(.257,.235,.196),.414,n,.00226)
    col,n=substrate(s,col,'gravel_concrete_04',uv,.893,(.199,.167,.116),.387,n,.0099)
    # Planes of the sedimentary bed stay parallel to the head of the
    # individual stone. AOD noise alone would run downhill through it.
    h=s.node('Attribute','Height beneath the arris',attribute_name='Pennant / depth').outputs['Fac']
    t=s.node('Attribute','Independent quarry cut',attribute_name='Pennant / chainage').outputs['Fac']
    trace=s.noise(3.55,4,.617,label='End weathering')
    split=s.add(h,s.mul(patina,.0137),s.mul(grain,.0013),s.mul(trace,.024))
    q=s.call(s.node('CombineXYZ','Bedding plane',True),t,split,.0)
    strata=s.noise((11.8,102.,1.),4,.613,q,'Laminations')
    fissure=s.noise((5.34,191.,1.),3,.602,q,'Dark seams')
    lift=s.gain(s.add(strata,s.mul(fissure,.31)),.407,.866,.564,1.223)
    face=s.mask(h,.008,.029)
    loss=s.mul(face,s.mask(trace,.549,.719),s.gain(s.island,.417,.94,.013,.684))
    grime=s.gain(s.add(h,s.mul(patina,.051)),.063,.161,.983,.729)
    col=s.mix(face,col,s.tone(col,grime))
    col=s.mix(loss,col,s.tone(col,lift,s.gain(fissure,.258,.443,.391,1.01)))
    col=s.mix(s.mul(face,s.mask(h,.069,.13),s.mask(patina,.56,.648)),col,'34351F')
    n=s.relief(s.mul(loss,s.add(s.mul(strata,.651),s.mul(fissure,.348))),.476,.0049,n,'Split edges at road level')
    col=s.mix(white,col,'BDB5A6','Quartz chips in grey matrix')
    col=s.mix(s.mul(rub,.152,s.gain(grain,.342,.648,.34,1.)),col,'A7A496')
    col=s.mix(s.mul(damp,s.mask(patina,.54,.691),.44),col,'535137','Lichen on the shaded edge')
    col=s.tone(col,s.gain(dirt,0,1,1.,.197),s.gain(hole,0,1,1.,.27))
    n=s.relief(s.add(s.mul(bed,.17),s.mul(grain,.37),s.mul(flaws,.21),s.mul(hole,-.734)),.541,.00367,n)
    # Pigment bonded to the *same* rolled, split granite as the rest of
    # the block. Coverage is weakest on worn edges and in old flake scars.
    lead=s.node('Attribute','First bar',attribute_name='Pennant / tab').outputs['Fac']
    half=s.node('Attribute','Tab radius',attribute_name='Pennant / bar').outputs['Fac']
    thick=s.math('ABSOLUTE',half)
    other=s.add(s.math('ABSOLUTE',s.add(lead,-.177)),s.mask(half,-.012,0.))
    edge=s.math('MINIMUM',s.math('ABSOLUTE',lead),other)
    inside=s.mask(s.add(thick,s.mul(edge,-1.),s.mul(flaws,.017),-.008),-.004,.004)
    leadout=s.mul(s.mask(thick,.032,.034),s.gain(h,.104,.124,1.,0.),s.gain(ring,.126,.145,1.,0.))
    chips=s.mask(s.add(s.mul(patina,.32),s.mul(grain,.316),s.mul(flaws,.42),s.mul(rub,-.073)),.421,.558)
    tint=s.tone('E5BE52',s.gain(grain,.324,.64,.71,1.016))
    yellow=s.mul(inside,leadout,chips)
    col=s.mix(yellow,col,tint,'Abraded kerb bars')
    s.base(col,s.gain(damp,0,1,.747,.459),ior=1.456,normal=n)
    s.set('Specular IOR Level',.337)
    s.coat(s.mul(damp,.171),.33,normal=n)

def flags(s,k):
    from shaders import PARK,GREEN,scanned
    unit=k=='foot.block'
    cut=k.startswith('paving')
    channel=k=='foot.channel'
    axis=GREEN if k=='paving.green' else PARK
    uv=s.project(s.p,axis)
    rough=s.noise(68.1,4,.68,label='Spalled exposed grit')
    sand=s.noise(183,2,.61,label='Fine roll')
    damp=s.noise(.316,3,.65,label='Remnant moisture')
    blooms=s.noise(3.4,5,.67,label='Dirty water')
    weather=s.noise(13.93,3,.69,label='Surface fouling')
    wet=s.mask(s.add(s.mul(blooms,.162),s.mul(damp,.708),s.mul(rough,.13)),.284,.658)
    grit=s.gain(s.add(s.mul(rough,.61),s.mul(sand,.39)),.533,.631,0.,.39)
    void=s.gain(s.add(s.mul(rough,.77),s.mul(sand,.23)),.268,.384,1.,0.)
    n=None;col=s.tint;bed=0.;rim=0.
    if cut:
        # Concrete flags, isolated replacements, eroded arrises. Running
        # bonds change alignment once on College Green, not per polygon.
        p=s.project(s.warp(s.warp(s.p,2.417,.019,2),39,.0098,3),axis)
        chips,bed=s.block(p,.73,.461,.0065,(.797,.786,.759),(1.179,1.147,1.164),.31,'Sand-filled gaps')
        _,rim=s.block(p,.73,.461,.014,1.,1.,0.,'Shallow edge wear')
        edge=s.mul(rim,s.gain(weather,.419,.602,0.,.61))
        shoulder=s.mul(rim,s.gain(blooms,.412,.677,.069,.61))
        col=s.tone(col,chips,s.gain(shoulder,0,1,1.,.528))
        col=s.mix(edge,col,s.tone(s.tint,1.164))
        n=s.relief(s.add(s.mul(bed,-.741),s.mul(rim,-.424),s.mul(chips,.28)),.623,.008,label='Dressed flag edge')
    if scanned('gravel_concrete_04'):
        p=s.project(s.warp(s.p,.39,.179),axis)
        col,n=substrate(s,col,'gravel_concrete_04',p,2.138,(.199,.167,.116),.623,n,.0198)
        col,n=substrate(s,col,'dirty_concrete',uv,3.318,(.257,.235,.196),.522,n,.00711)
    if scanned('concrete_floor_02'):
        p=s.project(s.warp(s.p,.816,.218),axis)
        stain=s.image('concrete_floor_02','diff',p,3.462)
        col=s.wash(col,stain,.163,.0821 if unit else .117)
        n=s.relief(s.image('concrete_floor_02','disp',p,3.462),.546,.014,n)
    # Fine white grit, dark pinholes, and biological growth collect at
    # boundaries. The walk is matt even where the plaster is reflected.
    tarnish=sheltered(s,rough,weather,.281)
    detritus=s.math('MAXIMUM',tarnish,s.mul(bed,s.gain(blooms,.371,.61,.11,.71)))
    col=s.tone(col,s.gain(wet,0,1,1.007,.711),s.gain(blooms,.236,.722,.839,1.134),
               s.gain(weather,.24,.72,.781,1.098),s.gain(rough,.253,.681,.753,1.14),
               s.gain(sand,.278,.718,.794,1.176))
    col=s.mix(s.mul(grit,.541),col,'B8B3A4')
    col=s.tone(col,s.gain(void,0,1,1.,.177))
    col=s.mix(s.mul(detritus,s.mask(blooms,.417,.621),.78),col,'5D5E38','Moss and recessed joints')
    col=s.tone(col,s.gain(detritus,0,1,1.,.218))
    n=s.relief(weather,.359,.0076,n)
    n=s.relief(s.add(s.mul(sand,.32),s.mul(rough,.73),s.mul(void,-.42),s.mul(grit,.236)),.603,.00431,n,'Granular laitance')
    # A draining channel is more saturated than the slabs above it.
    polish=s.mul(wet,s.gain(rough,.318,.613,.973,.557))
    s.base(col,s.gain(polish,0,1,.857,.451 if channel else .633),ior=1.462,normal=n)
    s.set('Specular IOR Level',.409 if channel else .285)
    s.coat(s.mul(polish,.338 if channel else .101),.286 if channel else .394,normal=n)


def compacted(s,k):
    """A worn surface with a coarser edge, or the mix of sand in the joint."""
    from shaders import PARK,scanned
    slab=k=='foot.slab'
    top=s.node('Attribute','Wear on the top arris',attribute_name='Paving / fresh face').outputs['Fac'] if slab else 0.
    edge=s.node('Attribute','Distance from worn path',attribute_name='Paving / shelter').outputs['Fac'] if slab else .0
    p=s.project(s.p,PARK)
    dirt=s.noise(4.63,5,.679,label='Water-borne deposits')
    fines=s.noise(166.,3,.664,label='Loose sand')
    flecks=s.noise(61.,4,.613,label='Dense fine aggregate')
    chalk=s.noise(23.7,5,.683,label='Calcareous spots')
    patina=s.noise(.953,4,.634,label='Walked areas')
    pool=s.noise(1.725,4,.69,label='Water lingering in sheltered marks')
    dark=s.gain(s.add(s.mul(dirt,.673),s.mul(patina,.327)),.339,.668,1.065,.876)
    age=s.gain(s.island,.029,.985,.921,1.068)
    binder=s.gain(flecks,.302,.728,.916,1.065) if slab else s.gain(flecks,.28,.689,.357,1.556)
    col=s.tone(s.tint,age,dark,binder,s.gain(chalk,.31,.707,.892,1.088),
                 s.gain(fines,.297,.705,.804,1.137))
    n=None
    if scanned('gravel_concrete_04'):
        # Remove the sand-grain scale repetition from the paving scan.
        uv=s.project(s.warp(s.p,.65,.226),PARK)
        image=s.image('gravel_concrete_04','diff',uv,1.507)
        height=s.image('gravel_concrete_04','disp',uv,1.507)
        col=s.mix(.343 if slab else .748,col,s.tone(image,(5.025,5.99,8.62)),op='MULTIPLY')
        n=s.relief(height,.499,.0096,label='Exposed stones')
    if slab:
        col,n=substrate(s,col,'dirty_concrete',p,2.532,(.257,.235,.196),s.gain(edge,0.,1.,.295,.543),n,.00416)
        col,n=substrate(s,col,'rock_surface',p,.932,(.16,.12,.084),s.gain(edge,0.,1.,.155,.314),n,.0021)
    elif scanned('concrete_moss'):
        moss=s.image('concrete_moss','diff',p,1.497)
        col=s.mix(s.gain(dirt,.467,.63,.032,.518),col,moss,'Damp sand')
        n=s.relief(s.image('concrete_moss','disp',p,1.497),.891,.029,n)
    sheltered=s.shadow(.109,.116)
    damp=s.add(s.mul(pool,.612),s.mul(patina,.264),s.mul(dirt,.163),s.mul(top,-.089),s.mul(edge,.104))
    film=s.mask(damp,.372,.612)
    pore=s.gain(s.add(s.mul(flecks,.74),s.mul(fines,.26)),.256,.371,1.,0.)
    quartz=s.gain(fines,.584,.691,0.,.127 if slab else .263)
    col=s.mix(quartz,col,'BDBAB2')
    col=s.tone(col,s.gain(pore,0.,1.,1.,.248),s.gain(film,0,1,1.,.737))
    spore=s.mul(s.mask(damp,.483,.643),s.mask(chalk,.456,.621),s.gain(top,.14,.764,1.,.038))
    col=s.mix(s.mul(spore,.803),col,'4B5728','Deposits in the joints')
    col=s.tone(col,s.gain(sheltered,.296,.99,.366,1.))
    if slab:
        # Small Pennant flags beside the gardens have dark, friable
        # shoulders. Green growth tracks the actual edge of each stone.
        bank=s.node('Attribute','Weathered joint',attribute_name='Paving / weathered edge').outputs['Fac']
        clump=s.noise(4.42,4,.649,label='Living moss')
        pocket=s.add(s.mul(clump,.43),s.mul(flecks,.226),s.mul(fines,.19),s.mul(pool,.154))
        shade=s.mul(s.mask(bank,.032,.958),s.gain(pocket,.301,.571,.117,.865))
        moss=s.mul(s.mask(bank,.262,.954),s.mask(pocket,.479,.586))
        col=s.tone(col,s.gain(shade,0.,1.,1.,.231))
        col=s.mix(moss,col,s.tone('546D21',s.gain(fines,.311,.625,.224,1.237)),'New growth at old joints')
        n=s.relief(s.add(s.mul(shade,-.46),s.mul(moss,.972)),.61,.00491,n)
        gum=s.noise(11.389,4,.609,label='Old adherent marks')
        mark=s.mask(s.add(s.mul(chalk,.86),s.mul(gum,.46)),.891,.949)
        col=s.mix(s.mul(mark,.699),col,'282724','Tar specks')
        # A rough aggregate face at the kerb, with much smoother wear
        # in the middle of the path and little drying near the plinth.
        scatter=s.noise(39.71,4,.667,label='Pavement splashes')
        runoff=s.noise(9.77,4,.71,label='Splashes along the flags')
        band=s.mask(s.add(edge,s.mul(runoff,.506),s.mul(dirt,.721)),.887,1.541)
        splash=s.mask(s.add(s.mul(chalk,.199),s.mul(scatter,.631),s.mul(runoff,.17)),.519,.617)
        spot=s.mul(band,splash)
        col=s.tone(col,s.gain(top,.059,.73,.472,1.074),s.gain(band,0,1,1.,.72))
        col=s.mix(spot,col,s.tone(col,(.167,.19,.14)),'Seepage and rain spots')
        pale=s.mul(s.mask(scatter,.586,.68),s.mask(runoff,.556,.66),s.mask(dirt,.416,.66))
        col=s.mix(s.mul(pale,s.gain(edge,.05,.948,.313,.677)),col,'C8C0AC','Dry silt')
        n=s.relief(spot,.582,.0031,n)
    n=s.relief(dirt,.339,.008,n)
    n=s.relief(s.add(s.mul(pore,-.73),s.mul(flecks,.28),s.mul(fines,.478)),
               .547 if slab else .816,.0049 if slab else .0094,n,'Granular relief')
    rough=s.gain(film,0.,1.,.811,.512 if slab else .731)
    s.base(col,rough,ior=1.473,normal=n)
    s.set('Specular IOR Level',.279 if slab else .211)
    s.coat(s.mul(film,.193 if slab else .069),.316,normal=n)

def masonry(s,k,col,n,datumHeight,blot,damp,scour,run):
    """Particulate darkening, runoff paths and patchy salt crystals.
    Datum is in metres above the corresponding pavement or lower lane."""
    from shaders import scanned
    h=datumHeight
    brick=k.startswith('brick')
    plaster=(k=='render')
    uv=s.project(s.warp(s.p,.833,.143,4))
    st=s.project(s.warp(s.p,.286,.332,3))
    weak=s.noise((1.616,1.616,2.516),5,.672,label='Capillary pathways')
    steep=s.noise((21.3,21.3,2.068),4,.681,label='Rust and rain streaks')
    splash=s.noise(36.13,4,.691,label='Dried splashes')
    particulate=s.noise(151.24,3,.627,label='Broken mineral grain')
    # Isolated fillets and ledges dry differently. A separate dark toe
    # and a discontinuous higher evaporation front avoid a uniform band.
    height=s.add(h,s.mul(weak,.476),s.mul(blot,.348),s.mul(damp,.56),s.mul(splash,.104),-.743)
    toe=s.gain(s.add(h,s.mul(splash,.168),s.mul(blot,.181)),.174,.323,1.,0.,'Splash at grade')
    swell=s.mul(s.gain(height,-.047,.633,1.,0.),s.gain(weak,.267,.694,1.,.219))
    band=s.math('MAXIMUM',s.mul(toe,.795),swell)
    grain=s.gain(s.add(s.mul(splash,.65),s.mul(particulate,.35)),.432,.63,.134,1.)
    salt=s.mul(s.mask(height,.166,.237),s.gain(height,.331,.419,1.,0.),
               s.mask(weak,.362,.568),s.mask(splash,.504,.658),s.gain(blot,.332,.689,.156,.814))
    col=s.tone(col,s.gain(particulate,.283,.721,.749,1.216))
    # Normalise the local mineral colours against the scan, separately
    # from the paint, soot and lichen left by several periods of exposure.
    amount=s.gain(band,0.,1.,.237 if brick else .341,.808)
    col,n=substrate(s,col,'dirty_concrete',st,2.459,(.257,.235,.196),amount,n,.0037)
    if not brick:
        col,n=substrate(s,col,'rock_surface',uv,1.86,(.161,.12,.084),.372 if plaster else .471,n,.0047)
    if scanned('lichen_rock'):
        bio=s.image('lichen_rock','diff',uv,1.534)
        vessel=s.mask(bio,.041,.232)
        exposed=s.mul(s.gain(s.add(s.mul(blot,.397),s.mul(weak,.414),s.mul(run,.189)),.407,.621,.055,1.),
                      s.gain(h,.22,5.873,.667,.114))
        moss=s.mul(vessel,exposed)
        col=s.mix(s.mul(moss,.613),col,s.mix(.427,col,s.tone(bio,(1.016,1.091,.823))),'Patches of dead lichen')
        broken=s.mul(s.image('lichen_rock','disp',uv,1.534),exposed)
        n=s.relief(broken,.451,.0061,n,'Loose weathering crust')
    slate=s.mul(s.mask(s.add(s.mul(splash,.27),s.mul(run,.363),s.mul(damp,.367)),.506,.666),
                s.gain(height,.118,1.412,1.,0.),grain)
    col=s.mix(slate,col,s.tone(col,(.302,.291,.264)),'Soil from the pavement')
    stain=s.mul(s.mask(s.add(s.mul(steep,.352),s.mul(weak,.319),s.mul(run,.329)),.549,.631),
                s.gain(h,.027,1.496,.428,.061))
    col=s.mix(stain,col,s.tone(col,(.515,.269,.121)),'Iron leaching under fittings')
    col=s.mix(band,col,s.tone(col,(.435,.452,.391)),'Lower courses retaining rain')
    col=s.mix(s.mul(salt,.456),col,'B5AC93','Broken salt front')
    if scanned('concrete_moss'):
        im=s.image('concrete_moss','diff',st,2.366)
        green=s.mul(s.mask(s.add(s.mul(weak,.365),s.mul(blot,.271),s.mul(damp,.28),s.mul(splash,.084)),.402,.571),
             s.gain(height,.09,.633,.587,0.),s.gain(splash,.329,.604,.32,1.))
        col=s.mix(green,col,s.tone(im,(.511,.682,.624)),'Moss just above the joint')
        n=s.relief(s.mul(s.image('concrete_moss','disp',st,2.366),green),.38,.0083,n)
    col=s.tone(col,s.gain(toe,0.,1.,1.,.519))
    n=s.relief(s.add(s.mul(splash,.47),s.mul(particulate,.419),s.mul(salt,.371)),.447,.0037,n)
    return col,n,band


def limewash(s,k):
    """Fine chalky roughcast. A sound coat hides the rock underneath.
    Direction changes in the trowel and local repairs remain in the skim.
    """
    z=s.call(s.node('SeparateXYZ','AOD / m',True),s.p,out=2)
    def attr(label):return s.node('Attribute',label,attribute_name=label).outputs['Fac']
    h=s.math('SUBTRACT',z,attr('Bristol street level'))
    d=s.math('SUBTRACT',attr('Bristol head of render'),z)
    drift=s.warp(s.p,.29,.434,4)
    spread=s.noise(.264,6,.629,drift,'Years between coats')
    scour=s.noise(3.14,4,.631,label='Trowel marks')
    grit=s.noise(89.42,3,.687,label='Fine quartz in the finish')
    lime=s.noise(224.1,3,.617,label='Unbound powder')
    leaks=s.noise((2.3,2.3,.216),5,.621,drift,'Run off the flashings')
    track=s.noise((14.707,14.707,.93),4,.683,label='Runs down the wall')
    drop=s.noise(39.7,4,.66,label='Splashback')
    unbound=s.add(s.mul(grit,.281),s.mul(scour,.331),s.mul(spread,.388))
    area=s.mask(unbound,.559,.628,'Chalking')
    p=s.project(s.warp(drift,1.342,.091,3))
    col=s.tone(s.tint,s.gain(spread,.269,.682,.903,1.031),s.gain(grit,.28,.718,.892,1.089),
               s.gain(lime,.272,.713,.916,1.074),s.gain(leaks,.292,.698,.953,1.015))
    scum=s.gain(s.add(h,s.mul(scour,.393),s.mul(spread,.48),s.mul(drop,.176)),.503,.839,1.,0.)
    strength=s.add(.071,s.mul(area,.131),s.mul(scum,.339))
    col,n=substrate(s,col,'concrete_wall_005',p,1.368,(.139,.118,.096),strength,None,.00127)
    # The seed of an old flake is below the evaporation line or under
    # a drip. Do not repeat photographic marks across empty gables.
    patch=s.mask(s.add(s.mul(unbound,.461),s.mul(spread,.183),s.mul(scour,.356)),.627,.639)
    col=s.mix(s.mul(patch,.461),col,s.tone(s.tint,(1.031,1.043,1.078)),'Touch-up')
    length=s.add(.19,s.mul(s.mask(leaks,.432,.686),1.106),s.mul(track,.38),s.mul(grit,.108))
    stain=s.mul(s.mask(d,-.19,-.013),s.gain(s.math('DIVIDE',d,length),.02,.944,.97,0.),
                s.gain(s.add(s.mul(track,.551),s.mul(leaks,.297),s.mul(scour,.152)),.364,.639,.083,.857))
    col=s.mix(stain,col,s.tone(col,(.41,.38,.331)),'Deposits under cappings')
    recession=s.shadow(.318,.097)
    edge=s.gain(recession,.51,.965,.976,.0)
    col=s.mix(s.mul(edge,s.gain(track,.293,.691,.291,.813)),col,s.tone(col,(.618,.54,.456)),'Edges of old fittings')
    damage=s.mul(s.mask(s.add(s.mul(drop,.471),s.mul(track,.359),s.mul(scour,.17)),.488,.638),
                 s.math('MAXIMUM',scum,s.mul(area,.076)))
    col=s.mix(scum,col,s.tone(col,(.637,.613,.517)),'Foot of the plaster')
    col=s.mix(damage,col,s.tone(col,(.466,.434,.324)),'Grit thrown onto the wall')
    if k=='brick.lime':
        # Older lime coats partly fill the brick joints. Where a wall was
        # recently patched those courses disappear into near-flat plaster.
        cut=s.project(s.warp(s.warp(s.p,1.411,.021,3),16.8,.0091,3))
        units,bed=s.block(cut,.224,.075,.0052,(.946,.949,.947),
                           (1.061,1.054,1.048),1.,'Relief under the limewash')
        _,roll=s.block(cut,.224,.075,.0114,1.,1.,0.,'Brush over the pointing')
        wear=s.noise((6.18,6.18,8.35),5,.64,label='Older coats showing through')
        show=s.add(s.mul(spread,.518),s.mul(wear,.253),s.mul(scour,.229))
        trace=s.gain(show,.379,.621,.112,.915,'Thin wash')
        detail=s.mul(trace,s.add(s.mul(roll,.258),s.mul(bed,.634)))
        chips=s.add(s.mul(wear,.371),s.mul(drop,.224),s.mul(grit,.138),s.mul(spread,.267),
                    s.mul(damage,.096),s.mul(stain,.106),s.mul(edge,.08),s.mul(scum,.036))
        torn=s.mask(chips,.674,.696,'Small losses under the overhang')
        lip=s.mul(s.mask(chips,.648,.663),s.gain(chips,.671,.68,1.,0.))
        col=s.mix(trace,col,s.tone(col,units))
        col=s.tone(col,s.gain(detail,0.,1.,1.,.92),s.gain(lip,0,1,1.,1.108))
        col=s.mix(torn,col,s.mix(bed,'905539','ADA289'),'Spalled lime / clay and mortar')
        n=s.relief(s.add(s.mul(detail,-.871),s.mul(torn,-.67),s.mul(lip,.203),
                         s.mul(units,.287)),.534,.006,n,'Old wall under a soft white skin')
    col=s.tone(col,s.gain(recession,.152,.998,.467,1.))
    n=s.relief(scour,.213,.0041,n,'Wavy skim')
    n=s.relief(s.add(s.mul(grit,.57),s.mul(lime,.33),s.mul(damage,-.482),s.mul(patch,.182)),
               .429,.00262,n,'Sand in render')
    s.base(col,s.gain(scum,0.,1.,.812,.639),ior=1.496,normal=n)
    s.set('Specular IOR Level',.271)


def casting(s,k):
    # Worn ductile iron: porous scale in the troughs, slightly proud
    # polished runs across the milled edges, trapped dirt in the sockets.
    patina=s.noise(11.3,5,.716,label='Weathered ductile iron')
    scab=s.noise(66.,4,.676,label='Coalescing oxide')
    pit=s.noise(208.,2,.63,label='Porosity')
    silt=sheltered(s,pit,scab,.028)
    loss=s.mask(s.add(s.mul(patina,.458),s.mul(scab,.347),s.mul(pit,.195),s.mul(silt,.089)),.525,.643)
    col=s.tone(s.tint,s.gain(patina,.28,.715,.648,1.682),s.gain(pit,.34,.73,.696,1.35))
    scale=s.tone('855338',s.gain(scab,.297,.697,.305,1.139),s.gain(pit,.28,.681,.63,1.077))
    col=s.mix(loss,col,scale,'Corroded wells')
    col=s.mix(silt,col,s.tone('3F3422',s.gain(pit,.28,.644,.477,1.096)))
    n=s.relief(scab,.511,.0016)
    n=s.relief(loss,.549,.00241,n)
    n=s.relief(pit,.471,.00126,n)
    s.base(col,s.gain(s.add(s.mul(loss,.731),s.mul(scab,.32)),0.,1.,.359,.713),
           s.gain(loss,0.,1.,.569,.046),normal=n)
    s.coat(s.gain(s.add(loss,silt),0.,1.,.106,.032),.288,normal=n)



def mastic(s,k):
    """Pitch packed against a casting. Broken limestone in a wet black binder."""
    chip=s.noise(113.7,4,.713,label='Loose limestone')
    sand=s.noise(329.,2,.674,label='River sand')
    mix=s.noise(34.,4,.643,label='Mortar density')
    seat=s.shadow(.021,.162)
    exposed=s.add(s.mul(chip,.73),s.mul(sand,.17),s.mul(mix,.153))
    worn=s.mask(exposed,.554,.652)
    pore=s.mask(exposed,.311,.367)
    col=s.tone(s.tint,s.gain(mix,.173,.686,.429,1.22),s.gain(pore,0.,1.,.223,1.))
    col=s.mix(worn,col,s.tone('767167',s.gain(chip,.463,.841,.264,1.262)),'Exposed limestone')
    col=s.tone(col,s.gain(sand,.214,.674,.58,1.13),seat)
    n=s.relief(mix,.682,.00263)
    n=s.relief(s.add(s.mul(worn,.417),s.mul(chip,.511),s.mul(pore,.316)),.782,.00341,n)
    n=s.relief(sand,.419,.0011,n)
    s.base(col,s.gain(chip,.176,.771,.381,.778),ior=1.429,normal=n)
    s.coat(s.gain(mix,.2,.81,.147,.028),.334,normal=n)
