import { describe, expect, it } from 'vitest';
import { floodShift } from '../../../../src/render/scene/layer-float.js';
import { standingFlood } from '../../../support/flood-game.js';

const boat = { floods: { rows: [192, 152], by: -4 } };
const gameAt = (rise) => ({ terrain: { floods: [standingFlood(rise)] } });

describe('a layer that goes with the flood', () => {
  it('lies as it is painted while the water is low', () => {
    expect(floodShift(boat, gameAt(-8), 0)).toBeCloseTo(0);
    expect(floodShift(boat, gameAt(-16), 0)).toBeCloseTo(0);
  });

  it('is carried its whole way, and no farther, once the flood stands high', () => {
    expect(floodShift(boat, gameAt(12), 0)).toBe(-2);
    expect(floodShift(boat, gameAt(32), 0)).toBe(-4);
    expect(floodShift(boat, gameAt(40), 0)).toBe(-4);
  });

  it('stays put where it asks for nothing, or its zone has no flood', () => {
    expect(floodShift({}, gameAt(32), 0)).toBe(0);
    expect(floodShift(boat, { terrain: {} }, 0)).toBe(0);
    expect(floodShift(boat, undefined, 0)).toBe(0);
  });
});
