#version 300 es
precision highp float;
precision highp int;
precision highp sampler2D;
uniform vec3 eye;
uniform mat3 view; // columns are camera right, up, forward (Bristol grid north = +Y)
uniform vec2 extent; // tangents of half angles
uniform vec2 frameSize;
uniform float lensShift;
uniform int quality;
uniform sampler2D sky;
uniform float rain;
const float nearClip=.056;
const vec3 haze=vec3(.71,.756,.82);
vec3 ray(vec2 uv){
  return view*vec3(((uv*2.-1.)+vec2(0.,lensShift))*extent,1.);
}
vec2 project(vec3 point){
  vec3 d=point*view;
  return .5+.5*(d.xy/(extent*d.z)-vec2(0.,lensShift));
}
vec3 cloud(vec3 d,float blur){
  vec2 uv=vec2(.33+atan(d.y,d.x)*.15915494,.5-asin(clamp(d.z,-1.,1.))*.31830989);
  vec3 c=textureLod(sky,uv,blur).rgb;
  vec3 high=c*vec3(.874,.894,.926)+.061;
  return mix(haze,high,smoothstep(-.045,.20,d.z));
}
float hash2(vec2 p){
  vec3 a=fract(p.xyx*vec3(.1031,.1030,.0973));
  a+=dot(a,a.yzx+33.33);
  return fract((a.x+a.y)*a.z);
}
