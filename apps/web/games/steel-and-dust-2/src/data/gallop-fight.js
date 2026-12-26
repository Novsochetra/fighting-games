// no one goes nearer Balaha's withers than this while he draws the raft, so nobody stands on him
export const LANE = 48;

// raiders on one deck (within `level` rows) keep this far apart, each pair a little otherwise, and those
// without a turn to strike wait in a line this far from the hero, each a step further out
export const SPREAD = { apart: 22, loose: 14, push: 0.8, first: 54, step: 24, level: 14 };

// a diver comes up in front of the raft: along its deck, at its bow first, how long his bubbles rise
// first, how long he takes to haul himself up, how he hops in over the edge, and how long the water
// runs off him after that
export const CLIMB = { along: [168, 58, 120], bubbles: 46, hauls: 36, hop: -1.8, wet: 70 };

// his way up, by ticks since he broke the water: till when, in which frame of `npClimb`, and how far
// his hands are over the deck's edge as that part begins and as it ends. In the first two they lie on
// the lake, 13 under it; he takes hold of the deck in the third
export const HAUL = [
  { to: 7, frame: 0, up: [-24, -12] },
  { to: 15, frame: 1, up: [-14, -11] },
  { to: 22, frame: 2, up: [-4, 0] },
  { to: 30, frame: 3, up: [0, 0] },
  { to: 36, frame: 4, up: [0, 0] },
];

// once in the last wave a drowned tree leans over the raft as it goes by: the wave it comes in, the ticks
// it waits where nobody sits on it, how far off it comes in and is gone, how far off it is cried (once its limb is well in
// the picture, or nobody knows what is meant), the row its foot is on, and what of it strikes, counted from its tip: the limb whoever stands on the thatch, the twigs
// under it whoever stands on the open deck, and what a hero loses by it. Under the thatch nobody is
// touched, nor so near the stern, behind the jars: nobody is swept off into the lake from there
export const LIMB = {
  wave: 2,
  first: 150,
  from: 360,
  gone: -330,
  warns: 124,
  y: 191,
  roof: [0, 66],
  deck: [14, 42],
  stern: 26,
  damage: 12,
  // who sleeps on its boughs, and goes up over the raft as it is cried: where each stands from its tip
  // and over its foot's row, ticks he waits, and px a tick he makes over what the tree does
  egrets: {
    crouches: 7,
    climbs: 0.95,
    flaps: 4,
    birds: [
      { along: 21, up: 89, waits: 0, pace: 1.5 },
      { along: 43, up: 64, waits: 8, pace: 0.9 },
      { along: 130, up: 81, waits: 14, pace: 1.9 },
    ],
  },
};

// that tree brings two raiders, waiting on it: who they are, where each stands from its tip and
// over its foot's row (one by the fork, over the thatch he drops on, the other up on the trunk, more
// than a body apart), and how far along the thatch he lets himself down: the second one past its edge,
// down onto the open deck, so they are never one shape. `looks` is how each waits there and gathers
// himself over the last `gathers` px of the way, as [sheet, strip, frames, ticks each]
export const PERCHED = {
  kinds: ['diver', 'poler'],
  seats: [
    [94, 52],
    [65, 73],
  ],
  drops: [50, -26],
  hop: -1.8,
  gathers: 20,
  looks: {
    diver: {
      waits: ['boarders', 'diverWait', [0, 1, 2, 3], 11],
      gathers: ['boarders', 'diverLeap', [1], 1],
    },
    poler: {
      waits: ['poler', 'idle', [0, 1, 2, 3], 10],
      gathers: ['poler', 'vault', [6], 1],
    },
  },
};
