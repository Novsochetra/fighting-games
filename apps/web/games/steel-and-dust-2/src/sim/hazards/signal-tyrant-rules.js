import { FLOOD_TALL } from '../../data/enemies/signal-tyrant-beats.js';
import { burnOut, flyBolt } from './signal-tyrant-bolt.js';
import { burnDown, isBurning } from './signal-tyrant-column.js';
import { burnDig } from './signal-tyrant-flood.js';
import { holdKnot, knotBox } from './signal-tyrant-knot.js';
import { isRunning, runWave } from './signal-tyrant-wave.js';

const BOLT_HIT = { knockback: [3.4, -3], knockdown: true, hitstop: 7, hitstun: 22 };
const WAVE_HIT = { knockback: [2.4, -2.8], knockdown: true, hitstop: 5, hitstun: 18 };
const COLUMN_HIT = { knockback: [1.8, -3.4], knockdown: true, hitstop: 7, hitstun: 22 };
const TALL = 400;
const FAR = 1000;

const overFloor = (tall) => (shot) => ({
  ...{ x: shot.x - shot.half, y: shot.floor - tall },
  ...{ width: shot.half * 2, height: tall },
});

const quiet = (area) => ({ range: FAR, area, hit: null, enemyWeapon: 'none' });
const burning = (tall) => ({
  ...{ range: FAR, area: overFloor(tall), hit: COLUMN_HIT, enemyWeapon: 'hammer' },
  armed: isBurning,
});

export const SIGNAL_TYRANT_RULES = {
  tyrantBolt: {
    range: FAR,
    area: ({ x, y }) => ({ x: x - 13, y: y - 6, width: 26, height: 12 }),
    hit: BOLT_HIT,
    enemyWeapon: 'hammer',
  },
  tyrantWave: {
    range: FAR,
    area: ({ x, y }) => ({ x: x - 8, y: y - 12, width: 16, height: 12 }),
    hit: WAVE_HIT,
    enemyWeapon: 'hammer',
    armed: isRunning,
  },
  tyrantColumn: burning(TALL),
  tyrantFlood: burning(FLOOD_TALL),
  tyrantKnot: quiet(knotBox),
  tyrantBurst: quiet(({ x, y }) => ({ x, y, width: 0, height: 0 })),
};

export const SIGNAL_TYRANT_FLIGHT = {
  tyrantBolt: flyBolt,
  tyrantWave: runWave,
  tyrantColumn: burnDown,
  tyrantFlood: burnDig,
  tyrantKnot: holdKnot,
  tyrantBurst: burnOut,
};
