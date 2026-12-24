export const clamp = (x, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (a, b, x) => {
  const t = clamp((x - a) / (b - a));

  return t * t * (3 - 2 * t);
};
export const sigmoid = (x) => 1 / (1 + Math.exp(-x));

export function hashInt(...keys) {
  let h = 0x9e3779b9;
  for (const k of keys) {
    h = Math.imul(h ^ (k | 0), 0x85ebca6b);
    h = Math.imul(h ^ (h >>> 13), 0xc2b2ae35);
    h ^= h >>> 16;
  }

  return h >>> 0;
}

export function seedFromText(text) {
  const s = String(text).trim();
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) {
    h = Math.imul(h ^ s.charCodeAt(i), 16777619);
  }

  return h >>> 0;
}

export class Rng {
  constructor(...keys) {
    this.s = hashInt(...keys);
  }

  next() {
    this.s = (this.s + 0x6d2b79f5) | 0;
    let t = Math.imul(this.s ^ (this.s >>> 15), 1 | this.s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;

    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  }

  range(a, b) {
    return a + (b - a) * this.next();
  }

  int(n) {
    return Math.floor(this.next() * n);
  }

  pick(list) {
    return list[this.int(list.length)];
  }

  gauss() {
    const u = 1 - this.next(),
      v = this.next();

    return Math.sqrt(-2 * Math.log(u)) * Math.cos(6.283185307 * v);
  }

  dir() {
    const z = this.range(-1, 1),
      a = this.range(0, 6.283185307),
      r = Math.sqrt(1 - z * z);

    return [r * Math.cos(a), z, r * Math.sin(a)];
  }
}

function lattice(x, y, z, s) {
  let h = Math.imul(x, 0x8da6b343) ^ Math.imul(y, 0xd8163841) ^ Math.imul(z, 0xcb1ab31f) ^ s;
  h = Math.imul(h ^ (h >>> 15), 0x2c1b3c6d);
  h = Math.imul(h ^ (h >>> 12), 0x297a2d39);

  return (h ^ (h >>> 15)) >>> 0;
}

function grad(h, x, y, z) {
  h = Math.imul(h ^ (h >>> 15), 0x2c1b3c6d);
  h = Math.imul(h ^ (h >>> 12), 0x297a2d39);
  h ^= h >>> 15;
  const k = h & 15;
  const u = k < 8 ? x : y;
  const v = k < 4 ? y : k === 12 || k === 14 ? x : z;

  return (k & 1 ? -u : u) + (k & 2 ? -v : v);
}

export function noise3(x, y, z, seed) {
  const X = Math.floor(x),
    Y = Math.floor(y),
    Z = Math.floor(z);
  const fx = x - X,
    fy = y - Y,
    fz = z - Z;
  const u = fx * fx * fx * (fx * (fx * 6 - 15) + 10);
  const v = fy * fy * fy * (fy * (fy * 6 - 15) + 10);
  const w = fz * fz * fz * (fz * (fz * 6 - 15) + 10);
  const x0 = Math.imul(X, 0x8da6b343) ^ seed,
    x1 = Math.imul(X + 1, 0x8da6b343) ^ seed;
  const y0 = Math.imul(Y, 0xd8163841),
    y1 = Math.imul(Y + 1, 0xd8163841);
  const z0 = Math.imul(Z, 0xcb1ab31f),
    z1 = Math.imul(Z + 1, 0xcb1ab31f);
  const gx = fx - 1,
    gy = fy - 1,
    gz = fz - 1;
  const a0 = grad(x0 ^ y0 ^ z0, fx, fy, fz),
    a1 = grad(x1 ^ y0 ^ z0, gx, fy, fz);
  const b0 = grad(x0 ^ y1 ^ z0, fx, gy, fz),
    b1 = grad(x1 ^ y1 ^ z0, gx, gy, fz);
  const c0 = grad(x0 ^ y0 ^ z1, fx, fy, gz),
    c1 = grad(x1 ^ y0 ^ z1, gx, fy, gz);
  const d0 = grad(x0 ^ y1 ^ z1, fx, gy, gz),
    d1 = grad(x1 ^ y1 ^ z1, gx, gy, gz);
  const a = a0 + (a1 - a0) * u,
    b = b0 + (b1 - b0) * u,
    c = c0 + (c1 - c0) * u,
    d = d0 + (d1 - d0) * u;
  const e = a + (b - a) * v;

  return e + (c + (d - c) * v - e) * w;
}

export function cellRand(x, y, z, s) {
  return [
    lattice(x, y, z, s) / 4294967296,
    lattice(x, y, z, s ^ 0x51ab7) / 4294967296,
    lattice(x, y, z, s ^ 0x2c9f3) / 4294967296,
  ];
}
