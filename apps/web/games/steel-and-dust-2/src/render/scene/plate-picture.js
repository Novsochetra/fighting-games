import { VIEW_HEIGHT } from '../../config.js';
import { drawPours } from './plate-pours.js';

export const plateLeft = (plate, { span, cameraX }) =>
  Math.round((span.from - cameraX) * plate.parallax) + (plate.shiftX ?? 0);

// a zone's far plate (`plate` in its scene) fills the screen behind its layers, its left edge on
// the screen's left as its stretch starts (or `shiftX` along), drifting at its own `parallax`,
// `offsetY` rows down
export function drawPlate(context, plate, { span, cameraX, tick, alpha = 1, fillLeft = false }) {
  if (!plate?.ready || plate.image.width <= 0 || alpha <= 0) {
    return;
  }

  context.globalAlpha = alpha;
  const x = plateLeft(plate, { span, cameraX });
  context.drawImage(plate.image, x, plate.offsetY ?? 0);
  drawPours(context, plate, { x, tick });
  drawPlateTop(context, plate, x);
  if (fillLeft && x > 0) {
    drawPlateLeft(context, plate, x);
  }

  context.globalAlpha = 1;
}

// a plate whose left edge stands in from the screen's left (`fillLeft`) has its first columns
// turned over into the gap, its mirrored top rows with them, so its own sky reaches the edge
function drawPlateLeft(context, plate, x) {
  context.save();
  context.beginPath();
  context.rect(0, 0, x, VIEW_HEIGHT);
  context.clip();
  context.translate(2 * x, 0);
  context.scale(-1, 1);
  context.drawImage(plate.image, x, plate.offsetY ?? 0);
  drawPlateTop(context, plate, x);
  context.restore();
}

// a plate set down from the screen's top (`offsetY` over 0) has its top rows mirrored above it,
// so its sky goes on to the screen's edge, never the road's own sky showing over it as a band
function drawPlateTop(context, plate, x) {
  const rows = plate.offsetY ?? 0;
  if (rows <= 0) {
    return;
  }

  const { width } = plate.image;
  context.save();
  context.translate(0, rows);
  context.scale(1, -1);
  context.drawImage(plate.image, 0, 0, width, rows, x, 0, width, rows);
  context.restore();
}
