// the bat stream's sheets, from `fx/` (concepts/stages/phnom-banan/scripts/pb_zone_deep_river.py): six
// beats of the wing under one another, each row the stream's head, its body, which meets itself end
// to end and may end at every `cut` px, and its tail. `speed` px a tick from right to left, `sets` the
// ticks its head comes before or after the crossing begins, `lead` how long before its end its tail sets out
const PLANES = {
  far: {
    ...{ sheet: 'river-far', head: 192, body: 512, tail: 160, cut: 128, rows: 112 },
    ...{ speed: 3, top: 2, beat: 4, sets: -58, lead: 114 },
  },
  back: {
    ...{ sheet: 'river-back', head: 224, body: 576, tail: 224, cut: 144, rows: 136 },
    ...{ speed: 4.25, top: -2, beat: 3, sets: -16, lead: 68 },
  },
  mid: {
    ...{ sheet: 'river-mid', head: 256, body: 640, tail: 256, cut: 160, rows: 144 },
    ...{ speed: 6, top: -10, beat: 3, sets: 4, lead: 24 },
  },
};

export const PHNOM_BANAN_STREAM = {
  planes: PLANES,
  // bats alone: `bats-loose` a near one, one behind it and a far one, a row each; `bats-great` the big
  // ones close before the picture, wings up to level
  loose: { sheet: 'bats-loose', cell: [44, 36], nose: [4, 20] },
  great: { sheet: 'bats-great', cell: [72, 66], nose: [8, 48] },
  gust: 'stream-gust',
  hole: { sheet: 'light-hole', cell: 144 },
  glow: { sheet: 'fire-glow', cell: 144 },
  smoke: { sheet: 'smoke-cloud', cell: [128, 64], foot: 61 },
  // what each kind of fire stands in, its foot on the middle of the picture's last row, and its flame,
  // whose own foot is `dx` from there, `up` px over it
  fires: {
    bowl: { base: 'fire-bowl', states: 2, flame: 'flame-bowl', cell: 56, up: 30 },
    pedestal: { base: 'fire-tower', states: 2, flame: 'flame-tower', cell: 40, up: 25 },
    altar: { base: 'fire-tower', states: 2, flame: 'flame-altar', cell: 32, up: 25 },
    torch: { base: 'fire-torch', states: 1, flame: 'flame-torch', cell: 36, up: 43 },
    sconce: { base: 'fire-sconce', states: 1, flame: 'flame-lantern', cell: 12, up: 20, dx: 10 },
    lantern: { base: 'fire-lantern', states: 4, hangs: true },
  },
};

// the long ribbon of the evening over the plain, for the towers' sky: listed among the pictures their
// air plays (`fx: RIBBON_FX`) and named as what moves behind their layer (`airBehind: [EVENING_RIBBON]`)
export const EVENING_RIBBON = {
  kind: 'batRibbon',
  sheet: 'bat-wisp',
  y: 80,
  slope: -0.03,
  waves: [
    [11, 330, 2600],
    [5, 148, -1700],
    [2, 70, 900],
  ],
  sizes: [
    [0, 3],
    [240, 2],
  ],
  speed: 0.6,
};

// and the thin first wisp of them, seen from the stair while it is still day
export const FIRST_WISP = {
  ...EVENING_RIBBON,
  sheet: 'bat-wisp',
  y: 70,
  waves: [
    [7, 260, 2200],
    [3, 120, -1500],
  ],
  sizes: [
    [0, 3],
    [120, 2],
    [260, 1],
  ],
  speed: 0.45,
};

// the same few, that the Gong Bearer's call brings out from behind the hill's towers
export const GONG_WISP = { ...FIRST_WISP, kind: 'gongRibbon', y: 46, from: 276 };

export const RIBBON_FX = ['bat-wisp'];

// the wheel that lifts the river into its trough, a loop of twelve pictures 176 x 122 whose water line
// is 16 rows over their foot; it stands where its zone's `loops` put it: { ...WATER_WHEEL, x, foot, parallax }
export const WATER_WHEEL_FX = Array.from({ length: 12 }, (_, frame) => `water-wheel-${frame}`);

export const WATER_WHEEL = { frames: WATER_WHEEL_FX, period: 5 };
