import * as THREE from '../vendor/three/three.module.min.js';
export class Falling {
  constructor(n = 2600) {
    const g = new THREE.BufferGeometry(),
      a = new Float32Array(n * 6),
      b = new Float32Array(n * 2);
    for (let i = 0; i < n; i++) {
      const x = Math.random(),
        y = Math.random(),
        z = Math.random();
      a.set([x, y, z, x, y, z], i * 6);
      b.set([0, 1], i * 2);
    }

    g.setAttribute('position', new THREE.BufferAttribute(a, 3));
    g.setAttribute('aEnd', new THREE.BufferAttribute(b, 1));
    this.n = n;
    this.u = {
      uE: { value: new THREE.Vector3() },
      uU: { value: new THREE.Vector3() },
      uN: { value: new THREE.Vector3() },
      uOff: { value: new THREE.Vector3() },
      uVel: { value: new THREE.Vector3() },
      uStreak: { value: 0.03 },
      uColor: { value: new THREE.Vector4(1, 1, 1, 0.4) },
      uCam: { value: new THREE.Vector3() },
    };
    this.mesh = new THREE.LineSegments(
      g,
      new THREE.ShaderMaterial({
        uniforms: this.u,
        transparent: true,
        depthWrite: false,
        vertexShader:
          'uniform vec3 uE,uU,uN,uOff,uVel,uCam; uniform float uStreak; attribute float aEnd; varying float vA; void main(){ vec3 q=mod(position*28.+uOff,28.)-14.; q+=uVel*uStreak*aEnd; vA=smoothstep(14.,6.,length(q))*smoothstep(.4,1.6,length(q)); vec3 w=uCam+uE*q.x+uU*q.y+uN*q.z; gl_Position=projectionMatrix*modelViewMatrix*vec4(w,1.); }',
        fragmentShader:
          'precision highp float; uniform vec4 uColor; varying float vA; void main(){ gl_FragColor=vec4(uColor.rgb,uColor.a*vA); }',
      }),
    );
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 40;
    this.mesh.visible = false;
  }

  update(dt, w, cam, frame, moved, bright) {
    const snow = w.snow > 0.5,
      dust = w.dust > 0.5 && w.rain < 0.1,
      amount = dust ? w.dust : w.rain;
    this.mesh.visible = amount > (dust ? 0.5 : 0.08);
    if (!this.mesh.visible) {
      return;
    }

    const s = w.wind * 6,
      vel = dust
        ? [w.e * 16 + 3, 0.4, w.n * 16]
        : snow
          ? [w.e * s * 0.6, -1.9, w.n * s * 0.6]
          : [w.e * s, -15, w.n * s];
    this.u.uVel.value.set(...vel);
    this.u.uStreak.value = snow ? 0.028 : dust ? 0.02 : 0.045;
    const o = this.u.uOff.value;
    o.x += vel[0] * dt - moved.x;
    o.y += vel[1] * dt - moved.y;
    o.z += vel[2] * dt - moved.z;
    for (const k of ['x', 'y', 'z']) {
      o[k] = ((o[k] % 28) + 28) % 28;
    }

    this.u.uE.value.copy(frame.e);
    this.u.uU.value.copy(frame.u);
    this.u.uN.value.copy(frame.n);
    this.u.uCam.value.copy(cam);
    const c = dust
      ? [0.75, 0.52, 0.32, 0.5]
      : snow
        ? [0.95, 0.97, 1, 0.95]
        : [0.7, 0.8, 0.95, 0.34];
    this.u.uColor.value.set(c[0] * bright, c[1] * bright, c[2] * bright, c[3]);
    this.mesh.geometry.setDrawRange(0, Math.floor(this.n * Math.min(1, amount * 1.2)) * 2);
  }
}
