import { lights } from './beng-mealea-light.js';

// each is a pixel of light and a dim one on each of its four sides: as it dims those go out first, then
// the pixel. [x, y, ticks from one glow to the next, how far it drifts to each side]
const firefly = ([x, y, pulse, reach]) => ({
  ...{ name: 'heap-spark', x, y, alpha: 1, pulse, depth: 0.7 },
  sway: { reach, period: pulse * 2.6 },
});

// a few that keep to the shaft, where nobody fights
export const DOWN_THE_SHAFT = lights(
  'front',
  [
    [30, 178, 170, 7],
    [58, 184, 230, 9],
    [84, 174, 200, 5],
    [44, 192, 260, 6],
  ].map(firefly),
);

// the court's own, over what is dark there: the crowns, the mist, the rubble behind the fight
export const FIREFLIES = lights(
  'front',
  [
    [24, 88, 270, 10],
    [106, 74, 310, 13],
    [128, 118, 240, 9],
    [152, 96, 350, 15],
    [171, 141, 260, 11],
    [203, 112, 330, 17],
    [214, 160, 290, 8],
    [243, 88, 380, 12],
    [286, 122, 250, 10],
    [301, 70, 320, 14],
    [318, 104, 280, 9],
    [368, 132, 300, 8],
  ].map(firefly),
);
