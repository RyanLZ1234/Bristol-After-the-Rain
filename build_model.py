"""Blender entry point for the portable source distribution."""
from pathlib import Path
import runpy,sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
i=sys.argv.index('--')+1
out=sys.argv[i]
if Path(out).exists():raise FileExistsError(out)
sys.argv[i]='-'
runpy.run_path(str(root/'scene.py'),run_name='__main__')
import portable_scene
portable_scene.save_to(out)
