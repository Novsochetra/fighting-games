import { drawRing } from './water-marks.js';

// how far to each side of its foot the water is whipped up
const HALF = 16;
// a ring runs out from it every so many ticks, and its strokes of a gait are this long (water-marks.js)
const RINGS_EVERY = 24;
const RING_STEP = 3.2;

function drawRings(water, { x, time }) {
  for (let i = 0; i < 2; i++) {
    const age = ((time % RINGS_EVERY) + i * RINGS_EVERY) / RING_STEP;
    drawRing(water, { x, wide: 2 * HALF + 4, age });
  }
}

// a dust devil that crosses a pool stirs its water in place of sand
export function drawDevilRings(water, { devils, cameraX }) {
  const { left, right } = water.pool;
  for (const { x: at, time } of devils) {
    const x = at - cameraX;
    if (x > left - HALF && x < right + HALF) {
      drawRings(water, { x, time });
    }
  }
}
