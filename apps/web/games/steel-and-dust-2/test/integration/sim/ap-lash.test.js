import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { AP_LASH } from '../../../src/data/ap.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { COURT, apCourt } from '../../support/ap-court.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const COMES = 360;
const FLYING = 80;
const EDGE = 270;
const [BLOW] = ENEMY_MOVES.hairLash.lashes;
const OPEN = { ...COURT, fences: [] };
// a deck stands on the right of the court, as the hoist's does
const DECK = { ...OPEN, ground: [...COURT.ground.slice(0, 3), [EDGE, 0], [EDGE, 32], [384, 32]] };

const originalRandom = Math.random;
let leave = () => {};
beforeEach(() => {
  Math.random = seededRandom(7);
});
afterEach(() => {
  Math.random = originalRandom;
  leave();
});

function lash({ court, at, from }, each) {
  const setting = apCourt({ at, court });
  ({ leave } = setting);
  const { game, left } = setting;
  runTicks(game, COMES);

  const { boss } = game;
  const y = groundAt(game.terrain, left + from) - FLYING;
  Object.assign(boss, { x: left + from, y });
  boss.ai.turn = null;
  startMove(game, boss, 'hairLash');
  while (boss.move?.id === 'hairLash') {
    each({ game, boss, x: boss.x - left, time: boss.moveTime });
    runTicks(game, 1);
  }
}

describe('where she lashes from', () => {
  // she sank through the hoist's deck to a hero under it, and her hair was sawn off at its edge
  it('is never nearer than her hair is long to whatever floor is under her', () => {
    for (const place of [
      { court: DECK, at: 232, from: 320 },
      { court: OPEN, at: 230, from: 290 },
    ]) {
      const over = [];
      lash(place, ({ game, boss, time }) => {
        if (time >= BLOW) {
          over.push(groundAt(game.terrain, boss.x) - boss.y);
        }
      });
      expect(Math.min(...over)).toBeGreaterThan(46);
      leave();
    }
  });

  it('shows the edge of the blow between her hair and the hero it strikes', () => {
    let shown = 0;
    lash({ court: DECK, at: 232, from: 320 }, ({ game, boss }) => {
      for (const { kind, y, seenAt } of game.projectiles) {
        if (kind === 'apLash') {
          shown++;
          expect(seenAt).toBeLessThanOrEqual(y + 4);
          expect(seenAt).toBeGreaterThan(boss.y);
          expect(Math.abs(seenAt - boss.y - AP_LASH.under)).toBeLessThan(26);
        }
      }
    });
    expect(shown).toBeGreaterThan(0);
  });
});
