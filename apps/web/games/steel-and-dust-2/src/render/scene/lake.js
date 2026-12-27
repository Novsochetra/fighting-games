import { VIEW_WIDTH } from '../../config.js';
import { LAKE } from '../../data/boats.js';
import { drawLaps } from './lake-laps.js';

const BACK_DRIFT = 0.15;
const FRONT_DRIFT = 0.35;

function drawStrip(context, layer, span, { cameraX, y, drift }) {
  const from = Math.max(span.from, cameraX);
  const to = Math.min(span.to, cameraX + VIEW_WIDTH);
  if (!layer?.ready || from >= to) {
    return;
  }

  const width = layer.image.width;
  const offset = drift % width;
  context.save();
  context.beginPath();
  context.rect(from, y, to - from, layer.image.height);
  context.clip();
  for (let x = Math.floor((from - offset) / width) * width + offset; x < to; x += width) {
    context.drawImage(layer.image, Math.round(x), y);
  }

  context.restore();
}

// the swell runs on under each pier, thinning out, so it laps the posts instead of stopping on a
// straight cut where the lake ends
const BANK_REACH = 16;
const SLICE = 2;

function drawSlice(context, layer, { x, y, drift, alpha }) {
  const width = layer.image.width;
  const tiledColumn = (((x - drift) % width) + width) % width;
  context.globalAlpha = alpha;
  context.drawImage(
    layer.image,
    tiledColumn,
    0,
    SLICE,
    layer.image.height,
    x,
    y,
    SLICE,
    layer.image.height,
  );
}

function drawBanks(context, layer, span, { cameraX, y, drift }) {
  if (!layer?.ready) {
    return;
  }

  for (let step = 0; step < BANK_REACH; step += SLICE) {
    const alpha = 1 - (step + SLICE) / (BANK_REACH + SLICE);
    for (const x of [span.from - step - SLICE, span.to + step]) {
      if (x + SLICE > cameraX && x < cameraX + VIEW_WIDTH) {
        drawSlice(context, layer, { x, y, drift: drift % layer.image.width, alpha });
      }
    }
  }

  context.globalAlpha = 1;
}

const lakesOf = (water) => (water ?? []).filter((span) => span.lake && !span.dry);

// where the swell laps past the banks the water behind it does too, or the far scenery shows through
// between a landing's last leg and the lake's own end
const underPiers = ({ from, to }, lake) => {
  const reach = lake?.laps ? BANK_REACH : 0;

  return { from: from - reach, to: to + reach };
};

export function drawLake(painter, { water, lake, cameraX, tick }) {
  for (const span of lakesOf(water)) {
    const strip = { cameraX, y: LAKE.surface, drift: tick * BACK_DRIFT };
    drawStrip(painter.context, lake?.water, underPiers(span, lake), strip);
  }
}

// the near swell rides over the boats' hulls and closes over whoever goes under
export function drawLakeFront(painter, { water, lake, cameraX, tick }) {
  for (const span of lakesOf(water)) {
    const strip = { cameraX, y: LAKE.swell, drift: tick * FRONT_DRIFT };
    const drawEnds = lake?.laps ? drawLaps : drawBanks;
    drawStrip(painter.context, lake?.front, span, strip);
    drawEnds(painter.context, lake?.front, span, { ...strip, tick });
  }
}
