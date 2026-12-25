import { FROST, ICE_FLOOR, ICE_WALL } from '../../art/cave-colors.js';
import { inShader } from '../../art/model-colors.js';
import * as THREE from '../../vendor/three/three.module.min.js';
import { AIR, AIR_UNIFORMS, LIGHT, NOISE } from '../../view/glsl.js';
import { ROCK } from '../rock-shader.js';
import { num } from '../shader-number.js';
import { CAVE_LIGHT } from './cave-light-shader.js';
import { LIP } from './cave-shape.js';

const VARYINGS = `
varying vec3 vPos; varying vec3 vN; varying vec4 vInner; varying vec4 vToward; varying vec4 vSeenA; varying vec4 vSeenB; varying float vDepth; varying float vFrost; varying vec3 vAir; varying vec3 vSee; varying vec3 vSunC;
`;

const VERTEX = `
precision highp float; precision highp int;
${AIR_UNIFORMS}${AIR}${VARYINGS}
attribute vec4 aInner; attribute vec4 aToward; attribute vec4 aSeenA; attribute vec4 aSeenB; attribute float aDepth; attribute float aFrost;
void main(){
  vPos=position; vN=normal; vInner=aInner; vToward=aToward; vSeenA=aSeenA; vSeenB=aSeenB; vDepth=aDepth; vFrost=aFrost;
  vec3 sight=vPos-uCam; float far=length(sight); vAir=air(uCam,sight/far,far,4,vSee); vSunC=sunlight(vPos);
  gl_Position=projectionMatrix*modelViewMatrix*vec4(vPos,1.);
}`;

const FRAGMENT = `
precision highp float; precision highp int;
uniform float uTime; uniform vec3 uRockA; uniform vec3 uRockB; uniform vec3 uSand; uniform vec3 uSoil; uniform vec3 uStone; uniform vec3 uGlowA; uniform vec3 uGlowB; uniform vec3 uLeaf; uniform vec4 uKind;
${AIR_UNIFORMS}${LIGHT}${NOISE}${ROCK}${CAVE_LIGHT}${VARYINGS}
void main(){
  vec3 sight=vPos-uCam; float dist=length(sight); if(vDepth<-(${num(LIP)}+dist*.004)) discard;
  sight/=dist; vec3 up=normalize(vPos),facing=normalize(vN); if(!gl_FrontFacing) facing=-facing;
  float lean=dot(facing,up),near=smoothstep(46.,12.,dist),broad=noise3(vPos*.16,61),rough=noise3(vPos*.7,62)*smoothstep(120.,40.,dist),grain=noise3(vPos*3.1,63)*near;

  float ground=smoothstep(.62,.86,lean+rough*.12);
  vec4 big=rockFace(vPos,up,5.2,17),small=rockFace(vPos,up,1.7,18),face=mix(big,small,.42*smoothstep(90.,25.,dist));
  vec4 stones=rockFace(vPos,up,.8,20); float pebble=near*smoothstep(.62,.7,stones.w);

  float layer=.5+.5*sin((length(vPos)+broad*3.+big.w*2.)*1.05);
  vec3 stone=rockColor(uRockA,uRockB,face,layer,(1.+rough*.05+grain*.05)*(1.+(stones.w-.5)*.42*near)); stone=mix(vec3(dot(stone,vec3(.33))),stone,.42)*uStone;
  vec3 dirt=mix(uSoil,uSand,.3+broad*.35)*uStone*(.62+.3*big.w+.34*small.w+grain*.07); dirt=mix(vec3(dot(dirt,vec3(.33))),dirt,.62); dirt=mix(dirt,stone,pebble*.45);

  vec3 base=mix(stone,dirt,ground*.8*(1.-uKind.y));
  float moss=max(uKind.x,vFrost)*smoothstep(.2,.5,vInner.x+rough*.12+broad*.1)*smoothstep(-.1,.5,lean+grain*.2); base=mix(base,mix(uLeaf,${inShader(FROST)}*1.5,vFrost)*(.34+.34*small.w+.34*stones.w*near+grain*.06),moss*.92);
  vec3 bumpy=normalize(facing+mix(face.xyz*.95+stones.xyz*.4*near,face.xyz*.2+stones.xyz*near*(.18+pebble*.3),ground)*(1.-moss*.6)+vec3(grain,-rough,rough)*.05);
  if(uKind.y>.5){ float ice=smoothstep(.0,.5,broad+.35); base=mix(base,mix(${inShader(ICE_WALL)},${inShader(ICE_FLOOR)},ground)*(.8+.35*face.w),.55+.4*ice); }

  vec4 beam=beamAt(vPos,vSeenA,vSeenB,broad+rough); beam=mix(beam,vec4(uSun,1.),smoothstep(.4,-.1,vDepth));
  vec3 col=caveLit(base,bumpy,vPos,vInner,vToward,beam,vSunC);

  float rim=pow(1.-max(dot(-sight,bumpy),0.),4.),wet=.1+.5*smoothstep(.1,.5,broad)+uKind.y*.7; col+=rim*wet*(vInner.yzw*uGlowPulse.x*.9+uSkyCol*vInner.x*.7);
  vec3 halfway=normalize(beam.xyz-sight); col+=vSunC*beam.w*pow(max(dot(bumpy,halfway),0.),60.)*wet*.6;

  float vein=smoothstep(.045,.0,abs(noise3(vPos*.21+rough*.12,71)))*smoothstep(.05,.4,noise3(vPos*.08,72));
  if(uKind.z>.5) col+=uGlowA*vein*(.55+.45*sin(uTime*.7+broad*12.))*.55;
  vec4 speck=rockFace(vPos,up,.13,19); col+=mix(uGlowA,uGlowB,speck.y+.5)*step(.484,speck.x)*uKind.w*(1.-ground)*(.5+.5*sin(uTime*1.7+speck.z*40.))*smoothstep(26.,10.,dist)*.9;

  col=mix(col,(vInner.yzw*.32+uSkyCol*vInner.x*.3)*.5+uGlowA*.004,1.-exp(-dist*.003));
  gl_FragColor=vec4(col*vSee+vAir*mix(.2,1.,smoothstep(.0,.5,vInner.x)),1.);
}`;

export const rockMaterial = (uniforms) =>
  new THREE.ShaderMaterial({
    uniforms,
    vertexShader: VERTEX,
    fragmentShader: FRAGMENT,
    side: THREE.DoubleSide,
  });
