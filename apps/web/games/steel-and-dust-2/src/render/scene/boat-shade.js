import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { BOAT_KINDS } from '../../data/boats.js';
import { WORLD_SIZE } from '../../data/fx-sprites.js';
import { drawFxFrame } from '../fx/fx-sheets.js';

const [ON_BED, ON_ROAD] = [0, 1];

// on each shore of a pool it is so much longer than the way from there to his last foot on it: it follows that foot into the
// water at once, and goes ahead of him slowly as he comes out
const [FOLLOWS, LEADS] = [3, 1.5];
// less of it than this on a shore would be a stroke of dirt
const LEAST = 6;

// a pool takes no shadow: the water has the beast's likeness in its place. And with his last foot in it (`feet` of his
// `shade`, first and last from the deck's left end) there is none on the shore behind him either
function dryColumns({ kind, x, wallow, target }, cameraX) {
  const pool = wallow ?? target?.wallow;
  const right = cameraX + VIEW_WIDTH;
  if (!pool) {
    return [[cameraX, right]];
  }

  const [first, last] = BOAT_KINDS[kind]?.shade.feet ?? [-Infinity, Infinity];

  return [
    [Math.max(cameraX, Math.round(pool.from - (pool.from - x - first) * FOLLOWS)), pool.from],
    [pool.to, Math.min(right, Math.round(pool.to + (x + last - pool.to) * LEADS))],
  ].filter(([from, to]) => to - from >= LEAST);
}

// where the bed is laid with stone (`roads`: the ground's materials), the shadow is the road's
export function shadeSpans(boat, { cameraX, roads = [] }) {
  return dryColumns(boat, cameraX).flatMap(([from, to]) => {
    const inside = roads
      .map((road) => [Math.max(from, road.from), Math.min(to, road.to), ON_ROAD])
      .filter(([start, end]) => end > start);
    const edges = [from, ...inside.flatMap(([start, end]) => [start, end]), to];
    const starts = edges.filter((_, i) => i % 2 === 0);
    const beds = starts.map((start, i) => [start, edges[i * 2 + 1], ON_BED]);

    return [...beds, ...inside].filter(([start, end]) => end > start);
  });
}

function drawShadeOf(painter, { boat, cameraX, sheets, roads }) {
  const { gait, shade } = BOAT_KINDS[boat.kind];
  const { context } = painter;
  const [x, y] = [Math.round(boat.x + shade.left), boat.y + gait.feet + shade.under];

  for (const [from, to, frame] of shadeSpans(boat, { cameraX, roads })) {
    context.save();
    context.beginPath();
    context.rect(from, 0, to - from, VIEW_HEIGHT);
    context.clip();
    // laid over the ground's own pixels, or it would fill the cracks of the crust
    context.globalCompositeOperation = 'multiply';
    drawFxFrame(painter, sheets, { name: shade.sprite, frame, x, y, scale: WORLD_SIZE });
    context.restore();
  }
}

// what a beast or a cart (`shade` on its kind) throws on the ground, all of them before the first hull, or one
// would darken the feet of the next
export function drawBoatShades(painter, { boats, cameraX, sheets, roads }) {
  for (const boat of boats ?? []) {
    if (BOAT_KINDS[boat.kind].shade && boat.state !== 'tipped') {
      drawShadeOf(painter, { boat, cameraX, sheets, roads });
    }
  }
}
