import { afterEach, describe, expect, it } from 'vitest';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { SANCTUARY, apCourt } from '../../support/ap-court.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const COMES = 360;
const MINUTE = 3600;
const WHOLE = 594;

let leave = () => {};
afterEach(() => {
  Math.random = originalRandom;
  leave();
});

// she chooses all she does herself, for a minute, against a hero who holds his ground: the seconds at
// which thorns caught her, and how often she swooped
function heldAt(at, { share = 1, court = SANCTUARY } = {}) {
  Math.random = seededRandom(5);
  const setting = apCourt({ at, court });
  ({ leave } = setting);
  const { game, left } = setting;
  runTicks(game, COMES);

  const { boss } = game;
  Object.assign(boss, { maxHp: WHOLE, hp: WHOLE * share });
  const spot = { x: left + at, y: groundAt(game.terrain, left + at), vx: 0, vy: 0 };
  const seen = { swoops: 0, catches: [] };
  let last = boss.move;
  for (let tick = 0; tick < MINUTE; tick++) {
    Object.assign(game.player, { ...spot, state: 'idle', airborne: false, invincible: 9 });
    runTicks(game, 1);
    if (boss.move && boss.move !== last) {
      seen.swoops += boss.move.id === 'apSwoop' ? 1 : 0;
      if (boss.move.id === 'apCaught') {
        seen.catches.push(tick / 60);
      }
    }

    last = boss.move;
  }

  leave();

  return seen;
}

const [LEFT_THORNS, RIGHT_THORNS] = SANCTUARY.fences;
const BEHIND = [10, 14, 20, 30, 40, 50];
// a stride out from the thorns he is between the two of them, or on either shoulder of the court
const SPOTS = [LEFT_THORNS, RIGHT_THORNS].flatMap((thorns) =>
  BEHIND.flatMap((far) => [thorns - far, thorns + far]),
);

describe('the thorns of her own court, when she chooses for herself', () => {
  it.each(SPOTS)('hold her more than once in a minute for a hero at %i', (at) => {
    const { catches } = heldAt(at);
    expect(catches.length).toBeGreaterThanOrEqual(2);
    expect(catches.at(-1) - catches[0]).toBeGreaterThan(15);
  });

  it.each([LEFT_THORNS - 14, 180, 192, RIGHT_THORNS + 40])(
    'hold her below half her health too, for a hero at %i',
    (at) => {
      expect(heldAt(at, { share: 0.49 }).catches.length).toBeGreaterThanOrEqual(2);
    },
  );

  it('are not all she flies at: between two catches she makes other moves', () => {
    const { catches } = heldAt(192);
    const gaps = catches.slice(1).map((at, i) => at - catches[i]);
    expect(Math.min(...gaps)).toBeGreaterThan(12);
  });

  it('gone, leave a hero in the open to his feet: she swoops and is never held', () => {
    const { swoops, catches } = heldAt(192, { court: { ...SANCTUARY, fences: [] } });
    expect(swoops).toBeGreaterThan(3);
    expect(catches).toEqual([]);
  });
});
