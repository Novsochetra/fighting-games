// the fall through the Courts' broken floor; its pictures are set together by
// concepts/stages/banteay-srei-28/scripts/hall_fall.py

// how far he falls past the Courts before the hall comes up, and where the middle of the hole stands on the screen as
// he lands
const SHAFT = 222;
const LANDS = 112;
// the floor he leaves, the last row of its screen, and how many of the Courts' rows the way lies over
const FLOOR = 160;
const SCREEN = 216;
const OVER = 22;
// shown from the moment the planks go, never as they brace
const AT_ONCE = 1e-5;
const ONCE_IT_GOES = [0, AT_ONCE, 2, 3];
const IN_THE_AIR = [0, AT_ONCE, 0.84, 0.95];

// a piece by its place in the one picture of the fall: `x` from the column under his feet, `row` from the top of the
// screen he leaves
const at = (x, row, piece) => ({ ...piece, x: LANDS + x, from: row - SCREEN, drifts: 1 });

const turning = (name, period) => {
  const frames = [0, 1, 2, 3].map((i) => `ride/hall-${name}-${i}`);

  return { name: frames[0], frames, period, front: true, fade: IN_THE_AIR };
};

// one burst of dust, its six pictures one after the other: how much of the ride has gone as each one goes
const DUST_GOES = [0.02, 0.06, 0.12, 0.19, 0.27, 0.34];
const DUST = DUST_GOES.map((until, i) => {
  const from = i ? DUST_GOES[i - 1] : 0;
  const fade = [from, from + AT_ONCE, until, until + AT_ONCE];

  return at(-78, FLOOR - 64, { name: `ride/hall-dust-${i}`, front: true, fade });
});

export const SD_FALL = {
  // the raiders' planks with the dark hole under them; they sag as they brace
  carrier: {
    name: 'ride/hall-cover',
    braced: 'ride/hall-cover-sags',
    top: 8,
    slabs: 0,
    frames: [{ at: AT_ONCE, name: 'ride/hall-gone' }],
  },
  hole: 'ride/hall-hole',
  holeAlone: true,
  holeLight: false,
  cue: 'dust',
  wash: 0.1,
  shadowless: true,
  panned: true,
  carryLayers: true,
  carryFronts: 'clear',
  ambient: [{ kind: 'motes', plane: 'front', count: 22, drift: 0.4, top: 10, bottom: 210 }],
  shaft: {
    height: SHAFT,
    // one picture from the Courts' last rows into the hall's ceiling: no course of stone is laid over its ends
    seams: false,
    layers: [
      at(-312, SCREEN - OVER, { name: 'ride/hall-way', join: true, fade: ONCE_IT_GOES }),
      at(-44, FLOOR + 2, { name: 'ride/hall-day', join: true, fade: ONCE_IT_GOES }),
      ...DUST,
      at(-84, FLOOR - 24, { ...turning('near', 5), parallax: -0.34 }),
      at(-76, FLOOR - 44, { ...turning('far', 7), parallax: -0.2 }),
    ],
  },
};
