import * as THREE from '../vendor/three/three.module.min.js';
import { inShader } from '../art/model-colors.js';
import { RIDGE_LEAF_LIFT, RIDGE_LEAF_TINT } from '../art/ridge-colors.js';
import { cells, regions, sampler } from '../sim/grid.js';
import { crustAt, heightAt, PLATES, CONES, IMPACTS } from '../sim/terrain.js';
import { clamp, lerp, smooth } from '../sim/core.js';
import { caveUniforms } from '../land/cave/caves.js';
import { holeUniforms } from '../land/cave/holes.js';
import { HOLES } from '../land/cave/hole-shader.js';
import { ROCK } from '../land/rock-shader.js';
import { RIDGE_WEATHER } from '../land/ridge/shape.js';
import { num } from '../land/shader-number.js';
import { SHAPE } from '../land/patch/patch-shader.js';
import { GRID } from '../land/patch/patch-shape.js';
import { shapeMaterial } from '../land/patch/patch-store.js';
import { RidgeView } from '../land/ridge/ridge-view.js';
import { NOISE, LAND_UNIFORMS, AIR_UNIFORMS, AIR, LIGHT } from './glsl.js';

const TRAIL = 2.6;
const MAP_W = 160,
  MAP_H = 80;
const V3 = THREE.Vector3;

const texels = (() => {
  const list = [];
  let a = 0,
    b = 0;
  for (let y = 0; y < MAP_H; y++) {
    for (let x = 0; x < MAP_W; x++) {
      const lat = ((y + 0.5) / MAP_H - 0.5) * Math.PI,
        lon = ((x + 0.5) / MAP_W) * 2 * Math.PI - Math.PI;
      const d = [Math.cos(lat) * Math.cos(lon), Math.sin(lat), Math.cos(lat) * Math.sin(lon)];
      const c = sampler(cells, d, a),
        r = sampler(regions, d, b);
      a = c.ids[0];
      b = r.ids[0];
      list.push({ c, r });
    }
  }

  return list;
})();

export function hsl(h, s, l) {
  const c = new THREE.Color().setHSL(
    ((h % 1) + 1) % 1,
    clamp(s),
    clamp(l),
    THREE.LinearSRGBColorSpace,
  );

  return new V3(c.r * c.r, c.g * c.g, c.b * c.b);
}

export function starColor(T) {
  const t = T / 100;
  const r = t <= 66 ? 1 : clamp(1.292 * Math.pow(t - 60, -0.1332));
  const g = t <= 66 ? clamp(0.39 * Math.log(t) - 0.632) : clamp(1.13 * Math.pow(t - 60, -0.0755));
  const b = t >= 66 ? 1 : t <= 19 ? 0 : clamp(0.543 * Math.log(t - 10) - 1.196);

  return new V3(r ** 1.7, g ** 1.7, b ** 1.7);
}

export function faceDir(f, u, v, out = [0, 0, 0]) {
  const a = Math.tan((u * Math.PI) / 4),
    b = Math.tan((v * Math.PI) / 4),
    l = 1 / Math.sqrt(1 + a * a + b * b);
  switch (f) {
    case 0:
      out[0] = l;
      out[1] = b * l;
      out[2] = -a * l;
      break;
    case 1:
      out[0] = -l;
      out[1] = b * l;
      out[2] = a * l;
      break;
    case 2:
      out[0] = a * l;
      out[1] = l;
      out[2] = -b * l;
      break;
    case 3:
      out[0] = a * l;
      out[1] = -l;
      out[2] = b * l;
      break;
    case 4:
      out[0] = a * l;
      out[1] = b * l;
      out[2] = l;
      break;
    default:
      out[0] = -a * l;
      out[1] = b * l;
      out[2] = -l;
  }

  return out;
}

const CLIMATE = `
uniform sampler2D uMapA; uniform sampler2D uMapB; uniform vec4 uTemp; uniform vec4 uWater;
vec2 mapUv(vec3 d){ return vec2(atan(d.z,d.x)*.1591549431+.5,asin(clamp(d.y,-1.,1.))*.3183098862+.5); }
float tempAt(float y,float h){ return uTemp.x+uTemp.y*(.33333-y*y)-uTemp.z*max(0.,h-max(uWater.x,-.6)); }
`;

const LAND_VERT = `
precision highp float; precision highp int;
uniform float uRadius; uniform float uRelief;
${AIR_UNIFORMS}${SHAPE}${AIR}
varying vec3 vRidge; varying vec3 vDir; varying vec3 vPos; varying vec3 vN; varying float vH; varying vec3 vAir; varying vec3 vSee; varying vec3 vSunC;
void main(){
  if(aSlot<0.){ gl_Position=vec4(2.,2.,2.,1.); return; }
  uvec4 shape=shapeHere();
  vec3 d=faceDir(aPatch.w,aPatch.xy+aGrid.xy*aPatch.z);
  vN=normalOf(shape); vRidge=ridgeOf(shape);
  vDir=d; vH=heightOf(shape); float drop=aGrid.z*aPatch.z*uRadius*.06;
  vPos=d*(uRadius+vH*uRelief-drop);
  vec3 v=vPos-uCam; float l=length(v); vAir=air(uCam,v/l,l,6,vSee); vSunC=sunlight(vPos);
  gl_Position=projectionMatrix*modelViewMatrix*vec4(vPos,1.);
}`;

const LAND_FRAG = `
precision highp float; precision highp int;
uniform float uRadius; uniform float uRelief; uniform float uTime;
${LAND_UNIFORMS}${AIR_UNIFORMS}${LIGHT}${NOISE}${ROCK}${HOLES}${CLIMATE}
uniform vec3 uRockA; uniform vec3 uRockB; uniform vec3 uSand; uniform vec3 uSoil; uniform vec4 uHeat; uniform float uClouds;
varying vec3 vRidge; varying vec3 vDir; varying vec3 vPos; varying vec3 vN; varying float vH; varying vec3 vAir; varying vec3 vSee; varying vec3 vSunC;
void main(){
  vec3 d=normalize(vDir),n=normalize(vN); if(caveSpace(vPos)<-.04) discard; float dist=length(vPos-uCam);
  float px=dist*.0016/uRadius;
  float n1=noise3(d*13.,5),n2=noise3(d*61.,6)*smoothstep(.02,.004,px),n3=noise3(d*uRadius*.22,7)*smoothstep(90.,30.,dist),n4=noise3(d*uRadius*1.7,8)*smoothstep(26.,6.,dist);
  vec2 uv=mapUv(d+vec3(n1,n2,-n1)*.018); vec4 A=textureLod(uMapA,uv,0.),B=textureLod(uMapB,uv,0.);
  float above=vH-uWater.x,low=above-vRidge.x,T=tempAt(d.y,vH-vRidge.x*${num(1 - RIDGE_WEATHER)})+n1*4.+n2*2.5+n3*.8,wet=A.r;
  float slope=1.-dot(n,d);
  float grain=1.+n2*.22+n3*.2+n4*.3;
  float band=.5+.5*sin((vH*46.+n1*3.+n2*2.)*2.1);
  vec3 rock=mix(uRockA,uRockB,smoothstep(.2,.8,band*.45+n1*.7+.3))*grain;
  float craggy=smoothstep(.1,.24,slope+n2*.05+n3*.03)*smoothstep(1100.,350.,dist); vec4 face=vec4(0.);
  if(craggy>0.){ vec4 big=rockFace(vPos,d,7.5,17),small=rockFace(vPos,d,2.6,18); face=mix(big,small,.35*smoothstep(160.,40.,dist)+.2*smoothstep(45.,18.,dist)); if(dist<34.) face=mix(face,rockFace(vPos,d,.95,19),.42*smoothstep(34.,12.,dist)); float layer=.5+.5*sin((vH*uRelief+n1*9.+big.w*5.)*.42); rock=mix(rock,rockColor(uRockA,uRockB,face,layer,1.+n3*.12+n4*.16),craggy); }
  vec3 flatC=mix(uSand,uSoil,smoothstep(.12,.42,wet+n2*.12));
  flatC=mix(flatC,uRockB*1.25,(1.-uWater.z)*.75);
  vec3 c=mix(flatC*grain,rock,smoothstep(.1,.24,slope+n2*.05+n3*.03));
  float green=B.a*smoothstep(.34,.14,slope+n3*.04)*smoothstep(.62,.36,low+n2*.06)*step(0.,above);
  float cover=smoothstep(.12,.62,green+n1*.28+n2*.24+n3*.12);
  vec3 leaf=B.rgb*(.72+.34*wet)*(1.+n2*.35+n3*.4+n4*.45);
  leaf=mix(leaf,leaf*vec3(1.35,1.18,.72)+vec3(.03,.02,0.),smoothstep(.45,.15,wet)*.8);
  leaf=mix(leaf,leaf*${inShader(RIDGE_LEAF_TINT)}+${inShader(RIDGE_LEAF_LIFT)},vRidge.y*.7);
  c=mix(c,leaf,cover*.94);
  float trail=smoothstep(1.75,1.2,vRidge.z+n3*.8+n4*.4)*vRidge.y; c=mix(c,mix(uSand,uSoil,.45)*(.82+n4*.5+n3*.2),trail*.8);
  float shore=smoothstep(.028,.006,abs(above)+n3*.004)*uWater.y; c=mix(c,uSand*1.12*grain,shore*(1.-smoothstep(.12,.3,slope)));
  if(above<0.&&uWater.y>.5) c=mix(c,uSand*.55*grain,.6);
  float snow=smoothstep(271.5,266.,T+slope*26.)*smoothstep(.02,.12,wet+uWater.w*.7)*uWater.z;
  c=mix(c,vec3(.60,.66,.75)*(1.+n3*.05+n2*.12),snow*step(above,9.));
  vec3 m=normalize(n+(vec3(n4,n3,-n4)*.22+vec3(n3,-n4,n2)*.12)*(1.-snow*.7)+face.xyz*craggy*(1.-cover)*(1.-snow*.85)*.85);
  float shade=shadowAt(vPos+n*.12)*(1.-coverAt(A.b)*uClouds*.55);
  vec3 col=lit(c,m,vPos,vSunC,shade,.0)+c*vSunC*craggy*max(dot(d,uSun),0.)*(.13+.05*face.w);
  float glow=0.;
  if(uHeat.x>.01){ float cr=abs(noise3(d*7.+vec3(n1)*.6,31))+abs(noise3(d*23.,32))*.5+abs(n2)*.25; float hx=min(uHeat.x,1.); cr=min(cr,(abs(noise3(d*uRadius*.03+n1,33))*1.5+abs(n3)*.35)*mix(1.,3.,smoothstep(200.,900.,dist))); glow=pow(smoothstep(.3*hx+.14,0.,cr),1.5)*smoothstep(0.,.3,hx)*1.5; col=mix(col,(col*.05+vec3(.01,.006,.005)),smoothstep(.02,.3,hx)); }
  if(uHeat.y>.02) for(int i=0;i<${CONES};i++){ float q=sqrt(max(0.,2.*(1.-dot(uCone[i].xyz,d))))/uCone[i].w; if(q<.7){ float run=smoothstep(.1,.0,abs(noise3(d*34.,40+i))+q*.09)*smoothstep(.62,.1,q); glow+=(smoothstep(.115,.05,q)+run*.75)*uHeat.y*uConeA[i]*1.5; } }
  col+=mix(vec3(1.3,.13,.012),vec3(2.6,.75,.12),clamp(glow-.55,0.,1.))*glow*(1.+.25*sin(uTime*1.3+n1*20.)+n3*.3);
  if(above<0.&&uWater.y>.5) col*=mix(vec3(1.),vec3(.25,.55,.62),clamp(-above*12.,0.,1.));
  gl_FragColor=vec4(col*vSee+vAir,1.);
}`;

const SEA_VERT = `
precision highp float; precision highp int;
uniform float uRadius; uniform float uRelief; uniform float uTime; uniform vec4 uWater;
${AIR_UNIFORMS}${SHAPE}${NOISE}${AIR}
varying vec3 vDir; varying vec3 vPos; varying float vH; varying vec3 vAir; varying vec3 vSee; varying vec3 vSunC;
void main(){
  if(aSlot<0.){ gl_Position=vec4(2.,2.,2.,1.); return; }
  vec3 d=faceDir(aPatch.w,aPatch.xy+aGrid.xy*aPatch.z); vDir=d;
  vH=bedOf(shapeHere());
  float r=uRadius+uWater.x*uRelief,w=0.; float cell=aPatch.z*uRadius*.025;
  if(cell<2.5) w=(noise3(d*uRadius*.11+uTime*.25,90)*.5+noise3(d*uRadius*.31-uTime*.4,91)*.22)*smoothstep(0.,.05,uWater.x-vH);
  vPos=d*(r+w-aGrid.z*aPatch.z*uRadius*.02);
  vec3 v=vPos-uCam; float l=length(v); vAir=air(uCam,v/l,l,6,vSee); vSunC=sunlight(vPos);
  gl_Position=projectionMatrix*modelViewMatrix*vec4(vPos,1.);
}`;

const SEA_FRAG = `
precision highp float; precision highp int;
uniform float uRadius; uniform float uRelief; uniform float uTime; uniform vec4 uHeat; uniform vec3 uSeaCol; uniform float uClouds; uniform float uUnder;
${AIR_UNIFORMS}${LIGHT}${NOISE}${CLIMATE}
varying vec3 vDir; varying vec3 vPos; varying float vH; varying vec3 vAir; varying vec3 vSee; varying vec3 vSunC;
void main(){
  vec3 d=normalize(vDir),v=vPos-uCam; float dist=length(v); v/=dist;
  float deep=(uWater.x-vH); if(deep<-.03) discard;
  vec4 A=textureLod(uMapA,mapUv(d),0.);
  float fine=smoothstep(260.,40.,dist),n1=noise3(d*17.,5),n2=noise3(d*70.,6);
  vec3 p=d*uRadius; float a=noise3(p*.5+uTime*.5,92)*fine,b=noise3(p*.5-uTime*.45+9.,93)*fine,c1=noise3(p*1.9+uTime*.9,94)*smoothstep(60.,8.,dist),far=noise3(d*140.+uTime*.05,95);
  vec3 n=normalize(d+vec3(a,b,-a)*.16+vec3(c1,-c1,b)*.09+vec3(far,-far,n2)*.022);
  float shade=shadowAt(vPos)*(1.-coverAt(A.b)*uClouds*.6);
  float f=.02+.98*pow(1.-clamp(dot(-v,n),0.,1.),5.); f*=.75;
  float depth=clamp(deep*uRelief/18.,0.,1.);
  vec3 body=mix(uSeaCol*2.2+vec3(.012,.06,.055),uSeaCol*.8,sqrt(depth));
  vec3 L=lit(body,d,vPos,vSunC,shade,.15);
  vec3 h=normalize(uSun-v); float sp=pow(max(dot(n,h),0.),mix(1400.,260.,fine))*mix(.5,1.,fine);
  vec3 col=mix(L,skyAt(d)*1.5+vSunC*.05,f)+vSunC*sp*shade*2.2;
  float foam=smoothstep(.55,.95,.5+.5*sin(deep*uRelief*1.7-uTime*1.1+n2*5.+a*3.))*smoothstep(3.2,.2,deep*uRelief)*fine; col+=lit(vec3(.75),d,vPos,vSunC,shade,.2)*foam*.6;
  float alpha=mix(.5,.985,smoothstep(0.,.55,depth)); alpha=max(alpha,f); alpha=max(alpha,foam*.7);
  float T=tempAt(d.y,uWater.x)+n1*5.+n2*3.; float ice=smoothstep(268.,264.5,T);
  if(ice>0.){ float cr=smoothstep(.0,.05,abs(noise3(d*38.+n1,96)))*mix(1.,smoothstep(0.,.03,abs(noise3(d*uRadius*.09,97))),fine); vec3 ic=mix(vec3(.16,.33,.44),vec3(.52,.62,.71),cr)*(1.+n2*.08); col=mix(col,lit(ic,normalize(d+vec3(a,b,-a)*.02),vPos,vSunC,shade,.0),ice); alpha=mix(alpha,1.,ice); }
  if(uHeat.x>.2){ float k=smoothstep(.2,.5,uHeat.x),cr=abs(noise3(d*9.+uTime*.01,31))+abs(n2)*.4; col=mix(col,vec3(.05,.02,.015)+mix(vec3(1.1,.1,.01),vec3(2.3,.6,.08),smoothstep(.12,.0,cr))*smoothstep(.34,.03,cr),k); alpha=mix(alpha,1.,k); }
  gl_FragColor=vec4((col*vSee+vAir),alpha);
}`;

const SKY_VERT = `varying vec3 vPos; void main(){ vPos=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`;
const SKY_FRAG = `
precision highp float;
${AIR_UNIFORMS}${AIR}
varying vec3 vPos;
void main(){ vec3 see; vec3 d=normalize(vPos-uCam); float b=dot(uCam,d),q=b*b-dot(uCam,uCam)+uAir.x*uAir.x*.985; float far=1e7; if(q>0.&&-b-sqrt(q)>0.) far=-b-sqrt(q);
  vec3 c=openSky(uCam,d,far,14,see); gl_FragColor=vec4(c,dot(see,vec3(.3333))); }`;

const CLOUD_FRAG = `
precision highp float; precision highp int;
uniform float uTime; uniform vec4 uCloud; uniform float uRadius;
${AIR_UNIFORMS}${LIGHT}${NOISE}${CLIMATE}${AIR}
varying vec3 vPos;
float puff(vec3 d,float t){ vec3 q=d*uCloud.y; q+=.6*vec3(noise3(q*.7+t,51),noise3(q*.7-t,52),0.); return noise3(q+t,53)*.55+noise3(q*2.3-t,54)*.27+noise3(q*5.1+t*2.,55)*.15; }
void main(){
  vec3 d=normalize(vPos),v=vPos-uCam; float dist=length(v); v/=dist; float t=uTime*.012;
  float lat=asin(clamp(d.y,-1.,1.)); vec4 A=textureLod(uMapA,mapUv(d),0.);
  float cov=clamp(coverAt(A.b)*uCloud.x,0.,1.); if(cov<.02) discard;
  float n=puff(d,t); n+=(noise3(d*uRadius*.055+t*3.,56)*.12+noise3(d*uRadius*.14+t*4.,57)*.06)*smoothstep(1800.,300.,dist);
  float den=smoothstep(.5-.94*cov,.84-.84*cov,n+.06); if(den<.01) discard;
  float s=puff(normalize(d+uSun*.022),t); float self=exp(-max(0.,s-n+.25)*2.1)*mix(1.,.55,A.g);
  vec3 see; vec3 a=air(uCam,v,dist,5,see); vec3 sc=sunlight(vPos);
  float below=step(length(uCam),length(vPos)); float day=smoothstep(-.1,.25,dot(d,uSun));
  float silver=pow(max(dot(v,uSun),0.),8.)*(1.-den)*below;
  vec3 base=mix(vec3(1.),uCloudTint(),.0);
  vec3 c=sc*(self*mix(1.,.55,below)*max(.18,dot(d,uSun)*.6+.45)+silver*1.6)*1.25+skyAt(d)*(.95-.28*below*den)+vec3(.012,.014,.02)+uFlash*vec3(1.5,1.6,2.)*den;
  c*=mix(1.,.62,A.g*den*below); 
  float edge=smoothstep(0.,.13,abs(dot(v,d)))*uCloud.z;
  if(uBody.w>.5&&below<.5){ vec3 ab=uBody.xyz-uCam; float L=length(ab); float r=length(cross(vPos-uCam,ab/L))/L; edge*=mix(smoothstep(.2,.62,r),1.,smoothstep(900.,2400.,L)); }
  gl_FragColor=vec4(c*see+a,den*edge*.96);
}`.replace('vec3 base=mix(vec3(1.),uCloudTint(),.0);', '');

function patchGeometry(n) {
  const g = new THREE.InstancedBufferGeometry(),
    pos = [],
    idx = [],
    w = n + 1;
  for (let j = 0; j <= n; j++) {
    for (let i = 0; i <= n; i++) {
      pos.push(i / n, j / n, 0);
    }
  }

  for (let j = 0; j < n; j++) {
    for (let i = 0; i < n; i++) {
      const a = j * w + i;
      idx.push(a, a + 1, a + w + 1, a, a + w + 1, a + w);
    }
  }

  const rim = [];
  for (let i = 0; i < n; i++) {
    rim.push(i);
  }

  for (let j = 0; j < n; j++) {
    rim.push(j * w + n);
  }

  for (let i = n; i > 0; i--) {
    rim.push(n * w + i);
  }

  for (let j = n; j > 0; j--) {
    rim.push(j * w);
  }

  const base = pos.length / 3;
  for (const r of rim) {
    pos.push(pos[r * 3], pos[r * 3 + 1], 1);
  }

  rim.forEach((r, k) => {
    const m = (k + 1) % rim.length;
    idx.push(r, base + k, base + m, r, base + m, rim[m]);
  });
  g.setAttribute('aGrid', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('position', g.getAttribute('aGrid'));
  g.setIndex(idx);

  return g;
}

const MAX_PATCH = 420;
const shellGeo = new THREE.IcosahedronGeometry(1, 18);

export class PlanetView {
  constructor(crust, light, patches = null) {
    this.patches = patches;
    this.crust = crust;
    this.group = new THREE.Group();
    this.mapA = this.tex();
    this.mapB = this.tex();
    const m3 = () => Array.from({ length: PLATES }, () => new THREE.Matrix3()),
      v3 = () => Array.from({ length: PLATES }, () => new V3());
    const land = {
      uSeed: { value: crust.seed },
      uM: { value: m3() },
      uC: { value: v3() },
      uV: { value: v3() },
      uBase: { value: crust.plates.map((p) => p.base) },
      uCone: { value: crust.cones.map((c) => new THREE.Vector4(...c.d, c.w)) },
      uConeA: { value: crust.cones.map((c) => c.a) },
      uHit: { value: Array.from({ length: IMPACTS }, () => new THREE.Vector4(0, 1, 0, 0.1)) },
      uHitA: { value: new Array(IMPACTS).fill(0) },
      uShape: { value: new THREE.Vector4() },
      uForm: { value: new V3() },
    };
    this.ridge = new RidgeView();
    this.air = {
      uSun: { value: new V3(1, 0, 0) },
      uSunCol: { value: new V3(1, 1, 1) },
      uRay: { value: new V3() },
      uHazeCol: { value: new V3(1, 1, 1) },
      uAir: { value: new THREE.Vector4(1000, 60, 1200, 1) },
      uHaze: { value: 0 },
      uCam: { value: new V3() },
      uNight: { value: 0 },
      uClear: { value: 0 },
    };
    this.climate = {
      uMapA: { value: this.mapA },
      uMapB: { value: this.mapB },
      uTemp: { value: new THREE.Vector4() },
      uWater: { value: new THREE.Vector4() },
    };
    this.light = { ...light, uSkyCol: { value: new V3() } };
    this.common = {
      uRadius: { value: 1500 },
      uRelief: { value: 150 },
      uTime: light.uTime,
      uHeat: { value: new THREE.Vector4() },
      uClouds: { value: 1 },
      uUnder: { value: 0 },
    };
    const all = {
      ...land,
      ...this.ridge.uniforms,
      ...holeUniforms(),
      ...caveUniforms(),
      ...this.air,
      ...this.climate,
      ...this.light,
      ...this.common,
      uShapes: { value: patches?.texture ?? null },
    };
    this.u = Object.assign(all, {
      uRockA: { value: new V3() },
      uRockB: { value: new V3() },
      uSand: { value: new V3() },
      uSoil: { value: new V3() },
      uSeaCol: { value: new V3() },
      uCloud: { value: new THREE.Vector4(1, 3.2, 1, 0) },
    });
    const mat = (vertexShader, fragmentShader, o = {}) =>
      new THREE.ShaderMaterial({ uniforms: this.u, vertexShader, fragmentShader, ...o });
    this.shapes = shapeMaterial(this.u);
    this.geo = patchGeometry(GRID);
    this.patch = new THREE.InstancedBufferAttribute(new Float32Array(MAX_PATCH * 4), 4);
    this.slot = new THREE.InstancedBufferAttribute(new Float32Array(MAX_PATCH), 1);
    this.geo.setAttribute('aPatch', this.patch);
    this.geo.setAttribute('aSlot', this.slot);
    const mesh = (g, m, order) => {
      const x = new THREE.Mesh(g, m);
      x.frustumCulled = false;
      x.renderOrder = order;
      this.group.add(x);

      return x;
    };
    this.sky = mesh(
      shellGeo,
      mat(SKY_VERT, SKY_FRAG, {
        side: THREE.BackSide,
        transparent: true,
        depthWrite: false,
        depthTest: true,
        blending: THREE.CustomBlending,
        blendSrc: THREE.OneFactor,
        blendDst: THREE.SrcAlphaFactor,
        blendEquation: THREE.AddEquation,
      }),
      1,
    );
    this.land = mesh(this.geo, mat(LAND_VERT, LAND_FRAG), 0);
    this.sea = mesh(
      this.geo,
      mat(SEA_VERT, SEA_FRAG, { transparent: true, side: THREE.DoubleSide }),
      20,
    );
    this.clouds = mesh(
      shellGeo,
      mat(
        SKY_VERT.replace('vPos=position', 'vPos=(modelMatrix*vec4(position,1.)).xyz').replace(
          'varying',
          'varying',
        ),
        CLOUD_FRAG,
        { transparent: true, depthWrite: false, side: THREE.DoubleSide },
      ),
      30,
    );
    this.clouds.material.vertexShader = `uniform float uShell; varying vec3 vPos; void main(){ vPos=position*uShell; gl_Position=projectionMatrix*modelViewMatrix*vec4(vPos,1.); }`;
    this.sky.material.vertexShader = `uniform float uShellSky; varying vec3 vPos; void main(){ vPos=position*uShellSky; gl_Position=projectionMatrix*modelViewMatrix*vec4(vPos,1.); }`;
    this.u.uShell = { value: 1600 };
    this.u.uShellSky = { value: 1900 };
    if (crust.ringSize) {
      this.addRing(crust);
    }

    this.count = 0;
  }

  tex() {
    const t = new THREE.DataTexture(
      new Uint8Array(MAP_W * MAP_H * 4),
      MAP_W,
      MAP_H,
      THREE.RGBAFormat,
    );
    t.wrapS = THREE.RepeatWrapping;
    t.minFilter = t.magFilter = THREE.LinearFilter;
    t.needsUpdate = true;

    return t;
  }

  addRing(p) {
    const g = new THREE.RingGeometry(1, 1.62, 128, 1),
      uv = g.attributes.uv,
      q = g.attributes.position;
    for (let i = 0; i < uv.count; i++) {
      uv.setXY(i, (Math.hypot(q.getX(i), q.getY(i)) - 1) / 0.62, 0);
    }

    const m = new THREE.ShaderMaterial({
      uniforms: {
        ...this.air,
        uTint: { value: hsl(p.tint[0] * 0.15 + 0.04, 0.3, 0.7) },
        uRadius: this.common.uRadius,
      },
      transparent: true,
      side: THREE.DoubleSide,
      depthWrite: false,
      vertexShader: `varying vec2 vUv; varying vec3 vP; void main(){ vUv=uv; vP=(modelMatrix*vec4(position,1.)).xyz; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
      fragmentShader: `precision highp float; uniform vec3 uTint; uniform vec3 uSunCol; varying vec2 vUv; void main(){ float x=vUv.x; float a=.5+.5*sin(x*61.+sin(x*23.)*2.); a*=.55+.45*sin(x*190.); a*=smoothstep(0.,.06,x)*smoothstep(1.,.9,x)*(1.-.85*smoothstep(.03,.0,abs(x-.58))); gl_FragColor=vec4(uTint*uSunCol*.8,clamp(a,0.,1.)*.75); }`,
    });
    this.ring = new THREE.Mesh(g, m);
    this.ring.rotation.x = Math.PI / 2;
    this.ring.renderOrder = 25;
    this.group.add(this.ring);
  }

  update(p, opt = {}) {
    this.p = p;
    this.shape = JSON.stringify([p.shape, p.radius, p.relief]);
    const u = this.u,
      K = (this.K = crustAt(this.crust, p.shape));
    for (let i = 0; i < PLATES; i++) {
      u.uM.value[i].set(...K.m[i]);
      u.uC.value[i].set(...K.c[i]);
      u.uV.value[i].set(...K.v[i]);
    }

    u.uShape.value.set(p.shape.uplift, p.shape.rough, p.shape.pits, p.shape.cones);
    u.uForm.value.set(p.shape.mesa || 0, p.shape.spire || 0, p.shape.dune || 0);
    for (let i = 0; i < IMPACTS; i++) {
      const q = p.shape.impacts[i];
      u.uHitA.value[i] = q ? q.a : 0;
      if (q) {
        u.uHit.value[i].set(...q.d, q.w);
      }
    }

    u.uRadius.value = p.radius;
    u.uRelief.value = p.relief;
    const ocean = p.sea > -5 ? 1 : 0;
    u.uWater.value.set(
      ocean ? p.sea : -9,
      ocean,
      clamp(p.press * 6) * clamp(p.water * 30),
      clamp(p.water * 3),
    );
    u.uTemp.value.set(p.T, p.grad, p.lapse, 0);
    u.uHeat.value.set(clamp(p.magma, 0, 1.2), clamp(p.volc * 0.9 - 0.12, 0, 1.4), 0, 0);
    const [a, b, c] = p.tint;
    u.uRockA.value.copy(hsl(0.02 + 0.09 * a, 0.2 + 0.35 * b, 0.38 + 0.2 * c));
    u.uRockB.value.copy(hsl(0.03 + 0.12 * b, 0.14 + 0.25 * c, 0.3 + 0.18 * a));
    u.uSand.value.copy(hsl(0.06 + 0.07 * c, 0.42 + 0.2 * a, 0.62));
    u.uSoil.value.copy(hsl(0.05 + 0.05 * a, 0.42, 0.36));
    const hue = p.foliage > 0.6 ? 0.62 : 0.55;
    u.uSeaCol.value.copy(hsl(hue + 0.03 + 0.05 * (b - 0.5), 0.8, 0.165));
    if (p.look && p.look.rock) {
      const L = p.look;
      u.uRockA.value.copy(hsl(...L.rock));
      u.uRockB.value.copy(hsl(...L.rock2));
      u.uSand.value.copy(hsl(...L.sand));
      u.uSoil.value.copy(hsl(L.rock[0] * 0.6 + L.sand[0] * 0.4, L.rock[1], 0.34));
      u.uSeaCol.value.copy(hsl(...L.sea));
    }

    const thick = Math.pow(Math.max(0, p.press), 0.6),
      co2 = clamp(p.co2 / 1.6),
      blue = new V3(0.048, 0.125, 0.33);
    const odd =
      c > 0.8 ? new V3(0.1, 0.075, 0.2) : c < 0.16 ? new V3(0.045, 0.16, 0.17) : blue.clone();
    if (p.look && p.look.sky) {
      odd.set(...p.look.sky);
    }

    u.uRay.value
      .copy(odd)
      .lerp(new V3(0.16, 0.12, 0.07), co2 * 0.85)
      .multiplyScalar(clamp(thick, 0, 2.2));
    this.baseHaze =
      clamp(0.01 + 0.025 * thick + 0.34 * co2 * clamp(p.press / 3), 0, 0.7) * clamp(p.press * 8) +
      p.dust * 1.6;
    this.hazeCol = new V3(1, 0.97, 0.92)
      .lerp(new V3(0.98, 0.6, 0.28), clamp(co2 + (1 - clamp(p.water * 20)) * 0.6))
      .lerp(new V3(0.5, 0.42, 0.36), clamp(p.dust * 1.2));
    const top = p.radius + Math.max(ocean ? p.sea : -0.25, -0.3) * p.relief;
    const H = p.radius * 0.036 * Math.pow(p.g, -0.3);
    u.uAir.value.set(top, H, top + H * 6.5, clamp(p.press * 4));
    u.uShellSky.value = (top + H * 6.5) * 1.02;
    this.cloudR = p.radius + p.relief * 0.95 + 70;
    u.uShell.value = this.cloudR;
    this.sea.visible = ocean > 0 || p.magma > 0.2;
    if (!ocean && p.magma > 0.2) {
      u.uWater.value.set(-0.12, 1, 0, 0);
    }

    this.sky.visible = p.press > 0.0008 || p.dust > 0.01;
    this.air.uAir.value.w = p.press;
    if (this.ring) {
      this.ring.scale.setScalar(p.radius * p.ring);
    }

    if (opt.maps !== false) {
      this.paint(p, opt.live);
    }
  }

  paint(p, live) {
    const A = this.mapA.image.data,
      B = this.mapB.image.data,
      moist = p.moist,
      veg = p.veg;
    const pal = new Float32Array(regions.n * 3),
      rgb = new THREE.Color();
    for (let r = 0; r < regions.n; r++) {
      rgb.setHSL(veg[r * 3 + 1] - 0.035, 0.5, 0.42, THREE.LinearSRGBColorSpace);
      pal[r * 3] = rgb.r ** 2;
      pal[r * 3 + 1] = rgb.g ** 2;
      pal[r * 3 + 2] = rgb.b ** 2;
    }

    for (let k = 0; k < texels.length; k++) {
      const { c, r } = texels[k];
      let m = 0,
        cl = 0,
        ra = 0;
      for (let i = 0; i < c.ids.length; i++) {
        const w = c.w[i],
          j = c.ids[i];
        m += w * moist[j];
        if (live) {
          cl += w * live.cloud[j];
          ra += w * live.rain[j];
        }
      }

      if (!live) {
        cl = p.cloudy * smooth(0.02, 0.75, m) * 1.05;
        ra = m * 0.3;
      }

      let x = 0,
        y = 0,
        z = 0,
        g = 0,
        gw = 0;
      for (let i = 0; i < r.ids.length; i++) {
        const w = r.w[i],
          j = r.ids[i],
          q = w * (veg[j * 3] + 0.001);
        gw += q;
        x += q * pal[j * 3];
        y += q * pal[j * 3 + 1];
        z += q * pal[j * 3 + 2];
        g += w * veg[j * 3];
      }

      const o = k * 4;
      A[o] = m * 255;
      A[o + 1] = clamp(ra) * 255;
      A[o + 2] = clamp(cl) * 255;
      A[o + 3] = 255;
      B[o] = (x / gw) * 255;
      B[o + 1] = (y / gw) * 255;
      B[o + 2] = (z / gw) * 255;
      B[o + 3] = clamp(g) * 255;
    }

    this.mapA.needsUpdate = this.mapB.needsUpdate = true;
  }

  // making the ridges is slow, so only the planet in view gets them
  settleRidges() {
    this.ridge.settle(this.p, this.K);
  }

  isHole(x, y, z, high) {
    return !!this.caves?.isHole([x, y, z], high);
  }

  // nothing tall grows on a ridge trail or in front of a cave, so the way in is seen
  isWay(x, y, z, path) {
    return path < TRAIL || !!this.caves?.isInFront([x, y, z]);
  }

  groundAt(x, y, z) {
    const base = heightAt(this.K, x, y, z);
    const { lift, path } = this.ridge.at(x, y, z, base);

    return {
      high: this.p.radius + (base + lift) * this.p.relief,
      airy: base + lift * RIDGE_WEATHER,
      path,
    };
  }

  height(x, y, z) {
    return this.groundAt(x, y, z).high;
  }

  get seaR() {
    return this.p.sea > -5 ? this.p.radius + this.p.sea * this.p.relief : 0;
  }

  // the shape of the land stays the same until its plates, its sea or its ridges move
  landNow() {
    if (this.ridge.key !== this.drawnRidge || this.shape !== this.drawnShape) {
      this.drawnRidge = this.ridge.key;
      this.drawnShape = this.shape;
      this.landId = this.patches.newLand();
    }

    return this.landId;
  }

  lod(cam, frustum, sharp) {
    const R = this.p.radius,
      top = R + this.p.relief * 1.6,
      D = cam.length(),
      out = [];
    const hidden =
      D > R
        ? Math.acos(clamp((R - this.p.relief * 0.5) / D)) +
          Math.acos(clamp((R - this.p.relief * 0.5) / top))
        : 4;
    const sphere = new THREE.Sphere(),
      d = [0, 0, 0],
      cx = cam.x / D,
      cy = cam.y / D,
      cz = cam.z / D;
    const visit = (f, u, v, s, level) => {
      faceDir(f, u + s / 2, v + s / 2, d);
      const reach = s * 0.62 + 0.002,
        ang = Math.acos(clamp(d[0] * cx + d[1] * cy + d[2] * cz, -1, 1));
      if (ang - reach > hidden) {
        return;
      }

      sphere.center.set(d[0] * R, d[1] * R, d[2] * R);
      sphere.radius = R * reach + this.p.relief * 1.7;
      if (frustum && !frustum.intersectsSphere(sphere)) {
        return;
      }

      const near = Math.max(
        1,
        Math.hypot(
          R * Math.max(0, ang - reach * 0.8),
          Math.max(0, D - R - this.p.relief * (level > 3 ? 0.9 : 0.4)),
        ),
      );
      const min = level < 1 && D < R * 40;
      if ((min || s * R * 0.785 * sharp > near) && level < 8 && out.length < MAX_PATCH - 8) {
        const h = s / 2;
        visit(f, u, v, h, level + 1);
        visit(f, u + h, v, h, level + 1);
        visit(f, u, v + h, h, level + 1);
        visit(f, u + h, v + h, h, level + 1);
      } else if (out.length < MAX_PATCH) {
        out.push([u, v, s, f]);
      }
    };
    for (let f = 0; f < 6; f++) {
      visit(f, -1, -1, 2, 0);
    }

    out.forEach((patch, i) => this.patch.array.set(patch, i * 4));
    this.patches.place(
      {
        land: this.landNow(),
        material: this.shapes,
        patches: out,
        details: out.map(([, , size]) => 0.5 / ((size * 0.785) / GRID)),
      },
      this.slot.array,
    );
    this.patch.needsUpdate = this.slot.needsUpdate = true;
    this.geo.instanceCount = this.count = out.length;
  }

  dispose() {
    this.geo.dispose();
    this.shapes.dispose();
    this.ridge.dispose();
    this.mapA.dispose();
    this.mapB.dispose();
    this.group.traverse((o) => o.material && o.material.dispose());
  }
}

const GAS_FRAG = `
precision highp float; precision highp int; varying vec3 vDir; varying vec3 vPos; varying vec3 vAir; varying vec3 vSee; varying vec3 vSunC;
uniform vec3 uBandA; uniform vec3 uBandB; uniform vec3 uBandC; uniform vec4 uGas; uniform float uTime; ${AIR_UNIFORMS}${LIGHT}${NOISE}
void main(){ vec3 d=normalize(vDir); float lat=asin(clamp(d.y,-1.,1.)),jet=sin(lat*uGas.x*1.7)*.35; float a=uTime*.006*jet; vec3 q=vec3(d.x*cos(a)-d.z*sin(a),d.y,d.x*sin(a)+d.z*cos(a)); int s=int(uGas.w);
  float w=noise3(vec3(q.x*3.,q.y*9.,q.z*3.),s)*.5+noise3(vec3(q.x*8.,q.y*22.,q.z*8.),s+1)*.28+noise3(vec3(q.x*19.,q.y*50.,q.z*19.),s+2)*.14;
  float t=lat*uGas.x+w*uGas.y*3.; float b=.5+.5*sin(t),e=.5+.5*sin(t*2.7+1.3); vec3 c=mix(uBandB,uBandA,smoothstep(.15,.8,b)); c=mix(c,uBandC,smoothstep(.62,1.,e)*.6);
  float n=noise3(q*vec3(34.,80.,34.)+w*3.,s+3); c*=1.+.16*n;
  vec3 eye=normalize(vec3(cos(uGas.z*6.28),-.38,sin(uGas.z*6.28))); vec2 o=vec2(dot(q-eye,normalize(vec3(-eye.z,0.,eye.x))),(q.y-eye.y)*1.9); float r=length(o)/.2; if(r<1.6&&dot(q,eye)>0.){ float sw=.5+.5*sin(r*13.-atan(o.y,o.x)*2.+n*2.); vec3 k=mix(uBandB*vec3(1.25,.7,.6),uBandC,sw*.55); c=mix(c,k,smoothstep(1.25,.75,r)); }
  float pole=smoothstep(.75,1.,abs(d.y)); c=mix(c,uBandB*.7,pole*.6); vec3 col=lit(c,d,vPos,vSunC,1.,.12); gl_FragColor=vec4(col*vSee+vAir,1.); }`;
const GAS_VERT = `varying vec3 vDir; varying vec3 vPos; varying vec3 vAir; varying vec3 vSee; varying vec3 vSunC; uniform float uRadius; ${AIR_UNIFORMS}${AIR}
void main(){ vDir=normalize(position); vPos=vDir*uRadius; vec3 v=vPos-uCam; float l=length(v); vAir=air(uCam,v/l,l,6,vSee); vSunC=sunlight(vPos); gl_Position=projectionMatrix*modelViewMatrix*vec4(vPos,1.); }`;
const ballGeo = new THREE.IcosahedronGeometry(1, 40);

export class GasView extends PlanetView {
  constructor(crust, light, look) {
    super(crust, light);
    const v = (c) => ({ value: hsl(...c) });
    Object.assign(this.u, {
      uBandA: v(look.bands[0]),
      uBandB: v(look.bands[1]),
      uBandC: v(look.bands[2]),
      uGas: { value: new THREE.Vector4(look.freq, look.swirl, look.storm, crust.seed % 9000) },
    });
    this.ball = new THREE.Mesh(
      ballGeo,
      new THREE.ShaderMaterial({
        uniforms: this.u,
        vertexShader: GAS_VERT,
        fragmentShader: GAS_FRAG,
      }),
    );
    this.ball.frustumCulled = false;
    this.group.add(this.ball);
    this.tint = hsl(look.bands[0][0], 0.6, 0.5);
  }

  update(p) {
    super.update(p, { maps: false });
    this.land.visible = this.sea.visible = false;
    this.u.uRay.value
      .copy(this.tint)
      .multiplyScalar(0.5)
      .add(new V3(0.02, 0.03, 0.05));
    this.baseHaze = 0.05;
    this.hazeCol = new V3(1, 0.95, 0.88);
    const H = p.radius * 0.014;
    this.u.uAir.value.set(p.radius, H, p.radius + H * 6.5, 1);
    this.u.uShellSky.value = (p.radius + H * 6.5) * 1.02;
    this.sky.visible = true;
  }

  paint() {}

  height() {
    return this.p.radius;
  }

  settleRidges() {}

  lod() {
    this.geo.instanceCount = this.count = 0;
  }
}
export { lerp };
