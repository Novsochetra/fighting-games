import { layoutMission } from './layout.js';
import { specOfMap } from './map-spec.js';
import { MAP as PINE_RIDGE } from '../maps/01-pine-ridge.js';
import { MAP as OLD_GROVE } from '../maps/02-old-grove.js';
import { MAP as BAMBOO_PASS } from '../maps/03-bamboo-pass.js';
import { MAP as RAIDER_CAMP } from '../maps/04-raider-camp.js';
import { MAP as EMBER_WOODS } from '../maps/05-ember-woods.js';
import { MAP as FIREFLY_HOLLOW } from '../maps/06-firefly-hollow.js';
import { MAP as SANDSTORM_PASS } from '../maps/07-sandstorm-pass.js';
import { MAP as IRON_WORKS } from '../maps/08-iron-works.js';
import { MAP as MIRAGE_TEMPLE } from '../maps/09-mirage-temple.js';
import { MAP as WARDEN_FORTRESS } from '../maps/10-warden-fortress.js';
import { MAP as ANGKOR_WAT } from '../maps/11-angkor-wat.js';
import { MAP as BAYON } from '../maps/12-bayon.js';

export const MISSIONS = [
  PINE_RIDGE,
  OLD_GROVE,
  BAMBOO_PASS,
  RAIDER_CAMP,
  EMBER_WOODS,
  FIREFLY_HOLLOW,
  SANDSTORM_PASS,
  IRON_WORKS,
  MIRAGE_TEMPLE,
  WARDEN_FORTRESS,
  ANGKOR_WAT,
  BAYON,
]
  .map(specOfMap)
  .map(layoutMission);

export function missionAt(index) {
  return MISSIONS[index] ?? MISSIONS[0];
}

export function isLastMission(index) {
  return index === MISSIONS.length - 1;
}
