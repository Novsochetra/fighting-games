import { groundAt } from './terrain.js';

function topAt(terrain, x) {
  const decks = terrain.platforms.filter((deck) => x >= deck.x && x <= deck.x + deck.width);

  return Math.min(groundAt(terrain, x), ...decks.map((deck) => deck.y));
}

function floorOf(terrain, x, where) {
  if (where === 'top') {
    return topAt(terrain, x);
  }

  return groundAt(terrain, x) - (typeof where === 'number' ? where : 0);
}

// a zone's `covers` are [offset, piece, { width, height, where, tuft }]: a solid thing on the road
// a raider can hide behind (an ox-cart, a fallen lintel), drawn as the dressing piece it names and
// standing where a piece of dressing would (`where`); `width` and `height` are how much of the road
// it hides behind and where a blow lands on it, and `tuft` [dx, dy] moves a hidden raider's tell
// off the middle of its top
export function coverDress(spec) {
  return (spec.covers ?? []).map(([offset, piece, { where } = {}]) =>
    where === undefined ? [offset, piece] : [offset, piece, where],
  );
}

export function layoutCovers(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.covers ?? []).map(([offset, piece, { width, height, where, tuft = null }]) => {
      const x = zones[index].left + offset;

      return { x, y: floorOf(terrain, x, where), halfWidth: width / 2, height, piece, tuft };
    }),
  );
}
