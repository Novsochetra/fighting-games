import { describe, expect, it } from 'vitest';

import { TICK_MS } from '../../../../src/config.js';
import { advanceTime, createTimeControl } from '../../../../dev/tour/src/time-control.js';

const freshTime = (changes = {}) => ({
  speed: 1,
  paused: false,
  steps: 0,
  lastReal: null,
  virtual: null,
  ...changes,
});

describe('the tour clock', () => {
  it('starts at the first frame and then keeps pace with it', () => {
    const time = freshTime();
    advanceTime(time, 1000);
    advanceTime(time, 1016);

    expect(time.virtual).toBe(1016);
  });

  it('runs faster at a higher speed', () => {
    const time = freshTime({ speed: 3 });
    advanceTime(time, 1000);
    advanceTime(time, 1016);

    expect(time.virtual).toBe(1048);
  });

  it('stands still while paused, and a step moves it one tick', () => {
    const time = freshTime();
    advanceTime(time, 1000);
    time.paused = true;
    advanceTime(time, 1500);
    expect(time.virtual).toBe(1000);

    time.steps = 1;
    advanceTime(time, 1516);
    expect(time.virtual).toBe(1000 + TICK_MS);
    expect(time.steps).toBe(0);
  });

  it('gives a long stall no more than a tenth of a second', () => {
    const time = freshTime({ speed: 2 });
    advanceTime(time, 1000);
    advanceTime(time, 5000);

    expect(time.virtual).toBe(1200);
  });

  it('feeds the game the tour time and steers before each frame', () => {
    const calls = [];
    const win = { requestAnimationFrame: (callback) => callback(2000) };
    const time = createTimeControl(win, () => calls.push('steer'));
    time.paused = true;

    win.requestAnimationFrame((now) => calls.push(now));

    expect(calls).toEqual(['steer', 2000]);
  });
});
