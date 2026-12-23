import { afterEach, describe, expect, it } from 'vitest';
import { seekTo } from '../../../dev/tour/src/timeline/seek.js';
import { LURE_REACH } from '../../../src/data/lure.js';
import { startPlay } from '../../../src/sim/stage/flow.js';
import { BENG_MEALEA, zoneOf } from '../../support/beng-mealea-route.js';
import { createBot } from '../../support/bot.js';
import { createGameDriver, createScenarioGame } from '../../support/game-driver.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
const PASSAGES = zoneOf('passages');
const zone = BENG_MEALEA.zones[PASSAGES];
const LONGEST = 3000;

afterEach(() => {
  Math.random = originalRandom;
});

// a player of sorts fights his way in from the heap, till her light has left the hall
function playToTheHall(seed) {
  Math.random = seededRandom(seed);
  const game = createScenarioGame('moss', BENG_MEALEA.index);
  startPlay(game);
  game.gateRun = null;
  seekTo(game, BENG_MEALEA, zone.left + 30);

  const driver = createGameDriver(game, null);
  const bot = createBot(driver, {});
  const [lure] = game.lures;
  const ran = new Map();
  const lamps = new Set();
  let behind = 0;
  for (let i = 0; i < LONGEST && lure.stop < 2; i++) {
    game.player.hp = game.player.maxHp;
    bot.step(i);
    driver.tick();
    driver.afterTick();
    if (lure.stop !== 1) {
      continue;
    }

    behind = Math.max(behind, lure.behind);
    game.lamps.filter(({ troubled }) => troubled > 0.4).forEach(({ x }) => lamps.add(x));
    for (const raider of game.fighters.filter((each) => each.spooked && !ran.has(each))) {
      ran.set(raider, { x: raider.x, far: Math.abs(raider.x - lure.x) });
    }
  }

  return { ran: [...ran.values()], lamps: [...lamps], lure, behind };
}

describe('the hall of pillars in the Passages', () => {
  it.each([11, 23, 47, 101])(
    'has two raiders run from her light behind the pillars, a lamp guttering by her (seed %i)',
    (seed) => {
      const { ran, lamps, lure, behind } = playToTheHall(seed);
      const [, hall] = lure.stops;

      expect(hall).toMatchObject({ until: 'fright', behind: true });
      expect(ran).toHaveLength(2);
      for (const { x, far } of ran) {
        expect(Math.abs(x - hall.x)).toBeLessThan(LURE_REACH.sight);
        expect(far).toBeLessThan(LURE_REACH.sight);
      }

      expect(behind).toBe(1);
      expect(lamps.length).toBeGreaterThan(0);
    },
  );
});
