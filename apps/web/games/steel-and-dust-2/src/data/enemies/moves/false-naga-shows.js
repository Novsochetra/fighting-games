// what the False Naga is drawn as on each tick of a move whose drawings come from several strips
// (`shows`, sim/bosses/false-naga-frames.js), as [tick, strip, frame];
// data/enemies/false-naga-sheet.js says which strips it has
const from = (start, strip, marks) => marks.map(([at, frame]) => [start + at, strip, frame]);

export const showing = (strip, marks) => from(0, strip, marks);

export const standing = (at) => [at, 'idle', 0];

// a machine that shuts down: its hood folds, its eye goes out, and it sinks straight as a post
const SHUTS = [
  [0, 4],
  [2, 3],
  [4, 2],
  [6, 1],
  [11, 0],
];

// it comes up the same post, dark; its eye burns, and its hood opens blade by blade from below
const WAKES = [
  [0, 0],
  [12, 1],
  [23, 2],
  [26, 3],
  [29, 4],
];

export const dives = (start = 0) => from(start, 'rise', SHUTS);

export const rises = (start) => from(start, 'rise', WAKES);

// only its eye comes on, as it goes on at once
export const wakes = (start) => from(start, 'rise', WAKES.slice(0, 2));

// how far under its place it is while it does, as [tick, world pixels]; the pool closes over it from
// the tick `ENTERS` on, and all of it is gone by `GONE`
const UNDER = 96;
const RISES = 26;
export const ENTERS = 14;
export const GONE = 27;
export const GOES_DOWN = [
  [0, 0],
  [13, 0],
  [GONE, UNDER],
];
export const comesUp = (start) => [
  [start, UNDER],
  [start + RISES, 0],
];
