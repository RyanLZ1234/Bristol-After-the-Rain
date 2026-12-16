"""Blender tool. Fingerprint stored scene data rather than volatile .blend bytes.
Run through Blender OPEN_SCENE -P geometry.py -- output.json
"""
from pathlib import Path
import bpy,sys,json,numpy as np,hashlib
def dig(pack):
    return hashlib.sha256(json.dumps(pack,ensure_ascii=False,separators=(',',':')).encode('utf8')).hexdigest()
def stamps(ob):
    data=ob.data
    basis=[ob.type,data.name if data else '',np.array(ob.matrix_world).ravel().tolist(),ob.hide_render]
    if ob.type=='FONT':
        basis.extend([data.body,data.size,data.font.name,list((m.name if m else '') for m in data.materials)])
    if ob.type=='CAMERA':
        basis.extend([data.lens,data.shift_x,data.shift_y,data.sensor_height,data.sensor_width,data.dof.focus_distance,data.dof.aperture_fstop])
    return dig(basis)
def meshkey(mesh):
    sha=hashlib.sha256()
    for domain,attr,dim,dt in [(mesh.vertices,'co',3,'<f4'),(mesh.loops,'vertex_index',1,'<i4'),
            (mesh.polygons,'loop_start',1,'<i4'),(mesh.polygons,'material_index',1,'<i4')]:
        a=np.empty(len(domain)*dim,dtype=dt)
        domain.foreach_get(attr,a)
        sha.update(memoryview(a))
    sha.update(dig([m.name if m else '' for m in mesh.materials]).encode('ascii'))
    return [len(mesh.vertices),len(mesh.polygons),sha.hexdigest()]
def take():
    d=bpy.data;sc=bpy.context.scene
    info={'meshes':{m.name:meshkey(m) for m in d.meshes},
        'objects':{k.name:stamps(k) for k in sc.objects},
        'images':{o.name:hashlib.sha256(o.packed_file.data).hexdigest() for o in d.images if o.packed_file},
        'fonts':{o.name:hashlib.sha256(o.packed_file.data).hexdigest() for o in d.fonts if o.packed_file},
        'markers':{m.name:[m.frame,m.camera.name if m.camera else ''] for m in sc.timeline_markers}}
    f=Path(sys.argv[sys.argv.index('--')+1])
    f.write_text(json.dumps(info,sort_keys=True,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    print('Scene key',[(k,len(v)) for k,v in info.items()],hashlib.sha256(f.read_bytes()).hexdigest())
if __name__=='__main__':take()
