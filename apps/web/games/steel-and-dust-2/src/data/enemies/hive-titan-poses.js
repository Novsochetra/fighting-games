// the Hive Titan's looks and the poses of his claws, as frames of his sheet: `loop` goes round, each frame for
// `hold` ticks. Each but the first is reached from another (`by`) through the frames of its `way`, and
// left the same way back, so no look or claw ever jumps
export const LOOKS = {
  calm: { strip: 'idle', loop: [0, 0, 0, 1, 2, 2, 1], hold: 9 },
  wrath: {
    strip: 'walk',
    loop: [0, 1],
    hold: 8,
    by: 'calm',
    way: [
      ['idle', 1],
      ['idle', 2],
    ],
  },
  open: { strip: 'attack', loop: [0], hold: 8, by: 'wrath', way: [['walk', 1]] },
  wide: { strip: 'attack', loop: [1], hold: 8, by: 'open', way: [] },
  full: { strip: 'puff', loop: [0], hold: 8, by: 'calm', way: [['idle', 1]] },
  blow: { strip: 'idle', loop: [1], hold: 8, by: 'full', way: [] },
  sad: { strip: 'hurt', loop: [0], hold: 8, by: 'calm', way: [['ko', 0]] },
  // his jaw hangs open already, so it opens on from there, with no anger between
  given: { strip: 'attack', loop: [1], hold: 8, by: 'sad', way: [['attack', 0]] },
  peace: { strip: 'ko', loop: [0], hold: 8, by: 'sad', way: [] },
  breaking: { strip: 'ko', loop: [1], hold: 8, by: 'sad', way: [] },
};

// `Lit` is a claw whose plates stand open: it takes double, and its light says so
export const HAND_POSES = {
  hang: { strip: 'hang', loop: [0], hold: 9 },
  fist: { strip: 'fist', loop: [0], hold: 9, by: 'hang', way: [] },
  down: { strip: 'fist', loop: [1], hold: 9, by: 'fist', way: [] },
  limp: { strip: 'limp', loop: [0], hold: 9, by: 'hang', way: [] },
  limpLit: { strip: 'limp', loop: [1, 1, 1, 1, 0, 1, 0, 1], hold: 4, by: 'limp', way: [] },
  palmLit: { strip: 'palm', loop: [0], hold: 9, by: 'limp', way: [] },
  lean: { strip: 'lean', loop: [0], hold: 9, by: 'hang', way: [] },
  cup: { strip: 'wall', loop: [0], hold: 9, by: 'hang', way: [] },
  wall: { strip: 'wall', loop: [1], hold: 9, by: 'cup', way: [] },
  core: { strip: 'wall', loop: [2], hold: 9, by: 'cup', way: [] },
};

export const WAY_HOLD = 3;
