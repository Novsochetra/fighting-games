import { LAVA_CRUST, LAVA_HOT, LAVA_SEAM, LAVA_WARM } from '../../art/cave-colors.js';
import { inShader } from '../../art/model-colors.js';
import * as THREE from '../../vendor/three/three.module.min.js';
import { AIR_UNIFORMS, LIGHT, NOISE } from '../../view/glsl.js';
import { CAVE_LIGHT } from './cave-light-shader.js';

const VERTEX = `varying vec3 vPos; varying vec2 vFlat; void main(){ vFlat=position.xy; vPos=(modelMatrix*vec4(position,1.)).xyz; gl_Position=projectionMatrix*viewMatrix*vec4(vPos,1.); }`;

const FRAGMENT = `
precision highp float; precision highp int; uniform float uTime; uniform vec3 uPool; uniform float uMolten; uniform vec4 uPoolSeen; uniform vec4 uPoolSeenB; uniform float uWide;
${AIR_UNIFORMS}${LIGHT}${NOISE}${CAVE_LIGHT}
varying vec3 vPos; varying vec2 vFlat;
void main(){
  vec3 up=normalize(vPos),sight=vPos-uCam; float dist=length(sight); sight/=dist; float time=uTime;
  float swell=noise3(vPos*.55+time*.22,81),ripple=noise3(vPos*.55-time*.19+7.,82),fine=noise3(vPos*2.1+time*.5,83)*smoothstep(50.,10.,dist);
  vec3 facing=normalize(up+vec3(swell,ripple,-swell)*.1+vec3(fine,-fine,ripple)*.05);

  vec4 ray=beamAt(vPos,uPoolSeen,uPoolSeenB,swell+ripple); float beam=ray.w,rim=length(vFlat)/uWide,fres=.04+.96*pow(1.-max(dot(-sight,facing),0.),5.);
  float web=1.-abs(noise3(vPos*.8+vec3(time*.16,ripple*.8,0.),84))*2.6,net=pow(max(web,0.),4.);

  vec3 col;
  if(uMolten>.5){
    float crust=noise3(vPos*.42+time*.03,85)+.55*noise3(vPos*1.1-time*.05,86),hot=smoothstep(.02,-.3,crust);
    col=mix(${inShader(LAVA_CRUST)},mix(${inShader(LAVA_WARM)},${inShader(LAVA_HOT)},hot),smoothstep(-.02,.1,hot))+${inShader(LAVA_SEAM)}*pow(1.-abs(crust),6.)*.4;
  } else {
    vec3 deep=uPool*(.16+.2*(1.-rim*rim))*(.8+.2*uGlowPulse.x); col=deep+uPool*net*.3*(1.-rim*.5);
    col+=uSunCol*beam*(uPool*.22+.03)+uSunCol*beam*net*.16;
    vec3 halfway=normalize(ray.xyz-sight); col+=uSunCol*beam*pow(max(dot(facing,halfway),0.),220.)*3.; col+=fres*(uPool*.5+uSkyCol*.5*beam);
    col+=lampOn(uPool*.4,facing,vPos);
  }

  float edge=smoothstep(1.,.9,rim); gl_FragColor=vec4(col,mix(.0,mix(.8,.96,fres),edge)); if(uMolten>.5) gl_FragColor.a=1.;
}`;

export const poolMaterial = (uniforms) =>
  new THREE.ShaderMaterial({
    uniforms,
    vertexShader: VERTEX,
    fragmentShader: FRAGMENT,
    transparent: true,
    side: THREE.DoubleSide,
  });
