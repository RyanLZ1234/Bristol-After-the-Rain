"""Inspect saved Tyndall geometry in Blender, not just source parameters."""
import os,sys
sys.path.insert(0,os.getcwd())
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from north_street import floor_z,road_z
from tyndall_steps import FLIGHTS,route

def probe(obj,deps):
    tree=BVHTree.FromObject(obj,deps)
    inverse=obj.matrix_world.inverted()
    def sample(pt):
        p=inverse@Vector((pt[0],pt[1],pt[2]+.077))
        hit=tree.ray_cast(p,(0.,0.,-1.),.231)[0]
        return (obj.matrix_world@hit).z if hit is not None else -1.e3
    return sample

def paving_test():
    # Read only the walking faces, not the four small chamfers round them.
    count=0;buried=[];sampled=0;coat=[]
    for o in bpy.context.scene.objects:
        if not o.name.startswith('No 5 / staggered brick'):continue
        m=o.data;tr=o.matrix_world
        for f in m.polygons:
            if f.normal.z<.951 or f.area<.007:continue
            name=m.materials[f.material_index].name
            if not any(x in name for x in ('No 5 / wire','No 5 / violet','No 5 / dark lining')):continue
            if name.endswith('dark lining 4') and all(abs((tr@m.vertices[j].co).z-floor_z(*(tr@m.vertices[j].co).xy)-.005)<.0003 for j in f.vertices):continue
            p=tr@f.center;count+=1
            for t in [p]+[p.lerp(tr@m.vertices[j].co,.717)for j in f.vertices]:
                delta=t.z-floor_z(t.x,t.y)
                sampled+=1
                if delta<.0034 or delta>.024 or road_z(t.x,t.y)!=None:
                    buried.append((round(t.x,3),round(t.y,3),round(delta,4)))
                coat.append(delta)
    print('No 5 brick tops',count,sampled,'range',round(min(coat),4),round(max(coat),4),'bad',len(buried),buried[:6],flush=True)
    assert count>7000 and not buried

def frontage(deps):
    # No obstruction between the apron and the two leaves of the
    # sports hall and no missing tiles over its public entrance ramp.
    c=route('Tyndall')
    obs=[probe(o,deps)for o in bpy.context.scene.objects if o.name.startswith('Sports Centre / paved forecourt')]
    assert obs
    count=0;errors=[];worst=0.
    for s in (147.628,148.333,149.58,150.349,151.414):
        for j in range(37):
            d=10.754+.061*j
            u=min(1.,(d-10.718)/1.946)
            z=(1.-u)*(floor_z(*c.world((s,10.718))[:2])+.015)+u*76.126
            p=(*c.world((s,d))[:2],z)
            if abs(((d-10.718)%.641)-.32)>.312:continue
            count+=1
            top=max(read(p)for read in obs)
            worst=max(worst,abs(top-z))
            if abs(top-z)>.008 or top<floor_z(*p[:2])+.003:errors.append((round(s,3),round(d,3),round(top-z,4)))
    print('Sports door slope',count,'samples, maximum difference',round(worst,4),'bad',len(errors),errors[:5],flush=True)
    assert count>161 and not errors
    paint=probe(bpy.data.objects['Markings | Tyndall'],deps)
    stones=[probe(o,deps) for o in bpy.context.scene.objects if o.name.startswith('University hill paving / Tyndall channel')]
    assert stones
    cover=[]
    for j in range(122):
        s=137.54+.207*j
        for d in (3.683,3.728,3.786):
            x,y,z=c.here(s,d)
            film=paint((x,y,z))
            if abs(film-z)>.012 or max(read((x,y,z)) for read in stones)>=film:cover.append((s,d))
    print('Bus cage / heavy stripe samples',122*3,'covered or missing',len(cover),cover[:5],flush=True)
    assert not cover

def run():
    deps=bpy.context.evaluated_depsgraph_get()
    ground=probe(bpy.data.objects['Tyndall / landings and flanking ramps'],deps)
    missing=[];buried=[];junction=[];bad=[];total=0;deck=0;n=0;gap=100.
    for g in FLIGHTS:
        read=probe(bpy.data.objects['Tyndall steps / '+g.name],deps)
        lows=[]
        for i in range(g.number):
            z=g.level(i+1);n+=1
            count=max(2,round(g.width/1.263))
            for j in range(count*9):
                u=g.width*((j+.41)/(count*9)-.5)
                for t in (g.step*i+.016,g.step*(i+.5),g.step*(i+1)-.043):
                    p=g.pos(t,u,z);total+=1
                    zz=read(p)
                    if abs(zz-z)>.007:missing.append((g.name,i,round(u,3),round(zz-z,4)))
                    floor=floor_z(*p[:2])
                    if z-floor<.009:buried.append((g.name,i,round(u,3),round(z-floor,4)))
                    if road_z(*p[:2]) is not None:junction.append((g.name,i,round(u,2)))
                    gap=min(gap,z-floor)
                if i==0:
                    p=g.pos(-.041,u,g.bottom)
                    h=ground(p) if g.name=='NSQI door' else floor_z(*p[:2])
                    lows.append(z-h)
                if i==g.number-1:
                    p=g.pos(g.length+.076,u,z)
                    off=ground(p)-z;deck+=1
                    if abs(off)>.019:bad.append((g.name,round(u,3),round(off,3)))
        print(g.name,g.number,'first riser %.4f to %.4f'%(min(lows),max(lows)),flush=True)
    print('Tyndall flights',len(FLIGHTS),'treads',n,'samples',total,'missing',len(missing),missing[:6],flush=True)
    print('Underfoot gap',round(gap,4),'buried',len(buried),buried[:4],'on asphalt',len(junction),junction[:4],flush=True)
    print('Landings',deck,'outside 19 mm',len(bad),bad[:6],flush=True)
    assert not any([missing,buried,junction,bad])
    paving_test()
    frontage(deps)
if __name__=='__main__':run()
