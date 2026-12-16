"""Great George Street: tight-jointed ashlar and pecked plinth blocks.
The palette is quieter away from the cornice. Dark water jets use the actual
window-sill and roof positions, not a uniform vertex dirt gradient.
"""
def stone(s,k):
    p=s.warp(s.p,8.92,.004)
    grain=s.noise(132,3,.538,p,'Fossils and grains')
    eddy=s.noise((3.117,3.238,5.118),4,.572,p)
    broad=s.noise((.691,.678,.328),5,.617,p)
    streak=s.noise((13.,13.,.994),4,.647,p,'Water drag')
    col=s.tone(s.tint,s.gain(broad,.219,.768,.804,1.094),s.gain(grain,.241,.726,.729,1.235),
               s.gain(eddy,.243,.762,.862,1.153))
    N=None
    if k=='stone.paty':
        block,bond=s.block(s.project(p),.731,.349,.00261,(.966,.962,.954),(1.046,1.042,1.040),.754,'Honed Bath limestone')
        col=s.tone(col,block)
        N=s.relief(s.mul(bond,-1),.431,.0043,label='Fine worn beds')
    else:
        spalls=s.mask(s.noise(41.,2,.578,p),.649,.781)
        col=s.mix(s.mul(spalls,.318),col,'635441')
        N=s.relief(s.mul(spalls,-1),.477,.009,label='Drag and dressing')
    wash=s.gain(s.add(s.mul(streak,.417),s.mul(eddy,.254),s.mul(.418,broad)),.503,.758,0,.461)
    col=s.mix(wash,col,s.tone(col,(.471,.435,.386)))
    N=s.relief(eddy,.28,.009,N)
    N=s.relief(grain,.45,.0038,N,'Pored face')
    s.base(col,s.gain(broad,.28,.74,.613,.842),normal=N)
