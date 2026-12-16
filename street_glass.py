"""Outer glazing seen in daylight. Geometry supplies the reflected world."""
def reflectance(s,n,ior,interfaces):
    # Either side of a thin parallel sheet is seen from air. Using the
    # back face of a single Fresnel node here can give total reflection.
    c=s.math('ABSOLUTE',s.vec('DOT_PRODUCT',s.geo['Incoming'],n))
    d=s.add(1.,s.mul(c,c,-1))
    t=s.math('SQRT',s.add(1.,s.math('DIVIDE',d,s.mul(-1.,ior,ior))))
    def pair(a,b):
        v=s.math('DIVIDE',s.math('SUBTRACT',a,b),s.add(a,b))
        return s.mul(v,v)
    rs=pair(c,s.mul(ior,t))
    rp=pair(s.mul(ior,c),t)
    r=s.mul(s.add(rs,rp),.5)
    return s.math('DIVIDE',s.mul(interfaces,r),s.add(1.,s.mul(s.add(interfaces,-1),r)),label='Parallel glazing / unpolarised')

def sheet(s,trails,shop):
    glass=s.gain(s.island,0.,1.,1.52,1.589 if shop else 1.542)
    dust=s.noise((31.,30.,13.),4,.681,label='Dry residue after rain')
    bow=s.noise((.716,.715,1.087) if shop else (1.68,1.69,1.395),2,.547,
                label='Bow of the glass')
    roll=s.noise((5.9,5.9,1.2),2,.553,label='Roller wave')
    warp=s.gain(s.island,.097,.956,.183 if shop else .401,.763 if shop else 1.)
    n=s.relief(bow,warp,.00276 if shop else .00695,label='Shallow warp')
    n=s.relief(roll,warp,.00039 if shop else .00083,n,'Draw lines')
    mark=s.mask(s.add(s.mul(trails,.47),s.mul(dust,.53)),.587,.669,'Old rain residue')
    n=s.relief(mark,.197,.000084,n,'Drop edges')
    rough=s.add(s.gain(dust,.34,.679,.009,.021),s.mul(mark,.147),
                s.gain(s.island,.21,.78,.002,.013 if shop else .037))
    if shop:count=4.
    else:count=s.gain(s.island,.381,.753,2.,3.664)
    return n,rough,reflectance(s,n,glass,count),mark

def storefront(s,trails):
    n,rough,r,mark=sheet(s,trails,True)
    # Reflected and transmitted rays both retain their actual street direction.
    s.base((.988,.996,1.),rough,1.,1.526,n)
    tint=s.mix(s.gain(s.island,.036,.953,.071,.194),(.912,.937,.953),s.tint)
    through=s.tone(tint,s.gain(mark,0,1,1.,.853))
    pass_glass=s.call(s.node('BsdfTransparent','Two panes and air gap'),through)
    s.final=s.call(s.node('MixShader','Transparent shop window'),r,pass_glass,s.final)

def sash(s,trails,back):
    n,rough,r,mark=sheet(s,trails,False)
    # Diffuse light from the blind behind the window, plus a distinct
    # reflected ray. Preserve variations in the original sash lay-out.
    back=s.tone(back,s.gain(s.island,.163,.856,.438,.973))
    back=s.mix(s.mul(mark,.069),back,'868580')
    lining=s.call(s.node('BsdfDiffuse','Behind the outer leaf'),back,.32)
    s.base((.95,.978,.998),rough,1.,1.521,n)
    s.final=s.call(s.node('MixShader','Glass over sash'),r,lining,s.final)
