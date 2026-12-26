import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { RIVER_CREW } from '../../../src/data/missions/specs/25-neak-pean-crew.js';
import { blockHit } from '../../../src/sim/combat/block-hit.js';
import { arenaBounds } from '../../../src/sim/fighters/arena-bounds.js';
import { lurkBy } from '../../../src/sim/hazards/lurkers.js';
import { spawnEnemy, spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { seededRandom } from '../../support/seeded-random.js';
import { mission, raidersOf, standing, step } from '../../support/river-crew.js';

const originalRandom = Math.random;
// the painted reeds of this road, each in eight frames
const SHAPES = FX_SPRITES.npReed.frames / 8;

beforeEach(() => {
  Math.random = seededRandom(2612);
});

afterEach(() => {
  Math.random = originalRandom;
});

describe('the end of a zone', () => {
  const INSIDE = 60;

  it.each(['edge', 'causeway', 'pools', 'conduit'])(
    'of the %s holds the hero and the raiders inside the picture until the last is down',
    (scene) => {
      const { game, zone } = standing(scene, 900);
      game.arena = { left: zone.left, right: zone.right };
      game.camera.x = zone.right - 384;

      const raider = spawnRaiderAt(game, 'poler', { x: zone.right - 200, y: 0 });
      const [heroStop, raiderStop] = [game.player, raider].map(
        (fighter) => arenaBounds(game, fighter).max,
      );
      expect(raiderStop).toBeLessThanOrEqual(zone.right - INSIDE);
      // whoever he strikes at the very end is inside too
      expect(heroStop).toBeLessThanOrEqual(raiderStop - 20);
    },
  );

  it('holds the last wave as far inside the left of the picture', () => {
    const { game, zone } = standing('conduit', 900);
    game.arena = { left: zone.right - 384, right: zone.right };
    game.camera.x = zone.right - 384;

    const raider = spawnRaiderAt(game, 'poler', { x: zone.right - 200, y: 0 });
    const [heroStop, raiderStop] = [game.player, raider].map(
      (fighter) => arenaBounds(game, fighter).min,
    );
    expect(raiderStop).toBeGreaterThanOrEqual(game.arena.left + INSIDE);
    expect(heroStop).toBeGreaterThanOrEqual(raiderStop + 20);
  });

  it.each([-1, 1])("throws nobody out of a hero's reach who was inside, to the side %i", (side) => {
    const { game, zone } = standing('conduit', 900);
    game.arena = { left: zone.right - 384, right: zone.right };
    game.camera.x = zone.right - 384;
    const stop = side < 0 ? game.arena.left + INSIDE : zone.right - INSIDE;
    const raider = spawnRaiderAt(game, 'poler', { x: stop - side * 8, y: 100 });
    step(game, 1);
    Object.assign(raider, { airborne: true, state: 'juggle', vx: side * 7, vy: -4 });
    let furthest = 0;
    step(game, 90, () => {
      furthest = Math.max(furthest, (raider.x - stop) * side);
    });

    expect(furthest).toBeLessThanOrEqual(0);
  });

  it('lets one who walks in from off the screen come that far before it holds him', () => {
    const { game, zone } = standing('pools', 900);
    game.arena = { left: zone.left, right: zone.right };
    game.camera.x = zone.right - 384;
    spawnEnemy(game, 'poler', 1);
    const [raider] = raidersOf(game);
    let furthest = 0;
    let last = raider.x;
    step(game, 200, () => {
      furthest = Math.max(furthest, Math.abs(raider.x - last));
      last = raider.x;
    });

    expect(raider.entering).toBe(false);
    expect(furthest).toBeLessThan(6);
  });

  it('leaves nobody on the far bank of the last gap of the causeway, out of reach', () => {
    const { game, zone } = standing('causeway', 1000);
    game.arena = { left: zone.left, right: zone.right };
    game.camera.x = zone.right - 384;
    game.player.x = arenaBounds(game, game.player).max;
    const { ai } = spawnEnemy(game, 'oarsman', 1);
    ai.cooldown = 9999;
    step(game, 260);

    const [raider] = raidersOf(game);
    expect(Math.abs(raider.x - game.player.x)).toBeLessThan(110);
    expect(Math.abs(raider.y - game.player.y)).toBeLessThanOrEqual(24);
    expect(raider.x).toBeLessThan(zone.left + 1068);
  });

  it('brings one who would rather keep his distance into the picture too', () => {
    const { game, zone } = standing('pools', 1040);
    game.arena = { left: zone.left, right: zone.right };
    game.camera.x = zone.right - 384;
    const { ai } = spawnEnemy(game, 'oarsman', 1);
    Object.assign(ai, { spacing: 100, cooldown: 9999 });
    step(game, 240);

    expect(raidersOf(game)[0].x).toBeLessThanOrEqual(zone.right - INSIDE + 1);
  });
});

describe('a diver swept off his feet by deep water', () => {
  it('goes under and comes up again near by, as hurt as he was', () => {
    const { game, at, putAt } = standing('pools', 330);
    const diver = putAt('diver', 390);
    Object.assign(diver, { hp: 20, x: at(280), airborne: true, state: 'juggle', y: 150, vy: 1 });

    step(game, 40);
    expect(diver.removed || !game.fighters.includes(diver)).toBe(true);
    expect(game.floaters.some(({ text }) => /swept/i.test(text))).toBe(false);

    step(game, RIVER_CREW.divesAgain + 60);
    const [again] = raidersOf(game);
    expect(again).toMatchObject({ kind: 'diver', hp: 20 });
    expect(Math.abs(again.x - at(280))).toBeLessThan(120);
  });

  it('waits under a reed of this road, and never two alike at the two spots of a wave', () => {
    const { game, zone } = standing('causeway', 230);
    const { spots } = zone.waves[0];
    lurkBy(game, { kind: 'diver', spots });
    lurkBy(game, { kind: 'diver', spots });

    const reeds = game.projectiles.filter(({ kind }) => kind === 'lurker');
    expect(reeds.map(({ look }) => look)).toEqual(['npReed', 'npReed']);
    expect(new Set(reeds.map(({ shape }) => shape % SHAPES)).size).toBe(2);
  });

  it('is the only one who can', () => {
    const { game, at, putAt } = standing('pools', 330);
    const oarsman = putAt('oarsman', 390);
    Object.assign(oarsman, { x: at(280), airborne: true, state: 'juggle', y: 150, vy: 1 });

    step(game, RIVER_CREW.divesAgain + 100);

    expect(raidersOf(game).filter(({ state }) => state !== 'ko')).toEqual([]);
  });
});

describe('the first meeting with the Prow Bearer', () => {
  const EDGE = mission.zones[0];
  const meeting = EDGE.waves.findIndex(({ braces }) => braces);

  it('is with him alone', () => {
    expect(EDGE.waves[meeting]).toMatchObject({ kinds: ['prow'], alone: true });
    const before = EDGE.waves.slice(0, meeting).flatMap(({ kinds }) => kinds);
    expect(before).not.toContain('prow');
  });

  it('has him stand behind his board for two seconds before he fights', () => {
    const { game } = standing('edge', 460);
    spawnEnemy(game, 'prow', 1);
    const [prow] = raidersOf(game);
    prow.ai.braces = EDGE.waves[meeting].braces;

    let stood = 0;
    let struck = 0;
    step(game, 700, () => {
      stood += !struck && !prow.entering && prow.state === 'idle' ? 1 : 0;
      struck ||= prow.state === 'attack' ? stood : 0;
    });

    expect(stood).toBeGreaterThanOrEqual(120);
    expect(struck).toBeGreaterThanOrEqual(120);
  });
});

describe("a blow an oarsman's blade stops", () => {
  it('is said once at a time, over his head', () => {
    const { game, putAt } = standing('causeway', 560);
    const target = putAt('oarsman', 590);
    const blow = { attacker: game.player, target, y: target.y - 20 };
    blockHit(game, blow);
    blockHit(game, blow);

    const words = game.floaters.filter(({ text }) => text === 'block');
    expect(words).toHaveLength(1);
    expect(target.y - words[0].y).toBeGreaterThan(40);
  });
});
