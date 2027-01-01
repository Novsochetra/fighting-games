const ANYWHERE = { range: [0, 400], chance: 1, cooldown: 0 };

// the Signal Tyrant is always in a move of his own (sim/bosses/signal-tyrant/), one after another, each kind once
// before any comes again, and after every `restsAfter` of them he is overheated
export const SIGNAL_TYRANT_KIT = {
  movement: 'hang',
  greeting: 'tyrantRise',
  waits: 'tyrantStand',
  restsAfter: 3,
  rest: 'tyrantOverheated',
  close: { range: 0, moves: ['tyrantRake'] },
  // the first two are the plainest, and open the fight
  skills: [
    { move: 'tyrantRake', ...ANYWHERE },
    { move: 'tyrantShot', ...ANYWHERE },
    { move: 'tyrantLeap', ...ANYWHERE },
    { move: 'tyrantSky', ...ANYWHERE },
    { move: 'tyrantThread', ...ANYWHERE },
  ],
  ultimate: { move: 'tyrantFullSignal', below: 0.35, every: 1700 },
  phaseTwo: {
    below: 0.5,
    pace: 1.15,
    cooldown: 0.8,
    swaps: { tyrantShot: 'tyrantTwoShots' },
    opener: 'tyrantWrath',
  },
};
