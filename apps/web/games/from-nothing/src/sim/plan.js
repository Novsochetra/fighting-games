import { Rng, clamp, lerp, seedFromText } from './core.js';
import { placeName } from './names.js';

export const KINDS = {
  sun: { name: 'Sun-like star', mass: [0.85, 1.2] },
  orange: { name: 'Orange star', mass: [0.62, 0.82] },
  dwarf: { name: 'Red dwarf', mass: [0.3, 0.55] },
  giant: { name: 'Blue giant', mass: [1.65, 2.3] },
  twin: { name: 'Twin suns', mass: [0.75, 1.1] },
  gas: { name: 'Kingdom of giants', mass: [0.85, 1.15] },
  pulsar: { name: 'Pulsar', mass: [1.4, 1.41] },
  hole: { name: 'Black hole', mass: [8, 30] },
  red: { name: 'Red supergiant', mass: [9, 16], isAlwaysAlone: true },
  hyper: { name: 'Blue hypergiant', mass: [20, 40], isAlwaysAlone: true },
};
const TWO = 6.283185;
const SHORT_LIVES = { red: 3600, hyper: 2400 };

export function lifeOf(kind, m) {
  if (kind === 'pulsar') {
    return 9000;
  }

  if (kind === 'hole') {
    return 11000;
  }

  if (kind === 'dwarf') {
    return 60000;
  }

  if (kind === 'red' || kind === 'hyper') {
    return SHORT_LIVES[kind];
  }

  return Math.round(Math.min(12500, 10500 * Math.pow(m, -2.4)));
}

export function makeStar(cfg) {
  const m = cfg.starMass,
    kind = cfg.kind || 'sun',
    name = placeName(seedFromText(cfg.seed), 500),
    life = lifeOf(kind, m);
  if (kind === 'pulsar') {
    return { kind, name, life, mass: m, lum0: 0.7, temp0: 15000, size0: 900, xuv: 14 };
  }

  if (kind === 'hole') {
    return { kind, name, life, mass: m, lum0: 1, temp0: 4700, size0: 2500, xuv: 3 };
  }

  if (kind === 'red') {
    return { kind, name, life, mass: m, lum0: 60, temp0: 2150, size0: 5200 * m, xuv: 1 };
  }

  if (kind === 'hyper') {
    return { kind, name, life, mass: m, lum0: 90, temp0: 19000, size0: 1050 * m, xuv: 6 };
  }

  const s = {
    kind,
    name,
    life,
    mass: m,
    lum0: Math.pow(m, 3.8),
    temp0: 5778 * Math.pow(m, 0.55),
    size0: 7000 * Math.pow(m, 0.9),
    xuv: kind === 'dwarf' ? 1.6 : 1,
  };
  if (kind === 'dwarf') {
    s.size0 = 4300;
    s.temp0 = 2500 + 1700 * m;
  }

  if (kind === 'giant') {
    s.temp0 = 9000 + 3500 * (m - 1.6);
  }

  if (kind === 'twin') {
    const k = lerp(0.45, 0.95, new Rng(seedFromText(cfg.seed), 71).next()),
      m2 = m * k;
    s.size0 *= 0.72;
    s.twin = { size: 5100 * Math.pow(m2, 0.9), temp: k < 0.72 ? 3500 + 900 * m2 : 7200 };
    s.lum0 += Math.pow(m2, 3.8);
  }

  return s;
}

const ROCKS = [
  [0.03, 0.6, 0.4],
  [0.6, 0.18, 0.4],
  [0.1, 0.55, 0.5],
  [0.76, 0.3, 0.42],
  [0.42, 0.28, 0.36],
  [0.1, 0.12, 0.66],
  [0.65, 0.08, 0.22],
  [0.96, 0.42, 0.5],
  [0.5, 0.35, 0.36],
];
const SEAS = [
  [0.58, 0.8, 0.17],
  [0.58, 0.8, 0.17],
  [0.49, 0.85, 0.17],
  [0.42, 0.7, 0.15],
  [0.94, 0.65, 0.17],
  [0.12, 0.75, 0.2],
  [0.76, 0.55, 0.18],
  [0.5, 0.25, 0.32],
];
const SKIES = [
  [0.048, 0.125, 0.33],
  [0.048, 0.125, 0.33],
  [0.04, 0.19, 0.22],
  [0.15, 0.08, 0.27],
  [0.26, 0.14, 0.055],
  [0.26, 0.085, 0.14],
  [0.07, 0.2, 0.1],
];
const LEAVES = [0, 0, 0, 0.2, 0.42, -0.2, 0.6, 0.32];
const GASES = [
  [
    [0.08, 0.5, 0.72],
    [0.05, 0.6, 0.45],
    [0.1, 0.25, 0.85],
  ],
  [
    [0.58, 0.55, 0.6],
    [0.62, 0.7, 0.4],
    [0.54, 0.3, 0.82],
  ],
  [
    [0.47, 0.4, 0.62],
    [0.5, 0.55, 0.36],
    [0.42, 0.22, 0.84],
  ],
  [
    [0.75, 0.35, 0.55],
    [0.8, 0.5, 0.34],
    [0.95, 0.35, 0.78],
  ],
  [
    [0.13, 0.55, 0.66],
    [0.09, 0.65, 0.42],
    [0.16, 0.3, 0.86],
  ],
  [
    [0.99, 0.55, 0.5],
    [0.02, 0.7, 0.3],
    [0.06, 0.4, 0.76],
  ],
];

function wildLook(r) {
  const vary = (c, a = 0.03) => [
    c[0] + r.range(-a, a),
    clamp(c[1] * r.range(0.8, 1.2)),
    clamp(c[2] * r.range(0.85, 1.15)),
  ];
  const rock = vary(r.pick(ROCKS)),
    other = vary(r.next() < 0.55 ? [rock[0] + 0.06, rock[1] * 0.7, rock[2] * 0.7] : r.pick(ROCKS));

  return {
    rock,
    rock2: other,
    sand: [
      rock[0] + r.range(-0.03, 0.08),
      clamp(rock[1] * 0.8 + 0.1),
      clamp(0.55 + 0.14 * r.next()),
    ],
    sea: vary(r.pick(SEAS), 0.02),
    sky: r.pick(SKIES),
  };
}

export function planOf(cfg) {
  const seed = seedFromText(cfg.seed),
    star = makeStar(cfg),
    kind = star.kind,
    r = new Rng(seed, 4141),
    au = Math.sqrt(star.lum0) * 1.04,
    bodies = [],
    belts = [];
  if (cfg.planets === 0) {
    return { star, bodies, belts, theme: 'plain' };
  }

  const wild = !!cfg.wild,
    theme = wild
      ? r.pick(['plain', 'plain', 'ocean', 'dust', 'ice', 'fire', 'needles', 'mesas'])
      : 'plain';
  const rock = (o) => bodies.push({ kind: 'rock', host: -1, ...o }),
    n = cfg.planets;
  const giant = (dist, moons, big = 1) => {
    const host = bodies.length;
    bodies.push({
      kind: 'gas',
      host: -1,
      dist,
      big: lerp(4300, 8200, r.next()) * big,
      look: {
        bands: r.pick(GASES),
        freq: r.range(5, 15),
        swirl: r.range(0.2, 1.1),
        storm: r.next(),
      },
      ring: r.next() < 0.5 ? r.range(1.24, 1.42) : 0,
    });
    let o = r.range(2.7, 3.3);
    for (let k = 0; k < moons; k++) {
      rock({
        host,
        dist,
        orbit: o,
        mass: Math.exp(r.range(Math.log(0.06), Math.log(0.75))),
        tide: Math.max(0, 1.6 - 0.35 * o),
      });
      o *= r.range(1.32, 1.6);
    }
  };
  const row = (count, first, gap, make = () => ({})) => {
    let d = first;
    for (let i = 0; i < count; i++) {
      rock({ dist: au * d * r.range(0.96, 1.04), ...make(i, d) });
      d *= gap * r.range(0.95, 1.07);
    }

    return d;
  };
  if (kind === 'sun' || kind === 'orange') {
    for (let i = 0; i < n; i++) {
      rock({ classic: true });
    }

    const last = Math.pow(
      n > 7 ? Math.pow(3.7, 1 / Math.max(1, Math.round((n - 1) * 0.45))) : 1.55,
      n - 1 - Math.round((n - 1) * 0.45),
    );
    if (!wild || r.next() < 0.75) {
      giant(au * last * 1.9, 1 + r.int(3));
    }

    if (r.next() < 0.5) {
      belts.push({ dist: au * last * 1.42, width: 0.09, n: 2600 });
    }
  } else if (kind === 'dwarf') {
    row(n, 0.55, 1.27, () => ({ mass: r.range(0.25, 1.7), day: r.range(5, 18) }));
  } else if (kind === 'giant') {
    const end = row(Math.max(2, n - 1), 0.5, 1.5, () => ({ mass: r.range(0.4, 3) }));
    giant(au * end * 1.1, 2 + r.int(2));
    belts.push(
      { dist: au * 0.42, width: 0.12, n: 2600 },
      { dist: au * end * 1.7, width: 0.2, n: 4200 },
    );
  } else if (kind === 'twin') {
    const end = row(n, 0.72, 1.42, (i, d) =>
      Math.abs(d - 1) < 0.18 ? { mass: r.range(0.7, 1.5), wet: r.range(0.6, 1.4) } : {},
    );
    if (r.next() < 0.6) {
      giant(au * end * 1.2, 2);
    }

    if (r.next() < 0.5) {
      belts.push({ dist: au * end, width: 0.07, n: 2200 });
    }
  } else if (kind === 'gas') {
    if (r.next() < 0.7) {
      rock({ dist: au * 0.45 });
    }

    giant(au * r.range(0.96, 1.1), 3 + r.int(3), 1.15);
    giant(au * r.range(2.1, 2.5), 2 + r.int(3));
    if (r.next() < 0.6) {
      giant(au * r.range(4.2, 4.8), 1 + r.int(2), 0.8);
    }

    belts.push({ dist: au * 1.62, width: 0.1, n: 3400 });
  } else if (kind === 'pulsar') {
    row(3 + r.int(2), 0.55, 1.6, () => ({ mass: r.range(0.3, 2.2), wet: r.range(0, 0.25) }));
    belts.push({ dist: au * 0.34, width: 0.25, n: 3000 });
  } else {
    row(3 + r.int(3), 0.98, 1.38, () => ({ mass: r.range(0.4, 2) }));
    giant(au * 3.4, 2);
    belts.push({ dist: au * 2.6, width: 0.1, n: 2600 });
  }

  bodies.forEach((b, i) => {
    const q = new Rng(seed, i, 777);
    b.leaf = 0;
    if (!wild || b.kind === 'gas') {
      if (b.kind === 'rock' && !b.classic) {
        b.look = wildLook(q, theme);
      }

      return;
    }

    b.look = wildLook(q, theme);
    b.leaf = q.pick(LEAVES);
    b.mesa = theme === 'mesas' ? q.range(0.6, 1) : q.next() < 0.25 ? q.range(0.4, 1) : 0;
    b.spire = theme === 'needles' ? q.range(0.5, 1) : q.next() < 0.16 ? q.range(0.3, 0.9) : 0;
    b.dune = theme === 'dust' ? q.range(0.5, 1) : q.next() < 0.25 ? q.range(0.3, 1) : 0;
    b.soak =
      theme === 'ocean'
        ? q.range(1.5, 2.6)
        : theme === 'dust'
          ? q.range(0.05, 0.4)
          : theme === 'ice'
            ? q.range(1.1, 1.8)
            : 1;
    b.blaze = theme === 'fire' ? q.range(1.6, 2.6) : 1;
  });

  return { star, bodies, belts, theme };
}

export function countOf(cfg) {
  const b = planOf(cfg).bodies,
    moons = b.filter((q) => q.host >= 0).length,
    giants = b.filter((q) => q.kind === 'gas').length;

  return { planets: b.length - moons, moons, giants };
}
export { TWO };
