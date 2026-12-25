import { describe, expect, it } from 'vitest';
import { helmOf } from '../../../src/motion/helm.js';

const STILL = { turn: 0, nose: 0, gas: 0, isBoosted: false };
const helm = (codes, stick = { x: 0, y: 0 }) => helmOf({ keys: new Set(codes), stick });

describe('steering the ship', () => {
  it.each([
    [['KeyD'], { turn: 1 }],
    [['KeyA'], { turn: -1 }],
    [['KeyE'], { nose: 1 }],
    [['KeyX'], { nose: -1 }],
    [['KeyW', 'ShiftLeft'], { gas: 1, isBoosted: true }],
    [['KeyS'], { gas: -1 }],
  ])('%j', (codes, wanted) => {
    expect(helm(codes)).toEqual({ ...STILL, ...wanted });
  });

  it('is no work of the keys that turn the view', () => {
    expect(helm(['KeyQ', 'KeyR', 'ArrowLeft', 'ArrowUp'])).toEqual(STILL);
  });

  it('goes with the stick of a phone', () => {
    expect(helm([], { x: 0.5, y: -1 })).toEqual({ ...STILL, turn: 0.5, gas: 1 });
  });
});
