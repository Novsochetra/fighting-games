const ANYWHERE = { range: [0, 400], chance: 1, cooldown: 0 };

// the Pressure King is always in a move of his own (sim/bosses/pressure-king/), one after another, each kind once
// before any comes again; he walks to where he wants to strike from first. What `needsLedge` is never done over a dock
// that has nothing to get up on, as there is no other way out of it
export const PRESSURE_KING_KIT = {
  movement: 'hang',
  greeting: 'kingWake',
  waits: 'kingWait',
  turns: 'kingTurn',
  walks: 'kingWalk',
  close: { range: 0, moves: ['kingCrusher'] },
  // the first two open the fight
  skills: [
    { move: 'kingCrusher', ...ANYWHERE },
    { move: 'kingHarpoon', ...ANYWHERE },
    { move: 'kingDrillRun', ...ANYWHERE, needsLedge: true },
    { move: 'kingBombs', ...ANYWHERE },
    { move: 'kingPressure', ...ANYWHERE },
  ],
  ultimate: { move: 'kingFlood', below: 0.35, every: 1900, needsLedge: true },
  phaseTwo: {
    below: 0.5,
    pace: 1.15,
    cooldown: 0.8,
    swaps: { kingHarpoon: 'kingTwoHarpoons' },
    opener: 'kingVent',
  },
};
