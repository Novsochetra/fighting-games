import { drawBoats } from './boats.js';
import { drawBowSprays } from './bow-sprays.js';

// the raiders' far lane first, its spray with it, then the convoy's hulls over both: a raider's
// spray lies under the decks in front of it, never on them
export function drawBoatLanes(painter, { game, cameraX, boatSheets, lakeSheets }) {
  for (const raiders of [true, false]) {
    const boats = (game.boats ?? []).filter((boat) => Boolean(boat.raiders) === raiders);
    drawBoats(painter, { boats, cameraX, sheets: boatSheets, tick: game.tickCount });
    drawBowSprays(painter, { game, sheets: lakeSheets, cameraX, raiders });
  }
}
