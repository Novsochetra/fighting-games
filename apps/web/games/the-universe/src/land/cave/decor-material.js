import { ICE_DECOR, STEM } from '../../art/cave-colors.js';
import { inShader } from '../../art/model-colors.js';
import * as THREE from '../../vendor/three/three.module.min.js';
import { AIR, AIR_UNIFORMS, LIGHT } from '../../view/glsl.js';
import { CAVE_LIGHT } from './cave-light-shader.js';

const VARYINGS = `
varying vec3 vPos; varying vec3 vN; varying vec4 vInner; varying vec4 vToward; varying vec4 vSeenA; varying vec4 vSeenB; varying vec3 vTint; varying float vTip; varying float vBeat; varying vec3 vAir; varying vec3 vSee; varying vec3 vSunC;
`;

const VERTEX = `
precision highp float; precision highp int; uniform float uTime;
${AIR_UNIFORMS}${AIR}${VARYINGS}
attribute vec4 iInner; attribute vec4 iToward; attribute vec4 iSeenA; attribute vec4 iSeenB; attribute vec4 iTint; attribute float aTip;
void main(){
  vec4 place=instanceMatrix*vec4(position,1.); vPos=place.xyz; vN=normalize(mat3(instanceMatrix)*normal); vInner=iInner; vToward=iToward; vSeenA=iSeenA; vSeenB=iSeenB; vTint=iTint.rgb; vTip=aTip; vBeat=.8+.2*sin(uTime*1.1+iTint.a*40.);
  vec3 sight=vPos-uCam; float far=length(sight); vAir=air(uCam,sight/far,far,2,vSee); vSunC=sunlight(vPos);
  gl_Position=projectionMatrix*modelViewMatrix*place;
}`;

const FRAGMENT = `
precision highp float; precision highp int;
uniform vec3 uRockA; uniform vec3 uRockB; uniform vec3 uStone; uniform vec4 uGlowing; uniform vec4 uKind;
${AIR_UNIFORMS}${LIGHT}${CAVE_LIGHT}${VARYINGS}
void main(){
  if(between(vPos,gl_FragCoord.xy)||hush(gl_FragCoord.xy)>smoothstep(.8,3.4,distance(vPos,uCam))) discard;

  vec3 sight=normalize(vPos-uCam),facing=normalize(vN); if(!gl_FrontFacing) facing=-facing;

  vec3 stone=mix(uRockA,uRockB,.35+.4*vTip)*(.8+.4*vTip); stone=mix(vec3(dot(stone,vec3(.33))),stone,.42)*uStone; stone=mix(stone,${inShader(ICE_DECOR)}*(.75+.35*vTip),uKind.y*.75);
  vec3 base=mix(stone,mix(${inShader(STEM)},vTint*.55,smoothstep(.0,.3,vTip)),uGlowing.x);

  vec3 col=caveLit(base,facing,vPos,vInner,vToward,beamAt(vPos,vSeenA,vSeenB,0.),vSunC);
  float rim=pow(1.-abs(dot(sight,facing)),2.),facet=.72+.42*dot(facing,normalize(vec3(.4,.8,.45)));
  col+=vTint*vBeat*facet*(uGlowing.y+uGlowing.z*vTip*vTip+uGlowing.w*rim);
  col+=rim*(1.-uGlowing.x)*vInner.yzw*.35;

  gl_FragColor=vec4(col*vSee+vAir*mix(.2,1.,smoothstep(.0,.5,vInner.x)),1.);
}`;

const GLOW = {
  spike: [0, 0, 0, 0],
  stump: [0, 0, 0, 0],
  rubble: [0, 0, 0, 0],
  crystal: [1, 0.1, 0.62, 0.7],
  mushroom: [1, 0.02, 0.5, 0.14],
  shelf: [1, 0.05, 0.7, 0.2],
};

export const decorMaterial = (uniforms, kind) =>
  new THREE.ShaderMaterial({
    uniforms: { ...uniforms, uGlowing: { value: new THREE.Vector4(...GLOW[kind]) } },
    vertexShader: VERTEX,
    fragmentShader: FRAGMENT,
    side: THREE.DoubleSide,
  });
