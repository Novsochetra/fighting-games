// the raiders' wheel hoist, from the yard up the side of the fallen heap, which hangs open at the left where the
// dusk comes in, to the old foundation course the Heart stands on; its pictures are cut by concepts/stages/
// banteay-chhmar/scripts/bc_rides_tall.py
const HEAP = 576;
// where its left edge is on the screen, and the row of the yard's screen its foot stands on
const LEFT = -96;
const FOOT = 154;

// the lamp in the buried doorway, by the heap's column and row
const LAMP = [385, 201];

export const BC_INCLINE = {
  carrier: {
    name: 'ride/hoist',
    top: 91,
    ropes: [54],
    rope: 'ride/rope',
    dust: true,
    sway: { amount: 1, period: 170 },
  },
  cue: 'light',
  lotus: false,
  openAir: true,
  skyFade: [0.45, 0.75],
  // the Heart's own ground ends where the foundation course begins
  kitCourses: 5,
  carryFronts: 'clear',
  ambient: [
    {
      kind: 'motes',
      plane: 'front',
      count: 12,
      drift: 0.3,
      top: 20,
      bottom: 200,
      during: [0.05, 0.95],
    },
  ],
  shaft: {
    height: HEAP - FOOT,
    seams: false,
    layers: [{ name: 'ride/great-heap', x: LEFT, from: -FOOT, lights: [LAMP] }],
  },
};

export const BC_INCLINE_DRESS = {
  'great-heap-foot': { file: 'ride/great-heap-foot', behind: true, anchor: 'left' },
};
