import { PROP_COLORS } from '../art/palette.js';
import { FLOOR_Y } from '../config.js';

const LANES = [
  { drift: 0.5, scale: 0.6, rise: 22 },
  { drift: 0.75, scale: 0.8, rise: 11 },
  { drift: 1.2, scale: 1.25, rise: -6 },
];

function drawBush(context, { x, y, scale, color }) {
  context.fillStyle = color;
  context.fillRect(x - 12 * scale, y - 10 * scale, 24 * scale, 10 * scale);
  context.fillRect(x - 8 * scale, y - 14 * scale, 16 * scale, 4 * scale);
}

function drawTree(context, { x, y, scale, color }) {
  context.fillStyle = color;
  context.fillRect(x - 2 * scale, y - 20 * scale, 4 * scale, 20 * scale);
  context.fillRect(x - 12 * scale, y - 44 * scale, 24 * scale, 26 * scale);
}

const SHAPES = { bush: drawBush, tree: drawTree };

export function drawScenery(context, { scenery, camera, lanes }) {
  for (const item of scenery.filter((found) => lanes.includes(found.depth ?? 0))) {
    const lane = LANES[item.depth ?? 0];
    const x = item.x - camera * lane.drift + camera;
    const color = PROP_COLORS[item.kind][item.depth ?? 0];
    SHAPES[item.kind](context, { x, y: FLOOR_Y - lane.rise, scale: lane.scale, color });
  }
}
