import * as THREE from '../../vendor/three/three.module.min.js';
import { GLOW, inShader } from '../../art/model-colors.js';

const DROP = [
  [1, 0],
  [1, -0.14],
  [0.94, -0.36],
  [0.8, -0.6],
  [0.56, -0.83],
  [0.28, -0.96],
  [0, -1],
];
const DOWN = new THREE.Vector3(0, -1, 0);

const dropShape = () =>
  new THREE.LatheGeometry(
    DROP.map(([x, y]) => new THREE.Vector2(x, y)),
    20,
  );

const glowMaterial = () =>
  new THREE.ShaderMaterial({
    uniforms: { uTime: { value: 0 }, uPower: { value: 0 }, uWarp: { value: 0 } },
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    vertexShader: `varying float vFar; varying vec3 vSide; varying vec3 vPlace; varying vec3 vAxis;
      void main(){ vAxis=normalMatrix*vec3(0.,1.,0.); vFar=-position.y; vec4 place=modelViewMatrix*vec4(position,1.); vPlace=place.xyz; vSide=normalMatrix*normal; gl_Position=projectionMatrix*place; }`,
    fragmentShader: `precision highp float; varying float vFar; varying vec3 vSide; varying vec3 vPlace; varying vec3 vAxis; uniform float uTime,uPower,uWarp;
      void main(){ vec3 see=normalize(vPlace); float soft=pow(abs(dot(normalize(vSide),see)),2.),near=1.-clamp(vFar,0.,1.),aside=1.-.8*pow(abs(dot(normalize(vAxis),see)),2.);
        vec3 fire=mix(${inShader(GLOW.edge)},${inShader(GLOW.core)},soft*near); gl_FragColor=vec4(mix(fire,${inShader(GLOW.warp)},uWarp*.8)*soft*near*aside*1.6*uPower*(.94+.06*sin(uTime*23.)),1.); }`,
  });

export class EngineGlow {
  constructor(ports) {
    const shape = dropShape();
    this.material = glowMaterial();
    this.group = new THREE.Group();
    this.group.visible = false;

    for (const { at, toward, wide, long } of ports) {
      const mesh = new THREE.Mesh(shape, this.material);
      mesh.position.set(...at);
      mesh.quaternion.setFromUnitVectors(DOWN, new THREE.Vector3(...toward).normalize());
      mesh.scale.set(wide, long, wide);
      mesh.frustumCulled = false;
      mesh.renderOrder = 41;
      this.group.add(mesh);
    }
  }

  burn(power, { time, warp = 0 }) {
    this.group.visible = power > 0.04;
    this.material.uniforms.uTime.value = time;
    this.material.uniforms.uPower.value = Math.min(1, power);
    this.material.uniforms.uWarp.value = warp;
  }
}
