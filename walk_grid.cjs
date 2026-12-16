/* Rasterise the saved triangulation in local metres. No browser or renderer
   needed. Occupancy is evaluated above the local floor, so roofs & awnings
   do not seal an open passage. The coarse height map also shadows the view. */
'use strict';
const {decode,invalid}=require('./walk_core.js');
module.exports=function buildGrid(h,bytes){
  // Delta decoding is destructive. Decode the shared mesh stream once,
  // then project it onto each level using independent solid-height bands.
  for(const c of h.chunks)if(c[5]!==7&&c[5]!==8)decode(c,bytes);
  const g=h.grid=h.district?{w:5856,h:6192,x0:-752,y0:-390,res:6}
                         :{w:4032,h:4032,x0:-560,y0:-390,res:6};
  const base=raster(h,bytes,g);
  if(!h.bridge)return base;
  // A 72 m tile around Park Street bridge. The public space over Frog
  // Lane and the passage under it share XY but have independent blockers.
  g.fine={w:1728,h:1728,x0:-215,y0:-156,res:24};
  g.low={...g.fine};
  return Buffer.concat([base,raster(h,bytes,g.fine),raster(h,bytes,g.low,true)]);
};
function raster(h,bytes,g,lower=false){
  const {w,h:H,x0,y0,res}=g, n=w*H;
  const floor=new Int16Array(n).fill(invalid),occ=new Uint16Array(n),sky=new Uint8Array(n);
  let ground=false,solid=false,tree=false;
  // Quantised heights in cm. Projected points are in continuous grid units.
  function plot(i,z){
    if(ground&&z>floor[i])floor[i]=Math.round(z);
    const height=Math.min(255,Math.round(z*.02));
    if(height>sky[i])sky[i]=height;
  }
  // The projected interior of a vertical edge may have zero area. Sample all
  // three edges independently with a step of at most 0.64 cells and 68 cm.
  function edge(x,y,z,X,Y,Z){
    let dx=X-x,dy=Y-y,dz=Z-z;
    let steps=Math.ceil(Math.max(Math.abs(dx)*4.1,Math.abs(dy)*4.1,Math.abs(dz)/68));
    steps=Math.min(steps,2048);
    if(!steps)return;
    dx/=steps;dy/=steps;dz/=steps;
    for(let i=0;i<steps;i++,x+=dx,y+=dy,z+=dz){
      if(x>=0&&y>=0&&x<w&&y<H){
        const j=(x|0)+(y|0)*w;
        plot(j,z);
        const dz=z-floor[j];
        if(dz>22&&dz<182)occ[j]|=1<<((x*4&3)+4*(y*4&3));
      }
    }
  }
  // For a tall, vertical triangle the XY projection and much of the wall's
  // foot vanish between pixels. Sweep along the longest projected axis,
  // intersecting the triangle interior with the *local* body-height band.
  function wall(ax,ay,az,bx,by,bz,cx,cy,cz,swap){
    if(ax>bx){let q=ax;ax=bx;bx=q;q=ay;ay=by;by=q;q=az;az=bz;bz=q}
    if(bx>cx){let q=cx;cx=bx;bx=q;q=cy;cy=by;by=q;q=cz;cz=bz;bz=q}
    if(ax>bx){let q=ax;ax=bx;bx=q;q=ay;ay=by;by=q;q=az;az=bz;bz=q}
    const length=cx-ax;
    if(length<.04)return;
    const count=Math.ceil(length*5.8);
    for(let j=0;j<count;j++){
      const a=(j+.5)/count,x=ax+length*a;
      const first=x<bx;
      const b=first?(x-ax)/(bx-ax):(x-bx)/(cx-bx);
      const z0=az+a*(cz-az),z1=first?az+b*(bz-az):bz+b*(cz-bz);
      const y0=ay+a*(cy-ay),y1=first?ay+b*(by-ay):by+b*(cy-by);
      let y=(y0+y1)*.5;
      if(x<0||y<0||x>=(swap?H:w)||y>=(swap?w:H))continue;
      const k=swap?(y|0)+(x|0)*w:(x|0)+(y|0)*w;
      const z=floor[k];
      if(Math.max(z0,z1)<z+22||Math.min(z0,z1)>z+182)continue;
      if(Math.abs(z1-z0)>1e-4)y=y0+(y1-y0)*Math.max(0,Math.min(1,(z+98-z0)/(z1-z0)));
      if(y<0||y>=(swap?w:H))continue;
      const i=swap?(y|0)+(x|0)*w:(x|0)+(y|0)*w;
      const mask=swap?(y*4&3)+4*(x*4&3):(x*4&3)+4*(y*4&3);
      occ[i]|=1<<mask;
    }
  }
  function triangle(ax,ay,az,bx,by,bz,cx,cy,cz){
    const x1=Math.min(ax,bx,cx),y1=Math.min(ay,by,cy),x2=Math.max(ax,bx,cx),y2=Math.max(ay,by,cy);
    if(x1>=w||y1>=H||x2<0||y2<0)return;
    const A=bx-ax,B=by-ay,C=cx-ax,D=cy-ay;
    const det=A*D-C*B;
    if(solid&&Math.max(az,bz,cz)-Math.min(az,bz,cz)>11&&
       Math.abs(det)*91<Math.max(Math.abs(A*(cz-az)-C*(bz-az)),Math.abs(B*(cz-az)-D*(bz-az)))){
      if(x2-x1>y2-y1)wall(ax,ay,az,bx,by,bz,cx,cy,cz,false);
      else wall(ay,ax,az,by,bx,bz,cy,cx,cz,true);
    }
    if(solid&&(Math.abs(det)<6||Math.max(az,bz,cz)-Math.min(az,bz,cz)>7)){
      edge(ax,ay,az,bx,by,bz);edge(bx,by,bz,cx,cy,cz);edge(cx,cy,cz,ax,ay,az);
    }
    if(Math.abs(det)<1e-8)return;
    const l=Math.max(0,Math.ceil(x1-.5)),r=Math.min(w-1,Math.floor(x2-.5)),
          a=Math.max(0,Math.ceil(y1-.5)),b=Math.min(H-1,Math.floor(y2-.5));
    if(r<l||a>b)return;
    const id=1/det,dx1=D*id,dx2=-B*id,pz=bz-az,qz=cz-az;
    for(let y=a;y<=b;y++){
      const v=y+.5-ay,u=l+.5-ax;
      let m=(D*u-C*v)*id,t=(A*v-B*u)*id;
      for(let i=y*w+l,end=y*w+r;i<=end;i++,m+=dx1,t+=dx2){
        if(m>=-1e-8&&t>=-1e-8&&m+t<1.00000001){
          const z=az+m*pz+t*qz;
          plot(i,z);
          if(solid&&z-floor[i]>22&&z-floor[i]<182&&occ[i]!==65535){
            for(let q=0;q<16;q++){
              const xx=(q%4-1.5)*.25,yy=((q>>2)-1.5)*.25;
              const e=m+xx*dx1-yy*C*id,f=t+xx*dx2+yy*A*id;
              if(e<0||f<0||e+f>1)continue;
              const dz=az+e*pz+f*qz-floor[i];
              if(dz>22&&dz<182)occ[i]|=1<<q;
            }
          }
        }
      }
    }
  }
  function ingest(chunk,passage=false){
    const [,k,lo,d,counts,kind,inst]=chunk;
    const v=new Uint16Array(bytes.buffer,bytes.byteOffset+chunk[0],5*k+counts[4]*3),M=h.instances[inst]||[null];
    if(inst<0&&(lo[0]>=x0+w/res||lo[1]>=y0+H/res||lo[0]+d[0]<x0||lo[1]+d[1]<y0))return;
    const X=new Float64Array(k),Y=new Float64Array(k),Z=new Float64Array(k);
    const count=inst<0?counts[4]:counts[1];
    for(const mat of M){
      // Ignore distant crowns. A leaf casts light shade but does not stop a
      // walker, while its parent trunk is solid.
      if(mat&&(mat[3]<x0-14||mat[3]>x0+w/res+14||mat[7]<y0-14||mat[7]>y0+H/res+14))continue;
      for(let i=0;i<k;i++){
        const a=lo[0]+d[0]*v[i]/65535,b=lo[1]+d[1]*v[i+k]/65535,c=lo[2]+d[2]*v[i+k*2]/65535;
        X[i]=((mat?mat[0]*a+mat[1]*b+mat[2]*c+mat[3]:a)-x0)*res;
        Y[i]=((mat?mat[4]*a+mat[5]*b+mat[6]*c+mat[7]:b)-y0)*res;
        Z[i]=(mat?mat[8]*a+mat[9]*b+mat[10]*c+mat[11]:c)*100;
      }
      for(let i=5*k,end=i+count*3;i<end;i+=3){
        const a=v[i],b=v[i+1],c=v[i+2];
        // Retain the two lower road surfaces at the underpass. Let the
        // common treads, pads and terrain overlap into the next level.
        if(ground&&lower&&kind!==2&&Math.max(Z[a],Z[b],Z[c])>1600)continue;
        // The raised walk through 40A is a separate structural floor above the DTM.
        // Include the sloping tiles, six individual treads and courtyard flags only.
        if(passage&&(Math.max(Z[a],Z[b],Z[c])>2664||Math.min(Z[a],Z[b],Z[c])<2474||
            Math.max(Z[a],Z[b],Z[c])-Math.min(Z[a],Z[b],Z[c])>4))continue;
        if(tree)solid=h.colours[v[3*k+a]][3]===24;
        triangle(X[a],Y[a],Z[a],X[b],Y[b],Z[b],X[c],Y[c],Z[c]);
      }
    }
  }
  ground=true;
  for(const c of h.chunks)if([1,2,3].includes(c[5]))ingest(c);
  for(const c of h.chunks)if(c[5]===11)ingest(c,true);
  // Close hairline cracks at quantised triangle boundaries only. Do not
  // bridge holes in the triangulated surface at the limits of the district.
  let filled=0;
  for(let y=1;y<H-1;y++)for(let x=1;x<w-1;x++){
    const i=y*w+x;
    if(floor[i]!==invalid)continue;
    if(floor[i-1]!==invalid&&Math.abs(floor[i-1]-floor[i+1])<=20)floor[i]=Math.round((floor[i-1]+floor[i+1])*.5);
    else if(floor[i-w]!==invalid&&Math.abs(floor[i-w]-floor[i+w])<=20)floor[i]=Math.round((floor[i-w]+floor[i+w])*.5);
    if(floor[i]!==invalid)filled++;
  }
  ground=false;
  for(const c of h.chunks){
    if([1,2,3,7,8].includes(c[5]))continue;
    tree=c[5]===9;solid=!tree;
    ingest(c);
  }
  // Flood from the public street before enabling map selection and landing.
  // A bare floor underneath a closed roof is not a public walking surface.
  const reachable=new Uint8Array(n),queue=new Uint32Array(n);
  let end=0;
  for(const [x,y,z] of (h.bridge?h.road.concat(h.bridge):h.road)){
    const a=Math.floor((x-x0)*res),b=Math.floor((y-y0)*res);
    if(a<0||a>=w||b<0||b>=H)continue;
    const i=a+w*b;
    if(Math.abs(floor[i]-z*100)>26)continue;
    if(!occ[i]&&floor[i]!==invalid&&!reachable[i]){reachable[i]=1;queue[end++]=i}
  }
  function visit(i,z){
    if(!reachable[i]&&!occ[i]&&Math.abs(floor[i]-z)<=25){
      reachable[i]=1;queue[end++]=i;
    }
  }
  for(let s=0;s<end;s++){
    const i=queue[s],z=floor[i];
    if(i<=w||i>=n-w-1||i%w===0||i%w===w-1)continue;
    visit(i-1,z);visit(i+1,z);visit(i-w,z);visit(i+w,z);
  }
  let sealed=0;
  for(let y=1;y<H-1;y++)for(let x=1;x<w-1;x++){
    const k=y*w+x;
    if(reachable[k]||floor[k]===invalid)continue;
    if(!reachable[k-1]&&!reachable[k+1]&&!reachable[k+w]&&!reachable[k-w]){
      floor[k]=invalid;sealed++;
    }
  }
  console.log({res,lower,reachable:end,sealed});
  let occupied=0,grounded=0;
  for(let i=0;i<n;i++){
    if(occ[i])occupied++;
    if(floor[i]!==invalid)grounded++;
  }
  console.log({occupied,grounded,filled});
  for(let y=0;y<n;y+=w){
    for(let i=y+w-1;i>y;i--){floor[i]-=floor[i-1];sky[i]-=sky[i-1]}
  }
  return Buffer.concat([Buffer.from(floor.buffer),Buffer.from(occ.buffer),Buffer.from(sky.buffer)]);
};
