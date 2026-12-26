import { BASIN } from '../../data/basins.js';
import { FLOOD } from '../../data/flood.js';
import { floodAt, surfaceAt } from '../../data/missions/floods.js';
import { waterAt } from '../../data/missions/moats.js';
import { groundAt } from '../../data/missions/terrain.js';

const STEP = 2;

function floorsAt(terrain, x) {
  const decks = terrain.platforms.filter((deck) => x >= deck.x && x <= deck.x + deck.width);

  return [...(waterAt(terrain, x) ? [] : [groundAt(terrain, x)]), ...decks.map(({ y }) => y)];
}

// the lowest floor at x that is a way out of a water standing at `row`: never down in the empty
// basin beside it, nor in another water, nor higher over his own than `highest`
function footingAt(terrain, x, { row, highest }) {
  const near = surfaceAt(terrain, x) ?? Infinity;
  const floors = floorsAt(terrain, x).filter(
    (y) => y <= Math.min(row, near) + FLOOD.ankle && row - y <= highest,
  );

  return floors.length ? Math.max(...floors) : null;
}

function standsClear(terrain, x, look) {
  const y = footingAt(terrain, x, look);
  const ends = [x - FLOOD.edge, x + FLOOD.edge].map((end) => footingAt(terrain, end, look));

  return y !== null && ends.every((end) => end !== null && Math.abs(end - y) <= FLOOD.edge)
    ? y
    : null;
}

function search(terrain, { x, min, max }, look) {
  for (let step = 0; step <= BASIN.reach; step += STEP) {
    // the way on counts for half the distance of the way back, as at every other water
    for (const spot of [x + step, x - step / 2]) {
      const y = spot >= min && spot <= max ? standsClear(terrain, spot, look) : null;
      if (y !== null) {
        return { x: spot, y, side: Math.sign(spot - x) || 1 };
      }
    }
  }

  return null;
}

// a basin with a `bank` of its own is only climbed out of there
const heldTo = ({ bank, from }, body) =>
  bank === 'left' ? { ...body, max: Math.min(body.max, from) } : body;

// the nearest way out of a basin, over its low wall if it has one, or null for a body in no basin.
// Heights are taken from the basin's own water, as the ground round it stands far over the zone's
export function basinShore(terrain, body) {
  const basin = floodAt(terrain, body.x);
  if (!basin?.basin) {
    return null;
  }

  const row = surfaceAt(terrain, body.x);
  const held = heldTo(basin, body);
  const shore =
    search(terrain, held, { row, highest: FLOOD.climb }) ??
    search(terrain, held, { row, highest: Infinity });

  return shore && { ...shore, costs: basin.costs };
}
