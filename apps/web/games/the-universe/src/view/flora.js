import * as THREE from '../vendor/three/three.module.min.js';
import { Rng, clamp, lerp, hashInt, noise3 } from '../sim/core.js';
import { regions, nearest } from '../sim/grid.js';
import { PACK } from '../sim/engine.js';
import { PG } from '../sim/life.js';
import { Mesher } from './mesher.js';
import { AIR_UNIFORMS, AIR, LIGHT } from './glsl.js';

export const plantMeters = (h, g = 1) => (0.2 + 27 * Math.pow(h, 1.55)) * Math.pow(g, -0.3);
const srgb = (h, s, l) => {
  const c = new THREE.Color().setHSL(
    ((h % 1) + 1) % 1,
    clamp(s),
    clamp(l),
    THREE.LinearSRGBColorSpace,
  );

  return [c.r * c.r, c.g * c.g, c.b * c.b];
};

export function propMaterial(shared, o = {}) {
  return new THREE.ShaderMaterial({
    uniforms: { ...shared, ...(o.uniforms || {}) },
    side: o.side ?? THREE.DoubleSide,
    vertexShader: `
      ${AIR_UNIFORMS} uniform float uTime; uniform vec3 uWindDir; uniform float uWind;
      ${o.base ? 'uniform vec3 uBase;' : ''} attribute vec3 aCol; attribute vec4 aExt; attribute vec3 aPivot; ${o.attributes || ''}
      varying vec3 vCol; varying vec3 vN; varying vec3 vPos; varying vec3 vAir; varying vec3 vSee; varying vec3 vSunC; varying vec3 vObj; varying vec4 vExt; ${o.varyings || ''}
      ${AIR}
      void main(){ vec3 p=position,n=normal; vCol=aCol; vObj=position; vExt=aExt;
        ${o.vertex || ''}
        vec4 w=instanceMatrix*vec4(p,1.); vec3 wn=mat3(instanceMatrix)*n;
        ${''}${o.sway ? 'float sw=aExt.x*uWind; float ph=dot(instanceMatrix[3].xyz,vec3(.21,.13,.17)); w.xyz+=uWindDir*sw*(.35+sin(uTime*1.7+ph)*.3+sin(uTime*4.3+ph*2.+position.y)*.12);' : ''}
        ${o.base ? 'vPos=mat3(modelMatrix)*w.xyz; vN=normalize(mat3(modelMatrix)*wn); vec3 q0=vPos+uBase;' : 'vPos=w.xyz; vN=normalize(wn); vec3 q0=vPos;'} vec3 v=q0-uCam; float l=length(v); vAir=air(uCam,v/l,l,2,vSee); vSunC=sunlight(q0);
        gl_Position=projectionMatrix*modelViewMatrix*w; }`,
    fragmentShader: `
      precision highp float; precision highp int; ${AIR_UNIFORMS}${LIGHT} uniform float uTime; ${o.base ? 'uniform vec3 uBase;' : ''} ${o.fragUniforms || ''}
      varying vec3 vCol; varying vec3 vN; varying vec3 vPos; varying vec3 vAir; varying vec3 vSee; varying vec3 vSunC; varying vec3 vObj; varying vec4 vExt; ${o.varyings || ''}
      ${o.functions || ''}
      void main(){ ${o.leaf ? 'if(uShadowOn>-.5&&between(vPos,gl_FragCoord.xy)) discard;' : o.base ? 'if(uShadowOn>-.5&&between(vPos+uBase,gl_FragCoord.xy)) discard;' : ''} vec3 n=normalize(vN),c=vCol; ${o.leaf ? '' : 'if(!gl_FrontFacing) n=-n;'} float wrap=${o.wrap ?? '.25'}; vec3 glow=vec3(0.);
        ${o.fragment || ''}
        vec3 q1=${o.base ? 'vPos+uBase' : 'vPos'}; float sh=shadowAt(q1+normalize(q1)*.05+n*.04); vec3 col=lit(c,n,q1,vSunC,sh,wrap)+glow; ${o.leaf ? 'col+=c*vSunC*sh*pow(max(dot(normalize(vPos-uCam),uSun),0.),3.)*.55;' : ''} ${o.finish || ''}
        gl_FragColor=vec4(col*vSee+vAir,1.); }`,
  });
}

export function plantGeometry(g, id, gravity = 1) {
  const r = new Rng(id, 88),
    m = new Mesher(),
    H = plantMeters(g[PG.height], gravity);
  const leaf = srgb(
      g[PG.hue] - 0.03 + r.range(-0.055, 0.045),
      r.range(0.36, 0.56),
      r.range(0.34, 0.5),
    ),
    leaf2 = leaf.map((v) => v * 0.7);
  const bark = srgb(r.range(0.03, 0.12), r.range(0.12, 0.4), r.range(0.3, 0.5)),
    bloom = srgb(g[PG.bloom] * 1.3 + 0.85, 0.75, 0.66);
  const petals = g[PG.bloom] > 0.35,
    water = g[PG.habitat] < 0.5,
    crown = g[PG.crown],
    split = g[PG.branching],
    broad = g[PG.leaf],
    dry = g[PG.thirst] < 0.25 && g[PG.warmth] > 0.58;
  const sway = (k) => [k, 0, 0, 0];
  if (water) {
    const n = 4 + Math.round(split * 7);
    for (let i = 0; i < n; i++) {
      const a = r.range(0, 6.28),
        lean = r.range(0.05, 0.4) * H,
        h = H * r.range(0.5, 1.05),
        w = (0.05 + broad * 0.16) * (0.5 + H * 0.12),
        seg = 7;
      m.pen = r.next() < 0.4 ? leaf2 : leaf;
      const start = m.n;
      for (let k = 0; k <= seg; k++) {
        const t = k / seg,
          x = Math.cos(a) * (0.1 + lean * t * t) + Math.sin(t * 9 + a) * 0.08 * H * t,
          z = Math.sin(a) * (0.1 + lean * t * t),
          ww = w * Math.sin(Math.PI * (0.15 + 0.85 * t));
        m.tag = sway(t * H * 0.22);
        for (const s of [-1, 1]) {
          m.vert(
            [x - Math.sin(a) * ww * s, h * t, z + Math.cos(a) * ww * s],
            [Math.cos(a), 0.4, Math.sin(a)],
          );
        }
      }

      for (let k = 0; k < seg; k++) {
        const q = start + k * 2;
        m.idx.push(q, q + 1, q + 3, q, q + 3, q + 2);
      }
    }

    return m.geometry();
  }

  if (H < 1.5) {
    const n = 7 + Math.round(split * 7);
    for (let i = 0; i < n; i++) {
      const a = (i / n) * 6.28 + r.range(-0.3, 0.3),
        h = H * r.range(0.6, 1.1),
        out = H * lerp(0.35, 0.95, crown) * r.range(0.5, 1),
        w = lerp(0.03, 0.17, broad) * Math.min(1, 0.4 + H);
      const start = m.n;
      for (let k = 0; k <= 4; k++) {
        const t = k / 4,
          ww = w * (broad > 0.4 ? Math.sin(Math.PI * (0.12 + 0.88 * t)) : 1 - t) + 0.004;
        m.pen = leaf.map((v) => v * (0.55 + 0.6 * t));
        m.tag = sway(t * 0.16 * H);
        for (const s of [-1, 1]) {
          m.vert(
            [
              Math.cos(a) * out * t - Math.sin(a) * ww * s,
              h * Math.sin(t * lerp(1.4, 2, crown)),
              Math.sin(a) * out * t + Math.cos(a) * ww * s,
            ],
            [Math.cos(a) * 0.4, 1, Math.sin(a) * 0.4],
          );
        }
      }

      for (let k = 0; k < 4; k++) {
        const q = start + k * 2;
        m.idx.push(q, q + 1, q + 3, q, q + 3, q + 2);
      }
    }

    if (petals) {
      for (let i = 0; i < 2 + split * 3; i++) {
        const a = r.range(0, 6.28),
          q = H * r.range(0.1, 0.35),
          y = H * r.range(1, 1.35);
        m.pen = leaf2;
        m.tag = sway(0.1 * H);
        m.tube(
          [
            [0, 0, 0],
            [Math.cos(a) * q, y, Math.sin(a) * q],
          ],
          [0.012, 0.008],
          3,
        );
        m.pen = bloom;
        m.blob([Math.cos(a) * q, y, Math.sin(a) * q], 0.05 + 0.08 * H, 0, [1, 0.6, 1]);
      }
    }

    return m.geometry();
  }

  const girth = (0.045 + 0.02 * gravity) * H * lerp(0.7, 1.1, r.next());
  if (dry && broad < 0.6) {
    m.pen = leaf.map((v, i) => v * 0.75 + bark[i] * 0.25);
    m.tag = sway(0.01);
    const col = (x, z, h, w, y0 = 0, bend = null) =>
      m.tube(
        bend || [
          [x, y0, z],
          [x, y0 + h * 0.3, z],
          [x, y0 + h * 0.7, z],
          [x, y0 + h * 0.95, z],
          [x, y0 + h, z],
        ],
        bend
          ? bend.map((_, i) => w * (i === bend.length - 1 ? 0.35 : 1))
          : [w * 0.85, w, w, w * 0.72, w * 0.1],
        8,
      );
    col(0, 0, H, H * 0.085);
    for (let i = 0; i < 1 + split * 5; i++) {
      const a = r.range(0, 6.28),
        y = H * r.range(0.25, 0.55),
        o = H * r.range(0.16, 0.26),
        h = H * r.range(0.2, 0.4),
        x = Math.cos(a),
        z = Math.sin(a);
      col(0, 0, 0, H * 0.05, 0, [
        [0, y, 0],
        [x * o * 0.7, y + 0.02 * H, z * o * 0.7],
        [x * o, y + 0.1 * H, z * o],
        [x * o, y + h, z * o],
      ]);
      if (petals) {
        m.pen = bloom;
        m.blob([x * o, y + h, z * o], H * 0.05, 0);
        m.pen = leaf;
      }
    }

    if (petals) {
      m.pen = bloom;
      m.blob([0, H, 0], H * 0.07, 1);
    }

    return m.geometry();
  }

  if (broad < 0.34) {
    m.pen = bark;
    m.tag = sway(0);
    m.tube(
      [
        [0, -0.3, 0],
        [0, H * 0.5, 0],
        [0, H * 0.96, 0],
      ],
      [girth, girth * 0.6, 0.02],
      6,
    );
    const tiers = 4 + Math.round(split * 4),
      wide = H * lerp(0.15, 0.3, crown);
    for (let i = 0; i < tiers; i++) {
      const t = i / tiers,
        y = H * lerp(0.2, 0.9, t),
        w = wide * (1 - t * 0.85),
        h = ((H * 0.9) / tiers) * 1.5,
        s = 8,
        start = m.n,
        turn = r.range(0, 1);
      m.pen = leaf.map((v) => v * lerp(0.65, 1.1, t));
      m.tag = sway(t * H * 0.02);
      for (let k = 0; k < s; k++) {
        const a = ((k + turn) / s) * 6.2832,
          w2 = w * (k % 2 ? 0.78 : 1.06);
        m.vert(
          [Math.cos(a) * w2, y - h * (k % 2 ? 0.1 : 0.22), Math.sin(a) * w2],
          [Math.cos(a) * 0.8, 0.55, Math.sin(a) * 0.8],
        );
      }

      m.tag = sway((t + 0.2) * H * 0.02);
      m.pen = leaf.map((v) => v * 1.25);
      const top = m.vert([0, y + h, 0], [0, 1, 0]);
      for (let k = 0; k < s; k++) {
        m.idx.push(top, start + ((k + 1) % s), start + k);
      }
    }

    return m.geometry();
  }

  if (broad > 0.72 && g[PG.thirst] > 0.55 && split < 0.6) {
    const bend = r.range(-0.12, 0.12) * H;
    m.pen = bark;
    m.tag = sway(0);
    m.tube(
      [
        [0, -0.3, 0],
        [bend * 0.3, H * 0.35, 0],
        [bend * 0.7, H * 0.7, 0],
        [bend, H * 0.92, 0],
      ],
      [girth, girth * 0.7, girth * 0.6, girth * 0.6],
      6,
    );
    const n = 9 + Math.round(split * 8),
      L = H * lerp(0.28, 0.5, crown);
    for (let i = 0; i < n; i++) {
      const a = (i / n) * 6.2832 + r.range(-0.2, 0.2),
        rise = r.range(0.25, 0.75),
        start = m.n,
        w = L * 0.13;
      for (let k = 0; k <= 5; k++) {
        const t = k / 5,
          ww = w * Math.sin(Math.PI * (0.1 + 0.88 * t));
        m.pen = leaf.map((v) => v * (0.75 + 0.45 * t));
        m.tag = sway(t * H * 0.05);
        const x = bend + Math.cos(a) * L * t,
          z = Math.sin(a) * L * t,
          y = H * 0.92 + L * (rise * t - 1.05 * t * t);
        m.vert([x - Math.sin(a) * ww, y - ww * 0.4, z + Math.cos(a) * ww], [0, 1, 0]);
        m.vert([x, y, z], [0, 1, 0]);
        m.vert([x + Math.sin(a) * ww, y - ww * 0.4, z - Math.cos(a) * ww], [0, 1, 0]);
      }

      for (let k = 0; k < 5; k++) {
        const q = start + k * 3;
        m.idx.push(q, q + 1, q + 4, q, q + 4, q + 3, q + 1, q + 2, q + 5, q + 1, q + 5, q + 4);
      }
    }

    return m.geometry();
  }

  m.pen = bark;
  m.tag = sway(0);
  const fork = H * lerp(0.3, 0.62, crown),
    lean = r.range(-0.06, 0.06) * H;
  m.tube(
    [
      [0, -0.3, 0],
      [lean * 0.4, fork * 0.5, 0],
      [lean, fork, 0],
    ],
    [girth * 1.25, girth * 0.85, girth * 0.7],
    7,
  );
  const limbs = 3 + Math.round(split * 4),
    spreadOut = H * lerp(0.2, 0.42, crown);
  for (let i = 0; i < limbs; i++) {
    const a = (i / limbs) * 6.2832 + r.range(-0.3, 0.3),
      o = spreadOut * r.range(0.6, 1),
      y = lerp(H * 0.82, H * 0.86, r.next()) * (i % 2 ? 0.92 : 1),
      x = lean + Math.cos(a) * o,
      z = Math.sin(a) * o;
    m.pen = bark;
    m.tag = sway(0);
    m.tube(
      [
        [lean, fork * 0.92, 0],
        [lean + (x - lean) * 0.5, lerp(fork, y, 0.45), z * 0.5],
        [x, y, z],
      ],
      [girth * 0.55, girth * 0.38, girth * 0.16],
      5,
    );
    m.pen = i % 2 ? leaf : leaf2.map((v, k) => (v + leaf[k]) / 2);
    m.tag = sway(H * 0.016);
    m.blob(
      [x, y, z],
      H * lerp(0.17, 0.15, crown) * r.range(0.85, 1.2),
      1,
      [1.15, lerp(0.95, 0.42, crown), 1.15],
      0.3,
      r,
    );
    if (petals && i % 2 === 0) {
      m.pen = bloom;
      for (let k = 0; k < 3; k++) {
        const d = r.dir();
        m.blob(
          [
            x + d[0] * H * 0.15,
            y + Math.abs(d[1]) * H * lerp(0.15, 0.07, crown),
            z + d[2] * H * 0.15,
          ],
          H * 0.025 + 0.04,
          0,
        );
      }
    }
  }

  m.pen = leaf;
  m.tag = sway(H * 0.018);
  m.blob([lean, H * 0.9, 0], H * 0.17, 1, [1.25, lerp(0.95, 0.42, crown), 1.25], 0.3, r);

  return m.geometry();
}

function rockGeometry(seed) {
  const m = new Mesher(),
    r = new Rng(seed, 3);
  m.pen = [1, 1, 1];
  m.blob([0, 0.18, 0], 1, 1, [1, 0.62, 0.85], 0.5, r);

  return m.geometry().toNonIndexed();
}

const GRASS_MAX = 6500,
  GRASS_STEP = 0.82,
  GRASS_FAR = 44;
function tuftGeometry() {
  const m = new Mesher(),
    r = new Rng(2, 2);
  for (let i = 0; i < 6; i++) {
    const a = (i / 6) * 6.28 + r.range(-0.4, 0.4),
      h = r.range(0.2, 0.44),
      o = r.range(0.08, 0.24),
      x0 = r.range(-0.22, 0.22),
      z0 = r.range(-0.22, 0.22),
      start = m.n;
    for (let k = 0; k <= 2; k++) {
      const t = k / 2,
        w = 0.028 * (1 - t) + 0.002;
      m.pen = [1, 1, 1].map(() => 0.45 + 0.75 * t);
      m.tag = [t * 0.1, 0, 0, 0];
      for (const s of [-1, 1]) {
        m.vert(
          [
            x0 + Math.cos(a) * o * t * t - Math.sin(a) * w * s,
            h * t - 0.03,
            z0 + Math.sin(a) * o * t * t + Math.cos(a) * w * s,
          ],
          [0, 1, 0],
        );
      }
    }

    for (let k = 0; k < 2; k++) {
      const q = start + k * 2;
      m.idx.push(q, q + 1, q + 3, q, q + 3, q + 2);
    }
  }

  return m.geometry();
}

// a plant that grew through the hull of the ship would spoil every landing
export const isInClearing = ({ at, reach }, { x, y, z, rad }) =>
  Math.hypot(x * rad - at.x, y * rad - at.y, z * rad - at.z) < reach;

const TREE_STEP = 7,
  BUSH_STEP = 2.6,
  TREE_FAR = 38,
  BUSH_FAR = 24;

export class Flora {
  constructor(shared) {
    this.shared = shared;
    this.group = new THREE.Group();
    this.kinds = new Map();
    this.trees = [];
    this.mat = propMaterial(shared, { sway: true, leaf: true });
    const rock = rockGeometry(4);
    rock.computeVertexNormals();
    this.rockTint = { value: new THREE.Vector3(1, 1, 1) };
    this.rocks = this.pool(
      rock,
      propMaterial(shared, {
        uniforms: { uTint: this.rockTint },
        fragUniforms: 'uniform vec3 uTint;',
        fragment: 'c*=uTint;',
        wrap: '0.',
      }),
      260,
    );
    this.grass = this.pool(
      tuftGeometry(),
      propMaterial(shared, {
        sway: true,
        leaf: true,
        attributes: 'attribute vec3 iTint;',
        vertex: 'vCol*=iTint;',
      }),
      GRASS_MAX,
    );
    this.grass.geometry.setAttribute(
      'iTint',
      new THREE.InstancedBufferAttribute(new Float32Array(GRASS_MAX * 3), 3),
    );
    this.amount = 1;
    this.hasGrass = true;
    this.job = null;
  }

  pool(geo, mat, max) {
    const m = new THREE.InstancedMesh(geo, mat, max);
    m.frustumCulled = false;
    m.count = 0;
    m.userData.max = max;
    m.userData.next = [];
    this.group.add(m);

    return m;
  }

  kind(id, genes, gravity) {
    let k = this.kinds.get(id);
    const key = [0, 2, 3, 5, 6, 7, 8, 9].map((i) => Math.round(genes[i] * 11)).join();
    if (!k || k.key !== key) {
      const geo = plantGeometry(genes, id, gravity);
      if (k) {
        const old = k.mesh.geometry;
        k.mesh.geometry = geo;
        old.dispose();
        k.key = key;
        k.genes = genes;
      } else {
        k = { id, key, genes, mesh: this.pool(geo, this.mat, 1100) };
        this.kinds.set(id, k);
      }

      k.meters = plantMeters(genes[PG.height], gravity);
    }

    return k;
  }

  clear() {
    for (const k of this.kinds.values()) {
      this.group.remove(k.mesh);
      k.mesh.geometry.dispose();
      k.mesh.dispose();
    }

    this.kinds.clear();
    this.trees = [];
    this.rocks.count = 0;
    this.grass.count = 0;
    this.job = null;
    this.at = null;
  }

  request(view, life, at) {
    this.want = {
      view,
      life,
      at: at.clone(),
      far: this.far || 0,
      hasGrass: this.hasGrass,
      clearing: this.clearing,
    };
    if (!this.job) {
      this.job = this.build(this.want);
    }
  }

  work(ms) {
    if (!this.job) {
      return;
    }

    const stop = performance.now() + ms;
    while (performance.now() < stop) {
      if (this.job.next().done) {
        this.job = null;
        if (this.want && this.want !== this.doneWant) {
          this.job = this.build(this.want);
        }

        return;
      }
    }
  }

  *build(want) {
    const { view, life, at } = want,
      p = view.p,
      R = p.radius,
      sea = view.seaR;
    this.doneWant = want;
    const byRegion = Array.from({ length: regions.n }, () => []);
    if (life && life.planet === p.i) {
      for (let k = 0; k < life.pack.length; k += PACK) {
        if (life.pack[k + 2] === 0) {
          byRegion[life.pack[k + 1]].push(k);
        }
      }
    }

    const names = new Map(life ? life.species.map((s) => [s.id, s]) : []);
    const next = new Map(),
      rocks = [],
      trees = [];
    const up = at.clone().normalize(),
      e = new THREE.Vector3(0, 1, 0).cross(up).normalize(),
      n = up.clone().cross(e);
    const M = new THREE.Matrix4(),
      q = new THREE.Quaternion(),
      Y = new THREE.Vector3(0, 1, 0),
      s = new THREE.Vector3(),
      pos = new THREE.Vector3(),
      turn = new THREE.Quaternion(),
      seen = new Set();
    let last = 0;
    for (const [step, far, layer] of [
      [TREE_STEP, TREE_FAR + (want.far || 0), 0],
      [BUSH_STEP, BUSH_FAR, 1],
    ]) {
      const ang = step / R,
        lats = Math.round(Math.PI / ang);
      for (let j = -far; j <= far; j++) {
        for (let i = -far; i <= far; i++) {
          if (i * i + j * j > far * far) {
            continue;
          }

          const d0 = pos
            .copy(up)
            .multiplyScalar(R)
            .addScaledVector(e, i * step)
            .addScaledVector(n, j * step)
            .normalize();
          const row = Math.floor((Math.asin(clamp(d0.y, -1, 1)) / Math.PI + 0.5) * lats),
            y0 = ((row + 0.5) / lats) * Math.PI - Math.PI / 2,
            cols = Math.max(3, Math.round(Math.cos(y0) * 2 * lats)),
            col = Math.floor((Math.atan2(d0.z, d0.x) / 6.283185 + 0.5) * cols);
          const id = layer * 4e7 + row * 9000 + col;
          if (seen.has(id)) {
            continue;
          }

          seen.add(id);
          const h = (k) => hashInt(id, k, p.i, 17) / 4294967296;
          const lat = ((row + 0.1 + 0.8 * h(1)) / lats) * Math.PI - Math.PI / 2,
            lon = ((col + 0.1 + 0.8 * h(2)) / cols - 0.5) * 6.283185;
          const x = Math.cos(lat) * Math.cos(lon),
            y = Math.sin(lat),
            z = Math.cos(lat) * Math.sin(lon);
          const f = 9,
            w = 0.055,
            rx = x + w * noise3(x * f, y * f, z * f, 71),
            ry = y + w * noise3(x * f, y * f, z * f, 72),
            rz = z + w * noise3(x * f, y * f, z * f, 73);
          last = nearest(regions, [rx, ry, rz], 1, last);
          const list = byRegion[last];
          const patch = 0.55 + 0.9 * noise3(x * 60, y * 60, z * 60, 74);
          let pick = -1,
            total = 0;
          for (const k of list) {
            const m = plantMeters(life.pack[k + 4], p.g);
            if (m > 1.5 === (layer === 0)) {
              total += life.pack[k + 3];
            }
          }

          const rocky = layer === 0 && h(7) < 0.05 + 0.12 * (1 - clamp(total * 3));
          if (total < 0.01 && !rocky) {
            continue;
          }

          const chance = clamp(total * (layer ? 1.6 : 1.5) * patch) * this.amount;
          if (!rocky && h(3) > chance) {
            continue;
          }

          const { high: rad, path } = view.groundAt(x, y, z),
            under = sea > 0 && rad < sea - 0.4;
          if (view.isHole(x, y, z, rad)) {
            continue;
          }

          if (layer === 0 && view.isWay(x, y, z, path)) {
            continue;
          }

          if (want.clearing && isInClearing(want.clearing, { x, y, z, rad })) {
            continue;
          }

          if (!rocky) {
            let t = h(4) * total;
            for (const k of list) {
              const m = plantMeters(life.pack[k + 4], p.g);
              if (m > 1.5 !== (layer === 0)) {
                continue;
              }

              t -= life.pack[k + 3];
              if (t <= 0) {
                pick = k;
                break;
              }
            }

            if (pick < 0) {
              continue;
            }

            const inWater = life.pack[pick + 4 + PG.habitat] < 0.5;
            if (inWater !== under || (!under && sea > 0 && rad < sea + 0.25)) {
              continue;
            }
          }

          const eps = 1.6 / R,
            hx = view.height(...unit(x + eps * -Math.sin(lon), y, z + eps * Math.cos(lon)));
          if (!rocky && Math.abs(hx - rad) > 1.5 && layer === 0) {
            continue;
          }

          pos.set(x, y, z);
          q.setFromUnitVectors(Y, pos);
          turn.setFromAxisAngle(Y, h(5) * 6.283);
          q.multiply(turn);
          pos.multiplyScalar(rad - 0.06);
          const size = lerp(0.65, 1.3, h(6));
          if (rocky) {
            if (rocks.length < 260) {
              s.set(1, 1, 1).multiplyScalar(0.25 + 2.4 * h(8) ** 4 + 0.3 * h(9));
              rocks.push(M.compose(pos, q, s).toArray());
            }

            continue;
          }

          const sp = life.pack[pick],
            got = names.get(sp);
          if (!got) {
            continue;
          }

          if (!next.has(sp)) {
            next.set(sp, { genes: got.last, list: [] });
          }

          const bucket = next.get(sp).list;
          if (bucket.length < 1100) {
            const deep = under
              ? Math.min(1, (sea - rad - 0.3) / (plantMeters(got.last[0], p.g) + 0.01))
              : 1;
            s.setScalar(size * Math.max(0.15, deep));
            bucket.push(M.compose(pos, q, s).toArray());
            if (layer === 0 && !under) {
              trees.push({ p: pos.clone(), sp });
            }
          }
        }

        yield;
      }
    }

    const blades = this.grass,
      tint = blades.geometry.attributes.iTint,
      one = new THREE.Vector3(),
      leafy = new Map(),
      Cg = new THREE.Color();
    let made = 0;
    const moves = [],
      tints = [];
    for (let j = -GRASS_FAR; j <= GRASS_FAR && want.hasGrass && this.amount > 0.05; j++) {
      for (let i = -GRASS_FAR; i <= GRASS_FAR && made < GRASS_MAX; i++) {
        if (i * i + j * j > GRASS_FAR * GRASS_FAR) {
          continue;
        }

        const gi = Math.floor(i + at.dot(e) / GRASS_STEP),
          gj = Math.floor(j + at.dot(n) / GRASS_STEP),
          h = (k) => hashInt(gi, gj, k, 23) / 4294967296;
        one
          .copy(up)
          .multiplyScalar(R)
          .addScaledVector(e, (i + h(1)) * GRASS_STEP)
          .addScaledVector(n, (j + h(2)) * GRASS_STEP)
          .normalize();
        last = nearest(regions, [one.x, one.y, one.z], 1, last);
        const cover = p.veg[last * 3];
        if (
          h(3) >
          clamp(cover * 1.5) *
            (0.62 + 1.3 * noise3(one.x * R * 0.05, one.y * R * 0.05, one.z * R * 0.05, 75))
        ) {
          continue;
        }

        const { high: rad, airy, path } = view.groundAt(one.x, one.y, one.z),
          above = airy - (sea ? p.sea : -9);
        if (
          path < 1.5 ||
          view.isHole(one.x, one.y, one.z, rad) ||
          (sea && rad < sea + 0.5) ||
          p.T + p.grad * (1 / 3 - one.y * one.y) - p.lapse * Math.max(0, sea ? above : 0) < 269
        ) {
          continue;
        }

        if (
          Math.abs(
            view.height(
              ...unit(one.x + (0.5 / R) * e.x, one.y + (0.5 / R) * e.y, one.z + (0.5 / R) * e.z),
            ) - rad,
          ) > 0.34
        ) {
          continue;
        }

        if (!leafy.has(last)) {
          Cg.setHSL(p.veg[last * 3 + 1] - 0.035, 0.5, 0.45, THREE.LinearSRGBColorSpace);
          leafy.set(last, [Cg.r ** 2, Cg.g ** 2, Cg.b ** 2]);
        }

        const c = leafy.get(last),
          v = 0.8 + 0.7 * h(4),
          wet = p.env ? p.env.moist[last] : 0.5,
          dryness = clamp(0.8 - wet * 1.6);
        q.setFromUnitVectors(Y, one);
        turn.setFromAxisAngle(Y, h(5) * 6.283);
        q.multiply(turn);
        one.multiplyScalar(rad);
        s.setScalar(0.7 + 1.1 * h(6) * (0.5 + wet));
        moves.push(M.compose(one, q, s).toArray());
        tints.push([
          c[0] * v * (1 + 0.5 * dryness),
          c[1] * v * (1 + 0.1 * dryness),
          c[2] * v * (1 - 0.3 * dryness),
        ]);
        made++;
      }

      yield;
    }

    moves.forEach((a, i) => {
      blades.instanceMatrix.array.set(a, i * 16);
      tint.array.set(tints[i], i * 3);
    });
    blades.count = made;
    blades.instanceMatrix.needsUpdate = tint.needsUpdate = true;
    for (const [id, k] of [...this.kinds]) {
      if (!next.has(id)) {
        this.group.remove(k.mesh);
        k.mesh.geometry.dispose();
        k.mesh.dispose();
        this.kinds.delete(id);
      }
    }

    for (const [id, v] of next) {
      const k = this.kind(id, v.genes, p.g);
      v.list.forEach((a, i) => k.mesh.instanceMatrix.array.set(a, i * 16));
      k.mesh.count = v.list.length;
      k.mesh.instanceMatrix.needsUpdate = true;
      yield;
    }

    rocks.forEach((a, i) => this.rocks.instanceMatrix.array.set(a, i * 16));
    this.rocks.count = rocks.length;
    this.rocks.instanceMatrix.needsUpdate = true;
    this.trees = trees;
    this.at = at;
    this.t = want.t;
  }
}

function unit(x, y, z) {
  const l = 1 / Math.sqrt(x * x + y * y + z * z);

  return [x * l, y * l, z * l];
}
export { srgb, unit };
