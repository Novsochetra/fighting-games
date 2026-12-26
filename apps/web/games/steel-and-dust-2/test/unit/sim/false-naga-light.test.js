import { describe, expect, it } from 'vitest';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { robbedShare } from '../../../src/sim/bosses/false-naga-light.js';
import { runTicks } from '../../support/test-game.js';
import { atTheIsland, itIsUp } from '../../support/false-naga-game.js';

const LATER = 28;

function sharesWhile(game, isOn, later = 0) {
  const shares = [];
  while (isOn()) {
    shares.push(robbedShare(game, later));
    runTicks(game, 1);
  }

  return shares;
}

const steps = (shares) => [...new Set(shares)];
const upTo = (count) => Array.from({ length: count + 1 }, (_, step) => step / count);

describe('the gold the False Naga robs the island of', () => {
  it('is all there before it comes, and where another boss fights', () => {
    expect(robbedShare(null)).toBe(0);
    expect(robbedShare({ boss: null })).toBe(0);
    expect(robbedShare({ boss: { def: { id: 'queen' } } })).toBe(0);
  });

  it('goes in hard steps as the long shape swims in, and is gone before it stands up', () => {
    const { game, boss } = atTheIsland();
    const shares = sharesWhile(game, () => boss.surfacing > 130);

    expect(shares[0]).toBe(0);
    expect(steps(shares)).toEqual(upTo(8));
  });

  it('is gone for as long as it fights, breaks and slides under', () => {
    const { game, boss } = itIsUp();
    expect(robbedShare(game)).toBe(1);

    knockOut(game, boss, 1);
    const shares = sharesWhile(game, () => boss.yielding.phase !== 'falseNagaFrees');
    expect(steps(shares)).toEqual([1]);
  });

  it('comes back with the freed water, and the sky after the lake', () => {
    const { game, boss } = itIsUp();
    knockOut(game, boss, 1);
    sharesWhile(game, () => boss.yielding.phase !== 'falseNagaFrees');
    const lake = [];
    const sky = [];
    while (boss.yielding.phase !== 'rest') {
      lake.push(robbedShare(game));
      sky.push(robbedShare(game, LATER));
      runTicks(game, 1);
    }

    expect(steps(lake)).toEqual(upTo(8).reverse());
    expect(steps(sky)).toEqual(upTo(8).reverse());
    expect(sky.indexOf(0) - lake.indexOf(0)).toBe(LATER);
    expect(robbedShare(game)).toBe(0);
  });
});
