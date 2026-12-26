import { describe, expect, it } from 'vitest';
import { heroDim, isPitchDark, nightOf } from '../../../../src/render/fighters/world-dims.js';
import { LAND_AT, WAVE_AT } from '../../../../src/sim/ultimates/crew-timing.js';

function loosing(hero, { ultFreeze = 0, stateTime = 0, state = 'ult' } = {}) {
  const player = { state, stateTime };

  return { ultFreeze, settings: { hero }, player, fighters: [player] };
}

describe('the dark an ultimate lays over the world', () => {
  it("is pitch black for Break Spin's face and his landing, and half dark between them", () => {
    expect(isPitchDark(loosing('breakspin', { ultFreeze: 20 }))).toBe(true);
    expect(isPitchDark(loosing('breakspin', { stateTime: LAND_AT }))).toBe(true);
    expect(isPitchDark(loosing('breakspin', { stateTime: WAVE_AT }))).toBe(false);
  });

  it('never goes pitch black for a hero with no night of their own, or with no ultimate loose', () => {
    const moss = loosing('moss', { ultFreeze: 20 });
    expect(nightOf(moss, moss.player)).toBeNull();
    expect(heroDim(moss, moss.player).alpha).toBe(0.6);
    expect(isPitchDark(moss)).toBe(false);
    expect(isPitchDark(loosing('breakspin', { state: 'idle' }))).toBe(false);
  });
});
