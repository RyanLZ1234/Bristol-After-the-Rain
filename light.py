"""Direct the opening in the cloud and keep it in the same place in every reflection."""
from math import radians,sin,cos
import bpy
from mathutils import Vector
from shaders import _colour,_set,_place,atmosphere

# rotation, gamma, skylight energy, cool lift, cloud modulation, sunlight,
# solar radius x 2, exposure, extinction, depth, air colour, lamp bloom
STUDIES={
 'A':(2.66,1.31,.78,(.88,.96,1.066),.53,.67,25,.22,.203,1340,'B7CCD9',.052),
 'B':(4.24,1.54,.685,(.86,.94,1.11),.86,1.04,18,.31,.196,1220,'BAD0EA',.061),
 'C':(.17,1.21,.825,(.932,.974,1.065),.57,.765,23,.24,.158,1420,'B8CEE2',.045),
 'D':(1.237,1.429,.754,(.88,.946,1.083),.89,.691,25,.329,.213,1380,'ADBED1',.068),
 'E':(.535,1.369,.721,(.888,.958,1.102),1.014,.539,28,.34,.241,1450,'B6C8DE',.056),
 'F':(5.452,1.47,.728,(.912,.963,1.041),.887,.403,30,.315,.192,1510,'B1CCE0',.063),
 'V':(3.637,1.152,.864,(.958,.984,1.022),.294,.316,48,.356,.158,1180,'AEC1DA',.029),
 'W':(3.248,1.327,.894,(.951,.987,1.023),.436,.243,57,.349,.163,1190,'B1C4D9',.027),
 'T40':(4.62,1.324,.888,(.968,.995,1.013),.431,.61,38,.504,.181,1170,'BECFDC',.032),
}
def relight(sc,version='B'):
    rot,gm,pwr,cool,k,sunpow,ang,exp,haze,depth,col,glow=STUDIES[version]
    sc.view_settings.exposure=exp
    nt=sc.world.node_tree
    img=next(n.image for n in nt.nodes if n.type=='TEX_ENVIRONMENT')
    nt.nodes.clear()
    def node(kind,title,**kw):
        n=nt.nodes.new('ShaderNode'+kind)
        n.label=title
        for name,v in kw.items():setattr(n,name,v)
        return n
    out=node('OutputWorld','Overcast / '+version)
    tc=node('TexCoord','Sky direction')
    mp=node('Mapping','Bearing of opening')
    _set(mp,0,tc.outputs['Generated'])
    mp.inputs['Rotation'].default_value[2]=rot
    tex=node('TexEnvironment','CC0 • Kloofendal',image=img)
    _set(tex,0,mp.outputs[0])
    grade=node('Gamma','Diffuse contrast')
    _set(grade,0,tex.outputs[0]);_set(grade,1,gm)
    # Low scud, projected in cloud space. Its variation is part of both
    # the diffuse lighting integral and specular / transmission paths.
    p=node('VectorMath','Stretched westerlies',operation='MULTIPLY')
    _set(p,0,mp.outputs[0]);_set(p,1,(.9,1.15,2.85))
    n=node('TexNoise','Scud moving below the high cloud')
    for a,b in [('Vector',p.outputs[0]),('Scale',3.24),('Detail',5.),('Roughness',.569),('Distortion',.23)]:_set(n,a,b)
    density=node('MapRange','Density of cloud')
    for i,x in enumerate([n.outputs[0],.254,.732,1-k*.5,1+k*.5]):_set(density,i,x)
    tint=node('VectorMath','Light of the northern sky',operation='MULTIPLY')
    _set(tint,0,grade.outputs[0]);_set(tint,1,cool)
    mult=node('VectorMath','Transmission',operation='SCALE')
    _set(mult,0,tint.outputs[0]);_set(mult,'Scale',density.outputs[0])
    bg=node('Background','Diffuse sky')
    _set(bg,0,mult.outputs[0]);_set(bg,1,pwr)
    _set(out,0,bg.outputs[0])
    _place(nt,out)
    src=next(o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN')
    az=radians(-29.4)-rot  # azimuth of the brightest measured HDR pixel
    el=radians(23.)
    src.rotation_euler=Vector((cos(az)*cos(el),sin(az)*cos(el),sin(el))).to_track_quat('Z','Y').to_euler()
    src.name='Veiled sun / aligned with overcast'
    src.data.energy=sunpow;src.data.angle=radians(ang);src.data.color=(1,.895,.781)
    atmosphere(sc,intensity=haze,scale=depth,colour=col,bloom=glow)
    if version in ('V','W','T40'):
        import optics
        sc.view_settings.view_transform='Standard'
        sc.view_settings.look='None'
        if version=='T40':
            optics.install(sc,sensitivity=.014/2.44949,detail=.128,edge=.024,coupling=.51,
                           ceiling=2.36,print_response=True)
        else:
            optics.install(sc,sensitivity=.0084,detail=.211,edge=.046,coupling=.423,
                           ceiling=2.36,print_response=True)
    else:
        sc.view_settings.view_transform='AgX'
        sc.view_settings.look='AgX - Medium High Contrast'
    sc['Light study']=version


def portrait_light(main,portrait,heading=181.,altitude=43.,disk=1.298,
                   energy=6.93,ev=.166,sky=.74,gm=.973):
    """Two lighting observations, one linked street. Only the world,
    direct light and drying of the road differ for the photo survey."""
    key=next(o for o in main.collection.objects if o.type=='LIGHT' and o.data.type=='SUN')
    portrait.collection.objects.unlink(key)
    sun=key.copy()
    sun.data=key.data.copy()
    sun.name='Opening in the cloud  /  photograph'
    sun.data.name='Direct sun  /  photograph'
    portrait.collection.objects.link(sun)
    a=radians(heading);b=radians(altitude)
    sun.rotation_euler=Vector((sin(a)*cos(b),cos(a)*cos(b),sin(b))).to_track_quat('Z','Y').to_euler()
    sun.data.energy=energy
    sun.data.angle=radians(disk)
    sun.data.color=(1.,.927,.806)
    portrait.view_settings.exposure=ev
    portrait.world=main.world.copy()
    portrait.world.name='College Green  /  dry interval'
    for n in portrait.world.node_tree.nodes:
        if n.type=='MAPPING':n.inputs['Rotation'].default_value[2]=a-radians(119.4)
        if n.type=='BACKGROUND':n.inputs['Strength'].default_value=sky
        if n.type=='GAMMA':n.inputs[1].default_value=gm
    portrait['Bristol drying']=1.
    portrait['Light study']='Portrait  /  late sun'
    for sc in (main,portrait):
        sc.id_properties_ui('Bristol drying').update(min=0.,max=1.,description='0 rain. 1 dry tarmac.')
        assert len([o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN'])==1
