import { VIEW_HEIGHT } from '../../../config.js';
import { lastOf } from '../../../lib/lists.js';
import { onScreen } from '../flood/flood-runs.js';
import { drawStrip } from '../flood/water-sheet.js';
import { clearFrame } from './clear-art.js';

// the water nearest the viewer: how far under the line it begins, no more than `rows` of it at the
// screen's foot, and none till the road's own is `from` rows deep there
const NEAR = { parallax: 1.15, under: 16, rows: 30, from: 34 };

// under a roof the road's own water is dark all the way down
const isNear = ({ flood, row }) => !flood.shade && row <= VIEW_HEIGHT - NEAR.from;

function nearStretches(runs) {
  const stretches = [];
  for (const { flood, from, to, row } of runs.filter(isNear)) {
    const y = Math.max(row + NEAR.under, VIEW_HEIGHT - NEAR.rows);
    const last = lastOf(stretches);
    if (last?.y === y && last.flood === flood && last.to === from) {
      last.to = to;
    } else {
      stretches.push({ flood, from, to, y });
    }
  }

  return stretches;
}

// along the foot of the screen, on the screen and not in the world
export function drawNear(painter, runs, { art, tick, cameraX }) {
  const water = clearFrame(art, 'flood-near', { tick });
  if (!water) {
    return;
  }

  const shift = Math.floor(-cameraX * NEAR.parallax);
  for (const { y, ...stretch } of nearStretches(runs)) {
    drawStrip(painter.context, water.image, { ...onScreen(stretch, cameraX), y, shift });
  }
}
