import { Universe, BIRTH } from './universe.js';
import { starAt, shapeOf } from './climate.js';
import { regions } from './grid.js';
import { PG, AG } from './life.js';
import { planOf } from './plan.js';

export const PACK = 20;
const FIELDS = [
  'i',
  'name',
  'mass',
  'dist',
  'tilt',
  'day',
  'volcanism',
  'tectonics',
  'magnet',
  'phase',
  'spin',
  'incl',
  'ring',
  'tint',
  'age',
  'T',
  'grad',
  'heat',
  'magma',
  'volc',
  'co2',
  'o2',
  'n2',
  'water',
  'vapor',
  'press',
  'dust',
  'wet',
  'ice',
  'cloudy',
  'albedo',
  'flux',
  'sea',
  'oceanShare',
  'lapse',
  'g',
  'radius',
  'relief',
  'stage',
  'microbes',
  'plants',
  'animals',
  'green',
  'plantKinds',
  'animalKinds',
  'foliage',
  'light',
  'kind',
  'host',
  'orbit',
  'look',
  'lost',
];

export class Engine {
  constructor(post, later) {
    this.post = post;
    this.later = later;
    this.focus = 0;
    this.running = false;
    this.sent = 0;
    this.version = 0;
  }

  handle(m) {
    if (m.type === 'new') {
      this.u = new Universe(m.cfg, m.changes);
      this.target = BIRTH;
      this.version++;
      this.post({
        type: 'born',
        star: this.u.star,
        end: this.u.end,
        seed: this.u.seed,
        crusts: this.u.planets.map((p) => p.crust),
        cfg: this.u.cfg,
        belts: planOf(this.u.cfg).belts,
      });
      this.send(true);
    } else if (m.type === 'goto') {
      this.target = m.t;
      this.focus = m.focus ?? this.focus;
      if (m.focus !== undefined && m.focus !== this.sentFocus) {
        this.send(true);
      }

      this.run();
    } else if (m.type === 'changes') {
      this.u.setChanges(m.list, m.from);
      this.version++;
      this.target = m.t;
      this.run(true);
    } else if (m.type === 'lineage') {
      const L = this.u.planets[m.planet].life,
        chain = [];
      for (let s = L.species.get(m.id); s; s = L.species.get(s.parent)) {
        chain.push({
          id: s.id,
          name: s.name,
          kind: s.kind,
          born: s.born,
          died: s.died,
          genes: s.last,
          first: s.first,
        });
      }

      this.post({ type: 'lineage', id: m.id, planet: m.planet, chain });
    }
  }

  run(force) {
    if (force) {
      this.must = true;
    }

    if (this.running) {
      return;
    }

    this.running = true;
    const tick = () => {
      const done = this.u.goto(this.target, 22);
      const now = performance.now();
      if (done || this.must || now - this.sent > 90) {
        this.must = false;
        this.send(done);
      }

      if (done && Math.floor(this.target) <= this.u.t) {
        this.running = false;
        return;
      }

      this.later(tick);
    };
    tick();
  }

  send(done) {
    const u = this.u,
      t = u.t,
      move = [];
    this.sent = performance.now();
    this.sentFocus = this.focus;
    const planets = u.planets.map((p) => {
      const o = {};
      for (const k of FIELDS) {
        o[k] = p[k];
      }

      o.shape = shapeOf(p);
      o.moist = p.moist.slice();
      o.veg = this.cover(p);

      return o;
    });
    const f = u.planets[this.focus];
    let life = null;
    if (f) {
      let n = 0;
      for (const c of f.life.cells) {
        n += c.plant.length + c.animal.length;
      }

      const pack = new Float32Array(n * PACK);
      let k = 0;
      f.life.cells.forEach((c, r) => {
        for (const kind of ['plant', 'animal']) {
          for (const d of c[kind]) {
            pack[k] = d.sp;
            pack[k + 1] = r;
            pack[k + 2] = kind === 'plant' ? 0 : 1;
            pack[k + 3] = d.n;
            pack.set(d.g, k + 4);
            k += PACK;
          }
        }
      });
      life = {
        planet: this.focus,
        pack,
        elev: f.elev.slice(),
        env: { T: f.env.T.slice(), land: f.env.land.slice(), moist: f.env.moist.slice() },
        species: [...f.life.species.values()].map((s) => ({
          id: s.id,
          kind: s.kind,
          parent: s.parent,
          born: s.born,
          died: s.died,
          name: s.name,
          n: s.n,
          spread: s.spread,
          became: s.became,
          last: s.last,
        })),
      };
      move.push(pack.buffer);
    }

    this.post(
      {
        type: 'view',
        t,
        done,
        target: this.target,
        version: this.version,
        star: starAt(u.star, t - BIRTH),
        planets,
        life,
        events: u.events,
        rules: u.rules,
        changes: u.changes,
      },
      move,
    );
  }

  cover(p) {
    const out = new Float32Array(regions.n * 3);
    p.life.cells.forEach((c, r) => {
      let n = 0,
        x = 0,
        y = 0,
        land = 0;
      for (const d of c.plant) {
        const w = d.n * d.g[PG.habitat];
        land += w;
        n += d.n;
        x += Math.cos(d.g[PG.hue] * 6.2832) * w;
        y += Math.sin(d.g[PG.hue] * 6.2832) * w;
      }

      out[r * 3] = Math.min(1, land * 1.7);
      out[r * 3 + 1] = land > 0.001 ? (Math.atan2(y, x) / 6.2832 + 1) % 1 : p.foliage;
      out[r * 3 + 2] = n - land;
    });

    return out;
  }
}
export { AG };
