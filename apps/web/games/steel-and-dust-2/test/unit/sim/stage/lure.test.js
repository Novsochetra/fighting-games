import { beforeEach, describe, expect, it } from 'vitest';
import { LURE, LURE_FRIGHT } from '../../../../src/data/lure.js';
import { createLures, luresAbroad, lureNear, updateLures } from '../../../../src/sim/stage/lure.js';
import { breathAt, paceAt } from '../../../../src/sim/stage/lure-path.js';
import { createLootGame, soundKeys } from '../../../support/loot-game.js';

const ROAD = {
  zone: 0,
  from: 400,
  stops: [
    { x: 600, y: 140, until: 'loot' },
    { x: 900, y: 120, until: 40 },
  ],
  out: 1300,
};

function hall(over = {}) {
  const { game, sounds } = createLootGame();
  Object.assign(game.stage, { zoneIndex: 0, waveIndex: -1 });
  game.breakables = [{ x: 600, y: 184, kind: 'jar', broken: false }];
  game.fallingBlocks = [];
  game.lures = createLures([{ ...ROAD, ...over }]);
  game.player.x = 300;

  return { game, sounds, lure: game.lures[0] };
}

function walkTo(game, x, { ticks, pace = 2 } = {}) {
  const lure = game.lures[0];
  const gaps = [];
  for (let i = 0; i < (ticks ?? 2000) && (ticks || game.player.x !== x); i++) {
    const left = x - game.player.x;
    game.player.x += Math.sign(left) * Math.min(pace, Math.abs(left));
    game.camera.x = game.player.x - 160;
    updateLures(game);
    gaps.push(lure.x - game.player.x);
  }

  return gaps;
}

describe('her light', () => {
  let scene;
  beforeEach(() => {
    scene = hall();
  });

  it('kindles once a hero comes near where she begins, slowly, with a breath', () => {
    const { game, lure, sounds } = scene;
    game.player.x = 100;
    updateLures(game);
    expect(lure.state).toBe('unlit');

    walkTo(game, 220);
    expect(lure.state).toBe('drifting');
    expect(lure.glow).toBeLessThan(0.2);
    expect(soundKeys(sounds)).toEqual(['lureBreath']);
  });

  it('goes before him, never out of sight and never within his reach', () => {
    const { game } = scene;
    walkTo(game, 300, { ticks: 200 });
    const gaps = walkTo(game, 420).concat(walkTo(game, 470, { pace: 5 }));

    expect(Math.min(...gaps)).toBeGreaterThanOrEqual(LURE.least);
    expect(Math.max(...gaps)).toBeLessThan(LURE.ahead + 30);
  });

  it('waits over the loot till it is taken, drawing back from him as he comes', () => {
    const { game, lure } = scene;
    walkTo(game, 460, { ticks: 600 });
    expect(lure).toMatchObject({ state: 'waiting', stop: 0 });
    expect(Math.abs(lure.x - 600)).toBeLessThan(45);

    walkTo(game, 590, { ticks: 300 });
    expect(lure).toMatchObject({ state: 'waiting', stop: 0 });
    expect(lure.x - game.player.x).toBeGreaterThan(LURE.near);

    game.breakables[0].broken = true;
    walkTo(game, 590, { ticks: 1 });
    expect(lure).toMatchObject({ state: 'drifting', stop: 1 });
  });

  it('comes back a little for one who turns away from her', () => {
    const { game, lure } = scene;
    game.breakables = [];
    walkTo(game, 620, { ticks: 400 });
    expect(lure.stop).toBe(1);
    const far = lure.x;

    walkTo(game, 420, { ticks: 500 });
    expect(lure.x).toBeLessThan(far - 60);
  });

  it('goes on past stops he has left behind him', () => {
    const { game, lure } = scene;
    walkTo(game, 700, { pace: 5 });

    expect(lure.stop).toBeGreaterThan(0);
  });

  it('waits for the stones to fall where they are what she shows', () => {
    const stones = [{ x: 600, state: 'hanging' }];
    const { game, lure } = hall({ stops: [{ x: 600, y: 140, until: 'stones' }] });
    game.fallingBlocks = stones;
    walkTo(game, 520, { ticks: 400 });
    expect(lure.state).toBe('waiting');

    stones[0].state = 'gone';
    walkTo(game, 520, { ticks: 1 });
    expect(lure.state).toBe('leaving');
  });

  it('goes through the wall at her way out and is gone', () => {
    const { game, lure } = scene;
    game.breakables = [];
    walkTo(game, 1280);
    walkTo(game, 1290, { ticks: 200 });

    expect(lure.state).toBe('gone');
    expect(luresAbroad(game)).toEqual([]);
    expect(lureNear(game, lure, 90)).toBe(0);
  });

  it('goes out with the zone she belongs to', () => {
    const { game, lure } = scene;
    walkTo(game, 400, { ticks: 100 });
    game.stage.zoneIndex = 1;
    walkTo(game, 400, { ticks: LURE.passing + 2 });

    expect(lure.state).toBe('gone');
  });

  it('is never still, never sinks into the ground and never jumps', () => {
    const { game, lure } = scene;
    walkTo(game, 460, { ticks: 400 });
    const spots = [];
    for (let i = 0; i < 400; i++) {
      walkTo(game, 460, { ticks: 1 });
      spots.push([lure.x, lure.y]);
    }

    const ys = spots.map(([, y]) => y);
    const steps = spots.slice(1).map(([x, y], i) => Math.hypot(x - spots[i][0], y - spots[i][1]));
    expect(Math.max(...ys) - Math.min(...ys)).toBeGreaterThan(6);
    expect(Math.max(...ys)).toBeLessThanOrEqual(184 - 8);
    expect(Math.max(...steps)).toBeLessThan(2.5);
  });
});

function chase(steps) {
  const { game, lure } = hall();
  game.breakables = [];
  const seen = [];
  for (const pace of steps) {
    const [x, y] = [lure.x, lure.y];
    game.player.x += pace;
    updateLures(game);
    if (seen.length || lure.state !== 'unlit') {
      const { heading, streams } = lure;
      seen.push({ x: lure.x - x, y: lure.y - y, gap: lure.x - game.player.x, heading, streams });
    }
  }

  // the tick she kindles on she is only put there
  return seen.slice(1);
}

const RUN = 2.5;
const RUNS = {
  'runs on': Array.from({ length: 330 }, () => RUN),
  'runs and stops': Array.from({ length: 560 }, (_, i) => (i % 70 < 40 ? RUN : 0)),
  'turns back and comes again': Array.from({ length: 700 }, (_, i) =>
    i % 160 < 90 ? RUN : -RUN * Number(i % 160 > 110),
  ),
  'dashes on and on': Array.from({ length: 260 }, (_, i) => (i % 40 < 12 ? 5 : RUN)),
};

describe('her way before a hero in a hurry', () => {
  it.each(Object.entries(RUNS))('is one eased motion as he %s', (_, steps) => {
    const seen = chase(steps);
    const jolts = seen.slice(1).map(({ x, y }, i) => Math.hypot(x - seen[i].x, y - seen[i].y));
    const pinned = seen.filter(({ gap }) => Math.abs(gap - LURE.near) < 0.01);

    expect(Math.max(...jolts)).toBeLessThan(0.4);
    expect(pinned.length).toBeLessThan(4);
    expect(Math.min(...seen.map(({ gap }) => gap))).toBeGreaterThan(LURE.least);
  });

  it.each(Object.entries(RUNS))('is the way she is drawn going as he %s', (_, steps) => {
    const streaming = chase(steps).filter(({ streams }) => streams);
    const backwards = streaming.filter(({ x, heading }) => x * heading < 0 && Math.abs(x) > 0.3);

    expect(streaming.length).toBeGreaterThan(50);
    expect(backwards).toEqual([]);
  });

  it('never flickers between streaming out and hanging', () => {
    const looks = chase(RUNS['runs and stops']).map(({ streams }) => streams);
    const turns = looks.flatMap((look, i) => (i && look !== looks[i - 1] ? [i] : []));

    expect(turns.slice(1).every((at, i) => at - turns[i] > 6)).toBe(true);
  });

  it('begins ahead of him wherever on it he comes in', () => {
    const { game, lure } = hall();
    game.player.x = 700;
    updateLures(game);
    walkTo(game, 700, { ticks: 60 });

    expect(lure.x - 700).toBeGreaterThan(LURE.near);
    expect(lure.x - 700).toBeLessThan(LURE.ahead + 14);
  });
});

describe('her light in a run for two', () => {
  it('goes before the one who can still follow, not one who fell further on', () => {
    const { game, lure } = hall({ stops: [{ x: 420, y: 140, until: 'loot' }], from: 300 });
    game.breakables = [{ x: 420, broken: false }];
    game.partner = { ...game.player, x: 330 };
    game.player.x = 150;
    walkTo(game, 150, { ticks: 300 });
    expect(lure.x).toBeGreaterThan(330 + LURE.near);

    Object.assign(game.partner, { state: 'ko', out: true });
    game.breakables = [{ x: 420, broken: true }];
    walkTo(game, 150, { ticks: 400 });
    expect(lure.x - 150).toBeGreaterThan(LURE.near);
    expect(lure.x - 150).toBeLessThanOrEqual(LURE.ahead + 14);
  });
});

describe('a stop where she is there to be seen', () => {
  const frightened = () => {
    const scene = hall({ stops: [{ x: 600, y: 140, until: 'fright', behind: true }] });
    walkTo(scene.game, 470, { ticks: 300 });

    return scene;
  };

  it('keeps her till two raiders have run from her, and a moment longer', () => {
    const { game, lure } = frightened();
    expect(lure.state).toBe('waiting');

    Object.assign(lure, { ran: LURE_FRIGHT.raiders, ranFor: 0 });
    walkTo(game, 470, { ticks: LURE_FRIGHT.lingers - 1 });
    expect(lure.state).toBe('waiting');
    walkTo(game, 470, { ticks: 1 });
    expect(lure.state).toBe('leaving');
  });

  it('lets her go where none ran, so long after the next wave has come', () => {
    const { game, lure } = frightened();
    walkTo(game, 470, { ticks: 600 });
    expect(lure.state).toBe('waiting');

    game.stage.waveIndex++;
    walkTo(game, 470, { ticks: LURE_FRIGHT.after - 1 });
    expect(lure.state).toBe('waiting');
    walkTo(game, 470, { ticks: 1 });
    expect(lure.state).toBe('leaving');
  });

  it('may keep her behind what stands there, and lets her out bit by bit once she is past it', () => {
    const { game, lure } = frightened();
    expect(lure.behind).toBe(1);

    lure.since = LURE_FRIGHT.after;
    const shares = [];
    for (let i = 0; i < 200; i++) {
      walkTo(game, 640, { ticks: 1 });
      shares.push(lure.behind);
    }

    const steps = shares.slice(1).map((share, i) => shares[i] - share);
    expect(shares.at(-1)).toBe(0);
    expect(Math.max(...steps)).toBeLessThan(0.05);
    expect(lure.x).toBeGreaterThan(600 + LURE.about);
  });
});

describe('how she goes', () => {
  it('hesitates: her pace comes and goes between slow and gliding', () => {
    const paces = Array.from({ length: 900 }, (_, time) => paceAt(time));

    expect(Math.min(...paces)).toBeCloseTo(LURE.slow, 1);
    expect(Math.max(...paces)).toBeCloseTo(LURE.glide, 1);
  });

  it('breathes about her place without ever wandering off from it', () => {
    for (let time = 0; time < 2000; time += 7) {
      const { x, y } = breathAt(time);
      expect(Math.hypot(x, y)).toBeLessThan(16);
    }
  });
});
