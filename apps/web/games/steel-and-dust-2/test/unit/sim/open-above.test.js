import { expect, it } from 'vitest';
import { blocksHit } from '../../../src/sim/combat/guard.js';

const bearer = (def) => ({
  x: 100,
  y: 184,
  facing: -1,
  def: { shield: true, ...def },
  state: 'idle',
  airborne: false,
});
const light = { damage: 6 };
const from = (y, airborne) => ({ x: 80, y, airborne });

it('a hurdle hides its bearer from the front, but not from one who comes down over its top', () => {
  const thorns = bearer({ openAbove: true });

  expect(blocksHit(from(184, false), thorns, light)).toBe(true);
  expect(blocksHit(from(180, true), thorns, light)).toBe(true);
  expect(blocksHit(from(160, true), thorns, light)).toBe(false);
  expect(blocksHit(from(160, true), bearer(), light)).toBe(true);
});
