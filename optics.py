"""Scene-linear camera response for stills and the linked survey camera.

No photographic plates. A shared profile applies a single shutter correction,
residual lens falloff, local luminance contrast and low-level acquisition
noise. No warps/crops, so survey pixels and horizon stay in register.
"""
from shaders import _set

def develop(nt,light, *, shading=.217, sensitivity=.0102, detail=.235,
            stop=0., grey=.116, coupling=.388, ceiling=1.42, edge=.047, print_response=False):
    def add(kind,label,loc,*inputs,**kw):
        n=nt.nodes.new(kind)
        n.location=loc;n.width=204;n.label=label;n.select=False
        for k,v in kw.items():setattr(n,k,v)
        for i,x in enumerate(inputs):
            if x is not None:_set(n,i,x)
        return n
    def op(name,label,xy,*args):
        return add('ShaderNodeMath',label,xy,*args,operation=name).outputs[0]
    def mix(name,label,xy,A,B):
        return add('ShaderNodeMix',label,xy,1.,None,None,None,None,None,A,B,
                   data_type='RGBA',blend_type=name,clamp_result=False).outputs[2]
    def y(src,label,xy):
        return add('CompositorNodeRGBToBW',label,xy,src).outputs[0]
    frame=add('CompositorNodeImageCoordinates','Film gate • current dimensions',(461,-745),light)
    # Image Coordinates uses normalized [0,1] coordinates per dimension. Drop
    # the unused z channel to put the centre exactly on the optical axis.
    offset=add('ShaderNodeVectorMath','Principal point',(721,-816),
               frame.outputs['Normalized'],(.5,.5,0.),operation='SUBTRACT').outputs[0]
    # A weak approx. 0.2 stop lens shading after in-camera compensation.
    radius=add('ShaderNodeVectorMath','Radius squared',(972,-897),offset,offset,operation='DOT_PRODUCT').outputs[1]
    fall=op('MULTIPLY','Lens residual • EV',(1224,-832),radius,-shading*2.)
    # A single, globally metered exposure. Clamp extreme luminance before
    # log averaging, so a bit of bright sky through the bridge stays bright.
    luma=y(light,'Linear Y',(470,591))
    low=op('MAXIMUM','Toe of meter',(738,542),luma,.0048)
    high=op('MINIMUM','Highlight limit',(986,562),low,.923)
    stops=op('LOGARITHM','Log luminance',(1227,526),high,2.)
    mean=add('CompositorNodeLevels','Frame average',(1472,553),stops).outputs['Mean']
    from math import log2
    delta=op('SUBTRACT','Meter target',(1715,548),log2(grey),mean)
    rate=op('MULTIPLY','Meter response',(1957,537),delta,coupling)
    ev=add('ShaderNodeClamp','Maximum correction',(2208,510),rate,-.47,ceiling).outputs[0]
    exposure=op('ADD','Shutter trim',(2466,484),ev,stop)
    gain=op('ADD','Exposure in stops',(2716,347),exposure,fall)
    im=add('CompositorNodeExposure','Integrate over the shutter',(2966,280),light,gain).outputs[0]
    # Enhance texture on a small scale in log luminance, without throwing
    # a bright edge into the sky or a black fringe on a roofline.
    lum=y(im,'Metered luminance',(3253,51))
    base=add('CompositorNodeBlur','Local luminance',(3502,-147),lum,(4.21,4.21)).outputs[0]
    centre=op('SUBTRACT','Band pass',(3758,141),lum,base)
    soft=op('ADD','Noise floor',(3755,-208),base,.0242)
    ratio=op('DIVIDE','Relative contrast',(4007,-37),centre,soft)
    cap=add('ShaderNodeClamp','Suppress halos',(4260,-28),ratio,-.41,.48).outputs[0]
    highpass=op('MULTIPLY_ADD','Fine detail',(4537,14),cap,detail,1.)
    developed=mix('MULTIPLY','Microcontrast',(4793,259),im,highpass)
    sharp=add('CompositorNodeFilter','Optical low pass compensation',(5058,230),developed,edge,'Diamond Sharpen').outputs[0]
    # Fixed read pattern for navigation; do not scintillate at each frame.
    # Two independent uniforms give a centred triangular approximation to
    # sqrt(signal)-scaled shot noise. Add a very small read floor in shade.
    pixels=frame.outputs['Pixel']
    def sample(a,h):
        return add('ShaderNodeTexWhiteNoise','Charge sample',(3388,h),
                   pixels,a,noise_dimensions='4D').outputs[0]
    rand=op('SUBTRACT','Zero mean • triangular',(3731,-992),sample(1.75,-822),sample(11.92,-1215))
    plus=op('ADD','Read floor',(3790,-502),lum,.0029)
    std=op('SQRT','Poisson deviation',(4032,-513),plus)
    mu=op('MULTIPLY','Sensor gain',(4290,-698),std,sensitivity*2.44949)
    df=op('MULTIPLY','Shot and read noise',(4563,-716),mu,rand)
    out=mix('ADD','Capture',(5340,213),sharp,df)
    if print_response:
        # Luminance-only tone scale, with a gentle toe and a smooth shoulder
        # above middle grey. Operates before the Standard sRGB transform.
        signal=y(out,'Response • light',(5592,72))
        l=op('MAXIMUM','Non-negative',(5844,74),signal,.00001)
        toe=op('DIVIDE','Toe',(6375,83),l,op('ADD','Shadow shape',(6119,-122),l,.059))
        slope=op('MULTIPLY_ADD','Shadow density',(6631,94),toe,.827,.368)
        hi=op('MULTIPLY','Above linear',(6890,70),slope,l)
        over=op('MAXIMUM','Soft shoulder',(7416,19),op('SUBTRACT','Shoulder start',(7151,47),hi,.472),0.)
        a=op('DIVIDE','Highlight rolloff',(7931,-15),over,op('ADD','Distance to white',(7672,-186),over,.322))
        b=op('MULTIPLY','Roll off excess',(8191,-26),over,a)
        g=op('SUBTRACT','Scale • achromatic',(8717,23),slope,op('DIVIDE','Attenuation',(8478,-72),b,l))
        out=mix('MULTIPLY','Shoulder and toe',(8990,213),out,g)
    return out
def install(sc,**options):
    nt=next(e.node_group for e in sc.compositor_effects if e.name.startswith('Bristol • Silver air'))
    out=next(n for n in nt.nodes if n.type=='GROUP_OUTPUT')
    img=out.inputs[0].links[0].from_socket
    out.location=(9300 if options.get('print_response') else 5665,209)
    _set(out,0,develop(nt,img,**options))
