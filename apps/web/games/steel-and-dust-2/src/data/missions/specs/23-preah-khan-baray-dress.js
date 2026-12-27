import { onLakeBed } from '../lakes.js';
import { BARAY_LIP } from './23-preah-khan-baray-lip.js';

// in a dry lake the ground is a floor far under the screen, so a foot is given as its rise over the road
const onBed = ([offset, name, rise]) => [offset, name, onLakeBed(rise)];

// four egrets by the water, at uneven distances and farther off than the bull's own way: they fly up as he wades in, and he
// looks after them
const EGRETS = [
  [757, 'egret-second', 20],
  [789, 'egret-first', 25],
  [858, 'egret-late', 23],
  [1000, 'egret-bank', 21],
];
// its lowest stones stand in the last of the lake, so it hangs from the bed's side of the edge
const LANDING_FRONT = [[1436, 'landing-stones', -38]];

// on dry land the ground is where one stands, and what is in the bank under it counts down from there
const ON_LAND = [
  // the road's dike goes on up to the old landing
  [-150, 'road-dike-end', -112],
  // the bank's first length, from the dike's end under the old landing and out over the bed
  [-48, 'bed-lip-west', -104],
  // the first stones of the wall's painted end reach in here, up to the last column of this zone's sheet
  [1654, 'painted-join', -118],
  [1448, 'landing-walk', -13],
];

export const BARAY_DRESS = [...[...BARAY_LIP, ...EGRETS, ...LANDING_FRONT].map(onBed), ...ON_LAND];
