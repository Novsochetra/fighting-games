import * as THREE from '../vendor/three/three.module.min.js';
import { DUST, MIST } from '../art/landing-dust.js';
import { clamp, lerp, smooth } from '../sim/core.js';

const PUFFS = 130;
const RISE_PACE = 3;
const SETTLE_PACE = 1.4;
const AT_NIGHT = 0.04;
const BY_DAY = 0.62;

const material = () =>
  new THREE.ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uPower: { value: 0 },
      uScale: { value: 900 },
      uColor: { value: new THREE.Vector3() },
    },
    transparent: true,
    depthWrite: false,
    vertexShader: `attribute vec3 aSeed; uniform float uTime,uPower,uScale; varying float vThick;
      void main(){ float age=fract(uTime*(.5+.35*aSeed.y)+aSeed.z),angle=aSeed.x*6.2832,far=2.+age*(7.+6.*aSeed.y);
        vec4 place=modelViewMatrix*vec4(cos(angle)*far,.2+age*(.8+1.6*aSeed.z),sin(angle)*far,1.);
        vThick=uPower*smoothstep(0.,.12,age)*(1.-age)*(1.-age); gl_PointSize=min((1.2+3.4*age)*uScale/max(1.,-place.z),420.); gl_Position=projectionMatrix*place; }`,
    fragmentShader: `precision highp float; uniform vec3 uColor; varying float vThick;
      void main(){ float edge=length(gl_PointCoord-.5)*2.; float soft=1.-smoothstep(0.,1.,edge); if(soft*vThick<.004) discard; gl_FragColor=vec4(uColor,soft*vThick*.42); }`,
  });

export class LandingDust {
  constructor(random = Math.random) {
    const seeds = Float32Array.from({ length: PUFFS * 3 }, random);
    const shape = new THREE.BufferGeometry();
    shape.setAttribute('position', new THREE.BufferAttribute(new Float32Array(PUFFS * 3), 3));
    shape.setAttribute('aSeed', new THREE.BufferAttribute(seeds, 3));

    this.mesh = new THREE.Points(shape, material());
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 40;
    this.clear();
  }

  clear() {
    this.power = 0;
    this.mesh.visible = false;
  }

  lieAt(ground, quat, isWater) {
    this.mesh.position.copy(ground);
    this.mesh.quaternion.copy(quat);
    this.tint = isWater ? MIST : DUST;
  }

  update(dt, { wanted, time, pixels, sun, sunUp }) {
    const pace = wanted > this.power ? RISE_PACE : SETTLE_PACE;
    this.power += (wanted - this.power) * clamp(dt * pace);
    this.mesh.visible = this.power > 0.02;

    const { uTime, uPower, uScale, uColor } = this.mesh.material.uniforms;
    uTime.value = time;
    uPower.value = this.power;
    uScale.value = pixels;
    const light = lerp(AT_NIGHT, BY_DAY, smooth(-0.12, 0.3, sunUp));
    uColor.value
      .set(...this.tint)
      .multiply(sun)
      .multiplyScalar(light);
  }
}
