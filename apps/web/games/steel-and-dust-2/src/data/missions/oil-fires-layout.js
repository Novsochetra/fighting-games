import { groundAt } from './terrain.js';

// a zone's `oilFires` are offsets from its left wall where spilled oil burns on the ground: a
// campfire's flames and singe with no campfire drawn (`unseen`), as the road's own dressing paints
// the fire
export function layoutOilFires(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.oilFires ?? []).map((offset) => {
      const x = zones[index].left + offset;

      return { x, y: groundAt(terrain, x), unseen: true };
    }),
  );
}
