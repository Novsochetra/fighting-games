import { describe, expect, it } from 'vitest';
import { BALAHA } from '../../../../src/data/gallop-run.js';
import { GALLOP_HORSE_SPRITES } from '../../../../src/data/gallop-horse-sprites.js';
import { HORSE_POSES } from '../../../../src/render/scene/gallop/horse-poses.js';
import { idle } from '../../../../src/sim/gallop/poses.js';

const { every, paws, stroke } = BALAHA.waits;
const waits = Array.from({ length: every }, (_, clock) => idle({ clock }));

describe('Balaha while he waits', () => {
  it('breathes, and paws the water with a stroke at a time', () => {
    const pawing = waits.slice(-paws);

    expect(new Set(waits.slice(0, -paws))).toEqual(new Set(['stand', 'breathe']));
    expect(pawing.filter((pose) => pose === 'lower')).toHaveLength(paws / 2);
    expect(pawing.slice(0, stroke * 2)).toEqual([
      ...Array(stroke).fill('lower'),
      ...Array(stroke).fill('stand'),
    ]);
  });

  it('does it in drawings his sheets have', () => {
    const { npHorsePoses, npHorsePosesMirror } = GALLOP_HORSE_SPRITES;
    const frames = Object.values(HORSE_POSES);

    waits.forEach((pose) => expect(HORSE_POSES).toHaveProperty(pose));
    expect(frames).toEqual(frames.map((_, i) => i));
    expect(npHorsePoses.frames).toBe(frames.length);
    expect(npHorsePosesMirror.frames).toBe(frames.length);
  });
});
