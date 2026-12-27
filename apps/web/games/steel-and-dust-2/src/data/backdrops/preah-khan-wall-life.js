const framesOf = (name, beats) => beats.map((i) => `${name}-${i}`);

export const plays = (name, beats, period, own) => ({
  ...{ file: `${name}-0`, frames: framesOf(name, beats), period },
  ...own,
});

// a breath of wind now and then, and over it goes for as long as a gust blows
export const sways = (name, period = 10) => ({
  file: `${name}-0`,
  frames: [0, 0, 1, 0, 1, 2, 3, 2, 3, 3].map((i) => `${name}-${i}`),
  period,
  wind: true,
});

// a bird sits, or pecks through its first `rests` frames, and is off up and ahead as a hero comes `near`
const bolts = (name, beats, { period = 5, ...flight }) => ({
  ...{ file: `${name}-0`, frames: framesOf(name, beats), period, sink: 1 },
  bolts: flight,
});

const FLYING = [0, 1, 2, 3, 2].map((i) => `road/myna-${i}`);

// it looks about, looks back, bends to pick, before anybody comes near; `poses` tells one from the next
const myna = (poses) => ({
  ...bolts('road/myna', [], { near: 62, rests: poses.length, restPeriod: 46, wings: 4 }),
  file: poses[0],
  frames: [...poses, ...FLYING.slice(1)],
});

const STANDS = 'road/myna-0';
const LOOKS = 'wall/myna-looks';
const PICKS = 'wall/myna-picks';

// what lives at more than one place of the wall or the road
export const WALL_LIFE = {
  'w-myna': myna([STANDS, STANDS, LOOKS, STANDS, LOOKS]),
  'w-myna-looks': myna([LOOKS, STANDS, LOOKS, LOOKS, PICKS, PICKS]),
  'w-myna-picks': myna([PICKS, STANDS, PICKS, LOOKS, STANDS]),
  // three that peck on the low course of the landing, one of them up on a broken stone
  'w-sparrows': bolts('wall/sparrows', [0, 1, 0, 2, 4, 3, 'off-0', 'off-1', 'off-2', 'off-3'], {
    ...{ near: 58, rests: 6, restPeriod: 22, wings: 4 },
  }),
};
