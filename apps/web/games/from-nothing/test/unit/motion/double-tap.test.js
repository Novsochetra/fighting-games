import { expect, it } from 'vitest';
import { createDoubleTap } from '../../../src/motion/double-tap.js';

it('sees two quick taps, not two slow ones, and needs two more for the next', () => {
  let time = 0;
  const tapAt = createDoubleTap(() => time);
  const tap = (seconds) => {
    time = seconds;

    return tapAt();
  };

  expect([tap(1), tap(1.2), tap(1.3), tap(5), tap(6)]).toEqual([false, true, false, false, false]);
});
