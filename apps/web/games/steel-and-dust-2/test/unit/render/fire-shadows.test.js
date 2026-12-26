import { describe, expect, it } from 'vitest';
import { shadowAlpha, shadowFrame } from '../../../src/render/fx/fire-shadows.js';
import { HOLD_TICKS, RUN_IN_TICKS, runInLeft } from '../../../src/sim/summons/fire-shadows.js';

const strikeAt = 20;

describe('a fire shadow', () => {
  it('is out of sight until it runs in, solid on its blow and gone when it burns out', () => {
    expect(shadowAlpha({ time: strikeAt - RUN_IN_TICKS - 1, strikeAt })).toBe(0);
    expect(shadowAlpha({ time: strikeAt, strikeAt })).toBeGreaterThan(0.9);
    expect(shadowAlpha({ time: strikeAt + HOLD_TICKS, strikeAt })).toBe(0);
  });

  it('winds up as it comes and holds the strike it lands', () => {
    const sprite = ['side_kick', 2];
    expect(shadowFrame({ time: 15, strikeAt, sprite })).toEqual(['side_kick', 1]);
    expect(shadowFrame({ time: strikeAt, strikeAt, sprite })).toEqual(['side_kick', 2]);
  });

  it('closes in on its blow and stands on it from the strike on', () => {
    const left = [13, 16, 20, 24].map((time) => runInLeft({ time, strikeAt }));
    expect(left).toEqual([...left].sort((near, far) => far - near));
    expect(left.slice(2)).toEqual([0, 0]);
  });
});
