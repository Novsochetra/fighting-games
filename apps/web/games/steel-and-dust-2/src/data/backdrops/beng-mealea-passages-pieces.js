import { numbered } from './beng-mealea-frames.js';
import { FX } from './beng-mealea-fx.js';
import { FLAME_PICTURES } from './beng-mealea-passages-flames.js';

const each = (names, look) => Object.fromEntries(names.map((name) => [`pass-${name}`, look]));

// they sleep, one of them stretching now and then, till a hero is near; then they burst out, once
const BATS = {
  file: 'dress/pass-bats-0',
  frames: [...numbered('dress/pass-bats', 5), ...numbered('dress/pass-bats-fly', 6)],
  period: 5,
  bolts: { rests: 2, restPeriod: 70, wings: 6, near: 92, speed: 1, rise: 0.12, ticks: 260 },
};

export const PASSAGES_PIECES = {
  dress: {
    // the whole zone with the temple it goes through, drawn before all else: `sink` rows of it lie under the
    // road's own line
    'pass-road': { anchor: 'left', sink: 32 },
    ...each(['lamp-pole', 'lamp-block', 'lamp-bowl', 'offering', 'incense'], { sink: 1 }),
    ...each(['mushrooms', 'baluster', 'winch', 'hide-roof', 'hide-logs', 'hide-jars'], { sink: 1 }),
    // no foot: hung, on a wall, or on its way down
    ...each(['lamp-hang', 'lamp-bracket', 'stone-long', 'stone-short'], {}),
    ...each(['held', 'held-roots', 'landed', 'prop', 'prop-down', 'prop-stone'], {}),
    'pass-bats': BATS,
  },
  decks: {},
  fx: [
    ...numbered('pass-water', 3),
    ...numbered('pass-gloom', 3),
    ...numbered('motes-pale', 4),
    ...numbered('motes-gold', 4),
    ...numbered('pass-bat', 6),
    ...numbered('pass-bat-far', 6),
    ...FLAME_PICTURES,
    ...FX.flameLamp,
    ...FX.dripShort,
    ...['halo-lamp', 'shaft-pass', 'pool-pass'],
    ...FX.smokeOut,
    ...FX.her,
    ...FX.flood,
  ],
};
