import { VIEW_HEIGHT } from '../../config.js';

// a picture drawn one pixel to a world pixel goes on whole, one painted finer than the road at the size
// it has there (`size`); a frame of a strip is cut out and laid to its size in the world
function lay(context, image, { x, y, width, height = image.height, frame, size = [] }) {
  if (frame === undefined) {
    context.drawImage(image, x, y, ...size);
    return;
  }

  const cut = Math.round((image.height / height) * width);
  context.drawImage(image, frame * cut, 0, cut, image.height, x, y, width, height);
}

// a raiders' boat in from the right is drawn turned round
export function drawSprite(context, image, place) {
  const { turned, frame, x, y, width = image.width } = place;
  if (!turned && frame === undefined) {
    lay(context, image, place);
    return;
  }

  context.save();
  context.translate(turned ? x + width : x, y);
  context.scale(turned ? -1 : 1, 1);
  lay(context, image, { ...place, x: 0, y: 0 });
  context.restore();
}

const REFLECTION_ALPHA = 0.28;
// the foam runs along the hull short of its raised prow and stern
const FOAM_INSET = 0.12;
const FOAM_ALPHA = 0.7;

const dashed = (x) => x % 5 < 3;
// a hull drawn along on a rope stirs the water so little that even dashes read as a stitched seam
const lapped = (x) => Math.sin(x * 0.37) + Math.sin(x * 0.23 + 1) > 0.5;

export function drawReflection(context, image, place, waterline) {
  context.save();
  context.beginPath();
  context.rect(place.x, waterline, place.width, VIEW_HEIGHT - waterline);
  context.clip();
  context.globalAlpha = REFLECTION_ALPHA;
  context.translate(0, waterline * 2);
  context.scale(1, -1);
  drawSprite(context, image, place);
  context.restore();
}

// broken dashes of foam where the hull meets the water, slipping along it as the water laps
export function drawWaterline(painter, { place, width, tick, foam, waterline, calm = false }) {
  const from = place.x + Math.round(width * FOAM_INSET);
  const to = place.x + Math.round(width * (1 - FOAM_INSET));
  const shift = Math.floor(tick / 6);
  const foams = calm ? lapped : dashed;
  const rowBits = calm ? 4 : 2;

  painter.use(foam).alpha(FOAM_ALPHA);
  for (let x = from; x < to; x++) {
    if (foams(x + shift)) {
      painter.rect(x, waterline - 1 + (((x + shift) >> rowBits) & 1), 1, 1);
    }
  }

  painter.alpha(1);
}

export function drawSinkFoam(painter, { place, width, tick, foam, waterline }) {
  const middle = place.x + width / 2;
  const half = width / 2 + 6;

  painter.use(foam).alpha(FOAM_ALPHA);
  for (let x = -half; x < half; x++) {
    const churn = (x * 7 + tick) % 9;
    if (churn < 5) {
      painter.rect(middle + x, waterline + (churn < 2 ? -1 : 0), 1, 1);
    }
  }

  for (let bubble = 0; bubble < 5; bubble++) {
    const rise = (tick + bubble * 7) % 12;
    const x =
      middle + (((bubble * 37 + Math.floor((tick + bubble * 7) / 12) * 23) % width) - width / 2);
    painter.alpha(FOAM_ALPHA * (1 - rise / 12)).rect(x, waterline - 1 - (rise >> 2), 1, 1);
  }

  painter.alpha(1);
}

// a hull hauled through still water pushes a low ripple off its stem and leaves broken foam behind
// its stern, slipping back as it goes; at rest the water only laps it
export function drawUnderWay(painter, { place, width, tick, foam, waterline, fromRight }) {
  // how far along from its stern, which one that comes `fromRight` has on the right
  const along = (from, length) => (fromRight ? place.x + width - from - length : place.x + from);
  const bow = width - 3;
  const lap = (tick >> 2) % 4;

  painter.use(foam).alpha(FOAM_ALPHA);
  painter.rect(along(bow, 2), waterline - 2, 2, 1).rect(along(bow + 1, 3), waterline - 1, 3, 1);
  painter.alpha(FOAM_ALPHA * 0.6).rect(along(bow + 4 + (lap >> 1), 3), waterline, 3, 1);
  for (const [back, length] of [
    [6, 5],
    [15, 3],
  ]) {
    painter
      .alpha(FOAM_ALPHA * (1 - lap / 6))
      .rect(along(-back - lap * 2, length), waterline - 1 + (back > 10 ? 1 : 0), length, 1);
  }

  painter.alpha(1);
}
