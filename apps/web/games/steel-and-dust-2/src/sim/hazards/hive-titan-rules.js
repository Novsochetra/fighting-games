import { hasBurst } from './dusk-stones.js';
import { WAVE_LASTS, isRunning } from './hive-titan-waves.js';

const WAVE_HIT = { knockback: [2.4, -2.8], knockdown: true, hitstop: 5, hitstun: 18 };
const STONE_HIT = { knockback: [2, -3.2], knockdown: true, hitstop: 6, hitstun: 20 };

const flying = ({ x, y }) => ({ x: x - 6, y: y - 6, width: 12, height: 12 });
const bursting = ({ x, floor }) => ({ x: x - 17, y: floor - 18, width: 34, height: 18 });

export const HIVE_TITAN_RULES = {
  dustWave: {
    range: WAVE_LASTS + 12,
    area: (wave) => ({ x: wave.x - 8, y: wave.y - 12, width: 16, height: 12 }),
    hit: WAVE_HIT,
    enemyWeapon: 'hammer',
    armed: isRunning,
  },
  duskStone: {
    range: 90,
    area: (stone) => (hasBurst(stone) ? bursting(stone) : flying(stone)),
    hit: STONE_HIT,
    enemyWeapon: 'hammer',
  },
};
