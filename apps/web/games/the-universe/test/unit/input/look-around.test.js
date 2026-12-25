import { describe, expect, it } from 'vitest';
import { createLookAround } from '../../../src/input/look-around.js';

function lookedIn(mode, isPhotoOpen = false) {
  const game = { mode, keys: new Set(['ArrowRight']), look: { x: 0, y: 0 } };
  createLookAround(game)(0.1, isPhotoOpen);

  return Math.sign(game.look.x);
}

describe('the arrows and the view', () => {
  it('turn the head on the ground, and the camera the same way from space', () => {
    expect(lookedIn('ground')).toBe(1);
    expect(['orbit', 'cosmic', 'map'].map((mode) => lookedIn(mode))).toEqual([-1, -1, -1]);
  });

  it('leave the ship to its own steering, but look round it in a photo', () => {
    expect(['ship', 'deep'].map((mode) => lookedIn(mode))).toEqual([0, 0]);
    expect(['ship', 'deep'].map((mode) => lookedIn(mode, true))).toEqual([1, 1]);
  });
});
