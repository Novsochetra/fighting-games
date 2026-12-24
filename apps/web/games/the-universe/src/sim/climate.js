import { clamp, lerp, smooth, noise3 } from './core.js';
import { cells, regions } from './grid.js';
import { crustAt, heightAt, seaLevelFor } from './terrain.js';

const OCEAN = 0.27;
export const LAPSE = 46;

const NEVER_SWELLS = ['dwarf', 'red', 'hyper'];
const HOLE_MASS = { giant: 2, red: 12, hyper: 0 };
export const explodes = (kind) => kind in HOLE_MASS;
export const remnantOf = (kind, mass) =>
  kind === 'hole' || kind === 'pulsar'
    ? null
    : explodes(kind)
      ? mass >= HOLE_MASS[kind]
        ? 'hole'
        : 'pulsar'
      : kind === 'dwarf'
        ? 'ember'
        : 'whitedwarf';

export function starAt(star, t) {
  const left = remnantOf(star.kind, star.mass),
    past = left ? t - star.life : -1;
  if (past > 0) {
    if (left === 'hole') {
      return { lum: 0.012, temp: 4300, size: 1500, swell: 0, xuv: 2, phase: 'hole' };
    }

    if (left === 'pulsar') {
      return {
        lum: 0.02 * Math.exp(-past / 2500) + 0.0006,
        temp: 15000,
        size: 700,
        swell: 0,
        xuv: 8,
        phase: 'pulsar',
      };
    }

    const cool = Math.exp(-past / 1600);
    if (left === 'ember') {
      return {
        lum: 0.002 * cool + 0.00002,
        temp: 1800,
        size: star.size0 * 0.6,
        swell: 0,
        xuv: 0.1,
        phase: 'ember',
      };
    }

    return {
      lum: 0.03 * Math.exp(-past / 500) + 0.0008 * Math.exp(-past / 9000) + 0.00002,
      temp: 4200 + 17000 * cool,
      size: 620,
      swell: 0,
      xuv: 0.4,
      phase: 'whitedwarf',
    };
  }

  const f = clamp(t / star.life),
    swell = !left || NEVER_SWELLS.includes(star.kind) ? 0 : smooth(0.965, 1, f);

  return {
    lum: (star.lum0 / (1 + 0.32 * (1 - 1.85 * f))) * (1 + 60 * swell * swell),
    temp: lerp(star.temp0 * (0.96 + 0.04 * f), 3300, swell),
    size: star.size0 * (0.9 + 0.2 * f) * (1 + 14 * swell * swell),
    swell,
    xuv: star.xuv || 1,
    phase: star.kind,
  };
}

export const gravityOf = (mass) => mass / Math.pow(Math.pow(mass, 0.27), 2);
export const radiusOf = (mass) => 1500 * Math.pow(mass, 0.27);
export const pressureOf = (p) => p.co2 + p.n2 + p.o2 + p.vapor;

export function latTemp(p, y) {
  return p.T + p.grad * (1 / 3 - y * y);
}

function coldShare(p, limit) {
  if (Math.abs(p.grad) < 0.5) {
    return p.T < limit ? 1 : 0;
  }

  const s2 = 1 / 3 - (limit - p.T) / p.grad;

  return p.grad > 0 ? 1 - Math.sqrt(clamp(s2)) : Math.sqrt(clamp(s2));
}

export function shapeOf(p) {
  return {
    drift: p.drift,
    uplift: p.uplift,
    rough: p.rough,
    pits: p.pits,
    cones: p.cones,
    impacts: p.impacts,
    mesa: p.mesa || 0,
    spire: p.spire || 0,
    dune: (p.dune || 0) * (1 - 0.8 * (p.wet || 0)),
  };
}

export function stepClimate(p, sun, rules, dt = 1) {
  const g = gravityOf(p.mass),
    age = p.age;
  p.heat = Math.exp(-age / (3400 * Math.pow(p.mass, 0.5)));
  p.magma = Math.max(
    Math.exp(-age / 45) * 1.15 - 0.05,
    sun.swell > 0.5 && p.flux > 40 ? 1 : 0,
    p.melt,
  );
  p.melt *= 0.93;
  if (p.melt < 0.02) {
    p.melt = 0;
  }

  const active = clamp(p.heat * 1.35 - 0.16) * p.tectonics * smooth(60, 380, age);
  p.drift += 0.0019 * active * dt;
  const eros = p.wet * 0.7 + clamp(p.press, 0, 1.5) * 0.15;
  p.uplift +=
    ((0.18 + 1.0 * clamp(active * 1.5, 0, 1.35)) * smooth(40, 700, age) - p.uplift) *
    (0.002 + 0.0035 * eros) *
    dt;
  p.rough += (0.55 + 0.45 * smooth(60, 500, age) - p.rough) * 0.01 * dt;
  const storm = 0.02 * smooth(70, 200, age) * Math.exp(-Math.max(0, age - 200) / 260);
  p.pits += (storm * (1 - p.pits) - p.pits * (0.0002 + 0.02 * eros + 0.002 * active)) * dt;
  const volc = (0.25 + p.heat) * p.volcanism * clamp(p.heat * 2.2 + 0.05) + p.eruption;
  p.eruption *= 0.8;
  if (p.eruption < 0.01) {
    p.eruption = 0;
  }

  p.volc = volc;
  p.cones += (clamp(volc * 0.95, 0, 1.3) * smooth(50, 300, age) - p.cones) * 0.006 * dt;
  p.impacts = p.impacts.filter((q) => (q.a *= 1 - (0.0008 + 0.02 * eros) * dt) > 0.012);

  p.flux = sun.lum / (p.dist * p.dist);
  const wetWorld = p.water > 0.02 && p.T > 262 && p.T < 440 && p.magma < 0.3;
  p.wet = wetWorld ? clamp(p.water * 2.2) * smooth(258, 276, p.T) : 0;
  const landShare = 1 - p.oceanShare;
  const weather =
    0.0011 *
    (0.12 + landShare) *
    Math.pow(Math.max(p.co2, 1e-7) / 0.0004, 0.42) *
    Math.exp(clamp((p.T - 288) / 15, -5, 3)) *
    p.wet *
    (1 + 0.8 * p.green);
  p.co2 += (0.0016 * volc - Math.min(weather, p.co2 * 0.25)) * dt;
  const xuv = (0.08 + 4 * Math.exp(-age / 350)) * sun.xuv;
  const leak =
    (xuv * p.flux * (p.magnet && p.heat > 0.12 ? 0.35 : 1) * 0.00045) /
    Math.pow(Math.max(p.mass, 0.02), 1.25);
  p.n2 *= 1 - clamp(leak * 0.12);
  p.co2 *= 1 - clamp(leak * 0.12);
  if (p.T < 190) {
    p.co2 -= p.co2 * 0.03 * smooth(190, 150, p.T);
  }

  p.co2 = clamp(p.co2, 2e-6, 120);
  const wetSky = smooth(328, 385, p.T);
  p.water = Math.max(
    0,
    p.water - (leak * 0.004 * p.wet + wetSky * p.flux * 0.0035 * clamp(p.water + 0.05)) * dt,
  );
  if (age < 420) {
    p.water += ((p.delivery * dt) / 420) * 1.0;
  }

  const made = p.photo * 0.0011,
    rust = 0.00016 * volc + p.o2 * 0.0036 * (1 + 0.4 * volc);
  p.o2 = clamp(p.o2 + (made - rust) * dt, 0, 1.2);
  p.dust *= 0.62;
  if (p.dust < 0.004) {
    p.dust = 0;
  }

  p.vapor =
    p.water > 0.001
      ? Math.min(p.water * 60, 0.012 * Math.exp(clamp((p.T - 288) / 16.5, -8, 5.2)))
      : 0;
  p.press = pressureOf(p);
  const cloud = clamp(0.62 * p.wet + 0.25 * smooth(2, 30, p.press) + (p.vapor > 1 ? 0.35 : 0));
  p.cloudy = cloud;
  p.ice = p.water > 0.004 ? coldShare(p, 262) * clamp(p.water * 6) : 0;
  const ground = lerp(0.19, 0.08, p.oceanShare);
  const albedo = clamp(
    ground + cloud * 0.23 + p.ice * 0.34 * (1 - 0.4 * cloud) + p.dust * 0.4,
    0.05,
    0.8,
  );
  p.albedo = albedo;
  const teq = Math.pow((1361 * p.flux * (1 - albedo)) / (4 * 5.670374e-8), 0.25);
  const tau =
    0.4 * Math.pow(p.co2 / 0.0004, 0.19) * clamp(p.co2 / 0.0001) +
    1.0 * Math.pow(p.co2, 1.08) +
    0.36 * Math.pow(p.vapor / 0.012, 0.55) +
    0.1 * p.n2 * clamp(p.co2 * 2500);
  let goal = teq * Math.pow(1 + 0.75 * tau, 0.25) + rules.warm;
  goal = Math.max(goal, 1900 * p.magma);
  p.T += (goal - p.T) * (goal > p.T && p.T < 400 ? 0.12 : 0.2) * clamp(dt, 0, 3);
  const tilt = Math.sin((p.tilt * Math.PI) / 180);
  p.grad =
    clamp(
      52 *
        (1 - 1.55 * tilt * tilt) *
        Math.pow(Math.max(p.press, 0.02), -0.33) *
        Math.pow(1 / Math.max(p.day, 0.2), 0.12),
      -90,
      105,
    ) *
    (1 - 0.8 * p.magma);
  p.g = g;
  p.radius = radiusOf(p.mass);
  p.relief = p.radius * 0.105 * Math.pow(g, -0.35);
}

export function refreshLand(p) {
  const K = crustAt(p.crust, shapeOf(p));
  for (let i = 0; i < cells.n; i++) {
    const d = cells.dirs[i];
    p.elev[i] = heightAt(K, d[0], d[1], d[2]);
  }

  refreshSea(p);
  refreshRain(p);
}

export function refreshSea(p) {
  p.sea = seaLevelFor(p.elev, p.water * OCEAN);
  let under = 0;
  for (let i = 0; i < cells.n; i++) {
    if (p.elev[i] < p.sea) {
      under++;
    }
  }

  p.oceanShare = under / cells.n;
  p.lapse = LAPSE * clamp(0.25 + p.press * 0.75, 0.25, 1.4);
}

export function cellTemp(p, i) {
  return latTemp(p, cells.dirs[i][1]) - p.lapse * Math.max(0, p.elev[i] - Math.max(p.sea, -0.6));
}

const eastOf = (d) => {
  const l = Math.hypot(d[0], d[2]) || 1;

  return [d[2] / l, 0, -d[0] / l];
};
const frames = cells.dirs.map((d) => {
  const e = eastOf(d);

  return {
    e,
    n: [d[1] * e[2] - d[2] * e[1], d[2] * e[0] - d[0] * e[2], d[0] * e[1] - d[1] * e[0]].map(
      (v) => -v,
    ),
  };
});
export const links = cells.dirs.map((d, i) =>
  cells.near[i].map((j) => {
    const o = cells.dirs[j],
      v = [o[0] - d[0], o[1] - d[1], o[2] - d[2]],
      l = Math.hypot(...v),
      f = frames[i];

    return {
      j,
      e: (v[0] * f.e[0] + v[1] * f.e[1] + v[2] * f.e[2]) / l,
      n: (v[0] * f.n[0] + v[1] * f.n[1] + v[2] * f.n[2]) / l,
    };
  }),
);

export function bandWind(y, day) {
  const lat = Math.asin(clamp(y, -1, 1)) * 57.2958,
    a = Math.abs(lat),
    side = lat < 0 ? -1 : 1;
  const bands = day > 6 ? 1 : day > 2.2 ? 2 : day < 0.45 ? 5 : 3;
  const phase = (a / 90) * bands;
  const k = Math.floor(Math.min(phase, bands - 0.001)),
    f = Math.sin((phase - k) * Math.PI);
  const even = k % 2 === 0;

  return {
    e: (even ? -1 : 1) * f * (day > 6 ? 0.35 : 1),
    n: (even ? -1 : 1) * side * f * 0.45,
    rise: Math.cos(phase * Math.PI),
  };
}

export const satVapor = (T) => Math.exp(clamp((T - 288) / 16.5, -9, 3));

export function refreshRain(p) {
  const q = p.rainQ || (p.rainQ = new Float64Array(cells.n));
  const next = new Float64Array(cells.n);
  const wetness = clamp(p.water * 5) * smooth(0.004, 0.08, p.press) * (1 - p.magma);
  for (let i = 0; i < cells.n; i++) {
    q[i] = 0;
  }

  if (wetness < 0.01) {
    p.moist.fill(0);
    return;
  }

  const hold = new Float64Array(cells.n),
    rain = new Float64Array(cells.n),
    wind = [];
  for (let i = 0; i < cells.n; i++) {
    hold[i] = satVapor(cellTemp(p, i));
    wind.push(bandWind(cells.dirs[i][1], p.day));
  }

  for (let sweep = 0; sweep < 14; sweep++) {
    for (let i = 0; i < cells.n; i++) {
      const w = wind[i];
      let sum = 0.001,
        got = 0,
        climb = 0;
      for (const L of links[i]) {
        const blow = Math.max(0, -(L.e * w.e + L.n * w.n)) + 0.12;
        sum += blow;
        got += blow * q[L.j];
        climb += blow * (Math.max(p.elev[i], p.sea) - Math.max(p.elev[L.j], p.sea));
      }

      const wet = p.elev[i] < p.sea;
      const air = got / sum + (wet ? 0.42 : 0.42 * 0.35 * rain[i]) * hold[i];
      const lift = clamp(
        0.2 + 0.16 * w.rise + Math.max(0, climb / sum) * 2.6 - Math.max(0, -climb / sum) * 0.8,
        0.03,
        0.9,
      );
      const over = Math.max(0, air - hold[i]);
      const fall = Math.min(air, over + (air - over) * lift);
      rain[i] = fall / Math.max(0.25, Math.sqrt(hold[i]));
      next[i] = air - fall;
    }

    q.set(next);
  }

  for (let i = 0; i < cells.n; i++) {
    p.moist[i] = clamp(rain[i] * 2.1 * wetness);
  }
}

export function regionEnv(p) {
  const E = p.env;
  for (let r = 0; r < regions.n; r++) {
    const around = cells.near[r];
    let land = 0,
      wet = 0,
      alt = 0,
      top = -9,
      low = 9,
      w = 0;
    const add = (i, k) => {
      const above = p.elev[i] - p.sea;
      land += k * smooth(-0.05, 0.05, above);
      wet += k * p.moist[i];
      alt += k * Math.max(0, p.sea < -5 ? 0 : above);
      w += k;
      top = Math.max(top, p.elev[i]);
      low = Math.min(low, p.elev[i]);
    };
    add(r, 1.6);
    for (const i of around) {
      add(i, 1);
    }

    E.land[r] = p.sea < -5 ? 1 : land / w;
    E.moist[r] = wet / w;
    E.T[r] =
      latTemp(p, regions.dirs[r][1]) -
      ((p.lapse * alt) / w) * (E.land[r] > 0.05 ? 1 / Math.max(E.land[r], 0.4) : 0);
    E.rough[r] = clamp((top - low) * 0.9);
  }
}

const BIOMES = [
  'Molten rock',
  'Lava field',
  'Ocean',
  'Frozen sea',
  'Ice sheet',
  'Tundra',
  'Snow forest',
  'Cool forest',
  'Grassland',
  'Swamp',
  'Jungle',
  'Savanna',
  'Desert',
  'Bare rock',
  'Mountain',
  'Scorched plain',
];
export function biomeName(p, T, moist, above) {
  let k;
  if (p.magma > 0.35) {
    k = 0;
  } else if (p.sea > -5 && above < 0) {
    k = T < 266 ? 3 : 2;
  } else if (T > 420) {
    k = 15;
  } else if (p.water < 0.01 || p.press < 0.01) {
    k = 13;
  } else if (above > 0.62) {
    k = T < 266 ? 4 : 14;
  } else if (T < 258) {
    k = 4;
  } else if (T < 268) {
    k = 5;
  } else if (T < 277) {
    k = moist > 0.3 ? 6 : 5;
  } else if (moist < 0.16) {
    k = 12;
  } else if (T < 291) {
    k = moist > 0.4 ? 7 : 8;
  } else if (moist > 0.72 && above < 0.06) {
    k = 9;
  } else {
    k = moist > 0.55 ? 10 : moist > 0.3 ? 11 : 12;
  }

  return BIOMES[k];
}

export const groundHue = (T, moist, green) =>
  green > 0.25 ? 0.3 : T < 266 ? 0.58 : moist < 0.25 ? 0.09 : 0.16;
export { noise3 };
