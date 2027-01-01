import { dropIn, surfaceIn } from '../ambushes.js';
import { MOAT_EXIT } from './28-banteay-srei-dawn-exits.js';
import { gridOf } from './28-banteay-srei-dawn-grid.js';
import { MOAT_DRESS } from './28-banteay-srei-dawn-moat-dress.js';

const { at, floors } = gridOf(8);

const DEEP = -48;
const WATER = -8;
const BANK = 16;
const HUMP = 32;
const BRIDGE = 56;
const LEDGE = 37;
const JETTY = 26;
const PIER = 40;
const TRUNK = 106;
const LOOT = 62;

const GROUND = [
  // the first island, under the leaning tree
  [-9, 8],
  [-8, BANK],
  [-6, HUMP],
  // the old bridge stands in the deep water; then the fishers' island
  [-1, DEEP],
  [25, 8],
  [26, BANK],
  [29, HUMP],
  [35, 40],
  [37, HUMP],
  [38, BANK],
  // the raiders' pier, and the landing under the temple's wall
  [39, DEEP],
  [60, 8],
  [61, 24],
  [66, PIER],
];

const shown = (from, width, top) => ({
  at: from,
  width,
  top,
  kind: 'tile',
  bare: true,
  roof: true,
});
// how far a boat's boards lie over the water
const afloat = (from, width, kind, floats = 8) => ({
  at: from,
  width,
  top: WATER + floats,
  kind,
  floats,
});

const DIVERS = ['diver', 'bomber', 'diver', 'grunt'];

export const OLD_MOAT = {
  label: 'The Moat',
  scene: 'moat',
  screens: 3,
  tiles: 'sd-bank',
  ambience: { wind: 0.1, water: 0.2 },
  ground: floors({ from: DEEP, to: 1152 }, GROUND),
  flood: {
    still: true,
    // it closes over the islands' feet too, as its design has it
    basins: [[-150, 1302, WATER, { look: 'moat', over: true, falls: false, open: true }]],
    floats: [
      [46, 'moat-lotus-wide', { sink: 15 }],
      [330, 'moat-lotus-one', { sink: 14 }],
      [390, 'moat-lotus-pod', { sink: 16 }],
    ],
  },
  hollows: [],
  platforms: [
    afloat(-264, 106, 'sdDugout106'),
    // the trunk of the leaning tree, then the bridge its picture shows, broken in the middle
    shown(-86, 144, TRUNK),
    shown(-12, 224, BRIDGE),
    shown(252, 16, LEDGE),
    shown(270, 112, BRIDGE),
    afloat(182, 107, 'sdRaft107', 6),
    { at: 630, width: 105, top: JETTY, kind: 'sdJetty97', roof: true },
    { at: 722, width: 255, top: PIER, kind: 'sdPier255', roof: true },
    shown(874, 64, LOOT),
    afloat(736, 224, 'sdLongBoat224'),
  ],
  breakables: [],
  crate: -44,
  waves: [
    // out of the leaning tree onto the bridge under it
    { ...dropIn(['knife', 'grunt', 'assassin']), at: at(3) },
    // each of these comes in where the edge of the screen lies over an island, never over the water
    { kinds: ['grunt', 'shield', 'sling', 'knife'], from: 'right', at: at(18) },
    // round the pier, two of them up out of the moat
    { ...surfaceIn(DIVERS, [at(43), at(49)]), from: 'right', at: at(47) },
    { kinds: ['shield', 'sawyer', 'sling', 'grunt'], from: 'right', at: at(68) },
  ],
  dress: MOAT_DRESS,
  exit: MOAT_EXIT,
};
