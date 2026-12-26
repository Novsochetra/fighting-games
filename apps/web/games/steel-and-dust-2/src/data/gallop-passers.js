// how far one stands from the next, how much of that it may be off by, and how close to the banks
// none stands
export const PASSERS = {
  every: 78,
  loose: 30,
  seen: 420,
  banks: [150, 46],
  // in the lotus field they stand closer
  thick: { lotus: 2 },
  rows: [188, 192],
};

// the sandbar with its fence of fish stakes: in which beat, how far ahead of the raft's stern as the
// beat begins, and how much of the way it takes up
export const SANDBAR = { beat: 1, ahead: 540, width: 208, y: 192 };

// the egrets on it, each as [how far along it, how far up, how fast it flies off]; `bolts` is how far
// ahead of the stern they go up, before the horse's nose reaches them
export const EGRETS = {
  birds: [
    [14, 12, 1.5],
    [27, 9, 2.4],
    [43, 7, 1.9],
    [58, 5, 2.7],
    [84, 3, 1.7],
    [101, 4, 2.2],
    [124, 2, 2.9],
    [141, 3, 1.4],
    [158, 5, 2.5],
    [166, 8, 2],
    [182, 7, 3],
    [197, 9, 1.6],
    [6, 8, 2.1],
    [50, 4, 3.1],
    [70, 2, 1.8],
    [113, 3, 2.4],
    [133, 2, 1.5],
    [190, 5, 2.8],
  ],
  bolts: 330,
  crouches: 22,
  climbs: 0.62,
  flaps: 5,
};

// fish that leap in the raft's wake, clear of its hull and of the horse: one to so much of the way, how far
// ahead of the stern at least and at most, how many ticks it is in the air and how long the water it broke
// is seen, and how high it goes; none comes down nearer than `clear` to a bank
export const LEAPS = {
  ...{ every: 210, loose: 120, ahead: [-24, -8] },
  ...{ over: 29, breaks: 13, height: 19, along: 30, clear: 24, y: 193 },
};

// the False Naga in the lotus field: the raft comes up with it as the field begins; it keeps before the
// bow for a while, in the open water behind the horse, then falls back under the raft and away astern
export const FALSE_NAGA = {
  beat: 3,
  after: 10,
  over: 290,
  // its way, by how far through it it is and where its middle is from the raft's stern
  way: [
    [0, 400],
    [0.22, 252],
    [0.62, 240],
    [0.8, 130],
    [1, -136],
  ],
  y: 205,
  strokes: 4,
  period: 8,
  // how far up and down it goes as it swims, and how fast
  heaves: { by: 1.6, ticks: 11 },
  // the lake is deep where it passes: how much of the pass its floor takes to go down and to come up
  // again, and how much of the floor and of the horse's image is gone there
  deep: { ramp: 0.12, floor: 0.9, mirror: 0.75 },
  // the air it lets go: where its jaws are from its middle, how many bubbles, ticks each rises for and px
  // a tick it rises and stays behind
  breath: { jaws: [54, -5], count: 7, ticks: 56, rises: 0.2, falls: 1.3 },
};
