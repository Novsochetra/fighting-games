import { byDeck, playing, playingFx } from './phnom-da-ride-layers.js';

// he falls a screen and the shaft; the middle of the cover stands on the screen's column 56 as he
// lands, and its floor 64 rows over the foot of the yard's picture
const SHAFT = 684;
const FLOOR = 64;
const at = byDeck(56);
// nothing runs down the hole before its cover has gone, and it opens over seven ticks behind the boards
const ONCE_OPEN = [0, 0.012, 2, 3];
const POURING = { from: -FLOOR, rows: SHAFT + FLOOR - 3, join: true, fade: ONCE_OPEN };
// the brink they go in behind, and the white where each beats on it, by its first row over the cave
const BRINK = 60;
const spray = (name, up) => ({ ...playingFx(name, 5), from: SHAFT - up, join: true });
const IN_THE_AIR = [0, 1e-5, 0.84, 0.95];

export const PD_SHAFT_FALL = {
  carrier: {
    name: 'ride/cover',
    lit: 'ride/cover-wet',
    braced: 'ride/cover-sag',
    top: 6,
    // the yard lies under the last flood, and its cover with it
    sunk: true,
    slabs: 0,
    frames: [{ at: 1e-6, name: 'ride/cover-gone' }],
  },
  hole: 'ride/fall-hole',
  holeAlone: true,
  holeLight: false,
  cue: 'dust',
  wash: 0.2,
  carryFronts: 'clear',
  shaft: {
    height: SHAFT,
    seams: false,
    layers: [
      // through the place where the wall has fallen in: the next flooded hall, passing slower
      at(8, { ...playing('fall-gallery', 9), from: 209, parallax: 0.75 }),
      at(-340, { name: 'ride/fall-shaft' }),
      at(-340, { name: 'ride/fall-bed', from: -26, join: true, fade: [0, 0.03, 2, 3] }),
      at(-55, { ...playing('fall-water-l', 3), ...POURING }),
      at(19, { ...playing('fall-water-r', 3), ...POURING }),
      // they go in behind the last stones over the cave's own mouth, and come out from under it
      at(-48, spray('froth-30', 15)),
      at(26, spray('froth-20', 32)),
      at(-100, { name: 'ride/fall-brink', from: SHAFT - BRINK, join: true }),
      // the cave's roof going on up beside the shaft, the crack of day running through it (170 tall)
      at(-64, { name: 'ride/cave-landing', from: SHAFT - 170, join: true }),
      at(-125, { ...playing('bats', 4), from: 560, parallax: 1.7, front: true }),
      // the cover's boards drop away under him, some faster than others
      at(-56, {
        ...playing('boards-a', 6),
        from: -58,
        parallax: -0.3,
        front: true,
        fade: IN_THE_AIR,
      }),
      at(-70, {
        ...playing('boards-b', 8),
        from: -44,
        parallax: -0.14,
        front: true,
        fade: IN_THE_AIR,
      }),
      at(-190, {
        name: 'ride/fall-debris',
        parallax: 0.45,
        repeat: true,
        front: true,
        fade: IN_THE_AIR,
      }),
      { name: 'ride/near-lip-r', x: 300, from: 441, parallax: 1.4, front: true },
    ],
  },
};
