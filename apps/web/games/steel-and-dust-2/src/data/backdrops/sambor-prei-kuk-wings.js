const beats = (name, order = [0, 1, 2, 1]) => order.map((frame) => `${name}-${frame}`);

export const FLOCK = { kind: 'birds', plane: 'back', frames: beats('far-bird') };
export const BATS = { kind: 'bats', plane: 'front', frames: beats('far-bat') };
// a glide, then the two strokes of a flap
export const KITES = { kind: 'vultures', plane: 'back', frames: beats('kite', [0, 1, 2]) };
export const BUTTERFLIES = {
  kind: 'butterflies',
  plane: 'back',
  frames: ['dress/butterfly', 'dress/butterfly-pale'].map((name) => beats(name, [1, 0, 2, 0])),
};

export const WINGS_FX = [
  ...new Set([FLOCK, BATS, KITES, BUTTERFLIES].flatMap(({ frames }) => frames.flat())),
];
