layout(location=0) in vec4 packedVertex;
layout(location=1) in vec4 palette;
layout(location=2) in vec4 r0;
layout(location=3) in vec4 r1;
layout(location=4) in vec4 r2;
uniform vec3 lo;
uniform vec3 scaleXYZ;
uniform bool repeatMesh;
out vec3 pos;
out vec3 vNormal;
flat out vec3 pigment;
flat out int surface;
void main(){
  vec3 p=lo+packedVertex.xyz*scaleXYZ;
  if(repeatMesh){
    vec4 w=vec4(p,1.);
    p=vec3(dot(r0,w),dot(r1,w),dot(r2,w));
  }
  float word=packedVertex.w;
  vNormal=vec3(0.);
  if(word>.5){
    vec2 q=(vec2(mod(word,256.),floor(word/256.))-128.)/126.;
    vec3 N=vec3(q,1.-abs(q.x)-abs(q.y));
    N.xy-=sign(N.xy)*clamp(-N.z,0.,1.);
    vNormal=normalize(N);
  }
  pigment=palette.rgb/255.;
  surface=int(palette.a+.5);
  pos=p-eye;
  vec3 d=pos*view;
  gl_Position=vec4(d.xy/extent-vec2(0.,lensShift*d.z),2.*nearClip-d.z,d.z);
}
