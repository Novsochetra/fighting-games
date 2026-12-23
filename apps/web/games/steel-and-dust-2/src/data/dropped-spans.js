// an old span that drops over dry ground (`lands` in its picture, data/lake-sprites.js)
export const DROPPED_SPAN = {
  // the boards come down this far either side of the middle, on whoever stands there under them
  halfWidth: 26,
  height: 28,
  lumps: 12,
  ridden: {
    damage: 14,
    knockback: [0.5, -1.4],
    knockdown: true,
    hitstop: 5,
    hitstun: 24,
  },
  under: {
    raider: {
      damage: 24,
      knockback: [1.4, -2.6],
      knockdown: true,
      knockAway: true,
      hitstop: 8,
      hitstun: 26,
    },
    hero: {
      damage: 8,
      knockback: [1.4, -2.6],
      knockdown: true,
      knockAway: true,
      hitstop: 6,
      hitstun: 24,
    },
  },
};
