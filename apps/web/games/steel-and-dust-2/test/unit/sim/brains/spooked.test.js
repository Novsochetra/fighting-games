import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { LURE_FRIGHT, SPOOKED } from '../../../../src/data/lure.js';
import { fleesHerLight } from '../../../../src/sim/brains/enemy/spooked.js';
import { createLures, updateLures } from '../../../../src/sim/stage/lure.js';
import { dropLoot } from '../../../../src/sim/items/loot-drops.js';
import { countRandomDraws, createLootGame, spawnEnemy } from '../../../support/loot-game.js';

const originalRandom = Math.random;

function hallGame(until = 'loot') {
  const { game } = createLootGame();
  game.player.x = 200;
  game.camera.x = 40;
  game.arena = { left: 40, right: 424 };
  game.lures = createLures([{ zone: 0, from: 340, stops: [{ x: 340, y: 150, until }], out: 900 }]);
  const [lure] = game.lures;
  Object.assign(lure, { state: 'waiting', met: 1, glow: 1 });

  return { game, lure };
}

const raiderAt = (game, x, kind = 'grunt') => spawnEnemy(game, kind, x);

// he sees her, and has started back from her and turned to run
function startled(game, raider) {
  for (let i = 0; i <= SPOOKED.start; i++) {
    fleesHerLight(game, raider);
  }

  return raider;
}

// what a tick of his running does to him where nothing is in his way
function runOff(game, raider) {
  let ticks = 0;
  while (!raider.removed && ticks < 400) {
    fleesHerLight(game, raider);
    raider.x += raider.vx;
    ticks++;
  }

  return ticks;
}

describe('a raider who sees her light', () => {
  let scene;
  beforeEach(() => {
    scene = hallGame();
    Math.random = () => 0;
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('starts back with his face to her and a mark over his head', () => {
    const { game } = scene;
    for (const [x, facing] of [
      [330, 1],
      [350, -1],
    ]) {
      const raider = raiderAt(game, x);
      scene.lure.fled.count = 0;

      expect(fleesHerLight(game, raider)).toBe(true);
      expect(raider).toMatchObject({ facing, state: 'walk', walkDirection: -1 });
      expect(raider.vx * facing).toBeLessThan(0);
      expect(game.floaters.at(-1)).toMatchObject({ text: '!', x });
    }

    expect(SPOOKED.start).toBeGreaterThanOrEqual(12);
  });

  it.each(['grunt', 'knife', 'bomber', 'scrapper', 'beamsman'])(
    'then runs back the way the heroes came as hard as they run: a %s',
    (kind) => {
      const { game } = scene;
      const raider = startled(game, raiderAt(game, 330, kind));

      expect(raider).toMatchObject({ facing: -1, state: 'walk', walkDirection: 1 });
      expect(raider.vx).toBeCloseTo(-SPOOKED.speed);
    },
  );

  it.each(['bomber', 'scrapper'])(
    "is off a whole screen's width in three seconds: a %s",
    (kind) => {
      const { game, lure } = scene;
      const x = game.camera.x + VIEW_WIDTH - 12;
      lure.x = x - 30;

      expect(runOff(game, raiderAt(game, x, kind))).toBeLessThanOrEqual(180);
    },
  );

  it('is one in three, and thinks about it only once', () => {
    const { game } = scene;
    const raider = raiderAt(game, 330);
    Math.random = () => SPOOKED.chance + 0.01;
    expect(fleesHerLight(game, raider)).toBe(false);

    Math.random = () => 0;
    expect(fleesHerLight(game, raider)).toBe(false);
  });

  it('is no more than two of a wave', () => {
    const { game } = scene;
    const flee = () =>
      [320, 330, 350].map((x) => fleesHerLight(game, raiderAt(game, x))).filter(Boolean).length;

    expect(flee()).toBe(SPOOKED.most);
    game.stage.waveIndex++;
    expect(flee()).toBe(SPOOKED.most);
  });

  it('is an ordinary one, near enough to see her: no heavy, shield or boss', () => {
    const { game } = scene;

    expect(fleesHerLight(game, raiderAt(game, 340 - 90))).toBe(false);
    for (const kind of ['juggernaut', 'shield', 'guardian']) {
      expect(fleesHerLight(game, raiderAt(game, 335, kind)), kind).toBe(false);
    }
  });

  it('lets go of what he carries at once, and never pays twice', () => {
    const { game } = scene;
    let paid = 0;
    for (let i = 0; i < 40; i++) {
      scene.lure.fled.count = 0;
      const raider = raiderAt(game, 330);
      fleesHerLight(game, raider);
      const spilled = game.loot.length;
      paid = Math.max(paid, spilled);
      dropLoot(game, raider);
      expect(game.loot).toHaveLength(spilled);
    }

    expect(paid).toBeGreaterThan(0);
  });

  it("counts as beaten for half a fall's worth once he is off the screen", () => {
    const { game } = scene;
    const raider = startled(game, raiderAt(game, 330));
    raider.x = 47;
    const { score } = game;
    fleesHerLight(game, raider);

    expect(raider.removed).toBe(true);
    expect(game.score).toBe(score + SPOOKED.score);
    expect(game.floaters.at(-1).text).toBe('+150');
  });

  it('comes to himself where he can get no further', () => {
    const { game } = scene;
    const raider = startled(game, raiderAt(game, 330));
    for (let i = 0; i < SPOOKED.stuck - 2; i++) {
      expect(fleesHerLight(game, raider)).toBe(true);
    }

    expect(fleesHerLight(game, raider)).toBe(false);
    expect(raider.spooked).toBeNull();
  });
});

describe('where she waits to be seen', () => {
  beforeEach(() => {
    Math.random = () => 0.99;
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('the first two to see her always run, and a third by chance only', () => {
    const { game, lure } = hallGame('fright');
    const ran = [330, 350, 320].map((x) => fleesHerLight(game, raiderAt(game, x)));

    expect(ran).toEqual([true, true, false]);
    expect(lure).toMatchObject({ ran: LURE_FRIGHT.raiders, ranFor: 0 });
  });

  it('calls two who stand there for the fight to come off their posts, once a hero is near', () => {
    const { game, lure } = hallGame('fright');
    const standing = [320, 350, 360].map((x) => raiderAt(game, x));
    const later = raiderAt(game, 330);
    const heavy = raiderAt(game, 340, 'juggernaut');
    Object.assign(game.stage, { zoneIndex: 0, waveIndex: 0 });
    [...standing, heavy].forEach((raider) => {
      raider.posted = { zone: 0, wave: 1 };
    });
    later.posted = { zone: 0, wave: 2 };
    const atPosts = () => game.fighters.filter(({ posted }) => posted).length;

    Object.assign(lure, { met: 0 });
    game.player.x = 340 - 160;
    updateLures(game);
    expect(atPosts()).toBe(5);

    game.player.x = 340 - 140;
    updateLures(game);
    expect(standing.map(({ posted }) => Boolean(posted))).toEqual([false, false, true]);
    expect([later, heavy].every(({ posted }) => posted)).toBe(true);
  });
});

describe('a road without her light', () => {
  it('asks nothing of chance', () => {
    const { game } = createLootGame();
    const raider = spawnEnemy(game, 'grunt', 300);

    expect(countRandomDraws(() => fleesHerLight(game, raider))).toBe(0);
  });
});
