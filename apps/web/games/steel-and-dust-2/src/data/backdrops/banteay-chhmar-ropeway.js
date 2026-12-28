// the rope-way from the wall's top down into the yard, along the inner face of the great wall, whose top the
// raiders' road ran on: it stands still beside the cradle's slanting way, whole under the gallery and fallen in
// at the right, where the yard's sky comes in; its pictures are cut by concepts/stages/banteay-chhmar/scripts/
// bc_rides_tall.py
const WALL = 731;
// the row of the yard's screen its foot stands on
const FOOT = 162;
const SHAFT = WALL - FOOT;

// the flames painted on it, by its columns and rows
const LAMPS = [
  [87, 136],
  [254, 136],
  [222, 165],
];

export const BC_ROPEWAY = {
  carrier: {
    name: 'ride/cradle',
    top: 94,
    ropes: [56],
    rope: 'ride/rope',
    dust: true,
    sway: { amount: 2, period: 150 },
  },
  cue: 'light',
  lotus: false,
  openAir: true,
  cutsFoot: true,
  skyFade: [0.14, 0.42],
  carryFronts: 'clear',
  ambient: [
    {
      kind: 'motes',
      plane: 'front',
      count: 10,
      drift: 0.3,
      top: 20,
      bottom: 200,
      during: [0.05, 0.95],
    },
  ],
  shaft: {
    height: SHAFT,
    seams: false,
    layers: [{ name: 'ride/great-wall', lights: LAMPS }],
  },
};

export const BC_ROPEWAY_DRESS = {
  'great-wall-foot': { file: 'ride/great-wall-foot', behind: true, anchor: 'left' },
};
