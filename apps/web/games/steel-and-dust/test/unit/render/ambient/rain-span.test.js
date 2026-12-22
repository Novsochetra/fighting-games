import { describe, expect, it } from 'vitest';
import { drawRainSpan, spanShare } from '../../../../src/render/scene/ambient/rain-span.js';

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

  it('cuts what stands under a roof out of its clip, wound the other way', () => {
    const { painter, calls } = recordingPainter();
    const sheltered = { ...effect, shelters: [[150, 200, 120, 170]] };
    drawRainSpan(painter, { effect: sheltered, tick: 40, cameraX: 50, colors });

    expect(calls[2]).toEqual(['clip', 150, 120, -50, 50]);
  });

  it('cuts out only the part of a roof inside its stretch, and none of one outside it', () => {
    const { painter, calls } = recordingPainter();
    const sheltered = {
      ...effect,
      shelters: [
        [250, 400, 120],
        [20, 80, 100, 150],
      ],
    };
    drawRainSpan(painter, { effect: sheltered, tick: 40, cameraX: 50, colors });
    const clips = calls.filter((call) => call[0] === 'clip');

    expect(clips).toEqual([
      ['clip', 50, 0, 200, 216],
      ['clip', 250, 120, -50, 96],
    ]);
  });

  it('draws nothing while its stretch is off the screen', () => {
    const { painter, calls } = recordingPainter();
    drawRainSpan(painter, { effect, tick: 40, cameraX: 400, colors });

    expect(calls).toEqual([]);
  });

  it('overtakes the heroes from the left with a parallax under 0', () => {
    const front = { ...effect, from: -900, to: -100, parallax: -1 };
    const edges = [50, 200, 300].map((cameraX) => {
      const { painter, calls } = recordingPainter();
      drawRainSpan(painter, { effect: front, tick: 40, cameraX, colors });

      return calls[1] ? calls[1][1] + calls[1][3] : null;
    });

    expect(edges).toEqual([null, 100, 200]);
  });
});

describe('rain that comes on as one walks', () => {
  it('fades in and out over its feather, and stops square without one', () => {
    const soft = { from: 100, to: 300, feather: 50 };

    expect([100, 125, 200, 275].map((x) => spanShare(soft, x))).toEqual([0, 0.5, 1, 0.5]);
    expect(spanShare({ from: 100, to: 300 }, 101)).toBe(1);
  });
});
