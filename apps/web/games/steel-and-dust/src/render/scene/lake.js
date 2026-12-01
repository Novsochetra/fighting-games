import { VIEW_WIDTH } from '../../config.js';
import { LAKE } from '../../data/boats.js';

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

const lakesOf = (water) => (water ?? []).filter((span) => span.lake);

export function drawLake(painter, { water, lake, cameraX, tick }) {
  for (const span of lakesOf(water)) {
    const strip = { cameraX, y: LAKE.surface, drift: tick * BACK_DRIFT };
    drawStrip(painter.context, lake?.water, span, strip);
  }
}

// the near swell rides over the boats' hulls and closes over whoever goes under
export function drawLakeFront(painter, { water, lake, cameraX, tick }) {
  for (const span of lakesOf(water)) {
    const strip = { cameraX, y: LAKE.swell, drift: tick * FRONT_DRIFT };
    drawStrip(painter.context, lake?.front, span, strip);
  }
}
