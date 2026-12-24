import { Rng, clamp, lerp, smooth, noise3, seedFromText } from './core.js';
import { placeName } from './names.js';
import { DEFAULTS } from './universe.js';
import { KINDS, lifeOf } from './plan.js';
import { remnantOf } from './climate.js';
import { fateOf } from './star-fate.js';

export const CELL = 7,
  VOID = 11;
const FATE_SEED = 1777;
export const SHAPES = [
  'Spiral galaxy',
  'Barred spiral galaxy',
  'Elliptical galaxy',
  'Ring galaxy',
  'Irregular galaxy',
];
export const starEnd = (star) =>
  star.kind === 'hole' || star.kind === 'pulsar' ? 1e9 : star.born + lifeOf(star.kind, star.mass);
const LEFT = {
  whitedwarf: 'White dwarf',
  pulsar: 'Pulsar',
  hole: 'Black hole',
  ember: 'Dead ember',
};
export const leftover = (star) => LEFT[remnantOf(star.kind, star.mass)];
export const starState = (star, now) =>
  now < star.born - 260
    ? 'unborn'
    : now < star.born
      ? 'forming'
      : now > starEnd(star)
        ? 'dead'
        : now < star.born + 300
          ? 'new'
          : 'alive';
export const starKind = (star) => KINDS[star.kind].name;
export const stretch = (now) => Math.pow(Math.max(300, now) / 5000, 0.42);

function makeGalaxy(base, gx, gy, gz, i) {
  const home = gx === 0 && gy === 0 && gz === 0 && i === 0,
    r = new Rng(base, gx, gy, gz, i, 3301),
    k = r.next();
  const type = home ? 0 : k < 0.36 ? 0 : k < 0.56 ? 1 : k < 0.76 ? 2 : k < 0.86 ? 3 : 4,
    R = home
      ? 300
      : type === 2
        ? r.range(170, 460)
        : type === 4
          ? r.range(110, 200)
          : r.range(200, 420);
  const n = r.dir(),
    warm = r.range(0.04, 0.12),
    cool = r.pick([0.58, 0.6, 0.55, 0.66, 0.5, 0.8, 0.95]);

  return {
    key: `${gx},${gy},${gz},${i}`,
    home,
    seed: r.int(1e9),
    type,
    R,
    arms: type === 1 ? 2 : home ? 4 : 2 + r.int(4),
    twist: r.range(2.2, 4.6) * (r.next() < 0.5 ? -1 : 1),
    thick: type === 2 ? r.range(0.45, 0.9) : type === 4 ? 0.3 : r.range(0.03, 0.06),
    warm,
    cool,
    active: !home && r.next() < 0.13,
    n: home ? [0.25, 0.93, 0.27] : n,
    x: home ? 0 : (gx + r.next() - 0.5) * VOID,
    y: home ? 0 : (gy + r.next() - 0.5) * VOID,
    z: home ? 0 : (gz + r.next() - 0.5) * VOID,
    born: home ? 400 : Math.round(350 + 5200 * Math.pow(r.next(), 3.6)),
    name: placeName(base, gx, gy, gz, i, 61),
  };
}

export const homeGalaxy = (cfg) => makeGalaxy(seedFromText(cfg.seed), 0, 0, 0, 0);
export function galaxyByKey(cfg, key) {
  return makeGalaxy(seedFromText(cfg.seed), ...key.split(',').map(Number));
}

export const webAt = (base, x, y, z) => {
  const a = Math.abs(noise3(x * 0.055, y * 0.055, z * 0.055, base ^ 77)),
    b = Math.abs(noise3(x * 0.055 + 40, y * 0.055, z * 0.055, base ^ 78));

  return clamp(1 - Math.sqrt(a * a + b * b) * 3.1);
};

export function galaxiesAround(cfg, at, reach = 4) {
  const base = seedFromText(cfg.seed),
    c = [at.x, at.y, at.z].map((v) => Math.round(v / VOID)),
    out = [];
  for (let i = -reach; i <= reach; i++) {
    for (let j = -reach; j <= reach; j++) {
      for (let k = -reach; k <= reach; k++) {
        const x = c[0] + i,
          y = c[1] + j,
          z = c[2] + k,
          home = x === 0 && y === 0 && z === 0,
          w = webAt(base, x * VOID, y * VOID, z * VOID),
          r = new Rng(base, x, y, z, 88);
        const n = Math.max(home ? 1 : 0, Math.floor(w * w * 3.4 + r.next() * 0.75));
        for (let q = 0; q < n; q++) {
          const g = makeGalaxy(base, x, y, z, q);
          if ((home && q === 0) || Math.hypot(g.x, g.y, g.z) > 6) {
            out.push(g);
          }
        }
      }
    }
  }

  return out;
}

export function shapeAt(g, x, z) {
  const u = x / g.R,
    v = z / g.R,
    r = Math.hypot(u, v),
    a = Math.atan2(v, u),
    edge = smooth(1.05, 0.8, r);
  let arm = 0,
    bulge = Math.exp(-(r * r) / 0.017),
    disk = Math.exp(-r * 2.1) * edge;
  if (g.type === 0) {
    arm = Math.pow(0.5 + 0.5 * Math.cos(g.arms * (a - g.twist * Math.log(r + 0.12))), 2.4);
  } else if (g.type === 1) {
    const bar = smooth(0.09, 0.02, Math.abs(v)) * smooth(0.42, 0.34, Math.abs(u));
    bulge = Math.max(bulge * 0.8, bar * 0.9);
    arm =
      Math.pow(
        0.5 +
          0.5 * Math.cos(2 * (a - Math.sign(g.twist) * 2.6 * Math.log(Math.max(r, 0.36) / 0.36))),
        3,
      ) * smooth(0.28, 0.42, r);
  } else if (g.type === 2) {
    bulge = Math.exp(-r * 4.2) * 1.3 * edge;
    disk = 0;
  } else if (g.type === 3) {
    arm = Math.exp(-((r - 0.68) ** 2) / 0.011);
    disk = (0.05 + 0.75 * arm) * edge;
    bulge *= 0.8;
  } else {
    const n = noise3(u * 2.6, 0.5, v * 2.6, g.seed) + 0.5 * noise3(u * 6, 0.5, v * 6, g.seed + 1);
    arm = clamp(n * 2.2 + 0.25);
    disk = arm * smooth(0.95, 0.3, r) * 0.8;
    bulge *= 0.15;
  }

  return { r, arm, bulge, disk };
}

export function densityAt(g, x, y, z) {
  const s = shapeAt(g, x, z),
    h = y / g.R;
  const flat = Math.exp(-Math.abs(h) / g.thick),
    round = Math.exp(-(h * h) / (g.type === 2 ? 0.09 * g.thick : 0.012));

  return (
    s.bulge * round * 2.6 +
    s.disk * (0.3 + 2.4 * s.arm) * flat * (g.type === 0 || g.type === 1 ? 1.7 : 1.4) +
    0.02 * smooth(1.1, 0.7, s.r) * Math.exp(-Math.abs(h) * 5)
  );
}

const ZONES = {
  core: { sun: 1, orange: 5, dwarf: 4, giant: 0.6, twin: 2, gas: 1.5, pulsar: 1.6, hole: 1.8 },
  arm: { sun: 4, orange: 1.5, dwarf: 2.4, giant: 3.6, twin: 2.4, gas: 3, pulsar: 0.7, hole: 0.5 },
  gap: { sun: 4, orange: 3, dwarf: 6, giant: 0.4, twin: 1.6, gas: 2, pulsar: 0.7, hole: 0.4 },
  rim: { sun: 1.4, orange: 3, dwarf: 8, giant: 0.1, twin: 0.7, gas: 1, pulsar: 0.8, hole: 0.5 },
};
export const ZONE_NAMES = {
  core: 'the crowded core',
  arm: 'a bright arm',
  gap: 'the quiet space between arms',
  rim: 'the lonely edge',
};
export function zoneAt(g, x, z) {
  const s = shapeAt(g, x, z);

  return s.r < 0.17
    ? 'core'
    : s.r > 0.82
      ? 'rim'
      : g.type === 2
        ? 'gap'
        : s.arm > 0.42
          ? 'arm'
          : 'gap';
}

export function homeStar(cfg) {
  const g = homeGalaxy(cfg),
    r = 0.5,
    a = g.twist * Math.log(r + 0.12);

  return {
    id: 'home',
    g: g.key,
    x: Math.cos(a) * r * g.R,
    y: 0,
    z: Math.sin(a) * r * g.R,
    seed: cfg.seed,
    mass: cfg.starMass,
    kind: cfg.kind || 'sun',
    planets: cfg.planets,
    born: 1000,
    name: placeName(seedFromText(cfg.seed), 500),
  };
}

function reborn(cfg, g, star, slot, now) {
  let s = star,
    k = 0;
  if (now > 120000 && s.kind !== 'hole' && s.kind !== 'pulsar') {
    const A = Math.floor(now / 60000) * 60000 - 66000;
    s = next(cfg, g, star, slot, A, A + 9000 * new Rng(g.seed, ...slot, A, 7).next());
  }

  while (k++ < 400) {
    const end = starEnd(s),
      r = new Rng(g.seed, ...slot, k, Math.round(s.born), 99),
      born = Math.round(end + 420 + 3200 * r.next());
    if (now < born - 260) {
      return s;
    }

    s = next(cfg, g, star, slot, k, born);
  }

  return s;
}
function next(cfg, g, star, slot, k, born) {
  const r = new Rng(g.seed, ...slot, k, 101),
    kind = r.pick(['sun', 'sun', 'orange', 'orange', 'dwarf', 'giant', 'twin', 'gas', 'gas']),
    M = KINDS[kind].mass,
    id = `${star.id}.${k}`,
    seed = `${cfg.seed}/${id}`;

  const heir = {
    ...star,
    id,
    seed,
    kind,
    mass: Math.round(lerp(M[0], M[1], r.next()) * 100) / 100,
    planets: 3 + r.int(6),
    born: Math.round(born),
    x: star.x + r.range(-1.6, 1.6),
    y: star.y + r.range(-0.8, 0.8),
    z: star.z + r.range(-1.6, 1.6),
    name: placeName(seedFromText(seed), 500),
  };

  return fateOf(heir, new Rng(g.seed, ...slot, k, FATE_SEED));
}

function sector(cfg, g, sx, sy, sz, home, now) {
  const cx = (sx + 0.5) * CELL,
    cy = (sy + 0.5) * CELL * 0.6,
    cz = (sz + 0.5) * CELL,
    d = densityAt(g, cx, cy, cz);
  if (d < 0.004) {
    return [];
  }

  const r = new Rng(g.seed, sx, sy, sz, 1201),
    out = [],
    n = Math.min(4, Math.floor(d * 1.5 + r.next())),
    zone = zoneAt(g, cx, cz);
  for (let i = 0; i < n; i++) {
    const x = (sx + r.next()) * CELL,
      y = (sy + r.next()) * CELL * 0.6,
      z = (sz + r.next()) * CELL,
      w = ZONES[zone];
    let pick = r.next() * Object.values(w).reduce((a, b) => a + b, 0),
      kind = 'dwarf';
    for (const k in w) {
      pick -= w[k];
      if (pick <= 0) {
        kind = k;
        break;
      }
    }

    const M = KINDS[kind].mass,
      mass = Math.round(lerp(M[0], M[1], r.next()) * 100) / 100,
      planets = kind === 'dwarf' ? 4 + r.int(5) : 3 + r.int(6);
    const born = Math.round(
      g.born +
        600 +
        (zone === 'core' || g.type === 2
          ? 3200 * r.next() ** 1.5
          : zone === 'rim'
            ? 4500 * r.next()
            : 9800 * r.next()),
    );
    if (home && Math.hypot(x - home.x, y - home.y, z - home.z) < 3) {
      continue;
    }

    const id = `${g.key}|${sx},${sy},${sz},${i}`,
      seed = `${cfg.seed}/${id}`;
    out.push(
      reborn(
        cfg,
        g,
        fateOf(
          {
            id,
            g: g.key,
            born,
            x,
            y,
            z,
            seed,
            mass,
            kind,
            planets,
            zone,
            name: placeName(seedFromText(seed), 500),
          },
          new Rng(g.seed, sx, sy, sz, i, FATE_SEED),
        ),
        [sx, sy, sz, i],
        now,
      ),
    );
  }

  return out;
}

export function starsAround(cfg, g, at, now = 5000, reach = 4) {
  const c = [Math.floor(at.x / CELL), Math.floor(at.y / CELL / 0.6), Math.floor(at.z / CELL)],
    home = g.key === '0,0,0,0' ? homeStar(cfg) : null,
    out = home ? [home] : [];
  for (let i = -reach; i <= reach; i++) {
    for (let j = -reach + 1; j < reach; j++) {
      for (let k = -reach; k <= reach; k++) {
        out.push(...sector(cfg, g, c[0] + i, c[1] + j, c[2] + k, home, now));
      }
    }
  }

  return out;
}

const tones = (r) => {
  const hue = r.pick([0.95, 0.9, 0.5, 0.58, 0.04, 0.45, 0.75, 0.12, 0.66]);
  const calm = (h) => (h > 0.17 && h < 0.45 ? 0.47 : h),
    hue2 = (hue + r.pick([0.09, -0.1, 0.14, -0.17, 0.2, 0.46]) + 1) % 1;

  return { hue: calm(hue), hue2: calm(hue2) };
};
const CLOUDS = [
  'Veil',
  'Rose',
  'Lantern',
  'Harp',
  'Anvil',
  'Lagoon',
  'Feather',
  'Crown',
  'Ember',
  'Moth',
  'Coral',
  'Ribbon',
  'Cradle',
  'Thistle',
  'Whale',
  'Bell',
];
export function nebulaeAround(g, at, reach = 2) {
  const S = 34,
    c = [at.x, at.z].map((v) => Math.floor(v / S)),
    out = [];
  for (let i = -reach; i <= reach; i++) {
    for (let k = -reach; k <= reach; k++) {
      const r = new Rng(g.seed, c[0] + i, c[1] + k, 515),
        x = (c[0] + i + r.next()) * S,
        z = (c[1] + k + r.next()) * S,
        s = shapeAt(g, x, z),
        chance = g.type === 2 ? 0.05 : (0.12 + s.arm * 0.95) * smooth(1, 0.8, s.r);
      if (r.next() > chance) {
        continue;
      }

      const kind = r.next() < 0.62 ? 0 : r.next() < 0.5 ? 1 : 2;
      out.push({
        x,
        y: r.gauss() * g.R * 0.012,
        z,
        size: kind === 2 ? r.range(3, 6) : r.range(9, 21),
        kind,
        ...tones(r),
        seed: r.int(9999),
        name: `${r.pick(CLOUDS)} ${kind === 2 ? 'Remnant' : 'Nebula'}`,
      });
    }
  }

  return out;
}

export const systemOf = (star) =>
  star.id === 'home'
    ? null
    : {
        ...DEFAULTS,
        seed: star.seed,
        planets: star.planets,
        starMass: star.mass,
        kind: star.kind,
        wild: true,
      };

export function skyOf(cfg, star) {
  const g = galaxyByKey(cfg, star.g),
    s = shapeAt(g, star.x, star.z),
    r = new Rng(seedFromText(star.seed), 8080),
    core = [-star.x, -star.y, -star.z],
    l = Math.hypot(...core) || 1,
    zone = zoneAt(g, star.x, star.z);
  const near = nebulaeAround(g, star, 1)
    .map((q) => ({ q, d: Math.hypot(q.x - star.x, q.y - star.y, q.z - star.z) }))
    .sort((a, b) => a.d - b.d)[0];
  const inside = near ? clamp(1.35 - near.d / near.q.size) : 0;

  return {
    seed: r.int(9999),
    core: core.map((v) => v / l),
    coreGlow: zone === 'core' ? 1.6 : lerp(0.75, 0.12, clamp(s.r)),
    band: g.type === 2 ? 0.12 : g.type === 4 ? 0.3 : zone === 'rim' ? 0.55 : 0.85,
    thick: zone === 'core' ? 2.2 : 9,
    lean: ((l) => l.map((v, i) => (i === 1 ? Math.abs(v) : v)))(r.dir()),
    warm: g.warm,
    cool: g.cool,
    clouds: clamp(
      (zone === 'arm' ? 0.42 : zone === 'core' ? 0.3 : zone === 'rim' ? 0.03 : 0.16) *
        r.range(0.5, 1.5) +
        inside * 0.8,
    ),
    ...(near && inside > 0.1 ? { hue: near.q.hue, hue2: near.q.hue2 } : tones(r)),
    stars: zone === 'core' ? 1 : zone === 'arm' ? 0.62 : zone === 'rim' ? 0.14 : 0.36,
    zone,
    inside: near && inside > 0.25 ? near.q.name : null,
  };
}

export function skyAt(cfg, g, at) {
  const s = skyOf(cfg, { g: g.key, x: at.x, y: at.y, z: at.z, seed: `${cfg.seed}/${g.key}` }),
    k = smooth(1.5, 0.9, Math.hypot(at.x, at.z) / g.R) * smooth(0.7, 0.12, Math.abs(at.y) / g.R);

  return {
    ...s,
    band: s.band * k * 0.7,
    coreGlow: s.coreGlow * k * 0.5,
    clouds: s.clouds * k,
    stars: lerp(0.05, s.stars, k),
  };
}
