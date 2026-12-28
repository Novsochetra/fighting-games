import { SAND_FEET } from '../../foot-dust.js';
import { DRY_BARAY } from './23-preah-khan-baray.js';
import { GARUDA_COURT } from './23-preah-khan-court.js';
import { FALLEN_GALLERIES } from './23-preah-khan-gallery.js';
import { LILY_MOAT } from './23-preah-khan-moat.js';
import { LATERITE_ROAD } from './23-preah-khan-road.js';
import { OUTER_WALL } from './23-preah-khan-wall.js';

export const PREAH_KHAN = {
  name: 'Preah Khan',
  theme: 'preahKhan',
  boss: 'krut',
  score: 'preahKhan',
  reinforcements: ['runner', 'shield'],
  // his dust and a phone's buttons lie over the court's right end
  reinforcedFrom: 'left',
  stakesStopShots: true,
  stakesHoldOff: 48,
  raidersApart: 20,
  makesRoom: true,
  raidersFindAWay: true,
  alertPosts: true,
  leavesBehind: true,
  leavesFallen: true,
  fairEnds: 40,
  yanksOverGaps: true,
  lullEnds: 150,
  lootFalls: true,
  bodyOverhang: 3,
  keepsWithin: 1,
  strides: { usual: 11, scorpion: 18, bulwark: 18, roller: 17 },
  crates: ['ration', 'ration', 'ration', 'ration', 'ration', 'ration'],
  props: [],
  lakeProps: 'preahKhan',
  entry: 'neakPeanDoorOut',
  endWall: 'preahKhanDoor',
  // Krut's landings shake the picture and a blow on him past the court's end zooms it, and no line of the still sky is to
  // show at its edges
  shakeOverscan: 'exact',
  zoomOnScreen: true,
  sheetsLap: true,
  shadowsCut: true,
  wades: true,
  outlinedWords: true,
  namesBolts: true,
  padGivesWay: true,
  solidDust: true,
  // a man's sheet is small: laid in flat white he is a hole in the picture, and a combo is a row of holes
  raiderFlash: { lasts: 2, again: 6, lit: true },
  footDust: SAND_FEET,
  goodsPieces: true,
  drawnBlows: true,
  gathersBlows: true,
  // a glancing blow is no reason to redden the whole evening
  hurtWash: { half: 10, full: 15 },
  mounds: { heap: 'pkMound', burst: 'pkMoundBurst', half: 36, dust: 'lateriteDust' },
  shotLook: 'pk',
  rockLook: 'pk',
  chestLook: 'pkChest',
  poolSplash: { load: 'pkSplash', stone: 'pkPlop' },
  zones: [LATERITE_ROAD, DRY_BARAY, OUTER_WALL, FALLEN_GALLERIES, LILY_MOAT, GARUDA_COURT],
};
