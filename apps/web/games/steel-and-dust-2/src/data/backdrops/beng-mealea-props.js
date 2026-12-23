import { numbered } from './beng-mealea-frames.js';

// Beng Mealea's props, drawn by concepts/stages/beng-mealea/scripts/bm_props.py. A picture that stands
// has a contact shadow 2 rows deep, so it sinks as far into its ground. A thing that stands in two
// zones is there twice, each time in that zone's light, by the zone's name and its own
const byZone = (things) =>
  Object.entries(things).flatMap(([name, zones]) => zones.split(' ').map((at) => `${at}-${name}`));

const COVERS = ['planks', 'stones', 'jars', 'fallen-gable', 'crib', 'crates'].map(
  (name) => `hide-${name}`,
);

const SMALL = byZone({
  'tool-bag': 'moat field',
  coil: 'moat field roof',
  'saw-horse': 'field',
  mats: 'moat roof pass',
  gourd: 'moat field roof',
  carvings: 'pass',
  tray: 'moat field',
  'lotus-pot': 'field',
  marigolds: 'moat pass heap',
  balusters: 'pass',
  finial: 'moat roof',
  'finial-fallen': 'roof',
  drums: 'field',
  'gable-tip': 'field',
  window: 'pass',
  'stones-0': 'moat roof',
  'stones-1': 'moat field',
  'stones-2': 'roof pass',
  'chips-0': 'moat field roof pass',
  'chips-1': 'roof',
  sawdust: 'field',
  'mushrooms-0': 'moat field',
  'mushrooms-pale': 'pass',
  hat: 'field',
});

const GROWTH = [
  ...['moat-grass', 'moat-fern', 'moat-leaves', 'pass-fern', 'pass-leaves'].flatMap((name) =>
    numbered(name, 2),
  ),
  ...['field-fern-1', 'roof-fern', 'roof-leaves-1'],
];

// a lamp that her light or the court's clock governs stands there `-dark`, its flame a loop of its own
const DARK_LAMPS = byZone({
  'lamp-pole-dark': 'roof pass',
  'lamp-floor-dark': 'pass',
  'lamp-court-dark': 'heap',
});

// its zones, frames, ticks a frame, and how it stands; `lit` is the middle of its flame in the picture
const PLAYING = {
  'lamp-pole': ['moat', 4, 6, { sink: 2, lit: [[4, 5]] }],
  'lamp-floor': ['pass', 4, 6, { sink: 2, lit: [[3, 5]] }],
  'lamp-shelf': ['pass', 4, 6, { lit: [[4, 7]] }],
  incense: ['moat field pass', 4, 12, { sink: 2 }],
  // a puddle fills the worn places of the paving, so all of it but its glint lies in the ground
  'puddle-28': ['pass', 3, 16, { sink: 4 }],
  'puddle-42': ['pass', 3, 16, { sink: 4 }],
};

const loop = (name, count, period) => ({
  file: `dress/${name}-0`,
  frames: numbered(`dress/${name}`, count),
  period,
});

const playing = Object.entries(PLAYING).flatMap(([thing, [zones, count, period, stands]]) =>
  byZone({ [thing]: zones }).map((name) => [name, { ...loop(name, count, period), ...stands }]),
);

const each = (names, options) => Object.fromEntries(names.map((name) => [name, { ...options }]));

export const BENG_MEALEA_PROPS = {
  ...each([...COVERS, ...SMALL, ...GROWTH, ...DARK_LAMPS], { sink: 2 }),
  // no shadow: hung, on its way down, or part of a wall
  ...each(['field-garland', 'field-span-post-lean', 'pass-lamp-shelf-dark', 'stone-loose'], {}),
  // it lies over the edge of its ground: its last rows hang down the kerb
  'roof-moss': { sink: 4 },
  'moat-spirit-house': { sink: 2, lit: [[12, 20]] },
  ...Object.fromEntries(playing),
};
