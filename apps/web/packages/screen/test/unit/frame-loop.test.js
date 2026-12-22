import { describe, expect, it, vi } from 'vitest';
import { startLoop } from '../../src/frame-loop.js';

function looping(step, longestFrameMs = 100) {
  const asked = [];
  const window = { requestAnimationFrame: (frame) => asked.push(frame) };

  startLoop(window, step, { longestFrameMs });

  return { asked, tick: (now) => asked.shift()(now) };
}

describe('the frame loop', () => {
  it('steps each frame by the time since the last, and the first by none', () => {
    const step = vi.fn();
    const { tick } = looping(step);

    tick(1000);
    tick(1016);
    tick(1049);

    expect(step.mock.calls).toEqual([[0], [16], [33]]);
  });

  it.each([100, 1000])('cuts a longer frame down to %i ms', (longestFrameMs) => {
    const step = vi.fn();
    const { tick } = looping(step, longestFrameMs);

    tick(0);
    tick(5000);

    expect(step).toHaveBeenLastCalledWith(longestFrameMs);
  });

  it('goes on after a frame that throws', () => {
    const step = vi.fn().mockImplementationOnce(() => {
      throw new Error('a bad frame');
    });
    const { asked, tick } = looping(step);

    expect(() => tick(0)).toThrow('a bad frame');
    expect(asked).toHaveLength(1);

    tick(16);

    expect(step).toHaveBeenLastCalledWith(16);
  });
});
