const playing = (name, beats, look) => ({
  file: `${name}-0`,
  frames: beats.map((beat) => `${name}-${beat}`),
  ...look,
});

const FLOWING = [0, 1, 2, 3];
const BURNING = [0, 1, 2, 3, 4, 5];
// what hangs lets itself be blown out and falls back, twice in a gust, then hangs still a while
const BLOWN = [0, 0, 1, 2, 3, 2, 3, 3, 2, 1, 1, 2, 1];

const hanging = (names, look) =>
  Object.fromEntries(
    names.map((name) => [name, playing(`dress/${name}`, BLOWN, { period: 8, ...look })]),
  );

// there and back, resting a beat longer at each end of its swing
const SWINGING = [0, 0, 1, 2, 3, 4, 4, 3, 2, 1];
// a crown in the storm: still a while, then a gust bends it, holds it and lets it go
const GUSTING = [0, 0, 0, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1];

// the kingfisher on the trunk turns its head and flicks its tail while it waits, then flies off
const KINGFISHER = {
  file: 'dress/kingfisher-0',
  frames: [0, 0, 1, 0, 0, 'flick', 2, 0].map((frame) =>
    frame === 'flick' ? 'dress/cut-kingfisher-flick' : `dress/kingfisher-${frame}`,
  ),
  period: 5,
  sink: 0,
  bolts: { rests: 6, restPeriod: 13, wings: 2, speed: 3.2, rise: 0.5 },
};

export const PHNOM_DA_CUT_DRESS = {
  ...hanging(['cut-vine-0', 'cut-vine-1', 'cut-vine-2']),
  ...hanging(['cut-hung-gully', 'cut-hung-yard'], { behind: true }),
  'cut-shrine': playing('dress/cut-shrine', BURNING, { period: 7, sink: 2 }),
  'cut-hearth': playing('dress/cut-hearth', BURNING, { period: 6 }),
  'cut-forge': playing('dress/cut-forge', BURNING, { period: 6 }),
  'cut-anvil': { sink: 2 },
  'cut-half-cut': { sink: 2 },
  'cut-krama': playing('dress/cut-krama', FLOWING, { period: 5 }),
  'cut-wall-gallery': { behind: true },
  'cut-wall-gully': { behind: true },
  'cut-wall-yard': { behind: true },
  'cut-crane': playing('dress/cut-crane', SWINGING, { period: 14, sink: 1 }),
  'cut-chute': playing('dress/cut-chute', FLOWING, { period: 4 }),
  'cut-fall': playing('dress/cut-fall', FLOWING, { period: 4 }),
  'cut-kingfisher': KINGFISHER,
  'cut-fig-wind': playing('dress/cut-fig-wind', GUSTING, { period: 6, sink: 2 }),
  'cut-corbel': { sink: 1 },
  'cut-raft': playing('dress/cut-raft', FLOWING, { period: 14, sink: 3 }),
  'cut-turtle': playing('dress/cut-turtle', FLOWING, { period: 17, sink: 3 }),
  'cut-weed': playing('dress/cut-adrift-weed', FLOWING, { period: 16, sink: 5 }),
  'cut-sawn-bank': {},
  'cut-sawn-gallery': {},
  'cut-sawn-crate': {},
  'cut-spur-beam': {},
  'cut-sawn-ramp': {},
  'cut-sawn-camp': {},
  'cut-sawn-low': {},
  'cut-sawn-end': {},
  'cut-scaffold': playing('dress/cut-scaffold', FLOWING, { period: 9, sink: 1 }),
  'cut-cart': { sink: 2 },
  'cut-fig-root': {},
  'cut-root-curtain': {},
  'cut-blocks': { sink: 2 },
  'cut-stack': { sink: 2 },
};
