const ANYWHERE = { range: [0, 400], chance: 1, cooldown: 0 };

// the Gravity Warden hangs in the air and is always in a move of his own (sim/bosses/gravity-warden/), one after
// another, each kind once before any comes again, and after every `restsAfter` of them he is burnt out
export const GRAVITY_WARDEN_KIT = {
  movement: 'hang',
  greeting: 'wardenRise',
  waits: 'wardenHover',
  restsAfter: 3,
  rest: 'wardenBurntOut',
  close: { range: 0, moves: ['wardenHammer'] },
  // the first two are the plainest, and open the fight
  skills: [
    { move: 'wardenHammer', ...ANYWHERE },
    { move: 'wardenSweep', ...ANYWHERE },
    { move: 'wardenSun', ...ANYWHERE },
    { move: 'wardenTwin', ...ANYWHERE },
    { move: 'wardenPull', ...ANYWHERE },
  ],
  ultimate: { move: 'wardenZeroWeight', below: 0.35, every: 1700 },
  phaseTwo: {
    below: 0.5,
    pace: 1.15,
    cooldown: 0.8,
    swaps: { wardenHammer: 'wardenTwoHammers', wardenSun: 'wardenSunSplits' },
    opener: 'wardenWrath',
  },
};
