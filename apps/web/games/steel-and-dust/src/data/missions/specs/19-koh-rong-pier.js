import { hideIn } from '../ambushes.js';
import { PALE_CRAB_TELL, cover } from './19-koh-rong-life.js';
import { PIER_DRESS } from './19-koh-rong-pier-dress.js';

const hide = (kinds, at) => hideIn(kinds, { cover: at, tell: PALE_CRAB_TELL });

export const LONG_PIER = {
  label: 'Long Pier',
  scene: 'pier',
  screens: 2.5,
  tiles: 'kr-pier',
  ground: [
    [-300, 16],
    [-48, 16],
    [-48, 24],
    [-32, 24],
    [-32, 32],
    [272, 32],
    [272, 24],
    [288, 24],
    [288, 16],
    [304, 16],
    [304, 8],
    [320, 8],
    [320, 0],
    [496, 0],
    [512, 0],
    [512, 8],
    [528, 8],
    [528, 16],
    [544, 16],
    [544, 24],
    [560, 24],
    [560, 32],
    [960, 32],
  ],
  moats: [[400, 496, 'pool']],
  platforms: [
    // under the crane, its chain ending at the jib's tip (round 5, row 9)
    { at: 160, width: 34, top: 72, kind: 'krPallet', hung: 60 },
    { at: 407, width: 66, top: 0, kind: 'krBoat' },
    // the boat's cabin roof, 18 over its deck, drawn by the boat's own picture
    { at: 432, width: 32, top: 18, kind: 'tile', bare: true },
    { at: 374, width: 34, top: 48, kind: 'krPallet' },
    { at: 440, width: 34, top: 48, kind: 'krPallet' },
    { at: 704, width: 16, top: 48, kind: 'krCrate16' },
    { at: 720, width: 16, top: 64, kind: 'krCrate32' },
  ],
  covers: [
    // its crab sits on the tall tarped stack (left), not in the air over the low crate
    [240, 'hide-crates', cover(60, 44, { stir: true, sprung: 'sprung-tarp', tuft: [-18, 0] })],
    [640, 'hide-barrels', cover(45, 40, { stir: true, sprung: 'sprung-barrel' })],
    [800, 'hide-shed', cover(50, 50, { stir: true })],
  ],
  dress: PIER_DRESS,
  breakables: [
    [60, 'crate'],
    [176, 'basket', 'top'],
    [352, 'jar'],
    [456, 'crate', 'top'],
    [600, 'barrel'],
    [728, 'jar', 'top'],
    [760, 'crate'],
  ],
  waves: [
    { ...hide(['assassin', 'knife', 'grunt', 'sentry'], 240), at: 150 },
    { ...hide(['assassin', 'scorpion', 'knife', 'sling'], 640), at: 590 },
    { ...hide(['assassin'], 800), at: 760 },
    { kinds: ['sentry', 'shield', 'bomber', 'jackal'], at: 760 },
  ],
  exit: {
    kind: 'lift',
    // a hero who steps aboard running stands for the ride (round 7, row 7)
    standAboard: true,
    at: 848,
    width: 96,
    ride: 540,
    ease: [40, 60],
    // the punt sets the heroes down well into the screen, clear of its left edge
    arriveAt: 40,
    board: 24,
    art: 'hoist',
  },
};
