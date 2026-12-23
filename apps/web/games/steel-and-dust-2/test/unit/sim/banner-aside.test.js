import { describe, expect, it } from 'vitest';
import { showBanner } from '../../../src/sim/fx/effects.js';

const shown = (own) => {
  const game = {};
  showBanner(game, { text: 'AP', color: '#ffffff', time: 90, sub: '', ...own });

  return game.banner;
};

describe('a name shown beside who it names', () => {
  it('slides in from when it is shown, not from when it is first drawn', () => {
    expect(shown({ x: 90 })).toMatchObject({ x: 90, startTime: 90 });
  });

  it('is as every other banner was where it has no place of its own', () => {
    expect(shown()).not.toHaveProperty('startTime');
    expect(shown()).not.toHaveProperty('x');
  });
});
