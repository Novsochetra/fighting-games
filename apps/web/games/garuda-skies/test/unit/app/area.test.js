import { describe, expect, it } from 'vitest';
import { areaOf } from '../../../src/app/area.js';

const SCREEN = { ratio: 3, dot: 4, isPhone: true, safe: { left: 0, top: 0, right: 0, bottom: 0 } };
const UPRIGHT = { ...SCREEN, wide: 1206, tall: 1980 };

describe('where the cards may stand', () => {
  it('knows a phone held upright, and how much of it the thumbs cover', () => {
    expect(areaOf(UPRIGHT)).toMatchObject({ isUpright: true, thumbs: 134, width: 273 });
    expect(areaOf({ ...SCREEN, wide: 1980, tall: 1206 })).toMatchObject({
      isUpright: false,
      thumbs: 0,
    });
  });

  it('holds a tall window of a computer for no phone', () => {
    expect(areaOf({ ...UPRIGHT, isPhone: false })).toMatchObject({ isUpright: false, thumbs: 0 });
  });

  it('keeps clear of the notch and the home bar', () => {
    const area = areaOf({ ...UPRIGHT, safe: { left: 0, top: 60, right: 0, bottom: 34 } });

    expect(area.top).toBe(areaOf(UPRIGHT).top + 45);
    expect(area.bottom).toBe(areaOf(UPRIGHT).bottom - 26);
    expect(area.thumbs).toBe(159);
  });
});
