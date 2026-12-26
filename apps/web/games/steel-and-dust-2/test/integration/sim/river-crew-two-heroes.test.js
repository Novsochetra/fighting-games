import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { startCoop } from '../../../src/sim/coop/partner.js';
import { placeOnGround } from '../../../src/sim/fighters/terrain-motion.js';
import { resetRun } from '../../../src/sim/reset-run.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { indexOf, mission } from '../../support/river-crew.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;

beforeEach(() => {
  Math.random = seededRandom(2613);
});

afterEach(() => {
  Math.random = originalRandom;
});

function twoOnTheCauseway(offset) {
  const game = createTestGame();
  startCoop(game, 'ember');
  resetRun(game, mission.index);
  const index = indexOf('causeway');
  const { left, right } = mission.zones[index];
  Object.assign(game, { mode: 'play', gateRun: null, covers: [], arena: { left, right } });
  Object.assign(game.stage, { zoneIndex: index, waveIndex: 0, spawnQueue: [] });
  game.camera.x = left + offset - 192;
  for (const hero of [game.player, game.partner]) {
    hero.x = left + offset;
    placeOnGround(game.terrain, hero);
  }

  return { game, x: left + offset };
}

// how often he strikes at the second hero, while the first keeps jumping a long way off
function blowsAtTheSecond(kind) {
  const { game, x } = twoOnTheCauseway(900);
  const raider = spawnRaiderAt(game, kind, { x: x + 30, y: groundAt(game.terrain, x + 30) });
  let blows = 0;
  for (let i = 0; i < 900; i++) {
    Object.assign(game.stage, { spawnQueue: [], waveDelay: 0 });
    Object.assign(game.player, { x: x - 150, y: 60, vy: 0, airborne: true, state: 'air' });
    [game.player, game.partner].forEach((hero) => {
      Object.assign(hero, { hp: hero.maxHp, invincible: 9 });
    });

    runTicks(game, 1);
    blows += raider.state === 'attack' && raider.moveTime === 1 ? 1 : 0;
  }

  return blows;
}

describe('two heroes on the road of the river crew', () => {
  it.each(['poler', 'oarsman', 'diver'])(
    'have a %s strike at the one beside him, wherever the other is',
    (kind) => {
      expect(blowsAtTheSecond(kind)).toBeGreaterThan(3);
    },
  );
});
