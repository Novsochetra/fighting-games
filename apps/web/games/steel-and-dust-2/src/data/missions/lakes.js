import { BOAT_KINDS, LAKE, BOAT_DECK_Y } from '../boats.js';

// the lake bed lies deeper than any raider sinks before the water closes over its head
const LAKE_BED = LAKE.level + 120;
// the boats of a convoy lie this far apart, a jump from one deck to the next
export const CONVOY_GAP = 26;

// a zone's `lake` is [from, to], offsets from its left wall: open water from bank to bank. Its `wash`
// is the color of the water (lake-washes.js), its `egrets` how far past the lake they are still seen,
// how near the far bank a hero who steps off early wades ashore unhurt (`landing`), and `loneStones`
// says its decks stand alone, with no way off them but a boat (left-behind.js)
export function carveLakes(zoneSpecs, zones, heights) {
  return zoneSpecs.flatMap((spec, index) => {
    if (!spec.lake) {
      return [];
    }

    const left = zones[index].left;
    const [from, to] = spec.lake;
    const span = {
      from: left + from,
      to: left + to,
      level: LAKE.level,
      lake: true,
      ...(spec.wash && { wash: spec.wash }),
      ...(spec.egrets !== undefined && { egrets: spec.egrets }),
      ...(spec.landing && { landing: spec.landing }),
      ...(spec.loneStones && { loneStones: true }),
    };

    heights.fill(LAKE_BED, span.from, span.to);

    return [span];
  });
}

// the zone's `boats` lie in a row from the near bank, the first moored against it, and all of them
// cross together until the lead boat's prow meets the far bank
function layoutConvoy(spec, zone) {
  const [from, to] = spec.lake;
  const kinds = spec.boats ?? [];
  const decks = kinds.map((kind) => BOAT_KINDS[kind].width);
  const length = decks.reduce((sum, width) => sum + width, 0) + CONVOY_GAP * (kinds.length - 1);
  const travel = to - from - length;
  let x = zone.left + from;

  return kinds.map((kind, i) => {
    const boat = {
      kind,
      x,
      y: BOAT_DECK_Y,
      width: decks[i],
      mooring: x + travel,
      phase: i,
      afloat: true,
    };
    x += decks[i] + CONVOY_GAP;

    return boat;
  });
}

export function layoutBoats(zoneSpecs, zones) {
  return zoneSpecs.flatMap((spec, index) => (spec.lake ? layoutConvoy(spec, zones[index]) : []));
}
