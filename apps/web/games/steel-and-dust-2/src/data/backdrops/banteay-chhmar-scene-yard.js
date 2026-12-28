import { beside, clouds, plane } from './banteay-chhmar-temple-planes.js';

// each plane is a step paler than the one before it, and the near one stays low behind the crane, the wheel
// and the gantry, so the road's own things read against them
export const YARD_SCENE = {
  plate: { name: 'yard-sky', parallax: 0.03 },
  layers: [
    clouds('yard-clouds', 0.025),
    plane('yard-far', 0.1),
    plane('yard-dusk-heap', 0.17),
    beside('yard-dusk-mid', 0.4, 0, { stir: [[500, 0, 150, 64]] }),
    beside('yard-dusk-near', 0.7),
  ],
  fronts: [beside('yard-dusk-front', 1.2, 0, { fade: false })],
  ambient: [],
};
