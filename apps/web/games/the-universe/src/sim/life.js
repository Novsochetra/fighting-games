import { Rng, clamp, lerp, smooth, sigmoid } from './core.js';
import { regions } from './grid.js';
import { groundHue } from './climate.js';
import { speciesName } from './names.js';

export const PLANT = [
  'height',
  'warmth',
  'thirst',
  'leaf',
  'thorns',
  'hue',
  'branching',
  'crown',
  'habitat',
  'bloom',
];
export const ANIMAL = [
  'size',
  'legs',
  'speed',
  'diet',
  'fur',
  'reach',
  'armor',
  'habitat',
  'wings',
  'senses',
  'hue',
  'pattern',
  'herd',
  'horns',
  'tail',
  'snout',
];
export const STAGES = ['No life', 'Microbes', 'Oxygen makers', 'Simple plants', 'Animals'];
const P = Object.fromEntries(PLANT.map((k, i) => [k, i])),
  A = Object.fromEntries(ANIMAL.map((k, i) => [k, i]));
const WEIGHT = {
  plant: [1, 0.9, 0.7, 0.7, 0.6, 0.15, 0.35, 0.35, 1.2, 0.2],
  animal: [1.2, 1.1, 0.7, 1.1, 0.8, 0.7, 0.7, 1.2, 1.1, 0.4, 0.12, 0.15, 0.4, 0.4, 0.35, 0.4],
};
const NEUTRAL = {
  plant: [0, 0, 0, 0, 0, 1, 1, 1, 0, 1],
  animal: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1],
};
const MAX_LOCAL = { plant: 4, animal: 6 },
  MAX_SPECIES = { plant: 24, sea: 16, land: 26 };

export const massOf = (size) => Math.pow(10, lerp(-2, 4, size));
export const legsOf = (v) => [0, 2, 4, 6, 8][clamp(Math.round(v * 4), 0, 4)];
export const plantTopt = (v) => lerp(238, 332, v);

export const emptyLife = () => ({
  species: new Map(),
  cells: regions.dirs.map(() => ({ plant: [], animal: [] })),
  nextId: 1,
});

export function cloneLife(L) {
  return {
    nextId: L.nextId,
    species: new Map([...L.species].map(([k, s]) => [k, s.died == null ? { ...s } : s])),
    cells: L.cells.map((c) => ({ plant: c.plant.map(copyDeme), animal: c.animal.map(copyDeme) })),
  };
}
const copyDeme = (d) => ({
  sp: d.sp,
  kind: d.kind,
  r: d.r,
  n: d.n,
  press: d.press || 0,
  rate: d.rate || 0,
  g: d.g.slice(),
});

function addSpecies(L, kind, genes, parent, t, seedKey, made) {
  const id = L.nextId++;
  L.species.set(id, {
    id,
    kind,
    parent,
    born: t,
    died: null,
    first: Float32Array.from(genes),
    last: Float32Array.from(genes),
    name: speciesName(kind, id, genes, seedKey),
    peak: 0,
    made: !!made,
    n: 0,
    spread: 0,
  });

  return id;
}

export function distance(kind, a, b) {
  const w = WEIGHT[kind];
  let s = 0;
  for (let i = 0; i < w.length; i++) {
    let d = Math.abs(a[i] - b[i]);
    if ((kind === 'plant' && i === P.hue) || (kind === 'animal' && i === A.hue)) {
      d = Math.min(d, 1 - d);
    }

    s += w[i] * d * d;
  }

  return Math.sqrt(s);
}

function siteOf(p, r) {
  const E = p.env,
    T = E.T[r],
    land = E.land[r],
    moist = E.moist[r];
  const seaT = clamp(1 - Math.abs(T - 294) / 52) * smooth(262, 274, T);

  return {
    T,
    land,
    moist,
    seaT,
    rough: E.rough[r],
    g: p.g,
    air: clamp(p.press, 0, 4),
    o2: p.o2,
    co2: p.co2,
    light: p.light,
    foliage: p.foliage,
  };
}

function plantGain(g, S) {
  const w = (S.T - plantTopt(g[P.warmth])) / 15,
    warm = Math.exp(-w * w);
  const h = g[P.height],
    leaf = g[P.leaf],
    th = g[P.thirst];
  const drink = lerp(1, clamp(S.moist / (0.06 + 0.8 * th)), 0.95) * (0.42 + 0.72 * th);
  const damp = clamp(S.moist * 1.5) * smooth(270, 292, S.T);
  const leafy = 0.34 * (leaf - 0.5) * (damp * 2.6 - 0.85);
  const land = g[P.habitat];
  const room =
    land * land * S.land * lerp(drink + leafy, 0, clamp(-S.moist + 0.02) * 20) +
    (1 - land) * (1 - land) * (1 - S.land) * (0.55 + 0.5 * S.seaT) * (1 - 0.5 * h);
  const tint = Math.abs(g[P.hue] - S.foliage),
    glow = 1 - 0.55 * Math.min(tint, 1 - tint);
  const cost =
    0.05 +
    (0.15 * h * h * (0.4 + 0.6 * S.g) + 0.16 * g[P.thorns] + 0.05 * leaf * (1 - damp)) *
      (0.4 + 0.6 * land);

  return {
    make: 1.25 * warm * room * S.light * glow,
    cost,
    room: warm * (land * S.land + (1 - land) * (1 - S.land)),
  };
}

function shade(gi, gj) {
  const h = 2 * sigmoid((gj[P.height] - gi[P.height]) * 7);
  const dt = (gi[P.warmth] - gj[P.warmth]) / 0.3,
    dw = (gi[P.thirst] - gj[P.thirst]) / 0.35,
    dh = (gi[P.habitat] - gj[P.habitat]) / 0.4,
    dz = (gi[P.height] - gj[P.height]) / 0.5;

  return h * Math.exp(-(dt * dt + dw * dw + dh * dh + 0.7 * dz * dz) * 0.5);
}

const share = (a, b) => {
  const d = (a - b) / 0.42;

  return Math.exp(-d * d);
};

function bite(a, pl) {
  const mouth = 0.62 * a[A.size] + 0.62 * a[A.reach] + 0.35 * a[A.wings],
    h = pl[P.height] * (0.2 + 0.8 * pl[P.habitat]);
  const d = (mouth - h) / (mouth < h ? 0.2 : 0.5);

  return (
    Math.exp(-d * d) *
    (1 - 0.8 * pl[P.thorns] * (1 - 0.45 * a[A.size] - 0.25 * a[A.snout])) *
    share(a[A.habitat], pl[P.habitat])
  );
}

function hunt(a, b, S) {
  const d = (a[A.size] - 0.1 - b[A.size]) / (0.17 + 0.12 * a[A.herd]);
  if (d < -2.6 || d > 3.2) {
    return 0;
  }

  const hide = Math.abs(b[A.hue] - S.bg),
    seen = Math.min(hide, 1 - hide) * 0.5;
  const run = (q) =>
    q[A.speed] * (1 - 0.5 * q[A.armor]) * (1 - 0.25 * q[A.fur] * smooth(290, 306, S.T));
  const edge =
    1.6 * run(a) +
    0.6 * a[A.senses] +
    0.4 * a[A.wings] +
    seen +
    0.3 * a[A.herd] -
    1.6 * run(b) -
    0.45 * b[A.senses] -
    0.8 * b[A.armor] -
    0.45 * b[A.herd] -
    0.35 * b[A.horns] * b[A.size];

  return (
    Math.exp(-d * d) *
    sigmoid(edge * 2.4 - 0.35) *
    share(a[A.habitat], b[A.habitat]) *
    (1 - 0.75 * b[A.wings] * (1 - a[A.wings]))
  );
}

function upkeep(a, S) {
  const s = a[A.size],
    land = a[A.habitat],
    legs = legsOf(a[A.legs]);
  const load =
    1.15 * a[A.speed] ** 2 +
    0.5 * a[A.senses] ** 2 +
    0.75 * a[A.armor] ** 2 +
    0.6 * a[A.reach] ** 2 +
    0.5 * a[A.wings] +
    0.22 * a[A.fur] +
    0.25 * a[A.horns] ** 2 +
    0.35 * a[A.herd] ** 2;
  let c = 0.19 * (1 - 0.42 * s) * (1 + load * (0.55 + 0.45 * load));
  const comfort = lerp(303, 252, a[A.fur] * 0.85 + s * 0.15),
    dt = (S.T - comfort) / 24;
  const inWater = 1 - land;
  c += Math.min(0.5, 0.11 * dt * dt) * (land + inWater * 0.45);
  if (S.T < 266) {
    c += 0.25 * inWater;
  }

  c += land * S.g * 0.3 * Math.pow(s, 3.2) * (legs >= 6 ? 0.8 : 1);
  c +=
    land *
      (legs === 0
        ? 0.17
        : legs === 2
          ? 0.02 + 0.05 * s
          : 0.012 * (legs - 2) - 0.025 * S.rough * (legs - 2) * 0.5) +
    inWater * 0.02 * legs;
  c += Math.max(0, 0.28 * s + 0.07 - S.o2) * land + Math.max(0, 0.22 * s + 0.02 - S.o2) * inWater;
  c +=
    a[A.wings] *
      Math.max(0, s - (0.42 / Math.max(S.g, 0.3)) * Math.min(1.5, 0.5 + 0.5 * S.air)) *
      1.6 +
    a[A.wings] * inWater * 0.35;

  return c;
}

function meal(g, foodP, foodA, n, rivals, S, taste) {
  const veg = Math.pow(1 - g[A.diet], 1.05),
    meat = Math.pow(g[A.diet], 1.05);
  const area = clamp(g[A.habitat] * S.land + (1 - g[A.habitat]) * (1 - S.land)) + 0.02;
  const crowd = rivals + n * (0.8 + 0.7 * g[A.herd]);
  const herb = (veg * foodP) / (foodP + 0.16 + 0.9 * crowd),
    carn = (1.45 * meat * foodA * 5.5) / (foodA * 5.5 + 0.17 + 2.6 * crowd);
  const speed = 1 + 0.08 * g[A.speed] * g[A.senses] + 0.1 * Math.cos((g[A.hue] - taste) * 6.283185);

  return {
    total: 0.82 * (herb + carn) * Math.min(1, area * 1.5) * speed,
    meatPart: carn / (herb + carn + 1e-9),
  };
}

const tasteOf = (id) => (id * 0.61803399) % 1;

function animalRate(g, cell, S, self, n) {
  let fp = 0,
    fa = 0,
    riv = 0,
    loss = 0;
  if (g[A.diet] < 0.92) {
    for (const q of cell.plant) {
      fp += q.n * bite(g, q.g);
    }
  }

  const hunts = g[A.diet] > 0.12;
  for (const b of cell.animal) {
    if (b === self) {
      continue;
    }

    if (hunts) {
      fa += b.n * hunt(g, b.g, S);
    }

    const ds = (g[A.size] - b.g[A.size]) / 0.2,
      dd = (g[A.diet] - b.g[A.diet]) / 0.3,
      dr = (g[A.reach] - b.g[A.reach]) / 0.35,
      dh = (g[A.habitat] - b.g[A.habitat]) / 0.4,
      dw = (g[A.wings] - b.g[A.wings]) / 0.5;
    riv += b.n * Math.exp(-(ds * ds + dd * dd + dr * dr + dh * dh + dw * dw) * 0.6);
    if (b.g[A.diet] > 0.25 && b.press > 0) {
      loss += b.press * hunt(b.g, g, S);
    }
  }

  const m = meal(g, fp, fa, n, riv, S, tasteOf(self ? self.sp : 0));

  return {
    r: m.total - upkeep(g, S) - Math.min(loss, 0.6),
    eat: m.total,
    meatPart: m.meatPart,
    fa,
    fp,
  };
}

function mutate(g, kind, rng, rate, step) {
  const c = g.slice(),
    N = NEUTRAL[kind];
  const k = 1 + rng.int(3);
  for (let i = 0; i < k; i++) {
    const j = rng.int(c.length);
    let d = rng.gauss() * step * (N[j] ? 1.3 : 1);
    if (kind === 'animal' && j === A.legs) {
      d = rng.next() < 0.25 * rate ? (rng.next() < 0.5 ? -0.25 : 0.25) : rng.gauss() * 0.02;
    }

    if ((kind === 'animal' && j === A.hue) || (kind === 'plant' && j === P.hue)) {
      c[j] = (c[j] + d + 1) % 1;
    } else {
      c[j] = clamp(c[j] + d);
    }
  }

  return c;
}

function firstPlant(p) {
  return Float32Array.from([
    0.04,
    clamp((p.T + 12 - 238) / 94),
    0.5,
    0.4,
    0.05,
    p.foliage,
    0.5,
    0.5,
    0.02,
    0.2,
  ]);
}
function firstAnimal() {
  return Float32Array.from([
    0.16, 0, 0.2, 0.12, 0.05, 0.05, 0.1, 0.02, 0, 0.12, 0.5, 0.3, 0.1, 0.05, 0.5, 0.2,
  ]);
}

export function release(p, kind, genes, r, t, seedKey, parent = null, n = 0.1) {
  const L = p.life,
    id = addSpecies(L, kind, genes, parent, t, seedKey, parent === null);
  L.cells[r][kind].push({ sp: id, kind, r, n, g: Float32Array.from(genes) });

  return id;
}

export function bestRegion(p, rng, water) {
  let best = 0,
    score = -1;
  for (let r = 0; r < regions.n; r++) {
    const E = p.env,
      w = water ? 1 - E.land[r] : E.land[r];
    const s =
      w *
      clamp(1 - Math.abs(E.T[r] - 296) / 45) *
      (water ? 1 : 0.2 + E.moist[r]) *
      (0.7 + 0.3 * rng.next());
    if (s > score) {
      score = s;
      best = r;
    }
  }

  return best;
}

export function stepLife(p, t, seed, rules, log) {
  const rng = new Rng(seed, p.i, t, 5),
    L = p.life,
    rate = rules.mutation;
  const livable =
    p.water > 0.02 && p.T > 255 && p.T < 372 && p.magma < 0.05 && p.press > 0.02 && p.ice < 0.97;
  const comfort = livable ? clamp(1.15 - Math.abs(p.T - 298) / 60) : 0;
  if (p.stage === 0) {
    if (livable && p.age > 160 && rng.next() < 0.0084 * comfort * rules.lifeChance) {
      p.stage = 1;
      p.microbes = 0.01;
      log(p, 'life', 'First life: microbes');
    }

    return;
  }

  const hardy = p.water > 0.004 && p.T > 235 && p.T < 395 && p.magma < 0.1 && p.press > 0.004;
  p.microbes = clamp(p.microbes + (hardy ? 0.02 * (comfort + 0.05 - p.microbes) : -0.12), 0, 1);
  if (!hardy && p.microbes <= 0) {
    if (p.stage > 0) {
      log(p, 'end', 'All life is gone');
    }

    p.stage = 0;
    p.photo = 0;
    p.green = 0;
    wipe(p, t, 1, rng);
    census(p, t, seed, log);
    p.marks = { snow: p.marks.snow, sea: p.marks.sea };
    return;
  }

  if (p.stage === 1 && p.microbes > 0.12 && rng.next() < 0.009 * rate * comfort) {
    p.stage = 2;
    log(p, 'air', 'Microbes learn to use sunlight. Oxygen begins');
  }

  if (p.stage === 2 && p.o2 > 0.018 && rng.next() < 0.022 * rate * comfort) {
    p.stage = 3;
    release(p, 'plant', firstPlant(p), bestRegion(p, rng, true), t, seed);
    log(p, 'plant', 'First plants, in the sea');
  }

  if (p.stage === 3 && p.o2 > 0.03 && p.plants > 1.5 && rng.next() < 0.06 * rate) {
    p.stage = 4;
    release(p, 'animal', firstAnimal(), bestRegion(p, rng, true), t, seed);
    log(p, 'animal', 'First animals');
  }

  if (p.stage === 4 && p.animalKinds === 0 && (t + p.i) % 12 === 8) {
    p.stage = 3;
  }

  p.photo = p.stage >= 2 ? 0.55 * p.microbes * p.light + 0.75 * clamp(p.plants / 60) : 0;
  if (p.stage < 3) {
    return;
  }

  const greenBefore = p.landLife,
    sites = [];
  let plants = 0,
    landPlants = 0,
    animals = 0,
    landAnimals = 0;
  for (let r = 0; r < regions.n; r++) {
    const c = L.cells[r];
    if (!c.plant.length && !c.animal.length) {
      sites.push(null);
      continue;
    }

    const S = siteOf(p, r);
    S.bg = groundHue(S.T, S.moist, S.land > 0.3 ? 0.5 : 0);
    if (S.land < 0.3) {
      S.bg = 0.55;
    }

    sites.push(S);
    const graze = new Float64Array(c.plant.length);
    for (const a of c.animal) {
      const q = animalRate(a.g, c, S, a, a.n);
      a.rate = q.r;
      a.q = q;
      a.nextPress = q.fa > 1e-6 ? (q.eat * q.meatPart * a.n * 0.95) / (q.fa + 0.03) : 0;
      if (q.fp > 1e-6) {
        const k = (q.eat * (1 - q.meatPart) * a.n) / (q.fp + 0.05);
        c.plant.forEach((pl, i) => {
          graze[i] += k * bite(a.g, pl.g);
        });
      }
    }

    c.plant.forEach((d, i) => {
      const G = plantGain(d.g, S);
      let crowd = 0;
      for (const o of c.plant) {
        crowd += o === d ? o.n : o.n * shade(d.g, o.g);
      }

      const g =
        G.make * (1 - crowd / Math.max(0.02, 1.15 * G.room)) -
        G.cost -
        Math.min(0.5, graze[i] * 0.8);
      d.rate = g;
      if (rng.next() < 0.5 * rate) {
        const m = mutate(d.g, 'plant', rng, rate, 0.05),
          H = plantGain(m, S);
        let cr = 0,
          eaten = 0;
        for (const o of c.plant) {
          cr += o === d ? o.n : o.n * shade(m, o.g);
        }

        if (graze[i] > 0) {
          eaten = (graze[i] * (1 - 0.8 * m[P.thorns])) / Math.max(0.2, 1 - 0.8 * d.g[P.thorns]);
        }

        const h =
          H.make * (1 - cr / Math.max(0.02, 1.15 * H.room)) - H.cost - Math.min(0.5, eaten * 0.8);
        if (h > g || rng.next() < 0.03) {
          for (let k = 0; k < m.length; k++) {
            d.g[k] = m[k];
          }
        }
      }
    });
    for (const a of c.animal) {
      if (rng.next() < 0.6 * rate) {
        const m = mutate(a.g, 'animal', rng, rate, 0.05),
          q = animalRate(m, c, S, a, a.n);
        if (q.r > a.rate || rng.next() < 0.025) {
          a.g = m;
        }

        if (
          rng.next() < 0.02 * rate &&
          a.n > 0.02 &&
          c.animal.length < MAX_LOCAL.animal * 1.7 &&
          p.seaKinds + p.landKinds < 42
        ) {
          const child = mutate(a.g, 'animal', rng, rate, 0.12),
            ashore =
              p.landLife > 1.5 &&
              p.landKinds < 6 &&
              S.land > 0.25 &&
              a.g[A.habitat] < 0.5 &&
              rng.next() < 0.5;
          const j = rng.pick([
            A.diet,
            A.diet,
            A.size,
            A.size,
            A.reach,
            A.habitat,
            A.wings,
            A.herd,
            A.horns,
          ]);
          child[j] = clamp(child[j] + rng.range(0.22, 0.6) * (rng.next() < 0.5 ? -1 : 1));
          if (ashore) {
            child[A.habitat] = rng.range(0.75, 1);
            child[A.size] = Math.min(child[A.size], rng.range(0.1, 0.5));
            child[A.diet] *= 0.4;
          }

          if (child[A.habitat] > 0.4 && legsOf(child[A.legs]) === 0 && rng.next() < 0.7) {
            child[A.legs] = rng.pick([0.25, 0.5, 0.5, 0.75, 1]);
          }

          const e = animalRate(child, c, S, null, 0.01);
          if (
            e.r > 0.015 &&
            (child[A.habitat] > 0.5 ? p.landKinds < MAX_SPECIES.land : p.seaKinds < MAX_SPECIES.sea)
          ) {
            c.animal.push({
              sp: addSpecies(L, 'animal', child, a.sp, t, seed),
              kind: 'animal',
              r,
              n: 0.012,
              g: child,
              rate: e.r,
              nextPress: 0,
            });
          }
        }
      }
    }

    if (
      rng.next() < 0.03 * rate &&
      c.plant.length &&
      c.plant.length < MAX_LOCAL.plant * 1.7 &&
      p.plantKinds < MAX_SPECIES.plant
    ) {
      const d = rng.pick(c.plant),
        child = mutate(d.g, 'plant', rng, rate, 0.12);
      const j = rng.pick([P.height, P.height, P.habitat, P.habitat, P.leaf, P.warmth, P.thirst]);
      child[j] = clamp(child[j] + rng.range(0.2, 0.7) * (rng.next() < 0.45 ? -1 : 1));
      if (p.o2 < 0.05) {
        child[P.habitat] = Math.min(child[P.habitat], 0.3);
      }

      const G = plantGain(child, S);
      let cr = 0;
      for (const o of c.plant) {
        cr += o.n * shade(child, o.g);
      }

      if (G.make * (1 - cr / Math.max(0.02, 1.15 * G.room)) - G.cost > 0.03) {
        c.plant.push({
          sp: addSpecies(L, 'plant', child, d.sp, t, seed),
          kind: 'plant',
          r,
          n: 0.02,
          g: child,
          rate: 0.1,
        });
      }
    }

    for (const kind of ['plant', 'animal']) {
      const list = c[kind];
      for (const d of list) {
        d.n *= Math.exp(clamp((d.rate || 0) * (kind === 'plant' ? 2.2 : 2), -1.6, 0.7));
        d.press = d.nextPress || 0;
      }

      let keep = list.filter((d) => d.n > 0.002);
      if (keep.length > MAX_LOCAL[kind]) {
        const h = kind === 'plant' ? P.habitat : A.habitat,
          room = [MAX_LOCAL[kind], MAX_LOCAL[kind]];
        const best = new Set(
          keep
            .slice()
            .sort((x, y) => y.n - x.n)
            .filter((d) => room[d.g[h] > 0.5 ? 1 : 0]-- > 0),
        );
        keep = keep.filter((d) => best.has(d));
      }

      c[kind] = keep;
      for (const d of keep) {
        if (kind === 'plant') {
          plants += d.n;
          landPlants += d.n * d.g[P.habitat] * S.land;
        } else {
          animals += d.n;
          if (d.g[A.habitat] > 0.6 && S.land > 0.2) {
            landAnimals += d.n;
          }
        }
      }
    }
  }

  spread(p, rng);
  p.plants = plants;
  p.animals = animals;
  p.landLife = landPlants;
  p.landAnimals = landAnimals;
  p.green = clamp(landPlants / 45);
  if (!p.marks.land && landPlants > 1.2 && greenBefore <= landPlants) {
    p.marks.land = 1;
    log(p, 'plant', 'Plants reach the land');
  }

  if (!p.marks.walk && landAnimals > 0.25) {
    p.marks.walk = 1;
    log(p, 'animal', 'Animals walk on land');
  }

  if ((t + p.i) % 12 === 0 || ((t + p.i) % 6 === 0 && (t + p.i) % 4 !== 0)) {
    census(p, t, seed, log);
  }
}

function spread(p, rng) {
  const L = p.life,
    E = p.env;
  for (let r = 0; r < regions.n; r++) {
    for (const kind of ['plant', 'animal']) {
      for (const d of L.cells[r][kind]) {
        const move = kind === 'plant' ? 0.45 : 0.4 + 0.3 * d.g[A.speed] + 0.3 * d.g[A.wings];
        if (rng.next() > move) {
          continue;
        }

        const to = rng.pick(regions.near[r]),
          hab = d.g[kind === 'plant' ? P.habitat : A.habitat],
          fly = kind === 'animal' ? d.g[A.wings] : 0.08;
        const fit = hab * E.land[to] + (1 - hab) * (1 - E.land[to]);
        if (fit < 0.14 && rng.next() > fly * 0.5) {
          continue;
        }

        if (hab > 0.5 && E.rough[to] > 0.8 && rng.next() > 0.3 + fly) {
          continue;
        }

        const list = L.cells[to][kind],
          same = list.find((o) => o.sp === d.sp);
        const flow = d.n * 0.05;
        if (same) {
          const k = clamp(flow / (same.n + flow + 1e-6), 0, 0.22);
          for (let j = 0; j < d.g.length; j++) {
            if (!(j === (kind === 'plant' ? P.hue : A.hue)) || Math.abs(d.g[j] - same.g[j]) < 0.5) {
              same.g[j] += (d.g[j] - same.g[j]) * k;
            }
          }

          same.n += flow * 0.3;
          d.n -= flow * 0.3;
        } else if (list.length < MAX_LOCAL[kind] * 2 && d.n > 0.012) {
          list.push({
            sp: d.sp,
            kind,
            r: to,
            n: Math.min(flow, 0.05),
            g: d.g.slice(),
            rate: 0,
            press: 0,
          });
        }
      }
    }
  }
}

export function census(p, t, seed, log) {
  const L = p.life,
    groups = new Map();
  for (const c of L.cells) {
    for (const kind of ['plant', 'animal']) {
      for (const d of c[kind]) {
        if (!groups.has(d.sp)) {
          groups.set(d.sp, []);
        }

        groups.get(d.sp).push(d);
      }
    }
  }

  let plantKinds = 0,
    animalKinds = 0;
  p.landKinds = p.seaKinds = 0;
  for (const [id, list] of groups) {
    if (L.species.get(id).kind === 'plant') {
      plantKinds++;
    } else {
      animalKinds++;
      if (average(list)[A.habitat] > 0.5) {
        p.landKinds++;
      } else {
        p.seaKinds++;
      }
    }
  }

  for (const [id, list] of [...groups]) {
    const s = L.species.get(id),
      mean = average(list);
    const room =
      s.kind === 'plant'
        ? plantKinds < MAX_SPECIES.plant
        : mean[A.habitat] > 0.5
          ? p.landKinds < MAX_SPECIES.land
          : p.seaKinds < MAX_SPECIES.sea;
    if (list.length > 1 && room) {
      let a = list[0],
        far = 0;
      for (const d of list) {
        const q = distance(s.kind, d.g, mean);
        if (q > far) {
          far = q;
          a = d;
        }
      }

      if (far > 0.2) {
        const other = [],
          stay = [];
        let c1 = a.g.slice(),
          c2 = mean;
        for (let it = 0; it < 3; it++) {
          other.length = stay.length = 0;
          for (const d of list) {
            (distance(s.kind, d.g, c1) < distance(s.kind, d.g, c2) ? other : stay).push(d);
          }

          if (!other.length || !stay.length) {
            break;
          }

          c1 = average(other);
          c2 = average(stay);
        }

        if (other.length && stay.length && distance(s.kind, c1, c2) > 0.36) {
          const small = weigh(other) < weigh(stay) ? other : stay,
            big = small === other ? stay : other;
          const nid = addSpecies(L, s.kind, average(small), id, t, seed);
          for (const d of small) {
            d.sp = nid;
          }

          groups.set(nid, small);
          groups.set(id, big);
          if (s.kind === 'plant') {
            plantKinds++;
          } else {
            animalKinds++;
            if (c1[A.habitat] > 0.5) {
              p.landKinds++;
            } else {
              p.seaKinds++;
            }
          }
        }
      }
    }
  }

  for (const [id, list] of [...groups]) {
    const s = L.species.get(id),
      now = average(list);
    if (distance(s.kind, s.first, now) < 0.5 || t - s.born < 40) {
      continue;
    }

    const nid = addSpecies(L, s.kind, now, id, t, seed);
    for (const d of list) {
      d.sp = nid;
    }

    s.died = t;
    s.became = nid;
    s.last = now;
    groups.delete(id);
    groups.set(nid, list);
  }

  let lost = 0;
  const before = animalKinds;
  p.plantKinds = plantKinds;
  p.animalKinds = animalKinds;
  for (const s of [...L.species.values()]) {
    if (s.died != null) {
      continue;
    }

    const list = groups.get(s.id);
    if (!list) {
      if (
        t - s.born < 25 &&
        s.peak < 4 &&
        !s.made &&
        ![...L.species.values()].some((o) => o.parent === s.id)
      ) {
        L.species.delete(s.id);
      } else {
        s.died = t;
        if (s.kind === 'animal') {
          lost++;
        }
      }

      continue;
    }

    s.last = average(list);
    s.n = weigh(list);
    s.spread = list.length;
    s.peak = Math.max(s.peak, list.length);
    if (s.kind === 'animal' && s.spread >= 3) {
      const g = s.last;
      for (const [key, hit, text] of FIRSTS) {
        if (!p.marks[key] && hit(g)) {
          p.marks[key] = 1;
          log(p, 'animal', `${text}: ${s.name}`);
        }
      }
    }
  }

  if (lost >= 7 && lost > 0.3 * (before + lost)) {
    log(p, 'end', `Mass extinction: ${lost} animal species lost`);
  }
}
const FIRSTS = [
  ['hunter', (g) => g[A.diet] > 0.65, 'First hunters'],
  ['wings', (g) => g[A.wings] > 0.6, 'First flying animals'],
  ['giant', (g) => g[A.habitat] > 0.6 && massOf(g[A.size]) > 2500, 'Land giants'],
  ['whale', (g) => g[A.habitat] < 0.3 && massOf(g[A.size]) > 4000, 'Sea giants'],
];

const weigh = (list) => list.reduce((a, d) => a + d.n, 0);
function average(list) {
  const g = new Float32Array(list[0].g.length),
    w = weigh(list) || 1,
    hue = list[0].kind === 'plant' ? P.hue : A.hue;
  let sx = 0,
    sy = 0;
  for (const d of list) {
    for (let j = 0; j < g.length; j++) {
      g[j] += (d.g[j] * d.n) / w;
    }

    sx += Math.cos(d.g[hue] * 6.283185) * d.n;
    sy += Math.sin(d.g[hue] * 6.283185) * d.n;
  }

  g[hue] = (Math.atan2(sy, sx) / 6.283185 + 1) % 1;

  return g;
}

export function wipe(p, t, power, rng, at = null, picky = true) {
  const L = p.life;
  for (let r = 0; r < regions.n; r++) {
    for (const kind of ['plant', 'animal']) {
      const d0 = at
        ? Math.acos(
            clamp(
              at[0] * regions.dirs[r][0] + at[1] * regions.dirs[r][1] + at[2] * regions.dirs[r][2],
              -1,
              1,
            ),
          )
        : 1.2;
      const near = at ? Math.exp(-d0 * 1.6) : 0.4;
      L.cells[r][kind] = L.cells[r][kind].filter((d) => {
        const big = kind === 'animal' && picky ? d.g[A.size] * 0.55 : 0,
          shelter = kind === 'animal' ? (1 - d.g[A.habitat]) * 0.2 : 0.22;
        const risk =
          power >= 1
            ? 1
            : clamp(
                power * (power > 0.65 ? 1.35 : 1) * (0.5 + near * 1.1 + big - shelter),
                0,
                0.99,
              );
        d.n *= 1 - risk * 0.8;

        return rng.next() > risk * (power > 0.65 ? 0.99 : 0.9) || power < 0.02;
      });
      if (power >= 1) {
        L.cells[r][kind] = [];
      }
    }
  }
}

export { P as PG, A as AG };
