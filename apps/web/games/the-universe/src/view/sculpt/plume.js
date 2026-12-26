import * as THREE from '../../vendor/three/three.module.min.js';

const SIDES = 14;

const vertexShader = `uniform vec2 uReach; uniform float uPower,uWarp; varying vec3 vPlace; varying vec3 vEye; varying float vReach;
  void main(){ vReach=uReach.x+uReach.y*uPower+5.*uWarp; vPlace=position*vec3(1.,vReach,1.);
    vEye=(inverse(modelViewMatrix)*vec4(0.,0.,0.,1.)).xyz; gl_Position=projectionMatrix*modelViewMatrix*vec4(vPlace,1.); }`;

const fragmentShader = ({ widest, looks, gather, color, helpers }) => `precision highp float;
  uniform float uTime,uPower,uWarp; varying vec3 vPlace; varying vec3 vEye; varying float vReach;
  float hash(vec2 cell){ return fract(sin(dot(cell,vec2(12.9898,78.233)))*43758.5453); }
  ${helpers}
  void main(){
    vec3 ray=vPlace-vEye; float whole=length(ray); ray/=whole;
    float slant=max(dot(ray.xz,ray.xz),1e-4),middle=-dot(vEye.xz,ray.xz)/slant,aside=(vEye.x*ray.z-vEye.z*ray.x)/sqrt(slant);
    float reach=sqrt(max(${(widest ** 2).toFixed(3)}-aside*aside,0.)/slant),from=max(middle-reach,0.);
    if(vEye.y>0.) from=max(from,-vEye.y/min(ray.y,-1e-4)); else if(vEye.y<-vReach) from=max(from,(-vReach-vEye.y)/max(ray.y,1e-4));
    float stride=max(whole-from,0.)/${looks}.,at=from+stride*hash(gl_FragCoord.xy); vec3 light=vec3(0.);
    for(int i=0;i<${looks};i++){ vec3 here=vEye+ray*at; float far=clamp(-here.y/vReach,0.,1.);
      ${gather} at+=stride; }
    ${color}
    gl_FragColor=vec4(glow*(.35+.65*uPower+.1*uWarp)*(.95+.05*sin(uTime*41.)),1.); }`;

// every size is in nozzle widths, so a plume fits a nozzle of any size
export const plume = ({
  least,
  grows,
  widths: [start, end],
  looks,
  gather,
  color,
  helpers = '',
}) => ({
  shape: new THREE.CylinderGeometry(start, end, 1, SIDES, 1).translate(0, -0.5, 0),
  // its far side is drawn, so it still shows with the eye inside it
  material: new THREE.ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uPower: { value: 0 },
      uWarp: { value: 0 },
      uReach: { value: new THREE.Vector2(least, grows) },
    },
    side: THREE.BackSide,
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    vertexShader,
    fragmentShader: fragmentShader({ widest: Math.max(start, end), looks, gather, color, helpers }),
  }),
});
