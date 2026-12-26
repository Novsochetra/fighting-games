import { LAKE_SPRITES } from '../../../data/lake-sprites.js';
import { isLost, slideOf } from './reflection.js';

const STRIP = 2;
// how many rows of what stands in the lake are seen upside down in it, how clear the first of them
// are and how clear the last
const MIRROR = { rows: 26, clear: 0.85, faint: 0.3 };

function drawMirror(context, { image, from, width, density, left, water, dry, rows, tick }) {
  const strips = Math.floor(Math.min(rows, dry) / STRIP);
  const alpha = context.globalAlpha;
  for (let strip = 0; strip < strips; strip++) {
    if (!isLost(strip, tick)) {
      context.globalAlpha =
        alpha * (MIRROR.clear + ((MIRROR.faint - MIRROR.clear) * strip * STRIP) / rows);
      context.drawImage(
        image,
        ...[from, (dry - (strip + 1) * STRIP) * density, width, STRIP * density],
        left + slideOf(strip, { tick, shake: 1 }),
        ...[water + strip * STRIP, width / density, STRIP],
      );
    }
  }

  context.globalAlpha = alpha;
}

// a picture that stands in the lake with `sunk` rows of its foot under the row `water`: it is cut
// where the water is, and its image goes on from there
export function drawInTheLake(context, look) {
  const { image, density = 1, left, water, sunk = 0 } = look;
  const { from = 0, width = image.width, rows = MIRROR.rows, tick } = look;
  const dry = image.height / density - sunk;

  drawMirror(context, { image, from, width, density, left, water, dry, rows, tick });
  context.drawImage(
    image,
    ...[from, 0, width, dry * density],
    ...[left, water - dry, width / density, dry],
  );
}

export function drawFrameInTheLake(context, sheets, { name, frame = 0, x, ...place }) {
  if (sheets?.ready[name]) {
    const { frameWidth, anchorX, density = 1 } = LAKE_SPRITES[name];
    drawInTheLake(context, {
      ...{ image: sheets.images[name], from: frame * frameWidth, width: frameWidth, density },
      ...{ left: Math.round(x) - anchorX / density, ...place },
    });
  }
}
