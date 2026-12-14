/* Single-file offline viewer. Mesh, materials, heights, optics, and stills
   come from the saved project. No requests, telemetry or external library. */
'use strict';
(()=>{
const el=id=>document.getElementById(id);
const $$=query=>[...document.querySelectorAll(query)];
const hud=el('hud'),canvas=el('street'),plate=el('plate'),help=el('manual');
const clamp=(n,a,b)=>Math.max(a,Math.min(n,b));
const nextFrame=()=>new Promise(r=>requestAnimationFrame(r));
const deg=Math.PI/180;
let info,nav,engine,busy=true,currentID=1,openFrame=null,raf=0;
const images=new Map([[31,el('cover')]]);
for(const node of $$('[data-still]'))images.set(+node.dataset.still,node);
const frames=[...images.keys()].sort((a,b)=>a-b);
const clean=name=>name.replace(/^\d+\s+/,'').replace(/^[A-Z]\s*\/\s*/,'').replace(/\s+/g,' ').trim();
function renderPlate(id){
  if(!frames.length)return;
  if(!images.has(id)){
    const cur=info?.cameras.find(v=>v[0]===id)?.[2];
    const dist=n=>{const p=info?.cameras.find(c=>c[0]===n)?.[2];return cur&&p?Math.hypot(...p.map((q,i)=>q-cur[i])):n};
    id=frames.slice().sort((a,b)=>dist(a)-dist(b))[0];
  }
  openFrame=id;
  const entry=images.get(id),cam=info?.cameras.find(c=>c[0]===id);
  el('still').src=entry.tagName==='IMG'?entry.src:'data:image/jpeg;base64,'+entry.textContent;
  el('plateTitle').textContent=String(id).padStart(2,'0')+'　'+(cam?clean(cam[1]):'Bristol');
  el('plateCount').textContent=(frames.indexOf(id)+1)+'　/　'+frames.length;
  el('plateBack').textContent=busy?'返回':'返回漫游';
  plate.hidden=false;
}
function nextPlate(d){renderPlate(frames[(frames.indexOf(openFrame)+frames.length+d)%frames.length])}
function closePlate(){plate.hidden=true;openFrame=null;el('still').removeAttribute('src');if(!busy){canvas.focus();redraw()}}
el('plateBack').onclick=closePlate;
el('prev').onclick=()=>nextPlate(-1);el('next').onclick=()=>nextPlate(1);
el('again').onclick=()=>renderPlate(1);
function failed(error){
  busy=true;
  console.error(error);
  hud.hidden=true;el('intro').hidden=false;el('again').hidden=false;
  el('state').textContent=String(error?.message||error);
}
window.addEventListener('error',e=>failed(e.error||e.message));
canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();failed('显存连接已中断。请刷新窗口，或先浏览已保存的渲染。')});
canvas.addEventListener('webglcontextrestored',()=>location.reload());
async function loading(amount,label){
  el('fill').style.width=(amount*100)+'%';
  el('state').textContent=label+'　 ·　 '+Math.round(amount*100)+'%';
  await nextFrame();
}
function un64(s){
  if(Uint8Array.fromBase64)return Uint8Array.fromBase64(s);
  const data=atob(s),dst=new Uint8Array(data.length);
  for(let i=0;i<data.length;i++)dst[i]=data.charCodeAt(i);
  return dst;
}
async function payload(key){
  const parts=[];
  for(const node of $$('[data-source="'+key+'"]')){
    parts.push(un64(node.textContent));node.remove();
    if(parts.length%11===0)await nextFrame();
  }
  const stream=new Blob(parts).stream().pipeThrough(new DecompressionStream('gzip'));
  parts.length=0;
  return new Uint8Array(await new Response(stream).arrayBuffer());
}
async function pack(){
  await loading(.04,'读取工程和镜头');
  if(!window.DecompressionStream)throw Error('请使用支持 gzip 解码的新版 Chrome、Edge、Safari 或 Firefox。');
  info=JSON.parse(new TextDecoder().decode(await payload('scene')));
  if(!canvas.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance'}))
    throw Error('此窗口未提供 WebGL 2。可打开离线渲染，或使用开启硬件加速的 Chrome 或 Edge。');
  const pictures={};
  await Promise.all($$('[data-texture]').map(async node=>{
    const data=new Blob([un64(node.textContent)],{type:'image/jpeg'});
    pictures[node.dataset.texture]=await createImageBitmap(data);
    node.remove();
  }));
  await loading(.13,'读取道路坡度和碰撞范围');
  nav=WalkCore.navGrid(info.grid,await payload('nav'));
  await loading(.27,'展开 '+(info.stats.triangles/10000).toFixed(1)+' 万个三角形');
  let geometry=await payload('city');
  if(geometry.byteLength!==info.bytes)throw Error('几何字节数不符，文件可能不完整。');
  await loading(.43,'准备材质与光线');
  engine=await streetRenderer(canvas,info,nav,geometry,pictures,loading);
  geometry=null;
  await loading(.95,'建立本地街道索引');
  ready();
}
const keys=new Set();
const cam={pos:[0,0,0],yaw:0,pitch:0,fov:70*deg,shift:0};
let foot=null,player=false,tour=0,direction=1,station=0,drag=null,wetness=1;
let dirty=true,since=0,stamp=0,previous=0,fps=0,framesSeen=0,total=0,moving=false,quality=1;
let toastTime=0,ease=false,stats=null,overviewMap=null,groundMap=null,keyboard=false;
const height=1.68;
let campus=false,extent=580,resumeStreet=0;
function setLine(on){
  on=!!(on&&info.campus);
  if(on&&!campus)resumeStreet=station;
  campus=on;extent=campus?info.extent:580;
  el('changeLine').textContent=on?'主街 ↔':'校园阶梯 ↔';
  el('lineTitle').textContent=on?'Park Row　—　Woodland Road':'College Green　—　Wills Memorial Building';
  el('mainLine').hidden=on;el('campusLine').hidden=!on;
  el('track').max=extent;
}
function switchLine(){
  if(!info.campus)return;
  setLine(!campus);
  jump(campus?0:resumeStreet);
  if(campus)say('校园阶梯　 ·　 空格开始　 ·　 B 反向　 ·　 N 返回主街');
  canvas.focus();
}
function onCampus(pos){
  if(!info.campus)return false;
  const j=WalkCore.nearest(info.campus,...pos);
  const a=info.campus[j];
  return Math.hypot(a[0]-pos[0],a[1]-pos[1])<17;
}
const getPoint=k=>campus?WalkCore.routeAt(info.campus,k*(info.campus.length-1)/extent):WalkCore.routeAt(info.road,k);
const getIndex=()=>campus?WalkCore.nearest(info.campus,...cam.pos)*extent/(info.campus.length-1):WalkCore.nearest(info.road,cam.pos[0],cam.pos[1]);
function say(s,duration=3800){
  clearTimeout(toastTime);el('tip').textContent=s;el('tip').hidden=false;
  toastTime=setTimeout(()=>{el('tip').hidden=true},duration);
}
function closePanels(){
  el('places').hidden=true;el('overview').hidden=true;
  if(help.open)help.close();
  if(el('search')===document.activeElement)canvas.focus();
}
function redraw(active=false){
  dirty=true;
  if(active)since=performance.now();
  if(!raf&&!busy)raf=requestAnimationFrame(tick);
}
function toggleControls(){
  hud.hidden=!hud.hidden;el('reveal').hidden=!hud.hidden;
}
function setFoot(f){
  foot=f;
  el('walk').classList.toggle('on',!!f);el('fly').classList.toggle('on',!f);
}
function land(){
  const [x,y,z]=cam.pos;
  const drop=Math.abs(z-height-nav.at(x,y,false));
  const high=!Number.isFinite(drop)||drop>3;
  const p=(high&&nav.spawn(x,y,13,.617))||nav.spawn(x,y,9);
  if(!p){
    say('当前在步行范围外，已回到最近的街道位置。');
    return jump(getIndex());
  }
  setFoot(p);
  cam.pos=[p[0],p[1],p[2]+height];ease=false;
  if(high){
    // On returning from a roof view, restore a human field of view and
    // prefer a clear direction, so the first frame is not grass or a wall.
    cam.fov=74*deg;cam.pitch=.107;
    let best=-Infinity,look=cam.yaw;
    for(let j=-8;j<8;j++){
      const yaw=cam.yaw+j*Math.PI/8;
      let score=0;
      for(const theta of [yaw-.26,yaw,yaw+.26]){
        for(let d=.25;d<=4.75;d+=.25){
          if(!isFinite(nav.stand(p[0]+d*Math.sin(theta),p[1]+d*Math.cos(theta),.1)))break;
          score+=.25;
        }
      }
      score-=Math.abs(j)*.517;
      if(score>best){look=yaw;best=score}
    }
    cam.yaw=look;
  }
  station=tour=getIndex();
}
function stop(){
  player=false;el('play').classList.remove('on');el('play').innerHTML='<span>▶</span>漫步';
}
function survey(i){
  stop();closePanels();
  const row=info.cameras.find(v=>v[0]===i);
  if(!row)return;
  setLine(i>=101&&i<=107);
  currentID=i;
  const [,name,p,d,lens,shift]=row;
  cam.pos=p.slice();cam.fov=2*Math.atan(18/lens);cam.shift=shift;
  cam.yaw=Math.atan2(d[0],d[1]);cam.pitch=Math.asin(clamp(d[2],-1,1));
  const floor=nav.stand(p[0],p[1]);
  setFoot(isFinite(floor)&&Math.abs(p[2]-floor-height)<.694?[p[0],p[1],floor]:null);
  ease=false;
  station=getIndex();tour=station;
  const a=getPoint(station-3),b=getPoint(station+3);
  direction=(b[0]-a[0])*d[0]+(b[1]-a[1])*d[1]>=0?1:-1;
  redraw();canvas.focus({preventScroll:true});
}
function heading(index,sign){
  if(campus){
    const a=getPoint(index-.82*sign),b=getPoint(index+3.13*sign);
    const c=getPoint(index+1.87*sign),d=getPoint(index-.7*sign);
    const y=Math.atan2(b[0]-a[0],b[1]-a[1]);
    const slope=Math.atan2(c[2]-d[2],Math.hypot(c[0]-d[0],c[1]-d[1]));
    return [y,.055+slope*(slope<0?.89:.594)];
  }
  const a=getPoint(index-2*sign),b=getPoint(index+10*sign);
  let yaw=Math.atan2(b[0]-a[0],b[1]-a[1]);
  let pitch=Math.atan2(b[2]-a[2],Math.hypot(b[1]-a[1],b[0]-a[0]))+.084;
  if(sign>0&&index>436){
    // Same tower target as the Blender traverse. Blend across the short arc
    // at north, rather than interpolating the discontinuity at ±PI.
    const [x,y,z]=getPoint(index),dx=-413.26-x,dy=186.84-y;
    let t=clamp((index-436)/103,0,1);t=t*t*(3-2*t);
    yaw+=bearing(Math.atan2(dx,dy)-yaw)*t;
    pitch+=(Math.atan2(69.78-z-height,Math.hypot(dx,dy))-pitch)*t;
  }
  return [yaw,pitch];
}
function jump(index,s=1){
  stop();closePanels();
  tour=station=clamp(index,0,extent);
  direction=station<=.01?1:station>=extent-.01?(campus?-1:1):s;
  const p=getPoint(station);
  setFoot(nav.spawn(p[0],p[1])||p);
  cam.pos=[foot[0],foot[1],foot[2]+height];
  [cam.yaw,cam.pitch]=heading(station,direction);
  cam.fov=campus?84*deg:(72+35*clamp((station-499)/78,0,1))*deg;cam.shift=0;currentID=0;ease=false;
  redraw();
}
function play(){
  if(player){stop();redraw();return}
  const restore=station;
  if(!foot||Math.hypot(cam.pos[0]-getPoint(station)[0],cam.pos[1]-getPoint(station)[1])>.32)jump(restore,direction);
  tour=station;
  if(tour<.1)direction=1;if(tour>extent-.1)direction=-1;
  player=true;currentID=0;cam.shift=0;
  cam.fov=clamp(cam.fov,53*deg,84*deg);
  [cam.yaw,cam.pitch]=heading(tour,direction);
  el('play').classList.add('on');el('play').innerHTML='<span>Ⅱ</span>暂停';
  ease=true;redraw(true);canvas.focus();
}
function reverse(){
  direction*=-1;cam.yaw+=Math.PI;cam.pitch=-cam.pitch*.5;
  cam.shift=0;currentID=0;
  if(player||station===extent&&foot)[cam.yaw,cam.pitch]=heading(station,direction);
  redraw();
}
function switchMode(walker){
  stop();
  if(walker)land();else setFoot(null);
  cam.shift=0;currentID=0;redraw();canvas.focus();
}
function bearing(p){return Math.atan2(Math.sin(p),Math.cos(p))}
function advance(dt){
  const key=k=>keys.has(k)?1:0;
  const f=key('KeyW')-key('KeyS'),s=key('KeyD')-key('KeyA'),e=key('KeyE')-key('KeyQ');
  const yaw=key('ArrowRight')-key('ArrowLeft'),pitch=key('ArrowUp')-key('ArrowDown');
  const fast=key('ShiftLeft')||key('ShiftRight');
  let actual=false;
  if(f||s||e||yaw||pitch){
    stop();actual=true;currentID=0;cam.shift=0;
    cam.yaw+=yaw*dt*1.28*cam.fov;cam.pitch=clamp(cam.pitch+pitch*dt*cam.fov,-1.551,1.551);
    if(e&&foot)setFoot(null);
    if(f||s||e){
      const speed=(foot?fast?4.91:1.72:fast?24:4.76)*dt/Math.max(1,Math.hypot(f,s,e));
      const along=f*(foot?1:Math.cos(cam.pitch)),sy=Math.sin(cam.yaw),cy=Math.cos(cam.yaw);
      const x=(sy*along+cy*s)*speed,y=(cy*along-sy*s)*speed;
      if(foot)nav.move(foot,x,y);
      else{
        cam.pos[0]=clamp(cam.pos[0]+x,-842,346);cam.pos[1]=clamp(cam.pos[1]+y,-485,483);
        cam.pos[2]=clamp(cam.pos[2]+(e+f*Math.sin(cam.pitch))*speed,3,422);
      }
      ease=true;
    }
  }
  if(player&&foot){
    const t=clamp(tour+dt*(campus?(fast?3.51:1.393):(fast?5.92:2.694))*direction,0,extent);
    const a=getPoint(t);
    nav.move(foot,a[0]-foot[0],a[1]-foot[1]);
    if(Math.hypot(foot[0]-a[0],foot[1]-a[1])>.17){
      stop();say('前方有障碍，切换步行绕行。');
    }else{
      station=tour=t;
      const [u,v]=heading(tour,direction),weight=1-Math.exp(-dt*(campus?5.13:4.11));
      cam.yaw+=bearing(u-cam.yaw)*weight;cam.pitch+=(v-cam.pitch)*weight;
      if(t>480&&direction>0)cam.fov+=((72+35*clamp((t-499)/78,0,1))*deg-cam.fov)*weight;
      if((t>=extent&&direction>0)||(t<=0&&direction<0)){stop();say('已到达路线端点，可转身或继续自由移动。')}
    }
    actual=true;
  }
  if(foot&&ease){
    cam.pos[0]=foot[0];cam.pos[1]=foot[1];
    const dz=foot[2]+height-cam.pos[2];
    cam.pos[2]+=dz*(1-Math.exp(-dt*15.3));
    if(Math.abs(dz)>.001)actual=true;else cam.pos[2]=foot[2]+height;
  }
  if(!player&&actual)station=getIndex();
  return actual;
}
function makeMap(){
  // Draw the actual model height field north-up. No external map tiles.
  const tile=document.createElement('canvas'),g=nav.full;
  tile.width=g.w/2;tile.height=g.h/2;
  const ctx=tile.getContext('2d'),img=ctx.createImageData(tile.width,tile.height);
  for(let y=0;y<tile.height;y++){
    for(let x=0;x<tile.width;x++){
      const i=2*x+(g.h-1-2*y)*g.w;
      const A=nav.floor[i],d=A===WalkCore.invalid?(nav.skyline[i]===0?0:12):Math.max(0,nav.skyline[i]*.5-A*.01);
      const occupied=nav.occupancy[i]!==0;
      const b=4*(x+y*tile.width);
      const high=d>2?Math.min(106,34+d*2.2):occupied?26:0;
      img.data[b]=19+high*.969;img.data[b+1]=33+high*1.094;img.data[b+2]=37+high*1.084;img.data[b+3]=255;
    }
  }
  ctx.putImageData(img,0,0);groundMap=tile;
}
function paintMap(elm,big=false){
  const ctx=elm.getContext('2d'),g=nav.full;
  const w=elm.width,mid=w*.5;
  const width=big?554:118,px=w/width;
  const x=big?-191:cam.pos[0],y=big?-49:cam.pos[1];
  const point=(a,b)=>[mid+(a-x)*px,mid-(b-y)*px];
  ctx.fillStyle='#132225';ctx.fillRect(0,0,w,w);
  const [a,b]=point(g.x0,g.y0+g.h/g.res);
  ctx.drawImage(groundMap,a,b,g.w/g.res*px,g.h/g.res*px);
  ctx.lineWidth=big?6:5;ctx.lineJoin='round';ctx.strokeStyle='#f3c080';ctx.beginPath();
  for(let j=0;j<info.road.length;j+=2){
    const q=info.road[j],xy=point(...q);if(!j)ctx.moveTo(...xy);else ctx.lineTo(...xy);
  }
  ctx.stroke();
  if(info.campus){
    ctx.strokeStyle='#7fe8df';ctx.lineWidth=big?5:4;ctx.beginPath();
    info.campus.forEach((p,j)=>{if(j%6)return;const xy=point(...p);if(j)ctx.lineTo(...xy);else ctx.moveTo(...xy)});
    ctx.stroke();
    if(big){
      const [u,v]=point(...info.campus.at(-1));ctx.lineWidth=6;ctx.strokeStyle='#10191c';
      ctx.font='23px Georgia';ctx.fillStyle='#9ce7e2';
      ctx.strokeText('Woodland Rd',u+9,v+7);ctx.fillText('Woodland Rd',u+9,v+7);
    }
  }
  if(big){
    ctx.font='25px Georgia';ctx.lineWidth=8;ctx.strokeStyle='#10191c';ctx.fillStyle='#fff6e2';
    for(const [at,label,dx,dy] of [[16,'Canons Road',-29,42],[101,'College Green',-158,-34],[219,'Park Street',18,31],[350,'Folk House',24,9],[378,'Great George St',41,-22],[491,'The Avenue',-173,-38],[579,'Wills Memorial',-72,-59]]){
      const [x,y]=point(...info.road[at]);
      ctx.beginPath();ctx.arc(x,y,7,0,Math.PI*2);ctx.fill();
      ctx.strokeText(label,x+dx,y+dy);ctx.fillText(label,x+dx,y+dy);
    }
  }
  ctx.font=(big?'25':'21')+'px Consolas';ctx.fillStyle='#fff7e6';ctx.textAlign='center';
  ctx.fillText('N',mid,31);ctx.textAlign='start';
  ctx.save();ctx.translate(...point(...cam.pos));ctx.rotate(cam.yaw);
  ctx.fillStyle='#fff1c738';ctx.beginPath();ctx.moveTo(0,0);
  ctx.arc(0,0,big?64:87,-Math.PI*.5-cam.fov/2,-Math.PI*.5+cam.fov/2);ctx.closePath();ctx.fill();
  ctx.fillStyle='#fff1d4';ctx.strokeStyle='#182325';ctx.lineWidth=4;
  ctx.beginPath();ctx.moveTo(0,-21);ctx.lineTo(14,16);ctx.lineTo(0,10);ctx.lineTo(-14,16);ctx.closePath();ctx.stroke();ctx.fill();ctx.restore();
}
function drawHud(){
  if(hud.hidden)return;
  const frame=info.cameras.find(c=>c[0]===currentID);
  const title=frame?clean(frame[1]):campus?(station<8?'Park Row':station<26?'University Gate':station<68?'Woodland steps':station<81?'Merchant Venturers Building':'Woodland Road'):station<199?'College Green':station>541?'Wills Memorial Building':station>464?'Upper Park Street':station>228?'Park Street':'Park Street Viaduct';
  el('title').textContent=title;
  const focal=Math.round(18/Math.tan(cam.fov/2));
  el('caption').textContent=(currentID?'№ '+String(currentID).padStart(2,'0')+'　/　':'')+focal+' mm　 ·　 '+cam.pos[2].toFixed(1)+' m AOD　 ·　 '+String((Math.round(cam.yaw/deg)+36000)%360).padStart(3,'0')+'°';
  el('track').value=station;
  el('metres').textContent=Math.round(station)+' / '+Math.round(extent)+' m';
  const show=fps>0&&moving;
  el('metrics').textContent=show?Math.round(fps)+' FPS　·　'+Math.round(stats.triangles/1000)+'k':canvas.width+' × '+canvas.height;
  paintMap(el('radar'));if(!el('overview').hidden)paintMap(el('atlas'),true);
}
function tick(t){
  raf=0;if(busy||!plate.hidden||help.open||document.hidden)return;
  const dt=clamp((t-previous)/1000||.016,.001,.098);previous=t;
  const actual=advance(dt);
  if(actual)since=t;
  moving=actual||drag!==null||t-since<256;
  if(dirty||moving||stamp){
    const aspect=innerWidth/Math.max(1,innerHeight);
    const maxWidth=(moving?[880,1440,1872]:[1192,1900,3072])[quality];
    const target=Math.min(engine.limit,maxWidth,Math.round(innerWidth*Math.max(1,devicePixelRatio)*(moving?[.71,.9,1][quality]:[1,1.239,1.697][quality])));
    const w=Math.min(Math.max(1,target),Math.round(engine.limit*aspect)),h=Math.max(1,Math.round(w/aspect));
    stats=engine.draw(cam,quality,w,h,wetness,moving);
    if(!framesSeen){
      const glErr=engine.check();
      if(glErr)throw Error('WebGL 绘制异常 '+glErr);
    }
    if(moving){
      total+=dt;framesSeen++;
      if(total>.59){fps=framesSeen/total;total=0;framesSeen=0}
    }else{framesSeen=-1;total=0}
    drawHud();dirty=false;stamp=moving?t:0;
  }
  if(moving||keys.size>0||player)raf=requestAnimationFrame(tick);
}
function overview(){
  const q=el('overview');q.hidden=!q.hidden;
  el('places').hidden=true;
  if(!q.hidden)paintMap(el('atlas'),true);
}
function menu(){
  const box=el('menu'),query=el('search').value.trim().toLowerCase();
  box.replaceChildren();
  for(const [id,name,p,_,focal] of info.cameras){
    if(query&&!(Number(query)===id||name.toLowerCase().includes(query)))continue;
    const b=document.createElement('button');b.setAttribute('aria-current',currentID===id?'true':'false');
    const nr=document.createElement('b');nr.textContent=String(id).padStart(2,'0');
    const span=document.createElement('span');span.textContent=clean(name);
    const label=document.createElement('small');label.textContent=Math.round(focal)+' mm';
    b.append(nr,span,label);b.onclick=()=>survey(id);box.appendChild(b);
  }
  if(!box.children.length)box.textContent='没有找到机位';
}
function places(){
  const places=el('places');places.hidden=!places.hidden;
  el('overview').hidden=true;
  if(!places.hidden){
    el('search').value='';menu();el('search').focus();
    el('menu').querySelector('[aria-current="true"]')?.scrollIntoView({block:'center'});
  }else canvas.focus();
}
function openGallery(){
  stop();keys.clear();drag=null;closePanels();renderPlate(currentID);
}
function capture(){
  const w=Math.min(2880,engine.limit,Math.max(canvas.width,Math.round(innerWidth*1.54))),h=Math.min(engine.limit,Math.round(w*innerHeight/innerWidth));
  engine.draw(cam,2,w,h,wetness);
  canvas.toBlob(blob=>{
    if(!blob){say('当前窗口无法导出图片。');return}
    const a=document.createElement('a'),url=URL.createObjectURL(blob);
    a.href=url;a.download='Bristol-'+info.src+'-'+(currentID||Math.round(station)+'m')+'.png';
    document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),30000);
  },'image/png');redraw();
}
async function full(){
  try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen()}
  catch{say('当前窗口不支持网页全屏，可尝试按 F11。')}
}
function helpMe(){stop();keys.clear();closePanels();help.showModal()}
function toggleWet(){
  wetness=wetness===1?.27:wetness===.27?0:1;
  el('wet').textContent=wetness===1?'雨后':wetness===0?'干燥':'微湿';redraw();
}
function ready(){
  makeMap();busy=false;
  el('intro').hidden=true;hud.hidden=false;
  el('camera').onclick=places;el('walk').onclick=()=>switchMode(true);el('fly').onclick=()=>switchMode(false);
  el('play').onclick=play;el('reverse').onclick=reverse;el('map').onclick=overview;
  el('help').onclick=helpMe;help.querySelector('.close').onclick=()=>help.close();
  help.onclose=()=>{redraw();canvas.focus()};
  el('gallery').onclick=openGallery;el('full').onclick=full;
  el('hide').onclick=el('reveal').onclick=()=>{toggleControls();redraw()};
  el('wet').onclick=toggleWet;
  el('snap').onclick=capture;
  el('quality').onchange=()=>{quality=+el('quality').value;canvas.focus();redraw()};
  el('changeLine').hidden=!info.campus;el('changeLine').onclick=switchLine;
  el('track').oninput=e=>{jump(+e.target.value,direction);redraw(true)};
  el('search').oninput=menu;
  el('search').onkeydown=e=>{if(e.key==='Enter'){e.stopPropagation();el('menu').querySelector('button')?.click()}};
  for(const b of $$('[data-stop]'))b.onclick=()=>jump(+b.dataset.stop);
  for(const b of $$('[data-key]')){
    b.onpointerdown=e=>{b.setPointerCapture(e.pointerId);keys.add(b.dataset.key);redraw(true)};
    b.onlostpointercapture=()=>keys.delete(b.dataset.key);
  }
  el('atlas').onclick=e=>{
    const r=e.currentTarget.getBoundingClientRect();
    const x=-191+((e.clientX-r.left)/r.width-.5)*554,y=-49-((e.clientY-r.top)/r.height-.5)*554;
    const p=nav.spawn(x,y,9);
    if(!p){say('此处没有可站立的地面，请点击街道或空地。');return}
    stop();closePanels();setLine(onCampus(p));setFoot(p);currentID=0;
    cam.pos=[p[0],p[1],p[2]+height];station=getIndex();cam.pitch=.075;cam.fov=72*deg;cam.shift=0;
    ease=false;canvas.focus();redraw();
  };
  canvas.onpointerdown=e=>{
    if(e.button!==0)return;
    canvas.focus();closePanels();canvas.setPointerCapture(e.pointerId);
    drag={x:e.clientX,y:e.clientY,id:e.pointerId};
  };
  canvas.onlostpointercapture=()=>{drag=null;redraw(true)};
  canvas.onpointermove=e=>{
    if(!drag||drag.id!==e.pointerId)return;
    const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
    if(!dx&&!dy)return;
    stop();currentID=0;
    drag.x=e.clientX;drag.y=e.clientY;
    const sens=cam.fov*1.367/Math.max(400,innerWidth);
    cam.yaw-=dx*sens;cam.pitch=clamp(cam.pitch+dy*sens,-1.551,1.551);redraw(true);
  };
  canvas.addEventListener('wheel',e=>{
    e.preventDefault();
    cam.fov=clamp(cam.fov*Math.exp(.00106*clamp(e.deltaY,-210,210)),11*deg,108*deg);
    redraw(true);
  },{passive:false});
  addEventListener('resize',()=>redraw(true));
  addEventListener('blur',()=>{keys.clear();drag=null});
  document.addEventListener('visibilitychange',()=>{keys.clear();previous=performance.now();redraw()});
  survey(1);
  say('拖动画面环视　 ·　 WASD 移动　 ·　 G 飞行　 ·　 空格漫步　 ·　 ? 操作说明',8400);
}
const controlKeys=['KeyW','KeyS','KeyA','KeyD','KeyQ','KeyE','ArrowUp','ArrowDown','ArrowLeft','ArrowRight','ShiftLeft','ShiftRight'];
window.addEventListener('keydown',e=>{
  if(e.metaKey||e.ctrlKey||e.altKey)return;
  const k=e.code;
  if(!plate.hidden){
    if(k==='Escape'||k==='KeyR')closePlate();
    else if(k==='ArrowLeft')nextPlate(-1);else if(k==='ArrowRight')nextPlate(1);
    return;
  }
  if(busy||help.open)return;
  if(k==='Escape'){
    closePanels();stop();
    if(hud.hidden)toggleControls();
    redraw();return;
  }
  if(e.target===el('search'))return;
  if(e.target.tagName==='SELECT'&&k.startsWith('Arrow'))return;
  if(controlKeys.includes(k)){
    e.preventDefault();keys.add(k);redraw(true);return;
  }
  if(e.repeat)return;
  const action={Space:play,KeyB:reverse,KeyG:()=>switchMode(!foot),KeyM:overview,
    KeyC:places,KeyH:()=>{toggleControls();redraw()},KeyF:full,Slash:helpMe,KeyP:capture,
    KeyR:openGallery,KeyN:switchLine,Home:()=>jump(0),End:()=>jump(extent),
    BracketLeft:()=>survey(currentID>1?currentID-1:info.cameras.length),
    BracketRight:()=>survey(currentID%info.cameras.length+1)};
  if(action[k]){e.preventDefault();action[k]()}
});
window.addEventListener('keyup',e=>keys.delete(e.code));
pack().catch(failed);
})();
