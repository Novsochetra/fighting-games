import { describe, expect, it } from 'vitest';
import { Slots } from '../../../../src/land/patch/slots.js';

describe('the slots of the land patches', () => {
  it('give a patch the same slot every time', () => {
    const slots = new Slots(4);
    const first = slots.take(11);
    expect(first.isNew).toBe(true);
    expect(slots.take(11)).toEqual({ slot: first.slot, isNew: false });
  });

  it('never give one slot to two patches', () => {
    const slots = new Slots(4);
    const given = [1, 2, 3, 4].map((key) => slots.take(key).slot);
    expect(new Set(given).size).toBe(4);
  });

  it('take the one unused for longest when all are full', () => {
    const slots = new Slots(2);
    slots.take(1);
    const second = slots.take(2);
    slots.nextFrame();
    slots.take(1);
    expect(slots.take(3)).toEqual({ slot: second.slot, isNew: true });
  });

  it('never take one that is still to be drawn in this frame', () => {
    const slots = new Slots(2);
    slots.take(1);
    slots.take(2);
    expect(slots.take(3)).toBeNull();
  });

  it('are all new again once forgotten', () => {
    const slots = new Slots(2);
    slots.take(1);
    slots.forget();
    expect(slots.take(1).isNew).toBe(true);
  });
});
