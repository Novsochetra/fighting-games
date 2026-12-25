import { describe, expect, it } from 'vitest';
import { isSoftPicture } from '../../../src/view/soft-picture.js';

describe('a picture with no hard edges', () => {
  it('is the map, and the gas before the planets', () => {
    expect(isSoftPicture({ mode: 'map', time: 5000 })).toBe(true);
    expect(isSoftPicture({ mode: 'cosmic', time: 400 })).toBe(true);
  });

  it('is not one with planets, a ship or ground in it', () => {
    expect(isSoftPicture({ mode: 'cosmic', time: 960 })).toBe(false);
    expect(isSoftPicture({ mode: 'orbit', time: 400 })).toBe(false);
    expect(isSoftPicture({ mode: 'ground', time: 4000 })).toBe(false);
  });
});
