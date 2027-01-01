import { BEHIND_THE_TREES, WAY_AIR } from './banteay-srei-dawn-air-way.js';
import { hungIn } from './banteay-srei-dawn-hung.js';

// as in its design, scene 8
const hung = hungIn('way');

export const WAY_SCENE = {
  plate: { name: 'way-plate', parallax: 0.03, shiftX: -12 },
  layers: [
    // its first columns only show while the hamlet's fields still fade out
    hung('vista', 0.6, { left: -128, seen: 100, stir: [[130, 18, 96, 52]] }),
    hung('mid-tall', 0.8, {
      left: 462,
      seen: 330,
      stir: [[4, 0, 140, 62]],
      airBehind: BEHIND_THE_TREES,
    }),
    hung('mid-rain', 0.8, { left: 1180, seen: 1040, stir: [[8, 0, 214, 66]] }),
    hung('water', 1, { left: 1344 }),
    hung('tree', 1, { left: 853, stir: [[0, 0, 193, 62]] }),
  ],
  fronts: [hung('front', 1.2, { left: -14 })],
  ambient: WAY_AIR,
  airBlend: 160,
};
