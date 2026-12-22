import { FLOOD } from '../../data/flood.js';
import { waterAt } from '../../data/missions/moats.js';
import { groundAt, highestSurfaceAt } from '../../data/missions/terrain.js';

// a zone's water lies from the middle of the road before it to the middle of the road after, as
// its tiles do; a road a ride carries the heroes over belongs to neither
function spanOf(zones, index) {
  const [before, zone, after] = [zones[index - 1], zones[index], zones[index + 1]];
  const start = before ? (before.right + zone.left) / 2 : -Infinity;
  const end = after ? (zone.right + after.left) / 2 : Infinity;

  return {
    from: before?.exit ? before.right : start,
    to: zone.exit && after ? zone.right : end,
    // where the road is walked on, the waters of two zones run into each other
    joined: { before: Boolean(before && !before.exit), after: Boolean(after && !zone.exit) },
  };
}

// a wave fought on a boat has no floor for the water to mind
function floorOf(terrain, x) {
  const water = waterAt(terrain, x);
  const y = water ? highestSurfaceAt(terrain, x) : groundAt(terrain, x);

  return water && y === groundAt(terrain, x) ? -Infinity : y;
}

// the water never comes deeper than the ankles over the floor of a wave still to be fought, and it
// does not go down again, so with so many waves behind it is held under the lowest floor ahead
const limitsOf = (floors) =>
  [...floors, null].map((_, done) => Math.max(-Infinity, ...floors.slice(done)) - FLOOD.ankle);

function floodOf(mission, zone, index) {
  const floors = zone.flood.floors ?? zone.waves.map(({ at }) => floorOf(mission.terrain, at));
  const limits = limitsOf(floors);
  const level = Math.max(zone.flood.levels[0], limits[0]);

  return {
    ...zone.flood,
    ...spanOf(mission.zones, index),
    zone: index,
    // its colours are its scene's (`floodLooks` in the theme)
    look: zone.scene,
    boss: Boolean(zone.boss),
    lake: Boolean(zone.lake),
    floors,
    limits,
    places: zone.waves.map(({ at }) => at),
    leave: zone.exit?.x ?? zone.right,
    level,
    target: level,
    fought: 0,
    surge: null,
    stirs: [],
  };
}

export const hasFlood = (mission) => mission.zones.some((zone) => zone.flood);

export function createFloods(mission) {
  return mission.zones.flatMap((zone, index) =>
    zone.flood ? [floodOf(mission, zone, index)] : [],
  );
}
