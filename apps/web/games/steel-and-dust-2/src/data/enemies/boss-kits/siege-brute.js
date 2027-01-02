const ANYWHERE = { range: [0, 400], chance: 1, cooldown: 0 };

// the Siege Brute is always in a move of his own (sim/bosses/siege-brute/), one after another, each kind once
// before any comes again, and after every `restsAfter` of them his belly stands open
export const SIEGE_BRUTE_KIT = {
  movement: 'hang',
  greeting: 'siegeRise',
  waits: 'siegeStand',
  restsAfter: 3,
  rest: 'siegeOverheated',
  close: { range: 0, moves: ['siegeHammer'] },
  // the first two are the plainest, and open the fight
  skills: [
    { move: 'siegeHammer', ...ANYWHERE },
    { move: 'siegeGun', ...ANYWHERE },
    { move: 'siegeCharge', ...ANYWHERE },
    { move: 'siegeBombs', ...ANYWHERE },
    { move: 'siegeCrush', ...ANYWHERE },
  ],
  ultimate: { move: 'siegeFullSiege', below: 0.3, every: 1800 },
  phaseTwo: {
    below: 0.5,
    pace: 1.12,
    cooldown: 0.8,
    swaps: { siegeGun: 'siegeLongGun', siegeBombs: 'siegeMoreBombs' },
    opener: 'siegeWrath',
  },
};
