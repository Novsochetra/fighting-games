// The Lion Pair, two bodies with one health: while one is stone the other fights, and below half
// health both are awake and take turns (sim/bosses/pair-director.js, which calls their moves
// together; these are the ones each picks for itself).
// The Roarer is a bulldozer: it walks at the hero and never steps back, strikes a paw or slams both
// down, roars a wave along the floor (jump it, or stand behind a pier) and pounces from afar. Below
// half health its slam wakes the fig tree's roots, and below 40% both put the hero on trial
export const SINGHA_KIT = {
  movement: 'bulldozer',
  close: { range: 48, moves: ['lionPaw', 'lionPaw', 'lionSlam'] },
  skills: [
    { move: 'lionRoar', range: [70, 400], chance: 0.03, cooldown: 420 },
    { move: 'lionPounce', range: [90, 320], chance: 0.035, cooldown: 260 },
  ],
  ultimate: { move: 'lionTrial', below: 0.4, every: 1800 },
  phaseTwo: {
    below: 0.5,
    pace: 1.3,
    cooldown: 0.8,
    swaps: { lionSlam: 'lionRoots' },
    opener: 'lionWakeRoar',
  },
};

// The Watcher paces at the edge of its pounce, and leaps up to the gateway's lintel to drop on the
// hero from there, its shadow on the floor first
export const SINGHA_MOSS_KIT = {
  movement: 'stalker',
  close: { range: 48, moves: ['lionPaw', 'lionPaw', 'lionSlam'] },
  skills: [
    { move: 'lionPerch', range: [40, 400], chance: 0.03, cooldown: 480 },
    { move: 'lionPounce', range: [80, 320], chance: 0.05, cooldown: 220 },
  ],
  ultimate: null,
  phaseTwo: { below: 0.5, pace: 1.3, cooldown: 0.8 },
};
