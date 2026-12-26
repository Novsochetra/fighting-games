import { DRAGONFLIES, FLYERS, WATER_LOOPS } from './beng-mealea-causeway-life.js';
import { ROAD_LOOPS } from './beng-mealea-causeway-moving.js';
import { RAFT_AIR } from './beng-mealea-crossing-raft.js';
import { numbered } from './beng-mealea-frames.js';
import { lights } from './beng-mealea-light.js';

const row = (rise) => 184 - rise;

// a clay lamp in the niche of the first vault in the road's own picture
const LAMP = { x: 493, y: 174 };
const BAY_LAMP = 852;
const LAMP_FLAME = {
  frames: numbered('flame-candle', 6),
  period: 6,
  x: LAMP.x,
  foot: LAMP.y - 2,
};
const LAMP_LIGHT = [
  // the light on the stones is drawn: this one only breathes over it
  { name: 'halo-lamp-small', x: LAMP.x, y: LAMP.y - 25, alpha: 0.3, flicker: 0.12 },
  { name: 'pool-lamp-small', x: LAMP.x, y: row(-8) - 6, alpha: 0.7, flicker: 0.15 },
  // and the one on the beam over the camp's open bay
  { name: 'halo-lamp-small', x: BAY_LAMP, y: 137, alpha: 0.5, flicker: 0.2 },
  { name: 'pool-lamp-small', x: BAY_LAMP, y: row(-8) - 6, alpha: 0.55, flicker: 0.15 },
];

export const CAUSEWAY_AIR = [
  { kind: 'seaTrails', plane: 'back', trails: FLYERS },
  { kind: 'birds', plane: 'back', period: 900, y: 40 },
  { kind: 'loops', plane: 'road', loops: [...ROAD_LOOPS, LAMP_FLAME] },
  lights('road', LAMP_LIGHT),
  { kind: 'leaves', plane: 'front', color: 'dryLeaves', count: 5, drift: 1, wind: 0.5 },
  { kind: 'loops', plane: 'front', loops: WATER_LOOPS },
  RAFT_AIR,
  { kind: 'swimmers', plane: 'front', swimmers: DRAGONFLIES },
];
