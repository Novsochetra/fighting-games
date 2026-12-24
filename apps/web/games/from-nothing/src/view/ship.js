import * as THREE from '../vendor/three/three.module.min.js';
import { Mesher } from './mesher.js';
import { propMaterial, srgb } from './flora.js';
import { clamp, lerp } from '../sim/core.js';

const V3 = THREE.Vector3,
  HULL = 0,
  PAINT = 1,
  STRIPE = 2,
  GLASS = 3,
  LIGHT = 4;
export const CORE = 2.7;

function shipGeometry() {
  const m = new Mesher(),
    set = (part, paint, pen, extra = 0) => {
      m.tag = [part, extra, 0, paint];
      if (pen) {
        m.pen = pen;
      }
    },
    Y = CORE;
  const steel = [0.11, 0.12, 0.14],
    brass = srgb(0.1, 0.55, 0.5),
    cream = [1, 1, 1],
    warm = [2.8, 1.5, 0.55];
  const tube = (p, r, s, o) =>
      m.tube(
        p.map((q) => [q[0], q[1] + Y, q[2]]),
        r,
        s,
        o,
      ),
    blob = (c, r, d, q) => m.blob([c[0], c[1] + Y, c[2]], r, d, q);
  set(0, HULL, cream);
  tube(
    [
      [0, 0, -6.2],
      [0, 0.02, -5.4],
      [0, 0.05, -3.6],
      [0, 0.08, -1],
      [0, 0.05, 1.8],
      [0, -0.05, 4.2],
      [0, -0.18, 6.3],
      [0, -0.28, 7.7],
      [0, -0.32, 8.2],
    ],
    [1.0, 1.32, 1.62, 1.78, 1.66, 1.32, 0.86, 0.4, 0.04],
    18,
    { flat: 0.74 },
  );
  set(0, STRIPE);
  for (const [z, r] of [
    [-3.1, 1.69],
    [2.45, 1.6],
  ]) {
    tube(
      [
        [0, 0.055, z],
        [0, 0.055, z + 0.42],
      ],
      [r + 0.03, r - 0.02],
      18,
      { flat: 0.74 },
    );
  }

  set(0, PAINT, brass);
  for (const [z, r] of [
    [-3.5, 1.67],
    [-2.64, 1.72],
    [2.9, 1.57],
    [-5.35, 1.36],
  ]) {
    tube(
      [
        [0, 0.055, z],
        [0, 0.055, z + 0.13],
      ],
      [r + 0.05, r + 0.045],
      18,
      { flat: 0.75 },
    );
  }

  set(0, PAINT, brass);
  tube(
    [
      [0, 0.78, 2.7],
      [0, 0.86, 3.1],
      [0, 0.66, 4.9],
      [0, 0.4, 5.9],
    ],
    [0.86, 0.9, 0.7, 0.3],
    12,
    { flat: 0.6 },
  );
  set(0, GLASS, [1, 1, 1]);
  blob([0, 0.86, 4.0], 1, 2, [0.82, 0.82, 1.75]);
  set(0, HULL, cream);
  tube(
    [
      [0, 1.1, -4.6],
      [0, 1.36, -3.2],
      [0, 1.4, -0.6],
      [0, 1.25, 1.6],
      [0, 0.92, 2.6],
    ],
    [0.32, 0.62, 0.68, 0.6, 0.3],
    10,
    { flat: 0.7 },
  );
  for (const s of [-1, 1]) {
    for (let i = 0; i < 6; i++) {
      set(0, PAINT, brass);
      blob([s * (1.7 - Math.abs(i - 2) * 0.035), 0.24, -2.1 + i * 0.86], 0.24, 1, [0.42, 1, 1]);
      set(0, LIGHT, warm);
      blob([s * (1.79 - Math.abs(i - 2) * 0.035), 0.25, -2.1 + i * 0.86], 0.17, 1, [0.4, 1, 1]);
    }

    const wing = (paint, grow, a, b) => {
      set(0, paint, cream);
      const P = [],
        N = 6;
      for (let i = 0; i <= N; i++) {
        const t = lerp(a, b, i / N);
        P.push([s * (1.3 + 4.5 * t), -0.18 - 0.62 * t + 0.25 * t * t, -1.5 + 2.9 * t * t]);
      }

      tube(
        P,
        P.map((_, i) => lerp(1.55, 0.5, Math.pow(lerp(a, b, i / N), 0.8)) + grow),
        10,
        { flat: 0.1, up: [0, 1, 0] },
      );
    };
    wing(HULL, 0, 0, 0.8);
    wing(STRIPE, 0.02, 0.8, 1);
    set(0, PAINT, steel);
    tube(
      [
        [s * 5.75, -0.55, -0.1],
        [s * 5.8, -0.55, 1.4],
        [s * 5.8, -0.55, 3.3],
      ],
      [0.2, 0.25, 0.05],
      9,
    );
    set(0, LIGHT, s > 0 ? [0.3, 2.4, 1.1] : [2.6, 0.35, 0.2]);
    blob([s * 5.86, -0.42, 0.2], 0.12, 1);
    set(0, HULL, cream);
    tube(
      [
        [s * 0.95, 0.75, -3.6],
        [s * 1.4, 1.7, -4.7],
        [s * 1.65, 2.35, -5.7],
      ],
      [0.85, 0.6, 0.32],
      8,
      { flat: 0.13, up: [s * 0.9, -0.4, 0] },
    );
  }

  const R = 3.35,
    zr = -4.35;
  for (let i = 0; i < 3; i++) {
    const a = (i / 3) * 6.2832 + Math.PI / 2 + Math.PI;
    set(0, PAINT, steel);
    tube(
      [
        [Math.cos(a) * 1.1, Math.sin(a) * 0.9, zr],
        [Math.cos(a) * R, Math.sin(a) * R, zr],
      ],
      [0.3, 0.2],
      8,
      { flat: 0.45, up: [0, 0, 1] },
    );
  }

  const ring = (rad, thick, paint, pen, z = zr, part = 0) => {
    set(part, paint, pen);
    const n = 48,
      P = [];
    for (let i = 0; i <= n; i++) {
      const a = (i / n) * 6.28319;
      P.push([Math.cos(a) * rad, Math.sin(a) * rad, z]);
    }

    tube(
      P,
      P.map(() => thick),
      8,
      { up: [0, 0, 1] },
    );
  };
  ring(R, 0.3, HULL, cream);
  ring(R + 0.02, 0.2, PAINT, brass, zr + 0.26);
  ring(R - 0.02, 0.17, LIGHT, [0.45, 1.9, 2.3], zr - 0.27);
  for (let i = 0; i < 12; i++) {
    const a = (i / 12) * 6.28319;
    set(2, STRIPE);
    blob([Math.cos(a) * R, Math.sin(a) * R, zr], 0.36, 1, i % 3 ? [0.7, 0.7, 0.9] : [1, 1, 1.25]);
  }

  for (const [x, y, r] of [
    [0, 0.42, 0.62],
    [-0.68, -0.38, 0.5],
    [0.68, -0.38, 0.5],
  ]) {
    set(0, PAINT, steel);
    tube(
      [
        [x, y, -5.6],
        [x, y, -6.5],
        [x, y, -7.15],
      ],
      [r * 0.7, r * 0.72, r],
      14,
    );
    set(0, PAINT, brass);
    tube(
      [
        [x, y, -7.0],
        [x, y, -7.18],
      ],
      [r * 1.05, r * 1.08],
      14,
    );
    set(0, LIGHT, [2.7, 1.1, 0.35], 1);
    blob([x, y, -7.02], r * 0.82, 1, [1, 1, 0.22]);
  }

  set(0, PAINT, steel);
  tube(
    [
      [0, 1.9, -1.2],
      [0, 2.9, -1.5],
    ],
    [0.04, 0.015],
    5,
  );
  set(0, LIGHT, warm);
  blob([0, 2.95, -1.51], 0.08, 1);
  set(0, LIGHT, [3, 2.8, 2.3]);
  for (const s of [-1, 1]) {
    blob([s * 0.42, -0.42, 7.1], 0.13, 1);
  }

  for (const [x, z] of [
    [0, 4.4],
    [-2.1, -2.6],
    [2.1, -2.6],
  ]) {
    m.pivot = [x * 0.55, Y - 0.8, z];
    set(1, PAINT, steel);
    m.tube(
      [
        [x * 0.55, Y - 0.7, z],
        [x * 0.92, 1.2, z],
        [x, 0.25, z],
      ],
      [0.2, 0.15, 0.11],
      8,
    );
    set(1, PAINT, brass);
    m.tube(
      [
        [x * 0.6, Y - 0.6, z - 0.7],
        [x * 0.9, 1.15, z - 0.05],
      ],
      [0.08, 0.08],
      6,
    );
    set(1, PAINT, steel);
    m.blob([x, 0.12, z], 0.5, 1, [1, 0.28, 1.1]);
  }

  return m.geometry();
}

const LOOK = `if(vExt.w<.5) c=uHull*(.93+.07*step(.04,fract(vObj.z*1.15))*step(.035,fract(atan(vObj.x,vObj.y-2.7)*2.4))); else if(vExt.w>1.5&&vExt.w<2.5) c=uTrim;
  if(vExt.w>2.5&&vExt.w<3.5){ vec3 w=vPos+uBase,v=normalize(w-uCam),r=reflect(v,n),u=normalize(w); float h=dot(r,u); c=vec3(.012,.03,.04); glow=mix(vec3(.02,.03,.05),skyAt(u)*1.6+vec3(.015,.03,.045),smoothstep(-.1,.25,h))*(.35+.65*pow(1.-max(dot(-v,n),0.),2.))+vSunC*pow(max(dot(r,uSun),0.),90.)*2.2+vec3(.5,.3,.12)*.16; }
  if(vExt.w>3.5){ c=vec3(0.); glow=vCol*(vExt.y>.5?(.05+uDrive*1.1):.6); }`;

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
    const geo = shipGeometry();
    geo.setAttribute('iAnim', this.anim);
    this.mat = propMaterial(this.flat, {
      base: true,
      wrap: '.08',
      uniforms: this.own,
      attributes: 'attribute vec4 iAnim;',
      fragUniforms: 'uniform float uDrive; uniform vec3 uHull; uniform vec3 uTrim;',
      fragment: LOOK,
      vertex: `if(aExt.x>.5&&aExt.x<1.5){ p=mix(aPivot+(p-aPivot)*vec3(.35,.12,.8),p,iAnim.y); } else if(aExt.x>1.5){ float s=sin(iAnim.x),c=cos(iAnim.x); vec2 q=vec2(p.x,p.y-2.7); p.xy=vec2(q.x*c-q.y*s,q.x*s+q.y*c+2.7); n.xy=vec2(n.x*c-n.y*s,n.x*s+n.y*c); }`,
    });
    this.mesh = new THREE.InstancedMesh(geo, this.mat, 1);
    this.mesh.frustumCulled = false;
    this.mesh.setMatrixAt(0, new THREE.Matrix4());
    const cone = new THREE.ConeGeometry(1, 1, 16, 8, true);
    cone.rotateX(-Math.PI / 2);
    cone.translate(0, 0, -0.5);
    this.fire = new THREE.ShaderMaterial({
      uniforms: { uTime: light.uTime, uPower: { value: 0 }, uWarp: { value: 0 } },
      transparent: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
      side: THREE.DoubleSide,
      vertexShader:
        'varying float vT; uniform float uTime; void main(){ vT=-position.z; vec3 p=position; p.xy*=1.+.12*sin(uTime*47.+position.z*13.); gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.); }',
      fragmentShader:
        'precision highp float; varying float vT; uniform float uPower,uWarp,uTime; void main(){ float a=pow(1.-clamp(vT,0.,1.),1.8)*uPower*(.85+.15*sin(uTime*71.)); vec3 c=mix(mix(vec3(3.,.95,.25),vec3(3.2,2.6,1.9),smoothstep(.35,.0,vT)),vec3(.5,1.9,2.8),uWarp); gl_FragColor=vec4(c*a,1.); }',
    });
    this.flames = [
      [0, 0.42, 0.52],
      [-0.68, -0.38, 0.42],
      [0.68, -0.38, 0.42],
    ].map(([x, y, r]) => {
      const f = new THREE.Mesh(cone, this.fire);
      f.position.set(x, y + CORE, -7.05);
      f.userData.r = r;
      f.frustumCulled = false;
      f.renderOrder = 41;

      return f;
    });
    this.jets = [
      [0, 4.4],
      [-2.1, -2.6],
      [2.1, -2.6],
    ].map(([x, z]) => {
      const f = new THREE.Mesh(cone, this.fire);
      f.position.set(x * 0.7, CORE - 1, z * 0.8);
      f.rotation.x = -Math.PI / 2;
      f.frustumCulled = false;
      f.renderOrder = 41;

      return f;
    });
    this.group = new THREE.Group();
    this.group.add(this.mesh, ...this.flames, ...this.jets);
    this.spin = 0;
    this.gear = 1;
    this.power = 0;
    this.hover = 0;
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
    this.spin += dt * (0.25 + this.power * 2.4 + warp * 9);
    this.anim.array.set([this.spin, this.gear, 0, 0]);
    this.anim.needsUpdate = true;
    this.own.uDrive.value = this.power;
    this.fire.uniforms.uPower.value = Math.min(1, Math.max(this.power, this.hover) + 0.15);
    this.fire.uniforms.uWarp.value = warp;
    for (const f of this.flames) {
      f.visible = this.power > 0.03;
      f.scale.set(f.userData.r, f.userData.r, 1 + this.power * (5 + warp * 9));
    }

    for (const f of this.jets) {
      f.visible = this.hover > 0.04;
      f.scale.set(0.3, 0.3, 0.6 + this.hover * 4.6);
    }

    this.group.updateMatrixWorld(true);
    if (planet) {
      this.own.uBase.value.copy(this.group.position);
    }
  }
}
