import { flames } from './preah-khan-glow.js';
import { goldDust } from './preah-khan-wall-beams.js';
import { LEFT_FLAMES } from './preah-khan-wall-left-air.js';
import { DUST_TELL, blownLeaves, gustBank } from './preah-khan-weather.js';

// the oil lamp in the tunnel, far weaker than the beam: the light of the lamp in its own painting
const LAMP = { name: 'halo-oil', x: 660, y: 144, alpha: 0.9, flicker: 0.16, beat: 5 };

// through the tunnel's hole, and through the window under the roof
const SHAFTS = [
  goldDust(-0.57, { x: 650, width: 16, top: 128, bottom: 180, count: 9 }),
  goldDust(-0.58, { x: 1195, width: 18, top: 158, bottom: 190, count: 8 }),
];

// two kites over the great temple
const KITES = {
  ...{ kind: 'vultures', plane: 'back', count: 2, drift: 0.12, turn: -0.006 },
  ...{ x: 230, y: 58, radius: 40 },
};

export const WALL_AIR = [
  // in the brown of these stones
  { ...DUST_TELL, burst: 'dust-burst-wall' },
  KITES,
  ...flames([...LEFT_FLAMES, LAMP]),
  ...SHAFTS,
  // the wind is told by leaves and, before it pushes, by the low dust it drives, in the colours of the copings: no
  // lines cross the painted sky
  blownLeaves({ count: 4, speed: 1.5, color: 'redLeaves' }),
  { ...gustBank, low: 'gust-brown' },
];
