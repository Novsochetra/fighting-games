import { describe, expect, it } from 'vitest';
import { indexOfSlot, slotOf } from '../../../src/data/missions/slots.js';

describe("a mission's slot", () => {
  it('is its index before the mission taken out, and one further on behind it', () => {
    expect([0, 18, 19, 26].map(slotOf)).toEqual([0, 18, 20, 27]);
  });

  it('leads back to its index', () => {
    const indexes = Array.from({ length: 27 }, (_, index) => index);

    expect(indexes.map((index) => indexOfSlot(slotOf(index)))).toEqual(indexes);
  });

  it('leads nowhere where the mission was taken out', () => {
    expect(indexOfSlot(19)).toBeNull();
  });
});
