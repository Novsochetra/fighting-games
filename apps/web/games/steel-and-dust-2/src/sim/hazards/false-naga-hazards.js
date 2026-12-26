import { bringChest } from '../bosses/false-naga-chest.js';
import { SHOT_RULES, flyShot } from './false-naga-shots.js';
import { DRONE_RULES, flyAlong } from './false-naga-drones.js';
import { COLUMN_RULES, standColumn } from './false-naga-columns.js';
import { STONE_RULES, carrySlab } from './false-naga-stones.js';
import { WAVE_RULES, rollWave } from './false-naga-wave.js';

// everything the False Naga sends across the paving: what each covers and does (shot-rules.js), and how
// it goes its own way (flights.js)
export const FALSE_NAGA_RULES = {
  ...WAVE_RULES,
  ...SHOT_RULES,
  ...DRONE_RULES,
  ...COLUMN_RULES,
  ...STONE_RULES,
};

const liesStill = () => {};

export const FALSE_NAGA_FLIGHT = {
  falseNagaWave: rollWave,
  falseNagaShot: flyShot,
  falseNagaDrone: flyAlong,
  falseNagaColumn: standColumn,
  falseNagaSlab: carrySlab,
  falseNagaSocket: liesStill,
  falseNagaChest: bringChest,
};
