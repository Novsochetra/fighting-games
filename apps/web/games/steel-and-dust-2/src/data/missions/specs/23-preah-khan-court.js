import { COURT_DRESS } from './23-preah-khan-court-dress.js';
import { COURT_GROUND, COURT_HOLLOWS } from './23-preah-khan-court-ground.js';

export const GARUDA_COURT = {
  boss: 'krut',
  // out of the dust over the house, by the sun
  bossFrom: 'right',
  label: 'The Garuda Court',
  dust: 'lateriteDust',
  litter: [[-160, 60]],
  scene: 'court',
  tiles: 'pk-court',
  ground: COURT_GROUND,
  hollows: COURT_HOLLOWS,
  breakables: [
    // clear of the sledge's stone and of the food on the same terrace
    [-149, 'jar', 0, 0, { look: [40, 41] }],
    [-41, 'crate', 0, 0, { look: [38, 39] }],
  ],
  perches: [
    { at: 120, rise: 46, high: true },
    // the top of the drums
    { at: 240, rise: 41, high: true },
    { at: 184, rise: 36 },
  ],
  niche: { at: 184, rise: 36 },
  shelters: [
    [70, 130],
    [219, 261],
  ],
  storm: { left: 64, right: 84 },
  // he stands here all through the ending, and at the screen's very edge he would be cut in half
  heroMargin: 16,
  ambience: { dryWind: 1 },
  dress: COURT_DRESS,
};
