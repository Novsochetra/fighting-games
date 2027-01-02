import { BOMB_AT } from '../../data/enemies/siege-brute-beats.js';
import { OWN_LIGHT } from '../../data/enemies/siege-brute-hits.js';
import { columnOver } from '../bosses/duel-dust.js';
import { flyBomb, isBurning } from './siege-brute-bomb.js';
import { breakBullet, flyBullet } from './siege-brute-bullet.js';
import { isRunning, runWave } from './siege-brute-wave.js';

const BULLET_HIT = { ...OWN_LIGHT, knockback: [2.4, -2.2], hitstop: 4, hitstun: 16 };
const WAVE_HIT = { ...OWN_LIGHT, knockback: [2.4, -2.8], knockdown: true, hitstop: 5, hitstun: 18 };
const BOMB_HIT = { ...OWN_LIGHT, knockback: [2, -3.6], knockdown: true, hitstop: 7, hitstun: 22 };
const FAR = 1000;
const thrown = { range: FAR, enemyWeapon: 'hammer' };

export const SIEGE_BRUTE_RULES = {
  siegeBullet: {
    ...thrown,
    area: ({ x, y }) => ({ x: x - 6, y: y - 5, width: 12, height: 10 }),
    hit: BULLET_HIT,
    breaksOnHit: true,
    breaks: breakBullet,
  },
  siegeWave: {
    ...thrown,
    area: ({ x, y }) => ({ x: x - 8, y: y - 12, width: 16, height: 12 }),
    hit: WAVE_HIT,
    armed: isRunning,
  },
  siegeBomb: {
    ...thrown,
    area: ({ to }) => columnOver({ x: to.x, floor: to.y }, BOMB_AT),
    hit: BOMB_HIT,
    armed: isBurning,
  },
};

export const SIEGE_BRUTE_FLIGHT = {
  siegeBullet: flyBullet,
  siegeWave: runWave,
  siegeBomb: flyBomb,
};
