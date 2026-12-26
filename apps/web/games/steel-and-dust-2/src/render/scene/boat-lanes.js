import { BOAT_KINDS } from '../../data/boats.js';
import { washOf } from '../../data/lake-washes.js';
import { missionOf } from '../../sim/stage/mission.js';
import { drawBoats } from './boats.js';
import { ridersInside } from './boat-riders.js';
import { drawBowSprays } from './bow-sprays.js';
import { drawFerryRope } from './ferry-rope.js';
import { drawPullers } from './gallop/pullers.js';
import { drawLights } from './scene-lights.js';

// a boat's lamp lights what is about it, as a landing's does
function drawBoatLights(context, { boats, halo, tick }) {
  for (const boat of boats) {
    const { lights = [], deckLeft, topY } = BOAT_KINDS[boat.kind];
    const placed = lights.map(([x, y]) => [x, boat.y - topY + y]);
    drawLights(context, { halo, lights: placed, x: Math.round(boat.x - deckLeft), tick });
  }
}

// a rope that runs behind all that stands in the water (`behind` on its boat's `rope`)
export function drawBehindDecks(painter, { game, cameraX }) {
  const { landings } = missionOf(game);
  const tick = game.tickCount;
  drawFerryRope(painter, { boats: game.boats, landings, cameraX, tick, behind: true });
}

// the raiders' rafts of the Gallop a row at a time, the farthest first, each with the water it throws up
// and whoever draws it: a far one's foam never lies over who swims nearer
function rowsOf({ gallop }, boats, raiders) {
  if (!gallop || !raiders) {
    return [boats];
  }

  const rows = [...new Set(boats.map(({ y }) => y))].sort((first, second) => first - second);

  return rows.map((row) => boats.filter(({ y }) => y === row));
}

function drawRow(painter, boats, { game, drawRider, ...look }) {
  for (const boat of boats) {
    for (const rider of ridersInside(game, boat)) {
      drawRider(rider);
    }

    drawBoats(painter, { boats: [boat], ...look });
  }
}

// the raiders' far lane first, its spray with it, then the convoy's hulls over both: a raider's
// spray lies under the decks in front of it, never on them. `drawRiders` draws who stands on the rafts
// of that lane, under the convoy's hulls too
export function drawBoatLanes(painter, { game, cameraX, ...looks }) {
  const { boatSheets, lakeSheets, landings, halo, drawRider, drawRiders } = looks;
  const tick = game.tickCount;
  const wash = washOf(game.terrain?.water);
  for (const raiders of [true, false]) {
    const boats = (game.boats ?? []).filter((boat) => Boolean(boat.raiders) === raiders);
    if (!raiders) {
      drawFerryRope(painter, { boats, landings, cameraX, tick });
    }

    for (const row of rowsOf(game, boats, raiders)) {
      drawRow(painter, row, { game, drawRider, cameraX, sheets: boatSheets, tick, wash });
      drawPullers(painter, {
        ...{ game, boats: row, raiders, boatSheets, cameraX, tick },
        sheets: lakeSheets,
      });
    }

    drawBowSprays(painter, { game, sheets: lakeSheets, cameraX, raiders });
    if (raiders) {
      drawRiders?.();
    }

    drawBoatLights(painter.context, { boats, halo, tick });
  }
}
