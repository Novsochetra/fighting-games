import * as THREE from '../vendor/three/three.module.min.js';
import { DROP } from '../art/water-light.js';
import { bubbleFrom, moveDrops, splashFrom } from '../motion/drops.js';

const MOST = 220;
const BUBBLES_A_SECOND = 14;

const material = () =>
  new THREE.ShaderMaterial({
    uniforms: { uColor: { value: new THREE.Color(...DROP) }, uScale: { value: 900 } },
    transparent: true,
    depthWrite: false,
    vertexShader: `attribute vec2 aLook; uniform float uScale; varying float vFade;
      void main(){ vFade=aLook.y; vec4 place=modelViewMatrix*vec4(position,1.); gl_PointSize=clamp(aLook.x*uScale/max(.3,-place.z),1.5,60.); gl_Position=projectionMatrix*place; }`,
    fragmentShader: `precision highp float; uniform vec3 uColor; varying float vFade;
      void main(){ float edge=length(gl_PointCoord-.5)*2.; if(edge>1.) discard; float rim=smoothstep(.45,.95,edge); gl_FragColor=vec4(uColor*(.6+rim),(.16+.6*rim)*vFade); }`,
  });

export class Spray {
  constructor() {
    const shape = new THREE.BufferGeometry();
    shape.setAttribute('position', new THREE.BufferAttribute(new Float32Array(MOST * 3), 3));
    shape.setAttribute('aLook', new THREE.BufferAttribute(new Float32Array(MOST * 2), 2));

    this.mesh = new THREE.Points(shape, material());
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 42;
    this.clear();
  }

  clear() {
    this.drops = [];
    this.owed = 0;
    this.mesh.visible = false;
  }

  splash(at, up, strength) {
    this.add(splashFrom(at.toArray(), up.toArray(), strength, Math.random));
  }

  breathe(at, up, effort, dt) {
    this.owed += dt * BUBBLES_A_SECOND * effort;

    while (this.owed >= 1) {
      this.owed -= 1;
      this.add([bubbleFrom(at.toArray(), up.toArray(), Math.random)]);
    }
  }

  add(drops) {
    this.drops = [...this.drops, ...drops].slice(-MOST);
  }

  update(dt, { up, sea, pixels }) {
    this.drops = moveDrops(this.drops, { up: up.toArray(), sea, dt });
    this.mesh.visible = this.drops.length > 0;
    this.mesh.material.uniforms.uScale.value = pixels;

    const { position, aLook } = this.mesh.geometry.attributes;
    this.drops.forEach(({ at, size, age, life }, i) => {
      position.setXYZ(i, ...at);
      aLook.setXY(i, size, 1 - age / life);
    });
    position.needsUpdate = aLook.needsUpdate = true;
    this.mesh.geometry.setDrawRange(0, this.drops.length);
  }
}
