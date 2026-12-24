import { Rng, clamp, smooth, noise3, cellRand } from './core.js';

export const PLATES = 9,
  CONES = 6,
  IMPACTS = 4;
const SHARP = 16;

export function makeCrust(seed) {
  const r = new Rng(seed, 77),
    plates = [];
  for (let i = 0; i < PLATES; i++) {
    let c = r.dir();
    for (let tries = 0; tries < 30; tries++) {
      if (plates.every((p) => p.c0[0] * c[0] + p.c0[1] * c[1] + p.c0[2] * c[2] < 0.62)) {
        break;
      }

      c = r.dir();
    }

    plates.push({
      c0: c,
      axis: r.dir(),
      rate: r.range(0.35, 1),
      base: r.next() < 0.45 ? r.range(0.12, 0.42) : r.range(-0.55, -0.15),
    });
  }

  const cones = [];
  for (let i = 0; i < CONES; i++) {
    cones.push({ d: r.dir(), w: r.range(0.07, 0.17), a: r.range(0.35, 0.95) });
  }

  return { seed: r.int(1e9), plates, cones };
}

function invRotation(axis, angle) {
  const [x, y, z] = axis,
    c = Math.cos(-angle),
    s = Math.sin(-angle),
    t = 1 - c;

  return [
    t * x * x + c,
    t * x * y - s * z,
    t * x * z + s * y,
    t * x * y + s * z,
    t * y * y + c,
    t * y * z - s * x,
    t * x * z - s * y,
    t * y * z + s * x,
    t * z * z + c,
  ];
}

export function crustAt(crust, shape) {
  const m = [],
    c = [],
    v = [],
    base = [];
  for (const p of crust.plates) {
    const q = invRotation(p.axis, p.rate * shape.drift);
    m.push(q);
    const o = p.c0;
    c.push([
      q[0] * o[0] + q[3] * o[1] + q[6] * o[2],
      q[1] * o[0] + q[4] * o[1] + q[7] * o[2],
      q[2] * o[0] + q[5] * o[1] + q[8] * o[2],
    ]);
    v.push(p.axis.map((a) => a * p.rate));
    base.push(p.base);
  }

  return { seed: crust.seed, cones: crust.cones, m, c, v, base, shape };
}

function pits(x, y, z, f, seed) {
  const px = x * f,
    py = y * f,
    pz = z * f;
  const X = Math.floor(px - 0.5),
    Y = Math.floor(py - 0.5),
    Z = Math.floor(pz - 0.5);
  let h = 0;
  for (let i = 0; i < 2; i++) {
    for (let j = 0; j < 2; j++) {
      for (let k = 0; k < 2; k++) {
        const r = cellRand(X + i, Y + j, Z + k, seed);
        const dx = X + i + 0.35 + 0.3 * r[0] - px,
          dy = Y + j + 0.35 + 0.3 * r[1] - py,
          dz = Z + k + 0.35 + 0.3 * r[2] - pz;
        h +=
          bowl(Math.sqrt(dx * dx + dy * dy + dz * dz) / (0.14 + 0.2 * r[0])) * (0.4 + 0.6 * r[1]);
      }
    }
  }

  return h / f;
}

function bowl(q) {
  if (q > 1.6) {
    return 0;
  }

  return q < 1 ? -1.1 + 1.6 * q * q * q * q : 0.5 * Math.pow((1.6 - q) / 0.6, 2);
}

export function heightAt(K, x, y, z) {
  const S = K.shape,
    s = K.seed;
  const wx = 0.16 * noise3(x * 2.3, y * 2.3, z * 2.3, s + 11),
    wy = 0.16 * noise3(x * 2.3, y * 2.3, z * 2.3, s + 12),
    wz = 0.16 * noise3(x * 2.3, y * 2.3, z * 2.3, s + 13);
  let ax = x + wx,
    ay = y + wy,
    az = z + wz;
  const l = 1 / Math.sqrt(ax * ax + ay * ay + az * az);
  ax *= l;
  ay *= l;
  az *= l;
  const w = [];
  let top = -2,
    sum = 0;
  for (let i = 0; i < PLATES; i++) {
    const c = K.c[i];
    w[i] = c[0] * ax + c[1] * ay + c[2] * az;
    if (w[i] > top) {
      top = w[i];
    }
  }

  let cx = 0,
    cy = 0,
    cz = 0;
  for (let i = 0; i < PLATES; i++) {
    w[i] = Math.exp(SHARP * (w[i] - top));
    sum += w[i];
  }

  for (let i = 0; i < PLATES; i++) {
    w[i] /= sum;
    const c = K.c[i];
    cx += w[i] * c[0];
    cy += w[i] * c[1];
    cz += w[i] * c[2];
  }

  let land = 0,
    div = 0;
  for (let i = 0; i < PLATES; i++) {
    if (w[i] < 0.002) {
      continue;
    }

    const m = K.m[i],
      v = K.v[i],
      c = K.c[i];
    const lx = m[0] * ax + m[1] * ay + m[2] * az,
      ly = m[3] * ax + m[4] * ay + m[5] * az,
      lz = m[6] * ax + m[7] * ay + m[8] * az;
    land +=
      w[i] *
      (K.base[i] +
        0.62 * noise3(lx * 1.8, ly * 1.8, lz * 1.8, s + 20 + i) +
        0.3 * noise3(lx * 4.1, ly * 4.1, lz * 4.1, s + 40 + i));
    const ux = v[1] * az - v[2] * ay,
      uy = v[2] * ax - v[0] * az,
      uz = v[0] * ay - v[1] * ax;
    div += SHARP * w[i] * ((c[0] - cx) * ux + (c[1] - cy) * uy + (c[2] - cz) * uz);
  }

  const push = clamp(-div * 0.42, 0, 1.25),
    pull = clamp(div * 0.3, 0, 1);
  const shelf = Math.tanh(land * 2.6) * 0.42 + land * 0.18;
  let ridge = 0,
    amp = 0.56,
    f = 5.2,
    carry = 1;
  for (let o = 0; o < 4; o++) {
    let n = 1 - Math.abs(noise3(x * f, y * f, z * f, s + 60 + o)) * 1.55;
    n = n > 0 ? n * n : 0;
    ridge += n * amp * carry;
    carry = clamp(n * 1.5);
    amp *= 0.5;
    f *= 2.13;
  }

  const upland = smooth(-0.1, 0.45, land);
  let h = shelf - pull * 0.16 * S.uplift;
  h += S.uplift * (push * (0.22 + 0.95 * ridge) + upland * 0.2 * ridge);
  const rough = S.rough * (0.35 + 0.65 * upland);
  h +=
    rough *
    (0.1 * noise3(x * 9, y * 9, z * 9, s + 70) +
      0.05 * noise3(x * 21, y * 21, z * 21, s + 71) +
      0.022 * noise3(x * 47, y * 47, z * 47, s + 72) +
      0.009 * noise3(x * 110, y * 110, z * 110, s + 73) +
      0.0032 * noise3(x * 290, y * 290, z * 290, s + 74));
  if (S.spire > 0.01) {
    const n =
      noise3(x * 23, y * 23, z * 23, s + 90) * 1.7 -
      0.42 +
      0.35 * noise3(x * 61, y * 61, z * 61, s + 91);
    if (n > 0) {
      h += S.spire * 1.15 * Math.pow(n, 1.35) * (0.4 + 0.6 * upland);
    }
  }

  if (S.mesa > 0.01) {
    const q = h * 7.5 + 0.35 * noise3(x * 5, y * 5, z * 5, s + 92),
      f = q - Math.floor(q);
    h += ((Math.floor(q) + smooth(0.3, 0.62, f) - q) / 7.5) * S.mesa * smooth(-0.15, 0.1, h);
  }

  if (S.dune > 0.01) {
    const w = noise3(x * 6, y * 6, z * 6, s + 93) * 5,
      t = Math.abs(
        Math.sin((x + z * 0.6) * 105 + w * 4 + noise3(x * 30, y * 30, z * 30, s + 94) * 2),
      );
    h += S.dune * 0.052 * (1 - t) * (0.5 + 0.5 * smooth(0.5, 0.1, h));
  }

  if (S.pits > 0.01) {
    h +=
      S.pits *
      (pits(x, y, z, 2.7, s + 80) * 1.0 +
        pits(x, y, z, 7, s + 81) * 1.1 +
        pits(x, y, z, 19, s + 82) * 1.2 +
        pits(x, y, z, 52, s + 83) * 1.2);
  }

  if (S.cones > 0.01) {
    for (const c of K.cones) {
      const q = Math.sqrt(Math.max(0, 2 * (1 - (c.d[0] * x + c.d[1] * y + c.d[2] * z)))) / c.w;
      if (q < 1) {
        h += S.cones * c.a * (Math.pow(1 - q, 1.6) * 0.95 - 0.34 * clamp(1 - q * 7.5));
      }
    }
  }

  for (const p of S.impacts) {
    const q = Math.sqrt(Math.max(0, 2 * (1 - (p.d[0] * x + p.d[1] * y + p.d[2] * z)))) / p.w;
    if (q < 1.6) {
      h += p.a * bowl(q);
    }
  }

  return h;
}

export function seaLevelFor(heights, amount) {
  if (amount <= 0.0005) {
    return -9;
  }

  let lo = -2,
    hi = 3;
  for (let i = 0; i < 26; i++) {
    const s = (lo + hi) / 2;
    let v = 0;
    for (let k = 0; k < heights.length; k++) {
      if (heights[k] < s) {
        v += s - heights[k];
      }
    }

    if (v / heights.length < amount) {
      lo = s;
    } else {
      hi = s;
    }
  }

  return lo;
}
