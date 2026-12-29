import { onScreen } from '../flood/flood-runs.js';
import { drawStrip } from '../flood/water-sheet.js';
import { CLEAR_LINES, clearFrame } from './clear-art.js';
import { drawShade } from './clear-into.js';
import { goneBy } from './clear-sheets.js';

// the far water: how far over the level it lies, how it follows the road, the rows of it seen, how it
// slides, px a tick, and how much of a gallop's rush it goes by with
const FAR = { lift: 8, parallax: 0.45, rows: 22, pace: 0.04, rushes: 0.9 };

// over the feet of the near scenery, on the screen and not in the world
export function drawFar(painter, runs, { art, tick, cameraX }) {
  const drift = Math.floor(tick * FAR.pace) - Math.floor(cameraX * FAR.parallax);
  for (const run of runs) {
    const { flood } = run;
    const frame = clearFrame(art, 'flood-back', { look: flood.look, tick });
    if (!frame) {
      continue;
    }

    const { row, lift } = run;
    const place = onScreen(run, cameraX);
    const top = row - lift - FAR.lift;
    const shift = drift + Math.round(goneBy(flood) * FAR.rushes);
    const y = top - CLEAR_LINES['flood-back'];
    drawStrip(painter.context, frame.image, { ...place, y, shift, rows: FAR.rows });
    drawShade(painter, place, { flood, top, foot: top + FAR.lift });
  }
}
