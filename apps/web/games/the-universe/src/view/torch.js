import * as THREE from '../vendor/three/three.module.min.js';
import { TORCH_BEAM } from '../art/water-light.js';

const LENGTH = 22;
const WIDTH = 5.6;
const AIR_GLOW = 0.05;
const WATER_GLOW = 0.2;

const DOWN = new THREE.Vector3(0, -1, 0);

function beamShape() {
  const cone = new THREE.ConeGeometry(1, 1, 40, 1, true);
  cone.translate(0, -0.5, 0);
  cone.scale(WIDTH, LENGTH, WIDTH);

  return cone;
}

const beamMaterial = () =>
  new THREE.ShaderMaterial({
    uniforms: { uColor: { value: new THREE.Color(...TORCH_BEAM) }, uGlow: { value: 0 } },
    transparent: true,
    depthWrite: false,
    side: THREE.DoubleSide,
    blending: THREE.AdditiveBlending,
    vertexShader: `varying float vFar; varying vec3 vSide; varying vec3 vPlace;
      void main(){ vFar=-position.y/${LENGTH}.; vec4 place=modelViewMatrix*vec4(position,1.); vPlace=place.xyz; vSide=normalize(normalMatrix*normal); gl_Position=projectionMatrix*place; }`,
    fragmentShader: `precision highp float; uniform vec3 uColor; uniform float uGlow; varying float vFar; varying vec3 vSide; varying vec3 vPlace;
      void main(){ float soft=pow(abs(dot(normalize(vSide),normalize(vPlace))),2.6); float fade=pow(1.-vFar,2.)*smoothstep(0.,.03,vFar); gl_FragColor=vec4(uColor*uGlow*soft*fade,1.); }`,
  });

export class Torch {
  constructor() {
    this.mesh = new THREE.Mesh(beamShape(), beamMaterial());
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 43;
    this.mesh.visible = false;
  }

  shine({ from, toward, power, isUnder }) {
    this.mesh.visible = power > 0.02;
    this.mesh.position.copy(from);
    this.mesh.quaternion.setFromUnitVectors(DOWN, toward);
    this.mesh.material.uniforms.uGlow.value = power * (isUnder ? WATER_GLOW : AIR_GLOW);
  }
}
