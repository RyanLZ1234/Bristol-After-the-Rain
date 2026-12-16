/* Curated outdoor routes for the T41 district. World XY in metres.
   Derive the portable eye path from exactly the navigation data packed
   with its source model. No writes to the editable Blender scene. */
'use strict';
const {navGrid,routeAt}=require('./walk_core.js');
module.exports=function district(h,data){
  if(!h.district)return;
  const nav=navGrid(h.grid,data);
  // Ease through the gap between the new refuge and the parked vehicles.
  // This is a walking path. Leave mark positions and surveyed kerbs intact.
  h.road=h.road.map((p,i,line)=>{
    if(i<542||i>578)return p;
    const a=Math.min(1,(579-i)/7);
    // An earlier sidestep caught a wing mirror on the outer 50 cm trace.
    // A shallow S passes between it and the first pedestrian island.
    const start=[-.009,-.029,-.052,-.075,-.061,.005,.079,.14,.217,.312,.393,.458,.502,.519];
    const [x,y]=routeAt(line,i,start[i-542]??(.523*a*a*(3-2*a)));
    return [x,y,nav.stand(x,y)];
  });
  h.george=Array.from({length:2701},(_,i)=>{
    const t=i*.1;
    const x=-275.879175803-.778747483*t,y=-5.27953635-.627355611*t;
    const z=nav.stand(x,y);
    if(!isFinite(z))throw Error('Great George Street blocked at '+t);
    return [+x.toFixed(5),+y.toFixed(5),+z.toFixed(3)];
  });
  h.georgeExtent=270;
  // Keep the saved optics for the gallery. Supply walkable eye positions
  // independently, including the three street-photography panoramas.
  h.landings={};
  const walks=Object.values(h.walks||{});
  for(const a of walks){
    a.path=a.xy.map(([x,y],i)=>{
      const z=nav.stand(x,y);
      if(!Number.isFinite(z))throw Error(a.name+' obstructed at '+i/10+' m: '+x+','+y);
      return [x,y,+z.toFixed(3)];
    });
    delete a.xy;
  }
  for(const [k,name,[x,y,z]] of h.cameras)if((k>=117&&k<143)||k>=146){
    const p=nav.spawn(x,y,4,.194,z-1.68);
    if(!p||Math.abs(z-p[2]-1.68)>2)throw Error(name+' needs a ground bookmark');
    h.landings[k]=p;
  }
};