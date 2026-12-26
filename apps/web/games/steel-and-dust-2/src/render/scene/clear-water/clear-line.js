import { drawStrip } from '../flood/water-sheet.js';
import { CLEAR_LINES, clearFrame } from './clear-art.js';
import { GLINT_PACE, clipTo, goneBy } from './clear-sheets.js';
import { brokenLine } from './line-cuts.js';

// rows under the line that the sun still glitters on
const GLITTER = 12;

export function linesOf(stretches, row) {
  const lines = [];
  for (const { from, to, top } of stretches.filter((stretch) => stretch.top <= row)) {
    const last = lines[lines.length - 1];
    if (last?.to === from && last.top === top) {
      last.to = to;
    } else {
      lines.push({ from, to, top });
    }
  }

  return lines;
}

function drawGlitter(context, span, { flood, row }, { art, tick }) {
  const glints = clearFrame(art, flood.glints, { tick: tick * GLINT_PACE });
  if (glints) {
    context.globalCompositeOperation = 'lighter';
    const shift = goneBy(flood);
    drawStrip(context, glints.image, { ...span, y: row + 1, top: 2, rows: GLITTER, shift });
    context.globalCompositeOperation = 'source-over';
  }
}

export function drawLine(context, { run, lines, things }, { art, tick }) {
  const { flood, row } = run;
  const shift = goneBy(flood);
  for (const line of lines) {
    const span = clipTo(run, line);
    for (const { meets, ...part } of span ? brokenLine(span, things) : []) {
      const name = meets ? 'clear-meets' : 'clear-line';
      const frame = clearFrame(art, name, { look: flood.look, tick });
      if (frame) {
        drawStrip(context, frame.image, { ...part, y: row - CLEAR_LINES[name], shift });
      }

      if (!meets) {
        drawGlitter(context, part, run, { art, tick });
      }
    }
  }
}
