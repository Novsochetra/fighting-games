// where his lance is in the poses he strikes with, from his hips and his soles, and where the light leaves it
export const LANCE = {
  mouth: { ahead: 69, up: 65 },
  low: { ahead: 57, up: 25 },
  high: { ahead: 93, up: 58 },
  leaping: { ahead: 55, up: 7 },
};
export const CORE = { ahead: 2, up: 74 };

// how far he lunges with each thrust, and the rows over his floor it goes through: under the low one's own row a hero
// on a ledge is safe, and under the high one a hero on the floor
export const THRUST_AT = {
  low: { lunges: 56, from: 0, to: 34 },
  high: { lunges: 34, from: 46, to: 72 },
};
// a hero whose footing is so far over his floor is up on a ledge
export const IS_UP = 24;
export const LEAP_AT = { half: 34, tall: 88 };
// how high over the floor his low beam runs, and how far before the lance the mirrors stand that send it down there
export const BEAM_AT = { lane: 14, ahead: 14 };
// how high his mirrors stand for the shot, and where, as shares of the way from the lance to the far edge
export const SHOT_AT = {
  low: 22,
  high: 112,
  ways: [
    { shares: [0.28, 0.6, 0.92], low: [0, 2] },
    { shares: [0.3, 0.62, 0.94], low: [1] },
  ],
  shifts: 30,
};
export const DARTS_AT = { count: 6, apart: 40, half: 9, top: 72, before: 50 };
// a hero is wider than the way between two crystals of the cage, so only its gaps are open
export const CAGE_AT = { apart: 24, half: 9, gap: 34 };
// how high each of the four crystals stands (the pictures of `hunterCrystal`), and the order they come up in
export const CRYSTALS = { tall: [92, 72, 70, 56], order: [0, 3, 1, 2, 3, 0, 2, 1] };

// how far behind his hips and over his soles each mirror hangs in each pose, as it is painted
// (concepts/stages/phnom-kulen-2/scripts/pk_hunter_sheet.py)
const OVERHEAD = [
  [37, 126.5],
  [22, 117],
  [49, 114.5],
];
export const HANGING = {
  idle: [
    [
      [27.5, 80.5],
      [34, 68],
      [21.5, 54.5],
    ],
    [
      [32, 80.5],
      [38.5, 68],
      [25.5, 55],
    ],
  ],
  walk: [
    [
      [31.5, 71.5],
      [40.5, 60],
      [28, 46.5],
    ],
    [
      [37, 71.5],
      [45.5, 60],
      [33, 46.5],
    ],
  ],
  leap: [
    [
      [21, 64.5],
      [27, 53.5],
      [27.5, 41],
    ],
    [
      [30.5, 55.5],
      [36.5, 44],
      [27, 29],
    ],
  ],
  lance: [
    [
      [27, 75.5],
      [33, 63.5],
      [24.5, 47],
    ],
    [
      [39.5, 74],
      [47.5, 62.5],
      [39, 45.5],
    ],
  ],
  aim: [
    [
      [31.5, 84.5],
      [37.5, 72],
      [24.5, 57.5],
    ],
    [
      [27, 75],
      [35, 64],
      [23, 50.5],
    ],
  ],
  call: [OVERHEAD, OVERHEAD],
  lunge: [
    [
      [32.5, 77.5],
      [39.5, 65.5],
      [27, 52.5],
    ],
  ],
  kneel: [
    [
      [23.5, 65],
      [32, 53.5],
      [19.5, 40],
    ],
  ],
  asleep: [
    [
      [22.5, 45.5],
      [25, 34.5],
      [19, 21],
    ],
  ],
  ko: [
    [
      [25, 49],
      [29.5, 37],
      [23.5, 24],
    ],
  ],
};
