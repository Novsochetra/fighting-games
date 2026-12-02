// The Kulen Tiger stalks: it paces at the edge of its pounce, creeps in and springs back from a
// hero who closes on it. Up close it swipes a paw or rears and slams both down; from afar it
// pounces on the spot the hero stands on (marked as it leaps), and now and then it roars, holding
// a hero on the ground near it stunned (jump the roar, or keep away). Below 40% it springs up onto
// a ledge out of sight and drops on the hero three times, each spot marked first, then lies spent.
// Below half health it pounces twice in a row
export const KHLA_KIT = {
  movement: 'stalker',
  close: { range: 58, moves: ['clawSwipe', 'clawSwipe', 'pawSlam'] },
  skills: [
    { move: 'tigerPounce', range: [80, 240], chance: 0.05, cooldown: 200 },
    { move: 'tigerRoar', range: [50, 170], chance: 0.02, cooldown: 700 },
  ],
  ultimate: { move: 'ledgeLeap', below: 0.4, every: 1500 },
  phaseTwo: {
    below: 0.5,
    pace: 1.2,
    cooldown: 0.7,
    chains: { tigerPounce: 2 },
  },
};
