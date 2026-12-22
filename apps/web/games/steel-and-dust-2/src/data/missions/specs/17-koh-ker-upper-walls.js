import { inWall } from './17-koh-ker-walls.js';

// the Upper Tiers' last two screens' walls (594 to 1152): the cornice and root row carried along
// at one level (16 under the lowest walk line), blocks fallen out, lichen down the courses, a
// swift's nest in a dark niche and two cracks
export const LAST_WALLS = [
  ...inWall('top-cornice', [
    [632, 64],
    [696, 64],
    [760, 64],
    [936, 96],
    [1000, 96],
    [1064, 96],
    [1128, 96],
  ]),
  ...inWall('ride-roots-b', [
    [632, 82],
    [760, 82],
    [1000, 114],
  ]),
  ...inWall('ride-roots-c', [
    [696, 82],
    [936, 114],
    [1128, 114],
  ]),
  ...inWall('top-gap', [
    [672, 40],
    [1070, 76],
  ]),
  ...inWall('top-niche-nest', [[1010, 40]]),
  ...inWall('top-socket', [
    [640, 30],
    [860, 36],
    [1090, 48],
  ]),
  ...inWall('top-streak-a', [
    [940, 30],
    [1120, 30],
  ]),
  ...inWall('top-streak-b', [
    [700, 40],
    [1050, 56],
  ]),
  ...inWall('wall-crack-a', [
    [760, 44],
    [900, 50],
  ]),
];
