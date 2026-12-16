"""Dressed freestone and overpainted commercial frontages, Park Street.
Registered on wall panels only. All coordinates and offsets are metres.
The cornice attribute is the whole building's head, never the upper edge
of an individual window infill panel.
"""
def wall(s,k):
    from shaders import scanned
    plaster=k=='render.park'
    renewed=k=='stone.renewal'
    # Vary course lengths by row. Long narrow replacement stones are
    # common on 63. Continuous pale joints in paint are much less obvious.
    coord=s.project(s.warp(s.p,13,.0043))
    sep=s.node('SeparateXYZ','Facade axes',True)
    s.call(sep,coord)
    u,v=sep.outputs[:2]
    a=.312 if not renewed else .286
    row=s.math('FLOOR',s.mul(v,1/a))
    dye=s.node('TexWhiteNoise','Lengths in this course',True)
    unit=s.call(dye,s.call(s.node('CombineXYZ','Row key',True),row,0,0))
    length=s.gain(unit,.08,.96,1/1.161,1/.562)
    X=s.add(s.mul(u,length),s.mul(row,.381966))
    Y=s.mul(v,1/a)
    cells=s.call(s.node('CombineXYZ','Stone map',True),X,Y,0.)
    stone=s.call(s.node('TexWhiteNoise','Local replacement stones',True),s.vec('FLOOR',cells))
    across=s.math('ABSOLUTE',s.add(s.math('FRACT',X),-.5))
    along=s.math('ABSOLUTE',s.add(s.math('FRACT',Y),-.5))
    perps=s.mask(across,.496,.499,'Fine perpendicular joints')
    beds=s.mask(along,.487,.498,'Bed joints')
    lime=s.math('MAXIMUM',beds,perps)
    sand=s.noise(112,3,.571,label='Open pores')
    age=s.noise((.47,.47,.812),5,.56,label='Cleaning and re-weathering')
    scabs=s.noise(5.882,4,.65,label='Lime scabs')
    stem=s.noise((7.25,7.25,.46),5,.647,label='Wash paths')
    fingers=s.noise((39,39,3.61),4,.576,label='Narrow rain traces')
    pigment=s.gain(stone,.07,.94,.983 if plaster else .914 if renewed else .904,
                    1.004 if plaster else 1.125 if renewed else 1.094)
    # Retain colour separation between the sheltered block and its
    # fresh repair. Don't continue vertical marks across the whole face.
    col=s.tone(s.tint,pigment,s.gain(age,.338,.626,.891,1.064),
               s.gain(scabs,.28,.685,.879,1.086),s.gain(sand,.29,.73,.833,1.097))
    rep=s.mask(stone,.87,.954)
    if not plaster:
        col=s.mix(s.mul(rep,.25 if renewed else .203),col,s.tone(col,(1.019,1.129,1.29)),'Cool lime repairs')
    pressure=s.gain(scabs,.37,.681,.16,.89)
    col=s.mix(s.mul(lime,pressure,.213 if plaster else .43),col,s.tone(col,(.486,.448,.403)),'Recessed lines')
    n=s.relief(s.add(s.mul(lime,-.77),s.mul(stone,.135)),.218 if plaster else .504,.0021 if plaster else .0071,label='Ashlar beds')
    n=s.relief(sand,.329,.00184,n)
    st=s.project(s.warp(s.p,.87,.154,5))
    stemname='grey_plaster_03' if plaster else 'dirty_concrete'
    if scanned(stemname):
        im=s.image(stemname,'diff',st,3.14)
        col=s.wash(col,im,.276 if plaster else .239,.173 if plaster else .218)
        n=s.relief(s.image(stemname,'disp',st,3.14),.199,.0035,n,'Grain of the exposed surface')
    cornice=s.node('Attribute','Parapet AOD',attribute_name='Bristol cornice').outputs['Fac']
    street=s.node('Attribute','Footway AOD',attribute_name='Bristol street level').outputs['Fac']
    Z=s.call(s.node('SeparateXYZ','Height',True),s.p,out=2)
    fall=s.math('SUBTRACT',cornice,Z)
    height=s.math('SUBTRACT',Z,street)
    if renewed:
        # Repairs follow two stretches of bed, then step at a perp joint.
        # A mask constant across a block cannot stop halfway through it.
        # The joiner's landing at 63 lies just below datum 41.5.
        centre=s.math('DIVIDE',s.add(s.math('FLOOR',X),.5,s.mul(row,-.381966)),length)
        elevation=s.mul(s.add(row,.5),a)
        course=s.add(elevation,s.mul(cornice,-1))
        bands=s.math('MAXIMUM',s.mask(s.math('ABSOLUTE',s.add(course,7.881)),.61,.552),
                     s.mask(s.math('ABSOLUTE',s.add(course,5.743)),.282,.13))
        patch=s.noise(1.0,2,.42,s.call(s.node('CombineXYZ','Repair runs',True),
                         s.mul(centre,.256),s.mul(row,.116),s.mul(cornice,.319)))
        blocks=s.mask(s.add(patch,s.mul(stone,.075),s.mul(bands,.273)),.657,.763)
        acc=s.mul(blocks,s.gain(sand,.247,.812,.42,.74))
        col=s.mix(acc,col,s.tone(col,(1.316,1.366,1.469)),'Salvaged blocks')
    # A dark wet strip traps soot; gravity carries a small part of it down.
    lead=s.add(s.mul(stem,.494),s.mul(age,.323),s.mul(fingers,.183))
    size=s.gain(lead,.417,.708,-.032,1.1)
    edge=s.gain(s.add(fall,s.mul(scabs,.288),s.mul(fingers,.246),s.mul(size,-1.37)),.93,1.96,1.,0.)
    coal=s.mul(edge,s.gain(lead,.33,.67,.028,.952),.738 if plaster else .97)
    col=s.mix(coal,col,s.tone(col,(.187,.17,.162)),'Soot beneath the cornice')
    flakes=s.mask(s.add(s.mul(scabs,.44),s.mul(age,.29),s.mul(sand,.27)),.608,.656,'Mismatched patches')
    col=s.mix(s.mul(flakes,.337 if plaster else .229),col,s.tone(col,(.617,.568,.461)))
    blast=s.gain(s.add(height,s.mul(age,.573),s.mul(scabs,.336)),.531,1.061,.912,0.)
    col=s.mix(blast,col,s.tone(col,(.36,.346,.32)),'Traffic splash')
    rough=s.gain(scabs,.234,.751,.667,.862)
    s.base(col,rough,normal=n)
    s.set('Specular IOR Level',.236)
