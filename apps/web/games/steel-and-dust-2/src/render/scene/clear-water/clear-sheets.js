import { CLEAR_WATER_COLORS } from '../../../art/clear-water-colors.js';
import { VIEW_HEIGHT } from '../../../config.js';
import { drawStrip } from '../flood/water-sheet.js';
import { CLEAR_LINES, clearFrame } from './clear-art.js';

// the water carries on this far under the screen, as a ride shows a zone's ground below its foot
export const DEPTH = VIEW_HEIGHT * 3;
export const GLINT_PACE = 0.8;
// a notch shows this deep into its wall
const NOTCH_DEEP = 3;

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
    if (flood.open) {
      return;
    }

    context.fillStyle = CLEAR_WATER_COLORS.shade;
    const x = side < 0 ? to - NOTCH_DEEP - 1 : from + NOTCH_DEEP;
    context.fillRect(x, row, 1, DEPTH - row);
  }
}
