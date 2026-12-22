import { GALLERY_DRESS } from './22-sambor-prei-kuk-gallery-dress.js';
import { colsFrom, ledge, masses } from './22-sambor-prei-kuk-kit.js';

const col = colsFrom(12);

export const THE_GALLERY = {
  label: 'The Gallery',
  scene: 'gallery',
  screens: 1,
  tiles: 'sp-dig',
  ground: [
    [-300, 0],
    [384, 0],
  ],
  platforms: [
    // each the sill of a drift painted on the wall behind it
    ledge(col, [1, 6], 48),
    ledge(col, [1, 4], 96),
    // and one alone, where the fig's root comes down the wall and takes hold
    ledge(col, [17, 22], 56),
  ],
  // the raiders' drifts come in at either end under the shaft's walls
  blocks: [
    [-4, col(1), 216, 48, { solid: true }],
    ...masses(col, [[22, 24, 216, 48, { solid: true }]]),
  ],
  // the wall the hoist climbs goes on up into both its rides
  backs: [[0, 384, 216, 0, 'gallery-wall']],
  // the cool of the earth, warmed where the drifts' lamps and the day fall
  lights: [{ kind: 'wash', color: 'shade', from: -150, to: 534, alpha: 0.22, blend: 'multiply' }],
  dress: GALLERY_DRESS,
  breakables: [
    [col(5), 'sack', 48],
    [col(18), 'pot', 56],
  ],
  waves: [
    ['knife', 'grunt', 'assassin'],
    { kinds: ['shield', 'hauler', 'knife', 'bomber'], standing: [['hodman', col(20.5)]] },
  ],
  exit: {
    kind: 'lift',
    at: col(8),
    width: 96,
    ride: 400,
    ease: [40, 60],
    jolt: 0.45,
    // to the left, out of the lions' way, but its wheel whole on the screen
    arriveAt: -24,
    // from post to post, but for the end of it that comes up outside the terrace
    board: [30, 8],
    art: 'brickHoist',
    opening: true,
    standAboard: true,
  },
};
