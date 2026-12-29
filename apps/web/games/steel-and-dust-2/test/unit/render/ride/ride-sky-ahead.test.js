import { describe, expect, it } from 'vitest';
import { drawRideShow } from '../../../../src/render/ride/ride-show.js';
import { opensAhead, skyAheadRow } from '../../../../src/render/ride/ride-sky-ahead.js';
import { rowOnScreen } from '../../../../src/render/ride/ride-lurkers.js';
import { rideCanvas } from '../../../support/ride-canvas.js';

const TRAVEL = 1256;

describe('the sky a lift comes up under', () => {
  it('stands still behind the shaft, but for its share of the way left', () => {
    const art = { skyAhead: 0.12 };

    expect(skyAheadRow(art, { scroll: TRAVEL - 100, travel: TRAVEL })).toBe(-12);
    expect(skyAheadRow(art, { scroll: TRAVEL, travel: TRAVEL })).toBeCloseTo(0);
  });

  it('is not drawn before the last screen of the way, nor on a ride that asks for none', () => {
    expect(skyAheadRow({ skyAhead: 0.12 }, { scroll: 400, travel: TRAVEL })).toBeNull();
    expect(skyAheadRow({}, { scroll: TRAVEL, travel: TRAVEL })).toBeNull();
    expect(opensAhead(null)).toBe(false);
  });
});

describe('the ledges raiders wait on', () => {
  it('come down the screen on a lift going up and climb it on one going down', () => {
    const shaftHeight = 1000;

    expect(rowOnScreen(700, { scroll: 420, shaftHeight, direction: 1 })).toBe(120);
    expect(rowOnScreen(300, { scroll: 420, shaftHeight, direction: -1 })).toBe(96);
  });
});

describe('a ride with no show', () => {
  it('has nothing played round it', () => {
    const { painter, drawn } = rideCanvas();
    for (const art of [null, {}, { show: { kind: 'unknown' } }]) {
      drawRideShow(painter, { art, scene: {}, ride: {}, layout: {}, plane: 'near' });
    }

    expect(drawn).toEqual([]);
  });
});
