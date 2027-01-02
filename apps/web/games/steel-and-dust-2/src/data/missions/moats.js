import { GROUND_Y, VIEW_HEIGHT } from '../../config.js';
import { floodsGap } from './basins-layout.js';

// the water lies at the foot of the pit the breach cuts, just under the bottom of the screen and
// deeper than the hardest shake lifts the screen, so all that is ever seen of it is the splash a
// body throws up as it falls in
export const MOAT_LEVEL = VIEW_HEIGHT + 8;
// the bed lies deeper than any raider sinks before the water closes over its head, so nothing
// ever lands on it
const MOAT_BED = MOAT_LEVEL + 120;
// a pool's water is seen: it lies this little under the road, in the gaps between its piers
export const POOL_LEVEL = GROUND_Y + 12;

// whether a floor lies under the water a zone's `shallows` show at that spot; waded ones (`wade`) stand at a line of
// their own, and rings and spray are all that rises there (wading.js)
export const isUnderShallows = ({ shallows = [] }, { x, floor }) =>
  floor > POOL_LEVEL && shallows.some(({ from, to, wade }) => !wade && x >= from && x < to);

// on a road that `wades`, the shallows come over the feet of whoever stands in them
export const standsInWater = (mission, spot) =>
  Boolean(mission.wades) && isUnderShallows(mission, spot);

// a zone's `moats` are [from, to] offsets from its left wall, cut through the road to the water,
// or [from, to, 'air'], a gap with nothing under it but the far scenery, or [from, to, 'pool'], a
// gap whose water is seen, just under the road; its `gullies` are cut the same way, but the hero
// can walk off their edge (`gully`), and one written [from, to, 'pool', 'onward'], or 'air' in place of
// 'pool', always lets him out on its far bank, as the way back may be gone with its bridge; any
// other word there on a pool is the color of its water (lake-washes.js)
function carveSpan(left, [from, to, look, art], { gully, flooded }) {
  const span = { from: left + from, to: left + to, level: MOAT_LEVEL, gully };
  if (look === 'air') {
    Object.assign(span, { air: true }, art && (art === 'onward' ? { onward: true } : { art }));
  }

  if (look === 'pool') {
    Object.assign(
      span,
      { pool: true, level: POOL_LEVEL },
      art && (art === 'onward' ? { onward: true } : { wash: art }),
    );
  }

  // in a flooded zone a gap has no water of its own: the flood fills it and has rules of its own
  if (flooded) {
    Object.assign(span, { pool: false, air: true, level: Infinity });
  }

  return span;
}

export function carveMoats(zoneSpecs, zones, heights) {
  return zoneSpecs.flatMap((spec, index) => {
    const left = zones[index].left;
    const carve = (gully) => (gap) =>
      carveSpan(left, gap, { gully, flooded: floodsGap(spec.flood, gap) });
    const spans = [
      ...(spec.moats ?? []).map(carve(false)),
      ...(spec.gullies ?? []).map(carve(true)),
    ];

    for (const span of spans) {
      heights.fill(MOAT_BED, span.from, span.to);
    }

    return spans;
  });
}

// a terrain built by hand, as in a test, has no water at all
export function waterAt(terrain, x) {
  return terrain.water?.find((span) => x >= span.from && x < span.to) ?? null;
}

export function waterBetween(terrain, fromX, toX) {
  return terrain.water?.some((span) => span.from < toX && span.to > fromX) ?? false;
}
