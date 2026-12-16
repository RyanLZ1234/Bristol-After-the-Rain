"""Offline build from a source checkout. Python 3.10+ and Blender 5.3.
No Python packages, API keys or downloads required. Optional walk uses Node.
Run python rebuild.py --help for the available steps.
"""
from pathlib import Path
import argparse,hashlib,os,shutil,subprocess,sys
ROOT=Path(__file__).resolve().parent
VERSION=(ROOT/'VERSION').read_text('utf-8').strip()
MODULES='realm,context,college,wills,rooftops,east,terrace,trees,activity,details,distance,library_arch,royal'
VIEWS='31,1,6,10,32,33,34,38,39,40,45,49,58,61,62,63,96,97,98,99'
def run(*cmd):
    print('>',Path(cmd[0]).name,*cmd[1:],flush=True)
    subprocess.run(cmd,cwd=ROOT,check=True)
def inputs():
    count=0
    for line in (ROOT/'ASSETS.sha256').read_text('utf8').splitlines():
        h,n=line.split('  ',1)
        f=ROOT/n
        if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=h:
            raise SystemExit('Missing or changed input: '+n)
        count+=1
    print('Verified',count,'local inputs for',VERSION,flush=True)
def blender():
    options=[os.environ.get('BLENDER'),shutil.which('blender'),
             r'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe',
             '/Applications/Blender.app/Contents/MacOS/Blender']
    return next((x for x in options if x and Path(x).is_file()),None)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--blender',default=blender(),help='Path to Blender 5.3.1')
    p.add_argument('--inputs',action='store_true',help='Verify data, maps and fonts only')
    p.add_argument('--reuse',action='store_true',help='Use the existing outputs/'+VERSION+'.blend')
    p.add_argument('--walk',action='store_true',help='Build and check an offline HTML walk with Node')
    p.add_argument('--views',action='store_true',help='Render 20 views and the matched portrait')
    p.add_argument('--check',action='store_true',help='Run extra Blender geometry checks')
    p.add_argument('--rays',action='store_true',help='Run the additional slow camera and route ray tests')
    a=p.parse_args()
    inputs()
    if a.inputs:return
    if not a.blender:p.error('Pass --blender or set BLENDER to the executable path.')
    if a.walk and not shutil.which('node'):p.error('Node.js is required with --walk')
    for folder in ['outputs','work','work/passes','checks','previews']:
        (ROOT/folder).mkdir(exist_ok=True)
    base='outputs/'+VERSION
    model=base+'.blend'
    bl=[a.blender,'-b','--factory-startup','--python-exit-code','2']
    if not a.reuse:
        if (ROOT/model).exists():p.error(model+' already exists. Use --reuse or a fresh folder.')
        # Keep the interactive file browser and the packed image tiles portable.
        run(*bl,'-P','build_model.py','--',model,MODULES)
    elif not (ROOT/model).is_file():p.error('Copy the release .blend to '+model+' before using --reuse')
    if a.rays:run(*bl,model,'-P','verify.py')
    trial=VERSION.split('-')[-1]
    if a.check:
        run(*bl,model,'-P','geometry.py','--','checks/'+VERSION+'-geometry.json')
        for script in ['road_qa','flagqa41','tri_flagqa','campus_check','path_check','school_check','oat_check','lodge_check','tank_check','walk_check','tyndall_check','wood_check','brown_check','brown_contact']:
            extras=['--strict'] if script=='campus_check' else []
            run(*bl,model,'-P',script+'.py','--',*extras,trial)
    if a.views:
        render='work/passes:'+trial+'_'
        run(*bl,model,'-P','scene.py','--','shots',render+':1600:16:'+VIEWS)
        run(*bl,model,'-S','College Green   /   Portrait','-P','reference_camera.py','--',trial+'-portrait:1280:24')
    if a.walk:
        if not any((ROOT/'work/passes'/(trial+'_'+str(i).zfill(2)+'.jpg')).is_file() for i in (1,8,31)):
            p.error('The optional walk needs an opening render. Use --reuse --views --walk.')
        if not a.check:run(*bl,model,'-P','path_check.py')
        wd='work/walk'+trial[1:]
        out=base+'-walk.html'
        run(*bl,'-P','walk_textures.py','--','work/walktex')
        run(*bl,model,'-P','walk_export.py','--',wd)
        run('node','--max-old-space-size=8192','walk_pack.cjs',wd,'--out',out)
        run('node','--max-old-space-size=6144','walk_test.cjs',wd,out)
        print('Open',out)
    print('Model',model)
if __name__=='__main__':main()
