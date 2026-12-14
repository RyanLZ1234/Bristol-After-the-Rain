"""Save a portable copy via Blender. No network access. Do not edit the input.
Usage: blender -b INPUT.blend -P portable_scene.py -- OUTPUT.blend
Output contains relative paths, packed images, fonts and their notices.
"""
from pathlib import Path
import bpy,sys,os
def sanitize():
    if len(bpy.data.libraries):
        raise RuntimeError('Linked libraries need a separate portability check')
    # Clear embedded fixed-width file fields before assigning shorter names.
    # Blender also saves a separate source path per image tile.
    def path(o,attr,name):
        setattr(o,attr,'/'*880)
        setattr(o,attr,name)
    for img in bpy.data.images:
        if img.source not in ('FILE','TILED'):continue
        if not img.packed_file:raise RuntimeError('External image: '+img.name)
        link='//maps/'+Path(img.filepath.replace('\\','/')).name
        path(img,'filepath_raw',link)
        for tile in img.packed_files:path(tile,'filepath',link)
    for font in bpy.data.fonts:
        if font.filepath.startswith('<'):continue
        if not font.packed_file:raise RuntimeError('External font: '+font.name)
        path(font,'filepath','//fonts/'+Path(font.filepath.replace('\\','/')).name)
    for sc in bpy.data.scenes:
        path(sc.render,'filepath','//renders/')
    for layout in bpy.data.screens:
        for area in layout.areas:
            for space in area.spaces:
                if space.type=='FILE_BROWSER' and space.params:
                    space.params.directory=b'/'*880
                    space.params.directory=b'//'
    for t in bpy.data.texts:
        if t.filepath:raise RuntimeError('External text: '+t.name)
    bpy.context.preferences.filepaths.file_preview_type='NONE'
    if Path('Readme.txt').is_file() and 'Readme.txt' in bpy.data.texts:
        bpy.data.texts['Readme.txt'].from_string(Path('Readme.txt').read_text(encoding='utf-8-sig'))
    for name in ['NOTICE.md','DATA.md']:
        if Path(name).is_file():
            t=bpy.data.texts.get(name) or bpy.data.texts.new(name)
            t.from_string(Path(name).read_text(encoding='utf-8-sig'))
def save_to(out):
    out=Path(out).resolve()
    if out.exists() or out.suffix.lower()!='.blend':raise FileExistsError(out)
    out.parent.mkdir(parents=True,exist_ok=True)
    sanitize()
    result=bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True,relative_remap=False,copy=True)
    if result!={'FINISHED'}:raise RuntimeError(result)
if __name__=='__main__':save_to(sys.argv[sys.argv.index('--')+1])
