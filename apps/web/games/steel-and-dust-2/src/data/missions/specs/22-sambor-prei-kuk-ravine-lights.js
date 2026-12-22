import { lampOn, shadeOn } from './22-sambor-prei-kuk-lights.js';

// the hollows go blue-teal from their mouths in; the rock behind each place a raider fights lies
// cool, so he stands out against it. The cavern under the tower has its shade on its own wall
// (`ra-cavern`), so nothing dims its candles
export const RAVINE_LIGHTS = [
  // the ravine's floor goes down into its own shade at the foot of every screen
  shadeOn([-24, 1176], [-18, -48], 0.34),
  shadeOn([280, 412], [34, -16], [0.4, 0.54, 0.54, 0.4], { ends: [30, 24], brow: 14, foot: 6 }),
  shadeOn([404, 646], [40, -16], [0.26, 0.26, 0.4, 0.4, 0.26], { foot: 6 }),
  shadeOn([940, 1120], [44, -16], 0.24, { foot: 6 }),
  // the lamps' own light over all of that
  lampOn('candle', 92, -8, { reach: 42 }),
  lampOn('oil-lamp', 610, 0, { reach: 46 }),
];
