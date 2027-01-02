import { boatIn } from '../../src/data/missions/ambushes.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { layoutMission } from '../../src/data/missions/layout.js';

const INDEX = MISSIONS.findIndex((mission) => mission.theme === 'tonleSap');

const SPEC = {
  name: 'Lake road',
  theme: 'tonleSap',
  boss: 'pressureKing',
  reinforcements: ['assassin', 'sling', 'knife'],
  crates: [],
  props: [],
  endWall: 'tonleSapDoor',
  zones: [
    {
      label: 'Stilt Village',
      scene: 'village',
      screens: 2,
      moats: [[300, 344]],
      fallingPlanks: [322],
      waves: [['knife', 'sling', 'assassin']],
    },
    {
      label: 'Floating Market',
      scene: 'market',
      screens: 3,
      moats: [
        [260, 300],
        [640, 676],
      ],
      fences: [612],
      breakables: [[384, 'jar']],
      waves: [['sling', 'knife', 'jackal', 'assassin']],
    },
    {
      label: 'Boat Chase',
      scene: 'chase',
      screens: 4,
      lake: [60, 1476],
      drift: true,
      gyro: true,
      boats: ['longboat', 'ferry', 'longboat', 'ferry'],
      waves: [
        boatIn(['knife', 'assassin']),
        boatIn(['sling', 'scrapper', 'knife']),
        boatIn(['assassin', 'bomber', 'jackal', 'knife']),
        boatIn(['shield', 'sling', 'assassin', 'scrapper']),
      ],
    },
    { boss: 'pressureKing', label: 'The Crash Pool', scene: 'pool' },
  ],
};

// a lake crossed on a convoy, with drifting logs and the gyrocopter over it, which no mission of
// the game has all of: laid over the Tonle Sap for as long as the test file runs
export const LAKE_ROAD = layoutMission(SPEC, INDEX);
MISSIONS[INDEX] = LAKE_ROAD;
