"""Check Blender mesh data in a throwaway batch re-open. Never overwrite a .blend.
This checks Blender structural validity, NOT that a city is a watertight solid.
Use -- t34 to audit a saved version, optionally adding --verbose at the end.
"""
import sys,os,csv,bpy,numpy as np
from pathlib import Path
def run(tag,verbose):
    assert bpy.app.background, 'Use a new background Blender process with a saved model'
    assert bpy.data.filepath, 'Requires a saved input'
    history=[]
    totals=np.zeros(7,dtype=np.int64)
    def stats(m):return len(m.vertices),len(m.edges),len(m.polygons)
    for m in bpy.data.meshes:
        before=stats(m)
        xy=np.empty(len(m.vertices)*3,dtype='f')
        m.vertices.foreach_get('co',xy)
        bad=int((~np.isfinite(xy)).sum())
        v=m.validate(verbose=verbose)
        after=stats(m)
        totals+=(*before,*after,bad)
        if v or bad:
            row=(m.name,*before,*after,bad)
            history.append(row)
            print('Review',*row,flush=True)
    with open(Path('checks')/(tag+'-mesh.csv'),'w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f)
        w.writerow('Mesh vertices edges polygons valid_vertices valid_edges valid_polygons nonfinite'.split())
        w.writerows(history)
    print('Mesh validation',len(history),'flagged of',len(bpy.data.meshes),' totals',totals.tolist())
if __name__=='__main__':
    run(sys.argv[sys.argv.index('--')+1],'--verbose' in sys.argv)
