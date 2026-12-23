import { GROUND_Y } from '../../config.js';

const placeDerrick = (written, left, zone) => {
  const {
    at,
    top,
    length,
    reach,
    beat,
    first = 'right',
    wave = 0,
    last,
    raise,
    sway,
    art,
  } = written;

  return {
    x: left + at,
    y: GROUND_Y - top,
    length,
    reach,
    beat,
    side: first === 'left' ? -1 : 1,
    zone,
    wave,
    ...(last !== undefined && { last }),
    ...(raise && { raise }),
    ...(sway && { sway }),
    ...(art && { art }),
  };
};

// a zone's `derricks`: [{ at, top, length, reach, beat, first, wave, last, art }], each a pulley at `at`
// from its left wall and `top` over the road. `length` runs from it down to the block's foot, `reach`
// is how far it swings to each side and `beat` the ticks there and back, `first` the side it goes to
// first; it hangs still until the zone's `wave` (its first, left out) comes, and dies away once the one
// after its `last` does (left out, once the zone is won). With a `raise` it waits wound up that many w
// higher, over everybody's heads, is let down as it is loosed and wound up again as it dies away; `sway`
// is how far it turns to each side on its rope while it only hangs there
export const layoutDerricks = (zoneSpecs, zones) =>
  zoneSpecs.flatMap((spec, zone) =>
    (spec.derricks ?? []).map((written) => placeDerrick(written, zones[zone].left, zone)),
  );
