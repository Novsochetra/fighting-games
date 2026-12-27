import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { heroMoves } from '../../../src/data/styles/index.js';
import { CRIMSON_STORM } from '../../../src/data/ultimates/crimson-storm.js';
import { keepPartnerOnRoad } from '../../../src/sim/coop/partner.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { heroAnimation } from '../../../src/sim/hero-animation.js';
import { cameraTarget, updateCamera } from '../../../src/sim/stage/camera.js';
import { equipWeapon } from '../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { CROSS_AT, CUT_AT, FALL_AT, KNEEL_AT } from '../../../src/sim/ultimates/storm-timing.js';
import { createCoopGame } from '../../support/coop-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;

function addRaider(game, offset, kind = 'grunt') {
  spawnEnemy(game, kind, 1);
  const raider = game.fighters.at(-1);
  Object.assign(raider, { entering: false, x: game.player.x + offset, hp: 400, maxHp: 400 });
  raider.ai.cooldown = 999;

  return raider;
}

function fight(offsets = [], kind = 'grunt') {
  const game = createPlayingGame({ settings: { hero: 'redstorm' } });
  runTicks(game, 30);
  game.player.x += 60;
  game.player.facing = 1;

  return { game, raiders: offsets.map((offset) => addRaider(game, offset, kind)) };
}

const hurt = ({ hp, maxHp }) => maxHp - hp;

function hookOut(game) {
  startMove(game, game.player, 'S1');
  const seen = { frames: new Set(), gaps: [] };
  for (let i = 0; i < 90 && game.player.state === 'attack'; i++) {
    runTicks(game, 1);
    const [strip, frame] = heroAnimation(game.player, game.tickCount);
    seen.frames.add(`${strip} ${frame}`);
    seen.gaps.push(game.fighters[1] ? game.fighters[1].x - game.player.x : 0);
  }

  return seen;
}

function ultimate(offsets) {
  const { game, raiders } = fight(offsets);
  game.ultMeter = 100;
  tap(game, 'ult');

  return { game, raiders };
}

const runTo = (game, time) => {
  while (game.player.state === 'ult' && game.player.stateTime < time) {
    runTicks(game, 1);
  }
};

describe('Red Storm', () => {
  beforeEach(() => {
    Math.random = seededRandom(17);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('reaches farther than the sword his moves grew from', () => {
    const reach = (hero, id) =>
      heroMoves(hero, 'sword')[id].hitbox[0] + heroMoves(hero, 'sword')[id].hitbox[2];
    for (const id of ['L1', 'L2', 'L4', 'K1', 'K3', 'C1']) {
      expect(reach('redstorm', id), id).toBeGreaterThan(reach('moss', id));
    }
  });

  it('keeps to his hook: a weapon he is handed changes nothing', () => {
    const { game } = fight();
    equipWeapon(game, 'axe');
    expect(game.player.weapon).toEqual({ id: 'sword', durability: Infinity });
  });

  it('drags everyone the hook bites to his feet and kicks them away', () => {
    const { game, raiders } = fight([60, 74]);
    const { frames, gaps } = hookOut(game);
    expect(Math.min(...gaps)).toBeLessThan(24);
    expect(gaps.at(-1)).toBeGreaterThan(30);
    expect([...frames]).toEqual(expect.arrayContaining(['hook_pull 7', 'hook_kick 1']));
    for (const raider of raiders) {
      expect(hurt(raider)).toBeGreaterThan(12);
      expect(raider.x).toBeGreaterThan(game.player.x + 24);
    }
  });

  it('is pulled to a boss, who is too big to drag', () => {
    const { game } = fight();
    const boss = addRaider(game, 60, 'juggernaut');
    const [heroFrom, bossFrom] = [game.player.x, boss.x];
    boss.def = { ...boss.def, boss: true };
    hookOut(game);
    const [heroMoved, bossMoved] = [game.player.x - heroFrom, bossFrom - boss.x];
    expect(heroMoved).toBeGreaterThan(20);
    expect(bossMoved).toBeLessThan(heroMoved / 2);
  });

  it('draws the chain back in, and kicks nobody, when the hook finds nobody', () => {
    const { game } = fight();
    const { frames } = hookOut(game);
    expect(frames.has('hook_pull 12')).toBe(true);
    expect([...frames].some((frame) => frame.startsWith('hook_kick'))).toBe(false);
    expect(game.player.state).not.toBe('attack');
  });

  it('whirls the chain round him, hitting on both sides more than once', () => {
    const { game, raiders } = fight([24, -24]);
    startMove(game, game.player, 'S2');
    runTicks(game, 60);
    const { damage } = heroMoves('redstorm', 'sword').S2;
    for (const raider of raiders) {
      expect(hurt(raider)).toBeGreaterThan(damage * 2);
    }
  });

  it('swings the hook round him as he rises, taking up raiders on both sides', () => {
    const { game, raiders } = fight([34, -34]);
    const from = raiders.map(({ y }) => y);
    startMove(game, game.player, 'S3');
    runTicks(game, 24);
    raiders.forEach((raider, i) => {
      expect(hurt(raider)).toBeGreaterThan(4);
      expect(raider.y).toBeLessThan(from[i] - 8);
    });
  });

  it.each([
    ['S2', 'red_whirl', [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]],
    ['C2', 'red_whirl', [4, 5, 6, 7, 8, 9, 10, 11]],
    ['S3', 'storm_rise', [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]],
  ])('turns his whole body through every frame of the spin in %s', (id, strip, frames) => {
    const { game } = fight();
    startMove(game, game.player, id);
    const shown = new Set();
    while (game.player.move?.id === id) {
      const [name, frame] = heroAnimation(game.player);
      expect(name).toBe(strip);
      shown.add(frame);
      runTicks(game, 1);
    }

    expect([...shown]).toEqual(expect.arrayContaining(frames));
  });

  it('keeps them near through heavy, heavy, light: the whirl hits those the cyclone hit', () => {
    const { game, raiders } = fight([24, 34]);
    game.ultMeter = 200;
    tap(game, 'heavy');
    runTicks(game, 24);
    tap(game, 'heavy');
    runTicks(game, 30);
    const before = raiders.map(hurt);
    tap(game, 'light');
    runTicks(game, 50);
    expect(game.player.move?.id ?? 'S2').toBe('S2');
    raiders.forEach((raider, i) => expect(hurt(raider)).toBeGreaterThan(before[i] + 4));
  });

  it('cuts every raider through the ultimate, which ends with him on his feet', () => {
    const { game, raiders } = ultimate([60, 110, -50]);
    runTo(game, KNEEL_AT + 2);
    const cut = raiders.map(hurt);
    expect(Math.min(...cut)).toBeGreaterThan(CRIMSON_STORM.crossing.damage * 5);
    const places = raiders.map(({ x, y }) => [x, y]);
    runTo(game, FALL_AT - 1);
    expect(raiders.map(({ x, y }) => [x, y])).toEqual(places);
    expect(raiders.map(hurt)).toEqual(cut);

    runTo(game, FALL_AT + 2);
    raiders.forEach((raider, i) => expect(hurt(raider)).toBeGreaterThan(cut[i] + 30));
    runTo(game, CRIMSON_STORM.end + 5);
    expect(game.player.state).not.toBe('ult');
    expect(game.player.storm).toBeNull();
  });

  it('holds the camera while he crosses the screen, and lets it follow him again at the fall', () => {
    const { game } = ultimate([60, 110]);
    runTo(game, CROSS_AT);
    const held = game.camera.x;
    while (game.player.stateTime < FALL_AT - 1) {
      game.player.x += 4;
      runTicks(game, 1);
      expect(game.camera.x).toBe(held);
    }

    game.player.x += 60;
    runTicks(game, 10);
    expect(game.camera.x).toBeGreaterThan(held);
  });

  it('lets the camera go when his player steps off the road in the middle of it', () => {
    const game = createCoopGame({ partner: 'redstorm' });
    game.player.x += 400;
    game.partner.x += 400;
    updateCamera(game);
    const held = game.camera.x;
    expect(cameraTarget(game)).toBeGreaterThan(held);

    Object.assign(game.partner, { state: 'ult', stateTime: CROSS_AT + 5, storm: {} });
    updateCamera(game);
    expect(game.camera.x).toBe(held);

    game.gateRun = {};
    keepPartnerOnRoad(game);
    game.fighters = game.fighters.filter(({ removed }) => !removed);
    updateCamera(game);
    expect(game.camera.x).toBeGreaterThan(held);
  });

  it('lets nobody fall before the cuts open, then brings weak raiders down all at once', () => {
    const { game, raiders } = ultimate([60, 110]);
    game.slowMotion = 40;
    raiders.forEach((raider) => Object.assign(raider, { hp: 20 }));
    runTo(game, FALL_AT - 1);
    expect(raiders.map(({ hp }) => hp)).toEqual([1, 1]);
    expect(game.slowMotion).toBe(0);

    runTo(game, FALL_AT + 2);
    expect(raiders.map(({ state }) => state)).toEqual(['ko', 'ko']);
  });

  it('lights every cut up again behind the raiders, the great crescent last', () => {
    const { game } = ultimate([60]);
    runTo(game, CUT_AT);
    const lit = [];
    while (game.player.stateTime < FALL_AT - 1) {
      runTicks(game, 1);
      game.summons.filter((summon) => !lit.includes(summon)).forEach((summon) => lit.push(summon));
    }

    const sprites = lit.map(({ sprite }) => sprite);
    expect(sprites).toHaveLength(CRIMSON_STORM.crossings.length + 1);
    expect(sprites.at(-1)).toBe('redstormCrescent');
    expect(lit.every(({ behind, time }) => behind && time <= 1)).toBe(true);
  });

  it('plays his ultimate out with nobody on the road', () => {
    const { game } = ultimate([]);
    runTo(game, CRIMSON_STORM.end + 5);
    expect(game.player.state).not.toBe('ult');
  });
});
