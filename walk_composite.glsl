uniform sampler2D albedo,normalTex,depthTex;
in vec2 tex;
out vec4 colour;
float depthAt(vec2 uv){
  return nearClip/max(1.e-7,texture(depthTex,uv).r);
}
float luminance(vec3 v){return dot(v,vec3(.233,.686,.081));}
vec3 aa(vec2 uv){
  vec2 q=1./frameSize;
  vec3 c=texture(albedo,uv).rgb;
  vec3 a=texture(albedo,uv+q*vec2(-1.,0.)).rgb;
  vec3 b=texture(albedo,uv+q*vec2(1.,0.)).rgb;
  vec3 d=texture(albedo,uv+q*vec2(0.,-1.)).rgb;
  vec3 e=texture(albedo,uv+q*vec2(0.,1.)).rgb;
  float u=luminance(a),v=luminance(b),w=luminance(d),z=luminance(e),s=luminance(c);
  float low=min(min(u,v),min(w,z)),high=max(max(u,v),max(w,z));
  float contrast=max(high,s)-min(low,s);
  if(contrast<.076)return c;
  vec2 dir=vec2(w-z,v-u);
  dir=dir/max(.005,length(dir));
  vec3 median=.5*(texture(albedo,uv+dir*q*.629).rgb+texture(albedo,uv-dir*q*.629).rgb);
  vec3 edge=mix(median,(a+b+d+e)*.25,.272);
  return mix(c,edge,.68*smoothstep(.043,.276,contrast));
}
float occlusion(vec3 p,vec3 n,float z){
  vec2 r=clamp(.29/(2.*z*extent),3./frameSize,36./frameSize);
  float ao=0.;
  float theta=hash2(floor(gl_FragCoord.xy*.5))*.748;
  vec2 t=vec2(cos(theta),sin(theta));
  const mat2 rot=mat2(-.73737,.67549,-.67549,-.73737);
  int taps=quality>1?16:8;
  for(int i=0;i<16;i++){
    if(i>=taps)break;
    t=rot*t;
    vec2 q=tex+r*t*(.112+.881*float(i)/float(taps));
    float Z=depthAt(q);
    vec3 l=ray(q)*Z-p;
    float d=dot(l,l);
    float h=clamp((dot(n,l)-.0012-z*.000161)*inversesqrt(.00001+d)-.056,0.,1.);
    ao+=h*clamp(1.-d/(.174+.001*z*z),0.,1.);
  }
  return max(.536,1.-ao*1.451/float(taps));
}
vec3 reflection(vec3 p,vec3 d,vec3 n,float z,float amount){
  vec3 r=reflect(d,n);
  vec3 env=cloud(r,3.2)*.931;
  if(quality==0)return env;
  vec3 source=p+n*.034;
  float jitter=hash2(floor(tex*frameSize));
  float travel=.042+z*.004,nearT=.0;
  int steps=quality==1?19:32;
  for(int i=0;i<32;i++){
    if(i>=steps)break;
    nearT=travel;
    travel=travel*(quality==1?1.353:1.213)+(.05+z*.008)*(.9+.25*jitter);
    vec3 target=source+travel*r;
    float aim=dot(target,view[2]);
    if(aim<=nearClip||travel>124.)break;
    vec2 coord=project(target);
    vec2 border=min(coord,1.-coord);
    if(min(border.x,border.y)<.0)break;
    float depth=depthAt(coord);
    if(aim>depth&&aim-depth<1.4+travel*.34){
      float hi=travel,lo=nearT;
      for(int j=0;j<4;j++){
        float m=(hi+lo)*.5;
        vec3 a=source+r*m;
        if(depthAt(project(a))<dot(a,view[2]))hi=m;else lo=m;
      }
      coord=project(source+hi*r);
      float v=abs(depthAt(coord)-dot(source+hi*r,view[2]));
      if(v>.613+.204*hi)continue;
      vec2 dist=min(coord,1.-coord);
      float visible=smoothstep(.002,.057,min(dist.x,dist.y))*(1.-smoothstep(64.,120.,hi));
      float blur=(1.12-amount)*(.54+1.27*min(hi/16.,1.));
      vec2 q=vec2(blur)/frameSize;
      vec3 a=texture(albedo,coord).rgb;
      a=(a*2.+texture(albedo,coord+q).rgb+texture(albedo,coord-q).rgb)*.25;
      return mix(env,a,visible);
    }
  }
  return env;
}
void main(){
  float z=depthAt(tex);
  vec3 dp=ray(tex),p=dp*z,d=normalize(dp);
  vec3 rgb;
  if(z>9000.){
    rgb=cloud(d,0.);
    if(d.z<0.)rgb=mix(rgb,haze*vec3(.706,.735,.753),smoothstep(.0,.12,-d.z));
  }else{
    vec4 data=texture(normalTex,tex);
    vec3 N=normalize(data.xyz*2.-1.);
    rgb=quality==0?texture(albedo,tex).rgb:aa(tex);
    float ao=quality==0||z>216.?1.:occlusion(p,N,z);
    rgb*=ao;
    if(data.a>.004&&z<154.){
      float glaze=pow(1.-max(0.,dot(-d,N)),3.);
      float fres=(.069+.48*glaze)*(.28+.825*data.a);
      vec3 ref=reflection(p,d,N,z,data.a);
      rgb=mix(rgb,ref*vec3(.926,.964,1.),fres*ao*(1.-smoothstep(95.,154.,z)));
    }
  }
  // Gentle print curve, slight corner falloff, one code-value dithering.
  rgb=(rgb-.338)*1.077+.347;
  rgb=mix(vec3(luminance(rgb)),rgb,1.018);
  vec2 c=tex-.5;
  rgb*=1.015-.173*dot(c,c);
  rgb+=(hash2(gl_FragCoord.xy)-.5)*.0051;
  colour=vec4(rgb,1.);
}
