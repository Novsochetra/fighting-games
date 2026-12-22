import { describe, expect, it } from 'vitest';
import { drawOnWall, scarOf, seamOf } from '../../../../src/render/scene/loose-lump.js';

const NAMES = { seam: 'crack', scar: 'notch' };

describe('a lump loose in a wall of its own bricks', () => {
  it('shows only the crack round it until it drops, and then the notch it left', () => {
    for (const state of ['hanging', 'warning']) {
      expect(seamOf({ state }, NAMES)).toBe('crack');
      expect(scarOf({ state }, NAMES)).toBeNull();
    }

    for (const state of ['falling', 'gone']) {
      expect(seamOf({ state }, NAMES)).toBeNull();
      expect(scarOf({ state }, NAMES)).toBe('notch');
    }
  });

  it('is not a block a prop or a root holds, nor one of a road with no such pictures', () => {
    expect(seamOf({ state: 'hanging', propped: true }, NAMES)).toBeNull();
    expect(scarOf({ state: 'landed', stays: true }, NAMES)).toBeNull();
    expect(seamOf({ state: 'hanging' }, {})).toBeNull();
  });

  it('is laid with its foot on the wall it hangs in', () => {
    const drawn = [];
    const context = { drawImage: (...laid) => drawn.push(laid.slice(1)) };
    drawOnWall(context, { width: 30, height: 22 }, { block: { x: 672, ceiling: 128 }, shake: 1 });
    drawOnWall(context, null, { block: { x: 672, ceiling: 128 } });

    expect(drawn).toEqual([[658, 106]]);
  });
});
