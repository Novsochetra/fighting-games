import { FX_SPRITES } from '../../data/fx-sprites.js';
import { STEP_UP } from '../../sim/stage/terrain.js';
import { floorLevels } from './floor-levels.js';
import { drawFxFrame } from './fx-sheets.js';

// the flames stand no further out than where the patch burns (`fire` in shot-rules.js), and as close as their feet touch
const HALF = 18;
const FOOT = 6;
const APART = 8;
const TALL_FRAMES = 4;
const CATCHES = 8;
const SINKS = 78;
const COALS = 98;
const WORLD_SIZE = 2;

function tonguesAlong({ from, to, y }) {
  const reach = to - from - FOOT * 2;
  if (reach < 0) {
    return [];
  }

  const gaps = Math.max(1, Math.round(reach / APART));

  return Array.from({ length: gaps + 1 }, (_, i) => ({ x: from + FOOT + (reach * i) / gaps, y }));
}

function tongueFrame(time, i, last) {
  const { ticks } = FX_SPRITES.pkFlame;
  const flicker = (Math.floor(time / ticks) + i * 3) % TALL_FRAMES;
  const isLow = time < CATCHES || time >= SINKS || i === 0 || i === last;

  return flicker + (isLow ? TALL_FRAMES : 0);
}

// on a stair or a leaning trunk no step is wide enough for a tongue's feet, so they stand across the steps
function tonguesAcross(levels, middle) {
  const spots = [];
  for (let x = middle - HALF + FOOT; x <= middle + HALF - FOOT; x += APART) {
    const step = levels.find(({ from, to }) => x >= from && x < to);
    if (step) {
      spots.push({ x, y: step.y });
    }
  }

  return spots;
}

export function fireTongues({ x, y, time }, surfaceAt) {
  // looked for from a step up: a deck that floats may have risen since the fire caught on it
  const near = surfaceAt(x, y - STEP_UP);
  const level = (column) => surfaceAt(column, near - STEP_UP);
  const middle = Math.round(x);
  const levels = floorLevels(level, { from: middle - HALF, to: middle + HALF + 1, near });

  const along = levels.map(tonguesAlong).filter((spots) => spots.length > 0);
  const rows = along.length > 0 ? along : [tonguesAcross(levels, middle)];

  return rows.flatMap((spots) =>
    spots.map((spot, i) => ({
      x: Math.round(spot.x),
      y: spot.y,
      frame: tongueFrame(time, i, spots.length - 1),
      facing: i % 2 ? -1 : 1,
      burns: time < COALS || (i + (time >> 2)) % 2 === 0,
    })),
  );
}

export function drawPatchFire(painter, fire, sheets, { surfaceAt }) {
  const tongues = fireTongues(fire, surfaceAt);
  const ember = fire.time < COALS ? 0 : 1;
  for (const { x, y } of tongues) {
    drawFxFrame(painter, sheets, { name: 'pkEmber', frame: ember, x, y, scale: WORLD_SIZE });
  }

  for (const { x, y, frame, facing, burns } of tongues) {
    if (burns) {
      drawFxFrame(painter, sheets, { name: 'pkFlame', frame, x, y, facing, scale: WORLD_SIZE });
    }
  }
}
