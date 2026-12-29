import { CLEAR_WATER_COLORS } from '../../../art/clear-water-colors.js';
import { VIEW_HEIGHT } from '../../../config.js';
import { drawStrip } from '../flood/water-sheet.js';
import { clearFrame } from './clear-art.js';
import { DEPTH, clipTo, drawDown, goneBy } from './clear-sheets.js';
import { tintEases } from './tint-ease.js';

// a pillar's face takes the light from this far under the line, and thinner than a bed does
const FACE = { under: 2, alpha: 0.55 };
// a lake that shows no more rows than this is deep by the screen's foot already
const SHORE = 26;
// light on a bed begins this far over it, on what little stands there, and fades out this deep
const BED = { over: 1, fades: 64, least: 0.25 };

function drawTint(context, span, { flood, row, top, foot }, { art }) {
  const sheet = VIEW_HEIGHT - row > SHORE ? 'clear-depth' : 'clear-shore';
  const depth = clearFrame(art, sheet, { look: flood.look });
  if (!depth) {
    return;
  }

  const rows = { y: top, top: top - row, foot: Math.min(foot, DEPTH) };
  drawDown(context, depth.image, { ...span, ...rows, shift: goneBy(flood) });
}

function drawEase(context, span, stretch, look) {
  for (const { flood, alpha, ...step } of tintEases(stretch.flood, look.floods)) {
    const shown = clipTo(step, span);
    if (shown) {
      context.globalAlpha = alpha;
      drawTint(context, shown, { ...stretch, flood }, look);
      context.globalAlpha = 1;
    }
  }
}

const strengthAt = (depth) => Math.max(BED.least, 1 - depth / BED.fades);

function lightOn({ row, top, bed, stands, foot, sill = foot }) {
  if (stands) {
    const y = Math.max(top, row + FACE.under);
    const place = { y, from: y - row - FACE.under, to: Math.min(foot, sill) };

    return { name: 'caustics', ...place, alpha: FACE.alpha };
  }

  return bed > row && bed < Infinity
    ? { name: 'caustics-bed', y: bed - BED.over, from: 0, alpha: strengthAt(bed - row), to: foot }
    : null;
}

function drawCaustics(context, span, stretch, { art, tick }) {
  const light = lightOn(stretch);
  const frame = light && clearFrame(art, light.name, { tick });
  const rows = light ? Math.min(light.to, DEPTH) - light.y : 0;
  if (!frame || rows <= 0 || light.from >= frame.image.height) {
    return;
  }

  const shift = goneBy(stretch.flood);
  context.globalAlpha = light.alpha;
  drawStrip(context, frame.image, { ...span, y: light.y, top: light.from, rows, shift });
  context.globalAlpha = 1;
}

// a water under a roof lies in the dark of it
export function drawShade(painter, span, { flood, top, foot }) {
  if (flood.shade) {
    painter.alpha(flood.shade).use(CLEAR_WATER_COLORS.shade);
    painter.rect(span.from, top, span.to - span.from, Math.min(foot, DEPTH) - top).alpha(1);
  }
}

export function drawInto(painter, { run, stretches }, look) {
  const { context } = painter;
  const { flood, row } = run;
  const lit = [];
  for (const stretch of stretches) {
    const span = clipTo(run, stretch);
    // a run down to the next water stands on rows of its own
    const top = run.fall ? row : stretch.top;
    if (span && stretch.foot > top) {
      drawTint(context, span, { ...stretch, flood, row, top }, look);
      drawEase(context, span, { ...stretch, flood, row, top }, look);
      lit.push([span, { ...stretch, flood, row, top }]);
    }
  }

  context.globalCompositeOperation = 'lighter';
  lit.forEach(([span, stretch]) => drawCaustics(context, span, stretch, look));
  context.globalCompositeOperation = 'source-over';
  lit.forEach(([span, stretch]) => drawShade(painter, span, stretch));
}
