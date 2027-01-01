import { PLATFORM_DRESS } from './28-banteay-srei-dawn-platform-dress.js';
import { GROUND_Y } from '../../../config.js';
import { gridOf } from './28-banteay-srei-dawn-grid.js';

const { at, floors } = gridOf(4);

const LANDING = 80;
const WELL = 8;
const PLATFORM = 48;
const DIG = -16;
const ROOF = 24;
// past a whole number of screens, so its stone ends on the world's grid as it began
const WIDTH = 868;
const SCREEN = 384;

const GROUND = [
  // the hall's landing goes on level past its last screen; the lift turns no farther than here
  [-14, WELL],
  // the platform's own old steps
  [13, 16],
  [15, 24],
  [19, 32],
  [21, 40],
  [23, PLATFORM],
  // the hole the raiders dug, down to what lies buried there
  [30, DIG],
  [40, WELL],
  [41, PLATFORM],
  // up to the last gate
  [48, 56],
  [49, 64],
];

export const OLD_PLATFORM = {
  // he comes once the last of them is down, out of the sky over his own ship
  boss: 'tyrant',
  label: 'Central Platform',
  scene: 'plat',
  screens: WIDTH / SCREEN,
  tiles: 'sd-plat',
  ambience: { wind: 0.16 },
  ground: floors({ from: LANDING, to: WIDTH }, GROUND),
  platforms: [
    // what is left of the paving over the dig's near end, and the slab that lies on the machine
    {
      at: at(30),
      width: 64,
      top: PLATFORM,
      kind: 'tile',
      depth: PLATFORM - ROOF,
      roof: true,
      tread: true,
    },
    { at: 557, width: 96, top: PLATFORM, kind: 'sdPlatSlab96' },
  ],
  breakables: [],
  crate: 400,
  waves: [
    { kinds: ['knife', 'grunt', 'assassin'], from: 'right', at: at(6) },
    { kinds: ['shield', 'sawyer', 'grunt'], at: at(26) },
    // one still digs at the machine, another stands guard on its slab
    {
      kinds: ['sawyer', 'shield', 'knife'],
      at: at(44),
      lock: true,
      standing: [
        ['hodman', 596, DIG],
        ['sling', 610, PLATFORM],
      ],
    },
  ],
  signal: {
    slab: { kind: 'sdPlatSlab96', from: 557, to: 653 },
    dig: { from: 484, to: 644, floor: GROUND_Y - DIG, under: GROUND_Y - WELL },
    crown: { x: 604, y: 160 },
    masts: [
      { x: 477, y: 80 },
      { x: 755, y: 42 },
    ],
    keeper: {
      x: 716,
      y: 92,
      row: GROUND_Y - PLATFORM,
      foot: 716,
      eyes: [
        { x: 714.5, y: 83.5 },
        { x: 719, y: 83.5 },
      ],
    },
  },
  dress: PLATFORM_DRESS,
};
