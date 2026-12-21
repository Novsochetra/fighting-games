import { describe, expect, it } from 'vitest';

import { areaBetween } from '../../../../../dev/tour/src/notes/note-area.js';

describe('the box of a note', () => {
  it('is the same whichever corner it was dragged from', () => {
    const box = { left: 20, top: 30, width: 60, height: 40 };

    expect(areaBetween({ x: 20, y: 30 }, { x: 80, y: 70 })).toEqual(box);
    expect(areaBetween({ x: 80, y: 70 }, { x: 20, y: 30 })).toEqual(box);
  });

  it('stays in the view when the pointer leaves it', () => {
    expect(areaBetween({ x: 300, y: 200 }, { x: 900, y: 900 })).toEqual({
      left: 300,
      top: 200,
      width: 84,
      height: 16,
    });
  });

  it('marks a spot around a click', () => {
    expect(areaBetween({ x: 100, y: 100 }, { x: 100, y: 101 })).toEqual({
      left: 88,
      top: 88,
      width: 24,
      height: 24,
    });
  });
});
