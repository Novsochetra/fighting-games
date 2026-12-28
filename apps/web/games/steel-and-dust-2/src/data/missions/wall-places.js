import { GROUND_Y } from '../../config.js';

// a zone's `wallPlaces` are [offset, height, kind, { facing }]: a soldier carved in the wall behind the
// road (`sim/wall/places.js`), his feet in the middle of the carving, `height` over the road's lowest
// line; he faces right unless told otherwise
export function layoutWallPlaces(zoneSpecs, zones) {
  return zoneSpecs.flatMap((spec, zone) =>
    (spec.wallPlaces ?? []).map(([offset, height, kind, { facing = 1 } = {}]) => ({
      x: zones[zone].left + offset,
      y: GROUND_Y - height,
      kind,
      facing,
      zone,
    })),
  );
}
