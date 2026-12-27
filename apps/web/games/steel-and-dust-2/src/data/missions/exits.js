import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { pickSet } from '../../lib/objects.js';

// a lift rumbles, or a floor cracks, this long before the heroes go
const BRACE = 24;

// what only some rides ask for; a lift that `carriesOn` is the next zone's own: it stands there once,
// not twice
const OPTIONS = [
  'jolt',
  'board',
  'standAboard',
  'dropPose',
  'leavesStones',
  'fights',
  'driftOver',
  'carriesOn',
  'jams',
  'sack',
  'rests',
  'gifts',
  'swings',
  'guards',
  'liftsOff',
];

// the carrier comes to the next zone where it stood on the screen, or on that zone's own spot for
// it (`arriveAt`, from its left wall); the camera starts as near that as the zone lets it, and the
// heroes drift across the screen on the way to make up the difference
function layoutExit(spec, zone, next) {
  const fromCameraX = zone.right - VIEW_WIDTH;
  const fromScreenX = zone.left + spec.at - fromCameraX;
  const landX = next.left + (spec.arriveAt ?? fromScreenX);
  const toCameraX = clamp(landX - fromScreenX, next.left, next.right - VIEW_WIDTH);

  return {
    kind: spec.kind,
    down: Boolean(spec.down),
    ...pickSet(spec, OPTIONS),
    x: zone.left + spec.at,
    width: spec.width,
    ride: spec.ride,
    brace: spec.brace ?? BRACE,
    art: spec.art ?? null,
    // the opening a lift comes up through: shown on the ride and after (true), on the ride only
    // ('ride'), or never (false)
    opening: spec.opening ?? true,
    ease: spec.ease ?? null,
    midFloor: spec.midFloor ?? null,
    kit: zone.tiles?.kit ?? null,
    fromCameraX,
    toCameraX,
    fromScreenX,
    toScreenX: landX - toCameraX,
    shift: landX - (zone.left + spec.at),
  };
}

// a zone that ends in a lift, or in a floor that gives way, carries its heroes into the next zone
// instead of letting them walk on: they reach it where they stood on the screen, its first screen
// in view; a zone with no `exit` is laid out as it always was
export function layoutExits(zoneSpecs, zones) {
  return zones.map((zone, index) => {
    const spec = zoneSpecs[index].exit;
    const next = zones[index + 1];

    return spec && next ? { ...zone, exit: layoutExit(spec, zone, next) } : zone;
  });
}

// the road into a zone a ride carries the heroes to is never walked
export const reachedByRide = (zones, index) => Boolean(zones[index - 1]?.exit);
