import { gridOf } from './25-neak-pean-grid.js';

const { at: pools } = gridOf(0);
const { at: conduit } = gridOf(4);
const { at: island } = gridOf(8);

// they leap aboard in poses of their own, and come down well inside the deck, apart from each other
const LEAP = { leaps: true, lands: { left: 40, right: 20 } };
// on the cradle one to each side of a hero who stands under its hook, clear of the fire pot's post
const CRADLE_LEAP = { ...LEAP, lands: { left: 24, right: 16 } };

// the raiders' dredging hoist, down through their pit: level ground under it in the pools from
// block 61 on, and in the conduit from the zone's wall to block 7; it goes across only once it is in
// the ground, so it leaves the one zone and comes into the other straight down
export const POOLS_EXIT = {
  kind: 'lift',
  down: true,
  at: pools(66),
  width: 80,
  arriveAt: conduit(1),
  ride: 420,
  brace: 30,
  ease: [40, 56],
  midFloor: 140,
  board: 16,
  driftOver: [0.25, 0.75],
  standAboard: true,
  opening: false,
  art: 'npHoist',
  // two raiders off the lamp-lit galleries, seen waiting there as the cradle comes down to them, then
  // two more down the hoist's own ropes once it has gone on
  fights: [
    {
      at: 0.5,
      kinds: ['oarsman', 'diver'],
      from: 'ledge',
      first: 'left',
      seen: true,
      ...CRADLE_LEAP,
    },
    { at: 0.65, kinds: ['diver', 'diver'], from: 'above', first: 'right', ...CRADLE_LEAP },
  ],
  // the cradle dips and swings under whatever lands on it
  swings: true,
  // the oarsman turns two blows of a guard here, then swings
  guards: 2,
  // the raiders above wind it up again once everyone has stepped off
  liftsOff: true,
  // they jam its winch as they come aboard: it holds, its rope straining, and slips a notch every so
  // often, so far down the way in the one fight and in the other
  jams: { every: 84, slips: 4, until: [0.574, 0.715] },
  // and one of their sacks comes down after them
  sack: { at: 0.732, damage: 6 },
};

// the old offerings the flood stirs up, which the carp knock aboard as they leap: over the end of the deck
// the well leaves open, a few coins, and a gem at the last. A piece rolls on by a third of the deck from the
// share it comes down at. Nothing to eat stands on the island, so four apples come with them
const coinsAt = (...shares) => shares.map((share) => ['coin', share]);
const FROM_LEFT = coinsAt(0.1, 0.3, 0.46);
const FROM_RIGHT = coinsAt(0.9, 0.7, 0.54);
const GIFTS = [
  { at: 112, from: 'right', pieces: FROM_RIGHT },
  { at: 176, from: 'left', pieces: [...FROM_LEFT, ['apple', 0.2]] },
  { at: 268, from: 'left', pieces: [...FROM_LEFT, ['apple', 0.2]] },
  { at: 312, from: 'right', pieces: FROM_RIGHT },
  { at: 372, from: 'right', pieces: [...FROM_RIGHT, ['apple', 0.62]] },
  {
    at: 424,
    from: 'right',
    pieces: [
      ['coin', 0.9],
      ['gem', 0.74],
      ['coin', 0.56],
      ['apple', 0.82],
    ],
  },
];

// the raft in the old well: the water lifts it to the island, and two raiders come aboard on the way
export const CONDUIT_EXIT = {
  kind: 'lift',
  at: conduit(64),
  width: 96,
  arriveAt: island(1),
  ride: 604,
  // at the rim it lies still while the water runs over
  rests: 44,
  // one diver, seen in the lit side tunnel as it comes down to the raft, then one with his oar up out of
  // the water at its other end, and no one after him: the way from there belongs to the noon and the island
  fights: [
    { at: 0.185, kinds: ['diver'], from: 'ledge', first: 'left', seen: true, ...LEAP },
    { at: 0.43, kinds: ['oarsman'], from: 'water', first: 'right', lands: LEAP.lands },
  ],
  guards: 2,
  // the water does not wait for them, but lifts the raft no higher than this with each aboard
  jams: { every: 1, slips: 1, until: [0.415, 0.51] },
  gifts: GIFTS,
  // it gives and tips under them more than the cradle on its rope does
  swings: 2,
  brace: 30,
  ease: [50, 60],
  board: 16,
  // it lies in the middle of the well for the second fight, and goes aside under the throat after it
  driftOver: [0.3, 0.8],
  standAboard: true,
  // no hole is cut in the island's paving: the raft comes to rest in the well's head
  opening: false,
  art: 'npWell',
};

// what the two ends add to their zones' dressing, `[offset, piece, where]` each
export const POOLS_EXIT_DRESS = [
  [pools(66) + 40, 'np-hoist-pit'],
  [pools(66) + 40, 'np-hoist-gantry'],
];

export const CONDUIT_EXIT_DRESS = [
  // at the screen's top, over the hole the cradle comes down through
  [0, 'np-hoist-mouth', 104],
  [conduit(62) - 2, 'np-well-foot'],
  [conduit(63), 'np-well-basin'],
  [conduit(61), 'np-well-sluice'],
  // the well's lintel, hanging over the chamber; it goes on from the wall the ride comes down with, so
  // it stands on the screen's own first column
  [conduit(48) - 4, 'np-well-lap', 118],
];
