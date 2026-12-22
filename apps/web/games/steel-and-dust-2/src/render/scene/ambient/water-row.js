import { GROUND_Y } from '../../../config.js';
import { floodLevelAt } from '../../../sim/stage/flood-level.js';
import { waterAt } from '../../../sim/stage/terrain.js';

const isSeen = (span) => Boolean(span?.pool || span?.lake);

// the flood lies before the whole road, dry ground and all; null where the zone has none
export function floodRowAt(game, worldX) {
  const rise = game ? floodLevelAt(game, worldX) : null;

  return rise === null ? null : Math.round(GROUND_Y - rise);
}

function ownRowAt(game, worldX) {
  const span = game?.terrain ? waterAt(game.terrain, worldX) : null;

  return isSeen(span) ? span.level : null;
}

// the screen row of the water seen over a spot of the road (the flood, or a pool's or a lake's own),
// or null where there is none; a moat's water lies under the screen, so it counts as none
export function waterRowAt(game, worldX) {
  const rows = [floodRowAt(game, worldX), ownRowAt(game, worldX)].filter((row) => row !== null);

  return rows.length ? Math.min(...rows) : null;
}
