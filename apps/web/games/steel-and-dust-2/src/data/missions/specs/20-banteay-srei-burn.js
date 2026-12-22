import { BURN_DRESS } from './20-banteay-srei-burn-dress.js';
import { cover, hide } from './20-banteay-srei-tells.js';

export const BURNING_GALLERIES = {
  label: 'Burning Galleries',
  scene: 'burn',
  screens: 3,
  tiles: 'bs-burn',
  // the road before it is the great gate's court, at its height, never walked: the heroes fall in
  ground: [
    [-300, 16],
    [-8, 16],
    [-8, 0],
    [288, 0],
    [288, 16],
    [312, 16],
    [312, 32],
    [336, 32],
    [336, 48],
    [360, 48],
    [360, 72],
    [384, 72],
    [384, 0],
    [1008, 0],
    [1008, 16],
    [1152, 16],
  ],
  // the roof over its burning hall, burnt through in two places where the fire below comes up (a
  // tile each, on the kit's own columns, so no tile laid round it closes them; its beams still bear
  // a hero striding over), and above the view the beams of the burnt roof over the pillars, so the
  // two that come down fall in from over the screen's top
  blocks: [
    [384, 412, 72, 56],
    [428, 476, 72, 56],
    [492, 544, 72, 56],
    [152, 184, 248, 232],
    [232, 264, 248, 232],
  ],
  // the terrace wall the hoist climbs rises behind the siege yard, painted as the hoist's shaft is,
  // so the ride goes on up the same stones
  backs: [
    [384, 544, 56, 0, 'back-gallery'],
    [768, 1152, 216, 0, 'shaft-terrace', { broken: true }],
  ],
  platforms: [
    { at: 384, width: 160, top: 72, kind: 'tile', bare: true },
    { at: 584, width: 48, top: 80, kind: 'bsHangDeck48' },
    { at: 664, width: 40, top: 96, kind: 'bsHangDeck40' },
    { at: 728, width: 40, top: 112, kind: 'bsScaffoldTall' },
    { at: 864, width: 48, top: 56, kind: 'bsHangDeck48' },
  ],
  oilFires: [500, 600, 680],
  fallingBlocks: [
    { at: 168, trigger: 120 },
    { at: 248, trigger: 200 },
  ],
  covers: [cover(232, 'blocks'), cover(800, 'siege'), cover(1040, 'crates')],
  dress: BURN_DRESS,
  breakables: [
    [80, 'crate'],
    [140, 'jar'],
    [420, 'crate'],
    [504, 'jar'],
    [748, 'jar', 'top'],
    [790, 'crate'],
    [884, 'jar', 'top'],
    [940, 'crate'],
    [976, 'jar'],
  ],
  waves: [
    { ...hide(['lurker', 'knife', 'grunt', 'firepot'], 232), at: 190 },
    { kinds: ['stoker', 'knife', 'sling'], at: 720 },
    { ...hide(['lurker'], 800), at: 780 },
    { kinds: ['mantlet', 'firepot', 'breaker', 'knife'], at: 800 },
  ],
  exit: {
    kind: 'lift',
    at: 1056,
    width: 96,
    ride: 520,
    ease: [40, 60],
    arriveAt: 64,
    art: 'bsHoist',
    standAboard: true,
  },
};
