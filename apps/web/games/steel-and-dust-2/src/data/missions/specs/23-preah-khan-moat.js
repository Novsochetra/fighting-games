import { STONE_FEET } from '../../foot-dust.js';
import { boatIn } from '../ambushes.js';
import { onLakeBed } from '../lakes.js';
import { archOf } from '../hollow-shapes.js';
import { colsFrom, groundOf } from './22-sambor-prei-kuk-kit.js';
import { MOAT_DRESS } from './23-preah-khan-moat-dress.js';

const col = colsFrom(4);

const GROUND = [
  // the foot of the stair, the road past the last tower
  [-19, 0],
  // the water gate's terrace
  [-13, 8],
  [-12, 16],
  [-11, 24],
  [-3, 16],
  [-2, 8],
  // the near quay
  [-1, 0],
  // the far one: a wet step by the raft, the quay, a course of blocks that is left on it
  [29, -8],
  [31, 0],
  [32, 8],
  [35, 0],
];

export const LILY_MOAT = {
  label: 'The Lily Moat',
  nameX: 92,
  footDust: STONE_FEET,
  dust: 'galleryDust',
  scene: 'moat',
  screens: 1.5,
  tiles: 'pk-gallery',
  // under the painted road and both quays only a bare fill, as in the galleries before them
  materials: [[-300, 728, 'pk-laterite']],
  ground: groundOf(col, GROUND, { end: 576 }),
  // the drain's mouth, whose stones are the picture's
  hollows: archOf(col(-9), col(-4), { spring: -8, crown: 8, floor: -40 }).map((hollow) => [
    ...hollow,
    { bare: true },
  ]),
  lake: [84, 468],
  // the zone's air flies its own birds
  wash: 'still',
  egrets: false,
  piers: ['pkFerryPostNear', ['pkFerryPostFar', -8]],
  looksOn: true,
  boats: ['ropeRaft'],
  // the raiders' own goods, well clear of the last tower: on the gate's terrace and by the near quay, on the
  // raft, on the causeway's last plain post, where they kept a jar dry, and by the far winch
  breakables: [
    [-144, 'jar', 0, 0, { look: [42, 43] }],
    [-78, 'basket', 0, 0, { look: [40, 41] }],
    [33, 'sack', 0, 0, { look: [32, 33] }],
    [112, 'basket', onLakeBed(), 0, { aboard: true, look: [40, 41] }],
    [374, 'jar', onLakeBed(31), 0, { look: [42, 29] }],
    [510, 'jar', 0, 0, { look: [34, 25] }],
  ],
  // half way over, a moment after the egrets are up
  wingShadow: { at: 276, to: 420 },
  ambience: { dryWind: 0.4, water: 0.3 },
  // nobody: the zone stays his until the raft has landed, at 372
  waves: [{ ...boatIn([]), at: 364 }],
  dress: MOAT_DRESS,
};
