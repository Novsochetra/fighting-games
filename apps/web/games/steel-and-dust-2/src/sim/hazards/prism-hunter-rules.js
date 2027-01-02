import { dartBox, dropDart, isFalling } from './prism-hunter-dart.js';
import { isRunning, runDust } from './prism-hunter-dust.js';
import { holdMirror, mirrorBox } from './prism-hunter-mirror.js';

const DUST_HIT = { knockback: [2.4, -2.8], knockdown: true, hitstop: 5, hitstun: 18 };
const DART_HIT = { knockback: [1.6, -3], knockdown: true, hitstop: 6, hitstun: 20 };
const FAR = 1000;

export const PRISM_HUNTER_RULES = {
  hunterMirror: { range: FAR, area: mirrorBox, hit: null, enemyWeapon: 'none' },
  hunterDust: {
    range: FAR,
    area: ({ x, y }) => ({ x: x - 9, y: y - 10, width: 18, height: 10 }),
    hit: DUST_HIT,
    enemyWeapon: 'hammer',
    armed: isRunning,
  },
  hunterDart: {
    range: FAR,
    area: dartBox,
    hit: DART_HIT,
    enemyWeapon: 'knife',
    armed: isFalling,
  },
};

export const PRISM_HUNTER_FLIGHT = {
  hunterMirror: holdMirror,
  hunterDust: runDust,
  hunterDart: dropDart,
};
