import { WORLD_SIZE } from '../../../data/fx-sprites.js';
import { isGoing } from '../../../sim/bosses/pressure-king/loose.js';
import { drawFxFrame } from '../../fx/fx-sheets.js';

export function drawLoose(painter, sheets, { duel }) {
  for (const piece of duel.loose) {
    if (!isGoing(piece) || (piece.time >> 2) % 2) {
      const { name, frame, x, y, facing } = piece;
      drawFxFrame(painter, sheets, {
        name,
        frame,
        x: Math.round(x),
        y: Math.round(y),
        facing,
        scale: WORLD_SIZE,
      });
    }
  }
}

// painted looking left, as all of his machine is
const turned = (facing) => -facing;

// behind the lower rim of the window as he climbs up in it
function aboveSill({ context }, { x, over }, draw) {
  context.save();
  context.beginPath();
  context.rect(Math.round(x) - 40, over - 80, 80, 80);
  context.clip();
  draw();
  context.restore();
}

export function drawPilot(painter, sheets, { duel: { pilot } }) {
  if (!pilot) {
    return;
  }

  const at = { x: Math.round(pilot.x), y: Math.round(pilot.y), facing: turned(pilot.facing) };
  const name = pilot.isInBubble ? 'kingBubble' : 'kingPilot';
  const frame = pilot.frame ?? 0;
  const draw = () => drawFxFrame(painter, sheets, { ...at, name, frame, scale: WORLD_SIZE });
  if (pilot.over) {
    aboveSill(painter, pilot, draw);
    return;
  }

  draw();
}
