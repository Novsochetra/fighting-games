import { VIEW_WIDTH } from '../../../config.js';
import { LAKE } from '../../../data/boats.js';
import { CROSSING } from '../../../data/boats-banteay-chhmar.js';
import { shareOver } from '../../../lib/math.js';
import { drawBrokenMirror, drawFoamLine } from './water.js';
import { BC_BOAT_COLORS as COLORS } from '../../../art/banteay-chhmar-boat-colors.js';

// the slab by the water gate the boat came out of (scripts/bc_boat_panel.py): its carved field, and
// how far down in the water it stands
export const PANEL = { width: 212, height: 118, foot: 204, field: { x: 8, y: 2, w: 196, h: 110 } };

export const panelPlace = ({ mooring, width }) => ({
  x: Math.round(mooring + width - PANEL.width),
  y: PANEL.foot - PANEL.height,
});

// the carving comes back from its foot up, once the first of the light is home
export function carvedShare({ stage, time }) {
  if (stage !== 'turning') {
    return stage === 'carved' ? 1 : 0;
  }

  return shareOver([0.3, 0.95], time / CROSSING.turnTicks);
}

function drawCarving(painter, { x, y }, image, share) {
  const { field } = PANEL;
  const line = y + field.y + field.h - Math.round(share * field.h);
  const context = painter.context;

  context.save();
  context.beginPath();
  context.rect(x, line, PANEL.width, y + PANEL.height - line);
  context.clip();
  context.drawImage(image, x, y);
  context.restore();

  if (share < 1) {
    painter
      .use(COLORS.motes[0])
      .alpha(0.9)
      .rect(x + field.x, line, field.w, 1)
      .alpha(1);
  }
}

export function drawPanel(painter, { boat, parts, tick, cameraX }) {
  const place = panelPlace(boat);
  if (place.x > cameraX + VIEW_WIDTH || place.x + PANEL.width < cameraX) {
    return;
  }

  painter.context.drawImage(parts.panel, place.x, place.y);
  const share = carvedShare(boat);
  if (share > 0) {
    drawCarving(painter, place, parts.carving, share);
  }

  const span = { from: place.x + 4, to: place.x + PANEL.width - 4, tick };
  drawFoamLine(painter, { ...span, row: LAKE.swell });
  drawBrokenMirror(painter, { ...span, row: PANEL.foot + 2 });
}
