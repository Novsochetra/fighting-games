import { describe, expect, it } from 'vitest';
import { archOf } from '../../../src/data/missions/hollow-shapes.js';

describe('the hollows of an arch', () => {
  it('rise from both ends to the crown, blocks at one height as one hollow', () => {
    expect(archOf(100, 244, { spring: 0, crown: 48 })).toEqual([
      [100, 116, 0],
      [116, 132, 32],
      [132, 148, 40],
      [148, 196, 48],
      [196, 212, 40],
      [212, 228, 32],
      [228, 244, 0],
    ]);
  });

  it('close on a floor of their own if they have one', () => {
    expect(archOf(0, 64, { spring: 16, crown: 40, floor: 0 })).toEqual([
      [0, 16, 16, 0],
      [16, 48, 40, 0],
      [48, 64, 16, 0],
    ]);
  });
});
