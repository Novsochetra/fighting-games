import { colsFrom } from './22-sambor-prei-kuk-kit.js';
import { lampOn, shadeOn } from './22-sambor-prei-kuk-lights.js';

const col = colsFrom(4);

// the seep under the plinth and the split are one water, a shade darker in the vault
const SHADES = [
  // under the root bridge's haunch, so its roots stand clear of the wall they come down before
  shadeOn([col(16.4), col(20.6)], [52, 8], [0.36, 0.52, 0.4], {
    onWall: true,
    ends: [12, 16],
    brow: 0,
  }),
  shadeOn([col(25), col(33)], [24, -8], 0.42, { ends: [10, 10] }),
  shadeOn([col(34), col(42)], [36, -8], 0.42, { brow: 16 }),
  shadeOn([col(43), col(47)], [24, -16], 0.24, { ends: [10, 10] }),
  shadeOn([col(48), col(53)], [24, -16], 0.18, { ends: [10, 10] }),
];

// a vault's shade ends on its blocks' sides, but the brick there is worn back from them: the wall that
// shows past them, over the next block's own vault, is as dark
const WORN = 8;
const WORN_SHADE = 0.55;

const besideVault = ([from, to, rise, floor], i, hollows) => {
  const under = (joins) => hollows.find(joins)?.[2] ?? floor;
  const sides = [
    [from - WORN, from, under(([, end]) => end === from)],
    [to, to + WORN, under(([start]) => start === to)],
  ];

  return sides
    .filter(([, , foot]) => foot < rise)
    .map(([left, right, foot]) =>
      shadeOn([left, right], [rise, foot], WORN_SHADE, { ends: [0, 0], brow: 0, onWall: true }),
    );
};

// what burns in the dark, on the brick behind it and the floor under it
const POCKETS = [
  lampOn('niche', col(2.2), 18),
  lampOn('candles', col(8.4), -16, { reach: 50 }),
  lampOn('niche', col(16.4), 4, { reach: 46, strength: 0.6, floorRise: -16 }),
  lampOn('niche', col(30.5), 2, { reach: 42, strength: 0.7, floorRise: -16 }),
  lampOn('niche', col(37.5), 12, { reach: 34, strength: 0.6 }),
  lampOn('candle', col(45.15), -16, { reach: 40 }),
  lampOn('lantern', col(50.4), -5, { reach: 60, floorRise: -16 }),
  lampOn('niche', col(62.2), 42, { strength: 0.8, floorRise: 16 }),
];

// the last floor is cracked through, and the day that comes down it shows there is a cellar to fall into
const SIFTED = {
  ...{ kind: 'lamp', color: 'sift', at: col(62.7), rise: -25, reach: 40 },
  ...{ strength: 0.9, floorRise: -40 },
};

const IN_THE_SUN = [
  lampOn('lantern-post', col(0.6), 64, { strength: 0.5 }),
  lampOn('candles', col(29.4), 48, { strength: 0.4 }),
  lampOn('torch', col(42.5), 48, { strength: 0.5 }),
  lampOn('brazier', col(55), 32, { strength: 0.6 }),
];

export const figLights = (hollows) => [
  ...hollows.flatMap(besideVault),
  ...SHADES,
  ...POCKETS,
  SIFTED,
  ...IN_THE_SUN,
];
