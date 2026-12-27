import { GALLERY_DRIFT } from './preah-khan-gallery-drift.js';
import { flames, glow } from './preah-khan-glow.js';
import { TOWER_FROM_GALLERY } from './preah-khan-moat-lights.js';
import { goldDust } from './preah-khan-wall-beams.js';
import { DUST_TELL, blownLeaves } from './preah-khan-weather.js';

// the light he comes down in is painted on the landing's stones: here is its breath, and the gold dust that sinks in it
const POUR_LEANS = -0.34;
const LANDING = [
  glow([{ name: 'shaft-landing', x: 63, y: 0, alpha: 0.9, flicker: 0.25 }], { plane: 'wall' }),
  goldDust(POUR_LEANS, { x: 76, width: 42, top: 0, bottom: 76, count: 9 }),
  goldDust(POUR_LEANS, { x: 80, width: 36, top: 78, bottom: 118, count: 8 }),
];
// so is the beam in the split tower (`split-cell`)
const SPLIT = [
  glow([{ name: 'split-ray', x: 526, y: 108, alpha: 0.9, flicker: 0.12 }], { plane: 'wall' }),
  {
    ...goldDust(-0.24, { x: 558, width: 12, top: 118, bottom: 172, count: 6 }),
    plane: 'wall',
  },
];

// and the light of the lamps on the walls round them
const LAMPS = [
  { name: 'halo-oil', x: 74, y: 160, alpha: 0.2, flicker: 0.4 },
  { name: 'halo-oil', x: 622, y: 129, alpha: 0.3, flicker: 0.4 },
];

// the sun goes down behind the door of the court: it stands far off, so it moves with what lies there, and is seen only
// while the door is before it. A breath of it is five seconds long
const DOOR = [
  {
    ...{ name: 'door-sun', x: 307, y: 84, parallax: 0.25, seen: [500, 576, 650, 770] },
    ...{ alpha: 0.9, pulse: 300, depth: 0.14 },
  },
];

export const GALLERY_AIR = [
  { ...DUST_TELL, burst: 'dust-burst-stone', burstFrames: 6, burstTicks: 24 },
  { kind: 'motes', plane: 'back', count: 9, drift: 0.4, top: 40, bottom: 190 },
  glow(DOOR, { plane: 'back' }),
  ...GALLERY_DRIFT,
  ...SPLIT,
  ...LANDING,
  ...flames([...LAMPS, ...TOWER_FROM_GALLERY]),
  blownLeaves({ count: 4, speed: 0.3, color: 'redLeaves' }),
];
