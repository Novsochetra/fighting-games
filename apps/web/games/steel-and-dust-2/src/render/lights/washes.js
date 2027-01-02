import { VIEW_WIDTH } from '../../config.js';
import { BAND, coneSpan } from './cones.js';

const COLUMN = 8;

// the spans of a band of rows a wash covers, with the cones crossing it cut out, so the dark lies
// everywhere but in the light
function openSpans(wash, { y, cones, view }) {
  const crossing = cones
    .filter((cone) => y + BAND > cone.top && y < cone.floor)
    .map((cone) => coneSpan(cone, y + BAND / 2))
    .sort((first, second) => first.left - second.left);

  const spans = [];
  const end = Math.min(wash.to, view.to);
  let x = Math.max(wash.from, view.from);
  for (const { left, right } of crossing) {
    if (left > x && x < end) {
      spans.push([x, Math.min(left, end)]);
    }

    x = Math.max(x, right);
  }

  return end > x ? [...spans, [x, end]] : spans;
}

function strengthAt(wash, x, lit) {
  const base = lit && wash.litAlpha !== undefined ? wash.litAlpha : wash.alpha;
  if (wash.alphaTo === undefined) {
    return base;
  }

  const share = Math.min(1, (x - wash.from) / Math.max(1, wash.to - wash.from));
  const end = lit && wash.litAlphaTo !== undefined ? wash.litAlphaTo : wash.alphaTo;

  return base + (end - base) * share;
}

// a wash that grows across its width is laid in columns of a step each
function drawGrowing(painter, wash, { view, lit }) {
  const from = Math.max(wash.from, view.from);
  const to = Math.min(wash.to, view.to);
  for (let x = from; x < to; x += COLUMN) {
    painter
      .alpha(strengthAt(wash, x + COLUMN / 2, lit))
      .rect(x, wash.top, Math.min(COLUMN, to - x), wash.bottom - wash.top);
  }
}

// a wash may darken what is under it instead of veiling it (`blend: 'multiply'`, a cave's shade)
export function drawWash(painter, { wash, color, cones, cameraX, lit }) {
  if (wash.blend) {
    painter.context.globalCompositeOperation = wash.blend;
  }

  const view = { from: cameraX, to: cameraX + VIEW_WIDTH };
  painter.use(color);
  if (wash.alphaTo !== undefined) {
    drawGrowing(painter, wash, { view, lit });
  } else if (wash.cut) {
    painter.alpha(strengthAt(wash, wash.from, lit));
    for (let y = wash.top; y < wash.bottom; y += BAND) {
      openSpans(wash, { y, cones, view }).forEach(([left, right]) =>
        painter.rect(left, y, right - left, BAND),
      );
    }
  } else {
    painter
      .alpha(strengthAt(wash, wash.from, lit))
      .rect(wash.from, wash.top, wash.to - wash.from, wash.bottom - wash.top);
  }

  painter.alpha(1);
  if (wash.blend) {
    painter.context.globalCompositeOperation = 'source-over';
  }
}
