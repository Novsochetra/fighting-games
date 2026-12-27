import { describe, expect, it } from 'vitest';
import { copyFrame, isFresh } from '../../../src/render/fx/light-copies.js';

const copy = { sprite: ['slash2', 3], swungAt: null, time: 60 };

describe('a copy in light', () => {
  it('holds the follow-through of its cut, then swings the cut itself when called on', () => {
    expect(copyFrame(copy)).toEqual(['slash2', 4]);
    expect(copyFrame({ ...copy, swungAt: 40 })).toEqual(['slash2', 3]);
  });

  it('burns fresh as it is left and as it swings, and cools between', () => {
    expect(isFresh({ ...copy, time: 2 })).toBe(true);
    expect(isFresh(copy)).toBe(false);
    expect(isFresh({ ...copy, swungAt: 60 })).toBe(true);
  });
});
