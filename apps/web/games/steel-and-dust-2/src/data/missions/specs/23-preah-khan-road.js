import { burrowIn } from '../ambushes.js';
import { ROAD_DRESS } from './23-preah-khan-road-dress.js';
import { cover, hide } from './23-preah-khan-tells.js';

// the only earth of this road wide enough for a mound, level up to the first of its stones: nothing digs itself out of
// those
const STREAM_BED = [[420, 564]];

export const LATERITE_ROAD = {
  label: 'Laterite Road',
  dust: 'baraySand',
  litter: [
    [-90, 300],
    [596, 1000],
  ],
  scene: 'road',
  screens: 3,
  tiles: 'pk-laterite',
  ground: [
    [-300, 0],
    [4, 0],
    [4, 8],
    [20, 8],
    [20, 16],
    [36, 16],
    [36, 24],
    [100, 24],
    [100, -8],
    [244, -8],
    [244, 0],
    [260, 0],
    [260, 32],
    [292, 32],
    [292, 64],
    [308, 64],
    [308, 0],
    [340, 0],
    [340, -8],
    [372, -8],
    [372, -16],
    [564, -16],
    [564, -8],
    [580, -8],
    [580, 0],
    [596, 0],
    [596, 24],
    [628, 24],
    [628, 0],
    [644, 0],
    [644, -8],
    [660, -8],
    [660, -16],
    [692, -16],
    [692, 8],
    [724, 8],
    [724, 40],
    [836, 40],
    [836, 24],
    [852, 24],
    [852, 8],
    [1028, 8],
    [1028, 16],
    [1044, 16],
    [1044, 24],
    [1060, 24],
    [1060, 16],
    [1108, 16],
    [1108, 72],
    [1152, 72],
  ],
  hollows: [
    // the washout under the tree
    [-108, -92, -16],
    [-92, -28, -8],
    [-28, -12, -16],
    // the furnace's fire hole
    [740, 772, 16, -24],
    // where the dike's face came down long ago, past the gate: a hole for birds
    [1188, 1204, 24, -8],
    [1204, 1236, 40, -8],
    [1236, 1252, 24, -8],
  ],
  platforms: [
    { at: 116, width: 64, top: 56, kind: 'tile', bare: true, roof: true },
    // crown, cave roof and bridge are one road: `solid` holds the hero up, `roof` lets raiders through
    // both ways
    { at: 308, width: 288, top: 64, kind: 'tile', bare: true, solid: true, roof: true },
    { at: 404, width: 96, top: 104, kind: 'pkTrestle96', roof: true },
    // the lone pier, two courses of it gone
    { at: 644, width: 48, top: 48, kind: 'tile', bare: true, solid: true, roof: true },
    { at: 948, width: 48, top: 40, kind: 'pkTrestle48' },
    { at: 996, width: 112, top: 72, kind: 'tile', bare: true, solid: true, roof: true },
  ],
  blocks: [
    // only there to stop heads: the painted stones are drawn in their place
    // the last piece of the old bank, undercut by floods
    [116, 132, 56, 24, { bare: true }],
    [132, 148, 56, 32, { bare: true }],
    [148, 180, 56, 40, { bare: true }],
    // the cave's roof, highest over the candles, lowest at the bridge
    [308, 356, 64, 48, { bare: true }],
    [356, 388, 64, 40, { bare: true }],
    [388, 404, 64, 32, { bare: true }],
    [404, 420, 64, 24, { bare: true }],
    // the dike's lip, a hole with planks over it (1028 to 1060), the vault under the gate
    [996, 1012, 72, 56],
    [1012, 1028, 72, 48],
    [1060, 1108, 72, 56],
  ],
  backs: [
    [116, 148, 48, -8],
    [308, 420, 56, -16],
    [740, 772, 24, -24],
    [1188, 1252, 48, -8],
  ],
  covers: [cover(68, 'mound'), cover(212, 'oxcart'), cover(794, 'crates')],
  fences: [[1116, 0, 'gate']],
  ambience: { dryWind: 0.25 },
  dress: ROAD_DRESS,
  breakables: [
    // all of them painted ones, without a black line round them
    [130, 'jar', 'top', 0, { look: [30, 31] }],
    [396, 'basket', 0, 0, { look: [34, 35] }],
    [474, 'crate', 'top', 0, { look: [40, 41] }],
    [526, 'jar', 0, 0, { look: [42, 43] }],
    [1004, 'basket', 0, 0, { look: [40, 41] }],
    [1090, 'jar', 0, 0, { look: [42, 43] }],
    [1204, 'jar', 0, 0, { look: [34, 35] }],
    [1276, 'basket', 0, 0, { look: [38, 39] }],
  ],
  waves: [
    // from behind: the screen's right edge is over the stream bed, behind an 80 px wall
    {
      ...hide(['runner', 'grunt', 'knife'], 212),
      at: 120,
      from: 'left',
      standing: [['sling', 156]],
    },
    // the boulder man alone: the cliff is the fight
    { kinds: [], at: 236, standing: [['roller', 330]] },
    { kinds: ['grunt', 'shield', 'knife'], at: 400, standing: [['sling', 668]] },
    { ...burrowIn(['scorpion']), at: 490, from: 'left', earth: STREAM_BED },
    { ...hide(['runner', 'knife'], 794), at: 742, from: 'right' },
    {
      kinds: ['shield', 'knife'],
      at: 930,
      // past the white tower in its doorway, so the gate is not fought for under the health bars
      lockAt: 852,
      from: 'left',
      standing: [
        ['hauler', 1024],
        ['bomber', 1076, 16],
      ],
    },
  ],
};
