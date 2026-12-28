import { BC_BOAT_COLORS as COLORS } from '../../../art/banteay-chhmar-boat-colors.js';
import { LAKE } from '../../../data/boats.js';
import { drawRing } from './water.js';

// seven stone oars in a true slow stroke: seven drawings pull through the water, five swing forward
// just over it (scripts/bc_boat_gear.py, whose `reach` this follows)
export const OARS = {
  count: 7,
  first: 16,
  apart: 27,
  row: 9,
  width: 40,
  height: 26,
  port: [20, 3],
};
export const STROKE = { frames: 12, ticks: 8, rest: 1 };
// where the blade's tip is, from its port, in each drawing
const REACH = [
  [15, 9], [12, 13], [7, 16], [1, 17], [-6, 16], [-11, 14],
  [-15, 10], [-14, 7], [-9, 6], [-1, 6], [8, 6], [13, 7],
]; // prettier-ignore

// the rowers lag one another by a drawing from stern to stem; backing water, they stroke the other way
export function oarFrame(tick, i, way) {
  if (!way) {
    return STROKE.rest;
  }

  const beat = (Math.floor(tick / STROKE.ticks) + Math.floor(i / 4)) % STROKE.frames;

  return way > 0 ? beat : STROKE.frames - 1 - beat;
}

function drawDrips(painter, { x, row, age }) {
  painter.use(COLORS.foam).alpha(0.9 - age * 0.5);
  for (let i = 0; i < 3; i += 1) {
    painter.rect(x + i * 3 - 3, row + Math.round(age * (4 + i * 2)) + i, 1, 2);
  }

  painter.alpha(1);
}

function drawOarWater(painter, { portX, portY, frame, beat }) {
  const [dx, dy] = REACH[frame];
  if (frame <= 3) {
    drawRing(painter, { x: portX + REACH[0][0], row: LAKE.swell, age: (frame + beat) / 4 });
  }

  if (frame >= 7 && frame <= 9) {
    drawDrips(painter, { x: portX + dx, row: portY + dy, age: (frame - 7 + beat) / 3 });
  }
}

export function drawOars(painter, { boat, image, tick, way }) {
  const { width, height, port } = OARS;
  for (let i = 0; i < OARS.count; i += 1) {
    const frame = oarFrame(tick, i, way);
    const portX = Math.round(boat.x) + OARS.first + i * OARS.apart;
    const portY = boat.y + OARS.row;
    const to = [portX - port[0], portY - port[1], width, height];
    painter.context.drawImage(image, frame * width, 0, width, height, ...to);
    if (way) {
      const beat = (tick % STROKE.ticks) / STROKE.ticks;
      drawOarWater(painter, { portX, portY, frame, beat });
    }
  }
}
