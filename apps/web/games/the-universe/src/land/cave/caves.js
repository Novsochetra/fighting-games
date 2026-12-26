import { PLAIN_LEAF } from '../../art/cave-colors.js';
import * as THREE from '../../vendor/three/three.module.min.js';
import { caveHubs } from '../ridge/roads.js';
import { apart, unit } from '../vectors.js';
import { CaveView } from './cave-view.js';
import { cavesWanted, spreadOut } from './caves-wanted.js';
import { cutHoles } from './holes.js';
import { CaveSpace } from './space.js';

const SETTLE_TIME = 0.5;

const openWorker = () => new Worker(new URL('./worker.js', import.meta.url), { type: 'module' });

const jobOf = (view, hub) => {
  const { crust, p: planet } = view;
  const { T, grad, lapse, volc, stage, water, sea, relief, radius } = planet;

  return {
    crust: { ...view.K, seed: crust.seed },
    ridges: view.ridge.ridges,
    planet: { T, grad, lapse, volc, stage, water, sea, relief, radius },
    hub,
  };
};

export class Caves {
  constructor() {
    this.views = new Map();
    this.empty = new Set();
    this.hubs = [];
    this.view = null;
    this.key = '';
    this.asked = null;
    this.ticket = 0;
    this.space = null;
    this.calm = 0;
  }

  get worker() {
    if (!this.runner) {
      this.runner = openWorker();
      this.runner.onmessage = ({ data }) => this.receive(data);
    }

    return this.runner;
  }

  clear() {
    this.views.forEach((cave) => cave.dispose());
    this.views.clear();
    this.empty.clear();
    this.asked = null;
    this.ticket++;
    this.space = null;
    if (this.view) {
      this.view.caves = null;
      cutHoles(this.view.u, []);
    }
  }

  follow(view, dt) {
    if (view === this.view && view.ridge.key === this.key) {
      this.calm += dt;
      return;
    }

    this.clear();
    this.view = view;
    this.key = view.ridge.key;
    this.calm = 0;
    const { ridges } = view.ridge;
    this.hubs = ridges ? spreadOut(caveHubs(ridges), view.p.radius) : [];
  }

  update(view, at, dt) {
    this.follow(view, dt);

    const { views: made, empty } = this;
    const { kept, next } = cavesWanted(this.hubs, at, { radius: view.p.radius, made, empty });
    [...made.keys()].filter((id) => !kept.has(id)).forEach((id) => this.drop(id));

    if (next && this.asked === null && this.calm > SETTLE_TIME) {
      this.ask(next);
    }
  }

  ask(hub) {
    this.asked = hub.id;
    this.worker.postMessage({ ticket: this.ticket, job: jobOf(this.view, hub) });
  }

  receive({ ticket, cave }) {
    if (ticket !== this.ticket) {
      return;
    }

    const id = this.asked;
    this.asked = null;
    if (!cave) {
      this.empty.add(id);
      return;
    }

    const made = new CaveView(cave, this.view.u);
    this.view.group.add(made.group);
    this.views.set(id, made);
    this.settle();
  }

  drop(id) {
    this.views.get(id).dispose();
    this.views.delete(id);
    this.settle();
  }

  settle() {
    const { view } = this;
    const plans = [...this.views.values()].map(({ plan }) => plan);
    view.caves = this;
    cutHoles(view.u, plans);
    this.space = new CaveSpace(plans, (up) => view.height(up[0], up[1], up[2]));
  }

  shine({ time, greenness }) {
    if (!this.view) {
      return;
    }

    const { uSun, uSunCol, uGlowPulse } = this.view.u;
    uGlowPulse.value.set(0.94 + 0.06 * Math.sin(time * 0.9), 0, 0);
    this.views.forEach((cave) => {
      cave.update({ sun: uSun.value.toArray(), color: uSunCol.value, greenness });
    });
  }

  caveAt(at) {
    return [...this.views.values()].find(({ plan }) => apart(at, plan.middle) < plan.reach) ?? null;
  }

  isInside(at) {
    return !!this.space?.isInside(at);
  }

  isInFront(up) {
    return !!this.space?.isInFront(unit(up));
  }

  isHole(up, high) {
    return !!this.space?.isHole(unit(up), high);
  }
}

export const caveUniforms = () => ({
  uGlowPulse: { value: new THREE.Vector3(1, 0, 0) },
  uPixels: { value: 800 },
  uLeaf: { value: new THREE.Vector3(...PLAIN_LEAF) },
});
