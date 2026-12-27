import { afterAll, afterEach, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { KRUT_KIT } from '../../../src/data/enemies/boss-kits/krut.js';
import { closeCourt, openCourt } from '../../support/krut-court.js';
import { krutArena } from '../../support/krut-arena.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const TICKS = 9000;
const SCREEN = 384;
let court = null;

// the hero strikes now and then and never falls, and Krut stays under half his health from half way on
function keepOn({ game, krut }, tick) {
  game.player.hp = game.player.maxHp;
  krut.hp = Math.max(krut.hp, krut.maxHp * (tick < TICKS / 2 ? 0.7 : 0.2));
  if (tick === TICKS / 2) {
    krut.hp = krut.maxHp * 0.3;
  }

  if (tick % 90 === 0) {
    game.input.pressed.light = true;
  }

  if (tick % 700 === 0) {
    game.fighters = game.fighters.filter((one) => one.side === 'player' || one.def.boss);
    game.player.x = krut.x > 492 ? 400 : 600;
  }
}

describe('a long fight with Krut', () => {
  beforeAll(() => {
    court = openCourt();
  });
  afterAll(closeCourt);
  beforeEach(() => {
    Math.random = seededRandom(44);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('shows every move of his kit, never sticks, and never leaves him lost off the screen', () => {
    const arena = krutArena({ court });
    const { game, krut, left } = arena;
    krut.ai.cooldown = 0;
    const used = new Set();
    let stillFor = 0;
    let outFor = 0;
    let longestOut = 0;
    for (let tick = 0; tick < TICKS; tick++) {
      keepOn(arena, tick);
      const { x, y } = krut;
      runTicks(game, 1);
      used.add(krut.move?.id);
      stillFor = krut.x === x && krut.y === y && !krut.move ? stillFor + 1 : 0;
      expect(stillFor).toBeLessThan(120);
      outFor = krut.x < left || krut.x > left + SCREEN ? outFor + 1 : 0;
      longestOut = Math.max(longestOut, outFor);
    }

    const { skills, phaseTwo, close, ultimate } = KRUT_KIT;
    expect([...used]).toEqual(
      expect.arrayContaining([
        ...skills.map(({ move }) => move),
        ...Object.values(phaseTwo.swaps),
        ...close.moves,
        ultimate.move,
        'krutSpent',
        'krutStormSwoop2',
      ]),
    );
    // in the storm, from one pass to the next
    expect(longestOut).toBeLessThan(150);
  }, 20000);
});
