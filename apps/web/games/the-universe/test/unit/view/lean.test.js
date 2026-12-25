import { describe, expect, it, vi } from 'vitest';
import { leanBeside, leanCamera, leanCloser } from '../../../src/view/lean.js';

const STRAIGHT = { x: 0, y: 0 };

describe('the lean of the view beside a sheet', () => {
  it('is up on an upright phone, aside on a sideways one, and none on a computer', () => {
    expect(leanBeside({ isCovered: true, screen: { w: 390, h: 844 } }).y).toBeGreaterThan(0);
    expect(leanBeside({ isCovered: true, screen: { w: 844, h: 390 } }).x).toBeGreaterThan(0);
    expect(leanBeside({ isCovered: true, screen: { w: 1440, h: 860 } })).toEqual(STRAIGHT);
    expect(leanBeside({ isCovered: false, screen: { w: 390, h: 844 } })).toEqual(STRAIGHT);
  });

  it('eases to where it is wanted, and rests there', () => {
    const want = { x: 0, y: 0.2 };
    const first = leanCloser(STRAIGHT, want, 0.05);
    let lean = first;
    for (let i = 0; i < 60; i++) {
      lean = leanCloser(lean, want, 0.05);
    }

    expect(first.y).toBeGreaterThan(0);
    expect(first.y).toBeLessThan(0.2);
    expect(lean).toBe(want);
  });

  it('moves the camera only while it leans', () => {
    const camera = { view: { enabled: true }, setViewOffset: vi.fn(), clearViewOffset: vi.fn() };
    leanCamera(camera, { x: 0, y: 0.2 }, { w: 400, h: 800 });
    expect(camera.setViewOffset).toHaveBeenCalledWith(400, 800, 0, 160, 400, 800);

    leanCamera(camera, STRAIGHT, { w: 400, h: 800 });
    expect(camera.clearViewOffset).toHaveBeenCalledOnce();
  });
});
