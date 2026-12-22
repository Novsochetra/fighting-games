import { SAMBOR_RAIDER_RULES } from './sambor-raider-rules.js';

// low enough to jump
export const WAVE_HEIGHT = 14;
const WAVE_HALF = 7;
// it staggers rather than throws, so the hero is left standing where the next thing lands
const ROAR_HIT = { knockback: [1.2, 0], hitstop: 5, hitstun: 34 };

export const waveArea = ({ x, y }) => ({
  x: x - WAVE_HALF,
  y: y - WAVE_HEIGHT,
  width: WAVE_HALF * 2,
  height: WAVE_HEIGHT,
});

// what Sambor Prei Kuk's lions send along the floor, read with the rest in shot-rules.js
export const SAMBOR_RULES = {
  ...SAMBOR_RAIDER_RULES,
  roarWave: { range: 110, area: waveArea, hit: ROAR_HIT, enemyWeapon: 'none' },
  // the shadow of a lion waiting overhead strikes nothing (perch-shadow.js)
  perchShadow: {
    range: 400,
    area: (shadow) => ({ x: shadow.x, y: shadow.y, width: 0, height: 0 }),
    hit: null,
    enemyWeapon: 'none',
  },
};
