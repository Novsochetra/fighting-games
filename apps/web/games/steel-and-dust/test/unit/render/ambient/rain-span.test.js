import { describe, expect, it } from 'vitest';
import { drawRainSpan } from '../../../../src/render/scene/ambient/rain-span.js';

function recordingPainter() {
  const calls = [];
  const context = {
    save: () => calls.push('save'),
    restore: () => calls.push('restore'),
    beginPath: () => {},
    rect: (...args) => calls.push(['clip', ...args]),
    clip: () => {},
  };
  const painter = {
    context,
    use: () => painter,
    alpha: () => painter,
    rect: (...args) => calls.push(['drop', ...args]),
  };

  return { painter, calls };
}

const effect = { from: 100, to: 300, count: 20, speed: 3, length: 10, drift: 1 };
const colors = { rain: '#c8d8dc' };

describe('rain over one stretch of its zone', () => {
  it('clips the rain to the columns of its stretch on screen', () => {
    const { painter, calls } = recordingPainter();
    drawRainSpan(painter, { effect, tick: 40, cameraX: 50, colors });

    expect(calls[0]).toBe('save');
    expect(calls[1]).toEqual(['clip', 50, 0, 200, 216]);
    expect(calls.some((call) => call[0] === 'drop')).toBe(true);
    expect(calls.at(-1)).toBe('restore');
  });

  it('draws nothing while its stretch is off the screen', () => {
    const { painter, calls } = recordingPainter();
    drawRainSpan(painter, { effect, tick: 40, cameraX: 400, colors });

    expect(calls).toEqual([]);
  });
});
