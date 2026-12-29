import { SUN_AT } from '../../data/enemies/gravity-warden-beats.js';
import { STONE_HALF, flyStone, isFalling } from './gravity-warden-stones.js';
import { flyHome, flySun, hasBurst, hopSpark, sunBox } from './gravity-warden-sun.js';
import { isRunning, runWave, WAVE } from './gravity-warden-wave.js';

const WAVE_HIT = { knockback: [2.4, -2.8], knockdown: true, hitstop: 5, hitstun: 18 };
const STONE_HIT = { knockback: [1.4, -2.6], knockdown: true, hitstop: 6, hitstun: 20 };
const BURST_HIT = { knockback: [3, -4.4], knockdown: true, hitstop: 9, hitstun: 24 };
const SPARK_HALF = 16;
const STRIKES_FOR = 4;

const overFloor = (half, tall) => (shot) => ({
  ...{ x: shot.x - half, y: shot.floor - tall },
  ...{ width: half * 2, height: tall },
});

const isBursting = (shot) => hasBurst(shot) && shot.time < shot.lasts + STRIKES_FOR;

const burstRule = (half, tall) => ({
  ...{ range: 400, area: overFloor(half, tall), hit: BURST_HIT },
  ...{ enemyWeapon: 'hammer', armed: isBursting },
});

export const GRAVITY_WARDEN_RULES = {
  wardenWave: {
    range: WAVE.lasts + 20,
    area: ({ x, y }) => ({ x: x - 9, y: y - 12, width: 18, height: 12 }),
    hit: WAVE_HIT,
    enemyWeapon: 'hammer',
    armed: isRunning,
  },
  wardenStone: {
    range: 400,

    area: ({ x, y }) => ({
      x: x - STONE_HALF + 4,
      y: y - 9,
      width: STONE_HALF * 2 - 8,
      height: 10,
    }),

    hit: STONE_HIT,
    enemyWeapon: 'hammer',
    armed: isFalling,
  },
  wardenSun: burstRule(SUN_AT.bursts, 46),
  wardenSpark: burstRule(SPARK_HALF, 26),
  wardenSunBack: { range: 400, area: sunBox, hit: null, enemyWeapon: 'none' },
};

export const GRAVITY_WARDEN_FLIGHT = {
  wardenWave: runWave,
  wardenStone: flyStone,
  wardenSun: flySun,
  wardenSpark: hopSpark,
  wardenSunBack: flyHome,
};
