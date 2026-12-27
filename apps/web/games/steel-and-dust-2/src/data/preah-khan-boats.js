import { OX_CARTS } from './preah-khan-carts.js';

// what carries the heroes and the raiders on the Preah Khan road, in the shape of BOAT_KINDS: a war
// elephant with a fighting deck lashed over it, the ox-carts in chase, and a raft on a rope. Their
// numbers come from the scripts that write the pictures (pk_boats_*.py).
//
// A picture may be a strip (`frameWidth`), at `density` sheet pixels to a world pixel. A kind's own
// picture is its deck: nobody walks nearer to its end than `brink`, nor does loot lie nearer than `lootIn`, and
// its `boards` meet there, for the light on them while it waits;
// the pictures `under` it are drawn first, each with its own place for that deck.
// Its `gait` steps by the way gone, a frame every `stride` world px, never by the clock, or its feet
// would slide: a picture `walks` from that frame of its strip on, `stands` a loop of its own while the
// boat does not move, `loops` whatever it does (a bell), `raises` its trunk as the boat calls, and
// `sprays` once from the trunk held up in a pool, and `drinks` where its zone says there is water at the
// mooring: its trunk goes down once (`lowers`), then from the water (for `dips` ticks) to its mouth
// (`swallows`) and back, over and over. Where he wades the tip of it `dabs` the water. A wreck `topples` once and lies as its last frame; what
// `flees` it runs on ahead at a `speed` of its own.
// `falls` are the gait's footfalls, [frame, x from the deck's left end, heard], `feet` world px under
// the deck; a foot stays `down` so many frames and is so many px `wide` where it goes into water, and a
// picture `wets` its legs there: a strip in the road's `fx` of what is dark then, from that row of its own
// Dry, a footfall raises a `puff`, and `trails` leave theirs behind them, `at` so far from the deck's left end; its
// `shade` lies on the ground from `left` of its deck, `under` its feet by so much, and goes with its first and last
// foot (`feet`) into a pool.
//
// a bell hangs straight on its first frame and half way round
const BELL = { from: 0, frames: 8, period: 6 };
const TRUNK = { from: 20, frames: 8, period: 4, hold: 40 };
const DRINK = { from: 28, frames: 10, lowers: 4, period: 6, dips: 70, swallows: 44, after: 6 };

// what the heroes all cross on together: it keeps its pace, with no swell under it
const CROSSING = {
  brink: 8,
  lootIn: 12,
  loops: BELL,
  surge: 0,
  calm: true,
  slow: true,
  steady: true,
  waitsForAll: true,
  carriesAir: true,
  carriesLoot: true,
};

export const PREAH_KHAN_BOATS = {
  elephant: {
    ...CROSSING,
    file: 'elephant-deck.png',
    density: 2,
    frameWidth: 212,
    width: 104,
    deckLeft: 2,
    topY: 40,
    boards: [0, 28, 52, 80, 104],
    speed: 0.6,
    calls: { waiting: 'bell', off: 'trumpet', moored: 'trumpet' },
    shade: { sprite: 'pkBullShade', left: -24, under: -1, feet: [15, 92] },
    gait: {
      frames: 20,
      stride: 2,
      feet: 66,
      puff: 'pkStepPuff',
      // the frame nearest to how he stands
      starts: 4,
      down: 14,
      wide: 12,
      falls: [
        [0, 40],
        [5, 83, true],
        [10, 43],
        [15, 86, true],
      ],
    },
    under: [
      {
        file: 'elephant.png',
        frameWidth: 196,
        width: 104,
        deckLeft: 6,
        topY: -14,
        walks: 0,
        stands: { from: 20, frames: 8, period: 11 },
        wets: { name: 'bull-wet', row: 94 },
      },
      {
        file: 'elephant-head.png',
        frameWidth: 136,
        width: 104,
        deckLeft: -132,
        topY: -12,
        walks: 0,
        stands: { from: 0, frames: 20, period: 9 },
        raises: TRUNK,
        drinks: DRINK,
        dabs: { at: 100, swings: 3.6 },
      },
      {
        file: 'elephant-spray.png',
        frameWidth: 128,
        width: 104,
        deckLeft: -238,
        topY: 52,
        sprays: { frames: 18, period: 5, raised: TRUNK },
      },
    ],
  },
  ...OX_CARTS,
  // its rope runs over the heads of its two posts (`ropeAt`, on the sheet), hung in a shallow bow (`slack`) and
  // drawn `twisted`, in lengths
  ropeRaft: {
    ...CROSSING,
    file: 'rope-raft-swing.png',
    frameWidth: 116,
    width: 96,
    deckLeft: 10,
    topY: 29,
    // its painted logs have the evening along their edge: no other light on them while it waits
    boards: [],
    ripples: true,
    calls: { waiting: 'bell', off: 'bell', way: 'bell', moored: 'bell' },
    ropeAt: [
      [16, 15],
      [99, 10],
    ],
    rope: { slack: 0.5, inks: 'evening', twisted: true },
  },
};

// the files of the pictures drawn under any of `kinds`
export const picturesUnder = (kinds) =>
  Object.values(kinds).flatMap(({ under = [] }) => under.map(({ file }) => file));
