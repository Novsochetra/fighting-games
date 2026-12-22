import { VIEW_WIDTH } from '../../config.js';

const REACH = 15;
const EBB_TICKS = 34;

// each row runs in to a length of its own, two or three rows alike, and slips a pixel with the swell
export function lapOf(row, tick) {
  const run = Math.sin(Math.floor(row / 2) * 2.4) * 0.5 + Math.sin(row * 5.1) * 0.24 + 0.52;
  const ebb = Math.round(Math.sin(tick / EBB_TICKS + row * 0.7));

  return Math.max(0, Math.round(run * REACH) + ebb);
}

function drawRow(context, image, { row, from, wide, y, drift }) {
  const column = (((from - drift) % image.width) + image.width) % image.width;
  const first = Math.min(wide, image.width - column);
  context.drawImage(image, column, row, first, 1, from, y + row, first, 1);
  if (first < wide) {
    context.drawImage(image, 0, row, wide - first, 1, from + first, y + row, wide - first, 1);
  }
}

// a road may have its near swell lap past the banks in whole rows of pixels (`lake.laps`) instead of
// thinning out over them, so what stands in the water there keeps a clean edge
export function drawLaps(context, layer, span, { cameraX, y, drift, tick }) {
  if (!layer?.ready) {
    return;
  }

  const seen = (x) => x + REACH + 1 > cameraX && x - REACH - 1 < cameraX + VIEW_WIDTH;
  const { image } = layer;
  for (let row = 0; row < image.height; row++) {
    const wide = lapOf(row, tick);
    if (wide && seen(span.from)) {
      drawRow(context, image, { row, from: span.from - wide, wide, y, drift: Math.round(drift) });
    }

    if (wide && seen(span.to)) {
      drawRow(context, image, { row, from: span.to, wide, y, drift: Math.round(drift) });
    }
  }
}
