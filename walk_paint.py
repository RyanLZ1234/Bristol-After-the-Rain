"""University Walk. Wear and patch edges are estimated, not a survey
of individual cracks. All paint remains clipped on the bitmac triangles.
"""
from math import ceil,sin,cos
from random import Random
import numpy as np
from kit import mat
from road_skin import COURSE,FILM
from park_repairs import zig
from walk_axis import WORKS,setback

def mend(p):
    r=Random(9755)
    wet=mat('Campus  /  wheel-track repairs','373841','asphalt.refill')
    pearl=mat('Campus  /  limestone chippings','524F4B','asphalt.refill')
    slate=mat('Campus  /  old patch','454343','asphalt.refill')
    fiss=mat('Campus  /  split macadam','2F2C2E','road.split')
    tar=mat('Campus  /  narrow binder','373233','road.seal')
    def repair(a,b,d,D,col,mask=0):
        n=max(5,ceil((b-a)/.39))
        left=[];right=[]
        # Saw-cut on one side, little islands of ravelling on the other.
        for i in range(n+1):
            s=a+(b-a)*i/n
            frac=i/n
            left.append((s,d+r.uniform(-.019,.019)+mask*frac))
            right.append((s,D+r.uniform(-.039,.021)+mask*frac))
            if i:
                p.mark.patch([left[i-1],right[i-1],right[i],left[i]],col,COURSE,p.map,[-1,1,1,-1])
        for path,w,m in ((left,.022,tar),(right,.013,fiss)):
            if r.random()>.176:p.draw(list(zig(path,r,.335,.097)),w,m)
        if r.random()<.584:p.draw(list(zig([left[-1],right[-1]],r,.513,.123)),.017,tar)
    for a,b,d,D,m,u in [
        (126.354,140.662,-1.551,-.932,slate,.182),
        (137.257,141.387,-.411,1.498,pearl,.184),
        (141.415,149.571,-1.852,-.14,wet,-.253),
        (143.472,157.681,.026,.84,slate,-.539),
        (151.31,165.297,-1.931,-1.456,slate,.052),
        (161.45,163.26,-1.154,.76,wet,.237),
        (176.289,179.071,.058,1.936,slate,-.269),
        (185.36,199.813,-.641,-.235,pearl,.292),
        (191.771,196.384,.039,2.133,slate,.151),
        (198.184,207.482,.391,1.838,wet,-.352),
        (201.548,205.441,-2.182,-.458,slate,.151),
        (208.311,209.026,-1.694,2.251,slate,.074),
        (209.33,214.893,-1.818,-1.073,pearl,.327),
        (216.418,224.531,.014,.349,wet,.349),
        (228.47,237.114,-1.682,-1.041,slate,-.247),
        (229.22,231.253,.414,1.818,wet,.037),
        (241.91,257.351,.952,1.234,pearl,-.253),
        (254.167,258.419,-1.204,.185,slate,-.08),
        (258.62,263.025,.448,1.138,pearl,.19),
        (264.05,286.41,-.569,.274,wet,.247),
        (268.63,273.419,.878,1.762,slate,.28),
        (270.476,283.119,1.89,2.367,pearl,.194),
        (284.26,288.873,-4.617,-1.439,slate,-.887),
        (284.317,292.544,-1.414,-.415,pearl,-.87),
        (289.811,306.919,1.788,2.434,slate,-.414),
        (293.461,300.929,-2.783,-.377,slate,.619),
        (300.92,315.61,-1.079,-.773,wet,-.328),
        (306.251,310.82,-4.162,-2.606,pearl,.638),
        (307.64,319.112,.807,1.909,wet,-.432),
        (319.109,327.282,.324,1.488,wet,.041),
        (319.139,321.418,-1.25,.061,slate,.155),
        (327.289,342.124,.368,1.53,wet,-.322),
        (343.911,346.93,-1.607,.613,pearl,.376),
        (347.829,360.27,-.723,-.217,slate,.483),
        (358.143,362.337,.019,.973,wet,.198),
        (361.19,370.43,-2.474,-1.094,pearl,.318),
        (365.73,366.822,-4.417,-2.189,pearl,-.039),
        (373.981,375.39,-1.683,1.42,slate,-.07),
        (375.381,386.14,.739,1.229,wet,-.107),
        (383.672,387.269,-1.767,-.459,slate,.923),
        (389.842,398.224,-.724,.458,pearl,-.661)]:
        repair(a,b,d,D,m,u)
    for line in (
        [(129.,-.53),(133.4,-.05),(137.38,-.34),(141.91,-.281)],
        [(141.381,-.347),(141.732,-.747),(141.44,-1.35),(143.126,-2.194)],
        [(145.48,1.749),(146.237,.938),(148.016,.797),(150.4,.747)],
        [(157.483,-.583),(160.293,-.79),(161.222,-1.55)],
        [(166.78,1.231),(167.23,.36),(166.89,-.19),(167.91,-1.82)],
        [(179.468,.773),(184.2,.618),(185.935,.46),(193.67,.795)],
        [(203.447,-.058),(205.38,.8),(207.518,.233),(207.936,-.571)],
        [(205.228,.834),(205.76,1.389),(204.14,2.125)],
        [(217.8,1.749),(218.041,.861),(218.294,-.15),(218.056,-1.873)],
        [(232.8,.016),(235.434,.287),(237.15,.21),(239.317,.618)],
        [(251.08,-1.801),(253.148,-1.083),(253.936,-.774),(254.8,.348)],
        [(265.461,1.364),(266.143,1.532),(268.761,1.599),(270.09,2.239)],
        [(274.616,1.124),(276.613,1.145),(277.729,.743),(279.838,.752)],
        [(286.038,-4.405),(287.872,-3.716),(289.079,-3.717),(292.412,-1.723)],
        [(294.47,-1.686),(294.773,-.265),(294.52,.083),(295.718,1.438)],
        [(301.184,.657),(305.018,.053),(307.626,.32),(309.709,-.17)],
        [(316.722,-1.014),(319.121,-.113),(320.606,-.398),(320.822,-1.798)],
        [(338.534,1.059),(339.242,.286),(341.78,-1.436)],
        [(352.363,-2.25),(352.95,-1.37),(353.231,-.724),(355.122,.202)],
        [(361.215,-1.675),(362.746,-1.485),(362.837,-.318),(364.417,.91)],
        [(372.293,.247),(374.524,.211),(378.814,-.28)],
        [(388.087,1.218),(389.488,.936),(389.121,-.146),(391.562,-1.79)]):
        path=list(zig(line,r,1.24,.173))
        p.draw(path,r.uniform(.012,.03),r.choice([tar,fiss]))
        for j in range(4):
            s,d=r.choice(path)
            t=r.uniform(-1.,1.)*.47
            if abs(d+t)>2.03:continue
            p.draw(list(zig([(s,d),(s+.151,d+t*.7),(s+.53,d+t)],r,1.19,.064)),.008,fiss)

def walk(p):
    # Fresh references (Oct 2024), pre-existing vehicles reproduced
    # sparsely. No-stopping lines return down the cut at the workshop.
    old=mat('University Walk / old yellow','C4A462','marking.faded')
    flint=mat('University Walk / chalk','CCC8BC','marking.chalk')
    ochre=mat('University Walk / bay return','D5B059','marking.ochre')
    import lodge_paint
    lodge_paint.parking(p)
    p.yellow(127.9,250.83,-1,[(127.9,151.68),(241.511,244.72)])
    p.yellow(127.9,250.864,1,[(127.9,181.17)])
    for v in (.172,.33):
        p.line(152.632,181.182,lambda s:2.85-setback(s)-v,.071,old)
    p.draw([(152.643,2.602-setback(152.64)),(152.643,2.462-setback(152.64))],.062,old)
    p.lattice(128.12,151.317,-2.598,2.533,old,3.46)
    for s0,s1 in [(130.857,140.742),(146.819,151.788)]:
        p.line(s0,s1,4.129,.096,flint,.792,.693)
    p.line(132.81,146.309,2.819,.071,flint,1.138,.732)
    # The yellow loading strip uses the actual front plane of the gate.
    def xy(pt):return *WORKS.point(*pt),70.0
    l=-.342;u=4.891;h=1.311;H=2.759
    p.mark.stroke([(l,h),(l,H),(u,H),(u,h)],.089,old,transform=xy)
    for v in np.arange(l-H+h+.746,u,.886):
        a=max(l,v);b=min(u,v+H-h)
        if b-a>.063:p.mark.stroke([(a,h+a-v),(b,h+b-v)],.078,old,transform=xy)
    for s in (184.515,):p.arrow(s,.013)
    import tank_paint
    tank_paint.approach(p)
    tank_paint.parking(p)
    mend(p)
