import { describe, expect, it } from 'vitest';
import { DASH_TICKS } from '../../../src/config.js';
import { burstFrame } from '../../../src/sim/fighters/burst-dash.js';

const [PUSH, LOW, STRIDE, SKID] = [0, 1, 2, 3];

function framesOf(dash, direction) {
  const frames = Array.from({ length: DASH_TICKS }, (_, stateTime) =>
    burstFrame({ stateTime, airborne: false, facing: 1, ...dash }, direction),
  );

  return [...new Set(frames)];
}

describe("the frames of Break Spin's dash", () => {
  it('push off, shoot ahead low, stride and skid to a stop', () => {
    expect(framesOf({}, 0)).toEqual([PUSH, LOW, STRIDE, SKID]);
  });

  it('leave out the skid while his way is held, as he runs on', () => {
    expect(framesOf({}, 1)).toEqual([PUSH, LOW, STRIDE]);
    expect(framesOf({ facing: -1 }, -1)).toEqual([PUSH, LOW, STRIDE]);
  });

  it('touch no ground in the air', () => {
    expect(framesOf({ airborne: true }, 0)).toEqual([LOW, STRIDE]);
  });
});
