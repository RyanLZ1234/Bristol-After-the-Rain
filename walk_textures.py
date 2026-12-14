"""Make reduced, derived copies of the CC0 Poly Haven maps with Blender.
Uses only public PBR assets listed in credits and does not touch the .blend."""
import bpy,sys,json,os
from pathlib import Path
dst=Path(sys.argv[sys.argv.index('--')+1])
dst.mkdir(exist_ok=True,parents=True)
scene=bpy.context.scene
scene.render.image_settings.file_format='JPEG'
scene.render.image_settings.color_mode='RGB'
scene.render.image_settings.quality=87
scene.view_settings.view_transform='Standard'
scene.view_settings.look='None'
scene.view_settings.exposure=0.
for src,name,w,h in [('kloofendal_overcast_puresky.hdr','sky',2048,1024),
                      ('asphalt_02_diff.jpg','road',1024,1024),
                      ('asphalt_02_rough.jpg','wet',512,512),
                      ('gravel_concrete_04_diff.jpg','grit',512,512),
                      ('concrete_floor_02_diff.jpg','flags',768,768),
                      ('large_sandstone_blocks_diff.jpg','stone',1024,1024),
                      ('grey_plaster_03_diff.jpg','chalk',768,768),
                      ('roof_slates_02_diff.jpg','slate',768,768)]:
    pic=bpy.data.images.load(str(Path('maps',src).resolve()),check_existing=False)
    pic.scale(w,h)
    fn=dst/(name+'.jpg')
    scene.view_settings.exposure=-1.15 if name=='sky' else 0.
    pic.save_render(str(fn.resolve()),scene=scene)
    print(src,name,fn.stat().st_size,flush=True)
    bpy.data.images.remove(pic)
