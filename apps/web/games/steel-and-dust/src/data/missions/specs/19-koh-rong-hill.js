import { hideIn } from '../ambushes.js';
import { HILL_DRESS } from './19-koh-rong-hill-dress.js';
import { FIREFLY_TELL, cover } from './19-koh-rong-life.js';

const hide = (kinds, at) => hideIn(kinds, { cover: at, tell: FIREFLY_TELL });

const stair = (from, rise, steps) =>
  Array.from({ length: steps }, (_, i) => [
    [from + i * 16, rise + i * 8],
    [from + i * 16, rise + (i + 1) * 8],
  ]).flat();

export const LIGHTHOUSE_HILL = {
  label: 'Lighthouse Hill',
  scene: 'hill',
  screens: 3,
  tiles: 'kr-hill',
  // the crane's landing stands 24 over the road's line, so the hoist's punt rests with its whole hull
  // on the screen (round 7, row 9), and the stair climbs on from it in three treads
  ground: [
    [-300, 8],
    ...stair(192, 8, 3),
    [352, 32],
    [352, -16],
    [464, -16],
    [464, 32],
    ...stair(688, 32, 2),
    [784, 48],
    [784, -16],
    [848, -16],
    [848, 0],
    [864, 0],
    [864, 32],
    [1152, 32],
  ],
  blocks: [[784, 864, 48, 32]],
  backs: [
    [352, 464, 32, -16, 'back-grotto'],
    [784, 864, 32, -16, 'back-grotto'],
  ],
  platforms: [
    { at: 256, width: 48, top: 72, kind: 'tile', depth: 16 },
    { at: 352, width: 112, top: 32, kind: 'krRopeBridge' },
    { at: 784, width: 80, top: 48, kind: 'tile', bare: true },
  ],
  covers: [
    [300, 'hide-fig', cover(41, 44, { stir: true })],
    [520, 'hide-leanto', cover(50, 40, { stir: true, sprung: 'sprung-frame' })],
    [640, 'hide-banana', cover(55, 48, { stir: true, sprung: 'sprung-leaves' })],
    [900, 'hide-casks', cover(50, 40, { stir: true, sprung: 'sprung-tarp' })],
  ],
  dress: HILL_DRESS,
  campfires: [570],
  breakables: [
    [330, 'jar'],
    [272, 'basket', 'top'],
    [392, 'jar'],
    [432, 'crate'],
    // clear of the camp's fire at 570 and its ring of stones (round 5, row 13; round 8)
    [680, 'crate'],
    [760, 'jar'],
    [816, 'jar'],
    [1000, 'barrel'],
  ],
  waves: [
    { ...hide(['assassin', 'knife', 'macaque', 'grunt'], 300), at: 270 },
    // the lean-to and the banana clump stand round the camp's fire: each play a raider hides behind
    // one of them, the next wave's behind the other or walking in
    { ...hide(['assassin', 'scorpion', 'knife', 'sling'], [520, 640]), at: 490 },
    { ...hide(['assassin'], [640, 520]), at: 600 },
    { ...hide(['assassin', 'shield', 'sentry', 'bomber'], 900), at: 940 },
  ],
  exit: {
    kind: 'lift',
    // a hero who steps aboard running stands for the ride (round 7, row 7)
    standAboard: true,
    down: true,
    jolt: 0.45,
    board: 16,
    at: 1040,
    width: 80,
    ride: 520,
    ease: [40, 60],
    // on the ship's stern castle, well into the screen
    arriveAt: 24,
    art: 'lampLift',
    opening: false,
  },
};
