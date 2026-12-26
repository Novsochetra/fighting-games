// what stands in the water of the Gallop and goes by behind the raft: pieces of the zone's dressing
// by name, with the morning's air on them so the fight before them is read first (np_gallop_passing.py),
// each with how far under the raiders' waterline its foot is, and where the water breaks round it:
// [from its middle, how wide] for each foot; lotus stalks are too thin to break it, and pads lie on the
// lake. A field is what grows in one beat of the crossing; `null` is open water, and most of it is:
// each beat has one large thing of its own (LANDMARKS, the stranded, the sandbar, the great trees)
const LILY_BUD = ['pale-lily-bud', 0];
const LILY_TORN = ['pale-lily-torn', 0];
const LILY_DRIFT = ['pale-lily-drift', 0];
const LOTUS_OPEN = ['pale-lotus-open', 0];
const LOTUS_OLD = ['pale-lotus-old', 0];
const FORK = ['pale-dead-fork', 5, [[-3, 12]]];
const CATTAILS = ['pale-cattails', 4, [[0, 36]]];
const OLD_BLOCKS = ['pale-old-blocks', 7, [[0, 78]]];
const BROKEN_WALK = [
  'pale-broken-walk',
  4,
  [
    [-36, 6],
    [-13, 6],
    [12, 6],
    [36, 6],
  ],
];
const LOTUS_A = ['pale-lotus-a', 9, []];
const LOTUS_B = ['pale-lotus-b', 9, []];
const LOTUS_LOW = ['pale-lotus-low', 0];

export const FIELDS = {
  forest: [null, null, FORK, null, null, LILY_BUD, null, null],
  bar: [CATTAILS, null, null, null, null, FORK, null, null],
  shoal: [null, null, BROKEN_WALK, null, null, null, null, LILY_DRIFT],
  lotus: [LOTUS_A, LOTUS_LOW, null, LOTUS_B, LOTUS_OPEN, null, LOTUS_A, null, LOTUS_OLD],
  open: [null, null, null, LILY_TORN, null, null, null, null, null, null],
  island: [LOTUS_B, null, null, OLD_BLOCKS, null, null, CATTAILS, null, null, null],
};

// what is seen only once on the whole crossing, each in its beat, so far ahead of the stern as the
// beat begins
export const LANDMARKS = [
  { beat: 0, ahead: 330, name: 'pale-dead-tree-nest', sunk: 7, feet: [[0, 30]] },
  // the first fight lasts long: a drowned branch goes by behind it, and after a while the fishing
  // people's lift net with their empty canoe under it
  { beat: 0, ahead: 590, name: 'pale-branch', sunk: 5, feet: [[18, 40]] },
  {
    ...{ beat: 0, ahead: 1016, name: 'pale-fishing-sweep', sunk: 4 },
    feet: [
      [-34, 10],
      [-8, 9],
    ],
  },
  { beat: 0, ahead: 1084, name: 'pale-canoe-empty', sunk: 6, feet: [[0, 104]] },
];
