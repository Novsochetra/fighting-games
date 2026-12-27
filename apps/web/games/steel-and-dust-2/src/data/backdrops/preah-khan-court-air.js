import { glow, sunGlow } from './preah-khan-glow.js';
import { goldDust } from './preah-khan-wall-beams.js';
import { blownLeaves, gust, hoppingSand, windStreaks } from './preah-khan-weather.js';

const FLOOR = 184;
// the upper edges of the painted slabs: the left base, the middle and the rest house's base
const SLABS = [
  [0, 166],
  [42, 182],
  [264, 174],
];
// the boss's storm at the ends of the court, and his eyes in it: behind the fighters, so that it hides nobody, and behind
// the slabs they walk on
const STORM_FRONT = { kind: 'fogTide', plane: 'behind', storm: true, floors: SLABS };
// the light that falls through the hole and past the wall's broken end, leaning down to the left, as gold dust in it
const LIGHT_LEANS = -0.3;
const DUST_IN_THE_LIGHT = [
  goldDust(LIGHT_LEANS, { x: 176, width: 60, top: 72, bottom: 184, count: 12 }),
  goldDust(LIGHT_LEANS, { x: 256, width: 20, top: 84, bottom: 178, count: 6 }),
];

// the lamp in the rest house
const LAMP = [
  { name: 'halo-candle', x: 320, y: 107, alpha: 0.3, flicker: 0.22 },
  { name: 'halo-amber', x: 320, y: 96, alpha: 0.18, flicker: 0.12 },
];

// the sun is behind the wall: its breath is in the hole, until the evening after the fight
export const SUN_IN_THE_HOLE = glow([sunGlow(186, 112, { alpha: 0.08 })], { plane: 'back' });

export const COURT_AIR = [
  SUN_IN_THE_HOLE,
  windStreaks({ speed: 4, bottom: 170 }),
  // none of it in front of the fighters, or it would shine through the storm
  glow(LAMP, { plane: 'wall', dim: 1.1 }),
  ...DUST_IN_THE_LIGHT,
  blownLeaves({ count: 5, speed: 1.3, color: 'leaves' }),
  // Krut's gale
  ...gust([46, 176], {
    ...{ tone: 'storm', turned: true },
    ...{ settles: 40, tapers: 26, beforeStorm: true },
  }),
  STORM_FRONT,
];

// both ends of the court are gone, and the wind never rests
export const STORM_AIR = [
  windStreaks({ count: 14, speed: 6, bottom: 170 }),
  hoppingSand(FLOOR, { count: 34, speed: 2.2 }),
];

// the last dust sinks through the clear air. No light lies over the sky, or it would be another one in the hole than beside
// the wall
export const CALM_AIR = [
  { kind: 'motes', plane: 'front', count: 26, drift: 1, top: 60, bottom: 182 },
];
