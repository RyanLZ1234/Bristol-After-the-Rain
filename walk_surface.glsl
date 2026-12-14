in vec3 pos;
in vec3 vNormal;
flat in vec3 pigment;
flat in int surface;
uniform vec4 grid;
uniform sampler2D tops,road,wet,flags,grit,slate,stone,chalk;
uniform vec4 bulbs[8];
uniform vec3 warmth[8];
uniform bool transparentPass;
layout(location=0) out vec4 base;
layout(location=1) out vec4 shape;
const vec3 key=vec3(.544,-.337,.768);
float screenHeight(vec2 uv,float z,float d){
  float hi=textureLod(tops,uv,clamp(log2(d)+.48,.18,5.)).r*127.5;
  return clamp((hi-z-.12)/d,0.,1.);
}
float horizon(vec3 p,vec3 n){
  vec2 uv=(p.xy-grid.xy)*grid.zw;
  if(min(uv.x,uv.y)<0.||max(uv.x,uv.y)>1.)return .72;
  vec2 q=grid.zw;
  if(abs(n.z)<.68){
    // Reading the cornice directly above a wall as a neighbouring building
    // gave long vertical black bands. Probe a diffuse cone outside the wall.
    vec2 outwards=normalize(n.xy),across=vec2(-outwards.y,outwards.x);
    vec2 k=uv+q*outwards*1.427;
    float local=screenHeight(k,p.z+.33,2.76);
    float face=screenHeight(uv+q*outwards*8.,p.z+1.1,12.);
    float sides=screenHeight(uv+q*(outwards*5.3+across*4.8),p.z+1.08,10.)
               +screenHeight(uv+q*(outwards*5.3-across*4.8),p.z+1.08,10.);
    return clamp(.974-.206*local-.094*face-.053*sides,.565,1.);
  }
  vec2 a=uv+n.xy*q*.321;
  float z=p.z+.176+.296*n.z;
  float roof=screenHeight(a,z,.64);
  float local=screenHeight(a+q*vec2(.61,.32),z,1.4)+screenHeight(a-q*vec2(.61,.32),z,1.4)
             +screenHeight(a+q*vec2(-.32,.61),z,1.4)+screenHeight(a+q*vec2(.32,-.61),z,1.4);
  float broad=screenHeight(a+q*vec2(4.,-3.),z,7.)+screenHeight(a-q*vec2(4.,-3.),z,7.)
             +screenHeight(a+q*vec2(3.,4.),z,7.)+screenHeight(a-q*vec2(3.,4.),z,7.);
  float back=screenHeight(a+q*key.xy*8.,z+3.3,5.6)+screenHeight(a+q*key.xy*21.,z+8.7,14.);
  return clamp(1.-.223*roof-.037*local-.044*broad-.068*back,.366,1.);
}
vec2 planar(vec3 p,vec3 n){
  vec3 a=abs(n);
  if(a.z>.75)return p.xy;
  // Preserve continuity across neighbouring coplanar triangles, independent
  // of tiny quantisation differences in their normals.
  float t=a.x>a.y?p.y:p.x;
  return vec2(t,-p.z/max(.581,length(n.xy)));
}
float course(vec2 uv,vec2 size,float mortar){
  vec2 t=uv/size;
  t.x+=.5*mod(floor(t.y),2.);
  vec2 w=max(fwidth(t),.0001);
  vec2 c=abs(fract(t+.5)-.5);
  vec2 joint=1.-smoothstep(mortar/size,mortar/size+w,c);
  return max(joint.x,joint.y)*(1.-smoothstep(.1,.58,max(w.x,w.y)));
}
void main(){
  vec3 D=normalize(pos);
  vec3 N=normalize(cross(dFdx(pos),dFdy(pos)));
  if(dot(vNormal,vNormal)>.1){
    vec3 m=normalize(vNormal);
    N=normalize(mix(N,dot(m,D)>0.?-m:m,.93));
  }
  if(dot(N,D)>0.)N=-N;
  float z=length(pos);
  vec3 p=pos+eye;
  vec2 uv=planar(p,N);
  vec2 grad=fwidth(uv);
  float close=1.-smoothstep(52.,121.,z);
  float detail=1.-smoothstep(.04,.20,length(grad));
  float water=0.;
  int k=surface;
  vec3 rgb=pigment;
  float alpha=1.;
  float occ=quality>0?horizon(p,N):.81;
  float keyLight=max(0.,dot(N,key));
  vec3 bounce=vec3(.902,.932,.981)*(.87+.139*N.z);
  bounce+=vec3(.19,.168,.127)*keyLight;
  vec3 I=bounce*mix(vec3(.925,.953,1.),vec3(1.),occ)*occ;
  vec3 V=-D;
  vec3 R=reflect(D,N);
  float f=pow(1.-max(0.,dot(N,V)),4.);
  float varnish=0.;
  vec3 spec=vec3(0.);
  if((k>=2&&k<=7)||k==21||k==34||k==36){
    vec3 plaster=texture(chalk,uv*.278).rgb;
    vec3 grout=texture(flags,uv*.163+vec2(.53,.21)).rgb;
    float stain=texture(chalk,uv*vec2(.78,.074)).g;
    float runs=clamp((.558-stain)*2.63,0.,.61);
    float broken=texture(grit,uv*.55).g;
    float dirt=clamp(.32*(1.-occ)+runs*.43+max(.0,.48-grout.g)*.6,0.,.4);
    rgb*=.961+.16*broken+.456*(plaster.g-.52)+.438*(grout.g-.43);
    rgb=mix(rgb,rgb*vec3(.657,.631,.607),dirt);
    if(k==2||k==3||k==4){
      vec2 area=uv*vec2(.337,.29);
      vec3 b=texture(stone,area).rgb;
      float joint=course(uv,vec2(.713,.343),.0042);
      rgb*=1.+(b.g-.329)*vec3(.61,.59,.588)*(k==3?.52:.691);
      rgb*=1.-.131*joint*detail;
      rgb+=vec3(.017,.012,.006)*max(0.,grout.r-.371);
    }else if(k==7){
      vec2 a=uv/vec2(.226,.076);
      a.x+=.5*mod(floor(a.y),2.);
      rgb*=1.+.298*detail*(hash2(floor(a))-.5);
      float joint=course(uv,vec2(.226,.076),.004);
      rgb=mix(rgb,vec3(.62,.579,.539),joint*.541);
    }else if(k==21){
      rgb*=1.+.346*(broken-.435)+.49*(grout.g-.42);
    }
    if(N.z>.69&&k==21)water=rain*.088;
  }else if(k==8){
    vec3 a=texture(slate,uv*vec2(.327,.496)).rgb;
    rgb*=clamp(.454+a.g,.432,1.409);
    varnish=.029;
  }else if(k==18||k==19||k==20||k==22||k==30){
    vec2 a=p.xy;
    float variation=texture(flags,a*vec2(.144,.159)).g-.445;
    float gravel=texture(grit,a*.74).g-.44;
    float saturationDelta=texture(wet,a*.233).g-.77;
    float gritValue=texture(road,a*.33).g-.353;
    float stain=texture(chalk,a*.142).g-.527;
    float pools=smoothstep(-.047,.054,.31*saturationDelta-.418*variation-.337*stain+gravel*.059);
    float tint=rain*(.52+.48*pools);
    if(k==18){
      rgb*=1.+1.44*gritValue+.412*gravel+.91*variation+.61*stain;
      rgb*=vec3(.86,.91,.99)*(1.-.177*tint);
      water=rain*(.162+pools*.73);
    }else if(k==22){
      rgb*=.916+gritValue+gravel*.64;
      water=rain*(.136+.27*pools);
    }else if(k==30){
      water=.972;
    }else{
      float joint=course(uv,vec2(.692,.475),.0056);
      rgb*=1.+variation*.859+.58*gravel+.428*stain-.13*joint-.121*tint;
      water=rain*(.16+.216*pools);
    }
    if(N.z<.725)water=0.;
    N=normalize(N+vec3((variation+saturationDelta)*.125,gravel*.165,0.)*min(1.,11./z));
  }else if(k==16||k==17||k==9||k==15||k==31){
    float q=texture(chalk,uv*vec2(.89,.195)).g-.524;
    float r=texture(grit,uv*.447).g-.44;
    rgb*=1.+(k==16?.94:.536)*q+.449*r;
    if(k==16)rgb=mix(rgb*(vec3(.96,.884,.91)),rgb*vec3(.521,.657,.513),clamp(.224-q*1.929,0.,.694));
    varnish=k==31?.41:k==15?.051:.087;
  }else if(k==28){
    varnish=.132+.182*f;
  }else if(k==25||k==23||k==24){
    float t=texture(grit,uv*vec2(.44,.316)).g-.432;
    float a=texture(chalk,uv*vec2(.255,.081)).g-.526;
    rgb*=1.+t*.746+a*.753;
    if(k==23)I+=vec3(.113,.125,.099);
  }else if(k==1||k==27){
    rgb*=.961+.087*texture(grit,uv*.781).g;
  }
  if(k>=10&&k<=14){
    float grime=texture(chalk,uv*vec2(.97,.132)).g-.51;
    vec3 env=cloud(R,3.1)*mix(.282,.964,smoothstep(-.11,.49,R.z));
    float gleam=.061+.20*smoothstep(.0,.49,R.z)+.274*f;
    spec=env*(gleam+.202*grime)*vec3(.918,.963,1.);
    if(transparentPass){
      alpha=k==13?.179:k==12?.221:.307;
      alpha=min(.788,alpha+f*.452);
      rgb=mix(.279*pigment,env,.412+f*.501);
      spec*=.67;
    }else rgb*=.849+grime*.481;
  }
  if(z<53.&&quality>0){
    vec3 lamps=vec3(0.);
    for(int i=0;i<8;i++){
      vec3 l=bulbs[i].xyz-p;
      float d=dot(l,l);
      lamps+=warmth[i]*max(.08,dot(N,l*inversesqrt(.0001+d)))*bulbs[i].w/(.614+d);
    }
    I+=min(vec3(1.027,.833,.621),lamps*1.624)*close;
  }
  vec3 lit=k==26?rgb*1.151:rgb*I+spec;
  if(varnish>0.)lit=mix(lit,cloud(R,3.)*mix(.317,.949,smoothstep(-.17,.58,R.z)),varnish*(.62+f));
  float fog=1.-exp(-.000854*z-.000000298*z*z);
  lit=mix(lit,haze,fog);
  base=vec4(clamp(lit,0.,1.),alpha);
  shape=vec4(.5+.5*N,water);
}
