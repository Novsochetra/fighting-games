import * as THREE from '../vendor/three/three.module.min.js';

export class Mesher {
  constructor() {
    this.pos = [];
    this.nor = [];
    this.col = [];
    this.ext = [];
    this.idx = [];
    this.pen = [1, 1, 1];
    this.tag = [0, 0, 0, 0];
    this.pivot = null;
    this.piv = [];
  }

  get n() {
    return this.pos.length / 3;
  }

  vert(p, q, tag = this.tag) {
    this.pos.push(...p);
    this.nor.push(...q);
    this.col.push(...this.pen);
    this.ext.push(...tag);
    this.piv.push(...(this.pivot || [0, 0, 0]));

    return this.n - 1;
  }

  tube(path, radii, sides = 8, o = {}) {
    const start = this.n,
      rings = path.length,
      flat = o.flat || 1;
    let up = new THREE.Vector3(...(o.up || [0, 1, 0]));
    const P = path.map((p) => new THREE.Vector3(...p));
    for (let i = 0; i < rings; i++) {
      const dir = P[Math.min(i + 1, rings - 1)]
        .clone()
        .sub(P[Math.max(i - 1, 0)])
        .normalize();
      if (Math.abs(dir.dot(up)) > 0.98) {
        up = new THREE.Vector3(0, 0, 1);
      }

      const x = new THREE.Vector3().crossVectors(up, dir).normalize(),
        y = new THREE.Vector3().crossVectors(dir, x);
      const slope =
        (radii[Math.min(i + 1, rings - 1)] - radii[Math.max(i - 1, 0)]) /
        Math.max(1e-4, P[Math.min(i + 1, rings - 1)].distanceTo(P[Math.max(i - 1, 0)]));
      if (o.paint) {
        this.pen = o.paint(i / (rings - 1));
      }

      for (let s = 0; s < sides; s++) {
        const a = (s / sides) * Math.PI * 2,
          c = Math.cos(a),
          t = Math.sin(a);
        const n = x
          .clone()
          .multiplyScalar(c)
          .addScaledVector(y, t)
          .addScaledVector(dir, -slope)
          .normalize();
        const r = radii[i];
        this.vert(
          [
            P[i].x + (x.x * c + y.x * t * flat) * r,
            P[i].y + (x.y * c + y.y * t * flat) * r,
            P[i].z + (x.z * c + y.z * t * flat) * r,
          ],
          [n.x, n.y, n.z],
          o.tag ? o.tag(i / (rings - 1)) : this.tag,
        );
      }
    }

    for (let i = 0; i < rings - 1; i++) {
      for (let s = 0; s < sides; s++) {
        const a = start + i * sides + s,
          b = start + i * sides + ((s + 1) % sides);
        this.idx.push(a, b, b + sides, a, b + sides, a + sides);
      }
    }

    for (const [ring, sign] of [
      [0, -1],
      [rings - 1, 1],
    ]) {
      if (radii[ring] < 1e-3) {
        continue;
      }

      const q = P[Math.min(ring + 1, rings - 1)]
          .clone()
          .sub(P[Math.max(ring - 1, 0)])
          .normalize()
          .multiplyScalar(sign),
        c = this.vert(path[ring], [q.x, q.y, q.z], o.tag ? o.tag(ring ? 1 : 0) : this.tag);
      for (let s = 0; s < sides; s++) {
        const a = start + ring * sides + s,
          b = start + ring * sides + ((s + 1) % sides);
        sign < 0 ? this.idx.push(c, b, a) : this.idx.push(c, a, b);
      }
    }
  }

  blob(c, r, detail = 1, squash = [1, 1, 1], bump = 0, rnd = null) {
    const g = new THREE.IcosahedronGeometry(1, detail),
      p = g.attributes.position,
      seen = new Map(),
      map = [];
    for (let i = 0; i < p.count; i++) {
      const v = [p.getX(i), p.getY(i), p.getZ(i)],
        key = v.map((q) => q.toFixed(3)).join();
      if (!seen.has(key)) {
        const k = 1 + (rnd ? (rnd.next() - 0.5) * bump : 0);
        const n = new THREE.Vector3(
          v[0] / squash[0],
          v[1] / squash[1],
          v[2] / squash[2],
        ).normalize();
        const keep = this.pen,
          sh = 0.78 + 0.34 * (v[1] * 0.5 + 0.5);
        if (rnd) {
          this.pen = keep.map((q) => q * sh);
        }

        seen.set(
          key,
          this.vert(
            [
              c[0] + v[0] * r * squash[0] * k,
              c[1] + v[1] * r * squash[1] * k,
              c[2] + v[2] * r * squash[2] * k,
            ],
            [n.x, n.y, n.z],
          ),
        );
        this.pen = keep;
      }

      map.push(seen.get(key));
    }

    this.idx.push(...map);
  }

  sheet(points, cols, normal) {
    const start = this.n,
      rows = points.length / cols;
    for (const p of points) {
      this.vert(p, normal);
    }

    for (let j = 0; j < rows - 1; j++) {
      for (let i = 0; i < cols - 1; i++) {
        const a = start + j * cols + i;
        this.idx.push(a, a + 1, a + cols + 1, a, a + cols + 1, a + cols);
      }
    }
  }

  geometry() {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.pos, 3));
    g.setAttribute('normal', new THREE.Float32BufferAttribute(this.nor, 3));
    g.setAttribute('aCol', new THREE.Float32BufferAttribute(this.col, 3));
    g.setAttribute('aExt', new THREE.Float32BufferAttribute(this.ext, 4));
    g.setAttribute('aPivot', new THREE.Float32BufferAttribute(this.piv, 3));
    g.setIndex(this.idx);

    return g;
  }
}
