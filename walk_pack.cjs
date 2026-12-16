/* Build offline navigation and make a single-file preview. Run from project root:
   node walk_pack.cjs work/walk33 [--cached] [--out outputs/.../Start.html] */
'use strict';
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib');
const grid=require('./walk_grid.cjs');
const args=process.argv,dir=args[2];
const file=s=>path.join(dir,s);
function store(s,data){
  const bytes=zlib.gzipSync(data,{level:6});
  fs.writeFileSync(file(s+'.gz'),bytes);
  console.log(s,data.byteLength,'->',bytes.byteLength);
}
if(!args.includes('--cached')){
  console.time('pack');
  const h=JSON.parse(fs.readFileSync(file('manifest.json'),'utf8'));
  const bytes=fs.readFileSync(file('all.geom'));
  if(bytes.byteLength!==h.bytes)throw Error('Incomplete geometry');
  store('city',bytes);
  const data=grid(h,bytes);
  store('nav',data);
  require('./walk_district.cjs')(h,data);
  store('scene',Buffer.from(JSON.stringify(h)));
  console.timeEnd('pack');
}
if(args.includes('--routes')&&args.includes('--cached')){
  const base=JSON.parse(fs.readFileSync(file('manifest.json'),'utf8'));
  base.grid=JSON.parse(zlib.gunzipSync(fs.readFileSync(file('scene.gz')))).grid;
  require('./walk_district.cjs')(base,zlib.gunzipSync(fs.readFileSync(file('nav.gz'))));
  store('scene',Buffer.from(JSON.stringify(base)));
}
if(args.includes('--out')){
  const out=args[args.indexOf('--out')+1],home=path.dirname(out);
  fs.mkdirSync(home,{recursive:true});
  const fd=fs.openSync(out,'w');
  const emit=s=>fs.writeFileSync(fd,s);
  const [start,end]=fs.readFileSync('walk.html','utf8').split('<!--CITY-->');
  if(!end)throw Error('missing data marker');
  const current=JSON.parse(zlib.gunzipSync(fs.readFileSync(file('scene.gz'))));
  const version=current.src.split('-').at(-1);
  const gallery={};
  for(const k of [31,1,4,6,8,9,10,11,12,16,32,33,34,37,38,39,40,45,49,58,61,62,63,96,97,98,99,108,109,110,111,112,113,114,115,116]){
    const pic='work/passes/'+version+'_'+String(k).padStart(2,'0')+'.jpg';
    if(fs.existsSync(pic))gallery[k]=pic;
  }
  for(const [code,stem] of Object.entries(current.stills||{})){
    for(const src of ['work/'+version,'work/preview'+version.slice(1)]){
      const pic=path.join(src,stem+'.jpg');
      if(fs.existsSync(pic)){gallery[code]=pic;break}
    }
  }
  console.log('Cycle views',Object.keys(gallery).length);
  const cover=gallery[31]||gallery[8]||Object.values(gallery)[0];
  const hero=Object.keys(gallery).find(k=>gallery[k]===cover);
  if(!hero)throw Error('Missing opening picture');
  emit(start.replaceAll('@@VERSION@@',version.toUpperCase()).replace('@@HERO@@',hero).replace('@@COVER@@',cover?'data:image/jpeg;base64,'+fs.readFileSync(cover).toString('base64'):''));
  for(const [i,pic] of Object.entries(gallery)){
    if(pic!==cover)emit('<script type="application/octet-stream" data-still="'+i+'">'+fs.readFileSync(pic).toString('base64')+'</script>\n');
  }
  for(const key of ['scene','nav','city']){
    const payload=fs.readFileSync(file(key+'.gz'));
    for(let i=0;i<payload.length;i+=786432){
      emit('<script type="application/octet-stream" data-source="'+key+'">');
      emit(payload.subarray(i,i+786432).toString('base64'));
      emit('</script>\n');
    }
  }
  for(const pic of ['sky','road','wet','stone','slate','chalk','grit','flags']){
    emit('<script type="application/octet-stream" data-texture="'+pic+'">'+fs.readFileSync('work/walktex/'+pic+'.jpg').toString('base64')+'</script>\n');
  }
  for(const tag of ['space','vertex','surface','composite']){
    emit('<script type="x-shader" id="'+tag+'">\n'+fs.readFileSync('walk_'+tag+'.glsl','utf8')+'\n</script>\n');
  }
  for(const p of ['walk_core.js','walk_render.js','walk.js']){
    emit('<script>\n'+fs.readFileSync(p,'utf8')+'\n</script>\n');
  }
  emit(end);
  fs.closeSync(fd);
  console.log('HTML',out,fs.statSync(out).size);
}
