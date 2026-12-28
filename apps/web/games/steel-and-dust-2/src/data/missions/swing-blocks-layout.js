import { groundAt } from './terrain.js';

// a zone's `swingBlocks`: [offset, piece] each, a stone slung over the road and the piece of the
// zone's dressing that draws it
export function layoutSwingBlocks(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.swingBlocks ?? []).map(([offset, piece]) => {
      const x = zones[index].left + offset;

      return { x, y: groundAt(terrain, x), piece };
    }),
  );
}
