import { groundAt } from './terrain.js';

const written = (slab) => (typeof slab === 'number' ? [slab] : slab);

// a zone's `slabs` are offsets from its left wall, or [offset, rise], each a cracked slab flush with
// what is there. A zone with a `slabArt` (a picture of its backdrop's `fx`, frames 0 to 3) lays them
// [offset, rise, width] over its open bays instead, each a deck of its own that rise over the floor
// it drops whoever stands on it to
export function layoutSlabs(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap(({ slabs = [], slabArt }, index) =>
    slabs.map(written).map(([offset, rise = 0, width]) => {
      const x = zones[index].left + offset;

      return {
        x,
        y: groundAt(terrain, x) - rise,
        ...(slabArt && { art: slabArt }),
        ...(slabArt && width && { halfWidth: width / 2 }),
      };
    }),
  );
}
