import { plate, still } from './sambor-prei-kuk-layers.js';
import { TERRACE_AFTER, TERRACE_AIR, TERRACE_WIND } from './sambor-prei-kuk-terrace-air.js';

export const TERRACE_SCENE = {
  plate: plate('back-noon'),
  grade: {
    multiply: ['noon', 0.03],
    lift: ['noon', 0.035],
    sun: ['sunGold', 0.12, 'left', 'round'],
    // the fight turns gold, not pink, and the shade stays teal under it; the sun low enough that a
    // pale lion at the left edge still parts from the sky
    phaseTwo: { multiply: ['calm', 0.44], sun: ['sunGold', 0.27, 'left', 'round'] },
  },
  // the camera holds still here, so each strip stands with its left edge on the screen's
  layers: [
    still('terrace-far', 0.12, { ride: true }),
    still('terrace-mid', 0.25),
    // set down far enough that its broken crown stands whole under the clock
    still('sanctuary', 0.4, { shiftX: -4, offsetY: 18 }),
  ],
  fronts: [
    // the forest's crowns over both top corners, swaying in the hot wind
    {
      name: 'te-boughs',
      parallax: 1.1,
      anchor: 'zone',
      shiftX: -8,
      offsetY: -10,
      ride: false,
      hang: {
        from: 10,
        to: 100,
        amount: 3,
        period: 360,
        turned: { amount: 6, period: 96 },
      },
    },
    { name: 'terrace-front', parallax: 1.15, anchor: 'zone', offsetY: 190 },
  ],
  // the trial of the stair darkens what hangs in front of the lions with the rest
  frontsDim: true,
  ambient: TERRACE_AIR,
  phaseTwo: TERRACE_WIND,
  afterBoss: TERRACE_AFTER,
  // once the lions are stone again the noon softens toward the afternoon
  daybreak: {
    plate: plate('back-calm'),
    grade: {
      multiply: ['calm', 0.1],
      lift: ['calm', 0.08],
      sun: ['sunGold', 0.24, 'left', 'round'],
    },
    fade: 200,
    quench: ['windStreaks'],
  },
};
