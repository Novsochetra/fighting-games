import { describe, expect, it } from 'vitest';
import {
  borderRects,
  cappedBorderRects,
  roundCorners,
} from '../../../../src/render/tiles/block-border.js';

const ALL_OPEN = { top: true, bottom: true, left: true, right: true };
const NONE_OPEN = { top: false, bottom: false, left: false, right: false };
const rect = (x, y, width, height) => ({ x, y, width, height });
const rects = (open) => borderRects({ x: 0, y: 0, open }).map((values) => rect(...values));

describe('the border of a cell of wall', () => {
  it('is nothing where the wall goes on', () => {
    expect(rects(NONE_OPEN)).toEqual([]);
  });

  it('lines a top or left side on the cell’s own first row or column', () => {
    expect(rects({ ...NONE_OPEN, top: true })).toEqual([rect(0, 0, 8, 1)]);
    expect(rects({ ...NONE_OPEN, left: true })).toContainEqual(rect(0, 0, 1, 8));
  });

  it('lines a bottom or right side on the first row or column past it', () => {
    expect(rects({ ...NONE_OPEN, bottom: true })).toEqual([rect(0, 8, 8, 1)]);
    expect(rects({ ...NONE_OPEN, right: true })).toContainEqual(rect(8, 0, 1, 8));
  });

  it('cuts back the corners of a brick a left or right side cuts through', () => {
    expect(rects({ ...NONE_OPEN, left: true })).toEqual([
      rect(0, 0, 1, 8),
      rect(1, 1, 1, 1),
      rect(1, 7, 1, 1),
    ]);
  });

  it('steps in a pixel at every corner turned outward, so a lone cell is round', () => {
    expect(roundCorners(ALL_OPEN)).toEqual({ topLeft: true, topRight: true, bottomLeft: true });
    expect(rects(ALL_OPEN).slice(0, 4)).toEqual([
      rect(1, 0, 7, 1),
      rect(1, 8, 7, 1),
      rect(0, 1, 1, 7),
      rect(8, 1, 1, 7),
    ]);
  });
});

describe('the border of a capped cell', () => {
  const capped = (open) =>
    cappedBorderRects({ x: 0, y: 0, open: { ...NONE_OPEN, top: true, ...open } }).map((values) =>
      rect(...values),
    );

  it('is only a ledge’s underside, as the cap paints its own top and ends', () => {
    expect(capped({ left: true, right: true })).toEqual([]);
    expect(capped({ bottom: true })).toEqual([rect(0, 8, 8, 1)]);
  });

  it('steps in a pixel under a rounded left end', () => {
    expect(capped({ bottom: true, left: true })).toEqual([rect(1, 8, 7, 1)]);
  });
});
