import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import * as THREE from '../../src/vendor/three/three.module.min.js';
import { buildCave, landOf } from '../../src/land/cave/build.js';
import { Caves } from '../../src/land/cave/caves.js';
import { holeUniforms } from '../../src/land/cave/holes.js';
import { scale } from '../../src/land/vectors.js';
import { ridgeWorld } from '../support/ridge-world.js';

const world = ridgeWorld();
const { land } = landOf(world);
const jobs = [];

class PaperWorker {
  postMessage(message) {
    jobs.push({ message, worker: this });
  }
}

const viewOf = (key) => ({
  p: world.planet,
  K: world.crust,
  crust: world.crust,
  ridge: { key, ridges: world.ridges },
  u: {
    ...holeUniforms(),
    uCam: { value: new THREE.Vector3() },
    uTime: { value: 0 },
    uSun: { value: new THREE.Vector3(0, 1, 0) },
    uSunCol: { value: new THREE.Vector3(1, 1, 1) },
    uGlowPulse: { value: new THREE.Vector3() },
  },
  group: new THREE.Group(),
  caves: null,
  height: (x, y, deep) => land([x, y, deep]),
});

function start() {
  const caves = new Caves();
  const view = viewOf('one');
  caves.update(view, [0, 0, 0], 0);
  const at = scale(caves.hubs[0].at, world.planet.radius);

  return { caves, view, at };
}

const answer = ({ message, worker }, cave) =>
  worker.onmessage({ data: { ticket: message.ticket, cave } });

describe('the caves round a player', () => {
  beforeEach(() => {
    jobs.length = 0;
    vi.stubGlobal('Worker', PaperWorker);
  });
  afterEach(() => vi.unstubAllGlobals());

  it('wait until the land stands still, then come one at a time', () => {
    const { caves, view, at } = start();
    caves.update(view, at, 0.1);
    expect(jobs).toHaveLength(0);
    caves.update(view, at, 1);
    caves.update(view, at, 1);
    expect(jobs).toHaveLength(1);
    expect(jobs[0].message.job.hub.id).toBe(caves.hubs[0].id);
  });

  it('cut the land when they are made, and heal it when the player is gone', () => {
    const { caves, view, at } = start();
    caves.update(view, at, 1);
    answer(jobs[0], buildCave(jobs[0].message.job));
    const { plan } = [...caves.views.values()][0];
    expect(caves.isInside(plan.rooms[0].at)).toBe(true);
    expect(view.group.children).toHaveLength(1);
    expect(Math.max(...view.u.uTubeEnds.value)).toBeGreaterThan(0);

    caves.update(view, scale(at, -1), 1);
    expect(caves.isInside(plan.rooms[0].at)).toBe(false);
    expect(view.group.children).toHaveLength(0);
    expect(Math.max(...view.u.uTubeEnds.value)).toBe(0);
  });

  it('are let go when the land moves, and a late answer is not used', () => {
    const { caves, view, at } = start();
    caves.update(view, at, 1);
    view.ridge.key = 'two';
    caves.update(view, at, 1);
    answer(jobs[0], buildCave(jobs[0].message.job));
    expect(caves.views.size).toBe(0);
    expect(caves.asked).toBeNull();
  });

  it('are not asked for twice where there is no room for one', () => {
    const { caves, view, at } = start();
    caves.update(view, at, 1);
    const [{ message }] = jobs;
    answer(jobs[0], null);
    caves.update(view, at, 1);
    const later = jobs.slice(1).map((job) => job.message.job.hub.id);
    expect(caves.empty.has(message.job.hub.id)).toBe(true);
    expect(later).not.toContain(message.job.hub.id);
  });

  it('let the sun in by day, and none at night', () => {
    const { caves, view, at } = start();
    caves.update(view, at, 1);
    answer(jobs[0], buildCave(jobs[0].message.job));
    const [cave] = caves.views.values();
    const { out } = cave.plan.openings[0];
    const powerWith = (sun) => {
      view.u.uSun.value.set(...sun);
      caves.shine({ time: 2, greenness: 0.7 });

      return cave.uniforms.uShaft.value[0].w;
    };
    expect(powerWith(out)).toBeGreaterThan(0.5);
    expect(powerWith(scale(out, -1))).toBe(0);
    expect(cave.uniforms.uKind.value.x).toBe(0.7);
    expect(view.u.uGlowPulse.value.x).toBeGreaterThan(0.8);
  });
});
