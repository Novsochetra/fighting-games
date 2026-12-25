import { Rng, clamp, lerp, seedFromText } from './core.js';
import { cells, regions } from './grid.js';
import { makeCrust } from './terrain.js';
import {
  starAt,
  stepClimate,
  refreshLand,
  refreshSea,
  regionEnv,
  shapeOf,
  remnantOf,
  explodes,
} from './climate.js';
import { emptyLife, cloneLife, stepLife, census, wipe, release, bestRegion } from './life.js';
import { placeName } from './names.js';
import { makeStar, planOf } from './plan.js';

export const NOVA = 820,
  BIRTH = 1000;
const LAND_EVERY = 40;

export const DEFAULTS = {
  seed: 'phnom-penh',
  planets: 5,
  starMass: 1,
  warm: 0,
  mutation: 1,
  lifeChance: 1,
  disasters: 1,
  kind: 'sun',
  wild: false,
};

function makePlanet(cfg, seed, i, star, b, bodies) {
  const r = new Rng(seed, i, 31),
    n = cfg.planets,
    home = Math.min(n - 1, Math.max(0, Math.round((n - 1) * 0.45)));
  const scale = Math.sqrt(star.lum0);
  const step = i - home;
  const gap = home > 3 ? Math.pow(3.7, 1 / home) : 1.55,
    wobble = r.range(0.93, 1.07);
  const dist = scale * 1.04 * Math.pow(gap, step) * (home > 3 ? 1 + (wobble - 1) * 0.3 : wobble);
  const mass = step === 0 ? r.range(0.7, 1.7) : Math.exp(r.range(Math.log(0.12), Math.log(2.8)));
  const cold = step > 0 ? 1.4 : 1;
  const f = () => new Float32Array(cells.n);
  const p = {
    i,
    name: placeName(seed, i),
    mass,
    dist,
    tilt: Math.abs(r.gauss()) * 21,
    day: Math.exp(r.range(Math.log(0.4), Math.log(step < -1 ? 14 : 3.2))),
    volcanism: r.range(0.6, 1.6),
    tectonics: r.range(0.55, 1.4),
    magnet: r.next() < 0.72,
    delivery: Math.max(0.04, step === 0 ? r.range(0.75, 1.45) : r.range(0.05, 1.5) * cold),
    phase: r.range(0, 6.283),
    spin: r.range(0, 6.283),
    incl: r.gauss() * 0.045,
    ring: r.next() < 0.24 ? r.range(1.5, 2.1) : 0,
    tint: [r.next(), r.next(), r.next()],
    crust: makeCrust(seed ^ (i * 7919 + 13)),
    age: 0,
    T: 1900,
    grad: 5,
    heat: 1,
    magma: 1,
    melt: 0,
    drift: 0,
    uplift: 0.1,
    rough: 0.2,
    pits: 0,
    cones: 0,
    volc: 1,
    eruption: 0,
    impacts: [],
    co2: 0.5 * mass,
    o2: 0,
    n2: 0.85 * mass * r.range(0.6, 1.3),
    water: 0.002,
    vapor: 0,
    press: 2,
    dust: 0,
    wet: 0,
    ice: 0,
    cloudy: 0,
    albedo: 0.1,
    flux: 1,
    sea: -9,
    oceanShare: 0,
    lapse: 40,
    g: 1,
    radius: 1500,
    relief: 150,
    elev: f(),
    moist: f(),
    env: {
      T: new Float32Array(regions.n),
      land: new Float32Array(regions.n),
      moist: new Float32Array(regions.n),
      rough: new Float32Array(regions.n),
    },
    kind: b.kind,
    host: b.host,
    orbit: b.orbit || 0,
    look: b.look || null,
    mesa: b.mesa || 0,
    spire: b.spire || 0,
    dune: b.dune || 0,
    leaf: b.leaf || 0,
    lost: false,
    stage: 0,
    microbes: 0,
    photo: 0,
    plants: 0,
    animals: 0,
    landLife: 0,
    landAnimals: 0,
    green: 0,
    plantKinds: 0,
    animalKinds: 0,
    landKinds: 0,
    seaKinds: 0,
    marks: {},
    light: 1,
    foliage: 0.3,
    life: emptyLife(),
  };
  if (!b.classic) {
    p.dist = b.dist;
    if (b.mass) {
      p.mass = b.mass;
    }

    p.co2 = 0.5 * p.mass;
    p.n2 = 0.85 * p.mass;
    p.delivery = Math.max(0.03, b.wet ?? r.range(0.1, 1.5) * (p.dist > scale ? 1.4 : 0.8));
    if (b.day) {
      p.day = b.day;
    }

    p.ring = b.host >= 0 ? 0 : p.ring;
  }

  p.delivery *= b.soak || 1;
  p.volcanism *= (b.blaze || 1) * (1 + (b.tide || 0));
  if (b.host >= 0) {
    p.incl = r.gauss() * 0.05;
    p.tilt *= 0.4;
    p.name = `${placeName(seed, b.host)} ${'abcdefghi'[bodies.slice(0, i).filter((q) => q.host === b.host).length]}`;
  }

  if (b.kind === 'gas') {
    Object.assign(p, {
      radius: b.big,
      mass: b.big / 40,
      g: 2.2,
      relief: 1,
      T: 130,
      press: 3,
      magma: 0,
      heat: 0.5,
      ring: b.ring,
      day: 0.4,
      cloudy: 0,
      rough: 0,
      uplift: 0,
      volc: 0,
      co2: 0.0001,
      n2: 3,
      grad: 8,
    });
  }

  return p;
}

export function clonePlanet(p) {
  return {
    ...p,
    elev: p.elev.slice(),
    moist: p.moist.slice(),
    rainQ: p.rainQ && p.rainQ.slice(),
    impacts: p.impacts.map((q) => ({ ...q })),
    marks: { ...p.marks },
    tint: p.tint,
    env: {
      T: p.env.T.slice(),
      land: p.env.land.slice(),
      moist: p.env.moist.slice(),
      rough: p.env.rough.slice(),
    },
    life: cloneLife(p.life),
  };
}

export class Universe {
  constructor(cfg = {}, changes = []) {
    this.cfg = { ...DEFAULTS, ...cfg };
    this.seed = seedFromText(this.cfg.seed);
    this.star = makeStar(this.cfg);
    this.end = remnantOf(this.star.kind, this.star.mass)
      ? Math.round(BIRTH + this.star.life)
      : null;
    this.changes = changes.slice();
    this.reset();
  }

  reset() {
    this.t = BIRTH;
    this.rules = {
      warm: this.cfg.warm,
      mutation: this.cfg.mutation,
      lifeChance: this.cfg.lifeChance,
      disasters: this.cfg.disasters,
    };
    this.planets = [];
    const { bodies } = planOf(this.cfg);
    bodies.forEach((b, i) =>
      this.planets.push(makePlanet(this.cfg, this.seed, i, this.star, b, bodies)),
    );
    const used = new Set([this.star.name]);
    for (const p of this.planets) {
      if (p.host >= 0) {
        p.name = `${this.planets[p.host].name} ${p.name.split(' ').at(-1)}`;
        continue;
      }

      for (let k = 1; used.has(p.name) && k < 9; k++) {
        p.name = placeName(this.seed, p.i, k);
      }

      used.add(p.name);
    }

    this.awake = 0;
    this.keepEvery = bodies.length > 8 ? 150 : 50;
    this.lifeEvery = this.cfg.kind === 'gas' ? 4 : 2;
    this.events = [];
    this.saves = new Map();
    for (const p of this.planets) {
      if (p.kind === 'gas') {
        p.flux = this.star.lum0 / (p.dist * p.dist);
        continue;
      }

      stepClimate(p, starAt(this.star, 0), this.rules);
      refreshLand(p);
      regionEnv(p);
    }

    this.save();
  }

  save() {
    this.saves.set(this.t, {
      planets: this.planets.map(clonePlanet),
      rules: { ...this.rules },
      events: this.events.length,
      awake: this.awake,
    });
    if (this.saves.size > 170) {
      const keys = [...this.saves.keys()].sort((a, b) => a - b),
        recent = keys.length - 40;
      keys.forEach((k, i) => {
        if (i > 0 && i < recent && i % 2) {
          this.saves.delete(k);
        }
      });
    }
  }

  restore(t) {
    let best = BIRTH;
    for (const k of this.saves.keys()) {
      if (k <= t && k > best) {
        best = k;
      }
    }

    const s = this.saves.get(best);
    this.t = best;
    this.planets = s.planets.map(clonePlanet);
    this.rules = { ...s.rules };
    this.events.length = s.events;
    this.awake = s.awake;
  }

  forgetAfter(t) {
    for (const k of [...this.saves.keys()]) {
      if (k > t) {
        this.saves.delete(k);
      }
    }

    if (this.t > t) {
      this.restore(t);
    }
  }

  setChanges(list, from) {
    this.changes = list.slice().sort((a, b) => a.t - b.t || a.id - b.id);
    this.forgetAfter(Math.max(BIRTH, from));
  }

  goto(t, budget = Infinity, now = () => performance.now()) {
    t = Math.max(BIRTH, Math.floor(t));
    if (t < this.t) {
      this.restore(t);
    }

    const stop = now() + budget;
    while (this.t < t) {
      this.step(t);
      if ((this.t & 3) === 0 && now() > stop) {
        break;
      }
    }

    return this.t === t;
  }

  starDies(t) {
    const kind = this.star.kind,
      boom = explodes(kind),
      reach = Math.sqrt(this.star.lum0) * (boom ? 1.3 : 2.3),
      r = new Rng(this.seed, t, 66),
      left = remnantOf(kind, this.star.mass);
    this.events.push({
      t,
      planet: -1,
      kind: 'end',
      text: boom
        ? `${this.star.name} explodes and leaves a ${left === 'hole' ? 'black hole' : 'pulsar'}`
        : kind === 'dwarf'
          ? `${this.star.name} burns out at last`
          : `${this.star.name} dies and leaves a white dwarf`,
    });
    if (kind === 'dwarf') {
      return;
    }

    for (const p of this.planets) {
      if (p.dist < reach && !p.lost) {
        if (p.stage > 0) {
          wipe(p, t, 1, r);
          census(p, t, this.seed, () => {});
        }

        p.lost = true;
        p.stage = 0;
        p.green = 0;
        p.photo = 0;
        if (p.host < 0) {
          this.log(
            p,
            'end',
            boom ? `${p.name} is torn apart` : `${p.name} is swallowed by its star`,
          );
        }
      } else if (boom && p.kind === 'rock') {
        wipe(p, t, 0.97, r);
        p.melt = 0.6;
        p.water *= 0.2;
      }
    }
  }

  rest(t) {
    const sun = starAt(this.star, t - BIRTH);
    for (const p of this.planets) {
      p.age = t - BIRTH;
      p.flux = sun.lum / (p.dist * p.dist);
      if (p.kind === 'gas' || p.lost) {
        continue;
      }

      p.T = Math.max(8, Math.pow((1361 * p.flux * 0.65) / (4 * 5.670374e-8), 0.25));
      p.heat = 0;
      p.volc = 0;
      p.magma = 0;
      p.melt = 0;
      p.dust = 0;
      p.wet = 0;
      p.cloudy = 0;
      p.vapor = 0;
      p.co2 = 1e-6;
      p.o2 = 0;
      p.press = p.T < 60 ? 0.0004 : p.n2;
      p.ice = p.water > 0.004 ? 1 : 0;
      p.grad = 6;
      p.light = 0.2;
    }
  }

  step(target = this.t + 1) {
    const t = this.t,
      age = t - BIRTH,
      sun = starAt(this.star, age);
    this.log = (p, kind, text) => this.events.push({ t, planet: p.i, kind, text });
    let touched = false;
    for (const c of this.changes) {
      if (c.t === t) {
        this.apply(c);
        touched = true;
      }
    }

    if (touched) {
      this.awake = t + 240;
    }

    if (t === this.end) {
      this.starDies(t);
    }

    if (
      this.end &&
      t > this.end + 260 &&
      t >= this.awake &&
      this.planets.every((p) => p.stage === 0 || p.lost)
    ) {
      if (!this.saves.has(t)) {
        this.save();
      }

      const next = this.changes.reduce((m, c) => (c.t > t && c.t < m ? c.t : m), Infinity);
      this.t = Math.min(Math.max(target, t + 1), next);
      this.rest(this.t);
      return;
    }

    for (const p of this.planets) {
      p.age = age;
      if (p.kind === 'gas' || p.lost) {
        p.flux = sun.lum / (p.dist * p.dist);
        continue;
      }

      p.light = clamp(0.55 + 0.45 * Math.pow(p.flux, 0.6), 0.2, 1.15);
      p.foliage =
        sun.temp < 4600
          ? 0.8
          : sun.temp > 7000
            ? 0.12
            : lerp(0.36, 0.22, clamp((sun.temp - 4600) / 2400));
      p.foliage = (p.foliage + p.leaf + 2) % 1;
      const seaWas = p.water,
        wasIce = p.ice;
      stepClimate(p, sun, this.rules);
      if (t % LAND_EVERY === p.i % LAND_EVERY || p.fresh) {
        refreshLand(p);
        regionEnv(p);
        p.fresh = false;
      } else if (t % 5 === 0) {
        if (Math.abs(seaWas - p.water) > 1e-5) {
          refreshSea(p);
        }

        regionEnv(p);
      }

      if (wasIce < 0.9 && p.ice >= 0.9 && p.water > 0.05 && !p.marks.snow) {
        p.marks.snow = 1;
        this.log(p, 'ice', 'The whole planet freezes');
      }

      if (p.ice < 0.6 && p.marks.snow) {
        p.marks.snow = 0;
        this.log(p, 'ice', 'The great freeze ends');
      }

      if (!p.marks.sea && p.water > 0.08 && p.wet > 0.5) {
        p.marks.sea = 1;
        this.log(p, 'sea', 'Oceans form');
      }

      if (p.marks.sea && p.water < 0.015) {
        p.marks.sea = 0;
        this.log(p, 'sea', 'The last ocean is gone');
      }

      this.fate(p, t);
      if ((t + p.i) % this.lifeEvery === 0) {
        stepLife(p, t, this.seed, this.rules, this.log);
      }
    }

    this.t++;
    if (this.t % this.keepEvery === 0 && !this.saves.has(this.t)) {
      this.save();
    }
  }

  fate(p, t) {
    const r = new Rng(this.seed, p.i, t, 8);
    if (p.age < 500) {
      return;
    }

    if (r.next() < this.rules.disasters / 420) {
      this.asteroid(p, t, r, Math.pow(r.next(), 1.8) * 0.75 + 0.2, r.dir());
    }

    if (r.next() < (this.rules.disasters * p.heat * p.volcanism) / 500) {
      this.erupt(p, t, r, r.range(0.35, 0.9));
    }
  }

  asteroid(p, t, r, power, d) {
    p.impacts.push({ d, w: 0.05 + 0.2 * power, a: 0.12 + 0.34 * power, t });
    if (p.impacts.length > 4) {
      p.impacts.shift();
    }

    p.dust = clamp(p.dust + power * 0.9 * clamp(p.press * 2), 0, 1);
    if (power > 0.97) {
      p.melt = 0.9;
    }

    p.fresh = true;
    if (p.stage >= 3) {
      wipe(p, t, clamp(power * 0.95), r, d);
    }

    if (power > 0.45 || p.stage >= 3) {
      this.log(p, 'hit', power > 0.7 ? 'Giant asteroid strike' : 'Asteroid strike');
    }
  }

  erupt(p, t, r, power) {
    p.eruption = power * 9;
    p.co2 += power * 0.012;
    p.dust = clamp(p.dust + power * 0.25);
    if (p.stage >= 3) {
      wipe(p, t, power * 0.45, r);
    }

    if (power > 0.6 || p.stage >= 3) {
      this.log(p, 'fire', 'Supervolcano eruption');
    }
  }

  apply(c) {
    const p = this.planets[c.planet],
      r = new Rng(this.seed, c.id, 99);
    if (c.rule) {
      this.rules[c.rule] = c.value;
      return;
    }

    if (!p) {
      return;
    }

    if (p.lost || (p.kind === 'gas' && c.set !== 'dist')) {
      return;
    }

    if (c.set) {
      p[c.set] = c.value;
      p.fresh = true;
      if (c.set === 'dist') {
        for (const q of this.planets) {
          if (q.host === p.i) {
            q.dist = c.value;
          }
        }
      }

      if (c.set === 'co2' || c.set === 'o2') {
        p.press = p.co2 + p.o2 + p.n2;
      }

      return;
    }

    switch (c.act) {
      case 'asteroid':
        this.asteroid(p, this.t, r, c.value, c.dir || r.dir());
        break;
      case 'volcano':
        this.erupt(p, this.t, r, c.value);
        break;
      case 'plague':
        wipe(p, this.t, c.value, r, null, false);
        this.log(p, 'end', 'A plague spreads');
        break;
      case 'sterilize':
        wipe(p, this.t, 1, r);
        p.stage = 0;
        p.microbes = 0;
        p.photo = 0;
        p.marks.land = p.marks.walk = 0;
        census(p, this.t, this.seed, this.log);
        break;
      case 'seedlife':
        if (p.stage < 1) {
          p.stage = 1;
          p.microbes = 0.25;
          this.log(p, 'life', 'You planted the first life');
        } else if (p.stage < 4) {
          p.o2 = Math.max(p.o2, 0.05);
          p.stage = Math.max(p.stage, 2);
          this.log(p, 'life', 'You gave life a push');
        }

        break;
      case 'release': {
        const id = release(
          p,
          c.kind,
          c.genes,
          c.region ?? bestRegion(p, r, c.genes[c.kind === 'plant' ? 8 : 7] < 0.5),
          this.t,
          this.seed,
          null,
          0.15,
        );
        if (c.name) {
          p.life.species.get(id).name = c.name;
        }

        p.stage = Math.max(p.stage, c.kind === 'animal' ? 4 : 3);
        p.microbes = Math.max(p.microbes, 0.3);
        census(p, this.t, this.seed, () => {});
        this.log(p, 'you', `You released ${p.life.species.get(id).name}`);
      }
    }
  }
}

export { shapeOf };
