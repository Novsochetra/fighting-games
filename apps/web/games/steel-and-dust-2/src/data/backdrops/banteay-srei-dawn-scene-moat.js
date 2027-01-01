import { MOAT_AIR } from './banteay-srei-dawn-air-moat.js';
import { hungIn } from './banteay-srei-dawn-hung.js';

// as in its design, scene 9
const hung = hungIn('moat');

export const MOAT_SCENE = {
  plate: { name: 'moat-plate', parallax: 0.03, shiftX: -12 },
  layers: [hung('vista', 0.5, { left: 0, seen: 640 }), hung('water', 1, { left: 0, ride: false })],
  fronts: [hung('front', 1, { left: 0, bob: 1 })],
  ambient: MOAT_AIR,
  airBlend: 160,
};
