import { sheet } from './enemy-sheet.js';

// the Ap has no feet: her frames are hung by the middle of her face
const AP = { frameWidth: 256, frameHeight: 176, feetX: 128, feetY: 80 };
// she never strikes or falls as other bosses do, so she has neither a slam nor a charge
const AP_STRIPS =
  'idle 12, walk 6, attack 1, hurt 4, ko 9, apSwoop 10, hairLash 13, apWisps 8, lightsOut 9, stoneFall 7, falseLights 8, apCaught 8, apFound 7, yield 12, setOff 2, turn 2, plunge 3, wound 2';

export const HEAP_SHEETS = { ap: sheet('ap.png', AP_STRIPS, AP) };
