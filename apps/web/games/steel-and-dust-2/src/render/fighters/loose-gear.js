import { drawBoardCracks } from './board-cracks.js';
import { drawEnemyFrame } from './enemy-sprites.js';

// it blinks out in its last ticks
const BLINK = 40;

export function drawGear(painter, sheets, { sprite: id, x, y, facing, piece, frame, hits }) {
  const at = { id, frame: [piece, frame], x, y, facing };
  drawEnemyFrame(painter, sheets, at);
  drawBoardCracks(painter, sheets, { hits, at });
}

// what drifts in the lake of a gallop is drawn with that (scene/gallop/afloat.js)
export function drawLooseGear(painter, effects, sheets) {
  for (const gear of effects) {
    const leaving = gear.duration - gear.time < BLINK && gear.time % 8 < 3;
    if (gear.kind !== 'gear' || gear.afloat || leaving) {
      continue;
    }

    drawGear(painter, sheets, gear);
  }
}
