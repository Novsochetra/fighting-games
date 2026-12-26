import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { FIGHT_TRAILS } from '../../../src/data/fight-trails/index.js';
import { heroMoves } from '../../../src/data/styles/index.js';
import { WEAPON_IDS } from '../../../src/data/weapons/index.js';
import { dash, startMove } from '../../../src/sim/fighters/actions.js';
import { moveTrailOf } from '../../../src/sim/fighters/move-trail.js';

import { equipWeapon } from '../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { seededRandom } from '../../support/seeded-random.js';
import { snapshotGame } from '../../support/snapshot.js';
import { createPlayingGame, press, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const { angkor: TRAIL } = FIGHT_TRAILS;
const everyMove = WEAPON_IDS.flatMap((weapon) =>
  Object.keys(heroMoves('angkor', weapon)).map((id) => [weapon, id]),
);

function standWith(weapon, { facing = 1, airborne = false } = {}) {
  const game = createPlayingGame({ settings: { hero: 'angkor' } });
  runTicks(game, 30);
  const { player } = game;
  equipWeapon(game, weapon);
  player.x += 120;
  player.facing = facing;
  if (airborne) {
    Object.assign(player, { airborne: true, state: 'air', y: player.y - 90, vy: 0 });
  }

  return game;
}

function addRaider(game) {
  const { player } = game;
  spawnEnemy(game, 'grunt', player.facing);
  const raider = game.fighters.at(-1);
  Object.assign(raider, { entering: false, x: player.x + player.facing * 20, hp: 500 });
  raider.y = player.y;
  raider.ai.cooldown = 999;
}

function trailOver(game, ticks) {
  const seen = { sweeps: new Set(), shadows: new Set(), most: 0 };
  for (let i = 0; i < ticks; i++) {
    runTicks(game, 1);
    seen.most = Math.max(seen.most, game.player.sweeps.length);
    game.player.sweeps.forEach((sweep) => seen.sweeps.add(sweep));
    game.player.afterimages.forEach((image) => seen.shadows.add(image));
  }

  return seen;
}

const isAerial = (id) => id.startsWith('A');

describe('the pale gold the Angkor Warrior leaves', () => {
  beforeEach(() => {
    Math.random = seededRandom(31);
  });
  afterEach(() => {
    Math.random = originalRandom;
    FIGHT_TRAILS.angkor = TRAIL;
  });

  it.each(everyMove)('with the %s is there in %s, and gone after it', (weapon, id) => {
    const game = standWith(weapon, { airborne: isAerial(id) });
    startMove(game, game.player, id);
    const { sweep, shadows } = moveTrailOf(TRAIL, game.player.move);
    const seen = trailOver(game, 70);
    expect(Boolean(sweep || shadows)).toBe(true);
    expect(seen.sweeps.size > 0).toBe(Boolean(sweep));
    expect(seen.shadows.size > 0).toBe(Boolean(shadows));
    expect([...seen.shadows].every((image) => image.statue)).toBe(true);
    expect(seen.most).toBeLessThanOrEqual(3);
    runTicks(game, 40);
    expect(game.player.sweeps).toEqual([]);
    expect(game.player.afterimages).toEqual([]);
  });

  it.each([
    [1, false],
    [-1, false],
    [1, true],
    [-1, true],
  ])('is ahead of him as the blow strikes, facing %i, in the air: %s', (facing, airborne) => {
    const game = standWith('sword', { facing, airborne });
    const { player } = game;
    startMove(game, player, airborne ? 'AL' : 'K1');
    runTicks(game, player.move.startup + 1);
    const { sweep } = moveTrailOf(TRAIL, player.move);
    expect(player.hitboxActive).toBe(true);
    expect(player.sweeps[0].facing).toBe(facing);
    expect(player.sweeps[0].x).toBeCloseTo(player.x + facing * sweep.ahead);
  });

  it('shows the weapon he holds in his shadows', () => {
    const rows = WEAPON_IDS.map((weapon) => {
      const game = standWith(weapon);
      dash(game, game.player, 1);
      const { shadows } = trailOver(game, 17);
      expect(shadows.size).toBeGreaterThan(1);

      return [...shadows][0].row;
    });
    expect(new Set(rows).size).toBe(WEAPON_IDS.length);
  });

  // the recorded fights hold only if a trail is drawn and nothing more. He runs on after it, as the
  // dust of his strides is timed by when his animation started and draws from Math.random
  it.each([...everyMove, ['sword', 'dash']])(
    'changes nothing in the fight: %s %s',
    (weapon, id) => {
      const fight = () => {
        Math.random = seededRandom(31);
        const game = standWith(weapon, { airborne: isAerial(id) });
        addRaider(game);
        const start = id === 'dash' ? dash : startMove;
        start(game, game.player, id === 'dash' ? 1 : id);
        press(game, 'right');
        const seen = [];
        for (let i = 0; i < 160; i++) {
          runTicks(game, 1);
          seen.push(snapshotGame(game));
        }

        return seen;
      };
      const withTrail = fight();
      delete FIGHT_TRAILS.angkor;
      expect(fight()).toEqual(withTrail);
    },
  );
});
