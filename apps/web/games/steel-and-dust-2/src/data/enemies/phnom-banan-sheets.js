import { sheet } from './enemy-sheet.js';

const REACHING = { frameWidth: 160, frameHeight: 96, feetX: 72, feetY: 92 };

const GONG_STRIPS =
  'idle 4, walk 8, attack 9/5, hurt 4, ko 9, hop 2, push 8/3, beat 12, getup 3, block 2, turn 1';
const HANGER_STRIPS =
  'idle 4, walk 6, attack 8/5, hurt 4, ko 9, cross 7/4, pull 9/5, land 5/1, hop 2, drop 2, hang 2, climb 4, flip 10, getup 4, turn 1';
const SMOKE_STRIPS = 'idle 4, walk 8, lob 10/7, fan 11/4, shove 7/3, hurt 4, ko 9, getup 3, hop 2';
const WARDEN_STRIPS = 'idle 2, hammer 4, twin 4, sweep 3, throw 3, pull 2, rest 2, hurt 1, ko 3';
const WARDEN_CELL = { frameWidth: 304, frameHeight: 248, feetX: 160, feetY: 240 };

// his one blow is a push, and a move with no strip of its own is drawn as it
function smokerSheet() {
  const own = sheet('smoker.png', SMOKE_STRIPS, REACHING);

  return { ...own, strips: { ...own.strips, attack: own.strips.shove } };
}

export const PHNOM_BANAN_SHEETS = {
  gongman: sheet('gongman.png', GONG_STRIPS, REACHING),
  smoker: smokerSheet(),
  // the Roof Hanger throws a hook the length of its rope and hangs head down by his ankles
  hanger: sheet('hanger.png', HANGER_STRIPS, { ...REACHING, frameWidth: 192 }),
  warden: sheet('warden.png', WARDEN_STRIPS, WARDEN_CELL),
};
