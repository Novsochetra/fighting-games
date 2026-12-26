import * as THREE from '../vendor/three/three.module.min.js';
import { propMaterial } from './flora.js';
import { clamp } from '../sim/core.js';
import { sculptCraft } from './craft/craft.js';
import { ENGINES } from './craft/engines.js';
import { CORE, LEGS } from './craft/gear.js';
import { craftLook } from './craft/look.js';
import { EngineGlow } from './sculpt/engine-glow.js';
import { ionFlame } from './sculpt/ion-flame.js';

export { CORE } from './craft/gear.js';

const V3 = THREE.Vector3;

const ENGINE_PORTS = ENGINES.map(({ x, y, end, size }) => ({
  at: [x, y + CORE, end - 0.02],
  toward: [0, 0, -1],
  wide: size * 0.84,
  long: size * 0.84,
}));

const LIFT_PORTS = LEGS.map(([x, along]) => ({
  at: [x * 0.6, CORE - 1, along * 0.75],
  toward: [0, -1, 0],
  wide: 0.4,
  long: 1,
}));

export class Ship {
  constructor(light, colors) {
    this.flat = {
      uSun: { value: new V3(0.3, 0.6, 0.75).normalize() },
      uSunCol: { value: new V3(2.1, 2, 1.9) },
      uRay: { value: new V3() },
      uHazeCol: { value: new V3(1, 1, 1) },
      uAir: { value: new THREE.Vector4(1, 1, 1.1, 0) },
      uHaze: { value: 0 },
      uCam: { value: new V3() },
      uNight: { value: 0 },
      uClear: { value: 0 },
      ...light,
      uShadowOn: { value: 0 },
      uShadowMap: { value: null },
      uSkyCol: { value: new V3(0.1, 0.13, 0.19) },
      uLamp: { value: 0 },
      uBody: { value: new THREE.Vector4(0, 0, 0, 0) },
      uBeam: { value: new THREE.Vector3() },
      uFlash: { value: 0 },
    };
    this.own = {
      uBase: { value: new V3() },
      uDrive: { value: 0 },
      uHull: colors.uHull,
      uTrim: colors.uTrim,
    };
    this.anim = new THREE.InstancedBufferAttribute(new Float32Array(4), 4);
    const geo = sculptCraft().geometry();
    geo.setAttribute('iAnim', this.anim);
    this.mat = propMaterial(this.flat, {
      base: true,
      wrap: '.08',
      uniforms: this.own,
      ...craftLook,
    });
    this.mesh = new THREE.InstancedMesh(geo, this.mat, 1);
    this.mesh.frustumCulled = false;
    this.mesh.setMatrixAt(0, new THREE.Matrix4());
    this.time = light.uTime;
    this.engines = new EngineGlow(ENGINE_PORTS, ionFlame());
    this.lift = new EngineGlow(LIFT_PORTS);
    this.group = new THREE.Group();
    this.group.add(this.mesh, this.engines.group, this.lift.group);
    this.gear = 1;
    this.power = 0;
    this.hover = 0;
    this.warp = 0;
  }

  use(shared) {
    Object.assign(this.mat.uniforms, shared || this.flat);
    if (!shared) {
      this.own.uBase.value.set(0, 0, 0);
    }
  }

  put(at, quat) {
    this.group.position.copy(at).addScaledVector(new V3(0, 1, 0).applyQuaternion(quat), -CORE);
    this.group.quaternion.copy(quat);
  }

  update(dt, { power = 0, hover = 0, gear = 1, warp = 0, planet = true }) {
    this.power += (power - this.power) * clamp(dt * 5);
    this.hover += (hover - this.hover) * clamp(dt * 5);
    this.gear += (gear - this.gear) * clamp(dt * 2.2);
    this.warp = warp;
    this.anim.array.set([0, this.gear, 0, 0]);
    this.anim.needsUpdate = true;
    this.own.uDrive.value = this.power;
    this.engines.burn(this.power, { time: this.time.value });
    this.engines.material.uniforms.uWarp.value = warp;
    this.lift.burn(this.hover, { time: this.time.value });
    this.group.updateMatrixWorld(true);
    if (planet) {
      this.own.uBase.value.copy(this.group.position);
    }
  }
}
