import { GROUND_Y } from '../../config.js';
import { POOL_LEVEL } from './moats.js';
import { groundAt } from './terrain.js';

// the deepest floor under it, where its water ends
function footOf(terrain, { from, to }) {
  let foot = 0;
  for (let x = from; x < to; x++) {
    foot = Math.max(foot, groundAt(terrain, x));
  }

  return foot + 1;
}

const wadeOf = (terrain, span, { wade, rise, water, dashed }) => ({
  wade,
  level: rise === undefined ? POOL_LEVEL : GROUND_Y - rise,
  foot: footOf(terrain, span),
  ...(water && { water }),
  ...(dashed && { dashed }),
});

// a zone's `shallows` are [from, to] offsets where its ground stands in seen water (a moat's
// causeway): the water lies over its foot there, as in its pools. One written [from, to, { wade }] is
// waded: whoever walks there goes at that share of his pace. Its water stands as high as a pool's, or
// at `rise` over the road, down to its own floor, in the pools' colours or in those its theme keeps
// under `water`, its line whole or in lengths (`dashed`)
export function layoutShallows(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.shallows ?? []).map(([from, to, look]) => {
      const span = { from: zones[index].left + from, to: zones[index].left + to };

      return look?.wade ? { ...span, ...wadeOf(terrain, span, look) } : span;
    }),
  );
}
