import * as THREE from '../vendor/three/three.module.min.js';
import { Rng, clamp, lerp, smooth } from '../sim/core.js';
import { regions, nearest } from '../sim/grid.js';
import { PACK } from '../sim/engine.js';
import { AG, legsOf } from '../sim/life.js';
import { Mesher } from './mesher.js';
import { propMaterial, srgb, unit } from './flora.js';
import { NOISE } from './glsl.js';

const V3 = THREE.Vector3;
export const bodyLength = (size) => 0.32 * Math.pow(10, 1.32 * size);

export function creatureGeometry(g, id, gravity = 1) {
  const m = new Mesher(),
    r = new Rng(id, 55);
  const size = g[AG.size],
    legs = legsOf(g[AG.legs]),
    diet = g[AG.diet],
    reach = g[AG.reach],
    armor = g[AG.armor],
    speed = g[AG.speed],
    wing = g[AG.wings],
    fur = g[AG.fur],
    sense = g[AG.senses],
    horn = g[AG.horns],
    tail = g[AG.tail],
    snout = g[AG.snout];
  const swim = g[AG.habitat] < 0.5,
    crawl = !swim && legs === 0;
  const fat =
    lerp(0.15, 0.2, size) *
    (1 + 0.35 * armor - 0.22 * speed + 0.12 * fur) *
    (crawl ? 0.62 : 1) *
    (swim ? 1.02 : 1);
  const legLen = legs
    ? (0.24 + 0.24 * speed + 0.22 * reach) *
      (swim ? 0.35 : 1) *
      lerp(1, 0.82, clamp(gravity - 1)) *
      (legs > 4 ? 0.86 : 1)
    : 0;
  const tailLen = lerp(0.12, 0.72, tail) * (swim ? 0.8 : 1);
  const neck = swim ? 0.06 : 0.1 + 0.75 * reach + (crawl ? 0.08 : 0),
    rise = swim
      ? 0.02
      : lerp(0.25, 1.25, clamp(reach * 1.5)) * (1 - 0.5 * diet) + (crawl ? 0.5 : 0);
  const head =
      lerp(0.085, 0.115, r.next()) * lerp(1.15, 0.85, size) * (1 + 0.3 * diet) * (1 + 0.2 * sense),
    y0 = legLen + fat * 0.55,
    up = legs === 2 && !swim;
  const tilt = up ? 0.55 : 0,
    S = (x, y) => [0, y0 + y + Math.sin(tilt) * x, x * Math.cos(tilt)];
  const path = [],
    rad = [],
    kinds = [];
  const add = (p, q, k) => {
    path.push(p);
    rad.push(q);
    kinds.push(k);
  };
  const rows = 5;
  for (let i = 0; i < rows; i++) {
    const t = i / rows;
    const droop = swim
      ? 0
      : up
        ? 0.15 * (1 - t)
        : -0.1 * (1 - t) * (tailLen + 0.2) + 0.12 * Math.sin((1 - t) * 3) * tailLen;
    add(
      [0, y0 + droop - Math.sin(tilt) * 0.3 * 1, -0.34 * Math.cos(tilt) - tailLen * (1 - t)],
      Math.max(0.006, fat * (swim ? 0.5 : 0.42) * Math.pow(t, 0.8)),
      1 - t,
    );
  }

  add(S(-0.33, 0), fat * 0.72, 0);
  add(S(-0.2, 0.012), fat * 0.98, 0);
  add(S(0, crawl ? 0.01 : -0.012), fat * (1.02 + 0.12 * (1 - speed)), 0);
  add(S(0.19, 0.012), fat * 0.97, 0);
  add(S(0.31, 0.03), fat * 0.74, 0);
  const base = S(0.33, 0.045),
    nr = Math.max(0.034, Math.min(fat * 0.52, head * 0.85) * lerp(1, 0.62, reach));
  const hx = base[2] + Math.cos(rise) * neck,
    hy = base[1] + Math.sin(rise) * neck;
  add([0, lerp(base[1], hy, 0.45), lerp(base[2], hx, 0.4)], nr * 1.15, -0.4);
  add([0, lerp(base[1], hy, 0.85), lerp(base[2], hx, 0.8)], nr, -0.8);
  const hz = hx + head * 0.7,
    jaw = head * lerp(0.55, 1.9, snout);
  add([0, hy + head * 0.25, hx + head * 0.05], head * 0.9, -1);
  add([0, hy + head * 0.28, hz], head, -1);
  add([0, hy + head * 0.12, hz + head * 0.75], head * lerp(0.72, 0.5, snout), -1);
  add([0, hy + head * 0.02, hz + head * 0.8 + jaw * 0.6], head * lerp(0.45, 0.32, snout), -1);
  add([0, hy, hz + head * 0.85 + jaw], head * 0.12, -1);
  m.pivot = base;
  m.tube(path, rad, 10, {
    tag: (t) => {
      const k = kinds[Math.round(t * (kinds.length - 1))];

      return [k > 0 ? 3 : k < 0 ? 4 : 0, Math.abs(k), 0, 0];
    },
  });
  const paint = (c) => {
      m.pen = c;
    },
    SKIN = [1, 1, 1];
  const eye = head * (0.17 + 0.26 * sense),
    pairs = sense > 0.72 && r.next() < 0.5 ? 2 : 1;
  for (let e = 0; e < pairs; e++) {
    for (const s of [-1, 1]) {
      const c = [
        s * head * (0.74 - e * 0.12),
        hy + head * (0.52 + e * 0.32),
        hz + head * (0.32 - e * 0.5),
      ];
      m.tag = [4, 1, 0, 1];
      paint([0.012, 0.012, 0.016]);
      m.blob(c, eye, 1);
      paint([3, 3, 3]);
      m.blob([c[0] + s * eye * 0.62, c[1] + eye * 0.5, c[2] + eye * 0.45], eye * 0.26, 0);
    }
  }

  const bone = srgb(0.1, 0.25, 0.82);
  if (horn > 0.4 && !swim) {
    for (const s of [-1, 1]) {
      const h = head * lerp(0.8, 3.6, (horn - 0.4) / 0.6),
        bow = r.range(-0.5, 0.9);
      m.tag = [4, 1, 0, 1];
      paint(bone);
      m.tube(
        [
          [s * head * 0.4, hy + head * 1.05, hx + head * 0.4],
          [s * (head * 0.5 + h * 0.35), hy + head * 1.1 + h * 0.5, hx + head * 0.3 - h * 0.1],
          [
            s * (head * 0.5 + h * 0.3 * (1 - bow)),
            hy + head * 1.1 + h,
            hx + head * 0.3 + h * 0.25 * bow,
          ],
        ],
        [head * 0.2, head * 0.13, 0.004],
        5,
      );
    }
  } else if (horn > 0.62 && swim) {
    m.tag = [4, 1, 0, 1];
    paint(bone);
    m.tube(
      [
        [0, hy + head * 0.4, hz + head * 0.9],
        [0, hy + head * 0.6, hz + head * 1 + jaw + head * 3 * horn],
      ],
      [head * 0.16, 0.003],
      5,
    );
  }

  if (!swim && sense > 0.25 && !crawl) {
    for (const s of [-1, 1]) {
      const h = head * lerp(0.5, 1.7, sense);
      m.tag = [4, 1, 0, 0];
      paint(SKIN);
      m.tube(
        [
          [s * head * 0.55, hy + head * 0.95, hx + head * 0.25],
          [s * head * (0.75 + 0.3 * sense), hy + head * 0.95 + h * 0.6, hx + head * 0.15],
          [s * head * 0.95, hy + head * 0.95 + h, hx + head * 0.1],
        ],
        [head * 0.24, head * 0.24, 0.005],
        5,
        { flat: 0.45 },
      );
    }
  }

  if (armor > 0.32) {
    const n = 5 + Math.round(armor * 5);
    for (let i = 0; i < n; i++) {
      const t = i / (n - 1),
        x = lerp(-0.34, 0.3, t),
        p = S(x, fat * 0.8),
        h = fat * lerp(0.35, 1.15, armor) * Math.sin(Math.PI * (0.12 + 0.76 * t));
      m.tag = [0, 0, 0, 1];
      paint(srgb(g[AG.hue] + 0.5, 0.35, 0.5));
      m.tube(
        [p, [0, p[1] + h * 0.6, p[2] - h * 0.12], [0, p[1] + h, p[2] - h * 0.4]],
        [h * 0.42, h * 0.3, 0.004],
        4,
        { flat: 0.4, up: [0, 0, 1] },
      );
    }
  }

  const thin = (0.028 + 0.036 * size * gravity) * (1 + 0.25 * fur),
    half = legs / 2;
  for (let i = 0; i < half; i++) {
    for (const s of [-1, 1]) {
      const t = half === 1 ? 0.42 : i / (half - 1),
        z = up ? -0.05 : lerp(-0.25, 0.25, t),
        hip = S(z, -fat * 0.25),
        out = (legs > 4 ? 0.16 : 0.02) * (1 + size * 0.2),
        w = thin * (legs > 4 ? 0.8 : 1),
        back = up || i === 0 ? -1 : 1;
      hip[0] = s * fat * 0.62;
      m.pivot = hip;
      paint(SKIN);
      const phase = ((i + (s > 0 ? 0 : 1)) % 2) * Math.PI + i * 0.35;
      m.tag = [1, phase, s, 0];
      const L = hip[1],
        knee = [
          hip[0] + s * out * 0.75,
          L * 0.52 + (legs > 4 ? L * 0.35 : 0),
          hip[2] + back * L * 0.13,
        ],
        foot = [hip[0] + s * out, 0.012, hip[2] - back * L * 0.03];
      m.tube(
        [
          [hip[0] * 0.8, hip[1] + fat * 0.12, hip[2]],
          hip,
          knee,
          [lerp(knee[0], foot[0], 0.8), L * 0.14, lerp(knee[2], foot[2], 0.8)],
          foot,
        ],
        [w * 1.7, w * 1.65, w * 1.05, w * 0.8, w * 0.95],
        6,
      );
      paint(SKIN);
      m.blob([foot[0], w * 0.42, foot[2] + w * 0.6], w * 1.05, 0, [1, 0.5, 1.6]);
    }
  }

  if (wing > 0.42) {
    for (const s of [-1, 1]) {
      const span = lerp(0.42, 1.05, wing),
        root = S(0.2, fat * 0.55);
      root[0] = s * fat * 0.45;
      m.pivot = root;
      paint(SKIN);
      const cols = 6,
        back = S(-0.18, fat * 0.4),
        start = m.n;
      for (let j = 0; j < 3; j++) {
        for (let i = 0; i < cols; i++) {
          const t = i / (cols - 1),
            k = j / 2,
            lead = root[2] + Math.sin(t * 2.2) * 0.12,
            chord = lerp(root[2] - back[2], 0.05, t ** 1.5) * (1 + 0.16 * Math.cos(i * 3.1));
          m.tag = [2, t, s, 0];
          m.vert(
            [root[0] + s * span * t, root[1] + 0.05 * Math.sin(t * 3) * (1 - k), lead - chord * k],
            [0, 1, 0],
          );
        }
      }

      for (let j = 0; j < 2; j++) {
        for (let i = 0; i < cols - 1; i++) {
          const a = start + j * cols + i;
          m.idx.push(a, a + 1, a + cols + 1, a, a + cols + 1, a + cols);
        }
      }
    }
  }

  if (swim) {
    const fin = (a, b, c, d, tag) => {
      m.tag = tag;
      paint(SKIN);
      const k = m.n,
        u = new V3(...b).sub(new V3(...a)),
        v = new V3(...c).sub(new V3(...a)),
        n = u.cross(v).normalize();
      for (const p of [a, b, c, d]) {
        m.vert(p, [n.x, n.y, n.z]);
      }

      m.idx.push(k, k + 1, k + 2, k, k + 2, k + 3);
    };
    const end = -0.34 - tailLen,
      f = 0.1 + 0.14 * speed + fat * 0.4;
    m.pivot = base;
    fin(
      [0, y0, end + 0.1],
      [0, y0 + f, end - f * 0.6],
      [0, y0, end - f * 0.1],
      [0, y0 - f, end - f * 0.6],
      [3, 1, 0, 0],
    );
    fin(
      [0, y0 + fat * 0.85, 0.14],
      [0, y0 + fat + f * 0.9, -0.08],
      [0, y0 + fat * 0.95 + f * 0.25, -0.12],
      [0, y0 + fat * 0.8, -0.16],
      [0, 0, 0, 0],
    );
    for (const s of [-1, 1]) {
      m.pivot = [s * fat * 0.8, y0 - fat * 0.2, 0.18];
      fin(
        [s * fat * 0.8, y0 - fat * 0.2, 0.2],
        [s * (fat + f), y0 - fat * 0.7, 0.04],
        [s * (fat + f * 0.8), y0 - fat * 0.75, -0.04],
        [s * fat * 0.8, y0 - fat * 0.3, 0.06],
        [2, 0.5, s, 0],
      );
    }
  }

  const geo = m.geometry();
  geo.userData = {
    y0,
    legLen,
    top: Math.max(hy + head, y0 + fat),
    front: hz + head + jaw,
    back: 0.34 + tailLen,
  };

  return geo;
}

export function skinOf(g, id) {
  const r = new Rng(id, 61),
    h = g[AG.hue],
    pale = 0.5 + 0.12 * Math.sin(id * 2.4);

  return {
    a: srgb(h, lerp(0.35, 0.72, r.next()), pale),
    b: srgb(
      h + lerp(-0.12, 0.45, g[AG.pattern]),
      lerp(0.3, 0.7, r.next()),
      lerp(0.24, 0.78, r.next()),
    ),
    c: srgb(h + 0.08, 0.25, 0.74),
    pattern: Math.floor(g[AG.pattern] * 3.99),
    scale: lerp(6, 17, r.next()),
    fur: g[AG.fur],
  };
}

export function creatureMaterial(shared, g, id) {
  const s = skinOf(g, id),
    u = {
      uA: { value: new V3(...s.a) },
      uB: { value: new V3(...s.b) },
      uBelly: { value: new V3(...s.c) },
      uPat: { value: new THREE.Vector4(s.pattern, s.scale, s.fur, id % 97) },
      uLen: { value: bodyLength(g[AG.size]) },
    };

  return propMaterial(shared, {
    uniforms: u,
    attributes: 'attribute vec4 iAnim;',
    wrap: '(.12+.35*uPat.z)',
    vertex: `float part=aExt.x; vec3 q=p-aPivot; float sn,cs;
      if(part>.5&&part<1.5){ float a=sin(iAnim.x+aExt.y)*iAnim.y*.62; sn=sin(a);cs=cos(a); q.yz=vec2(q.y*cs-q.z*sn,q.y*sn+q.z*cs); q.y+=max(0.,cos(iAnim.x+aExt.y))*iAnim.y*.10*step(q.y,-.02); p=q+aPivot; n.yz=vec2(n.y*cs-n.z*sn,n.y*sn+n.z*cs); }
      else if(part>1.5&&part<2.5){ float a=(sin(iAnim.x*.9-aExt.y*.9)*.75*iAnim.z-(1.-min(iAnim.z*2.,1.))*1.15*step(0.,iAnim.w+9.))*aExt.z; if(aExt.w<0.) a=0.; sn=sin(a);cs=cos(a); q.xy=vec2(q.x*cs-q.y*sn,q.x*sn+q.y*cs); p=q+aPivot; n.xy=vec2(n.x*cs-n.y*sn,n.x*sn+n.y*cs); }
      else if(part>2.5&&part<3.5){ p.x+=sin(iAnim.x*(iAnim.y>.01?1.:.0)+uTime*1.4+p.z*3.)*aExt.y*aExt.y*(.05+.09*iAnim.y); }
      else if(part>3.5){ float a=iAnim.w*aExt.y*1.1; sn=sin(a);cs=cos(a); q.yz=vec2(q.y*cs-q.z*sn,q.y*sn+q.z*cs); p=q+aPivot; n.yz=vec2(n.y*cs-n.z*sn,n.y*sn+n.z*cs); }
      p.y+=abs(sin(iAnim.x))*iAnim.y*.022*step(iAnim.z,.05);`,
    fragUniforms:
      'uniform vec3 uA; uniform vec3 uB; uniform vec3 uBelly; uniform vec4 uPat; uniform float uLen;',
    functions: NOISE,
    fragment: `if(vExt.w<.5){ vec3 o=vObj; int s=int(uPat.w); float nz=noise3(o*uPat.y*.8,s),k;
      if(uPat.x<.5) k=smoothstep(-.1,.3,o.y-.42+nz*.12); else if(uPat.x<1.5) k=smoothstep(-.12,.12,sin(o.z*uPat.y*2.6+nz*2.4)); else if(uPat.x<2.5) k=smoothstep(.12,.2,nz+.35*noise3(o*uPat.y*1.7,s+1)); else k=smoothstep(-.06,.06,noise3(o*uPat.y*.45,s+2)+.12*nz);
      c=mix(uA,uB,k*.85); c=mix(c,uBelly,smoothstep(.15,-.75,n.y*.0+dot(n,normalize(vPos)))*.6); c*=.86+.28*noise3(o*vec3(40.,40.,40.*(1.-.75*uPat.z)),s+4)*(.4+uPat.z)+.1; c*=mix(.62,1.,smoothstep(0.,.12,o.y)); }`,
  });
}

const CAP = 26;
const tmp = new V3(),
  tmp2 = new V3(),
  tmp3 = new V3();

export class Fauna {
  constructor(shared) {
    this.shared = shared;
    this.group = new THREE.Group();
    this.kinds = new Map();
    this.list = [];
    this.rng = new Rng(Date.now() & 0xffff);
    this.next = 1;
    this.born = 0;
    this.died = 0;
    this.max = 40;
    this.speed = 1;
  }

  clear() {
    for (const k of this.kinds.values()) {
      this.drop(k);
    }

    this.kinds.clear();
    this.list = [];
  }

  drop(k) {
    this.group.remove(k.mesh);
    k.mesh.geometry.dispose();
    k.mesh.material.dispose();
    k.mesh.dispose();
  }

  kind(sp, genes, gravity) {
    let k = this.kinds.get(sp);
    if (!k) {
      const geo = creatureGeometry(genes, sp, gravity),
        anim = new THREE.InstancedBufferAttribute(new Float32Array(CAP * 4), 4);
      anim.setUsage(THREE.DynamicDrawUsage);
      geo.setAttribute('iAnim', anim);
      const mesh = new THREE.InstancedMesh(geo, creatureMaterial(this.shared, genes, sp), CAP);
      mesh.frustumCulled = false;
      mesh.count = 0;
      k = { sp, mesh, anim, box: geo.userData, genes };
      this.kinds.set(sp, k);
      this.group.add(mesh);
    }

    return k;
  }

  setLife(life, planet) {
    this.life = life;
    this.planet = planet;
    this.by = Array.from({ length: regions.n }, () => []);
    this.names = new Map(life.species.map((s) => [s.id, s]));
    for (let k = 0; k < life.pack.length; k += PACK) {
      if (life.pack[k + 2] === 1) {
        this.by[life.pack[k + 1]].push({
          sp: life.pack[k],
          n: life.pack[k + 3],
          g: life.pack.subarray(k + 4, k + 4 + 16),
        });
      }
    }

    for (const a of this.list) {
      const s = this.names.get(a.sp);
      if ((!s || s.died != null) && !a.dead) {
        if (s && s.became != null && this.names.has(s.became)) {
          a.sp = s.became;
        } else {
          a.dead = 0.01;
        }
      }
    }
  }

  wanted(view, at) {
    const d = tmp.copy(at).normalize(),
      r = nearest(regions, [d.x, d.y, d.z]),
      list = this.by ? this.by[r].slice() : [];
    const all = list.map((q) => {
      const land = q.g[AG.habitat] >= 0.5;
      const s = q.g[AG.size];

      return {
        ...q,
        land,
        count: clamp(
          Math.round(q.n * lerp(30, 11, s) * (1 + 1.2 * q.g[AG.herd])),
          1,
          lerp(10, 5, s),
        ),
      };
    });
    let sum = 0;
    for (const q of all) {
      sum += q.count;
    }

    const k = Math.min(1, this.max / Math.max(1, sum));
    for (const q of all) {
      q.count = Math.max(1, Math.round(q.count * k));
    }

    return all;
  }

  spawn(view, at, q, near, far) {
    const R = this.rng,
      sea = view.seaR;
    for (let tries = 0; tries < 10; tries++) {
      const mate =
        q.g[AG.herd] > 0.35 && R.next() < 0.75
          ? this.list.find((a) => a.sp === q.sp && !a.dead)
          : null;
      const from = mate ? mate.pos : at,
        a = R.range(0, 6.283),
        d = mate ? R.range(2, 12) : R.range(near, far);
      const up = tmp.copy(from).normalize(),
        e = tmp2.set(0.31, 0.9, 0.2).cross(up).normalize(),
        n = tmp3.copy(up).cross(e);
      const p = from
        .clone()
        .addScaledVector(e, Math.cos(a) * d)
        .addScaledVector(n, Math.sin(a) * d)
        .normalize();
      const ground = view.height(p.x, p.y, p.z),
        wet = sea > 0 && ground < sea - (q.land ? 0.1 : 1.2);
      if (view.isHole(p.x, p.y, p.z, ground) || (q.land === wet && !(q.g[AG.wings] > 0.55))) {
        continue;
      }

      const mind = {
        id: this.next++,
        sp: q.sp,
        g: Float32Array.from(q.g),
        pos: p.clone(),
        head: e.clone().applyAxisAngle(up.clone(), R.range(0, 6.283)),
        phase: R.range(0, 6),
        energy: R.range(0.45, 0.95),
        age: R.range(0.1, 0.7),
        grow: 1,
        mode: 'walk',
        wait: R.range(0, 2),
        v: 0,
        amp: 0,
        flap: 0,
        nod: 0,
        lift: 0,
        cool: R.range(20, 70),
        len: bodyLength(q.g[AG.size]) * R.range(0.88, 1.12),
      };
      mind.fly = q.g[AG.wings] > 0.55;
      mind.swim = !q.land;
      mind.air = mind.fly && R.next() < 0.6;
      mind.lift = mind.air ? R.range(6, 22) : 0;
      mind.deep = R.range(0.2, 0.8);
      this.list.push(mind);
      return mind;
    }

    return null;
  }

  fill(view, at, first) {
    if (!this.by) {
      return;
    }

    const want = this.wanted(view, at),
      have = new Map();
    for (const a of this.list) {
      if (!a.dead) {
        have.set(a.sp, (have.get(a.sp) || 0) + 1);
      }
    }

    for (const q of want) {
      let miss = q.count - (have.get(q.sp) || 0);
      if (!first) {
        miss = Math.min(miss, 1);
      }

      while (miss-- > 0 && this.list.length < this.max + 14) {
        this.spawn(view, at, q, first ? 10 : 55, first ? 90 : 120);
      }
    }
  }

  update(dt, view, at, sunUp, flora) {
    const R = this.rng,
      sea = view.seaR;
    dt = Math.min(dt, 0.05) * this.speed;
    this.clock = (this.clock || 0) - dt;
    if (this.clock < 0) {
      this.clock = 1.2;
      this.fill(view, at, false);
    }

    for (const a of this.list) {
      this.think(a, dt, view, at, sunUp, flora, R, sea);
    }

    this.list = this.list.filter((a) => !(a.dead > 7) && a.pos.distanceTo(at) < 190);
  }

  think(a, dt, view, at, sunUp, flora, R, sea) {
    const g = a.g,
      up = tmp.copy(a.pos).normalize();
    if (a.dead) {
      a.dead += dt;
      a.v = 0;
      a.amp *= 0.9;
      a.flap *= 0.9;
      const G = view.height(up.x, up.y, up.z);
      a.lift = Math.max(0, a.lift - dt * 6);
      a.pos.copy(up).multiplyScalar(a.swim ? a.pos.length() + dt * 0.4 : G + a.lift);
      return;
    }

    const top =
        (1.4 + 8.5 * g[AG.speed]) * (0.6 + 0.4 * a.len ** 0.35) * (a.fly && a.air ? 1.25 : 1),
      see = 12 + 34 * g[AG.senses];
    a.age += dt / lerp(160, 700, g[AG.size]);
    a.energy -= dt * (0.0035 + (0.006 * a.v) / 10);
    a.cool -= dt;
    a.wait -= dt;
    if (a.grow < 1) {
      a.grow = Math.min(1, a.grow + dt / 45);
    }

    if (a.wait <= 0) {
      a.wait = R.range(0.35, 0.8);
      let threat = null,
        td = see,
        prey = null,
        pd = see * 1.2,
        mate = null,
        md = 14,
        n = 0;
      const mid = new V3();
      const hungry = a.energy < 0.72;
      for (const b of this.list) {
        if (b === a || b.dead) {
          continue;
        }

        const d = b.pos.distanceTo(a.pos);
        if (d > 50) {
          continue;
        }

        if (b.sp === a.sp) {
          if (d < 26) {
            mid.add(b.pos);
            n++;
          }

          if (d < md && b.energy > 0.6 && b.grow >= 1) {
            md = d;
            mate = b;
          }

          continue;
        }

        const eats = (h, q) =>
          h.g[AG.diet] > 0.45 &&
          q.g[AG.size] < h.g[AG.size] + 0.12 &&
          q.g[AG.size] > h.g[AG.size] - 0.42 &&
          h.swim === q.swim;
        if (d < td && eats(b, a) && (b.mode === 'hunt' || d < see * 0.35)) {
          td = d;
          threat = b;
        }

        if (hungry && d < pd && eats(a, b) && !(b.air && !a.fly)) {
          pd = d;
          prey = b;
        }
      }

      const player = at.distanceTo(a.pos);
      if (player < (g[AG.size] > 0.62 || g[AG.diet] > 0.6 ? 3 : 7 + 6 * g[AG.senses]) && !threat) {
        threat = { pos: at };
      }

      if (threat) {
        a.mode = 'flee';
        a.goal = a.pos.clone().multiplyScalar(2).sub(threat.pos);
        if (a.fly) {
          a.air = true;
        }

        a.wait = 0.4;
      } else if (prey) {
        a.mode = 'hunt';
        a.prey = prey;
        if (a.fly) {
          a.air = pd > 6;
        }

        a.wait = 0.3;
      } else if (
        a.energy > 0.84 &&
        a.grow >= 1 &&
        a.cool < 0 &&
        mate &&
        this.list.length < this.max + 10
      ) {
        const c = Float32Array.from(g);
        for (let i = 0; i < 3; i++) {
          const j = R.int(16);
          c[j] = clamp(c[j] + R.gauss() * 0.05);
        }

        this.list.push({
          ...a,
          id: this.next++,
          g: c,
          pos: a.pos.clone(),
          head: a.head.clone(),
          age: 0,
          grow: 0.3,
          energy: 0.6,
          cool: 90,
          mode: 'walk',
          goal: null,
          parent: a.id,
          len: bodyLength(c[AG.size]),
        });
        a.energy -= 0.32;
        a.cool = 80;
        this.born++;
      } else if (a.energy < 0.8 && g[AG.diet] < 0.6 && !a.air) {
        if (a.mode !== 'graze' || R.next() < 0.2) {
          a.mode = R.next() < 0.45 ? 'graze' : 'walk';
          a.goal = null;
          a.wait = R.range(1.5, 4);
        }
      } else if (sunUp < -0.1 && g[AG.senses] < 0.55 && !a.air && !a.swim) {
        a.mode = 'rest';
        a.wait = 3;
      } else {
        a.mode = R.next() < 0.3 && !a.air ? 'idle' : 'walk';
        a.wait = R.range(1, 3.5);
        if (a.fly) {
          a.air = R.next() < 0.7;
        }

        a.goal = n && g[AG.herd] > 0.25 && R.next() < g[AG.herd] ? mid.divideScalar(n) : null;
      }

      if (!a.goal || a.mode === 'walk') {
        a.bend = R.range(-0.9, 0.9);
      }

      if (at.distanceTo(a.pos) > 110 && a.mode === 'walk') {
        a.goal = at.clone();
      }
    }

    let want = 0;
    if (a.mode === 'walk') {
      want = top * 0.26;
    } else if (a.mode === 'flee') {
      want = top;
    } else if (a.mode === 'hunt') {
      want = a.energy < 0.25 ? top : top * 0.96;
    }

    if (a.air && want < top * 0.45) {
      want = top * 0.45;
    }

    if (a.swim && want < top * 0.12) {
      want = top * 0.12;
    }

    if (a.mode === 'hunt') {
      const b = a.prey;
      if (!b || b.dead || !this.list.includes(b)) {
        a.mode = 'walk';
        a.wait = 0;
      } else {
        a.goal = b.pos;
        if (a.pos.distanceTo(b.pos) < 0.5 * (a.len + b.len) + 0.5) {
          b.dead = 0.01;
          b.eaten = true;
          this.died++;
          a.energy = Math.min(1, a.energy + 0.5);
          a.mode = 'graze';
          a.wait = 4;
        }
      }
    }

    if (a.mode === 'graze') {
      a.energy = Math.min(1, a.energy + dt * 0.03);
    }

    if (a.energy <= 0 || a.age > 1.15) {
      a.dead = 0.01;
      this.died++;
    }

    if (a.goal && a.mode !== 'idle' && a.mode !== 'graze') {
      tmp2.copy(a.goal).sub(a.pos);
      tmp2.addScaledVector(up, -tmp2.dot(up));
      if (tmp2.lengthSq() > 0.2) {
        a.head.lerp(tmp2.normalize(), clamp(dt * 3.2));
      }
    } else if (want > 0) {
      a.head.applyAxisAngle(up, (a.bend || 0) * dt * 0.8);
    }

    a.head.addScaledVector(up, -a.head.dot(up)).normalize();
    a.v += (want - a.v) * clamp(dt * 3);
    const step = tmp2.copy(a.pos).addScaledVector(a.head, a.v * dt),
      [x, y, z] = unit(step.x, step.y, step.z);
    let ground = view.height(x, y, z);
    const wet = sea > 0 && ground < sea - (a.swim ? 0.5 + a.len * 0.35 : 0.25);
    if (!a.air && (wet === !a.swim || view.isHole(x, y, z, ground))) {
      a.head.applyAxisAngle(up, 1.7 + R.next());
      a.goal = null;
      a.v *= 0.4;
      if (a.mode === 'flee') {
        a.mode = 'walk';
      }

      const q = unit(a.pos.x, a.pos.y, a.pos.z);
      ground = view.height(...q);
    } else {
      a.pos.set(x, y, z);
    }

    if (a.fly) {
      a.lift += clamp((a.air ? 7 + 15 * a.deep : 0) - a.lift, -5, 5) * dt * 0.7;
    }

    const dirv = a.pos.normalize();
    if (a.swim) {
      const room = Math.max(0.2, sea - ground);
      a.deep = clamp(a.deep + Math.sin(a.phase * 0.13 + a.id) * dt * 0.06, 0.12, 0.85);
      dirv.multiplyScalar(ground + room * a.deep);
    } else {
      dirv.multiplyScalar(
        Math.max(ground, a.air && sea > 0 ? sea : 0) + (a.lift > 0.15 ? a.lift : 0),
      );
    }

    const stride = Math.max(0.25, a.len * 0.5);
    a.phase +=
      dt *
      (a.air
        ? 9 / (0.5 + a.len * 0.6) + 3
        : a.swim
          ? 3 + (a.v / stride) * 0.8
          : (a.v / stride) * 2.6);
    a.amp += (clamp(a.v / Math.max(1, top * 0.4), 0, 1.1) - a.amp) * clamp(dt * 6);
    if (a.swim) {
      a.amp = Math.max(a.amp, 0.4);
    }

    a.flap += ((a.air ? 1 : 0) - a.flap) * clamp(dt * 4);
    a.nod += ((a.mode === 'graze' ? 1 : 0) + (a.mode === 'rest' ? 0.5 : 0) - a.nod) * clamp(dt * 3);
  }

  draw(gravity) {
    for (const k of this.kinds.values()) {
      k.n = 0;
    }

    const M = new THREE.Matrix4(),
      X = new V3(),
      Y = new V3(),
      Z = new V3();
    for (const a of this.list) {
      const k = this.kind(a.sp, this.kinds.has(a.sp) ? null : a.g, gravity);
      if (k.n === undefined) {
        k.n = 0;
      }

      if (k.n >= CAP) {
        continue;
      }

      const s = a.len * a.grow * (a.dead ? clamp(1 - (a.dead - 5) / 2) : 1);
      Y.copy(a.pos).normalize();
      Z.copy(a.head);
      X.crossVectors(Y, Z).normalize();
      Z.crossVectors(X, Y);
      if (a.dead) {
        const t = clamp(a.dead * 2) * 1.45;
        const c = Math.cos(t),
          q = Math.sin(t),
          x = X.clone(),
          y = Y.clone();
        X.copy(x).multiplyScalar(c).addScaledVector(y, q);
        Y.copy(y).multiplyScalar(c).addScaledVector(x, -q);
      }

      M.makeBasis(X.multiplyScalar(s), Y.multiplyScalar(s), Z.multiplyScalar(s));
      M.setPosition(a.pos.x, a.pos.y, a.pos.z);
      k.mesh.instanceMatrix.array.set(M.elements, k.n * 16);
      k.anim.array.set([a.phase, a.amp, a.flap, a.nod * (a.swim ? 0 : 1)], k.n * 4);
      a.slot = k.n++;
    }

    for (const [id, k] of [...this.kinds]) {
      if (!k.n) {
        k.idle = (k.idle || 0) + 1;
        if (k.idle > 400) {
          this.drop(k);
          this.kinds.delete(id);
        }
      } else {
        k.idle = 0;
      }

      k.mesh.count = k.n;
      k.mesh.visible = k.n > 0;
      k.mesh.instanceMatrix.needsUpdate = true;
      k.anim.needsUpdate = true;
    }
  }

  pick(origin, dir) {
    let best = null,
      bd = 1e9;
    for (const a of this.list) {
      const k = this.kinds.get(a.sp);
      if (!k) {
        continue;
      }

      tmp
        .copy(a.pos)
        .addScaledVector(tmp2.copy(a.pos).normalize(), k.box.y0 * a.len)
        .sub(origin);
      const t = tmp.dot(dir);
      if (t < 0) {
        continue;
      }

      const miss = Math.sqrt(Math.max(0, tmp.lengthSq() - t * t)),
        r = a.len * 0.6 + 0.012 * t + 0.15;
      if (miss < r && t < bd) {
        bd = t;
        best = a;
      }
    }

    return best;
  }
}
export { smooth };
