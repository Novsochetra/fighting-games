import { CLEAR_WATER_COLORS } from '../../../art/clear-water-colors.js';
import { VIEW_HEIGHT } from '../../../config.js';
import { drawStrip } from '../flood/water-sheet.js';
import { CLEAR_LINES, clearFrame } from './clear-art.js';

// the water carries on this far under the screen, as a ride shows a zone's ground below its foot
export const DEPTH = VIEW_HEIGHT * 3;
export const GLINT_PACE = 0.8;
// a lake that shows no more rows than this is deep by the screen's foot already
const SHORE = 26;
// light on a bed begins this far over it, on what little stands there, and fades out this deep
const BED = { over: 1, fades: 64, least: 0.25 };
// a notch shows this deep into its wall
const NOTCH_DEEP = 3;
// a pillar's face takes the light from this far under the line, and thinner than a bed does
const FACE = { under: 2, alpha: 0.55 };

// still water stays where it is; at a gallop it goes along with the scenery (`slide`, sim/gallop/)
export const goneBy = ({ slide = 0 }) => slide;

export function clipTo(run, { from, to }) {
  const span = { from: Math.max(run.from, from), to: Math.min(run.to, to) };

  return span.to > span.from ? span : null;
}

// a basin's water is seen only from where the scene's own picture no longer lies before it
export function seenOf(run) {
  const { from, hidden = 0 } = run.flood;

  return { ...run, from: Math.max(run.from, from + hidden) };
}

export function drawDown(context, image, { from, to, y, top, foot, shift }) {
  const painted = Math.min(foot, y + image.height - top);
  if (painted > y) {
    drawStrip(context, image, { from, to, y, top, rows: painted - y, shift });
  }

  const below = Math.max(y, painted);
  if (foot > below) {
    const size = [to - from, foot - below];
    context.drawImage(image, 0, image.height - 1, 1, 1, from, below, ...size);
  }
}

export function drawFace(context, { flood, from, to, row, lift }, { art, tick }) {
  const frame = clearFrame(art, 'flood', { look: flood.look, tick: tick + 7 });
  if (!frame || lift <= 0) {
    return;
  }

  const y = row - lift - CLEAR_LINES.flood;
  const shift = goneBy(flood);
  drawDown(context, frame.image, { from, to, y, top: 0, foot: DEPTH, shift });

  const glints = clearFrame(art, flood.glints, { tick: tick * GLINT_PACE });
  if (glints) {
    context.globalCompositeOperation = 'lighter';
    const at = { from, to, y: row - lift - CLEAR_LINES[flood.glints] };
    drawStrip(context, glints.image, { ...at, rows: lift + 1, shift });
    context.globalCompositeOperation = 'source-over';
  }
}

// what shows of a basin in the notches of the walls it ends against: its own water from the line
// down, shaded where the notch ends so it is never a flat bar against the brick
export function drawNotch(context, { flood, from, to, row, side }, { art, tick }) {
  const frame = clearFrame(art, 'flood', { look: flood.look, tick });
  if (frame) {
    const top = CLEAR_LINES.flood;
    drawDown(context, frame.image, { from, to, y: row, top, foot: DEPTH, shift: 0 });
    context.fillStyle = CLEAR_WATER_COLORS.shade;
    const x = side < 0 ? to - NOTCH_DEEP - 1 : from + NOTCH_DEEP;
    context.fillRect(x, row, 1, DEPTH - row);
  }
}

function drawTint(context, span, { flood, row, top, foot }, { art }) {
  const sheet = VIEW_HEIGHT - row > SHORE ? 'clear-depth' : 'clear-shore';
  const depth = clearFrame(art, sheet, { look: flood.look });
  if (!depth) {
    return;
  }

  const rows = { y: top, top: top - row, foot: Math.min(foot, DEPTH) };
  drawDown(context, depth.image, { ...span, ...rows, shift: goneBy(flood) });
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
      lit.push([span, { ...stretch, flood, row, top }]);
    }
  }

  context.globalCompositeOperation = 'lighter';
  lit.forEach(([span, stretch]) => drawCaustics(context, span, stretch, look));
  context.globalCompositeOperation = 'source-over';
  lit.forEach(([span, stretch]) => drawShade(painter, span, stretch));
}
