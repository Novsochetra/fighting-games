const ANYWHERE = { range: [0, 400], chance: 1, cooldown: 0 };

// the Prism Hunter is always in a move of his own (sim/bosses/prism-hunter/), one after another, each kind once before
// any comes again, and after every `restsAfter` of them he kneels to cool down
export const PRISM_HUNTER_KIT = {
  movement: 'hang',
  hpForTwo: 1.6,
  greeting: 'hunterSleeps',
  rises: 'hunterRises',
  waits: 'hunterStands',
  restsAfter: 3,
  rest: 'hunterKneels',
  close: { range: 0, moves: ['hunterThrust'] },
  // the first two are the plainest, and open the fight
  skills: [
    { move: 'hunterThrust', ...ANYWHERE },
    { move: 'hunterLowBeam', ...ANYWHERE },
    { move: 'hunterShot', ...ANYWHERE },
    { move: 'hunterLeap', ...ANYWHERE },
    { move: 'hunterDarts', ...ANYWHERE },
  ],
  ultimate: { move: 'hunterCage', below: 0.35, every: 1700 },
  phaseTwo: {
    below: 0.5,
    pace: 1.15,
    cooldown: 0.8,
    swaps: { hunterLowBeam: 'hunterTwoBeams' },
    opener: 'hunterWrath',
  },
};
