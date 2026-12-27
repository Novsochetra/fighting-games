import { TIP, tipOf } from './krut-feathers.js';
import { isFallingNow, rainAt } from './krut-rain.js';

const FEATHER_HIT = { knockback: [2, -1.6], hitstop: 5, hitstun: 18 };
const NOWHERE = ({ x, y }) => ({ x, y, width: 0, height: 0 });
// for as long as its own code keeps it
const WHILE_IT_LASTS = Infinity;

const quiet = { range: WHILE_IT_LASTS, area: NOWHERE, hit: null, enemyWeapon: 'none' };

// Krut's feathers and shadows, read with the rest in shot-rules.js
export const KRUT_RULES = {
  // a thrown feather strikes with its tip
  krutFeather: {
    range: 200,

    area: (shot) => {
      const { x, y } = tipOf(shot);

      return { x: x - 6, y: y - 6, width: 12, height: 12 };
    },

    hit: FEATHER_HIT,
    enemyWeapon: 'knife',
    breaksOnHit: true,
  },
  krutRain: {
    range: WHILE_IT_LASTS,
    area: (shot) => ({ x: shot.x - 5, y: rainAt(shot) - TIP, width: 10, height: TIP * 2 }),
    hit: FEATHER_HIT,
    enemyWeapon: 'knife',
    breaksOnHit: true,
    armed: isFallingNow,
  },
  // one that stands is struck by its whole length, but hurts nobody
  krutFeatherStuck: {
    ...quiet,
    area: ({ x, y }) => ({ x: x - 5, y: y - 34, width: 10, height: 34 }),
  },
  // it strikes the one it came from and nobody else (krut-feather-back.js)
  krutFeatherBack: { ...quiet, range: 240 },
  krutShadow: quiet,
  krutGouge: quiet,
  krutKeepsake: quiet,
};
