import { BOAT_KINDS } from '../../data/boats.js';
import { washOf } from '../../data/lake-washes.js';
import { currentZone, missionOf } from '../../sim/stage/mission.js';
import { drawBurstsUnderfoot } from '../fx/summons.js';
import { farSideFirst, inFarLane } from './boat-pictures.js';
import { drawBoatsReady } from './boat-ready.js';
import { ridersInside } from './boat-riders.js';
import { drawBoatShades } from './boat-shade.js';
import { drawGatePanel } from './bc-boats/stone-boats.js';
import { drawBoats } from './boats.js';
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

// whoever stands inside a boat is drawn before its hull (`drawRider`)
function drawHulls(painter, boats, { game, drawRider, ...look }) {
  for (const boat of farSideFirst(boats)) {
    for (const rider of ridersInside(game, boat)) {
      drawRider(rider);
    }

    drawBoats(painter, { boats: [boat], ...look });
  }
}

// one lane of the water: the raiders' far one, or the convoy's with the carts that chase it
function drawLane(painter, raiders, { game, cameraX, tick, wash, looks }) {
  const { boatSheets, lakeSheets, landings, halo, drawRider, drawRiders } = looks;
  const lane = (game.boats ?? []).filter((boat) => inFarLane(boat) === raiders);
  const boats = lane.filter((boat) => Boolean(boat.raiders) === raiders);
  if (!raiders) {
    drawFerryRope(painter, { boats, landings, cameraX, tick });
  }

  for (const row of rowsOf(game, lane, raiders)) {
    drawHulls(painter, row, { game, drawRider, cameraX, sheets: boatSheets, tick, wash });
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
  if (!raiders) {
    drawBoatsReady(painter, { boats, tick });
  }
}

// the raiders' far lane first, its spray with it, then the convoy's hulls over both: a raider's
// spray lies under the decks in front of it, never on them. `drawRiders` draws who stands on the rafts
// of that lane, under the convoy's hulls too
export function drawBoatLanes(painter, { game, cameraX, ...looks }) {
  const { fxSheets } = looks;
  const tick = game.tickCount;
  const wash = washOf(game.terrain?.water);
  const roads = game.stage && currentZone(game)?.tiles?.materials;
  drawBoatShades(painter, { boats: game.boats, cameraX, sheets: fxSheets, roads });
  drawBurstsUnderfoot(painter, game.summons ?? [], fxSheets);

  drawGatePanel(painter, { boats: game.boats, sheets: looks.boatSheets, tick, cameraX });
  for (const raiders of [true, false]) {
    drawLane(painter, raiders, { game, cameraX, tick, wash, looks });
  }
}
