import { fallOf } from './neak-pean-air-falls.js';
import { frames } from './neak-pean-air-kit.js';

// over the plate of the left pillar's capital (cz-rootwall), down into the lotus basin
export const ROOTFALL = fallOf('conduit-rootfall', {
  x: 606,
  y: 27,
  wide: 14,
  to: 140,
  speed: 2.6,
});

export const RUNNEL = { frames: frames('conduit-runnel', 4), period: 7, x: 274, y: 146 };

// grit out of the cracked vault over the squeeze, now and then
export const GRIT = {
  frames: [...frames('conduit-grit', 8), ...Array.from({ length: 28 }, () => 'air-off')],
  period: 5,
  x: 534,
  y: 96,
};

const POUR = 18;

const steps = (name, order) => order.map((frame) => `conduit-${name}-${frame}`);

// what gathers in the lip's notch, drip by drip
const DRIP = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 0, 0, 0];

// the curtain on the zone's wind (its period 240, a warning of 48, a gust of 88), in 60 steps of 4
// ticks: at rest, the vault's lip spilling over, threads that run on down, and the sheet, torn off at
// the end
export const CURTAIN_BEAT = [
  ...steps('seep', [...DRIP, ...DRIP]),
  ...steps('swell', [0, 0, 1, 1, 2, 1, 2]),
  ...frames('conduit-dribble', 5),
  'conduit-burst',
  ...Array.from({ length: POUR - 1 }, (_, i) => `conduit-pour-${(i >> 1) % 4}`),
  ...frames('conduit-ebb', 4),
];

const CURTAIN_PERIOD = 4;

// the sheet itself runs down from under the brim for as long as it pours
const BODY = {
  frames: CURTAIN_BEAT.map((name) => (/burst|pour/.test(name) ? 'conduit-curtain' : 'air-off')),
  period: CURTAIN_PERIOD,
  x: 799,
  y: 70,
  fall: { to: 157, speed: 3 },
};

export const CURTAIN = { frames: CURTAIN_BEAT, period: CURTAIN_PERIOD, x: 804, y: 48 };

export const CURTAIN_FALLS = [BODY, CURTAIN];

export const CONDUIT_FALLS_FX = [
  'conduit-burst',
  'conduit-curtain',
  ...frames('conduit-seep', 3),
  ...frames('conduit-swell', 3),
  ...frames('conduit-dribble', 5),
  ...frames('conduit-pour', 4),
  ...frames('conduit-ebb', 4),
  'conduit-rootfall',
  ...frames('conduit-rootfall-lip', 2),
  ...frames('conduit-rootfall-foot', 4),
  ...frames('conduit-runnel', 4),
  ...frames('conduit-grit', 8),
];
