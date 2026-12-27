const BEAT = 6;
const STRIDE = 7;
const BREATH = 13;
export const FOLD_LASTS = 40;
export const BOW_LASTS = 84;
export const STEP_LASTS = 32;
// he leaves the paving this far into the step up to his ledge, and has his feet on it again from here
export const SPRINGS_AT = 8;
export const ON_LEDGE = 26;
export const RAISE_LASTS = 44;
export const STONE_LASTS = 60;

const loop = (time, ticks, frames) => Math.floor(time / ticks) % frames;
const atMost = (last, frame) => Math.min(last, Math.floor(frame));

// the frame of each phase of his calming (calm.js), by how long it has lasted
export const KRUT_FRAMES = {
  start: ({ time }) => ['idle', loop(time, BEAT, 8)],
  glide: ({ time }) => ['idle', loop(time, BEAT, 8)],
  fold: ({ time }) => (time < 16 ? ['land', 0] : ['perch', loop(time, BREATH, 4)]),
  look: ({ time }) => ['perch', loop(time, BREATH, 4)],

  bow: ({ time }) =>
    time < BOW_LASTS - 24
      ? ['bow', atMost(2, time / 12)]
      : ['bow', atMost(1, (BOW_LASTS - time) / 12)],

  walk: ({ time }) => ['walk', loop(time, STRIDE, 8)],

  step: ({ time }) => {
    if (time < SPRINGS_AT || time >= ON_LEDGE) {
      return ['ascend', time < SPRINGS_AT ? 0 : 1];
    }

    return ['rise', time < SPRINGS_AT + 6 ? 1 : 2];
  },

  raise: ({ time }) => ['ascend', time < RAISE_LASTS / 2 ? 2 : 3],
  // the stone that takes him is a picture of its own (render/fighters/krut-stone.js)
  stone: () => ['ascend', 3],
  rest: () => ['ascend', 3],
};
