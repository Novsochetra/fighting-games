import { describe, expect, it } from 'vitest';
import { isInClearing } from '../../../src/view/flora.js';

const clearing = { at: { x: 0, y: 1602.7, z: 0 }, reach: 17 };
const beside = (far) => ({ x: far / 1600, y: 1, z: 0, rad: 1600 });

describe('the clearing for the ship', () => {
  it('holds what is within its reach, and nothing further off', () => {
    expect(isInClearing(clearing, beside(10))).toBe(true);
    expect(isInClearing(clearing, beside(20))).toBe(false);
  });
});
