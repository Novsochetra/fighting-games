import { describe, expect, it } from 'vitest';
import { createLookAround } from '../../../src/input/look-around.js';

function lookedIn(mode, code = 'ArrowRight') {
  const game = { mode, keys: new Set([code]), look: { x: 0, y: 0 } };
  createLookAround(game)(0.1);

  return Math.sign(game.look.x);
}

describe('the arrows and the view', () => {
  it('turn the head on the ground, and the camera the same way from space', () => {
    expect(lookedIn('ground')).toBe(1);
    expect(['orbit', 'cosmic', 'map'].map((mode) => lookedIn(mode))).toEqual([-1, -1, -1]);
  });

  it('turn the camera round the ship', () => {
    expect(['ship', 'deep'].map((mode) => lookedIn(mode))).toEqual([1, 1]);
  });

  it.each(['ground', 'ship', 'deep', 'orbit', 'map'])(
    'share the work with Q and R (%s)',
    (mode) => {
      expect(lookedIn(mode, 'KeyR')).toBe(lookedIn(mode, 'ArrowRight'));
      expect(lookedIn(mode, 'KeyQ')).toBe(lookedIn(mode, 'ArrowLeft'));
    },
  );
});
