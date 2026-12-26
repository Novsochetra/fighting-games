import { numbered } from './beng-mealea-frames.js';

// how far he falls past the zone left before the zone ahead comes up, and where the middle of the ridge
// that broke under him stands on the screen as he lands
const SHAFT = 220;
const LANDS = 44;
// the last row of the screen he leaves
const SCREEN = 216;
// shown from the moment the ridge goes, never as it braces
const AT_ONCE = 1e-5;
const ONCE_IT_GOES = [0, AT_ONCE, 2, 3];

// a piece of the fall by its place in the one picture of it (bm_new_roofs_fall.py): `x` from the column
// under his feet, `row` from the top of the screen he leaves. It goes with him across the screen
const at = (x, row, piece) => ({ ...piece, x: LANDS + x, from: row - SCREEN, drifts: 1 });

const beats = (name, count, period) => {
  const frames = numbered(name, count);

  return { name: frames[0], frames, period };
};

const falling = (x, row, piece) => at(x, row, { ...piece, front: true, fade: ONCE_IT_GOES });
const grains = (x, row) =>
  at(x, row, { ...beats('fx/trickle', 4, 5), join: true, fade: ONCE_IT_GOES });

// one burst of dust, its four pictures one after the other: how much of the ride has gone as each one goes
const DUST_GOES = [0.05, 0.11, 0.19, 0.3];
const DUST = DUST_GOES.map((until, i) => {
  const from = i ? DUST_GOES[i - 1] : 0;
  const fade = [from, from + AT_ONCE, until, until + AT_ONCE];

  return at(-84, 85, { name: `ride/fall-dust-${i}`, front: true, fade });
});

// one storey down: the ridge breaks, and he drops out of the gold through the gallery he has looked into
// and a hall nobody has seen since it was buried, where the evening finds a gilt lotus on the wall; her
// light waits in its last door. Then through its floor too, into the next gallery
export const BM_FALL = {
  // the weak stretch of the ridge, its stones apart as it braces, and nothing once it is gone
  carrier: {
    slabs: 0,
    // the row of its picture he stands on
    top: 1,
    name: 'dress/roofs-ridge-0',
    braced: 'dress/roofs-ridge-1',
    frames: [{ at: AT_ONCE, name: 'ride/fall-gone' }],
  },
  hole: 'ride/fall-hole',
  holeAlone: true,
  holeOpens: 8,
  holeLight: false,
  cue: 'dust',
  wash: 0.12,
  panned: true,
  shadeFrom: 24,
  carryFronts: 'clear',
  ambient: [
    { kind: 'motes', plane: 'front', count: 22, drift: 0.4, top: 10, bottom: 210 },
    {
      kind: 'leaves',
      color: 'dryLeaves',
      plane: 'front',
      count: 12,
      drift: 1,
      wind: 0.3,
      during: [0, 0.6],
    },
  ],
  shaft: {
    height: SHAFT,
    // the way down is one picture from the roofs' last row into the next gallery's air: no course of
    // stone is laid over its ends
    seams: false,
    layers: [
      at(-290, SCREEN, { name: 'ride/fall-way', join: true }),
      at(-290, SCREEN + SHAFT, { name: 'ride/fall-foot', join: true, fade: [0, AT_ONCE, 0.9, 1] }),
      at(220, 348, { ...beats('ride/fall-her', 4, 11), join: true }),
      at(-62, 150, { ...beats('ride/fall-motes', 4, 7), join: true, fade: ONCE_IT_GOES }),
      grains(-20, 246),
      grains(22, 244),
      at(-150, SCREEN + 60, { ...beats('dress/pass-bats-fly', 6, 4), parallax: 1.7, front: true }),
      at(122, SCREEN + 128, { ...beats('dress/pass-bats-fly', 6, 5), parallax: 1.45, front: true }),
      // the ridge goes up in dust, and its stones go down ahead of him, some faster than others, each past
      // the screen's foot before the next gallery's floor comes up into it
      ...DUST,
      falling(-56, 120, { ...beats('ride/fall-debris-near', 8, 4), parallax: -0.4 }),
      falling(-48, 108, { ...beats('ride/fall-debris-far', 8, 6), parallax: -0.3 }),
    ],
  },
};
