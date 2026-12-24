import * as THREE from '../vendor/three/three.module.min.js';
import { Mesher } from './mesher.js';
import { propMaterial } from './flora.js';
import { clamp, lerp } from '../sim/core.js';
import { airPose, stridePace } from '../motion/stride.js';
import { swimLean } from '../motion/swim.js';

const V3 = THREE.Vector3;
const SUIT = 0,
  PAINT = 1,
  STRIPE = 2,
  GLASS = 3,
  LIGHT = 4;

function suitGeometry() {
  const m = new Mesher(),
    tag = (part, side, seg, paint) => {
      m.tag = [part, side, seg, paint];
    };
  const joint = [0.13, 0.14, 0.17],
    dark = [0.05, 0.055, 0.07];
  tag(0, 0, 0, SUIT);
  m.pen = [1, 1, 1];
  m.tube(
    [
      [0, 0.84, 0],
      [0, 0.9, 0],
      [0, 1.02, 0.005],
      [0, 1.2, 0.015],
      [0, 1.36, 0.01],
      [0, 1.45, 0],
      [0, 1.49, 0],
    ],
    [0.1, 0.185, 0.2, 0.225, 0.24, 0.19, 0.12],
    12,
    { flat: 0.82, up: [0, 0, 1] },
  );
  tag(0, 0, 0, STRIPE);
  m.tube(
    [
      [0, 0.98, 0.004],
      [0, 1.045, 0.006],
    ],
    [0.212, 0.214],
    12,
    { flat: 0.84, up: [0, 0, 1] },
  );
  tag(0, 0, 0, PAINT);
  m.pen = [0.5, 0.52, 0.56];
  m.blob([0, 1.22, 0.205], 0.085, 1, [1.15, 0.8, 0.45]);
  tag(0, 0, 0, LIGHT);
  m.pen = [0.3, 1.6, 1.2];
  m.blob([0.035, 1.235, 0.243], 0.014, 0);
  m.pen = [2.2, 0.5, 0.2];
  m.blob([-0.035, 1.235, 0.243], 0.014, 0);
  tag(0, 0, 0, SUIT);
  m.pen = [0.82, 0.84, 0.88];
  m.blob([0, 1.22, -0.27], 0.23, 2, [1, 1.28, 0.6]);
  tag(0, 0, 0, STRIPE);
  m.blob([0, 1.39, -0.33], 0.1, 1, [1.55, 0.35, 0.8]);
  for (const s of [-1, 1]) {
    tag(0, 0, 0, PAINT);
    m.pen = joint;
    m.tube(
      [
        [s * 0.13, 0.98, -0.3],
        [s * 0.13, 0.9, -0.3],
        [s * 0.13, 0.84, -0.3],
      ],
      [0.045, 0.05, 0.075],
      8,
    );
  }

  m.pivot = [0, 1.5, 0];
  tag(3, 0, 0, PAINT);
  m.pen = joint;
  m.tube(
    [
      [0, 1.45, 0],
      [0, 1.52, 0],
    ],
    [0.17, 0.165],
    12,
  );
  tag(3, 0, 0, SUIT);
  m.pen = [1, 1, 1];
  m.blob([0, 1.69, -0.01], 0.245, 2);
  tag(3, 0, 0, GLASS);
  m.pen = [1, 1, 1];
  m.blob([0, 1.695, 0.065], 0.208, 2, [0.95, 0.78, 0.98]);
  tag(3, 0, 0, STRIPE);
  m.tube(
    [
      [0, 1.9, 0.09],
      [0, 1.935, -0.02],
      [0, 1.9, -0.13],
    ],
    [0.028, 0.03, 0.028],
    6,
  );
  for (const s of [-1, 1]) {
    tag(3, 0, 0, PAINT);
    m.pen = joint;
    m.blob([s * 0.235, 1.69, -0.01], 0.07, 1, [0.5, 1, 1]);
    tag(3, 0, 0, LIGHT);
    m.pen = [2.6, 2.4, 1.9];
    m.blob([s * 0.255, 1.78, 0.07], 0.026, 1);
  }

  for (const s of [-1, 1]) {
    m.pivot = [s * 0.11, 0.9, 0];
    const x = s * 0.115;
    tag(1, s, 0, SUIT);
    m.pen = [1, 1, 1];
    m.tube(
      [
        [s * 0.09, 0.94, 0],
        [x, 0.86, 0],
        [x, 0.66, 0.005],
        [x, 0.5, 0],
      ],
      [0.1, 0.125, 0.115, 0.098],
      9,
    );
    tag(1, s, 1, PAINT);
    m.pen = joint;
    m.blob([x, 0.47, 0.005], 0.1, 1);
    tag(1, s, 1, SUIT);
    m.pen = [1, 1, 1];
    m.tube(
      [
        [x, 0.47, 0],
        [x, 0.3, 0],
        [x, 0.14, 0],
      ],
      [0.092, 0.105, 0.09],
      9,
    );
    tag(1, s, 1, STRIPE);
    m.tube(
      [
        [x, 0.2, 0],
        [x, 0.16, 0],
      ],
      [0.106, 0.104],
      9,
    );
    tag(1, s, 1, PAINT);
    m.pen = dark;
    m.blob([x, 0.075, 0.045], 0.115, 1, [0.92, 0.68, 1.5]);
    m.pivot = [s * 0.25, 1.38, 0];
    const a = s * 0.31;
    tag(2, s, 0, SUIT);
    m.pen = [1, 1, 1];
    m.blob([s * 0.245, 1.38, 0], 0.115, 1);
    m.tube(
      [
        [s * 0.24, 1.38, 0],
        [a, 1.26, 0],
        [a + s * 0.02, 1.1, 0],
      ],
      [0.1, 0.092, 0.078],
      8,
    );
    tag(2, s, 0, STRIPE);
    m.tube(
      [
        [a + s * 0.004, 1.235, 0],
        [a + s * 0.01, 1.19, 0],
      ],
      [0.096, 0.094],
      8,
    );
    tag(2, s, 1, PAINT);
    m.pen = joint;
    m.blob([a + s * 0.02, 1.08, 0], 0.078, 1);
    tag(2, s, 1, SUIT);
    m.pen = [1, 1, 1];
    m.tube(
      [
        [a + s * 0.02, 1.08, 0],
        [a + s * 0.03, 0.95, 0],
        [a + s * 0.03, 0.85, 0],
      ],
      [0.074, 0.083, 0.075],
      8,
    );
    tag(2, s, 1, PAINT);
    m.pen = dark;
    m.blob([a + s * 0.03, 0.785, 0.01], 0.078, 1, [0.85, 1.1, 1]);
  }

  return m.geometry();
}

const SUIT_LOOK = `if(vExt.w<.5) c=vCol*uSuit; else if(vExt.w>1.5&&vExt.w<2.5) c=uStripe;
  if(vExt.w>2.5&&vExt.w<3.5){ vec3 v=normalize(vPos-uCam),r=reflect(v,n),u=normalize(vPos); float h=dot(r,u); vec3 sky=skyAt(u)*1.5; c=vec3(.05,.03,.012); glow=mix(vec3(.10,.07,.04)*uSunCol*.25,sky*vec3(1.1,.85,.55),smoothstep(-.12,.2,h))*.55+vSunC*pow(max(dot(r,uSun),0.),60.)*1.6; }
  if(vExt.w>3.5){ c=vec3(0.); glow=vCol; }`;

const flameMaterial = () =>
  new THREE.ShaderMaterial({
    uniforms: { uTime: { value: 0 }, uPower: { value: 1 } },
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    side: THREE.DoubleSide,
    vertexShader:
      'varying float vT; varying vec3 vP; uniform float uTime; void main(){ vT=-position.y; vec3 p=position; p.xz*=1.+.18*sin(uTime*41.+position.y*17.); vP=p; gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.); }',
    fragmentShader:
      'precision highp float; varying float vT; uniform float uPower; uniform float uTime; void main(){ float a=pow(1.-clamp(vT,0.,1.),1.6)*uPower*(.8+.2*sin(uTime*63.)); gl_FragColor=vec4(mix(vec3(2.6,.8,.22),vec3(1.4,1.8,3.),smoothstep(.45,.0,vT))*a,1.); }',
  });

export class Astronaut {
  constructor(shared, colors) {
    const solo = (geo, mat) => {
      const m = new THREE.InstancedMesh(geo, mat, 1);
      m.frustumCulled = false;

      return m;
    };
    this.anim = new THREE.InstancedBufferAttribute(new Float32Array(4), 4);
    const geo = suitGeometry();
    geo.setAttribute('iAnim', this.anim);
    const look = {
      uniforms: colors,
      fragUniforms: 'uniform vec3 uSuit; uniform vec3 uStripe;',
      fragment: SUIT_LOOK,
      wrap: '.2',
    };
    this.body = solo(
      geo,
      propMaterial(shared, {
        ...look,
        attributes: 'attribute vec4 iAnim;',
        vertex: `float part=aExt.x; vec3 q=p-aPivot; float ph=iAnim.x+(aExt.y>0.?0.:3.14159),am=iAnim.y,fl=iAnim.z,a=0.,b=0.; vec3 k=vec3(0.);
      if(part>.5&&part<1.5){ a=-sin(ph)*am*.72+fl*(.5+.12*aExt.y); b=(max(0.,cos(ph))*1.15+.08)*am+fl*.7; k=vec3(0.,-.43,0.); }
      else if(part>1.5&&part<2.5){ a=sin(ph)*am*.62+fl*.35; b=-(.22+.75*am)*(1.-fl*.6)-iAnim.w; k=vec3(.07*aExt.y,-.3,0.); }
      if(part>.5&&part<2.5){ float s,c; if(aExt.z>.5){ vec3 o=q-k; s=sin(b);c=cos(b); o.yz=vec2(o.y*c-o.z*s,o.y*s+o.z*c); q=o+k; n.yz=vec2(n.y*c-n.z*s,n.y*s+n.z*c); }
        s=sin(a);c=cos(a); q.yz=vec2(q.y*c-q.z*s,q.y*s+q.z*c); n.yz=vec2(n.y*c-n.z*s,n.y*s+n.z*c);
        if(part>1.5){ float r=aExt.y*(.1+.45*fl); s=sin(r);c=cos(r); q.xy=vec2(q.x*c-q.y*s,q.x*s+q.y*c); n.xy=vec2(n.x*c-n.y*s,n.x*s+n.y*c); } p=q+aPivot; }
      p.y+=abs(sin(iAnim.x))*am*.045+sin(uTime*1.6)*.004*step(aExt.x,.5);`,
      }),
    );
    const cone = new THREE.ConeGeometry(1, 1, 14, 6, true);
    cone.translate(0, -0.5, 0);
    cone.rotateX(Math.PI);
    cone.translate(0, -1, 0);
    this.flame = flameMaterial();
    this.jets = [-1, 1].map(() => new THREE.Mesh(cone, this.flame));
    this.spot = new THREE.Mesh(
      new THREE.TorusGeometry(0.75, 0.07, 8, 40),
      new THREE.MeshBasicMaterial({
        color: new THREE.Color(2.2, 0.75, 0.35),
        transparent: true,
        opacity: 0.9,
      }),
    );
    this.group = new THREE.Group();
    this.group.add(this.body, this.spot, ...this.jets);
    for (const m of [...this.jets, this.spot]) {
      m.frustumCulled = false;
      m.renderOrder = 41;
      m.visible = false;
    }

    this.face = new V3(1, 0, 0);
    this.phase = 0;
    this.amp = 0;
    this.air = 0;
    this.lean = 0;
    this.stroke = null;
    this.afloat = 0;
  }

  swimming(stroke) {
    this.stroke = stroke;
  }

  basis(up, face) {
    const y = up.clone(),
      z = face.clone().addScaledVector(up, -face.dot(up)).normalize(),
      x = new V3().crossVectors(y, z);

    return new THREE.Matrix4().makeBasis(x, y, z);
  }

  pose(dt, foot, up, speed, aim, flying, thrust, size, time) {
    if (aim) {
      this.face.lerp(aim, clamp(dt * 9));
      this.face.addScaledVector(up, -this.face.dot(up));
      if (this.face.lengthSq() < 1e-4) {
        this.face.copy(aim);
      }

      this.face.normalize();
    }

    const isSwimming = !!this.stroke;
    this.afloat += ((isSwimming ? 1 : 0) - this.afloat) * clamp(dt * 6);

    const step = clamp(speed / 5.2, 0, 1.25) * (flying ? 0 : 1),
      kick = 0.25 + 0.55 * clamp(speed / 7);
    this.amp += ((isSwimming ? kick : step) - this.amp) * clamp(dt * 9);
    this.air += (airPose({ isSwimming, isFlying: flying }) - this.air) * clamp(dt * 6);
    this.phase += dt * stridePace(speed, isSwimming);

    const upright = clamp(speed / 14, 0, 0.5) * (flying ? 1.5 : 0.35);
    this.lean +=
      ((isSwimming ? swimLean(this.stroke, speed) : upright) - this.lean) * clamp(dt * 5);

    const M = this.basis(up, this.face)
      .multiply(new THREE.Matrix4().makeRotationX(this.lean))
      .scale(new V3(size, size, size));
    const chest = up.clone().multiplyScalar(size * this.afloat),
      turned = new V3(0, size * this.afloat, 0).applyMatrix4(
        this.basis(up, this.face).multiply(new THREE.Matrix4().makeRotationX(this.lean)),
      );
    M.setPosition(foot.clone().add(chest).sub(turned));

    this.body.setMatrixAt(0, M);
    this.body.instanceMatrix.needsUpdate = true;
    this.anim.array.set([this.phase, this.amp, this.air, 0]);
    this.anim.needsUpdate = true;

    this.flame.uniforms.uTime.value = time;
    const q = new THREE.Quaternion()
      .setFromRotationMatrix(this.basis(up, this.face))
      .multiply(new THREE.Quaternion().setFromAxisAngle(new V3(1, 0, 0), this.lean));
    this.jets.forEach((j, i) => {
      j.visible = this.body.visible && thrust > 0.05;
      j.position
        .set((i ? 1 : -1) * 0.13, 0.85, -0.3)
        .multiplyScalar(size)
        .applyQuaternion(q)
        .add(foot);
      j.quaternion.copy(q);
      j.scale.set(0.09, lerp(0.3, 1.25, thrust), 0.09).multiplyScalar(size);
    });
  }

  mark(at, up, time) {
    this.spot.visible = !!at;
    if (at) {
      this.spot.position.copy(at).addScaledVector(up, 0.12);
      this.spot.quaternion.setFromUnitVectors(new V3(0, 0, 1), up);
      this.spot.scale.setScalar(this.spotSize * (1 + 0.12 * Math.sin(time * 6)));
    }
  }

  dispose() {
    this.group.traverse((o) => {
      o.geometry?.dispose();
      o.material?.dispose();
    });
  }
}
