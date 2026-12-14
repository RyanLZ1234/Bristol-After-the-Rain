"""Audit hand-modelled replacement masses in a reloaded Blender scene."""
import os,sys,bpy
sys.path.insert(0,os.getcwd())
import context
ids=set(getattr(context,'MODELED_CONTEXT',{190054111,1266944362,277784373,277783072,656842957}))
errors=[]
for i in sorted(ids):
    history=[(o.name,len(o.data.polygons)) for o in bpy.data.collections['05  /  Backstreets'].objects if o.type=='MESH' and o.name.startswith(str(i)+'  ')]
    if history:errors.append(i)
    print('Underlay',i,history)
print('Context audit',len(ids)-len(errors),'of',len(ids),'clear',errors)
if '--strict' in sys.argv and errors:raise RuntimeError('Duplicate context on '+str(errors))
