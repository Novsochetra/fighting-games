const NICHE_FLAMES = [
  [266, 55],
  [189, 270],
  [90, 351],
];
const GROTTO_LANTERNS = [
  [71, 151],
  [313, 115],
  [208, 247],
];

const light = (name, [x, y], alpha, extra = {}) => ({ name, x, y, alpha, flicker: 0, ...extra });

const HOIST_AIR = [
  { kind: 'bats', plane: 'front', period: 220, y: 40, during: [0.3, 0.62] },
  {
    kind: 'lightSprites',
    plane: 'front',
    during: [0, 0.45],
    lights: [
      light('soft-glow', [292, 168], 0.4, { width: 170, height: 90, pulse: 140 }),
      light('splash-1', [214, 186], 0.75, { pulse: 44 }),
      light('splash-1', [318, 190], 0.6, { pulse: 58 }),
      light('glint', [262, 192], 0.8, { pulse: 36 }),
    ],
  },
  {
    kind: 'lightSprites',
    plane: 'front',
    during: [0.14, 0.3],
    lights: [
      light('soft-glow', [150, 196], 0.9, { width: 200, height: 70, pulse: 80 }),
      light('ring-pool', [150, 200], 0.8, { width: 120, height: 20, pulse: 60 }),
    ],
  },
];

const LAMP_LIFT_AIR = [
  { kind: 'bats', plane: 'front', period: 260, y: 30, during: [0.18, 0.46] },
  { kind: 'bats', plane: 'front', period: 190, y: 120, during: [0.15, 0.5] },
  {
    kind: 'lightSprites',
    plane: 'front',
    during: [0, 0.6],
    lights: [light('shaft-a', [192, 40], 0.35, { pulse: 240 })],
  },
  // a soft wash, as rings read as ripples on the brick (round 8, row 4), laid on its picture
  // (`layer`) so it goes by
  {
    kind: 'lightSprites',
    plane: 'front',
    layer: 'shaft-grotto',
    during: [0.55, 1.01],
    lights: [56, 150, 244, 334].map((x, i) =>
      light('soft-glow', [x, 354 + (i % 2) * 6], 0.42, {
        width: 120,
        height: 28,
        pulse: 150 + i * 17,
      }),
    ),
  },
];

export const KOH_RONG_RIDES = {
  hoist: {
    // `ropeTop`: the row its rope leaves the crane's wheel on the Hill's first screen
    carrier: {
      name: 'hoist',
      lit: 'hoist',
      top: 70,
      ropes: [57],
      ropeSway: 1,
      ropeTop: 93,
      glow: [62, 42],
    },
    cue: 'halo',
    openAir: true,
    // the Hill's kit underside laid along its cut and shaded under its ground, so it comes down on
    // rock, not as a strip with a straight underside
    shadeUnderGround: true,
    underside: true,
    // the Hill's near layer comes down with its ground, not popped in on arrival, and its front
    // (the fern at the screen's foot) rises into place over the ride's last ticks
    carryLayers: true,
    carryFronts: true,
    // three cliff pictures up the ride (two paintings, one turned), so nothing passes twice; each
    // one's ragged foot laps 40 rows over the top of the one below it, so no joint shows
    shaft: {
      height: 1080,
      layers: [
        { name: 'shaft-cliff', from: 0, x: 203 },
        { name: 'shaft-cliff-b', from: 370, x: 207 },
        { name: 'shaft-cliff-c', from: 740, x: 203 },
      ],
    },
    ambient: HOIST_AIR,
  },
  lampLift: {
    carrier: {
      name: 'lamplift',
      lit: 'lamplift',
      top: 63,
      ropes: [44],
      ropeSway: 1,
      glows: [
        { name: 'lantern-wash', at: [45, 30], size: [72, 60], alpha: 0.85 },
        { name: 'halo-lamp', at: [45, 30], size: [44, 44], alpha: 0.5 },
      ],
      sway: { amount: 1, period: 140 },
    },
    cue: 'halo',
    counterweight: { x: 300, width: 18, height: 32, during: [0.12, 0.5] },
    ambient: LAMP_LIFT_AIR,
    shaft: {
      height: 832,
      // the cove rises with the lift under the grotto's ragged lip, its own top rows going on 48
      // rows up into the lip's gaps, and the ride ends as the lip leaves the screen's top
      arrivalSky: 48,
      seams: false,
      layers: [
        // natural rock behind the masonry, slower, seen through its breaks; from above the wall's
        // top so no break is ever open onto nothing, ending behind the grotto's rock
        { name: 'shaft-back', from: -48, parallax: 0.8, rows: 480 },
        // it ends 40 rows under the grotto's top, never under its lip
        { name: 'shaft-rock', from: 0, rows: 488, lights: NICHE_FLAMES },
        { name: 'shaft-side-l', from: 30, x: 0, parallax: 1.12 },
        { name: 'shaft-side-r', from: 30, x: 328, parallax: 1.12 },
        { name: 'shaft-grotto', from: 448, lights: GROTTO_LANTERNS },
        // a flock crossing close in front of the lift at t ≈ 140-230, mid-screen at t ≈ 185
        { name: 'shaft-bats', from: 292, x: 30, parallax: 1.3, front: true },
      ],
    },
  },
};
