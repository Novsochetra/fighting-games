import { COURT_AIR } from './banteay-srei-dawn-air-court.js';
import { hungIn } from './banteay-srei-dawn-hung.js';

// as in its design, scene 10, whose first column lies this far into the zone
const DESIGN = 60;
const hung = hungIn('court', { lead: -DESIGN });

export const COURT_SCENE = {
  plate: { name: 'court-plate', parallax: 0.03, shiftX: -12 },
  layers: [
    hung('vista', 0.72, { left: 0, seen: 600 }),
    hung('back', 1, { left: 0, ride: false }),
    hung('tree', 1, { left: 994, offsetY: 43, ride: false, stir: [[0, 0, 120, 62]] }),
  ],
  fronts: [],
  ambient: COURT_AIR,
  airBlend: 160,
};
