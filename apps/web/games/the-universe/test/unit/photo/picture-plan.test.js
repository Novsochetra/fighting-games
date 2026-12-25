import { describe, expect, it } from 'vitest';
import { frameIn, planPicture } from '../../../src/photo/picture-plan.js';

const DESK = { w: 1600, h: 1000 };
const PHONE = { w: 390, h: 844 };
const plan = (changes) =>
  planPicture({ screen: DESK, shape: 'wide', size: '4k', longestSide: 16384, ...changes });

describe('the frame of a photo on the screen', () => {
  it('is as big as its shape can be there', () => {
    expect(frameIn(DESK, 'screen')).toEqual(DESK);
    expect(frameIn(DESK, 'wide')).toEqual({ w: 1600, h: 900 });
    expect(frameIn(DESK, 'square')).toEqual({ w: 1000, h: 1000 });
    expect(frameIn(PHONE, 'square')).toEqual({ w: 390, h: 390 });
  });
});

describe('the plan of a picture', () => {
  it('has the size its name promises', () => {
    expect(plan()).toMatchObject({ width: 3840, height: 2160 });
    expect(plan({ size: '8k' })).toMatchObject({ width: 7680, height: 4320 });
    expect(plan({ size: 'hd', shape: 'tall' })).toMatchObject({ width: 1080, height: 1920 });
  });

  it('shows what the frame shows, however high the screen is', () => {
    expect(plan().crop).toBeCloseTo(1000 / 900);
    expect(plan({ shape: 'tall' }).crop).toBe(1);
    expect(plan({ screen: PHONE, shape: 'square' }).crop).toBeCloseTo(844 / 390);
  });

  it('is never wider or higher than the graphics chip can draw, and keeps its shape', () => {
    const { width, height } = plan({ size: '8k', longestSide: 4096 });

    expect(width).toBe(4096);
    expect(width / height).toBeCloseTo(16 / 9, 2);
  });

  it('smooths edges less as the picture grows, and less on a phone', () => {
    expect(plan().smoothing).toBe(4);
    expect(plan({ size: '8k' }).smoothing).toBe(0);
    expect(plan({ isPhone: true }).smoothing).toBe(0);
    expect(plan({ isPhone: true, size: 'hd' }).smoothing).toBe(4);
  });
});
