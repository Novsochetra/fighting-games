import { BOKOR_DECKS, BOKOR_DRESS } from './bokor-dress.js';
import { BOKOR_RIDES } from './bokor-rides.js';
import { BOKOR_SCENES } from './bokor-scenes.js';

export const BOKOR = {
  folder: 'bokor',
  groundTop: 0,
  crossSection: false,
  layers: [],
  scenes: BOKOR_SCENES,
  tileKits: [
    { name: 'bk-road', blocks: true, rim: 0.3, depthShade: 0.1, depthMax: 0.4, fillCourses: true },
    { name: 'bk-heath', blocks: true, rim: 0.3, depthShade: 0.1, depthMax: 0.4 },
    {
      name: 'bk-terrace',
      blocks: true,
      rim: 0.25,
      depthShade: 0.1,
      depthMax: 0.4,
      fillCourses: true,
    },
    { name: 'bk-cellar', blocks: true, depthShade: 0.08, depthMax: 0.32 },
    { name: 'bk-roof', blocks: true, rim: 0.35, depthShade: 0.1, depthMax: 0.4, fillCourses: true },
  ],
  backTextures: ['back-culvert', 'back-undercroft', 'back-arcade'],
  dress: BOKOR_DRESS,
  decks: BOKOR_DECKS,
  rides: BOKOR_RIDES,
  fx: [
    'halo-amber',
    'halo-candle',
    'pool-lamp',
    'pool-amber',
    'pool-chandelier',
    'shaft-day-160',
    'shaft-day-124',
    'shaft-day-96',
    ...[0, 1, 2, 3].map((frame) => `steam-wisp-${frame}`),
    'tide-bank',
    'tide-bank-back',
    'tide-part-0',
    'tide-part-1',
    'tide-part-2',
    'tide-part-3',
    ...[0, 1, 2, 3].map((frame) => `tide-wisp-${frame}`),
  ],
  ambient: [],
};
