import { describe, expect, it } from 'vitest';
import { createClock, ticksDue } from '../../../src/boot/frame-clock.js';

describe('the ticks each frame owes', () => {
  it('runs one tick for each tick of time passed, carrying what is left over', () => {
    const clock = createClock(0);

    expect(ticksDue(clock, 10, 10)).toBe(1);
    expect(ticksDue(clock, 15, 10)).toBe(0);
    expect(ticksDue(clock, 30, 10)).toBe(2);
  });

  it('catches up at most five ticks after a long stall', () => {
    const clock = createClock(0);

    expect(ticksDue(clock, 5000, 10)).toBe(5);
    expect(ticksDue(clock, 5010, 10)).toBe(1);
  });
});
