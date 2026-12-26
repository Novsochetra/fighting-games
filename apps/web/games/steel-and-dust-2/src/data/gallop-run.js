// how a lake is crossed at a gallop (a zone's `gallop`): the raft goes a little way over the lake
// between fights and holds there while the scenery runs on past it, so a lake of four screens is
// ridden over for as long as the fights on it last. Px and ticks; `to` is how far past the near bank
// the raft's stern goes in a beat
export const GALLOP_PACE = {
  full: 2,
  // px a tick more, each tick
  gain: 0.03,
  // what the raft loses as it glides in to its mooring, and the least it goes at
  glide: 0.018,
  creep: 0.3,
};

// a beat ends when its raft has come as far as it goes and its wave is beaten, or `ticks` after it
// came there; what stands in the water from then on is of the next beat's `field` (gallop-fields.js)
// `clear` asks for every raider down, where else one may be left; `calm` is how long the raft lies
// at its place before the wave comes; over the lotus he goes slowly, with nobody to fight, so what
// swims before the bow is seen
export const GALLOP_BEATS = [
  { to: 234, field: 'forest', wave: 0, clear: true },
  { to: 300, field: 'bar', ticks: 120 },
  { to: 444, field: 'shoal', wave: 1, clear: true },
  { to: 444, field: 'lotus', pace: 1.2, ticks: 260 },
  { to: 654, field: 'open', wave: 2, clear: true, calm: 138 },
  { to: Infinity, field: 'island' },
];

// the stranded people: in which beat each comes by, how far ahead of the raft's stern when it
// begins, the hand it leaves (how far along, how high over the deck), and what they throw aboard, the
// last of them up on the thatch
export const STRANDED = [
  {
    beat: 1,
    ahead: 420,
    who: 'elders',
    hand: [24, 59],
    gift: ['coin', 'coin', 'coin', 'coin', 'apple'],
  },
  {
    beat: 3,
    ahead: 420,
    who: 'boy',
    hand: [-1, 52],
    gift: ['coin', 'apple', 'coin', 'gem', 'apple', 'coin'],
  },
  {
    beat: 4,
    ahead: 372,
    who: 'pair',
    hand: [13, 38],
    gift: ['apple', 'coin', 'gem', 'coin'],
    onRoof: true,
  },
];

// they throw while they are still ahead of the bow, so it is seen before the thatch hides them, and give
// thanks once they are `clear` of it, so far from the raft's stern
export const TOSS = {
  ...{ ticks: 44, height: 46, reach: 192, spread: 1.1, clear: 48 },
  // where along the raft it may come down, on its deck and on its roof
  ...{ deck: [24, 168], roof: [106, 138] },
};

// where the view stands on the raft: `stern` keeps its bow, the rope and the horse in sight under way,
// `arrive` takes its place as Balaha comes, so all of his coming shows, and `landed` at the mooring, so
// the gate and its tree do; it goes over to that over the last `landing` px of the way
export const GALLOP_VIEW = { stern: 76, arrive: 102, landed: 60, landing: 190 };

// how a raft rides the water, in half pixels of the world, and only under way
export const RAFT_BOB = { rates: [0.083, 0.051], shares: [0.7, 0.5], most: 1 };

export const BALAHA = {
  // his withers ahead of the raft's bow, at rest and with the rope drawn tight
  lead: { slack: 50, taut: 80 },
  waterY: 196,
  // px a tick he comes and goes at with nothing to draw
  free: 3.2,
  // frames of his gallop a tick, standing start, and more for each px a tick
  gait: { least: 0.09, more: 0.08 },
  // his first two strides against the raft's weight: how many frames, and frames a tick
  heavy: { frames: 16, gait: 0.14 },
  far: { ticks: 170, y: 152, pace: 0.24 },
  // how long he is out of sight on the right as he turns to them, and when his rings come in from there
  turns: 52,
  rings: [18, 30, 42],
  // a hero this near the raft's stern, or on it, is who he comes to; how far inside the screen's
  // right edge his berth must be before he runs in
  near: 80,
  seen: 40,
  // the rope flies to him over these ticks before he draws
  ties: 18,
  // how long he waits for the second of two heroes who is still on the jetty
  patience: 360,
  // waiting he breathes, and paws for the last part of every so many ticks
  waits: { paws: 36, stroke: 9, every: 170, breath: 34 },
  // where he stops past the far bank, and how near a hero has to come to be knelt to
  stop: 360,
  greets: 118,
  // the row he leaves by, on the lake behind the road
  leaves: 168,
  // ticks into that leap till his hooves are over the stones that he then goes behind
  clears: 6,
  // the last look at him, far off over the lake he came by
  gone: 190,
};

// his gallop, eight frames of one stride: which hooves come down as each begins, how far ahead of his
// withers, as a ring on the water or with a fan of spray behind it
export const GALLOP_STRIDE = {
  frames: 8,
  strikes: {
    2: [[17, 'ring']],
    3: [
      [1, 'ring'],
      [7, 'spray'],
    ],
    5: [
      [-9, 'ring'],
      [-12, 'fan'],
    ],
    6: [
      [-10, 'ring'],
      [-18, 'fan'],
    ],
    7: [[-24, 'spray']],
  },
};
