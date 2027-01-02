import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import { crackFrame, drawFloorCracks } from '../../../../src/render/fx/prism-hunter-cracks.js';

const LAST = FX_SPRITES.hunterCrack.frames - 1;

function cracksOf(mark) {
  const places = [];
  const context = {
    ...{ save() {}, restore() {}, scale() {}, drawImage() {} },
    translate: (x) => places.push(x),
  };
  const sheets = { ready: { hunterCrack: true }, images: { hunterCrack: {} } };
  drawFloorCracks({ context }, sheets, { floor: 184, tick: 0, share: 1, ...mark });

  return places;
}

describe('the floor that cracks before a blow', () => {
  it('opens more and more, and flickers at the end', () => {
    expect(crackFrame(0, 0)).toBe(0);
    expect(crackFrame(0.5, 0)).toBe(3);
    expect(new Set([0, 3, 6, 9].map((tick) => crackFrame(1, tick)))).toEqual(
      new Set([LAST, LAST - 1]),
    );
  });

  it('has one crack in the middle of a narrow mark', () => {
    expect(cracksOf({ from: 100, to: 118 })).toEqual([109]);
  });

  it('keeps each crack in its place on the road as the mark moves', () => {
    const before = cracksOf({ from: 100, to: 168 });
    const after = cracksOf({ from: 104, to: 172 });
    expect(after.filter((x) => before.includes(x)).length).toBeGreaterThanOrEqual(2);
  });

  it('runs out from him as the blow comes nearer', () => {
    const early = cracksOf({ from: 100, to: 200, share: 0.2, way: 1 });
    const late = cracksOf({ from: 100, to: 200, share: 1, way: 1 });
    expect(early.length).toBeLessThan(late.length);
    expect(Math.max(...early)).toBeLessThan(150);
  });
});
