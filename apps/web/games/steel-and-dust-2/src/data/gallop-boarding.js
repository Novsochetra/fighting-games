// how the raiders of the Gallop ride their rafts and come aboard (sim/gallop/boarders.js). A pose is
// a strip of the raider's own sheet, by kind: [strip, frames, ticks each]; the first three are what
// drives the raft, a pole leaned on or a blade drawn through the water, and the rest hold on. The prow
// raider rows with the low end of his blow, never with the paddle over his head
export const RIDING = {
  poler: ['vault', [9, 0, 1, 1, 1, 0], 10],
  oarsman: ['attack', [5, 6, 6, 8, 8], 10],
  prow: ['attack', [5, 6, 7, 7, 8, 0], 9],
  others: ['idle', [0, 1, 2, 3], 9],
};

// how one waits whose own idle holds his weapon ready to throw, so that a raised arm means a throw: his
// knife low, a look up over the thatch, a hand at his belt; a pose is [strip, frame], held for `ticks`
export const WAITS = {
  sling: [
    { pose: ['attack', 8], ticks: 24 },
    { pose: ['hurt', 3], ticks: 16 },
    { pose: ['attack', 8], ticks: 12 },
    { pose: ['attack', 7], ticks: 14 },
    { pose: ['attack', 8], ticks: 20 },
    { pose: ['hurt', 3], ticks: 22 },
  ],
};

// the frame each blade goes into the water in, and how far before him
export const STROKES = { oarsman: { frame: 6, ahead: 24 }, prow: { frame: 6, ahead: 28 } };

// low before a leap and as they come down from it
export const CROUCH = {
  poler: ['vault', 1],
  oarsman: ['attack', 6],
  prow: ['hop', 2],
  diver: ['attack', 1],
  sling: ['attack', 7],
  others: ['walk', 4],
};

// px each of them sways as his raft goes, and how quick
export const SWAY = { by: 1, rate: 0.11 };

// once alongside the first of a crew waits so long, each other so long after him; then he crouches,
// leaps so far along the deck, higher under the open sky than under the thatch, and is down for a few
// ticks as he lands
export const BOARD = {
  waits: 14,
  apart: 26,
  crouches: 10,
  lands: 9,
  reach: 30,
  inside: 16,
  // how far off the thatch's end
  off: 6,
  rise: { open: -4.4, thatch: -3.2 },
};

// a slinger goes up on the thatch instead and throws from there: how far in from its end he comes down,
// how far over its deck he rises on the way, and how many ticks he keeps to it before he may get off;
// `feet` is how near an end of its pole he may stand with both feet on it, `steps` px a tick he goes back
// in from further out
export const HOLDS = { kinds: ['sling'], inset: 22, over: 10, ticks: 260, feet: 12, steps: 0.7 };

// how a raft takes a weight that comes down on it: px it dips under one raider, how fast it comes
// back, and how long that lasts
export const DIP = { depth: 1.6, rate: 0.36, eases: 11, ticks: 40, heavy: 1.5 };

// one poler of a crew astern does not wait: while his raft is still so far from its berth he goes over
// the hero's head on his pole and comes down so far along the deck, by the thatch. The frames of his
// `vault` from plant to landing, by how fast he rises or falls
export const VAULT = {
  ...{ kind: 'poler', gap: 34, lands: 76, rise: -6.4 },
  frames: [2, 3, 4, 5],
  turns: [-3.4, 0, 3.4],
};

// the buffalo draws them on behind the heroes' raft for so long before it is let go, with so much water
// between the two rafts that all of it shows, surging in its harness: how far each pull brings it on,
// and how quick they come
export const HARNESS = { gap: 82, ticks: 58, surge: 3, rate: 0.17 };
