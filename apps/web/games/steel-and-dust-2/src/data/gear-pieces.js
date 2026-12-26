// what one knocked off his feet lets go of, and what is left of a board that breaks: it turns in the air,
// one end strikes, it springs off the ground, rocks and lies there a while. Each piece is a strip of its
// bearer's sheet. `spin` and `settle` are [frame, ticks], `settle` with how high over the ground too; the
// air slows its turning. `hub` is its middle over the foot of the frame, `lows` how far each drawing of
// the spin reaches under that, and one that comes down `flat` begins to settle at its step `lays`. `lies`
// is where it comes to rest before one who will take it up again
export const GEAR_PIECES = {
  loose: {
    rise: 3.4,
    weight: 0.24,
    slide: 1.1,
    hub: 17,
    ahead: 17,
    lies: 12,
    swings: 22,
    spin: [2, 3, 3, 3, 3, 3, 3, 4, 4, 5, 9].map((ticks, turn) => [turn % 8, ticks]),
    lows: [17, 13, 4, 13, 17, 13, 4, 13],
    flat: [2, 6],
    lays: 2,
    settle: [
      [1, 3, -4],
      [8, 3, 0],
      [9, 4, 4],
      [9, 3, 2],
      [9, Infinity, 0],
    ],
    dust: 10,
    sound: 'boardClap',
  },
  // the upper half of a broken board goes over his shoulder, the lower one tumbles off before him
  halfHigh: {
    rise: 4.2,
    weight: 0.25,
    slide: 1.3,
    hub: 8,
    ahead: 13,
    spin: Array.from({ length: 18 }, (_, turn) => [turn % 6, 3]),
    lows: [9, 4, 7, 7, 3, 9],
    flat: [1, 4],
    lays: 1,
    settle: [
      [0, 2, 1],
      [6, 4, 4],
      [6, 3, 2],
      [6, Infinity, 0],
    ],
    dust: 6,
    sound: 'boardKnock',
  },
  halfLow: {
    rise: 2.4,
    weight: 0.24,
    slide: -0.9,
    hub: 9,
    ahead: 15,
    spin: Array.from({ length: 16 }, (_, turn) => [turn % 8, 3]),
    lows: [9, 10, 10, 9, 3, 9, 9, 3],
    flat: [4, 7],
    lays: 1,
    settle: [
      [0, 2, 1],
      [8, 4, 3],
      [8, Infinity, 0],
    ],
    dust: 6,
    sound: 'boardKnock',
  },
  // it goes the other way, over the head of whoever struck him
  oar: {
    rise: 4.8,
    weight: 0.26,
    slide: -1.7,
    hub: 11,
    ahead: -4,
    lies: -2,
    swings: 36,
    spin: Array.from({ length: 24 }, (_, turn) => [turn % 8, turn < 8 ? 2 : 3]),
    lows: [11, 10, 3, 10, 11, 10, 3, 10],
    flat: [2, 6],
    lays: 1,
    settle: [
      [1, 2, 0],
      [8, 4, 5],
      [8, 3, 3],
      [8, Infinity, 0],
    ],
    dust: 4,
    sound: 'boardKnock',
  },
};

// ticks it lies there before it is gone
export const GEAR_LIES = 240;
