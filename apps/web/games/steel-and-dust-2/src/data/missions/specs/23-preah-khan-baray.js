import { boatIn } from '../ambushes.js';
import { BARAY_DRESS } from './23-preah-khan-baray-dress.js';
import { BARAY_SHORES } from './23-preah-khan-baray-shores.js';

export const DRY_BARAY = {
  label: 'The Dry Baray',
  dust: 'baraySand',
  scene: 'baray',
  screens: 4,
  tiles: 'pk-bed',
  materials: [
    // the dike
    [-152, 88, 'pk-laterite'],
    // the landing under the stone face
    [1352, 1688, 'pk-laterite'],
  ],
  ground: [
    [-300, 72],
    // a course of the old road is gone, then what is left of its paving lies higher than the rest
    [-264, 72],
    [-264, 64],
    [-232, 64],
    [-232, 72],
    [-216, 72],
    [-216, 80],
    [-200, 80],
    [-200, 88],
    [-152, 88],
    [-152, 80],
    [-56, 80],
    [-56, 72],
    [-24, 72],
    // the shelf the old landing stands on
    [-24, 16],
    [88, 16],
    // under the lake: never walked, its picture is `blocks`
    [88, 8],
    [1448, 8],
    [1448, 72],
    [1536, 72],
  ],
  hollows: [
    // the raiders' cellar, dug, not built
    [-136, -120, 40, -16],
    [-120, -88, 56, -16],
    [-88, -56, 48, -16],
    [-56, -40, 32, -16],
    // the landing's drain
    [1480, 1512, 8, -16],
  ],
  lake: [88, 1448],
  dry: true,
  bedFall: { lies: 24, dry: 'pkBedBurst', wet: 'pkSplash' },
  deck: 72,
  wallow: [696, 920, 0.4],
  puddles: [[1351, 1449]],
  // the last pool, at the landing
  drinks: true,
  boats: ['elephant'],
  raiderBoat: [['oxCart', 'oxCartSacks']],
  platforms: [{ at: -24, width: 112, top: 72, kind: 'pkStageEast', solid: true }],
  // all of it behind the painted bank, so none of its own crust or straw is seen
  blocks: [
    [88, 696, -8, -64],
    [696, 920, -24, -64],
    [920, 1352, -8, -64],
    [1352, 1448, -24, -64],
  ],
  backs: BARAY_SHORES,
  ambience: { dryWind: 0.4 },
  dustDevils: [
    { at: 592, damage: 0 },
    { at: 1026, damage: 0 },
  ],
  waves: [
    // with the shore still behind him nothing can come from there: they wait ahead
    { ...boatIn(['runner', 'knife']), at: 198, from: 'right' },
    { ...boatIn(['runner']), at: 328, from: 'left' },
    { ...boatIn(['hauler', 'runner']), at: 480, from: 'left' },
    // one man just before the bull wades in, and then the last pool is the hero's
    { ...boatIn(['runner']), at: 620, from: 'left' },
    // seen waiting past the pool, and left behind before the landing
    {
      ...{ ...boatIn(['hauler', 'shield', 'runner']), at: 916, from: 'right' },
      atLatest: { at: 960, left: 2 },
    },
    // while the bull still walks, or he stands at the landing half a minute and waits for them to come over.
    // No hauler: with a third hook on one ride the hero is thrown too often
    {
      ...{ ...boatIn(['runner', 'shield']), at: 1096, from: 'left' },
      atLatest: { at: 1150, left: 3 },
    },
    // two more stand on the landing, in sight as he comes up to it, and go for him there: the bull moors at 1344
    {
      ...boatIn([]),
      at: 1290,
      atLatest: { at: 1290, left: 6 },
      standing: [
        ['runner', 1482],
        ['knife', 1512],
      ],
    },
    // nobody: the zone stays his until the bull has moored
    { ...boatIn([]), at: 1336 },
  ],
  breakables: [
    [-71, 'sack', 0, 0, { look: [40, 41] }],
    // low: the great face looks over them
    [1572, 'jar', 0, 0, { look: [46, 47] }],
  ],
  dress: BARAY_DRESS,
};
