import { COVER } from '../../../data/gallop-scenery.js';
import { coverX } from '../../../sim/gallop/isle.js';
import { drawFeetFoam } from './foot-foam.js';
import { drawFrameInTheLake } from './in-the-lake.js';

// the tree that passes before the island while it changes
export function drawCover(painter, { gallop, sheets, cameraX, tick }) {
  if (!gallop.cover) {
    return;
  }

  const x = Math.round(cameraX + coverX(gallop));
  const frame = gallop.cover.stage - 1;
  const { y, sunk, feet } = COVER;
  drawFrameInTheLake(painter.context, sheets, {
    name: 'npCovers',
    frame,
    x,
    water: y,
    sunk: sunk[frame],
    tick,
  });
  drawFeetFoam(painter, { x, feet: feet[frame], y, tick });
}
