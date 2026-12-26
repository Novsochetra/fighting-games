import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { RIVER_CREW } from '../../../src/data/missions/specs/25-neak-pean-crew.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { seededRandom } from '../../support/seeded-random.js';
import { useTerrain, buildTerrain } from '../../support/terrain-game.js';
import { createLootGame } from '../../support/loot-game.js';
import { raidersOf, standing, step } from '../../support/river-crew.js';

const originalRandom = Math.random;

beforeEach(() => {
  Math.random = seededRandom(2612);
});

afterEach(() => {
  Math.random = originalRandom;
});

describe('a raider on a ledge over the hero', () => {
  // the garden's highest stone stands sheer over the bed of the emptied pool
  const LEDGE = 440;
  const BED = 470;

  it.each(['poler', 'oarsman', 'prow', 'sling'])('comes down to him, a %s', (kind) => {
    const { game, putAt } = standing('pools', BED);
    const raider = putAt(kind, LEDGE);
    raider.ai.cooldown = 9999;
    const from = raider.y;

    // the raiders' bridge hangs in his way, so he may come down in two leaps
    step(game, RIVER_CREW.comesDown.after + 180);

    expect(raider.y - from).toBeGreaterThan(40);
    expect(raider.state).not.toBe('ko');
  });

  it('comes down a tread too high to strike from', () => {
    const { game, putAt } = standing('edge', 460);
    const raider = putAt('oarsman', 489);
    raider.ai.cooldown = 9999;

    step(game, RIVER_CREW.comesDown.after * 2 + 60);

    expect(Math.abs(raider.y - game.player.y)).toBeLessThanOrEqual(8);
  });

  const SHELF = {
    ground: [
      [0, 0],
      [300, 0],
      [300, 48],
      [600, 48],
    ],
  };

  it('comes down to a hero who leaps up at him in vain', () => {
    const { game } = standing('edge', 300);
    useTerrain(game, buildTerrain(SHELF));
    game.camera.x = 88;
    Object.assign(game.player, { x: 280, y: groundAt(game.terrain, 280) });
    const up = groundAt(game.terrain, 320);
    const raider = spawnRaiderAt(game, 'oarsman', { x: 320, y: up });
    raider.ai.cooldown = 9999;

    step(game, RIVER_CREW.comesDown.after * 2, () => {
      if (!game.player.airborne) {
        Object.assign(game.player, { airborne: true, vy: -5.5, state: 'air' });
      }
    });

    expect(raider.y - up).toBeGreaterThan(40);
  });

  it('waits at the foot of a wall he cannot climb, and does not walk on the spot', () => {
    const { game, putAt } = standing('pools', LEDGE - 60);
    const raider = putAt('poler', BED);
    raider.ai.cooldown = 9999;

    step(game, 160);

    expect(raider.state).toBe('idle');
  });

  it('climbs on over a step he had to stop at, out of breath from the last', () => {
    const { game, at, putAt } = standing('causeway', 980);
    const diver = putAt('diver', 872);
    Object.assign(diver.ai, { cooldown: 9999, hopWait: 40 });
    diver.state = 'walk';

    step(game, 200);

    expect(diver.x).toBeGreaterThan(at(890));
  });

  it('stays up there on a road that does not ask for it', () => {
    const { game } = createLootGame();
    useTerrain(game, buildTerrain(SHELF));
    game.arena = { left: 0, right: 1152 };
    game.player.x = 280;
    const raider = spawnRaiderAt(game, 'sling', { x: 330, y: groundAt(game.terrain, 330) });
    raider.ai.cooldown = 9999;

    step(game, 200);

    expect(raider.y).toBe(groundAt(game.terrain, 330));
  });
});

describe('two raiders of a kind', () => {
  const near = (game) => {
    const [one, other] = raidersOf(game);

    return Math.abs(one.x - other.x);
  };

  it.each(['oarsman', 'diver', 'poler'])('do not stand in each other, two %ss', (kind) => {
    const { game, putAt } = standing('causeway', 560);
    putAt(kind, 620);
    putAt(kind, 624);
    raidersOf(game).forEach(({ ai }) => Object.assign(ai, { cooldown: 9999, spacing: 60 }));

    let together = 0;
    step(game, 400, (i) => {
      const alike = raidersOf(game).every(({ state }) => state === 'idle');
      together += i > 60 && alike && near(game) < RIVER_CREW.apart ? 1 : 0;
    });

    expect(together).toBe(0);
  });

  it('do not hide each other, though they are of two kinds', () => {
    const { game, putAt } = standing('causeway', 560);
    putAt('prow', 620);
    putAt('oarsman', 622);
    raidersOf(game).forEach(({ ai }) => Object.assign(ai, { cooldown: 9999, spacing: 60 }));

    step(game, 200);

    expect(near(game)).toBeGreaterThanOrEqual(RIVER_CREW.apart / 2);
  });

  it('never breathe in time', () => {
    const { putAt } = standing('causeway', 560);
    const phases = [putAt('diver', 600), putAt('diver', 660), putAt('diver', 700)].map(
      ({ phase }) => phase % 4,
    );

    expect(new Set(phases).size).toBe(3);
  });
});
