import { AP_KINDLE, AP_LASH, AP_LIGHTS, AP_STONES, AP_WISPS } from '../../data/ap.js';
import { STONE_LANDS, isDarting, isLashing, isStoneFalling } from '../bosses/ap-times.js';

const LASH_HIT = { knockback: [3.4, -2.6], knockdown: true, hitstop: 7, hitstun: 24 };
const LIGHT_HIT = { knockback: [2, -1.4], knockAway: true, hitstop: 5, hitstun: 18 };
const FLARE_HIT = {
  knockback: [3, -3.6],
  knockAway: true,
  knockdown: true,
  hitstop: 8,
  hitstun: 24,
};
const STONE_HIT = {
  knockback: [2.4, -3],
  knockAway: true,
  knockdown: true,
  hitstop: 9,
  hitstun: 24,
};
const NOWHERE = ({ x, y }) => ({ x, y, width: 0, height: 0 });

const round = (half) => (light) => ({
  x: light.x - half,
  y: light.y - half,
  width: half * 2,
  height: half * 2,
});

const overFloor = (half, height) => (light) => ({
  x: light.x - half,
  y: light.y - height,
  width: half * 2,
  height,
});

export const AP_RULES = {
  // level across the court from under her chin to where her hair's end has got to
  apLash: {
    range: AP_LASH.life,

    area: ({ from, x, floor }) => ({
      x: Math.min(from, x),
      y: floor - AP_LASH.band[0],
      width: Math.abs(x - from),
      height: AP_LASH.band[0] - AP_LASH.band[1],
    }),

    hit: LASH_HIT,
    enemyWeapon: 'none',
    armed: isLashing,
  },
  apWisp: {
    range: AP_WISPS.flight + 1,
    area: round(4),
    hit: LIGHT_HIT,
    enemyWeapon: 'none',
    breaksOnHit: true,
  },
  apBurst: {
    range: AP_WISPS.burstLife,
    area: overFloor(AP_WISPS.burst, 20),
    hit: LIGHT_HIT,
    enemyWeapon: 'none',
    armed: ({ time }) => time <= AP_WISPS.bursts,
  },
  // the ring that closes where she will kindle strikes nobody: her light does, the moment it is shut
  apRing: { range: AP_KINDLE.closes, area: NOWHERE, hit: null, enemyWeapon: 'none' },
  apFlare: {
    range: AP_KINDLE.life,
    area: overFloor(AP_KINDLE.to, AP_KINDLE.tall),
    hit: FLARE_HIT,
    enemyWeapon: 'none',
    armed: ({ time }) => time <= AP_KINDLE.flares,
  },
  apStone: {
    range: STONE_LANDS + AP_STONES.lies + 1,
    area: overFloor(AP_STONES.half, 20),
    hit: STONE_HIT,
    enemyWeapon: 'none',
    armed: isStoneFalling,
  },
  apFalseLight: {
    range: 600,
    area: round(AP_LIGHTS.half / 2),
    hit: LIGHT_HIT,
    enemyWeapon: 'none',
    breaksOnHit: true,
    armed: isDarting,
  },
  // it lies on the court from half her health on, till she goes home
  apMist: { range: Infinity, area: NOWHERE, hit: null, enemyWeapon: 'none' },
};
