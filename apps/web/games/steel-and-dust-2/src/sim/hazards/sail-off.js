import { BOAT } from '../../data/boats.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { takeDecks } from './boat-roofs.js';

// over clear water by day an empty boat is not let founder: it is poled away in sight, a stroke
// quicker at a time, till the screen's edge has it, and nobody boards it as it goes. It always goes
// back down the road: the other way the screen moves on with it, and a landing may come up out of the
// water before its bow
export const SAIL_OFF = { speed: 2, stroke: 0.045 };

export function sailOff(game, boat) {
  if (boat.off === undefined) {
    takeDecks(game, boat);
    boat.off = 0;
  }

  boat.off += 1;
  boat.x -= Math.min(SAIL_OFF.speed, boat.off * SAIL_OFF.stroke);
  boat.gone = boat.x + boat.width < screenEdges(game).left - BOAT.offScreen;
}
