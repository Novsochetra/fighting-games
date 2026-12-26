import { describe, expect, it } from 'vitest';
import { liftedOff } from '../../../../src/render/ride/lifted-off.js';

const EXIT = { liftsOff: true };
const HOIST = 3;
const over = (liftOff, zoneIndex = HOIST + 1) => liftedOff({ zoneIndex, liftOff }, EXIT, HOIST);

describe('a cradle that is hoisted up again behind the heroes', () => {
  it('stands where it waits for them and where it set them down', () => {
    expect(over(undefined, HOIST)).toBe(0);
    expect(over(undefined)).toBe(0);
    expect(over(0)).toBe(0);
  });

  it('gathers way slowly, never sinks and is out of the picture within three seconds', () => {
    const rows = Array.from({ length: 180 }, (_, tick) => over(tick));
    const steps = rows.slice(1).map((row, i) => row - rows[i]);

    expect(Math.max(...rows.slice(0, 30))).toBeLessThan(6);
    expect(Math.min(...steps)).toBeGreaterThanOrEqual(0);
    expect(Math.max(...steps)).toBeLessThanOrEqual(2);
    expect(rows.at(-1)).toBeGreaterThan(216);
  });

  it('has gone for good a zone further on', () => {
    expect(over(12, HOIST + 2)).toBe(Infinity);
  });

  it('never moves a lift that does not ask for it', () => {
    expect(liftedOff({ zoneIndex: HOIST + 2, liftOff: 90 }, {}, HOIST)).toBe(0);
  });
});
