import { describe, expect, it } from 'vitest';
import {
  bankOf,
  isAtBank,
  isFledFrom,
  landingRow,
  spotBefore,
  stonesOf,
} from '../../../src/sim/bosses/false-naga-bank.js';
import { pavingOf } from '../../../src/sim/bosses/false-naga-places.js';
import { PLACE, across, itIsUp } from '../../support/false-naga-game.js';

const PAVING = 136;
const BANK = 152;

describe('the bank before the gate', () => {
  it('begins at the step in the water, and lies lower than the paving', () => {
    const { game } = itIsUp();

    expect(bankOf(game)).toEqual({
      left: across(264),
      right: across(384),
      step: across(240),
      row: BANK,
    });
    expect([239, 241, 330].map((offset) => isAtBank(game, across(offset)))).toEqual([
      false,
      true,
      true,
    ]);
  });

  it('is what the False Naga has before it only out of the open pool, and facing it', () => {
    const { game, boss } = itIsUp({ at: 'right', hero: 310 });

    expect(isFledFrom(game, boss)).toBe(true);
    expect(stonesOf(game, boss).row).toBe(BANK);
    expect(spotBefore(game, boss)).toBeGreaterThan(PLACE.right);
    boss.facing = -1;
    expect(stonesOf(game, boss)).toEqual(pavingOf(game));
    expect(spotBefore(game, boss)).toBe(PLACE.right);
    Object.assign(boss, { x: PLACE.middle, facing: 1 });
    expect(stonesOf(game, boss).row).toBe(PAVING);
  });

  it('takes what falls on it on its stones, and what falls on the step on the water over it', () => {
    const { game } = itIsUp();

    expect(landingRow(game, across(310))).toBe(BANK);
    expect(landingRow(game, across(100))).toBe(PAVING);
    expect(landingRow(game, across(256))).toBeLessThan(168);
  });
});
