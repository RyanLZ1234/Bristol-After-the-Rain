"""Fired red brick with pale inclusions, sheltered soot at sill junctions,
and damp salts along the two independent paths at 43 Woodland Road.
Use the same weather field for actual broken stretchers and intact upper bond.
"""
def weather(s,k):
    mortar=k=='brick.oat.mortar'
    stone=k=='stone.oat'
    contact=s.node('Attribute','Paving or garden level',attribute_name='Bristol street level').outputs['Fac']
    p=s.warp(s.p,6.31,.00218,3)
    z=s.call(s.node('SeparateXYZ','Height AOD',True),p,out=2)
    height=s.math('SUBTRACT',z,contact)
    heat=s.noise((1.08,1.01,1.68),5,.655,p,'Variations in firing')
    dust=s.noise(74.,4,.631,p,'Porous body')
    inclusions=s.noise(245.,2,.568,p,'Lime nodules')
    tide=s.noise((4.63,4.91,6.714),5,.669,p,'Broken tide mark')
    rain=s.noise((16.5,17.9,1.82),4,.69,p,'Narrow runs down brickwork')
    under=s.gain(s.shadow(.20,.043),.344,.971,.921,.024)
    damp=s.gain(s.add(height,s.mul(tide,.393),s.mul(heat,.443)),.405,1.106,1.,0.)
    dry=s.mask(s.add(height,s.mul(tide,.52)),.417,.649)
    salt=s.mul(dry,s.mask(s.add(s.mul(rain,.29),s.mul(tide,.43),s.mul(heat,.39)),.588,.809))
    coarse=s.mask(s.add(s.mul(tide,.43),s.mul(heat,.45),s.mul(rain,.186)),.604,.754)
    C=s.tone(s.tint,s.gain(heat,.254,.725,.813,1.118),s.gain(tide,.237,.756,.798,1.144),
              s.gain(dust,.246,.737,.824,1.139),s.gain(inclusions,.226,.743,.692,1.207))
    N=None
    if k=='brick.oat':
        # Originally built in long imperial courses. The upper faces are
        # laid to the exposed bond measured beside the yard arch.
        uv=s.project(s.warp(s.p,10.71,.00213,4))
        fired,j=s.block(uv,.228,.076,.00465,(.574,.516,.511),(1.183,1.252,1.231),.97,'Two-course bond')
        C=s.mix(j,s.tone(C,fired),s.tone('9D8879',s.gain(dust,.266,.707,.663,1.146),
                s.gain(heat,.234,.758,.677,1.077)))
        N=s.relief(s.mul(j,-1.),.74,.0072,label='Struck beds')
    if stone:
        shell=s.noise((5.13,8.6,95.42),4,.662,p,'Open limestone beds')
        C=s.tone(C,s.gain(shell,.28,.711,.78,1.11))
        N=s.relief(shell,.268,.0041)
    if not stone and not mortar:
        iron=s.noise((.33,.36,.376),5,.662,p,'Mature brickwork')
        pale=s.gain(s.add(s.mul(iron,.67),s.mul(tide,.21),s.mul(rain,.43)),.52,.8,.009,.352)
        C=s.mix(pale,C,s.tone('827565',s.gain(dust,.184,.741,.674,1.264)))
    # Salt migrates furthest in the narrow zone immediately above splash.
    C=s.mix(s.mul(coarse,.405 if not stone else .286),C,s.tone(C,(.369,.357,.374)))
    C=s.mix(s.mul(salt,s.add(.201,s.mul(damp,.712))),C,'BFAF9D')
    wet=s.mul(damp,s.gain(tide,.281,.763,.168,.889))
    C=s.mix(s.mul(wet,.782),C,s.tone(C,(.269,.407,.216)))
    # These two fields are stored on masonry, never on Rain / glass.
    datum=s.node('Attribute','Under a coping or leaking pipe',attribute_name='Oatley water').outputs['Fac']
    lime=s.node('Attribute','Lime transported to outer edge',attribute_name='Oatley salt').outputs['Fac']
    run=s.mul(datum,s.gain(s.add(s.mul(rain,.63),s.mul(tide,.37)),.325,.671,.186,.869))
    stain=s.mul(lime,s.mask(s.add(s.mul(dust,.192),s.mul(heat,.182),s.mul(rain,.381),s.mul(tide,.395)),.439,.759))
    C=s.mix(run,C,s.tone(C,(.154,.263,.128)))
    C=s.mix(stain,C,s.tone('CCBDAD',s.gain(inclusions,.106,.884,.639,1.206)))
    wet=s.math('MAXIMUM',wet,run)
    smoked=s.mul(s.add(s.mul(rain,.532),s.mul(dust,.443)),under)
    C=s.mix(s.mul(smoked,1.373 if stone else 1.115),C,s.tone(C,(.166,.139,.126)))
    C=s.mix(s.mul(s.mask(inclusions,.739,.834),.411),C,'B6AB8E')
    N=s.relief(s.add(s.mul(tide,.36),s.mul(rain,.199)),.279,.0067,N)
    N=s.relief(dust,.287 if mortar else .395,.0049,N)
    N=s.relief(inclusions,.326,.0037,N)
    s.base(C,s.gain(s.add(s.mul(wet,.627),s.mul(dust,.446)),.116,.838,.829,.468),normal=N)


def paths(data,v,grade):
    """Carry small moisture paths across mortar joints. Scalar fields
    computed in the building frame avoid discontinuities between objects.
    """
    import numpy as np
    from oat_axis import local
    s,d=local(v[:,0],v[:,1])
    h=v[:,2]
    def near(x,r):return np.clip(1.-np.abs(x)/r,0,1)
    def zone(t,a,b,w):
        return np.minimum(np.clip(1.+(t-a)/w,0,1),np.clip(1.+(b-t)/w,0,1))
    height=h-grade
    low=zone(d,-4.53,-3.861,.22)
    bowl=zone(s,9.32,18.595,.23)
    arch=zone(s,29.432,38.707,.21)
    a=(s+.137*np.sin(s*1.46))/.948
    joints=near(a-np.floor(a+.5),.15)
    t=low*(bowl*near(h-73.342,.33+.757*joints)+arch*near(h-72.349,.344+.63*joints))
    water=t*(.509+.707*joints)
    chalk=t*.227
    def leak(x,r,z,Z):
        shift=s-x+.044*np.sin(.77*h)+.033*np.cos(2.911*h)
        band=low*zone(h,z,Z,.583)
        foot=near(height-.192,.567)
        return (band*near(shift,r*(1.+.568*foot)),
            band*(.93*near(abs(shift)-r*.97,r*.786)+.45*foot))
    for x,r,z,Z,a in [(23.425,.262,70.451,74.01,.953),(15.661,.119,70.32,73.31,.472),
        (33.738,.201,70.22,72.293,.389),(24.126,.163,70.371,72.676,.431),
        (44.117,.103,70.251,72.247,.411),(40.584,.171,70.152,72.306,.561)]:
        q,k=leak(x,r,z,Z)
        water=np.maximum(water,q*a)
        chalk=np.maximum(chalk,k*a)
    chalk+=low*near(s-23.78,1.235)*near(h-71.226,.814)*.519
    water+=.482*near(height-.08,.237)
    for key,values in [('Oatley water',water),('Oatley salt',chalk)]:
        attr=data.attributes.new(key,'FLOAT','POINT')
        attr.data.foreach_set('value',np.clip(values,0.,1.).astype('f'))
