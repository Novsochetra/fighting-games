import { numbered } from './beng-mealea-frames.js';
import { FX } from './beng-mealea-fx.js';
import { FLAME_PICTURES } from './beng-mealea-passages-flames.js';
import { HUNG_PICTURES } from './beng-mealea-passages-hung.js';

// what came down over the squeeze and what holds the rest up (bm_scene_pass_fallen.py), drawn in the zone's
// own light already
const FALLEN = Object.fromEntries(
  [
    ...['pass-slid', 'pass-stone-long', 'pass-stone-short', 'pass-prop', 'pass-prop-down'],
    ...['pass-prop-stone', 'pass-held', 'pass-held-roots', 'pass-landed'],
    ...['pass-landed-lit', 'pass-landed-dim'],
  ].map((name) => [name, {}]),
);

// the stones they come out between go up into the vault (bm_scene_pass_lips.py),
// and hold still while the roots sway
const ROOTS = Object.fromEntries(
  [1, 3, 4, 5].map((root) => [
    `pass-roots-${root}`,
    {
      lift: 8,
      file: `dress/pass-roots-${root}`,
      frames: ['', '-1', '', '-2'].map((side) => `dress/pass-roots-${root}${side}`),
      period: 38 + root * 3,
    },
  ]),
);

// they hang till a hero is under them, then burst out through the light, once
const BATS = {
  file: 'dress/pass-bats-0',
  frames: [...numbered('dress/pass-bats', 5), ...numbered('dress/pass-bats-fly', 6)],
  period: 5,
  bolts: { rests: 1, restPeriod: 60, wings: 6, near: 92, speed: 1, rise: 0.12, ticks: 260 },
};

export const PASSAGES_PIECES = {
  dress: {
    'pass-heap': {},
    'pass-buried': {},
    'pass-mound': {},
    'pass-drum': {},
    'pass-gap': {},
    'pass-stub': {},
    'pass-lamp-block-dark': { sink: 2 },
    'pass-lamp-cellar': {},
    'pass-arcade': { sink: 10, behind: true },
    'pass-niche': { sink: 2, behind: true },
    'pass-shoring': { sink: 1 },
    'pass-store-shore': {},
    'pass-store-carvings': {},
    'pass-bats': BATS,
    'pass-great-root': { sink: 3 },
    'pass-winch': { sink: 2 },
    ...ROOTS,
    ...FALLEN,
  },
  decks: {
    bmPillarStub24: { file: 'decks/pillar-stub-24', walk: 1 },
    bmPillarStub32: { file: 'decks/pillar-stub-32', walk: 1 },
    bmPlankWalk32: { file: 'decks/plank-walk-32', walk: 1 },
    bmPlankWalk48: { file: 'decks/plank-walk-48', walk: 1 },
    passCornice: { file: 'decks/pass-cornice-80', walk: 1 },
    passWalkWest: { file: 'decks/pass-walk-64', walk: 1 },
    passWalkEast: { file: 'decks/pass-walk-96', walk: 1 },
    passShelf: { file: 'decks/pass-shelf-64', walk: 1 },
  },
  fx: [
    'pass-shade',
    ...numbered('pass-gleam', 4),
    ...numbered('pass-gleam-warm', 4),
    ...numbered('pass-gleam-cold', 4),
    'pass-drum-top',
    ...numbered('pass-drum-under', 4),
    ...['flood', 'hall', 'store'].flatMap((over) => numbered(`pass-waver-${over}`, 8)),
    ...numbered('pass-under', 4),
    ...numbered('pass-drain', 4),
    ...numbered('pass-low-hall', 4),
    ...numbered('pass-low-store', 4),
    ...numbered('motes-pale', 4),
    ...numbered('dust-small-cool', 7),
    ...numbered('drip-long', 11),
    ...['pass-lamp-under', 'pass-lamp-under-low'],
    ...numbered('pass-lamp-low-0', 2),
    ...numbered('pass-lamp-low-1', 2),
    ...numbered('pass-shrine', 3),
    ...HUNG_PICTURES,
    ...FLAME_PICTURES,
    ...numbered('pass-bat', 6),
    ...numbered('pass-bat-far', 6),
    ...Array.from({ length: 7 }, (_, lamp) =>
      ['0', '1', 'mid', 'small', 'bowl'].map((size) => `pass-lamp-${lamp}-${size}`),
    ).flat(),
    ...numbered('pass-fall', 12),
    ...numbered('pass-hang', 4),
    ...FX.flameLamp,
    ...FX.flameCandle,
    ...['halo-lamp', 'halo-candle', 'shaft-pass', 'pool-pass'],
    ...FX.smokeOut,
    ...FX.her,
    ...FX.flood,
    ...numbered('splash-flood', 6),
    ...numbered('glints-flood', 6),
  ],
};
