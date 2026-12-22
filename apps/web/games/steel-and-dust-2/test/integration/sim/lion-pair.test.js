import { afterEach, describe, expect, it } from 'vitest';
import { activeEnd } from '../../../src/data/moves/define-move.js';
import { isTurnedToStone } from '../../../src/sim/bosses/pair-state.js';
import { createBot } from '../../support/bot.js';
import { createGameDriver } from '../../support/game-driver.js';
import { arriveOnTerrace } from '../../support/lion-terrace.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
const LIMIT = 60 * 200;
// a whole fight for each Shade, on a machine that may be busy
const PATIENCE = 60000;
const SPRINGS = new Set(['lionBound', 'lionClimb']);

function strikes({ state, move, moveTime, frozen }) {
  const isBlow = state === 'attack' && move && !frozen && !move.exposed && !move.asStone;

  return isBlow && !SPRINGS.has(move.id) && moveTime < activeEnd(move);
}

// what must hold on every tick of a fight: one of the two may always be hurt, one hero never has
// both winding up at once outside what they do together, and both stay on the terrace
function watch({ game, lead, twin, zone }, seen) {
  if (!game.boss || lead.state === 'ko') {
    return;
  }

  const pair = [lead, twin];
  const alone = game.fighters.filter((fighter) => fighter.side === 'player').length === 1;
  seen.stoneTicks = pair.every(isTurnedToStone) ? seen.stoneTicks + 1 : 0;
  seen.longestStone = Math.max(seen.longestStone, seen.stoneTicks);
  seen.together += alone && !lead.ai.pair?.order && pair.every(strikes) ? 1 : 0;
  seen.astray += pair.some((lion) => lion.x < zone.left || lion.x > zone.right) ? 1 : 0;
  pair.forEach((lion) => lion.move && seen.moves.add(lion.move.id));
}

function fightToTheEnd(scene, { steersPartner = false } = {}) {
  const { game } = scene;
  const driver = createGameDriver(game);
  const bot = createBot(driver, {});
  const seen = { stoneTicks: 0, longestStone: 0, together: 0, astray: 0, moves: new Set() };
  let ticks = 0;
  while (!game.clearTime && ticks < LIMIT) {
    bot.step(ticks);
    if (steersPartner) {
      driver.steerPartner(ticks);
    }

    driver.tick();
    driver.afterTick();
    watch(scene, seen);
    ticks++;
  }

  return { ...seen, seconds: ticks / 60 };
}

describe('the Lion Pair fought to the end by the test bot, who never dodges', () => {
  afterEach(() => {
    Math.random = originalRandom;
  });

  const moves = new Set();

  it.each(['moss', 'blue', 'bokator', 'angkor'])(
    'is won in good time by the %s Shade, and neither lion is broken',
    (hero) => {
      Math.random = seededRandom(40);
      const scene = arriveOnTerrace({ hero });
      const fight = fightToTheEnd(scene);

      expect(scene.game.clearTime).toBeGreaterThan(0);
      expect(fight.seconds).toBeGreaterThan(30);
      expect(fight.longestStone).toBeLessThan(60);
      expect(fight.together).toBe(0);
      expect(fight.astray).toBe(0);
      expect([scene.lead, scene.twin].map((lion) => lion.resting?.step)).toEqual(['sit', 'sit']);

      fight.moves.forEach((move) => moves.add(move));
    },
    PATIENCE,
  );

  it('sees all they have over those fights', () => {
    expect([...moves]).toEqual(
      expect.arrayContaining([
        ...['lionPaw', 'lionSlam', 'lionPounce', 'lionRoar', 'lionPerch', 'lionDrop', 'lionBound'],
        ...['lionCross', 'lionCall', 'lionClimb', 'lionStone', 'lionWakeRoar', 'lionTrial'],
      ]),
    );
  });

  it(
    'is won by two heroes together',
    () => {
      Math.random = seededRandom(3);
      const scene = arriveOnTerrace({ hero: 'moss', partner: 'ember' });
      const fight = fightToTheEnd(scene, { steersPartner: true });

      expect(scene.game.clearTime).toBeGreaterThan(0);
      expect(fight.astray).toBe(0);
      expect([scene.lead, scene.twin].map((lion) => lion.resting?.step)).toEqual(['sit', 'sit']);
    },
    PATIENCE,
  );
});
