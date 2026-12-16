"""Streets, meadows and quadrangles of Bristol • dormant winter trees.
Six grafted mesh families, bearing the occasional London plane burr or last dry leaf.
The trunk widths, pollarding and height variation are estimates, not a tree survey.
"""
from kit import *
import kit
from math import *
import bpy
from mathutils import Vector
from random import Random
import re
_GROUP='Canopy  |  Winter'
_Z=Vector((0.,0.,1.))
def _unit(a):
    return Vector((cos(a),sin(a),0))
def _bracket(t):
    return max(-1,min(1,t))
def _wc(pts):
    return [tuple(v) for v in pts]

def _create(idx):
    rng=Random(379363+idx*81877)
    U=rng.uniform
    R=rng.random
    # Principal trunk, plane, lime, silver maple, urban whip, untrimmed crown and yew.
    yew=idx==5
    near=idx<3 or yew
    remote=idx==4
    pine=idx==5
    maple=idx==2
    plane=idx==0
    planted=idx==3
    H=[16.2,13.1,14.2,10.8,12.0,7.25][idx]
    r=[.387,.246,.341,.193,.208,.25][idx]
    colors=['574C41','443934','514237','54463C','423831','54412B']
    bark=mat('Bole  /  '+str(idx),colors[idx],'bark')
    flake=mat('London plane  /  flaked bark','9A8967','bark')
    scab=mat('Pruned hardwood','645443','bark')
    bull=mat('Water-darkened cambium','30251D','bark')
    twig=mat('Winter twig','352A22','matte')
    russet=mat('Desiccated sycamore','977138','leaf')
    ochre=mat('Last lime leaves','8A612D','leaf')
    brown=mat('Water-darkened leaves','664028','leaf')
    dark=mat('Ripe seedballs','665235','bark')
    ivy=mat('Ivy  /  holly green','24432D','leaf')
    yews=[mat('Taxus  /  '+str(k),c,'leaf') for k,c in enumerate(['142C1C','2C4523','213D28','1F3820'])]
    tails=[]
    def leaf(p,sz,c,flat=False):
        f=_unit(U(0,tau));g=_Z.cross(f)
        f=(f*U(.45,1)-_Z*(U(-.32,.71) if not flat else 0)).normalized()
        q=f*sz;r=g*sz*.47
        x=p+q
        mesh(_wc([p,x+r*.88-q*.511,x+r*.398-q*.452,x,x-r*.59-q*.38,x-r-q*.63,x-.467*q+_Z*sz*.126]),[(0,1,2,6),(6,2,3,4),(6,4,5,0)],c)
    def pipe(pts,rs,m,count,battered=False,cap=False):
        if len(pts)<2:return
        vertices=[];fs=[];ms=[];U0=None
        arb=U(0,tau)
        for i,p in enumerate(pts):
            q=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
            if U0 is None:U0=q.orthogonal().normalized()
            U0=(U0-q*q.dot(U0)).normalized()
            V0=q.cross(U0).normalized()
            rad=rs[i]
            for j in range(count):
                a=j*tau/count
                mul=.106*cos(7*a+arb+.27*i)+.073*cos(4*a+arb+.067*i)+U(-.023,.023) if battered else 0.
                vertices.append(tuple(p+(U0*cos(a)+V0*sin(a))*rad*(1+mul)))
                if i:
                    b=(i-1)*count+j;c=(i-1)*count+(j+1)%count
                    fs.append((b,c,c+count,b+count));ms.append(m)
            if cap and i==len(pts)-1:
                j=i*count;fs.append(tuple(range(j,j+count)));ms.append(scab)
        mesh(vertices,fs,ms)
    def leaf_tangle(p,sz,cc):
        vs=[];fs=[];ms=[]
        for _ in range(370):
            a=U(0,tau);u=U(-1,1);v=1.-u*u
            d=(_unit(a)*sqrt(v)+_Z*u)
            cen=p+d*sz*U(.55,1.10);f=_unit(a+.5*pi)*U(.065,.172);g=d.cross(f)*U(.55,1.42)
            B=len(vs);vs+=_wc([cen-f,cen+g,cen+f,cen-g,cen+d*.119])
            fs.extend([(B,B+1,B+4),(B+1,B+2,B+4),(B+2,B+3,B+4),(B+3,B,B+4)])
            ms.extend([rng.choice(cc)]*4)
        mesh(vs,fs,ms)
        sphere(*p,sz*.734,sz*.734,sz*.73,cc[0],13,8)
    # Each order is a curving run with lateral forks. Twigs alternate on successive rings.
    def branch(p,d,L,r0,lev):
        d=d.normalized()
        az=U(0,tau); steps=([8,5,4,3,2] if near else [5,4,3,2,1] if not remote else [4,3,2,1,1])[lev]
        if lev==0:steps=steps+rng.randrange(0,3)
        child=[];pts=[p];rad=[r0*1.07]
        for j in range(steps):
            ratio=(j+1)/steps
            if lev<=1:
                d=(d+_Z*(U(.012,.196)+(.089 if not plane else .054))+_unit(U(0,tau))*U(.061,.286)).normalized()
            elif lev==2:
                d=(d+_Z*U(-.128,.153)+_unit(U(0,tau))*U(.13,.34)).normalized()
            else:
                d=(d+_unit(U(0,tau))*U(.01,.47)+_Z*U(-.182,.191)).normalized()
            start=pts[-1]
            end=start+d*(L/steps)*U(.84,1.13)
            pts.append(end)
            rad.append(max(.0046 if near else .008,r0*(1-.905*ratio)**.935))
            if maple and lev<2 and 3.2<end.z<6.25 and abs(end.x)+abs(end.y)>1.18:
                tails.append((end.copy(),d.copy(),rad[-1]))
            if lev==0 and j==1 and near:
                vert=(d.cross(_unit(az))).normalized()
                if vert.z<-.59:vert*=-1
                pipe([end,end+vert*r0*1.61,end+vert*r0*1.716],[r0*.624,r0*.487,r0*.468],bark,7,True,True)
            if lev>=3 and near and R()<.033:
                leaf(end,U(.079,.196),rng.choice([ochre,brown,russet]))
            if plane and lev==3 and R()<.026:
                below=end-_Z*U(.058,.178)
                beam(end,below,.0038,twig,4);sphere(*below,.021,.022,.026,dark,5,4)
            if j==0 and lev<2:continue
            if (remote and lev>=2) or (not near and lev>=3) or lev>=4:continue
            if lev and R()<([0,.252,.309,.343,0][lev] if near else .138):continue
            az+=U(1.92,2.86)
            u=d.orthogonal().normalized()
            v=d.cross(u)
            hor=u*cos(az)+v*sin(az)
            phi=U(.44,1.157) if lev<2 else U(.352,1.19)
            nextd=d*cos(phi)+hor*sin(phi)+_Z*U(-.046,.269)
            if nextd.z<-.15 and lev<2:nextd.z+=.31
            dim=U(.438,.705) if lev<2 else U(.352,.613)
            if remote:dim+=.038
            length=L*dim*(1.066-.453*ratio)
            newrad=max(.006 if near else .01,r0*U(.401,.578)*(1.21-.817*ratio))
            child.append((end,nextd,length,newrad,lev+1))
            if near and lev in [0,2] and R()<.267:
                child.append((end,d-hor*.661,length*.884,newrad*.817,lev+1))
        count=([10,7,5,4,3] if near else [7,5,4,3,3] if not remote else [5,4,3,3,3])[lev]
        pipe(pts,rad,bark if lev<2 else twig,count,lev==0 and near)
        for part in child:branch(*part)
    # Buttress roots and irregular rising bole, subtle patches of old bark and lichen.
    trunkHeight=[3.44,3.157,3.007,3.769,3.427,2.32][idx]
    lean=_unit(U(0,tau))*U(.051,.253)
    tpos=[Vector((0,0,-.749)),Vector((0,0,-.102)),Vector((0,0,.166))]
    trad=[r*1.141,r*1.426,r*1.216]
    for j in range(1,10):
        t=j/9
        tpos.append(lean*t+_Z*(.173+t*trunkHeight)+_unit(.683*j)*r*.086)
        trad.append(r*(1.018-.216*t+.315*max(0,t-.805)*5))
    # A tapered, irregular cap slips inside the new wood at the fork.
    P=tpos[-1];lastRadius=trad[-1]
    pipe(tpos+[P+_Z*r*.21,P+_Z*r*.47,P+_Z*r*.83],
         trad+[lastRadius*.914,lastRadius*.751,lastRadius*.237],bark,22 if near else 12,True,True)
    for j in range(4 if near else 2):
        off=_unit((j+.101*idx)*2.388)*r*.629
        sphere(*(P+off+_Z*(.11*r)),.436*r,.388*r,.419*r,bark,8,6)
    for j in range(7 if near else 4):
        a=_unit(tau*j/7+U(-.122,.122))
        pipe([tpos[4],.711*r*a+_Z*.278,r*1.394*a+_Z*.129,r*U(2.04,3.148)*a-_Z*.062],
             [r*.517,r*.577,r*.417,r*.071],bark,7 if near else 4,near)
    if near:
        for k in range(2):
            h=rng.randrange(4,9);p=tpos[h];a=_unit(U(0,tau))
            if maple:a.y=abs(a.y)
            D=(a+_Z*U(.042,.76)).normalized()
            pipe([p,p+D*r*1.113,p+D*r*1.277],[r*.377,r*.302,r*.268],bark,10,True,True)
        if plane:
            for k in range(62):
                h=rng.randrange(2,len(tpos)-1);p=tpos[h].lerp(tpos[h+1],R())
                a=_unit(U(0,tau));b=_Z.cross(a);sp=p+a*trad[h]*U(.98,1.10)
                width=U(.028,.103);length=U(.067,.215)
                face(_wc([sp+_Z*(length*U(.7,1)),sp+b*width,sp-_Z*length,sp-b*width*U(.42,1)]),flake if R()>.315 else bull)
        if idx==1:
            for ivyroll in range(4):
                angle=ivyroll*tau/4
                last=None
                for j in range(60):
                    angle+=U(-.044,.117)
                    h=min(10,2+j//7);sp=tpos[h].lerp(tpos[h+1],(j%7)/7)+_unit(angle)*trad[h]*1.022
                    if last is not None:beam(last,sp,.008,bull,4)
                    last=sp
                    if j<43 or R()<.35:
                        leaf(sp+_unit(angle)*.021,U(.079,.155),ivy)
    if pine:
        for j in range(13):
            a=_unit(j*2.41)
            p=tpos[-1]+a*U(.93,1.757)+_Z*(j/12*2.88-.07)
            beam(tpos[-1],p,.133,bark,7,.027)
            leaf_tangle(p,U(1.097,1.436),yews)
        leaf_tangle(tpos[-1]+_Z*3.33,1.511,yews)
        leaf_tangle(tpos[-1]+_Z*1.383,1.9,yews)
    else:
        leaders=[9,8,8,7,6][idx]
        for k in range(leaders):
            angle=k*2.399+U(-.19,.19)
            incline=U(.215,.387) if k==0 else (k/leaders)**.67*U(.77,1.334)
            if maple and k>=4:incline=U(1.088,1.501)
            if plane and k>=6:incline=U(1.093,1.327)
            anchor=tpos[-1] if k<3 else tpos[-rng.choice((1,1,2,3))]
            d=_Z*cos(incline)+_unit(angle)*sin(incline)
            L=(H-trunkHeight)*U(.837,1.067)*(1-.291*incline**1.27)
            branch(anchor+d*r*.066,d,L,r*(.623 if k==0 else U(.275,.538)),0)
    if maple and tails:
        pairs=[mat('Skate  /  '+str(i),s,'fabric') for i,s in enumerate(['312D2C','733128','26425D','BCB9AE','273527','494444'])]
        sole=mat('Crêpe sole','BFB7A1','rubber')
        lace=mat('Laces','D6CDB7','fabric')
        # A real local detail at College Green. Hand-built miniature trainers, tied heel to heel.
        rng.shuffle(tails)
        old=[]
        for point,di,ra in tails:
            if len(old)>=19:break
            if any((point-q).length<.37 for q in old):continue
            old.append(point)
            perp=di.cross(_Z).normalized()
            shoe=rng.choice(pairs)
            for s in (-1,1):
                knot=point+_Z*ra
                loose=point+s*perp*(ra+.022)
                hanging=point+s*perp*(ra+.044)-_Z*U(.202,.451)
                beam(knot,loose,.004,lace,4);beam(loose,hanging,.004,lace,4)
                with frame(*hanging, U(0,tau),U(.982,1.511),U(-.419,.473)):
                    box(.071,0,-.067,.219,.094,.019,sole)
                    sphere(.184,0,-.067,.061,.047,.012,sole,7,4)
                    sphere(.128,0,-.033,.118,.052,.044,shoe,8,4)
                    sphere(.022,0,-.014,.077,.054,.062,shoe,8,4)
                    for x in (.037,.059,.081):
                        beam((x,-.027,.032-x*.24),(x,.027,.032-x*.24),.005,lace,4)
    return H

def build():
    import canopy
    poles=[]
    import george_lease as lease
    road=city['park']+city['college']
    records=[(x,y,t) for x,y,t in city['nodes'] if t.get('natural')=='tree']
    # Two trimmed yews by the museum forecourt, as seen in the elevation reference.
    for x,y in [(-468,194),(-449,186)]:
        if not any(hypot(x-X,y-Y)<4.1 for X,Y,t in records):
            records.append((x,y,{'species:en':'English yew','height':'7.9'}))
    import row_public
    row_public.planting(records)
    source={}
    rng=Random(17895)
    cnt=[0]*6
    surface=_floor_mesh()
    leafData=[]
    for i,(x,y,t) in enumerate(records):
        if not (-882<x<406 and -495<y<524):continue
        d=min(hypot(x-X,y-Y) for X,Y,z in road)
        if (x,y) in canopy.PLOTS:
            if lease.old_tree(x,y):continue
            hit=surface.ray_cast(Vector((x,y,106)),Vector((0,0,-1)),160)[0] if surface else None
            z=hit.z if hit is not None else ground(x,y)
            poles.append((x,y,z,*canopy.PLOTS[x,y]))
            leafData.append((x,y,1,1))
            continue
        if d<13:continue
        if hypot(x+415.66,y-179.83)<4.15:continue
        tax=(t.get('taxon:en') or t.get('species:en') or t.get('genus') or '').lower()
        gap=min(hypot(x-X,y-Y) for X,Y,_ in records if X!=x or Y!=y)
        if t.get('shoes')=='yes':
            idx=2;h=14.11
        elif tax=='english yew':
            idx=5;h=rng.uniform(4.208,5.534)
        elif 'london plane' in tax and d<124:
            idx=0;h=rng.uniform(14,16.615)
        elif tax=='sweet gum tree' or tax=='hawthorn':
            idx=3;h=rng.uniform(3.28,5.298)
        elif 'lime' in tax:
            idx=1;h=rng.uniform(9.37,14.134)
        elif d<49 and y<-140:
            idx=rng.choice((1,3,3,0))
            h=rng.uniform(5.76,8.12) if gap<7.1 or idx==3 else rng.uniform(8.022,11.644)
        elif d<82:
            idx=rng.choice((3,3,1));h=rng.uniform(5.397,9.277)
        else:
            idx=4;h=rng.uniform(6.595,13.641) if gap>=4.0 else rng.uniform(4.025,8.421)
        if 'height' in t:
            parsed=re.match(r'^\s*(\d+\.?\d*)',t['height'])
            if parsed:h=max(2.2,min(23.05,float(parsed.group(1))))
        # Consume the original seeded turns of the distant winter trees.
        # The broad-leaved crowns now occupy their own cut-outs.
        if lease.old_tree(x,y):
            rng.uniform(0,tau);rng.uniform(.792,1.065);rng.uniform(.806,1.088)
            continue
        if idx not in source:
            key=(_GROUP,'Winter crown  /  %02d'%idx)
            setgroup(*key)
            H=_create(idx)
            obj=kit.commit(key)
            source[idx]=(obj,H,obj.location.copy())
            print('Tree source',idx,len(obj.data.polygons),'faces',flush=True)
        origin,H,pivot=source[idx]
        sn=h/H
        obj=origin if cnt[idx]==0 else bpy.data.objects.new('Tree',origin.data)
        if cnt[idx]:kit.coll(_GROUP).objects.link(obj)
        obj.name=('College Green  /  The shoe tree' if idx==2 else 'Tree %03d  /  '%i+(tax.title() if tax else 'Winter crown'))
        cnt[idx]+=1
        obj.rotation_euler[2]=rng.uniform(0,tau)
        sx=sn*rng.uniform(.792,1.065);sy=sn*rng.uniform(.806,1.088)
        if idx==5 and x<-430:sx*=1.287;sy*=1.301
        obj.scale=(sx,sy,sn)
        floor=ground(x,y)-.041
        if d<103 and surface is not None:
            hit=surface.ray_cast(Vector((x,y,106)),Vector((0,0,-1)),160)
            if hit[0] is not None:
                floor=hit[0].z-.052
                if d<87 and idx!=5:
                    leafData.append((x,y,sn,idx))
        o=Vector((x,y,floor))
        v=Vector((pivot.x*sx,pivot.y*sy,pivot.z*sn))
        obj.location=o+obj.rotation_euler.to_matrix()@v
        obj['OSM taxon']=t.get('taxon',t.get('species',tax))
    print('Planted',sum(cnt),cnt,flush=True)
    if leafData:_fall(leafData,surface)
    lease.plant(poles,surface)
    canopy.stand(poles)
    import north_gardens
    north_gardens.trees(source)


def _floor_mesh():
    # Project the fallen plane leaves onto the true ground triangles including the grass kerb.
    from mathutils.bvhtree import BVHTree
    import numpy as np
    import os
    pth=os.path.join(kit.base,'land.npz')
    if not os.path.isfile(pth):return None
    V=[];F=[]
    import parkbed
    data=parkbed.land()
    for key in ['grass','college','paving','concrete']:
        if key+'V' not in data:continue
        vs=data[key+'V'];fs=data[key+'F']
        select=(vs[:,0]>-579)&(vs[:,0]<137)&(vs[:,1]<295)&(vs[:,1]>-352)
        sel=fs[select[fs].all(axis=1)]
        ids,idx=np.unique(sel,return_inverse=True)
        F.extend((idx.reshape(-1,3)+len(V)).tolist());V.extend(vs[ids].tolist())
    if not F:return None
    return BVHTree.FromPolygons(V,F,all_triangles=True)

def _fall(records,surface):
    rng=Random(451378)
    U=rng.uniform
    palette=[mat('Windfall  /  '+str(i),c,'leaf') for i,c in enumerate(['6A4323','93622E','563C28','AA7942','70613C','784833','4D3930','8F6222'])]
    setgroup(_GROUP,'Windfall  /  curling leaves')
    outline=[(-.49,.003),(-.27,-.13),(-.271,-.3),(-.054,-.227),(.027,-.42),(.222,-.17),(.17,-.107),(.511,0),(.165,.161),(.263,.273),(.001,.441),(.041,.258),(-.283,.251),(-.256,.117)]
    v=[];f=[];mats=[]
    for x,y,s,idx in records:
        n=rng.randrange(19,43)
        for cluster in range(3):
            theta=U(0,tau)
            ax=x+U(.218,1.856)*cos(theta);ay=y+U(.279,1.291)*sin(theta)
            for i in range(n):
                a=U(0,tau);dx=U(.06,1.51);dy=U(.02,.673)
                xx=ax+dx*cos(a);yy=ay+dy*sin(a)
                if (xx-x)**2+(yy-y)**2<.19*s:continue
                pos,norm,_,dist=surface.ray_cast(Vector((xx,yy,112)),Vector((0,0,-1)),150)
                if pos is None:continue
                size=U(.064,.161) if idx!=1 else U(.052,.103)
                left=_unit(U(0,tau));right=norm.cross(left)
                pos.z+=U(.003,.009)
                left=right.cross(norm);left*=size;right*=size*U(.684,1.147)
                b=len(v);v.append(tuple(pos+norm*U(.004,.011)))
                col=rng.choice(palette)
                for j,(u,t) in enumerate(outline):
                    v.append(tuple(pos+left*u+right*t+norm*U(0,.006)))
                    if not j%2:
                        f.append((b,b+j+1,b+j+2,b+(j+2)%14+1));mats.append(col)
    mesh(v,f,mats)
