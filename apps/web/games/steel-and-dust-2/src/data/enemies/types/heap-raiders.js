import { RIVER_RAIDERS } from './river-raiders.js';
import { TEMPLE_RAIDERS } from './temple-raiders.js';

// the raiders who strip Beng Mealea, two men of the older roads with a trade of their own here. One crosses
// its breaches on his punt pole and never stays where a hero can reach him; the other beats the old spans
// down with his timber while the rest fight
export const HEAP_RAIDERS = {
  vaulter: {
    ...RIVER_RAIDERS.poler,
    hp: 34,
    speed: 1.05,
    range: 34,
    lunge: false,
    vaults: true,
  },
  beamsman: {
    ...TEMPLE_RAIDERS.shorer,
    name: 'Span Breaker',
    hp: 60,
    speed: 0.7,
    // a blow stops him at his work
    armor: false,
    loiters: false,
    spanMove: 'beatSpan',
  },
};
