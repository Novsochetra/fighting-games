import { sheet } from './enemy-sheet.js';

const REACHING = { frameWidth: 160, frameHeight: 96, feetX: 72, feetY: 92 };

const reaching = (file, spec, pace) => ({ ...sheet(file, spec, REACHING), pace });

const armed = (file) =>
  reaching(
    file,
    'idle 6, walk 8, attack 9/4, hurt 4, ko 9, push 9/4, toss 10/6, block 2, getup 5, hop 2',
    { idle: 10, walk: 5 },
  );

// the quarry raiders. `walk` ticks a frame so that a planted foot never slides; the Crate Bearer has
// a sheet for each state of his crate, and one for when it is gone
export const QUARRY_SHEETS = {
  sawyer: reaching(
    'sawyer.png',
    'idle 6, walk 8, attack 9/4, hurt 4, ko 9, sweep 10/4, lunge 10/5, getup 5, hop 2',
    { idle: 8, walk: 3 },
  ),
  crater: armed('crater.png'),
  craterCracked: armed('craterCracked.png'),
  craterSplit: armed('craterSplit.png'),
  craterBare: reaching(
    'craterBare.png',
    'idle 6, walk 8, attack 9/4, hurt 4, ko 9, shove 9/4, reel 6, getup 5, hop 2',
    { idle: 8, walk: 3 },
  ),
};
