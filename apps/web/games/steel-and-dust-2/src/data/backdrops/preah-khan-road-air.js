import { candle, flames, furnace, pool, risingSparks } from './preah-khan-glow.js';
import { DUST_TELL, blownLeaves } from './preah-khan-weather.js';

// the kiln's one fire, in its mouth under the slabs
const FLAMES = flames([furnace(757, 176)], { dim: 0.55 });

// under a roof a light is laid thinner, or it is a ball
const NEAR_FLAMES = flames([candle(330, 184, 20), candle(352, 184, 20), pool(340, 184)], {
  dim: 0.6,
});

// two kites over the forest: the only birds of the road that nothing frightens
const KITES = {
  ...{ kind: 'vultures', plane: 'back', count: 2, drift: 0.12, turn: -0.006 },
  ...{ x: 150, y: 62, radius: 46 },
};

export const ROAD_AIR = [
  DUST_TELL,
  KITES,
  ...FLAMES,
  ...NEAR_FLAMES,
  risingSparks([[757, 172]]),
  blownLeaves({ color: 'redLeaves', dark: [[308, 404]] }),
];
