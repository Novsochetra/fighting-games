import { VIEW_HEIGHT } from '../../config.js';
import { clamp } from '../../lib/math.js';

const RING = 4;

export function counterweightTop({ during, height }, progress) {
  const [from, to] = during;
  const share = clamp((progress - from) / (to - from), 0, 1);
  const travel = VIEW_HEIGHT + height + RING * 2;

  return Math.round(VIEW_HEIGHT - share * travel);
}

function drawChain(painter, { x, top, colors }) {
  painter.use(colors.ropeEdge).rect(x - 1, 0, 3, Math.max(0, top));
  for (let y = top - 3; y > -3; y -= 3) {
    painter.use(colors.rope).rect(x, y, 1, 2);
  }
}

function drawBlock(painter, { left, top, width, height, colors }) {
  const middle = left + Math.round(width / 2);

  painter.use(colors.ropeEdge).rect(middle - 2, top - RING, 5, RING);
  painter.use(colors.wash).rect(middle - 1, top - RING + 1, 3, RING - 2);
  painter.use(colors.ropeEdge).rect(left - 1, top - 1, width + 2, height + 2);
  painter.use(colors.crack).rect(left, top, width, height);
  painter.use(colors.wash).rect(left, top + 2, width, 2);
  painter.use(colors.wash).rect(left, top + height - 4, width, 2);
  painter.use(colors.rope).rect(left + width - 2, top, 2, height);

  painter
    .alpha(0.7)
    .use(colors.dust)
    .rect(left, top, width - 2, 1);
  for (const [dx, dy] of [
    [2, 6],
    [width - 4, 6],
    [2, height - 7],
    [width - 4, height - 7],
  ]) {
    painter.rect(left + dx, top + dy, 1, 1);
  }

  painter.alpha(1);
}

export function drawCounterweight(painter, { art, progress, colors }) {
  const weight = art?.counterweight;
  const [from, to] = weight?.during ?? [0, 0];
  if (!weight || progress <= from || progress >= to) {
    return;
  }

  const { x, width, height } = weight;
  const top = counterweightTop(weight, progress);
  const left = x - Math.round(width / 2);
  painter.alpha(1);
  drawChain(painter, { x, top: top - RING, colors });
  drawBlock(painter, { left, top, width, height, colors });
}
