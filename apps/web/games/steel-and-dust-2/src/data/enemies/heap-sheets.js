import { sheet } from './enemy-sheet.js';

// the Pole Vaulter hangs on a pole twice his height, which reaches far over his head and under his feet
const VAULTER = { frameWidth: 216, frameHeight: 212, feetX: 116, feetY: 118 };
// the Sawyer heaves his saw up behind his head and the Thorn Bearer falls with his hurdle over him
const WORKING_RAIDER = { frameWidth: 160, frameHeight: 104, feetX: 72, feetY: 100 };
// as one falls dead his body springs on this frame, and each gets up through the
// crouches of `rise`, a strip and its frames (sim/enemy-animation.js)
const DOWN = { springFrame: 2 };
// the Ap has no feet: her frames are hung by the middle of her face
const AP = { frameWidth: 256, frameHeight: 160, feetX: 128, feetY: 69 };
// she never strikes or falls as other bosses do, so she has neither a slam nor a charge
const AP_STRIPS =
  'idle 16, walk 8, attack 1, hurt 4, ko 9, apSwoop 10, hairLash 13, apWisps 8, lightsOut 9, stoneFall 7, falseLights 8, apCaught 8, apFound 7, yield 12, setOff 2, turn 2, plunge 3, wound 2';

export const HEAP_SHEETS = {
  ap: sheet('ap.png', AP_STRIPS, AP),
  vaulter: sheet(
    'vaulter.png',
    'idle 4, walk 8, attack 9/4, hurt 4, ko 9, vault 14/11, hop 2, rise 2',
    {
      ...VAULTER,
      ...DOWN,
      rise: ['rise', 0, 1],
    },
  ),
  sawyer: sheet('sawyer.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9, saw 8, rise 2', {
    ...WORKING_RAIDER,
    ...DOWN,
    rise: ['rise', 0, 1],
  }),
  thornman: sheet('thornman.png', 'idle 4, walk 8, attack 9/5, hurt 4, ko 9, fall 9, rise 3', {
    ...WORKING_RAIDER,
    ...DOWN,
    rise: ['rise', 0, 1, 2],
  }),
};
