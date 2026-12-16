/* Verify offline package contents, the live collision functions and bookmarked views.
   node walk_test.cjs work/walk33 [outputs/.../Start.html] */
'use strict';
const fs=require('node:fs'),zlib=require('node:zlib');
const {decode,navGrid,routeAt}=require('./walk_core.js');
const embedded=process.argv[3]&&!process.argv[3].startsWith('--')?fs.readFileSync(process.argv[3],'utf8'):null;
function asset(name){
  const gzip=fs.readFileSync(process.argv[2]+'/'+name+'.gz');
  if(embedded){
    const records=[...embedded.matchAll(new RegExp('data-source="'+name+'">([^<]+)</script>','g'))];
    const data=Buffer.concat(records.map(match=>Buffer.from(match[1],'base64')));
    if(!data.equals(gzip))throw Error('Embedded payload does not match: '+name);
  }
  return zlib.gunzipSync(gzip);
}
const h=JSON.parse(asset('scene'));
const nav=navGrid(h.grid,asset('nav'));
for(const [tag,x,y] of [['Wills tower',-413.26,186.84],['East block',-232,-35]]){
  if(Number.isFinite(nav.stand(x,y)))throw Error(tag+' permits landing through the roof');
  const recovered=nav.spawn(x,y,10);
  if(!recovered)throw Error(tag+' no accessible exterior nearby');
  console.log('Closed volume',tag,'excluded. Exterior at',Math.hypot(x-recovered[0],y-recovered[1]).toFixed(2),'m');
}
if(!process.argv.includes('--nav')){
  const geo=asset('city');
  if(geo.length!==h.bytes)throw Error('Geometry length mismatch');
  let offset=0,vertices=0,triangles=0,total=0;
  for(const c of h.chunks){
    if(c[0]!==offset)throw Error('invalid offset');
    const v=decode(c,geo),n=c[1];
    for(let i=0;i<n;i++)if(v[3*n+i]>=h.colours.length)throw Error('invalid material');
    for(let i=5*n;i<v.length;i++)if(v[i]>=n)throw Error('invalid index');
    vertices+=n;triangles+=c[4][4];offset+=v.byteLength;
    total+=c[4][4]*(c[6]<0?1:h.instances[c[6]].length);
  }
  console.log(h.src,h.sourcePolygons,{vertices,triangles,total,offset});
  if(vertices!==h.stats.vertices||triangles!==h.stats.triangles||total!==h.stats.render_triangles||offset!==geo.length)throw Error('Source mismatch');
}
let bad=0;
for(const offset of [0,-.205,.205,-.5,.5]){
  let err=[],step=0,max=0,drift=0;
  const a=[];
  for(let i=0;i<=5800;i++){
    const [x,y,z]=routeAt(h.road,i*.1,offset);
    const hit=nav.stand(x,y);
    if(!isFinite(hit)){
      err.push([i*.1-200,[x,y,z].map(v=>+v.toFixed(2)),nav.at(x,y,false),nav.occupancy[nav.idx(x,y)]]);
      continue;
    }
    if(a.length)step=Math.max(step,Math.abs(hit-a.at(-1)[2]));
    max=Math.max(max,Math.abs(z-hit));
    a.push([x,y,hit]);
  }
  if(!err.length)for(const list of [a,[...a].reverse()]){
    const p=list[0].slice();
    for(const [x,y,z] of list){
      nav.move(p,x-p[0],y-p[1]);
      drift=Math.max(drift,Math.hypot(x-p[0],y-p[1],z-p[2]));
      if(drift>.1)break;
    }
  }
  console.log('Main walk',offset,'blocked',err.length,'of 5801','max step',step.toFixed(3),'delta',max.toFixed(3),'drift',drift.toFixed(4));
  if(err.length){
    const sections=[];
    for(const [d] of err){
      if(!sections.length||sections.at(-1)[1]+.41<d)sections.push([d,d]);else sections.at(-1)[1]=d;
    }
    console.log(sections.map(a=>a.map(t=>t.toFixed(1)).join('/')).join(' '));
  }
  if(err.length||step>.258||drift>.01)bad++;
}
const passage=fs.readFileSync('checks/'+h.src+'-passage.csv','utf8').trim().split(/\r?\n/).slice(1);
for(const side of [0,-.211,.211]){
  const a=passage.map(s=>s.split(',').slice(0,5).map(Number)).filter(b=>b[1]===side);
  const points=a.map(([s,_,x,y,z])=>[s,nav.stand(x,y),+(nav.at(x,y,false)-z+1.641).toFixed(2)]);
  const fail=points.filter(([s,v,d])=>!isFinite(v)||Math.abs(d)>.22);
  let drift=0;
  for(const list of [a,[...a].reverse()]){
    const [,__,x0,y0]=list[0],p=[x0,y0,nav.stand(x0,y0)];
    for(const [s,_,x,y] of list){
      nav.move(p,x-p[0],y-p[1]);
      drift=Math.max(drift,Math.hypot(p[0]-x,p[1]-y));
      if(drift>.2)break;
    }
  }
  console.log('Court',side,points.length,'failed',fail.length,'drift',drift.toFixed(3),fail.slice(0,1),fail.slice(-1));
  if(fail.length||drift>.01)bad++;
}
if(h.campus){
  for(const d of [0,-.147,.147]){
    const line=h.campus.map(([x,y,z],i)=>routeAt(h.campus,i,d));
    const blockers=[],gaps=[];
    let max=0,slip=0,drift=0,prev=null;
    for(const [i,[x,y,z]] of line.entries()){
      const hit=nav.stand(x,y);
      if(!isFinite(hit)){
        blockers.push([+(i*h.extent/(line.length-1)).toFixed(2),x,y,z,nav.at(x,y,false)]);
        continue;
      }
      if(prev!==null)max=Math.max(max,Math.abs(hit-prev));
      prev=hit;slip=Math.max(slip,Math.abs(hit-z));
    }
    for(const travel of [line,[...line].reverse()]){
      const p=travel[0].slice();p[2]=nav.stand(...p.slice(0,2));
      for(const [j,[x,y,z]] of travel.entries()){
        nav.move(p,x-p[0],y-p[1]);
        drift=Math.max(drift,Math.hypot(x-p[0],y-p[1]));
        if(drift>.06){gaps.push([j,x,y,z,p]);break}
      }
    }
    console.log('Campus',d,'samples',line.length,'blocked',blockers.length,'stride',max.toFixed(3),'delta',slip.toFixed(3),'drift',drift.toFixed(3));
    if(blockers.length||max>.258||drift>.01||slip>.235){
      console.log(blockers.slice(0,2),gaps);bad++;
    }
  }
}
if(h.bridge){
  for(const d of [0,-.112,.112,-.154,.154]){
    const line=h.bridge.map((q,i)=>routeAt(h.bridge,i,d));
    const blockers=[],gaps=[];
    let prev=null,max=0,slip=0,drift=0,stack=0;
    for(const [i,[x,y,z]] of line.entries()){
      const hit=nav.stand(x,y,.194,z);
      if(!isFinite(hit)){
        blockers.push([+(i*h.bridgeExtent/(line.length-1)).toFixed(2),x,y,z,nav.at(x,y,false,z)]);
        continue;
      }
      if(prev!==null)max=Math.max(max,Math.abs(hit-prev));
      prev=hit;slip=Math.max(slip,Math.abs(hit-z));
      if(z<14&&nav.stand(x,y)-hit>4)stack++;
    }
    for(const travel of [line,[...line].reverse()]){
      const p=travel[0].slice();p[2]=nav.stand(p[0],p[1],.194,p[2]);
      for(const [j,[x,y,z]] of travel.entries()){
        nav.move(p,x-p[0],y-p[1]);
        const error=Math.hypot(x-p[0],y-p[1]);
        drift=Math.max(drift,error);
        if(error>.01||!Number.isFinite(p[2])||Math.abs(p[2]-z)>.25){gaps.push([j,x,y,z,p]);break}
      }
    }
    console.log('Viaduct',d,'samples',line.length,'blocked',blockers.length,'stride',max.toFixed(3),'delta',slip.toFixed(3),'drift',drift.toFixed(3),'two valid elevations',stack);
    if(blockers.length||max>.258||drift>.01||slip>.235||gaps.length||stack<85){
      console.log(blockers.slice(0,2),gaps);bad++;
    }
  }
}
if(h.george){
 for(const offset of [-.5,0,.5]){
   let rejects=0,max=0;
   for(const forward of [true,false]){
    const start=forward?0:h.george.length-1;
    let p;
    for(let i=0;i<h.george.length;i++){
      const [x,y,z]=routeAt(h.george,forward?i:start-i,offset);
      const q=nav.stand(x,y,.194,z);
      if(!isFinite(q)){rejects++;continue}
      if(!p)p=[x,y,q];
      nav.move(p,x-p[0],y-p[1]);
      max=Math.max(max,Math.hypot(x-p[0],y-p[1],q-p[2]));
    }
   }
   console.log('Great George Street',offset,'blocked',rejects,'drift',max.toFixed(4));
   if(rejects||max>.01)bad++;
 }
 for(let k=117;k<143;k++){
   let p=h.landings[k].slice(),start=p.slice(),d=h.cameras.find(c=>c[0]===k)[3];
   for(let j=0;j<7;j++)nav.move(p,d[0]*.12,d[1]*.12);
   if(Math.hypot(p[0]-start[0],p[1]-start[1])<.05){console.log('Cannot step forward at',k);bad++}
 }
}
for(const [name,w] of Object.entries(h.walks||{})){
  const path=w.path;
  if(!path||path.length<3||Math.abs(path.length-1-10*w.extent)>1)throw Error('Broken path '+name);
  for(const offset of [0,-.5,.5]){
    const broken=[],clipped=[];
    let dz=0,delta=0;
    for(const forward of [true,false]){
      let p;
      for(let j=0;j<path.length;j++){
        const i=forward?j:path.length-j-1;
        const [x,y,z]=routeAt(path,i,offset),q=nav.stand(x,y,.194,z);
        if(!Number.isFinite(q)){broken.push(i*.1);continue}
        if(!p)p=[x,y,q];
        dz=Math.max(dz,Math.abs(q-p[2]));
        nav.move(p,x-p[0],y-p[1]);
        const diff=Math.hypot(x-p[0],y-p[1],q-p[2]);
        delta=Math.max(delta,diff);
        if(diff>.01)clipped.push(i*.1);
      }
    }
    console.log('Tour',name,w.extent,offset,'both directions',path.length*2,'blocked',broken.length,'drift',delta.toFixed(3),'max change',dz.toFixed(3));
    if(broken.length||clipped.length||dz>.258){console.log(broken.slice(0,4),clipped.slice(0,4));bad++}
  }
  if(name==='triangle')for(const p of [path[0],path.at(-1)]){
    if(Math.hypot(...p.map((v,i)=>v-h.road.at(-1)[i]))>.015)throw Error('Wills junction mismatch');
  }
  for(const id of w.ids)if(!h.cameras.find(v=>v[0]===id)||!h.landings[id])throw Error('Missing landing '+id);
}
for(const [key,pt] of Object.entries(h.landings||{})){
  if(+key<146)continue;
  let p=pt.slice(),d=h.cameras.find(c=>c[0]===+key)[3];
  for(let j=0;j<7;j++)nav.move(p,d[0]*.12,d[1]*.12);
  if(Math.hypot(p[0]-pt[0],p[1]-pt[1])<.05){console.log('Cannot step forward at',key);bad++}
}
const misses=[],shift=[],air=[];
for(const [i,name,[x,y,z]] of h.cameras){
  const base=nav.at(x,y,false,z-1.65),pos=nav.spawn(x,y,4,.194,z-1.65);
  if(((i>=108&&i<143)||i>=146)&&(!pos||pos[2]-z>1||z-pos[2]>4)){console.log('Wrong bookmark level',i,pos);bad++}
  if(!pos)misses.push(i);
  else if(Math.abs(z-base-1.65)>1.05)air.push(i);
  else if(Math.hypot(pos[0]-x,pos[1]-y)>.01)shift.push([i,+Math.hypot(pos[0]-x,pos[1]-y).toFixed(2)]);
}
console.log('Cameras',h.cameras.length,'no nearby floor',misses,'elevated',air,'ground adjustment',shift);
if(bad)process.exitCode=1;
