import * as THREE from '../../vendor/three/three.module.min.js';
import { NOISE } from '../../view/glsl.js';

const SIDES = 36;
const LONGEST = 74;
const LEAST_POWER = 0.05;

const VERTEX = `
precision highp float; uniform vec3 uAt; uniform vec3 uOut; uniform vec3 uRayWay; uniform float uWide; uniform float uLong;
varying vec3 vPos; varying vec3 vSide; varying float vDown;
void main(){
  vec3 east=normalize(cross(abs(uOut.y)<.9?vec3(0.,1.,0.):vec3(1.,0.,0.),uOut)),north=cross(uOut,east),rim=east*position.x+north*position.z;
  vDown=position.y; vPos=uAt+rim*uWide*(.9+.1*position.y)-uRayWay*uLong*position.y; vSide=normalize(rim-uRayWay*dot(rim,uRayWay));
  gl_Position=projectionMatrix*viewMatrix*vec4(vPos,1.);
}`;

const FRAGMENT = `
precision highp float; precision highp int; uniform vec3 uCam; uniform vec3 uColor; uniform float uTime; uniform vec3 uRayWay; ${NOISE}
varying vec3 vPos; varying vec3 vSide; varying float vDown;
void main(){
  vec3 sight=normalize(vPos-uCam),across=normalize(sight-uRayWay*dot(sight,uRayWay)); float soft=pow(abs(dot(normalize(vSide),across)),2.4);
  float dust=.72+.55*noise3(vPos*.24+vec3(uTime*.06,-uTime*.04,0.),91)+.3*noise3(vPos*.9+uTime*.1,92);
  gl_FragColor=vec4(uColor*soft*dust*smoothstep(0.,.05,vDown)*smoothstep(1.,.45,vDown),1.);
}`;

function tubeShape() {
  const shape = new THREE.CylinderGeometry(1, 1, 1, SIDES, 1, true);

  return shape.translate(0, 0.5, 0);
}

export class Beam {
  constructor({ at, out, wide }, { uCam, uTime }) {
    this.uniforms = {
      uAt: { value: new THREE.Vector3(...at) },
      uOut: { value: new THREE.Vector3(...out) },
      uWide: { value: wide * 0.96 },
      uLong: { value: LONGEST },
      uColor: { value: new THREE.Vector3() },
      uCam,
      uRayWay: { value: new THREE.Vector3(0, 1, 0) },
      uTime,
    };

    this.mesh = new THREE.Mesh(
      tubeShape(),
      new THREE.ShaderMaterial({
        uniforms: this.uniforms,
        vertexShader: VERTEX,
        fragmentShader: FRAGMENT,
        transparent: true,
        depthWrite: false,
        side: THREE.DoubleSide,
        blending: THREE.AdditiveBlending,
      }),
    );
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 42;
  }

  shine({ ray, color, power }) {
    this.mesh.visible = ray.w > LEAST_POWER;
    this.uniforms.uRayWay.value.copy(ray);
    this.uniforms.uColor.value.copy(color).multiplyScalar(power * ray.w);
  }
}
