"""Audit the saved Park Row lane at the surface and at handlebar height."""
import os,sys
sys.path.insert(0,os.getcwd())
from row_public import *
import collections
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
S=[]
with frame(*geo.origin,0,geo.angle):
    for name,a,b,fn in [('load',-13.5,22.,track),('east',-37.,36.,lambda x:far(x)+.827),
                        ('shops',-34.,-13.6,lambda x:near(x)-.991),('upper',22.1,36.6,lambda x:near(x)-.996)]:
        for off in (-.491,0.,.491):
            errors=[];jumps=[];last=None
            for x in np.arange(a,b,.064):
                x=float(x);y=fn(x)+off
                h=platform(x,y) if name=='load' and -12.644<=x<=21.435 else height(x,y)
                X,Y=geo.world(x,y)
                hit,p,_,_,obj,_=s.ray_cast(dg,Vector((X,Y,h+1.856)),Vector((0,0,-1)),distance=2.306)
                if not hit or not -.036<p.z-h<.045:
                    errors.append((round(x,3),obj.name if hit else 'no floor',round(p.z-h,4)))
                if last is not None and abs(last-p.z)>.038:jumps.append((round(x,3),round(p.z-last,4),obj.name if hit else 'gap'))
                last=p.z
            print(name,off,'errors',len(errors),errors[:4],'vertical steps',len(jumps),jumps[:4],flush=True)
            S.append((len(errors),len(jumps)))
print('Park Row saved contacts, sum of failures and steps:',np.sum(S,axis=0).tolist())
