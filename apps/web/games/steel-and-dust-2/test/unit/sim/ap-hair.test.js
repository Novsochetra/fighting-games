import { afterEach, describe, expect, it } from 'vitest';
import { AP_HAIR, AP_HEIGHT } from '../../../src/data/ap.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { hairShare } from '../../../src/sim/bosses/ap-hair.js';
import { hazardAttacker } from '../../../src/sim/hazards/hazard-attacker.js';
import { apCourt } from '../../support/ap-court.js';
import { facingKhan, fireUltimate } from '../../support/boss-ult.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const COMES = 360;
const ROAD = 184;

const originalRandom = Math.random;
let leave = () => {};
afterEach(() => {
  Math.random = originalRandom;
  leave();
});

// what she feels of a blow while her face hangs `up` over the ground
function shareOf({ up = AP_HEIGHT.drift, attacker = {}, move = {}, def = ENEMY_TYPES.ap }) {
  const setting = apCourt({ at: 192 });
  ({ leave } = setting);
  const { game } = setting;
  Object.assign(game.player, attacker);

  return hairShare(game, {
    attacker: attacker.side ? attacker : game.player,
    target: { def, x: game.player.x + 20, y: ROAD - up },
    move,
  });
}

describe('what the Ap feels of a blow', () => {
  it('is half of a blade swung from the ground while she hangs high, and all of it once she is low', () => {
    expect(shareOf({})).toBe(AP_HAIR.share);
    leave();
    expect(shareOf({ up: AP_HAIR.low })).toBe(1);
  });

  it('is all of a blow from a jump', () => {
    expect(shareOf({ attacker: { airborne: true } })).toBe(1);
  });

  it('is all of an ultimate, which has been halved for a boss already', () => {
    expect(shareOf({ move: { ultimate: true } })).toBe(1);
  });

  it('is all of what a hero has sent on or called up: it finds her light by itself', () => {
    const wave = hazardAttacker({ x: 0, direction: 1, side: 'player' }, 'axe');
    expect(shareOf({ attacker: wave })).toBe(1);
  });

  it('is nothing to any other raider', () => {
    expect(shareOf({ def: ENEMY_TYPES.khan })).toBe(1);
  });
});

describe('an ultimate on the Ap', () => {
  // the Angkor Warrior is left out: she drifts out of reach of the first turns of his blade
  const ON_KHAN = { moss: 20, firefly: 38, antler: 36.5 };

  // a full bar on her as she drifts out of a standing blow's reach
  function costs(hero) {
    Math.random = seededRandom(7);
    const setting = apCourt({ at: 185, settings: { hero } });
    ({ leave } = setting);
    const { game, left } = setting;
    runTicks(game, COMES);

    const { boss } = game;
    Object.assign(boss, { x: left + 230, y: ROAD - AP_HEIGHT.drift, hp: 594, maxHp: 594 });
    boss.ai.turn = { stage: 'rest', time: -999, next: 0, again: 0, ultReadyAt: 1e9, snags: 0 };
    expect(fireUltimate(game)).toBe(true);

    return 594 - boss.hp;
  }

  it.each(Object.entries(ON_KHAN))(
    'takes of her what it takes of Gravel Khan (%s)',
    (hero, cost) => {
      expect(costs(hero)).toBeCloseTo(cost, 1);

      const khans = facingKhan(hero);
      Object.assign(khans.boss, { hp: 594, maxHp: 594 });
      fireUltimate(khans);
      expect(594 - khans.boss.hp).toBeCloseTo(cost, 1);
    },
  );
});
