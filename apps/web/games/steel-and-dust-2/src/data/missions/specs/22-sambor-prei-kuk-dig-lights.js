import { lampOn } from './22-sambor-prei-kuk-lights.js';

// the cool of the earth over all of it, and what each lamp, torch and fire of its dressing
// (22-sambor-prei-kuk-dig-dress.js) makes of the stone round it
export const DIG_LIGHTS = [
  { kind: 'wash', color: 'shade', from: -150, to: 1110, alpha: 0.12, blend: 'multiply' },
  lampOn('lantern', 193, 108, { reach: 56 }),
  lampOn('oil-lamp', 161, 8, { reach: 54, floorRise: 0 }),
  lampOn('lantern', 380, 100),
  lampOn('torch', 400, 48),
  lampOn('candle', 440, 29, { floorRise: null }),
  lampOn('oil-lamp', 500, 1),
  lampOn('lantern-post', 604, 48),
  // it burns under the old footing, and shows the whole foot of it
  lampOn('brazier', 704, 8, { reach: 68 }),
  // the raiders' cooking fire on the ledge over it, on the old footing's bare core
  lampOn('candles', 700, 64, { reach: 60 }),
  // it stands on the ledge's end and lights the floor of the fight under it
  lampOn('torch', 756, 64, { reach: 74, floorRise: 16 }),
  lampOn('lantern', 928, 100),
  lampOn('oil-lamp', 908, 24),
];
