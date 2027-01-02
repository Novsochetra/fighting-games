import { GROUND_Y } from '../../config.js';
import { carveLakes } from './lakes.js';
import { carveMoats } from './moats.js';
import { layoutCeilings } from './tile-layout.js';

// a flat road has no height table at all, so every flat mission keeps the old arithmetic exactly
export const FLAT_TERRAIN = Object.freeze({
  heights: null,
  platforms: Object.freeze([]),
  water: Object.freeze([]),
});

// the height of the road under a spot; the ends of the road hold their heights beyond it
export function groundAt(terrain, x) {
  const heights = terrain.heights;
  if (!heights) {
    return GROUND_Y;
  }

  const column = Math.floor(x);
  if (column < 0) {
    return heights[0];
  }

  return column < heights.length ? heights[column] : heights[heights.length - 1];
}

export function highestSurfaceAt(terrain, x) {
  const decks = (terrain.platforms ?? []).filter((deck) => x >= deck.x && x <= deck.x + deck.width);

  return Math.min(groundAt(terrain, x), ...decks.map((deck) => deck.y));
}

// a zone's `ground` is [offset from its left wall, rise above the road] points joined by straight
// slopes; the same offset twice is a sheer step whose new height starts on that column. Offsets may
// be negative to reach back onto the road
function pointsOf(zone, spec) {
  return spec.ground.map(([offset, rise]) => [zone.left + offset, GROUND_Y - rise]);
}

function raise(heights, [fromX, fromY], [toX, toY]) {
  for (let x = Math.max(0, fromX); x <= Math.min(heights.length - 1, toX); x++) {
    const progress = toX === fromX ? 1 : (x - fromX) / (toX - fromX);
    heights[x] = Math.round(fromY + (toY - fromY) * progress);
  }
}

function layoutHeights(zoneSpecs, zones, length) {
  const heights = new Int16Array(length + 1).fill(GROUND_Y);
  zoneSpecs.forEach((spec, index) => {
    const points = spec.ground ? pointsOf(zones[index], spec) : [];
    for (let i = 1; i < points.length; i++) {
      raise(heights, points[i - 1], points[i]);
    }
  });

  return heights;
}

// a tile deck's depth, a deck no one drops through (`solid`: a bridge, the trunk), which is afloat
// as a boat's deck is, one drawn by the block it stands on, not by itself (`bare`), and one whose
// legs stop that far over the ground (`legsUp`), lifted with the deck in the map tour's editor; a
// `roof` is a road over another, which raiders leap up onto from under it, and one that `floats`
// rides its zone's flood, that many pixels over it (sim/hazards/flood-decks.js); feet on a deck
// step up onto a `tread` beside it, as they do on the ground's own (a leaning trunk)
function deckExtras({ depth, solid, bare, hung, legsUp, roof, floats, sinks, tread }) {
  return {
    ...(depth && { depth }),
    ...(solid && { afloat: true }),
    ...(bare && { bare }),
    ...(hung && { hung }),
    ...(legsUp && { legsUp }),
    ...(roof && { roof }),
    ...(floats !== undefined && { floats }),
    ...(sinks && { sinks }),
    ...(tread && { tread }),
  };
}

// one that `bob`s lifts and sinks with the boat it is the deck of, `bobAt` its time
// (sim/hazards/bobbing-decks.js)
const bobExtras = ({ bob, bobAt }) => (bob ? { bob, bobAt } : {});

// a platform's rise is measured from the ground under its left end, or its `top` from the road; its
// `art` is the picture it shows, where that is not its kind's own
function layoutPlatforms(zoneSpecs, zones, heights) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.platforms ?? []).map(({ at, width, rise, kind, art, ...deck }) => {
      const x = zones[index].left + at;
      const y = deck.top === undefined ? heights[x] - rise : GROUND_Y - deck.top;

      return { x, y, width, kind, ...deckExtras(deck), ...bobExtras(deck), ...(art && { art }) };
    }),
  );
}

export function layoutTerrain(zoneSpecs, zones, length) {
  if (
    !zoneSpecs.some(
      (spec) => spec.ground || spec.platforms || spec.moats || spec.gullies || spec.lake,
    )
  ) {
    return FLAT_TERRAIN;
  }

  const heights = layoutHeights(zoneSpecs, zones, length);
  const water = [
    ...carveMoats(zoneSpecs, zones, heights),
    ...carveLakes(zoneSpecs, zones, heights),
  ];

  const platforms = layoutPlatforms(zoneSpecs, zones, heights);
  const ceilings = layoutCeilings(zoneSpecs, zones);

  // a road with no solid blocks over it keeps the terrain it always had
  return ceilings.length ? { heights, platforms, water, ceilings } : { heights, platforms, water };
}
