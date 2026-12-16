"""The relatively clean cream dressings and yellow-brown facing brick on
University Walk. Cavity edges, ledges and the foot of the masonry accept
retained moisture. The middle of a field stays quiet even in a close view.
"""
def wall(s,k):
    brick=k in ('brick.walk','brick.tank','brick.ada')
    college=k in ('brick.tank','brick.ada','stone.tank')
    oxblood=k=='brick.ada'
    p=s.warp(s.p,7.44,.0031)
    grain=s.noise(213.,3,.61,p,'Fine calcareous grains')
    shell=s.noise((84.6,76.2,138.),3,.63,p,'Lamination and fired clay')
    flank=s.noise((1.6,1.2,2.86),5,.61,p,'Sheltered areas')
    tide=s.noise(8.47,4,.684,p,'Surface pits')
    rain=s.noise((22.,22.,2.91),4,.629,p,'Misting from below ledges')
    Z=s.call(s.node('SeparateXYZ','Local height',True),p,out=2)
    h=s.add(Z,-71.762 if college else -70.036)
    wear=s.gain(s.add(h,s.mul(tide,.276),s.mul(flank,.294)),.309,.743,1.,.0)
    filth=s.gain(s.add(s.mul(flank,.32),s.mul(rain,.51),s.mul(shell,.17)),.524,.747,.008,1.)
    damp=s.mul(wear,s.gain(tide,.316,.672,.185,.973))
    if college:
        basal=s.gain(s.add(h,s.mul(tide,.346),s.mul(flank,.156)),-.282,.32,.0,1.)
        damp=s.mul(damp,basal)
        # Warm damp halo under caps and irregular tide mark on the lower
        # court. The deep walls are dry between the two distinct ground lines.
        low=s.gain(s.add(Z,s.mul(tide,.481),s.mul(flank,.253)),68.665,69.091,1.,.0)
        damp=s.add(damp,s.mul(low,s.gain(rain,.294,.744,.151,.827)))
    marks=s.mul(s.gain(s.shadow(.152,.062),.311,1.,.94,0.),s.gain(rain,.272,.657,.191,1.))
    base=s.tone(s.tint,s.gain(flank,.238,.733,.913,1.036),s.gain(tide,.238,.733,.916,1.061),
                s.gain(grain,.248,.732,.769,1.174),s.gain(shell,.249,.782,.899,1.087))
    n=None
    if brick:
        block,bond=s.block(s.project(s.warp(s.p,12.93,.0029)),.219 if oxblood else .225,.0749 if college else .0752,.0041 if college else .0048,
            (.53,.48,.427) if college else (.742,.689,.659),(1.251,1.201,1.139) if college else (1.21,1.167,1.124),.978 if college else .976,'Metric running bond')
        base=s.mix(bond,s.tone(base,block),s.tone('927C6F' if oxblood else 'A08C73',s.gain(grain,.234,.768,.667,1.161),s.gain(flank,.346,.711,.797,.989)))
        n=s.relief(s.mul(bond,-1),.683,.0069,label='Weather-struck joints')
        ancient=s.noise(46.,4,.664,p,'Burrs along the mortar')
        soot=s.gain(s.add(s.mul(ancient,.362),s.mul(flank,.417),s.mul(rain,.221)),.384,.639,1.,.0)
        base=s.mix(s.mul(soot,.319),base,s.tone(base,(.386,.394,.426)))
        n=s.relief(shell,.351,.0037,n)
        n=s.relief(ancient,.384,.0051,n)
        base=s.mix(s.mul(s.mask(rain,.607,.724),.197),base,'754933')
    else:
        silt=s.noise((14.,14.,123.),3,.63,p,'Shell beds')
        base=s.tone(base,s.gain(silt,.213,.763,.955,1.044),s.gain(s.island,.01,.99,.983,1.017))
        pits=s.mul(s.gain(shell,.658,.774,0.,.717),s.gain(flank,.371,.648,.03,1.))
        base=s.mix(pits,base,'907757')
        n=s.relief(s.add(s.mul(pits,-1.),s.mul(silt,.261)),.176,.0046)
    if college:
        head=81.16 if oxblood else 92.55
        flow=s.gain(s.add(s.mul(rain,.638),s.mul(tide,.263),s.mul(flank,.347)),.575,.853,.007,1.)
        strip=s.gain(s.add(Z,s.mul(flank,1.031)),head-.624,head+.167,.0,.93)
        base=s.mix(s.mul(flow,strip),base,s.tone(base,(.29,.481,.251)))
        salt=s.mul(s.mask(shell,.407,.748),s.mask(rain,.486,.826))
        base=s.mix(s.mul(salt,.216 if brick else .113),base,'B6AA97')
    base=s.mix(s.mul(filth,.341 if brick else .299),base,s.tone(base,(.53,.49,.41)))
    base=s.mix(s.mul(marks,.741),base,s.tone(base,(.336,.301,.246)))
    base=s.mix(s.mul(damp,.611),base,s.tone(base,(.326,.391,.287)))
    n=s.relief(grain,.387,.0028,n)
    n=s.relief(tide,.213,.0039,n)
    s.base(base,s.gain(s.add(s.mul(damp,.518),s.mul(flank,.559)),.32,.89,.793,.472),normal=n)


def grit(s,k):
    """Continuous pedestrian binding with exposed chippings. The ground
    never inherits the 600 mm diagonal joints from the general flags."""
    p=s.warp(s.p,9.21,.0017)
    chip=s.noise(94.,2,.608,p,'Pale limestone chippings')
    dust=s.noise(264.,2,.693,p,'Quartz grains')
    roll=s.noise((1.85,.843,1.78),4,.712,p,'Patches of exposed binder')
    silt=s.noise(14.14,4,.644,p,'Sand and washed fines')
    aged=s.gain(s.add(s.mul(silt,.581),s.mul(roll,.524)),.393,.786,.078,.941)
    recess=s.gain(s.shadow(.182,.077),.446,1.,.94,0.)
    wet=s.gain(s.add(s.mul(roll,.697),s.mul(silt,.421),s.mul(recess,.529)),.449,.851,.044,.926)
    chalk=s.gain(s.add(chip,s.mul(dust,.231)),.718,.776,0.,1.)
    low=s.gain(s.add(chip,s.mul(dust,.161)),.349,.472,1.,0.)
    colour=s.tone(s.tint,s.gain(aged,0,1,1.132,.769),s.gain(silt,.233,.683,.813,1.139),
                  s.gain(dust,.139,.793,.421,1.466))
    colour=s.mix(chalk,colour,s.tone('B4ACA1',s.gain(dust,.17,.738,.483,1.144)))
    colour=s.mix(low,colour,s.tone('464542',s.gain(dust,.318,.762,.78,1.27)))
    colour=s.mix(s.mul(wet,.713),colour,s.tone(colour,(.46,.439,.417)))
    colour=s.mix(s.mul(recess,.548),colour,s.tone(colour,(.39,.442,.341)))
    bump=s.relief(s.add(chalk,s.mul(low,-1.)),.367,.0018,label='Shallow spalls')
    bump=s.relief(dust,.489,.0019,bump)
    bump=s.relief(silt,.242,.0028,bump)
    s.base(colour,s.gain(wet,.079,.918,.83,.487),normal=bump)
    s.coat(s.mul(wet,.086),.34,normal=bump)
