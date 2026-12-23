import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { catchOnThorns } from '../../../src/sim/bosses/ap-thorns.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { COURT, apCourt } from '../../support/ap-court.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const COMES = 360;
const FLYING = 80;
// the pillar of the court and half of how wide it stops her hair
const PILLAR = 192 + 6;

const originalRandom = Math.random;
let leave = () => {};
beforeEach(() => {
  Math.random = seededRandom(7);
});
afterEach(() => {
  Math.random = originalRandom;
  leave();
});

function hangingAt(from, { at, fences = COURT.fences }) {
  const setting = apCourt({ at, court: { ...COURT, fences } });
  ({ leave } = setting);
  const { game, left } = setting;
  runTicks(game, COMES);

  const { boss } = game;
  Object.assign(boss, { x: left + from, y: groundAt(game.terrain, left + from) - FLYING });
  boss.ai.turn = null;
  game.particles.length = 0;

  return { game, boss, left };
}

const chipsOf = (game) => game.particles.filter(({ kind }) => kind === 'chunk');

// the picture lied about the blow: her hair went on through the pillar and over whoever stood behind it
describe('a lash that a stone stops', () => {
  it('has room to swing before it, and ends on it with chips that fall beyond', () => {
    const { game, boss, left } = hangingAt(204, { at: 176, fences: [] });
    startMove(game, boss, 'hairLash');
    const [strikes] = boss.move.lashes;
    runTicks(game, strikes + 2);

    const face = left + PILLAR;
    const { at, edge, top, foot } = boss.ai.stone;
    expect(at).toBeCloseTo(face, 1);
    expect(foot).toBe(groundAt(game.terrain, face));
    expect(foot - top).toBe(64);
    expect(edge - at).toBeCloseTo(5, 5);
    expect(boss.x - face).toBeGreaterThan(24);

    const chips = chipsOf(game);
    expect(chips.length).toBeGreaterThan(4);
    expect(Math.max(...chips.map(({ x }) => x))).toBeLessThan(face);
  });

  it('is forgotten as the next one begins', () => {
    const { game, boss } = hangingAt(204, { at: 176, fences: [] });
    boss.ai.stone = { at: 1, top: 0, foot: 1 };
    startMove(game, boss, 'hairLash');
    runTicks(game, 2);
    expect(boss.ai.stone).toBeNull();
  });
});

// the chips flew across her pale face and looked like wounds
describe('the thorns that catch her', () => {
  it('break and splinter behind her head, never over her face', () => {
    const { game, boss } = hangingAt(200, { at: 60 });
    const [thicket] = game.fences;
    Object.assign(boss, { x: thicket.x + 12, facing: -1 });
    catchOnThorns(game, boss, thicket);

    const chips = chipsOf(game);
    expect(chips.length).toBeGreaterThan(12);
    for (const { x, vx } of chips) {
      expect(x - boss.x).toBeGreaterThanOrEqual(20);
      expect(vx).toBeGreaterThanOrEqual(0);
    }
  });
});
