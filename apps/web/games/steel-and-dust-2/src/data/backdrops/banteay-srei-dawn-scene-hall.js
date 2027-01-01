import { HALL_AIR } from './banteay-srei-dawn-air-hall.js';
import { hungIn } from './banteay-srei-dawn-hung.js';

const hung = hungIn('hall', { lead: 0 });

// as in its design, scene 11; only the back wall goes by slower than the way
export const HALL_SCENE = {
  plate: { name: 'hall-plate', parallax: 0.03 },
  layers: [
    hung('back', 0.82, { left: 0 }),
    hung('pillars', 1, { left: 0, ride: false }),
    hung('ceiling', 1, { left: -208, ride: false }),
  ],
  fronts: [],
  ambient: HALL_AIR,
  airBlend: 0,
};
