import { Rng, clamp, lerp, smooth } from './core.js';
import { cells, sampler, mix } from './grid.js';
import { links, bandWind, satVapor, cellTemp, latTemp } from './climate.js';

export const SKIES = ['auto', 'clear', 'cloudy', 'rain', 'storm', 'snow', 'fog', 'dust'];

export class LiveWeather {
  constructor(seed) {
    this.rng = new Rng(seed, 404);
    const f = () => new Float32Array(cells.n);
    this.q = f();
    this.cloud = f();
    this.rain = f();
    this.e = f();
    this.n = f();
    this.next = f();
    this.base = f();
    this.heat = f();
    this.whirls = [];
    this.opt = { clouds: 1, wind: 1, sky: 'auto' };
    this.hours = 0;
  }

  follow(p, fresh) {
    this.p = p;
    for (let i = 0; i < cells.n; i++) {
      const w = bandWind(cells.dirs[i][1], p.day);
      this.base[i] = w.rise;
      this.heat[i] = cellTemp(p, i);
      this.e[i] = w.e;
      this.n[i] = w.n;
    }

    if (fresh) {
      for (let i = 0; i < cells.n; i++) {
        this.q[i] = satVapor(this.heat[i]) * (0.45 + 0.6 * p.moist[i]);
        this.cloud[i] = p.moist[i] * 0.7;
        this.rain[i] = 0;
      }

      this.whirls.length = 0;
      for (let k = 0; k < 70; k++) {
        this.step(1);
      }
    }
  }

  step(h) {
    const p = this.p,
      rng = this.rng;
    if (!p) {
      return;
    }

    this.hours += h;
    const wetAir = clamp(p.water * 5) * smooth(0.004, 0.08, p.press) * (1 - clamp(p.magma));
    if (this.whirls.length < 7 && rng.next() < 0.16 * h * clamp(p.press * 1.2)) {
      const d = rng.dir(),
        a = Math.abs(d[1]);
      if (a > 0.12 && a < 0.92) {
        this.whirls.push({
          d,
          size: rng.range(0.16, 0.34),
          life: 0,
          span: rng.range(50, 150),
          power: rng.range(0.5, 1),
        });
      }
    }

    for (const w of this.whirls) {
      const b = bandWind(w.d[1], p.day),
        l = Math.hypot(w.d[0], w.d[2]) || 1;
      const pole = Math.sign(w.d[1]) * 0.25;
      const k = 0.0085 * h;
      const e = b.e,
        n = b.n + pole;
      w.d = [
        w.d[0] + k * ((e * w.d[2]) / l - (n * w.d[0] * w.d[1]) / l),
        w.d[1] + k * n * l,
        w.d[2] + k * ((-e * w.d[0]) / l - (n * w.d[2] * w.d[1]) / l),
      ];
      const m = Math.hypot(...w.d);
      w.d = w.d.map((v) => v / m);
      w.life += h;
    }

    this.whirls = this.whirls.filter((w) => w.life < w.span);
    for (let i = 0; i < cells.n; i++) {
      const d = cells.dirs[i],
        b = bandWind(d[1], p.day);
      let e = b.e * 0.8,
        n = b.n,
        lift = 0;
      for (const w of this.whirls) {
        const c = d[0] * w.d[0] + d[1] * w.d[1] + d[2] * w.d[2],
          r = Math.acos(clamp(c, -1, 1)) / w.size;
        if (r > 2.6) {
          continue;
        }

        const env = Math.sin((Math.PI * w.life) / w.span) * w.power,
          turn = r * Math.exp(1 - r) * env * 1.5 * (d[1] < 0 ? -1 : 1);
        const l = Math.hypot(d[0], d[2]) || 1,
          vx = w.d[0] - d[0] * c,
          vy = w.d[1] - d[1] * c,
          vz = w.d[2] - d[2] * c,
          vl = Math.hypot(vx, vy, vz) || 1;
        const te = (vx * d[2] - vz * d[0]) / l / vl,
          tn = vy / l / vl;
        e += -tn * -turn + te * env * 0.3;
        n += te * -turn + tn * env * 0.3;
        lift += env * Math.exp(-r * r * 0.9);
      }

      this.e[i] = e;
      this.n[i] = n;
      this.next[i] = lift;
    }

    const q2 = this.tmp || (this.tmp = new Float32Array(cells.n));
    for (let i = 0; i < cells.n; i++) {
      const T = this.heat[i],
        cap = satVapor(T),
        wet = p.elev[i] < p.sea;
      let blowIn = 0,
        sum = 0,
        climb = 0;
      for (const L of links[i]) {
        const blow = Math.max(0, -(L.e * this.e[i] + L.n * this.n[i])) + 0.05;
        blowIn += blow * this.q[L.j];
        sum += blow;
        climb += blow * (Math.max(p.elev[i], p.sea) - Math.max(p.elev[L.j], p.sea));
      }

      const speed = Math.hypot(this.e[i], this.n[i]);
      const k = clamp(0.16 * h * (0.4 + speed) * this.opt.wind, 0, 0.6);
      let q = lerp(this.q[i], blowIn / sum, k);
      q +=
        (wet ? 0.062 : 0.024 * p.moist[i]) *
        h *
        wetAir *
        Math.max(0, cap * 1.05 - q) *
        (0.7 + 0.5 * speed);
      const rise =
        this.next[i] * 0.42 + this.base[i] * 0.09 + clamp((climb / sum) * 1.6, -0.25, 0.4);
      const rel = (q / cap) * (1 + rise);
      const raining = this.rain[i] > 0.04;
      const goal = smooth(raining ? 0.88 : 1.02, 1.42, rel);
      this.rain[i] += (goal - this.rain[i]) * clamp(0.35 * h);
      q -= this.rain[i] * 0.11 * h * q;
      this.cloud[i] +=
        (clamp(smooth(0.78, 1.3, rel) * 0.9 + this.rain[i] * 0.4) * clamp(wetAir * 2 + 0.0) -
          this.cloud[i]) *
        clamp(0.4 * h);
      q2[i] = Math.max(0, q);
    }

    this.q.set(q2);
  }

  at(d, sunUp, above) {
    const p = this.p,
      s = sampler(cells, d);
    const T0 = latTemp(p, d[1]) - p.lapse * Math.max(0, above);
    const swing = clamp(
      (9 / (0.35 + p.press)) * clamp(p.day, 0.3, 4) * (1.2 - 0.7 * mix(s, p.moist)),
      1,
      90,
    );
    const T = T0 + swing * clamp(sunUp, -0.6, 1);
    let cloud = mix(s, this.cloud),
      rain = mix(s, this.rain);
    const e = mix(s, this.e),
      n = mix(s, this.n),
      moist = mix(s, p.moist);
    let wind = Math.hypot(e, n) * this.opt.wind * clamp(p.press * 1.5, 0, 1.6);
    const dry =
      p.press > 0.004
        ? smooth(0.3, 0.05, moist) *
          (1 - clamp(p.oceanShare * 1.2)) *
          (1 - clamp(p.magma * 3)) *
          (1 - 0.5 * smooth(3, 12, p.press))
        : 0;
    let dust = dry * smooth(0.75, 1.5, wind + 0.25 * Math.sin(this.hours * 0.09)) + p.dust * 0.9;
    let fog = smooth(0.55, 0.9, moist) * clamp(0.5 - sunUp) * (1 - clamp(wind)) * 0.8;
    let storm = smooth(0.45, 0.85, rain) * clamp(wind * 1.1);
    const sky = this.opt.sky;
    if (sky !== 'auto') {
      const F = {
        clear: [0.03, 0, 0.3, 0, 0, 0],
        cloudy: [0.85, 0, 0.5, 0, 0, 0],
        rain: [0.95, 0.6, 0.6, 0, 0.1, 0],
        storm: [1, 1, 1.6, 0, 0.15, 1],
        snow: [0.95, 0.7, 0.5, 0, 0.2, 0],
        fog: [0.6, 0, 0.1, 0, 1, 0],
        dust: [0.2, 0, 1.6, 1, 0, 0],
      }[sky];
      [cloud, rain, wind, dust, fog, storm] = F;
    }

    const snow =
      sky === 'snow' ? 1 : sky === 'rain' || sky === 'storm' ? 0 : smooth(275.5, 271.5, T);

    return {
      T,
      cloud: clamp(cloud * this.opt.clouds),
      rain,
      snow,
      wind,
      dir: Math.atan2(n, e),
      dust: clamp(dust),
      fog: clamp(fog),
      storm,
      moist,
      e,
      n,
    };
  }
}

export function skyName(w) {
  if (w.dust > 0.55) {
    return 'Dust storm';
  }

  if (w.storm > 0.5) {
    return w.snow > 0.5 ? 'Blizzard' : 'Thunderstorm';
  }

  if (w.rain > 0.12) {
    return w.snow > 0.5 ? 'Snow' : w.rain > 0.5 ? 'Heavy rain' : 'Rain';
  }

  if (w.fog > 0.4) {
    return 'Fog';
  }

  return w.cloud > 0.7
    ? 'Overcast'
    : w.cloud > 0.35
      ? 'Cloudy'
      : w.cloud > 0.12
        ? 'Some clouds'
        : 'Clear';
}
