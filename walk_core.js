/* Bristol / After the rain · spatial math shared by browser and QA. SI units, Z up. */
'use strict';
const WalkCore=(()=>{
  const invalid=-32768;
  function decode(c,bytes) {
    const [off,n,,,levels]=c;
    const words=new Uint16Array(bytes.buffer,bytes.byteOffset+off,5*n+levels[4]*3);
    for(let b=0;b<6;b++){
      const end=b<5?n*b+n:words.length;
      for(let i=b*n+1;i<end;i++)words[i]+=words[i-1];
    }
    return words;
  }
  function navGrid(g,data) {
    const {w,h,x0,y0,res}=g, n=w*h;
    const tile=g.fine?g.fine.w*g.fine.h*5:0;
    if(data.byteLength!==n*5+2*tile)throw Error('通行数据长度错误');
    const fine=tile&&navGrid(g.fine,data.subarray(n*5,n*5+tile));
    const low=tile&&navGrid(g.low,data.subarray(n*5+tile));
    // Ground, never eye height, chooses a floor. Retain the lower solution
    // until the walker has cleared the deck edge by more than a body radius.
    function layer(x,y,z){
      if(!tile||x<g.fine.x0+1||x>=g.fine.x0+g.fine.w/g.fine.res-1||
         y<g.fine.y0+1||y>=g.fine.y0+g.fine.h/g.fine.res-1)return null;
      if(z<14.55){
        const a=low.at(x,y,false);
        if(Number.isFinite(a)&&Math.abs(a-z)<1.4)return low;
      }
      return fine;
    }
    const floor=new Int16Array(data.buffer,data.byteOffset,n);
    const occupancy=new Uint16Array(data.buffer,data.byteOffset+2*n,n);
    const skyline=new Uint8Array(data.buffer,data.byteOffset+4*n,n);
    for(let y=0;y<n;y+=w){
      for(let i=y+1;i<y+w;i++){floor[i]+=floor[i-1];skyline[i]+=skyline[i-1]}
    }
    const idx=(x,y)=>Math.floor((x-x0)*res)+Math.floor((y-y0)*res)*w;
    function at(x,y,check=true,hint){
      const tile=layer(x,y,hint);
      if(tile)return tile.at(x,y,check);
      if(x<x0+.5||y<y0+.5||x>x0+w/res-.5||y>y0+h/res-.5)return NaN;
      const k=idx(x,y);
      const mask=1<<(((x-x0)*res*4&3)+4*((y-y0)*res*4&3));
      return (floor[k]===invalid||check&&(occupancy[k]&mask))?NaN:floor[k]*.01;
    }
    // Check the vertical body against nearby occupied cells and steep steps.
    function stand(x,y,r=.194,hint){
      const tile=layer(x,y,hint);
      if(tile)return tile.stand(x,y,r);
      const z=at(x,y);
      if(!Number.isFinite(z))return NaN;
      const u=(x-x0)*res,v=(y-y0)*res,t=r*res;
      for(let b=Math.floor(v-t);b<=v+t;b++)for(let a=Math.floor(u-t);a<=u+t;a++){
        const dx=Math.max(a-u,0,u-a-1),dy=Math.max(b-v,0,v-b-1);
        if(dx*dx+dy*dy>t*t)continue;
        const k=b*w+a;
        // Half a cell on a diagonal step can touch the second riser. Check
        // its sample centre here. The foot itself still cannot jump 26 cm.
        if(floor[k]*.01-z>.31&&(a+.5-u)**2+(b+.5-v)**2<t*t)return NaN;
        let mask=occupancy[k];
        while(mask){
          const bit=31-Math.clz32(mask),s=a+(bit%4)*.25,t0=b+(bit>>2)*.25;
          const uu=Math.max(s-u,0,u-s-.25),vv=Math.max(t0-v,0,v-t0-.25);
          if(uu*uu+vv*vv<=t*t)return NaN;
          mask^=1<<bit;
        }
      }
      return z;
    }
    function spawn(x,y,max=4,r=.194,hint){
      // When landing from a bookmarked underpass view, do not spawn on
      // the deck just because the intended pavement is occupied.
      const find=(u,v)=>{
        const z=stand(u,v,r,hint);
        return hint<14.55&&layer(u,v,hint)&&z>16?NaN:z;
      };
      let z=find(x,y);
      if(isFinite(z))return [x,y,z];
      for(let k=1;k<=max*res;k++){
        for(let j=0;j<7*k;j++){
          const t=j*2*Math.PI/(7*k),u=x+k/res*Math.cos(t),v=y+k/res*Math.sin(t);
          z=find(u,v);
          if(isFinite(z))return [u,v,z];
        }
      }
      return null;
    }
    function move(p,dx,dy){
      const spacing=layer(p[0],p[1],p[2])?g.fine.res:res;
      const count=Math.max(1,Math.ceil(Math.hypot(dx,dy)*spacing*1.4));
      function step(u,v){
        const z=stand(u,v,.194,p[2]);
        if(!isFinite(z)||Math.abs(z-p[2])>.258)return false;
        p[0]=u;p[1]=v;p[2]=z;
        return true;
      }
      dx/=count;dy/=count;
      for(let j=0;j<count;j++){
        if(step(p[0]+dx,p[1]+dy))continue;
        if(Math.abs(dx)>Math.abs(dy)){
          if(dx!==0&&step(p[0]+dx,p[1]))continue;
          if(dy!==0)step(p[0],p[1]+dy);
        }else{
          if(dy!==0&&step(p[0],p[1]+dy))continue;
          if(dx!==0)step(p[0]+dx,p[1]);
        }
      }
    }
    return {idx,at,stand,spawn,move,floor,occupancy,skyline,full:g};
  }
  function routeAt(line,k,offset=0){
    k=Math.min(line.length-1,Math.max(0,k));
    const i=Math.min(line.length-2,Math.floor(k)),t=k-i;
    const a=line[i],b=line[i+1];
    const dx=b[0]-a[0],dy=b[1]-a[1],off=offset/Math.max(.0001,Math.hypot(dx,dy));
    return [a[0]+dx*t+dy*off,a[1]+dy*t-dx*off,a[2]+(b[2]-a[2])*t];
  }
  function nearest(line,x,y,z) {
    let min=Infinity,j=0;
    for(let i=0;i<line.length;i++){
      const q=line[i],dist=(q[0]-x)**2+(q[1]-y)**2+(Number.isFinite(z)?(q[2]-z)**2:0);
      if(dist<min){min=dist;j=i}
    }
    return j;
  }
  return {decode,navGrid,routeAt,nearest,invalid};
})();
if(typeof module!=='undefined')module.exports=WalkCore;
