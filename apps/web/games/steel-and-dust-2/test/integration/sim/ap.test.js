import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { AP_THORNS } from '../../../src/data/ap.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { COURT, SANCTUARY, THICKETS, apCourt } from '../../support/ap-court.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks, tap } from '../../support/test-game.js';

const COMES = 360;
const OPEN = { ...COURT, fences: [] };
const FLYING = 80;

const originalRandom = Math.random;
let leave = () => {};
beforeEach(() => {
  Math.random = seededRandom(7);
});
afterEach(() => {
  Math.random = originalRandom;
  leave();
});

// she has come down; the hero stands at `at` and she hangs `from`, both off the court's left wall
function facing({ at = 192, from = 320, court = OPEN, ...options } = {}) {
  const setting = apCourt({ at, court, ...options });
  ({ leave } = setting);
  const { game, left } = setting;
  runTicks(game, COMES);

  const { boss } = game;
  Object.assign(boss, { x: left + from, y: groundAt(game.terrain, left + from) - FLYING });
  boss.ai.turn = null;

  return { ...setting, boss, hero: game.player };
}

// plays a move out; `doing(time)` is what the hero does before each of its ticks
function play({ game, boss, hero }, id, { doing = () => {}, ticks = 200 } = {}) {
  startMove(game, boss, id);
  const seen = [];
  for (let time = 0; time < ticks && boss.state === 'attack'; time++) {
    doing(boss.moveTime);
    runTicks(game, 1);
    seen.push(boss.move?.id);
  }

  return { hurt: hero.maxHp - hero.hp, moves: [...new Set(seen)].filter(Boolean) };
}

const jumpAt = (game, at) => (time) => {
  if (time === at) {
    tap(game, 'jump');
  }
};

const walk = (game, direction) => () => {
  Object.assign(game.input.held, { left: direction < 0, right: direction > 0 });
};

describe("the Ap's swoop", () => {
  it('strikes a hero who stands in its way, and passes under one who jumps', () => {
    expect(play(facing(), 'apSwoop').hurt).toBeGreaterThan(0);
    leave();

    const setting = facing();
    expect(play(setting, 'apSwoop', { doing: jumpAt(setting.game, 42) }).hurt).toBe(0);
  });

  it('leaves whoever is under a lintel alone, and one who drops off it', () => {
    expect(play(facing({ at: 320, from: 150 }), 'apSwoop').hurt).toBe(0);
    leave();

    const up = facing({ at: 320, from: 150 });
    up.hero.y -= 48;
    expect(play(up, 'apSwoop').hurt).toBeGreaterThan(0);
    leave();

    const drops = facing({ at: 320, from: 150 });
    drops.hero.y -= 48;
    const doing = (time) => {
      if (time === 34) {
        drops.game.input.held.down = true;
        tap(drops.game, 'jump');
      }
    };
    expect(play(drops, 'apSwoop', { doing }).hurt).toBe(0);
  });

  // the heart of the fight: wherever he stands and wherever she starts, thorns between them hold her
  it.each([
    ['the court of these tests', COURT],
    ['her own', SANCTUARY],
  ])('is caught on %s by any thicket between them, and never reaches the hero', (_name, court) => {
    const { game, left, boss, hero } = facing({ court });
    let tried = 0;
    for (let at = 20; at <= 364; at += 16) {
      for (let from = 26; from <= 358; from += 24) {
        const between = court.fences.some((x) => (x - at) * (x - from) < 0);
        const isOnThorns = court.fences.some((x) => Math.abs(x - at) < 10);
        if (!between || isOnThorns || Math.abs(at - from) < 50) {
          continue;
        }

        game.fences.forEach((fence) => Object.assign(fence, { hits: 0, sides: new Map() }));
        const y = groundAt(game.terrain, left + at);
        Object.assign(hero, { x: left + at, y, vx: 0, state: 'idle', hp: 100 });
        Object.assign(boss, { x: left + from, y: groundAt(game.terrain, left + from) - FLYING });
        startMove(game, boss, 'apSwoop');
        while (boss.move?.id === 'apSwoop') {
          runTicks(game, 1);
        }

        tried++;
        expect(boss.move?.id, `hero at ${at}, she from ${from}`).toBe('apCaught');
        expect(hero.hp, `hero at ${at}, she from ${from}`).toBe(100);
        expect(game.fences.map(({ hits }) => hits).sort()).toEqual([0, 1]);
      }
    }

    expect(tried).toBeGreaterThan(150);
  });
});

describe('the Ap caught on thorns', () => {
  function caught() {
    const setting = facing({ at: 200, from: 340, court: COURT });
    startMove(setting.game, setting.boss, 'apSwoop');
    while (setting.boss.move.id !== 'apCaught') {
      runTicks(setting.game, 1);
    }

    return setting;
  }

  it('hangs there for three seconds, in reach of a hero on his feet, then goes free', () => {
    const { game, left, boss } = caught();
    const fence = game.fences.find(({ x }) => x === left + THICKETS[1]);
    expect(fence.hits).toBe(1);

    for (let i = 0; i < 178; i++) {
      runTicks(game, 1);
      expect(boss.move.id).toBe('apCaught');
      expect(Math.abs(boss.x - fence.x)).toBeLessThan(12);
      expect(hurtBox(boss).y + hurtBox(boss).height).toBeGreaterThan(fence.y - 20);
    }

    runTicks(game, 30);
    expect(boss.move).toBeNull();
  });

  it('feels every blow double, spares the thorns and tears loose once she has borne enough', () => {
    const { game, left, boss, hero } = caught();
    Object.assign(hero, { x: left + THICKETS[1] - 26, facing: 1 });
    Object.assign(boss, { hp: 594, maxHp: 594 });
    tap(game, 'light');
    runTicks(game, 12);
    expect(boss.hp).toBe(594 - 14);

    let ticks = 0;
    while (boss.move?.id === 'apCaught' && ticks++ < 400) {
      game.input.pressed.light = ticks % 9 === 0;
      runTicks(game, 1);
    }

    const share = (594 - boss.hp) / 594;
    expect(share).toBeGreaterThanOrEqual(AP_THORNS.bears);
    expect(share).toBeLessThan(AP_THORNS.bears + 0.08);
    expect(game.fences.map(({ hits }) => hits)).toEqual([0, 1]);
  });
});

describe("the Ap's hair lash", () => {
  it('strikes one who stands before her; a jump, a pillar or a ledge saves them', () => {
    expect(play(facing({ at: 192, from: 260 }), 'hairLash').hurt).toBeGreaterThan(0);
    leave();

    const jumps = facing({ at: 230, from: 290 });
    expect(play(jumps, 'hairLash', { doing: jumpAt(jumps.game, 22) }).hurt).toBe(0);
    leave();

    // the pillar stands at 192
    expect(play(facing({ at: 176, from: 232 }), 'hairLash').hurt).toBe(0);
    leave();

    const up = facing({ at: 320, from: 260 });
    up.hero.y -= 48;
    expect(play(up, 'hairLash').hurt).toBe(0);
  });

  it('reaches the court from over its shoulder, where she hangs above the step', () => {
    const { ground } = COURT;
    const steep = { ...OPEN, ground: [...ground.slice(0, 3), [270, 0], [270, 32], [384, 32]] };
    expect(play(facing({ at: 232, from: 288, court: steep }), 'hairLash').hurt).toBeGreaterThan(0);
  });

  it('comes twice below half health, far enough apart to jump both', () => {
    expect(play(facing({ at: 230, from: 290 }), 'hairLashTwice').hurt).toBeGreaterThan(0);
    leave();

    const { game, ...rest } = facing({ at: 230, from: 290 });
    const doing = (time) => [22, 68].includes(time) && tap(game, 'jump');
    expect(play({ game, ...rest }, 'hairLashTwice', { doing }).hurt).toBe(0);
  });
});

describe("the Ap's lights and stones", () => {
  it('spit three wisps: one bursts on a hero who stays, none on one between two of them', () => {
    expect(play(facing(), 'apWisps').hurt).toBeGreaterThan(0);
    leave();

    const steps = facing();
    const doing = (time) => {
      walk(steps.game, time > 32 && steps.hero.x < steps.left + 192 + 26 ? 1 : 0)();
    };
    expect(play(steps, 'apWisps', { doing }).hurt).toBe(0);
  });

  it('go out: nothing can touch her, then she kindles where the ring has closed', () => {
    const { game, boss, hero, ...rest } = facing();
    startMove(game, boss, 'lightsOut');
    runTicks(game, 40);
    expect(hurtBox(boss)).toBeNull();
    const ring = game.projectiles.find(({ kind }) => kind === 'apRing');
    expect(Math.abs(ring.x - hero.x)).toBeLessThan(28);

    runTicks(game, 40);
    expect(boss.x).toBeCloseTo(ring.x, 0);
    expect(hero.hp).toBeLessThan(100);
    expect(hurtBox(boss)).not.toBeNull();
    leave();

    const leaves = facing(rest);
    const away = -Math.sign(-leaves.hero.facing);
    expect(play(leaves, 'lightsOut', { doing: walk(leaves.game, away) }).hurt).toBe(0);
  });

  it('drop three stones on their shadows, clear of a hero who keeps walking', () => {
    expect(play(facing(), 'stoneFall').hurt).toBeGreaterThan(0);
    leave();

    const walks = facing({ at: 110, from: 330 });
    expect(play(walks, 'stoneFall', { doing: walk(walks.game, 1) }).hurt).toBe(0);
  });
});

describe('the false lights', () => {
  function amongLights() {
    const setting = facing();
    startMove(setting.game, setting.boss, 'falseLights');
    runTicks(setting.game, 90);

    return setting;
  }

  const lights = (game) => game.projectiles.filter(({ kind }) => kind === 'apFalseLight');

  // a blow aimed at a spot, as the hero's own swing would be
  function strikeAt({ game, hero }, { x, y }) {
    Object.assign(hero, { x: x - 14, y: y + 24, facing: 1, airborne: true, vy: 0 });
    startMove(game, hero, 'AL');
    for (let i = 0; i < 8; i++) {
      Object.assign(hero, { y: y + 24, vy: 0 });
      runTicks(game, 1);
    }
  }

  it('are four, and she is the fifth, out of every other blow', () => {
    const { game, boss } = amongLights();
    expect(lights(game)).toHaveLength(4);
    expect(hurtBox(boss)).toBeNull();
  });

  it('go out as they are struck, and cost the hero only time', () => {
    const setting = amongLights();
    strikeAt(setting, lights(setting.game)[2]);
    expect(lights(setting.game)).toHaveLength(3);
    expect(setting.boss.move.id).toBe('falseLights');
  });

  it('leave her stunned when the true one is struck', () => {
    const setting = amongLights();
    strikeAt(setting, setting.boss);
    expect(setting.boss.move.id).toBe('apFound');
    expect(setting.boss.move.exposed).toBe(true);
    runTicks(setting.game, 4);
    expect(lights(setting.game)).toEqual([]);
  });

  it('fly at the hero one by one, and she goes on into the dark if nobody finds her', () => {
    const setting = facing();
    const { moves, hurt } = play(setting, 'falseLights', { ticks: 460 });
    expect(hurt).toBeGreaterThan(0);
    expect(moves).toEqual(['falseLights', 'lightsOut']);
  });
});
