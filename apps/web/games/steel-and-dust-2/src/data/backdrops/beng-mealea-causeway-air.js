import { DRAGONFLIES, FLYERS, SMOKE, WATER_LOOPS } from './beng-mealea-causeway-life.js';
import {
  FRONT_LOOPS,
  IN_THE_HALL,
  ROAD_LOOPS,
  SHAFTS,
  SUN_ROAD,
} from './beng-mealea-causeway-moving.js';
import { LAKE_HEAD, RAFT_AIR } from './beng-mealea-crossing-raft.js';
import { numbered } from './beng-mealea-frames.js';
import { lights } from './beng-mealea-light.js';

const row = (rise) => 184 - rise;

// a clay lamp in the niche of the first vault (LAMP in bm_scene_causeway_road.py)
const LAMP = { x: 497, y: 180 };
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
  // and the one on the beam over the camp's open bay (bm_scene_causeway_bay.py)
  { name: 'halo-lamp-small', x: BAY_LAMP, y: 137, alpha: 0.5, flicker: 0.2 },
  { name: 'pool-lamp-small', x: BAY_LAMP, y: row(-8) - 6, alpha: 0.55, flicker: 0.15 },
];
// the morning slants in through the gate house's far side (bm_scene_causeway_hall.py), and swells and goes with
// the clouds (its dust is HALL_MOTES in beng-mealea-causeway-moving.js)
const HALL_LIGHT = { name: 'moat-hall-light', x: 556, y: 99, alpha: 0.7, pulse: 380, depth: 0.3 };

export const CAUSEWAY_AIR = [
  { kind: 'seaTrails', plane: 'back', trails: FLYERS },
  { kind: 'glints', plane: 'back', count: 12, top: 158, bottom: 192, drift: 0.2, seed: 3 },
  { kind: 'birds', plane: 'back', period: 900, y: 40 },
  { kind: 'loops', plane: 'back', loops: [...SHAFTS, SUN_ROAD, SMOKE] },
  { kind: 'loops', plane: 'road', loops: [...ROAD_LOOPS, LAMP_FLAME] },
  lights('road', [...LAMP_LIGHT, HALL_LIGHT]),
  { kind: 'loops', plane: 'behind', loops: IN_THE_HALL },
  { kind: 'butterflies', plane: 'front', count: 3, top: 110, bottom: 160, drift: 1 },
  { kind: 'leaves', plane: 'front', color: 'dryLeaves', count: 5, drift: 1, wind: 0.5 },
  { kind: 'loops', plane: 'front', loops: WATER_LOOPS },
  LAKE_HEAD,
  RAFT_AIR,
  { kind: 'glints', plane: 'front', count: 10, top: 200, bottom: 213, drift: 1, seed: 11 },
  { kind: 'swimmers', plane: 'front', swimmers: DRAGONFLIES },
  { kind: 'loops', plane: 'over', loops: FRONT_LOOPS },
];
