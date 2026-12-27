import { GROUND_Y } from '../../config.js';
import { BOAT_KINDS, DRY_BED, LAKE, BOAT_DECK_Y, crossesAlone } from '../boats.js';

// the lake bed lies deeper than any raider sinks before the water closes over its head; what dresses a
// stretch under a lake stands on it, so its lift counts from this row (`onLakeBed`)
export const LAKE_BED = LAKE.level + 120;
// the boats of a convoy lie this far apart, a jump from one deck to the next
export const CONVOY_GAP = 26;

// the lift of a piece of dressing over a lake that stands `rise` over the road's line, or as far under it
export const onLakeBed = (rise = 0) => LAKE_BED - GROUND_Y + rise;

// the row the decks of a zone's boats stand on, `deck` over the road
const deckRow = ({ deck = 0 }) => BOAT_DECK_Y - deck;

// a zone's `lake` is [from, to], offsets from its left wall: open water from bank to bank, or, on a
// `dry` one, its bare bed, with dust where the water was. Its `wash` is the color of the water
// (lake-washes.js), its `egrets` how far past the lake they are still seen, how near the far bank a hero
// who steps off early wades ashore unhurt (`landing`), and `loneStones` says its decks stand alone, with
// no way off them but a boat (left-behind.js). On one with a `bedFall` ({ lies, dry, wet }) a hero who
// falls lies on the bed so many ticks, in a burst of the strip `dry` or, in a pool, `wet`, and leaps back
// aboard (bed-fall.js). One crossed on a boat that waits for everybody has the row of that deck for its
// `footing` (terrain.js)
function lakeSpan(spec, left) {
  const { lake, boats = [], wash, egrets, landing, loneStones, bedFall } = spec;
  const [from, to] = lake;

  return {
    from: left + from,
    to: left + to,
    level: LAKE.level,
    lake: true,
    ...(spec.dry && { level: DRY_BED.level, dry: true }),
    ...(crossesAlone(boats) && { footing: deckRow(spec) }),
    ...(wash && { wash }),
    ...(egrets !== undefined && { egrets }),
    ...(landing && { landing }),
    ...(loneStones && { loneStones: true }),
    ...(bedFall && { bedFall }),
  };
}

export function carveLakes(zoneSpecs, zones, heights) {
  return zoneSpecs.flatMap((spec, index) => {
    if (!spec.lake) {
      return [];
    }

    const span = lakeSpan(spec, zones[index].left);
    heights.fill(LAKE_BED, span.from, span.to);

    return [span];
  });
}

// where a boat goes at another pace: `wallow` is [from, to, speed], and its feet splash there
const wallowOn = ([from, to, speed], left) => ({ from: left + from, to: left + to, speed });

const spanOn = ([from, to], left) => ({ from: left + from, to: left + to });

// what a boat of the zone finds on its way: `wallow`, a pool it wades through, `puddles`, water it only treads in
// ([[from, to], ...]), and `drinks`, water where it lands
const watersOn = ({ wallow, puddles, drinks }, left) => ({
  ...(wallow && { wallow: wallowOn(wallow, left) }),
  ...(puddles && { puddles: puddles.map((puddle) => spanOn(puddle, left)) }),
  ...(drinks && { drinks }),
});

// the zone's `boats` lie in a row from the near bank, the first moored against it, and all of them
// cross together until the lead boat's prow meets the far bank. Each lake's boats are a `convoy` of
// their own; their decks may stand higher over the road (`deck`)
function layoutConvoy(spec, zone, convoy) {
  const [from, to] = spec.lake;
  const kinds = spec.boats ?? [];
  const decks = kinds.map((kind) => BOAT_KINDS[kind].width);
  const length = decks.reduce((sum, width) => sum + width, 0) + CONVOY_GAP * (kinds.length - 1);
  const travel = to - from - length;
  let x = zone.left + from;

  return kinds.map((kind, i) => {
    const { brink } = BOAT_KINDS[kind];
    const boat = {
      kind,
      x,
      y: deckRow(spec),
      width: decks[i],
      mooring: x + travel,
      phase: i,
      convoy,
      afloat: true,
      ...(brink && { brink }),
      ...(spec.dry && { dry: true }),
      ...watersOn(spec, zone.left),
    };
    x += decks[i] + CONVOY_GAP;

    return boat;
  });
}

export function layoutBoats(zoneSpecs, zones) {
  return zoneSpecs.flatMap((spec, index) =>
    spec.lake ? layoutConvoy(spec, zones[index], index) : [],
  );
}
