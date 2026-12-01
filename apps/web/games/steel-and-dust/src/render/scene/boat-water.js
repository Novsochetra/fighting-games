import { VIEW_HEIGHT } from '../../config.js';

// a raiders' boat in from the right is drawn turned round
export function drawSprite(context, image, { x, y, turned }) {
  if (!turned) {
    context.drawImage(image, x, y);
    return;
  }

  context.save();
  context.translate(x + image.width, y);
  context.scale(-1, 1);
  context.drawImage(image, 0, 0);
  context.restore();
}

const REFLECTION_ALPHA = 0.28;
// the foam runs along the hull short of its raised prow and stern
const FOAM_INSET = 0.12;
const FOAM_ALPHA = 0.7;

export function drawReflection(context, image, place, waterline) {
  context.save();
  context.beginPath();
  context.rect(place.x, waterline, image.width, VIEW_HEIGHT - waterline);
  context.clip();
  context.globalAlpha = REFLECTION_ALPHA;
  context.translate(0, waterline * 2);
  context.scale(1, -1);
  drawSprite(context, image, place);
  context.restore();
}

// broken dashes of foam where the hull meets the water, slipping along it as the water laps
export function drawWaterline(painter, { place, width, tick, foam, waterline }) {
  const from = place.x + Math.round(width * FOAM_INSET);
  const to = place.x + Math.round(width * (1 - FOAM_INSET));
  const shift = Math.floor(tick / 6);

  painter.use(foam).alpha(FOAM_ALPHA);
  for (let x = from; x < to; x++) {
    if ((x + shift) % 5 < 3) {
      painter.rect(x, waterline - 1 + (((x + shift) >> 2) & 1), 1, 1);
    }
  }

  painter.alpha(1);
}
