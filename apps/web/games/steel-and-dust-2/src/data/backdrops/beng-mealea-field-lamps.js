import { numbered } from './beng-mealea-frames.js';
import { lights } from './beng-mealea-light.js';

const ROAD = 184;
const SHADOW = 2;
const row = (rise) => ROAD - rise;

// each lamp's picture and where its flame is, from the row it stands on (or hangs down to)
const LAMPS = {
  floor: { frames: numbered('dress/field-lamp-floor', 4), flame: [0, 11], shadow: SHADOW },
  hang: { frames: numbered('dress/field-lamp-hang', 4), flame: [0, 11], shadow: 0 },
  candles: { frames: numbered('dress/field-candles', 4), flame: [0, 15], shadow: SHADOW },
};

// [kind, x, the rise it stands on, its halo, how strong that is]
const PLACES = [
  // under the raiders' first deck
  ['hang', 286, 4, 'halo-lamp-small', 0.5],
  // in the court, by the supper set for the tree
  ['floor', 584, 0, 'halo-lamp-small', 0.36],
  // in the vault under the library, and at its door
  ['floor', 755, -16, 'halo-lamp-small', 0.6],
  ['candles', 791, 32, 'halo-lamp-small', 0.5],
];

const HALO = { 'halo-lamp-small': 20 };

const haloOf = ([kind, x, rise, name, alpha]) => {
  const [across, up] = LAMPS[kind].flame;

  return { name, x: x + across, y: row(rise) - up - HALO[name], alpha, flicker: 0.16 };
};

const poolUnder = ([, x, rise]) => ({
  name: 'pool-lamp-small',
  x,
  y: row(rise) - 5,
  alpha: 0.55,
  flicker: 0.14,
});

const bodyOf = ([kind, x, rise], index) => ({
  frames: LAMPS[kind].frames,
  x,
  foot: row(rise) + LAMPS[kind].shadow,
  period: 6,
  phase: index * 5,
});

// first the light on what stands round each lamp, then the lamp itself over it, so bowl and flame keep
// their own dark line and white heart
export const FIELD_LAMPS = [
  lights('road', PLACES.map(haloOf)),
  lights('road', PLACES.filter(([kind]) => kind === 'floor').map(poolUnder)),
  { kind: 'loops', plane: 'road', loops: PLACES.map(bodyOf) },
];

export const FIELD_LAMP_FX = [
  ...Object.values(LAMPS).flatMap(({ frames }) => frames),
  ...Object.keys(HALO),
  'pool-lamp-small',
];
