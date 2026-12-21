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

function clockAt(start) {
  const calls = [];
  let now = start;
  const win = { requestAnimationFrame: (callback) => callback(now) };
  const time = createTimeControl(win, {
    steer: () => calls.push('steer'),
    onFrame: () => calls.push('frame'),
  });
  const frame = (at) => {
    now = at;
    win.requestAnimationFrame((shown) => calls.push(shown));
  };

  // the first frame only sets the clock, so no game time moves in it
  frame(start);
  calls.length = 0;

  return { calls, frame, time };
}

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
    const { calls, frame } = clockAt(2000);

    frame(2010);

    expect(calls).toEqual(['steer', 'frame', 2010]);
  });

  it('steers no frame of a paused tour but the one a step moves', () => {
    const { calls, frame, time } = clockAt(2000);
    time.paused = true;

    frame(2010);
    expect(calls).toEqual(['frame', 2000]);

    time.steps = 1;
    frame(2020);
    expect(calls.slice(2)).toEqual(['steer', 'frame', 2000 + TICK_MS]);
  });
});
