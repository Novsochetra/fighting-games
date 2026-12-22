import { BOAT_KINDS } from '../../data/boats.js';
import { washOf } from '../../data/lake-washes.js';
import { drawBoats } from './boats.js';
import { drawBowSprays } from './bow-sprays.js';
import { drawFerryRope } from './ferry-rope.js';
import { drawLights } from './scene-lights.js';

function drawBoatLights(context, { boats, halo, tick }) {
  for (const boat of boats) {
    const { lights = [], deckLeft, topY } = BOAT_KINDS[boat.kind];
    const placed = lights.map(([x, y]) => [x, boat.y - topY + y]);
    drawLights(context, { halo, lights: placed, x: Math.round(boat.x - deckLeft), tick });
  }
}

// the raiders' far lane first, its spray with it, then the convoy's hulls over both: a raider's
// spray lies under the decks in front of it, never on them
export function drawBoatLanes(painter, { game, cameraX, boatSheets, lakeSheets, landings, halo }) {
  const tick = game.tickCount;
  const wash = washOf(game.terrain?.water);
  for (const raiders of [true, false]) {
    const boats = (game.boats ?? []).filter((boat) => Boolean(boat.raiders) === raiders);
    if (!raiders) {
      drawFerryRope(painter, { boats, landings, cameraX, tick });
    }

    drawBoats(painter, { boats, cameraX, sheets: boatSheets, tick, wash });
    drawBowSprays(painter, { game, sheets: lakeSheets, cameraX, raiders });
    drawBoatLights(painter.context, { boats, halo, tick });
  }
}
