import { PLATES, CONES, IMPACTS } from '../sim/terrain.js';

export const NOISE = `
uint mixBits(uint h){ h=(h^(h>>15u))*0x2c1b3c6du; h=(h^(h>>12u))*0x297a2d39u; return h^(h>>15u); }
uint lat(ivec3 p,int s){ return mixBits((uint(p.x)*0x8da6b343u)^(uint(p.y)*0xd8163841u)^(uint(p.z)*0xcb1ab31fu)^uint(s)); }
float grd(uint h,vec3 p){ uint k=h&15u; float u=k<8u?p.x:p.y; float v=k<4u?p.y:((k==12u||k==14u)?p.x:p.z); return ((k&1u)!=0u?-u:u)+((k&2u)!=0u?-v:v); }
float noise3(vec3 p,int s){
  vec3 b=floor(p),f=p-b; ivec3 i=ivec3(b); vec3 u=f*f*f*(f*(f*6.-15.)+10.);
  float a0=mix(grd(lat(i,s),f),grd(lat(i+ivec3(1,0,0),s),f-vec3(1,0,0)),u.x);
  float a1=mix(grd(lat(i+ivec3(0,1,0),s),f-vec3(0,1,0)),grd(lat(i+ivec3(1,1,0),s),f-vec3(1,1,0)),u.x);
  float b0=mix(grd(lat(i+ivec3(0,0,1),s),f-vec3(0,0,1)),grd(lat(i+ivec3(1,0,1),s),f-vec3(1,0,1)),u.x);
  float b1=mix(grd(lat(i+ivec3(0,1,1),s),f-vec3(0,1,1)),grd(lat(i+ivec3(1,1,1),s),f-vec3(1,1,1)),u.x);
  return mix(mix(a0,a1,u.y),mix(b0,b1,u.y),u.z);
}
float rnd(ivec3 p,int s){ return float(lat(p,s))/4294967296.; }
`;

export const LAND_UNIFORMS = `
uniform int uSeed; uniform mat3 uM[${PLATES}]; uniform vec3 uC[${PLATES}]; uniform vec3 uV[${PLATES}]; uniform float uBase[${PLATES}];
uniform vec4 uCone[${CONES}]; uniform float uConeA[${CONES}]; uniform vec4 uHit[${IMPACTS}]; uniform float uHitA[${IMPACTS}]; uniform vec4 uShape; uniform vec3 uForm;
`;

export const HEIGHT = `
float bowl(float q){ if(q>1.6) return 0.; return q<1.?-1.1+1.6*q*q*q*q:.5*pow((1.6-q)/.6,2.); }
float pits(vec3 d,float f,int s){
  vec3 p=d*f; ivec3 b=ivec3(floor(p-.5)); float h=0.;
  for(int n=0;n<8;n++){ ivec3 c=b+ivec3(n&1,(n>>1)&1,(n>>2)&1);
    float r0=rnd(c,s),r1=rnd(c,s^0x51ab7),r2=rnd(c,s^0x2c9f3);
    vec3 q=vec3(c)+.35+.3*vec3(r0,r1,r2)-p; h+=bowl(length(q)/(.14+.2*r0))*(.4+.6*r1); }
  return h/f;
}
float heightAt(vec3 d,float detail){
  int s=uSeed;
  vec3 a=normalize(d+.16*vec3(noise3(d*2.3,s+11),noise3(d*2.3,s+12),noise3(d*2.3,s+13)));
  float w[${PLATES}]; float top=-2.,sum=0.;
  for(int i=0;i<${PLATES};i++){ w[i]=dot(uC[i],a); top=max(top,w[i]); }
  for(int i=0;i<${PLATES};i++){ w[i]=exp(16.*(w[i]-top)); sum+=w[i]; }
  vec3 c=vec3(0.); for(int i=0;i<${PLATES};i++){ w[i]/=sum; c+=w[i]*uC[i]; }
  float land=0.,div=0.;
  for(int i=0;i<${PLATES};i++){ if(w[i]<.002) continue;
    vec3 l=uM[i]*a; land+=w[i]*(uBase[i]+.62*noise3(l*1.8,s+20+i)+.3*noise3(l*4.1,s+40+i));
    div+=16.*w[i]*dot(uC[i]-c,cross(uV[i],a)); }
  float push=clamp(-div*.42,0.,1.25),pull=clamp(div*.3,0.,1.);
  float shelf=tanh(land*2.6)*.42+land*.18,ridge=0.,amp=.56,f=5.2,carry=1.;
  for(int o=0;o<4;o++){ if(f>detail) break; float n=1.-abs(noise3(d*f,s+60+o))*1.55; n=n>0.?n*n:0.; ridge+=n*amp*carry; carry=clamp(n*1.5,0.,1.); amp*=.5; f*=2.13; }
  float up=smoothstep(-.1,.45,land);
  float h=shelf-pull*.16*uShape.x+uShape.x*(push*(.22+.95*ridge)+up*.2*ridge);
  float rough=uShape.y*(.35+.65*up);
  float r=.1*noise3(d*9.,s+70)+.05*noise3(d*21.,s+71);
  if(detail>40.) r+=.022*noise3(d*47.,s+72);
  if(detail>90.) r+=.009*noise3(d*110.,s+73);
  if(detail>200.) r+=.0032*noise3(d*290.,s+74);
  h+=rough*r;
  if(uForm.y>.01){ float n=noise3(d*23.,s+90)*1.7-.42+.35*noise3(d*61.,s+91); if(n>0.) h+=uForm.y*1.15*pow(n,1.35)*(.4+.6*up); }
  if(uForm.x>.01){ float q=h*7.5+.35*noise3(d*5.,s+92),f2=fract(q); h+=(floor(q)+smoothstep(.3,.62,f2)-q)/7.5*uForm.x*smoothstep(-.15,.1,h); }
  if(uForm.z>.01){ float w2=noise3(d*6.,s+93)*5.,t=abs(sin((d.x+d.z*.6)*105.+w2*4.+noise3(d*30.,s+94)*2.)); h+=uForm.z*.052*(1.-t)*(.5+.5*smoothstep(.5,.1,h)); }
  if(uShape.z>.01){ float k=pits(d,2.7,s+80)+pits(d,7.,s+81)*1.1; if(detail>18.) k+=pits(d,19.,s+82)*1.2; if(detail>60.) k+=pits(d,52.,s+83)*1.2; h+=uShape.z*k; }
  if(uShape.w>.01) for(int i=0;i<${CONES};i++){ float q=sqrt(max(0.,2.*(1.-dot(uCone[i].xyz,d))))/uCone[i].w; if(q<1.) h+=uShape.w*uConeA[i]*(pow(1.-q,1.6)*.95-.34*clamp(1.-q*7.5,0.,1.)); }
  for(int i=0;i<${IMPACTS};i++){ if(uHitA[i]<=0.) continue; float q=sqrt(max(0.,2.*(1.-dot(uHit[i].xyz,d))))/uHit[i].w; if(q<1.6) h+=uHitA[i]*bowl(q); }
  return h;
}
`;

export const AIR_UNIFORMS = `
uniform vec3 uSun; uniform vec3 uSunCol; uniform vec3 uRay; uniform vec3 uHazeCol; uniform vec4 uAir; uniform float uHaze; uniform vec3 uCam; uniform float uNight; uniform float uClear;
`;

export const AIR = `
float sunPath(float c){ return 1./(max(c,0.)+.15*pow(max(93.885-degrees(acos(clamp(c,-1.,1.))),.6),-1.253)); }
vec3 sunlight(vec3 p){
  float r=length(p),c=dot(p/r,uSun),dip=sqrt(max(0.,2.*(r-uAir.x)/uAir.x));
  float k=exp(-max(r-uAir.x,0.)/uAir.y);
  return uSunCol*exp(-(uRay*k+uHaze*.16*k)*min(sunPath(c+dip*.6),38.))*smoothstep(-.09,.05,c+dip);
}
float nearAir(float t){ return mix(.1,1.,smoothstep(uAir.y*2.,uAir.y*13.,t)); }
vec3 airThinned(vec3 o,vec3 d,float far,int n,float thinned,out vec3 see){
  see=vec3(1.); if(uAir.w<.0005&&uHaze<.0005) return vec3(0.);
  float b=dot(o,d),c=dot(o,o)-uAir.z*uAir.z,q=b*b-c; if(q<0.) return vec3(0.);
  q=sqrt(q); float t0=max(0.,-b-q),t1=min(far,-b+q); if(t1<=t0) return vec3(0.);
  float cs=dot(d,uSun),ph=.0597*(1.+cs*cs)*1.35,g=.74,mie=.0796*(1.-g*g)/pow(1.+g*g-2.*g*cs,1.5)+.03;
  vec3 sum=vec3(0.); float last=t0;
  for(int i=0;i<n;i++){
    float e=(float(i)+1.)/float(n); e*=mix(e,1.,.35); float t=mix(t0,t1,e),dt=t-last,mid=last+dt*.5; vec3 p=o+d*mid; last=t; dt*=mix(1.,nearAir(mid),thinned);
    float h=max(length(p)-uAir.x,0.),k=exp(-h/uAir.y)*dt/uAir.y,m=uHaze*exp(-h/(uAir.y*.55))*dt/(uAir.y*.55);
    vec3 tau=uRay*k+m*.5*(1.3-.3*uHazeCol),cut=exp(-tau); vec3 L=sunlight(p);
    vec3 glow=(L*(uRay*k*ph*3.1)+L*uHazeCol*m*mie*2.4+uSunCol*(uRay*k+uHazeCol*m)*.018*smoothstep(-.25,.2,dot(normalize(p),uSun)));
    sum+=see*glow; see*=cut;
  }
  return sum;
}
vec3 air(vec3 o,vec3 d,float far,int n,out vec3 see){ return airThinned(o,d,far,n,uClear,see); }
vec3 openSky(vec3 o,vec3 d,float far,int n,out vec3 see){ return airThinned(o,d,far,n,0.,see); }
`;

export const LIGHT = `
uniform sampler2D uShadowMap; uniform mat4 uShadowMat; uniform float uShadowOn; uniform vec3 uSkyCol; uniform float uLamp; uniform float uFlash; uniform vec2 uCover; uniform vec4 uBody; uniform vec3 uBeam; uniform vec3 uInner;
float coverAt(float c){ return mix(c,uCover.x,uCover.y); }
float hush(vec2 p){ return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715)))); }
bool between(vec3 p,vec2 px){ if(uBody.w<.5) return false; vec3 ab=uBody.xyz-uCam; float L=length(ab); ab/=L; float t=dot(p-uCam,ab); if(t<0.||t>L-1.1) return false; float r=length(p-uCam-ab*t),w=clamp(.8+.06*L,1.,7.); return hush(px)>smoothstep(w*.45,w,r); }
float shadowAt(vec3 p){
  if(uShadowOn<.5) return 1.; vec4 q=uShadowMat*vec4(p,1.); vec3 c=q.xyz*.5+.5; vec2 e=abs(q.xy); float edge=max(e.x,e.y); if(edge>1.||c.z>1.) return 1.;
  vec2 g=c.xy*2048.-.5,f=fract(g); vec2 b=(floor(g)+.5)/2048.; float s=0.;
  for(int y=-1;y<=2;y++) for(int x=-1;x<=2;x++){ vec2 w=vec2(x==-1?1.-f.x:x==2?f.x:1.,y==-1?1.-f.y:y==2?f.y:1.); s+=w.x*w.y*step(c.z-.0008,texture(uShadowMap,b+vec2(float(x),float(y))/2048.).r); }
  return mix(s/9.,1.,smoothstep(.75,1.,edge));
}
vec3 skyAt(vec3 u){ return uSkyCol*smoothstep(-.22,.3,dot(u,uSun)); }
vec3 lampOn(vec3 base,vec3 n,vec3 p){
  if(uLamp<=.01) return vec3(0.); vec3 v=mix(uCam,uBody.xyz,uBody.w)-p; float l=length(v); v/=l; float spot=smoothstep(.88,.985,dot(-v,uBeam));
  return base*vec3(1.,.88,.68)*uLamp*max(dot(n,v),0.)*(26./(12.+l*l)+spot*1100./(260.+l*l));
}
vec3 lit(vec3 base,vec3 n,vec3 p,vec3 sunC,float shade,float wrap){
  vec3 u=normalize(p); float d=(dot(n,uSun)+wrap)/(1.+wrap);
  vec3 c=base*(sunC*max(d,0.)*shade*1.15+skyAt(u)*(.62+.38*dot(n,u))+vec3(.010,.013,.021)+uFlash*vec3(.9,.95,1.1)*(.5+.5*dot(n,u)));
  return c+lampOn(base,n,p)+base*uInner*(.8+.2*dot(n,u));
}
`;
