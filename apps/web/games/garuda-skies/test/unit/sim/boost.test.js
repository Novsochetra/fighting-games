import { describe, expect, it } from 'vitest';
import { burnBoost } from '../../../src/sim/boost.js';
import { STEP, seatAt } from '../../support/pilots.js';

function hold(seat, wanted, seconds) {
  let litFor = 0;
  for (let i = 0; i < Math.round(seconds / STEP); i++) {
    litFor += burnBoost(seat, wanted, STEP) ? STEP : 0;
  }

  return litFor;
}

describe('the afterburner’s tank', () => {
  it('lasts as long as the aircraft says, then goes out', () => {
    const seat = seatAt(1);
    const litFor = hold(seat, true, seat.aircraft.fight.boost + 0.2);

    expect(litFor).toBeCloseTo(seat.aircraft.fight.boost, 1);
    expect([seat.boost < 0.05, seat.boostSpent]).toEqual([true, true]);
  });

  it('will not light again from a dry tank until it has refilled a little', () => {
    const seat = seatAt(1);
    hold(seat, true, seat.aircraft.fight.boost + 0.1);
    hold(seat, false, 0.5);
    expect(burnBoost(seat, true, STEP)).toBe(false);
    hold(seat, false, 1.5);
    expect(burnBoost(seat, true, STEP)).toBe(true);
  });

  it('refills to full and no further while it is off', () => {
    const seat = seatAt(1);
    hold(seat, true, 2);
    hold(seat, false, 30);

    expect(seat.boost).toBe(1);
  });
});
