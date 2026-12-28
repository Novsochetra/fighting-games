import { BC_BOAT_COLORS as COLORS } from '../../../art/banteay-chhmar-boat-colors.js';
import { LAKE } from '../../../data/boats.js';
import { CROSSING } from '../../../data/boats-banteay-chhmar.js';
import { lerp, smoothstep } from '../../../lib/math.js';
import { flicker } from '../../fx/fine-pixels.js';
import { PANEL, panelPlace } from './panel.js';

// the boat goes to light from the water up; what is left of it above the line is still stone
const RISE = 100;
const MOTES = 240;
const TRAVEL = 44;
const ARC = 36;

const lightLine = ({ time }) =>
  LAKE.swell - Math.round(smoothstep(time / (CROSSING.turnTicks * 0.9)) * RISE);

function drawMote(painter, { boat, place, i }) {
  const born = flicker(i, 1) * CROSSING.turnTicks * 0.65;
  const share = (boat.time - born) / TRAVEL;
  if (share < 0 || share > 1) {
    return;
  }

  const from = {
    x: boat.x - 20 + flicker(i, 2) * (boat.width + 40),
    y: lightLine({ time: born }),
  };
  const end = {
    x: place.x + PANEL.field.x + flicker(i, 3) * PANEL.field.w,
    y: place.y + PANEL.field.y + 10 + flicker(i, 4) * (PANEL.field.h - 14),
  };

  const eased = smoothstep(share);
  const x = lerp(from.x, end.x, eased);
  const y = lerp(from.y, end.y, eased) - Math.sin(eased * Math.PI) * ARC * flicker(i, 5);
  const size = i % 3 ? 2 : 1;
  painter.use(COLORS.motes[i % COLORS.motes.length]).rect(x, y, size, size);
}

export function drawTurning(painter, boat, paint) {
  const { context } = painter;
  const line = lightLine(boat);
  context.save();
  context.beginPath();
  context.rect(boat.x - 40, 0, boat.width + 80, line);
  context.clip();
  paint();
  context.restore();

  if (boat.time < CROSSING.turnTicks * 0.75) {
    painter.use(COLORS.motes[1]).alpha(0.9);
    for (let x = Math.round(boat.x) - 24; x < boat.x + boat.width + 40; x += 3) {
      painter.rect(x, line - (flicker(x, boat.time >> 2) > 0.6 ? 1 : 0), 2, 1);
    }

    painter.alpha(1);
  }

  const place = panelPlace(boat);
  for (let i = 0; i < MOTES; i += 1) {
    drawMote(painter, { boat, place, i });
  }
}
