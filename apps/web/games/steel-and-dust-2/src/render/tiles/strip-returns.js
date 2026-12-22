import { materialAt } from './auto-grid.js';
import { seededBetween } from './seeded-between.js';
import { tileHash } from './tile-cells.js';

// the stones of a wall's end are this tall, give or take, and stick out by unlike lengths
const STONE = [6, 9];
const BITE = [0, 12];

export function endStones({ from, to, top, bottom }, side) {
  const stones = [];
  let last = 0;
  for (let y = top; y < bottom;) {
    const seed = tileHash(side === 'left' ? from : to, y);
    const height = Math.min(bottom - y, seededBetween(STONE, seed));
    const drawn = seededBetween(BITE, seed >>> 6);
    // two stones in a row never end on one line
    const bite = Math.abs(drawn - last) < 3 ? (drawn + 6) % (BITE[1] + 1) : drawn;
    stones.push({ y, height, bite });
    last = bite;
    y += height;
  }

  return stones;
}

// a back wall that ends in the open (`ragged`: 'left', 'right' or 'both') ends stone by stone, each
// with its own dark edge, never on one line from its top to its foot
export function breakReturns(context, looks, { back, materials }) {
  if (!back.ragged) {
    return;
  }

  const sides = back.ragged === 'both' ? ['left', 'right'] : [back.ragged];
  context.save();
  // a stone's edge lies on the wall alone: past the wall's own worn rim it would be a line in the air
  context.globalCompositeOperation = 'source-atop';
  for (const side of sides) {
    const isLeft = side === 'left';
    context.fillStyle =
      looks[materialAt(materials, isLeft ? back.from : back.to - 1)].shading.color;
    for (const { y, height, bite } of endStones(back, side)) {
      const edge = isLeft ? back.from + bite : back.to - bite - 1;
      context.clearRect(isLeft ? back.from : edge, y, bite + 1, height);
      context.fillRect(edge, y, 1, height);
      context.fillRect(isLeft ? edge : edge - 3, y + height - 1, 4, 1);
    }
  }

  context.restore();
}
