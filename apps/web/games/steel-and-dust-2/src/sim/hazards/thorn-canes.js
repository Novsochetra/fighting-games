import { fxBetween } from '../fx/fx-random.js';
import { throwLump } from '../fx/rubble.js';

export function throwCanes(game, { x, y, count, height }) {
  for (let i = 0; i < count; i++) {
    throwLump(game, {
      x: x + fxBetween(game, -5, 5),
      y: y - fxBetween(game, height * 0.2, height),
      vx: fxBetween(game, -2.2, 2.2),
      vy: fxBetween(game, -3, -0.8),
      debris: 'thornCane',
    });
  }
}
