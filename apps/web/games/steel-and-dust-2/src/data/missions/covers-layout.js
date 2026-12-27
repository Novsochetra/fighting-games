import { groundAt, highestSurfaceAt } from './terrain.js';

function floorOf(terrain, x, where) {
  if (where === 'top') {
    return highestSurfaceAt(terrain, x);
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

// and one standing on legs (a sail on its frame) lets its raider rise from `rise` px over its foot,
// so his feet never show under it; one standing before a deck's legs stays in `front` of them; and one
// open under its load hides him up to its `crest`, so many px over its foot, until he is down again
const stirOf = ({ stir, sprung, rise, front, crest }) =>
  stir
    ? {
        stir,
        ...(sprung && { sprung }),
        ...(rise && { rise }),
        ...(front && { front }),
        ...(crest && { crest }),
      }
    : {};

export function layoutCovers(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.covers ?? []).map(([offset, piece, { width, height, where, tuft = null, ...stir }]) => {
      const x = zones[index].left + offset;
      const y = floorOf(terrain, x, where);

      return { x, y, halfWidth: width / 2, height, piece, tuft, ...stirOf(stir) };
    }),
  );
}
