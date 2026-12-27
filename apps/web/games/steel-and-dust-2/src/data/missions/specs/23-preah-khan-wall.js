import { deck, groundOf, ledge, roof } from './22-sambor-prei-kuk-kit.js';
import { HIDE_SHADOW_TELL, cover, hide } from './23-preah-khan-tells.js';
import { WALL_DRESS } from './23-preah-khan-wall-dress.js';
import {
  WALL_BACKS,
  WALL_BLOCKS,
  WALL_GROUND,
  WALL_HOLLOWS,
  col,
} from './23-preah-khan-wall-ground.js';
import { WALL_LEFT } from './23-preah-khan-wall-left.js';
import { WALL_RIGHT } from './23-preah-khan-wall-right.js';

export const OUTER_WALL = {
  label: 'The Outer Wall',
  dust: 'baraySand',
  scene: 'wall',
  screens: 3,
  tiles: 'pk-wall',
  // under the painted stones only a bare fill, without a coping or grass of the kit's own over them
  materials: [[WALL_LEFT.paintedFrom, WALL_RIGHT.paintedPast, 'pk-laterite']],
  ground: groundOf(col, WALL_GROUND, { end: 1152 }),
  hollows: WALL_HOLLOWS,
  blocks: WALL_BLOCKS,
  backs: WALL_BACKS,
  platforms: [
    // a length of the old string course, on the great wall
    deck(col, [8, 11], 40, { kind: 'pkOldLedge' }),
    deck(col, [24, 29], 40, { kind: 'pkScaffold80' }),
    deck(col, [24, 27], 88, { kind: 'pkLookout48', roof: true }),
    // the last stump of the wall at its old height
    ledge(col, [30, 33], 112),
    roof(col, [29, 35], 72, { bare: true }),
    roof(col, [37, 40], 64, { bare: true }),
    roof(col, [40, 44], 72, { bare: true, tread: true }),
    roof(col, [44, 46], 80, { bare: true, tread: true }),
    deck(col, [46, 47], 72, { kind: 'pkBridgeEnd16' }),
    deck(col, [51, 53], 72, { kind: 'pkBridgeEnd32' }),
  ],
  fallingPlanks: [[796, 72, 64]],
  fallingBlocks: [
    { at: 588, trigger: 332, stays: true, foot: 92, size: [24, 24], dust: 'lateriteDust' },
  ],
  kegs: [[700, 80]],
  fences: [1022],
  covers: [cover(262, 'sledge'), cover(922, 'windbreak')],
  // the middle of its block
  crate: -117,
  // nothing stands before the great face
  crateLow: true,
  // on the sand between the old gate and the scaffold, whose bay is left to the men who fight in it
  crateAt: 182,
  breakables: [
    ...WALL_LEFT.breakables,
    [412, 'jar', 'top', 0, { look: [30, 31] }],
    [491, 'crate', 80, 0, { look: [36, 37] }],
    [524, 'jar', 'top', 0, { look: [32, 33] }],
    [516, 'sack', 0, 0, { look: [34, 35] }],
    ...WALL_RIGHT.breakables,
  ],
  wind: {
    strength: -0.35,
    above: 40,
    period: 540,
    gust: 110,
    warn: 70,
    sound: 'sandGust',
    sparesFooting: true,
    cover: [
      // the bull's deck is still under him as this zone begins
      [-800, 476],
      [874, 922],
      [1068, 1152],
    ],
  },
  ambience: { dryWind: 0.7 },
  dress: WALL_DRESS,
  waves: [
    {
      ...hide(['runner', 'knife', 'grunt'], 262),
      at: 130,
      standing: [['sling', 420, 40]],
    },
    { kinds: ['knife', 'runner'], at: 200, from: 'left' },
    // for a hero left of 650 the screen's right edge is over the breach, and they would drop into it
    {
      kinds: ['hauler', 'runner', 'grunt'],
      at: 656,
      from: 'right',
      standing: [['shield', 684, -8]],
    },
    { ...hide(['runner'], 922, HIDE_SHADOW_TELL), at: 852, standing: [['sentry', 1108]] },
    // the barricade shuts the right side: they climb out of the breach, the slow one first, to hold it for
    // the rest
    {
      ...{ kinds: ['shield', 'hauler', 'knife'], gaps: [20, 100, 100, 100] },
      ...{ from: 'left', at: 929, lockAt: 836 },
      fromNormal: { kinds: ['runner'] },
    },
  ],
  exit: {
    kind: 'fall',
    at: 1068,
    width: 80,
    arriveAt: 24,
    ride: 150,
    brace: 48,
    midFloor: 120,
    art: 'pkFall',
    standAboard: true,
    dropPose: true,
    leavesStones: true,
  },
};
