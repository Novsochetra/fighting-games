import { gridOf } from './25-neak-pean-grid.js';

const { at } = gridOf(4);

// the shadows the one low sun, up at the left, throws on the Edge's turf and deck: each a picture, its
// middle on (`at`, `rise`)
const laid = (name, x, rise) => ({ kind: 'glow', piece: `ed-${name}`, at: x, rise });

// a shadow on the turf at `ground` over the road's line
const cast = (length, x, ground) => laid(`cast-${length}`, x, ground - 2);

export const EDGE_LIGHTS = [
  cast('small', -88, 15),
  // the sun comes through the palms and the great tree in spots
  cast('palm', 122, 48),
  cast('tree', 574, 64),
  laid('cast-deck', at(57) + 12, 28),
];
