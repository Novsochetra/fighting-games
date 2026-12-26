import { playing, still } from './neak-pean-dress-make.js';

export const NEAK_PEAN_CAUSEWAY_DRESS = {
  ...still('mooring-post'),
  // of the drowned gallery, its foot in the lake
  ...still('cw-gallery-post'),
  // what lies under the clear water, one long picture from its left edge on
  ...still('cw-deep', { anchor: 'left', behind: true }),
  ...still('cw-weir cw-slab cw-sunk-lintel'),
  ...still('cw-poles cw-lintel cw-sledge', { sink: 1 }),
  ...still('cw-slope-left cw-slope-right cw-slope-low cw-slope-foot', { anchor: 'left' }),
  ...still('cw-mound cw-heap', { anchor: 'left' }),
  // turf over two of the road's broken edges
  ...still('cw-turf-left cw-turf-right'),
  ...playing('cw-lotus', 3, 34),
  // it darts off low over the water as a hero comes near
  ...playing('cw-kingfisher', 5, 4, {
    bolts: { rests: 2, near: 90, speed: 3.4, rise: 0.24, restPeriod: 70 },
  }),
  // each lamp's small light is painted with it: a halo reads as a ring over a morning
  ...still('cw-lamp-post', { behind: true }),
  ...playing('cw-offering', 8, 8),
  ...playing('cw-boat-lamp', 8, 9),
  // its load swings on its ropes
  ...playing('cw-crane', 16, 12),
  ...still('cw-pier-low cw-pier-high', { behind: true }),
  // whole stones over the places where two walls meet, and the shore wall's own end
  ...still('cw-joint-weir cw-joint-boathouse cw-end-shore', { anchor: 'left' }),
  // its roots go down over the shore's wall
  ...still('cw-shore-tree', { anchor: 'left' }),
  ...playing('cw-shore-crown', 6, 26, { anchor: 'left' }),
  // the painted arches and the boat house lie over the kit's stones, the gate arch stands behind the walk
  ...still('cw-arch-great cw-arch-quay cw-boathouse', { anchor: 'left' }),
  ...still('cw-gate', { anchor: 'left', behind: true }),
  // a breath of wind in the tree on it
  ...playing('cw-gate-crown', 6, 22, { anchor: 'left', behind: true }),
  ...playing('cw-arch-light cw-quay-light', 8, 9, { anchor: 'left' }),
  // the morning on the play plane: what each thing throws, and the shaft behind the gate
  ...still('cw-dawn cw-shadows cw-beam-span', { anchor: 'left' }),
};
