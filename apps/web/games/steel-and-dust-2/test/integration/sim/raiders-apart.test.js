import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { enemySpriteFrame } from '../../../src/sim/enemy-animation.js';
import { spawnEnemy, spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { openZone, zoneOf } from '../../support/preah-khan-route.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const APART = 40;

// a level stretch of the wall's tunnel
const TUNNEL = 4090;
// the breach's floor, and the course of stones they must hop up out of it
const BREACH = 4340;
const STONES = [4384, 4416];
const BARRICADE = 4610;

function fight(kinds, { hero, from, gap = 0 }) {
  const { game, zone } = openZone(zoneOf('wall'));
  stand(game, game.player, hero);
  Object.assign(game, { arena: { left: zone.left, right: zone.right }, covers: [] });
  game.fighters = [game.player];
  Object.assign(game.stage, { waveIndex: zone.waves.length - 1 });
  game.camera.x = hero - 160;
  const raiders = kinds.map((kind, i) => {
    const x = from + i * gap;

    return spawnRaiderAt(game, kind, { x, y: groundAt(game.terrain, x) });
  });

  return { game, raiders };
}

function gapsOf(raiders) {
  const places = raiders.map(({ x }) => x).sort((one, other) => one - other);

  return places.slice(1).map((x, i) => x - places[i]);
}

function play(game, ticks, each = () => {}) {
  for (let i = 0; i < ticks; i++) {
    game.player.hp = game.player.maxHp;
    runTicks(game, 1);
    each(i);
  }
}

describe('raiders on a road that keeps them apart', () => {
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('find places of their own, though all of them come on one spot', () => {
    const { game, raiders } = fight(['knife', 'runner', 'grunt'], {
      hero: TUNNEL - 90,
      from: TUNNEL,
    });
    // nobody has his turn, so all of them wait
    raiders.forEach((raider) => (raider.ai.cooldown = 9999));
    play(game, 240);

    expect(Math.min(...gapsOf(raiders))).toBeGreaterThan(APART - 3);
  });

  it('are let through by those who wait, one with his turn to the front', () => {
    const { game, raiders } = fight(['grunt', 'knife'], {
      hero: TUNNEL - 60,
      from: TUNNEL,
      gap: 30,
    });
    const [waiting, striker] = raiders;
    waiting.ai.cooldown = 9999;
    Object.assign(striker, { hasToken: true });
    striker.ai.cooldown = 60;
    play(game, 60);

    expect(striker.x).toBeLessThan(waiting.x);
  });

  it('do not tread on the spot inside a bowman who stands in their way', () => {
    const { game, raiders } = fight(['sentry', 'hauler'], {
      hero: TUNNEL - 110,
      from: TUNNEL,
      gap: 30,
    });
    const [bowman, striker] = raiders;
    Object.assign(striker, { hasToken: true });
    striker.ai.cooldown = 200;
    let inside = 0;
    play(game, 120, () => {
      inside += Math.abs(bowman.x - striker.x) < 14 ? 1 : 0;
    });

    expect(striker.x).toBeLessThan(bowman.x);
    expect(inside).toBeLessThan(40);
  });

  it('trade places, rather than walk through one another, when each waits where the other means to', () => {
    const { game, raiders } = fight(['grunt', 'knife'], {
      hero: TUNNEL - 60,
      from: TUNNEL - 10,
      gap: 42,
    });
    raiders.forEach((raider) => (raider.ai.cooldown = 9999));
    const [near, far] = raiders;
    near.ai.spacing = 80;
    far.ai.spacing = 48;
    let closest = Infinity;
    play(game, 160, () => {
      closest = Math.min(closest, far.x - near.x);
    });

    expect(closest).toBeGreaterThan(APART - 6);
  });

  it.each([
    ['all of them on the screen', BARRICADE - 110],
    ['the screen ending close behind the first', BARRICADE - 170],
  ])('stand one behind the other at stakes that hold them off, %s', (_where, hero) => {
    const { game, raiders } = fight(['hauler', 'runner', 'grunt'], {
      hero,
      from: BARRICADE + 60,
      gap: 6,
    });
    play(game, 240);

    expect(Math.min(...gapsOf(raiders))).toBeGreaterThan(APART - 4);
    expect(Math.min(...raiders.map(({ x }) => x))).toBeGreaterThan(BARRICADE + 46);
  });

  it.each([3, 5, 7])('go up a step one by one, all of them (seed %i)', (seed) => {
    Math.random = seededRandom(seed);
    const { game, raiders } = fight(['grunt', 'knife', 'runner'], {
      hero: 4470,
      from: BREACH,
      gap: 4,
    });
    raiders.forEach((raider) => (raider.ai.cooldown = 9999));
    const isUp = ({ x, airborne }) => !airborne && x > STONES[0] && x < STONES[1];
    const haveBeenUp = new Set();
    let shared = 0;
    play(game, 560, () => {
      raiders.filter(isUp).forEach((raider) => haveBeenUp.add(raider));
      shared += Math.min(...gapsOf(raiders.filter(isUp)), APART) < 8 ? 1 : 0;
    });

    expect(shared).toBeLessThan(20);
    expect(haveBeenUp.size).toBe(raiders.length);
  });

  it('stand and wait while another is in their way, rather than tread on the spot at his back', () => {
    Math.random = seededRandom(3);
    const { game, raiders } = fight(['grunt', 'hauler', 'runner', 'knife'], {
      hero: TUNNEL - 90,
      from: TUNNEL - 30,
      gap: 20,
    });
    raiders.forEach((raider) => (raider.ai.cooldown = 9999));
    const trod = raiders.map(() => []);
    let onTheSpot = 0;
    play(game, 400, () => {
      raiders.forEach(({ state, x }, i) => {
        trod[i] = state === 'walk' ? [...trod[i].slice(-23), x] : [];
        const isTreading = trod[i].length === 24 && Math.max(...trod[i]) - Math.min(...trod[i]) < 4;
        onTheSpot += isTreading ? 1 : 0;
      });
    });

    expect(onTheSpot).toBeLessThan(80);
  });

  // two raiders set down on one spot: for how many ticks both stand in one body
  function ticksInOne(kinds, { hero = TUNNEL - 90, set = () => {} } = {}) {
    const { game, raiders } = fight(kinds, { hero, from: TUNNEL, gap: 1 });
    raiders.forEach((raider) => (raider.ai.cooldown = 9999));
    set(raiders);
    let ticks = 0;
    play(game, 90, () => {
      ticks += Math.min(...gapsOf(raiders)) < 12 ? 1 : 0;
    });

    return ticks;
  }

  it('part at once when they have come to stand in one another', () => {
    expect(ticksInOne(['grunt', 'knife'])).toBeLessThan(16);
    expect(ticksInOne(['hauler', 'runner'])).toBeLessThan(16);
  });

  it('go round a man who may not leave his post, rather than stand in him', () => {
    const post = ([guard]) => Object.assign(guard, { posted: { zone: 9, wave: 9 } });

    expect(ticksInOne(['hauler', 'roller'], { set: post })).toBeLessThan(24);
  });

  it('come in one behind the other when two are let in at once', () => {
    const { game } = fight([], { hero: TUNNEL - 90, from: TUNNEL });
    ['grunt', 'knife', 'runner'].forEach((kind) => spawnEnemy(game, kind, -1));

    expect(Math.min(...gapsOf(game.fighters.filter(({ side }) => side === 'enemy')))).toBe(APART);
  });

  it('wait at the top of a step while one stands close under it, but for one whose turn it is', () => {
    const comesDown = (hasToken) => {
      const { game, raiders } = fight(['grunt', 'knife'], { hero: 4310, from: 4362, gap: 40 });
      const [below, above] = raiders;
      let lowest = above.y;
      play(game, 150, () => {
        Object.assign(below, { x: 4362, state: 'idle', vx: 0, hasToken: false });
        below.ai.cooldown = 9999;
        Object.assign(above.ai, { cooldown: 9999, spacing: 42 });
        above.hasToken = hasToken;
        lowest = Math.max(lowest, above.y);
      });

      return lowest > groundAt(game.terrain, STONES[0] + 4) + 8;
    };

    expect(comesDown(false)).toBe(false);
    expect(comesDown(true)).toBe(true);
  });

  it.each([4, -4])('step aside before one who drops from a roof comes down on them (%i)', (off) => {
    const { game, raiders } = fight(['grunt', 'knife'], { hero: TUNNEL - 90, from: TUNNEL });
    const [standing, dropping] = raiders;
    raiders.forEach((raider) => (raider.ai.cooldown = 9999));
    standing.ai.spacing = 90;
    dropping.ai.spacing = 130;
    const floor = standing.y;
    Object.assign(dropping, { x: TUNNEL + off, y: floor - 44, airborne: true, state: 'air' });
    let landed = null;
    play(game, 40, () => {
      landed ??= dropping.airborne ? null : Math.abs(dropping.x - standing.x);
    });

    expect(landed).toBeGreaterThan(18);
  });

  it('stay out of sight while one stands just inside the edge of the screen', () => {
    const { game, raiders } = fight(['grunt', 'knife'], { hero: 4000, from: 3850, gap: -60 });
    const [inside, comingIn] = raiders;
    comingIn.entering = true;
    const hold = () => Object.assign(inside, { x: 3850, state: 'idle', vx: 0 });
    play(game, 90, hold);
    expect(comingIn.entering).toBe(true);
    expect(comingIn.x).toBeLessThan(game.camera.x);

    game.fighters = game.fighters.filter((one) => one !== inside);
    play(game, 90);
    expect(comingIn.entering).toBe(false);
  });

  it('are taken along by the edge of the screen in a line', () => {
    const { game, raiders } = fight(['knife', 'grunt'], { hero: 3850, from: 3700, gap: 3 });
    raiders.forEach((raider) => (raider.ai.cooldown = 9999));
    game.player.x = 3950;
    game.camera.x = 3790;
    play(game, 30, () => (game.camera.x = 3790));

    expect(Math.min(...gapsOf(raiders))).toBeGreaterThan(APART - 4);
  });

  it('do not breathe as one', () => {
    const { raiders } = fight(['grunt', 'grunt', 'grunt', 'grunt'], {
      hero: 4000,
      from: 4100,
      gap: 24,
    });
    const seen = new Set();
    for (let i = 0; i < 40; i++) {
      raiders.forEach((raider) =>
        Object.assign(raider, { animTime: raider.animTime + 1, state: 'idle' }),
      );
      seen.add(raiders.map((raider) => enemySpriteFrame(raider)[1]).join());
    }

    expect([...seen].every((frames) => new Set(frames.split(',')).size > 1)).toBe(true);
  });
});
