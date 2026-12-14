/* GPU side of the local Bristol street walk. WebGL2 only. 16-bit indices,
   reversed depth, view-frustum tests, 5 detail levels, instanced vegetation. */
'use strict';
async function streetRenderer(canvas,h,nav,geometry,pictures,loading){
  const gl=canvas.getContext('webgl2',{alpha:false,antialias:false,depth:true,stencil:false,
      powerPreference:'high-performance',preserveDrawingBuffer:false});
  if(!gl)throw Error('此窗口未提供 WebGL 2。请在开启硬件加速的 Chrome 或 Edge 中打开文件。');
  const source=name=>document.getElementById(name).textContent.trim();
  const common=source('space')+'\n';
  function shader(type,s){
    const sh=gl.createShader(type);
    gl.shaderSource(sh,common+s);
    gl.compileShader(sh);
    if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(sh));
    return sh;
  }
  function program(v,f){
    const prog=gl.createProgram();
    const vs=shader(gl.VERTEX_SHADER,v),fs=shader(gl.FRAGMENT_SHADER,f);
    gl.attachShader(prog,vs);
    gl.attachShader(prog,fs);
    gl.linkProgram(prog);
    if(!gl.getProgramParameter(prog,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(prog));
    gl.deleteShader(vs);gl.deleteShader(fs);
    const u={};
    for(let k=0;k<gl.getProgramParameter(prog,gl.ACTIVE_UNIFORMS);k++){
      const a=gl.getActiveUniform(prog,k);
      u[a.name.replace('[0]','')]=gl.getUniformLocation(prog,a.name);
    }
    return {prog,u};
  }
  const city=program(source('vertex'),source('surface'));
  const finish=program('out vec2 tex; void main(){tex=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(tex*2.-1.,0.,1.);}',source('composite'));
  const aniso=gl.getExtension('EXT_texture_filter_anisotropic');
  const TA=gl.TEXTURE_2D;
  function texture(img,tile=true,bytes=false){
    const t=gl.createTexture();
    gl.bindTexture(TA,t);
    if(bytes)gl.texImage2D(TA,0,gl.R8,h.grid.w,h.grid.h,0,gl.RED,gl.UNSIGNED_BYTE,img);
    else gl.texImage2D(TA,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,img);
    gl.texParameteri(TA,gl.TEXTURE_WRAP_S,tile?gl.REPEAT:gl.CLAMP_TO_EDGE);
    gl.texParameteri(TA,gl.TEXTURE_WRAP_T,tile?gl.REPEAT:gl.CLAMP_TO_EDGE);
    gl.texParameteri(TA,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    gl.texParameteri(TA,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);
    gl.generateMipmap(TA);
    if(aniso&&tile)gl.texParameterf(TA,aniso.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(4,gl.getParameter(aniso.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
    return t;
  }
  const textures={};
  for(const [name,img] of Object.entries(pictures)){
    textures[name]=texture(img,name!=='sky');
    if(name==='sky')gl.texParameteri(TA,gl.TEXTURE_WRAP_S,gl.REPEAT);
    img.close?.();
  }
  textures.tops=texture(nav.skyline,false,true);
  const batches=[];
  const dyn=gl.createBuffer();
  const instData=new Float32Array(12*Math.max(1,...h.instances.map(r=>r.length)));
  gl.bindBuffer(gl.ARRAY_BUFFER,dyn);
  gl.bufferData(gl.ARRAY_BUFFER,instData.byteLength,gl.DYNAMIC_DRAW);
  const lut=new Uint32Array(h.colours.map(([r,g,b,k])=>r|(g<<8)|(b<<16)|(k<<24)));
  let processed=0;
  const scratch=new ArrayBuffer(65536*12);
  const xyz=new Uint16Array(scratch),rgba=new Uint32Array(scratch),interleaved=new Uint8Array(scratch);
  // One immutable geometry buffer per local origin. The limits are chosen so
  // that all elements reference 16-bit indices, including the bank lettering.
  for(const c of h.chunks){
    const [,n,lo,dim,levels,kind,inst,alpha]=c;
    const data=WalkCore.decode(c,geometry);
    for(let j=0;j<n;j++){
      const a=j*6;
      xyz[a]=data[j];xyz[a+1]=data[j+n];xyz[a+2]=data[j+2*n];xyz[a+3]=data[j+4*n];
      rgba[j*3+2]=lut[data[j+3*n]];
    }
    const vao=gl.createVertexArray();
    gl.bindVertexArray(vao);
    const vbo=gl.createBuffer(),ibo=gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER,vbo);
    gl.bufferData(gl.ARRAY_BUFFER,interleaved.subarray(0,12*n),gl.STATIC_DRAW);
    gl.vertexAttribPointer(0,4,gl.UNSIGNED_SHORT,false,12,0);
    gl.vertexAttribPointer(1,4,gl.UNSIGNED_BYTE,false,12,8);
    gl.enableVertexAttribArray(0);gl.enableVertexAttribArray(1);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ibo);
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,data.subarray(5*n),gl.STATIC_DRAW);
    if(inst>=0){
      gl.bindBuffer(gl.ARRAY_BUFFER,dyn);
      for(let j=2;j<=4;j++){
        gl.enableVertexAttribArray(j);
        gl.vertexAttribPointer(j,4,gl.FLOAT,false,48,(j-2)*16);
        gl.vertexAttribDivisor(j,1);
      }
    }
    const centre=lo.map((x,i)=>x+dim[i]*.5);
    const bundle={vao,vbo,ibo,n,lo,dim,sc:dim.map(x=>x/65535),centre,r:.5*Math.hypot(...dim),levels,kind,inst,alpha};
    if(inst>=0)bundle.group=h.instances[inst].map(m=>{
      const c=[0,4,8].map(j=>m[j+3]+centre[0]*m[j]+centre[1]*m[j+1]+centre[2]*m[j+2]);
      const scale=Math.max(...[0,4,8].map(j=>Math.hypot(m[j],m[j+1],m[j+2])));
      return {c,m,r:scale*bundle.r};
    });
    batches.push(bundle);
    processed+=n;
    if(batches.length%200===0)await loading(.45+.47*processed/h.stats.vertices,'提交三维街区');
  }
  gl.bindVertexArray(null);
  if(gl.getError()!==gl.NO_ERROR)throw Error('图形缓冲区初始化失败');
  const frame=gl.createFramebuffer();
  let buffers,width=0,height=0;
  function resize(w,k){
    if(w===width&&height===k)return;
    width=w;height=k;canvas.width=w;canvas.height=k;
    if(buffers)Object.values(buffers).forEach(t=>gl.deleteTexture(t));
    gl.bindFramebuffer(gl.FRAMEBUFFER,frame);
    function attachment(key,format,filter){
      const t=gl.createTexture();
      gl.bindTexture(TA,t);
      gl.texStorage2D(TA,1,format,w,k);
      gl.texParameteri(TA,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
      gl.texParameteri(TA,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
      gl.texParameteri(TA,gl.TEXTURE_MIN_FILTER,filter);
      gl.texParameteri(TA,gl.TEXTURE_MAG_FILTER,filter);
      gl.framebufferTexture2D(gl.FRAMEBUFFER,key,TA,t,0);
      return t;
    }
    buffers={albedo:attachment(gl.COLOR_ATTACHMENT0,gl.RGBA8,gl.LINEAR),
             normalTex:attachment(gl.COLOR_ATTACHMENT1,gl.RGBA8,gl.NEAREST),
             depthTex:attachment(gl.DEPTH_ATTACHMENT,gl.DEPTH_COMPONENT32F,gl.NEAREST)};
    if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE)throw Error('无法创建深度缓冲区');
    gl.bindFramebuffer(gl.FRAMEBUFFER,null);
  }
  const lights=new Float32Array(32),warmth=new Float32Array(24);
  const distSq=(a,b)=>(a[0]-b[0])**2+(a[1]-b[1])**2+(a[2]-b[2])**2;
  let activeLight=[9e5,9e5,9e5];
  function nearLights(pos){
    if(distSq(activeLight,pos)<1)return;
    activeLight=pos.slice();
    const L=h.lights.slice().sort((a,b)=>distSq(a,pos)/(31+a[3])-distSq(b,pos)/(31+b[3]));
    for(let k=0;k<Math.min(8,L.length);k++){
      const [x,y,z,p,r,g,b]=L[k];
      lights.set([x,y,z,p*.0063],4*k);warmth.set([r/255,g/290,b/320],3*k);
    }
  }
  function draw(camera,quality,w,k,wetness=1,quick=false){
    resize(w,k);
    const {pos,yaw,pitch,fov,shift}=camera;
    const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);
    const view=[cy,-sy,0,-sy*sp,-cy*sp,cp,sy*cp,cy*cp,sp];
    const ex=Math.tan(fov*.5),ey=ex*k/w,dy=2*shift*w/k;
    const side=Math.hypot(1,ex),heightScale=Math.hypot(1,ey*(1+Math.abs(dy)));
    function projection(program,textures){
      const a=program.u;
      gl.useProgram(program.prog);
      gl.uniform3fv(a.eye,pos);gl.uniform2f(a.extent,ex,ey);
      gl.uniform2f(a.frameSize,w,k);
      gl.uniformMatrix3fv(a.view,false,view);
      gl.uniform1f(a.lensShift,dy);
      gl.uniform1f(a.rain,wetness);gl.uniform1i(a.quality,quality);
      let j=0;
      for(const [name,texture] of Object.entries(textures)){
        gl.activeTexture(gl.TEXTURE0+j);gl.bindTexture(TA,texture);
        gl.uniform1i(a[name],j++);
      }
    }
    function dist(c,r){
      const x=c[0]-pos[0],y=c[1]-pos[1],z=c[2]-pos[2];
      const s=x*sy+y*cy;
      const d=s*cp+z*sp;
      if(d+r<.052||Math.abs(x*cy-y*sy)>d*ex+r*side||Math.abs(z*cp-s*sp-d*ey*dy)>d*ey+r*heightScale)return Infinity;
      return Math.max(0,Math.sqrt(x*x+y*y+z*z)-r);
    }
    const detail=(quality===0?.63:quality===1?1:1.54)*Math.min(2.5,Math.max(.74,.873/ex))*(quick?.735:1);
    const radius=[1130,1460,477,486,175,292,695,194,1460,529,2580,590,2048];
    const distant=Math.max(.84,Math.min(1.63,detail));
    function tier(m,d){
      if(d>radius[m.kind]*distant+Math.max(0,pos[2]-58))return -1;
      if(m.kind===7)return d<(quality===0?31:57)*detail?4:-1;
      const t=d/detail;
      if(m.kind===12)return t<61?4:t<141?3:t<619?2:1;
      if(m.kind===9&&m.inst>=0){
        if(m.inst>=6&&t>98.)return -1;
        return t<11?4:t<27?2:t<49?1:0;
      }
      if(m.kind===4||m.kind===5)return t<18?4:t<47?3:t<98?2:1;
      return t<18?4:t<46?3:t<115?2:t<248?1:0;
    }
    const opaque=[],translucent=[];
    for(const m of batches){
      const list=m.alpha?translucent:opaque;
      if(m.inst<0){
        const d=dist(m.centre,m.r),q=tier(m,d);
        if(q>=0&&m.levels[q])list.push({m,d,q});
      }else{
        const groups=[[],[],[],[],[]];
        let near=Infinity;
        for(const row of m.group){
          const d=dist(row.c,row.r),q=tier(m,d);
          if(q>=0&&m.levels[q]){groups[q].push(row.m);near=Math.min(near,d)}
        }
        for(let q=0;q<5;q++)if(groups[q].length)list.push({m,d:near,q,rows:groups[q]});
      }
    }
    const a=city.u;
    let triangles=0;
    function submit(item){
      const {m,q,rows}=item,count=m.levels[q]*3;
      gl.bindVertexArray(m.vao);
      gl.uniform3fv(a.lo,m.lo);
      gl.uniform3fv(a.scaleXYZ,m.sc);
      gl.uniform1i(a.repeatMesh,rows?1:0);
      if(rows){
        for(let i=0;i<rows.length;i++)instData.set(rows[i],12*i);
        gl.bindBuffer(gl.ARRAY_BUFFER,dyn);
        gl.bufferSubData(gl.ARRAY_BUFFER,0,instData,0,12*rows.length);
        gl.drawElementsInstanced(gl.TRIANGLES,count,gl.UNSIGNED_SHORT,0,rows.length);
        triangles+=count/3*rows.length;
      }else{
        gl.drawElements(gl.TRIANGLES,count,gl.UNSIGNED_SHORT,0);
        triangles+=count/3;
      }
    }
    gl.viewport(0,0,w,k);
    gl.bindFramebuffer(gl.FRAMEBUFFER,frame);
    gl.drawBuffers([gl.COLOR_ATTACHMENT0,gl.COLOR_ATTACHMENT1]);
    gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.GREATER);gl.depthMask(true);gl.clearDepth(0);
    gl.disable(gl.BLEND);
    gl.clearColor(.72,.77,.819,0);
    gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    projection(city,textures);
    gl.uniform4f(a.grid,h.grid.x0,h.grid.y0,h.grid.res/h.grid.w,h.grid.res/h.grid.h);
    nearLights(pos);
    gl.uniform4fv(a.bulbs,lights);gl.uniform3fv(a.warmth,warmth);
    gl.uniform1i(a.transparentPass,0);
    opaque.sort((a,b)=>a.d-b.d);
    opaque.forEach(submit);
    gl.drawBuffers([gl.COLOR_ATTACHMENT0,gl.NONE]);
    gl.uniform1i(a.transparentPass,1);
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
    gl.depthMask(false);
    translucent.sort((a,b)=>b.d-a.d).forEach(submit);
    gl.bindVertexArray(null);
    gl.bindFramebuffer(gl.FRAMEBUFFER,null);
    gl.disable(gl.BLEND);gl.disable(gl.DEPTH_TEST);
    projection(finish,{sky:textures.sky,...buffers});
    gl.drawArrays(gl.TRIANGLES,0,3);
    return {triangles,batches:opaque.length+translucent.length};
  }
  return {draw,check:()=>gl.getError(),limit:Math.min(gl.getParameter(gl.MAX_TEXTURE_SIZE),gl.getParameter(gl.MAX_RENDERBUFFER_SIZE))};
}
