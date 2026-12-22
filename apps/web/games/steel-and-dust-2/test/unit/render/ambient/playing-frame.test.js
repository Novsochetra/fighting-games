import { describe, expect, it } from 'vitest';
import { playingFrame } from '../../../../src/render/scene/ambient/playing-frame.js';

describe('the frame a loop shows', () => {
  it('stands each frame its period, then starts again', () => {
    const loop = { frames: ['a', 'b', 'c'], period: 4 };
    const shown = [0, 3, 4, 8, 12].map((tick) => playingFrame(loop, tick));

    expect(shown).toEqual(['a', 'a', 'b', 'c', 'a']);
  });

  it('keeps a beat of its own, even one that starts before the clock', () => {
    expect(playingFrame({ frames: ['a', 'b'], period: 4, phase: 4 }, 0)).toBe('b');
    expect(playingFrame({ frames: ['a', 'b'], period: 4, phase: -1 }, 0)).toBe('b');
  });
});
