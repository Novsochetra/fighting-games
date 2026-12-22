import { lampOn, shadeOn } from './22-sambor-prei-kuk-lights.js';

const NORTH_GATE = 1152;

const wash = (color, [from, to], [alpha, alphaTo]) => ({
  ...{ kind: 'wash', color, blend: 'overlay', from, to },
  ...{ topRise: 200, bottomRise: -32, alpha, alphaTo },
});

// up to the north gate and away again on the road past it, where the ravine's own light takes over
const hot = (color, most) => [
  wash(color, [880, NORTH_GATE], [0, most]),
  wash(color, [NORTH_GATE, 1424], [most, 0]),
];

// the light turns hot toward the ravine: everything past the tower's steps whitens and warms by it, a
// little more with every step, so no edge of it is ever seen
export const MOAT_LIGHTS = [
  ...hot('cone', 0.26),
  ...hot('amber', 0.1),
  // the lookout's shade on the end of the causeway
  shadeOn([138, 172], [52, 0], [0.42, 0.3], { ends: [0, 12], brow: 0, foot: 10 }),
  // the court's candles on the bay's wall, its piers and its floor, the flames breathing in it
  lampOn('candles', 848, 16, { strength: 0.42 }),
  lampOn('oil-lamp', 868, 16, { strength: 0.3 }),
  lampOn('oil-lamp', 963, -16, { strength: 0.75 }),
  lampOn('niche', 100, 4, { strength: 0.4 }),
];
