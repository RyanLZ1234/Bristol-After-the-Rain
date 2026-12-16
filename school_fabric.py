"""Damp and salt at projecting ledges on Unity Street. Shared wetting
fields evaluated in metres on the brick, dressed stone and mortar alike."""
from mineral_finish import substrate

def fabric(s,k):
    from shaders import scanned
    if k=='iron.forged':return forge(s)
    fired=k=='brick.facing'
    lime=k=='stone.bed'
    brick=fired or lime
    tread=k=='stone.tread'
    cap=k=='stone.coping'
    z=s.call(s.node('SeparateXYZ','Height AOD',True),s.p,out=2)
    datum=s.node('Attribute','Local pavement',attribute_name='Bristol street level').outputs['Fac']
    top=s.node('Attribute','Underside of ledge',attribute_name='Bristol overhang').outputs['Fac']
    h=s.math('SUBTRACT',z,datum)
    down=s.math('SUBTRACT',top,z)
    vertical=s.vec('DOT_PRODUCT',s.geo['True Normal'],(0,0,1))
    up=s.gain(vertical,.417,.929,0,1)
    bank=s.noise((3.58,3.58,1.597),5,.613,label='Retained damp')
    rind=s.noise(7.69,5,.688,label='Spalling surface')
    running=s.noise((12.02,12.02,1.58),5,.69,label='Tracks below the cap')
    drip=s.noise((48.76,48.76,4.784),4,.683,label='Salt crystals at rivulets')
    crystal=s.noise(86.94,3,.673,label='Mineral bloom')
    pores=s.noise(216,2,.629,label='Pitted grain')
    tracks=s.add(s.mul(running,.365),s.mul(bank,.24),s.mul(drip,.217),
                 s.mul(rind,.107),s.mul(crystal,.071))
    head=s.mul(s.gain(down,-.176,-.064,0.,1.),s.gain(down,.021,.352,1.,0.))
    dark=s.gain(s.add(h,s.mul(bank,.47),s.mul(rind,.221),s.mul(crystal,.081)),.412,.608,1.,0.)
    toe=s.mul(dark,s.gain(crystal,.23,.59,.283,1))
    water=s.mask(s.add(s.mul(rind,.25),s.mul(bank,.38),s.mul(running,.37)),.407,.663)
    # Rain and soot flow across courses in world coordinates. Each cut
    # stone has its own quarry sample, including the sloping and turned
    # faces. Blend three orthographic samples through the arris.
    origin=s.vec('MULTIPLY',s.island,(21.93,54.36,-27.82))
    uv=s.vec('ADD',s.warp(s.p,.713,.155,3),origin)
    working=s.noise(23.5,4,.629,uv,'Independent quarry sample')
    col=s.tone(s.tint,s.gain(s.island,0.,1.,.892,1.073),
                s.gain(crystal,.298,.681,.738,1.148),s.gain(rind,.317,.69,.762,1.167))
    # Broken arrises catch more daylight and expose a different matrix.
    col,n=substrate(s,col,'dirty_concrete',uv,1.849,(.257,.235,.196),.511,None,.00373,.743)
    if brick:
        baked=s.noise((6.71,6.71,134.),4,.64,label='Clay dragged in the mould')
        col=s.tone(col,s.gain(baked,.29,.69,.828,1.089))
        n=s.relief(baked,.379,.00241,n)
        col,n=substrate(s,col,'gravel_concrete_04',uv,.993,(.199,.167,.116),.311,n,.0041,.631)
        col=s.mix(s.mul(head,.51,s.gain(tracks,.374,.614,.16,1.)),col,s.tone(col,(.413,.416,.411)))
        # Repointing, pale joins of lime and weathered outer clay.
        if lime:
            col=s.tone(col,(1.348,1.397,1.453),s.gain(working,.39,.617,.801,1.558))
        else:
            buff=s.mask(s.add(s.mul(rind,.311),s.mul(working,.214),
                             s.mul(baked,.33),s.mul(crystal,.145)),.556,.658)
            col=s.mix(s.mul(buff,.264),col,'BC8E67','Fired face eroded in patches')
            n=s.relief(buff,.426,.00159,n)
    else:
        col,n=substrate(s,col,'rock_surface',uv,1.246,(.16,.12,.084),.762,n,.00362,.894)
        finely=s.noise((38.1,36.1,179.),3,.621,uv,'Worn chisel tracks')
        n=s.relief(finely,.329,.00186,n)
        # Soot is darkest on the vertical lip beneath the sloping top.
        lip=s.gain(vertical,.083,.826,1.,.186)
        crust=s.mask(s.add(s.mul(rind,.443),s.mul(bank,.247),s.mul(drip,.076),
                           s.mul(crystal,.114),s.mul(pores,.12)),.411 if cap else .49,.597)
        col=s.mix(s.mul(crust,lip,.913 if cap else .723),col,s.tone(col,(.197,.204,.162)),
                  'Recesses holding coal and green growth')
        col=s.mix(s.mul(s.mask(tracks,.502,.592),lip,.469),col,s.tone(col,(.32,.311,.287)))
    col=s.tone(col,s.gain(water,0.,1.,1.,.611),s.gain(toe,0,1,1.,.311))
    if not tread:
        # Washout starts below the bedding and continues across the
        # bricks. Local salts also bleach the pointing and cap arris.
        def on(name):return s.node('Attribute',name,attribute_name='Coping / '+name).outputs['Fac']
        phase,span,rate=on('joint'),on('width'),on('flow')
        delta=s.mul(s.add(s.math('FRACT',s.add(phase,.5)),-.5),span)
        distance=s.math('ABSOLUTE',s.add(delta,s.mul(drip,.022),s.mul(crystal,.009),-.0155,
                             s.mul(s.add(running,-.5),s.gain(down,.0,.33,.038,.137))))
        radius=s.add(.006,s.mul(rate,.027),s.mul(bank,.031),s.mul(rind,-.014))
        strip=s.gain(s.math('DIVIDE',distance,radius),.29,1.739,1.,0.)
        fading=s.gain(s.add(down,s.mul(drip,.061),s.mul(bank,.139),s.mul(rate,-.263)),
                      -.084,.196,1.,0.)
        flow=s.mul(strip,fading,s.gain(down,-.159,-.073,.0,1.),s.mask(rate,.077,.823))
        stain=s.mul(flow,s.gain(tracks,.352,.62,.864,.39))
        col=s.mix(stain,col,s.tone(col,(.347,.381,.319)),'Damp below a damaged joint')
        lime=s.mask(s.add(tracks,s.mul(pores,.188),s.mul(flow,.142)),.616,.747)
        salt=s.mul(lime,s.gain(crystal,.28,.693,.022,.366),flow,
                   s.gain(bank,.371,.573,.196,1.))
        sheen=s.mask(s.add(s.mul(running,.154),s.mul(drip,.277),s.mul(crystal,.379),s.mul(bank,.19)),
                     .622,.689)
        limewater=s.math('MAXIMUM',salt,s.mul(sheen,.043 if brick else .131))
        col=s.mix(limewater,col,'C7BDAA','Lime carried down onto the face')
        n=s.relief(limewater,.451,.00167,n)
        if scanned('concrete_moss'):
            green=s.mul(toe,s.mask(rind,.476,.599),.784)
            col=s.mix(green,col,s.tone(s.image('concrete_moss','diff',uv,1.226,.726),(.688,.697,.587)))
    else:
        wear=s.mul(s.gain(vertical,.154,.629,0,1),s.gain(vertical,.778,.996,1,0))
        polish=s.gain(s.add(s.mul(working,.419),s.mul(bank,.323),s.mul(pores,.258)),.313,.68,.017,.209)
        col=s.mix(s.mul(wear,polish),col,'A69D8E','Tread nosing')
        col=s.tone(col,s.gain(up,0,1,.741,1.018))
    # Accumulated dirt on the sheltered step returns and along the
    # bedding. Sample a short physical distance, broken up by the grain.
    if not brick:
        tight=s.shadow(.047 if tread else .031,.018)
        corners=s.mul(s.gain(tight,.24,.963,1.,0.),s.gain(rind,.288,.633,.283,1.))
        col=s.mix(corners,col,s.tone(col,(.189,.162,.097)),'Dirt in protected corners')
    void=s.mul(s.gain(crystal,.218,.34,1,0),s.mask(bank,.39,.585))
    col=s.tone(col,s.gain(void,0,1,1.,.187),s.gain(pores,.239,.72,.703,1.183),
               s.gain(working,.268,.737,.814,1.151))
    n=s.relief(s.add(s.mul(crystal,.436),s.mul(pores,.451),s.mul(void,-.61)),.581,.0039,n)
    rough=s.gain(water,0.,1.,.789,.47 if tread else .614)
    s.base(col,rough,ior=1.503,normal=n)
    s.set('Specular IOR Level',.317)
    s.coat(s.mul(water,.241 if tread else .119),.329,normal=n)


def forge(s):
    # Paint over a rough iron section, with limited oxide blooming at
    # sockets and along the shoulders of bars, and differential sheen.
    age=s.noise((4.669,4.669,1.427),4,.629,label='Oxide runs')
    pits=s.noise(61,5,.698,label='Flaking black enamel')
    grain=s.noise(281,3,.637,label='Cast scale')
    crease=s.shadow(.063,.117)
    score=s.add(s.mul(age,.379),s.mul(pits,.372),s.mul(grain,.194),
                s.mul(s.island,.059),s.mul(crease,-.069))
    rust=s.mask(score,.572,.62,'Brown iron exposed')
    chip=s.mask(score,.613,.67)
    coat=s.tone(s.tint,s.gain(age,.321,.694,.596,1.281),s.gain(pits,.32,.704,.733,1.248),
                s.gain(s.island,.08,.95,.751,1.072))
    col=s.mix(rust,coat,s.tone('6B3C23',s.gain(grain,.28,.69,.319,1.387)))
    col=s.mix(chip,col,'865032','Loose oxide')
    n=s.relief(s.add(s.mul(grain,.413),s.mul(pits,.434),s.mul(rust,.217)),.344,.00153)
    polish=s.gain(s.add(s.mul(age,.461),s.mul(pits,.541)),.363,.638,.19,.512)
    s.base(s.tone(col,s.gain(crease,.098,.941,.374,1.)),s.mix(rust,polish,.658),
           metal=s.gain(rust,0.,1.,.273,.459),normal=n)
    s.coat(s.gain(rust,0.,1.,.389,.0),s.mul(polish,.667),ior=1.491,normal=n)
