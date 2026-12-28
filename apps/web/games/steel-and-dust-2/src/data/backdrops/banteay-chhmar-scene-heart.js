import { beside, clouds, plane, standing } from './banteay-chhmar-temple-planes.js';

// the middle of the forest giant's trunk at the end of the court, and that column of its picture
const GIANT = 1245;
const TRUNK = 84;

export const HEART_SCENE = {
  plate: { name: 'heart-sky', parallax: 0.03 },
  layers: [
    clouds('heart-clouds', 0.02),
    plane('heart-far', 0.12),
    beside('heart-mid', 0.35, 0, {
      stir: [
        [176, 4, 124, 62],
        [312, 6, 120, 60],
        [712, 0, 78, 44],
      ],
    }),
    beside('heart-near', 0.65, 0, {
      ripple: { top: 164, amount: 1, period: 84 },
      lights: [
        [330, 156],
        [724, 157],
        [842, 157],
        [1040, 157],
      ],
    }),
    // it goes out of the top of the screen, so one sky ends behind it and the next starts there
    standing('heart-giant', GIANT - TRUNK, { uncut: true, order: 2, lights: [[80, 106]] }),
  ],
  fronts: [beside('heart-front', 1.15, 0, { fade: false, uncut: true })],
  cutAt: GIANT,
  ambient: [],
};
