import { expect, it } from 'vitest';
import { sideWithRoom } from '../../../src/sim/bosses/duel-place.js';

const keepInside = (duel, x) => Math.max(duel.left, Math.min(duel.right, x));
const duel = { left: 60, right: 320 };

it.each([
  ['left of him', { x: 100, hero: 200 }, -1],
  ['right of him', { x: 300, hero: 200 }, 1],
  ['the other side at the left end of the screen', { x: 70, hero: 80 }, 1],
  ['the other side at the right end of the screen', { x: 318, hero: 310 }, -1],
])('a boss strikes a hero from %s', (words, { x, hero }, side) => {
  expect(sideWithRoom({ duel, x }, hero, { reach: 70, keepInside })).toBe(side);
});
