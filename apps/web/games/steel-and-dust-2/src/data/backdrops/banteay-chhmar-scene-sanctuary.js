import { clouds, plane, standing } from './banteay-chhmar-temple-planes.js';

// its picture starts 320 before the zone: a column of it is the offset + 320
export const SANCTUARY_SCENE = {
  plate: { name: 'sanct-sky', parallax: 0.03, shiftX: -16 },
  layers: [
    clouds('sanct-clouds', 0.02),
    plane('sanct-far', 0.12, -40, { ripple: { top: 133, amount: 1, period: 90 } }),
    plane('sanct-towers', 0.35, -187),
    standing('sanct-temple', -320, {
      lights: [
        [475, 147],
        [579, 147],
        [527, 134],
      ],
    }),
  ],
  fronts: [plane('sanct-front', 1.15, -345, { fade: false, uncut: true })],
  ambient: [],
};
