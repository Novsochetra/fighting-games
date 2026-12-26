// The False Naga plays in `beats`, in turn and round again (sim/brains/enemy/boss-beats.js), not by
// chance, so that everyone sees it rest within two moves, and its drones, its leaps and its overload
// before it breaks: down to a mark of `due` it goes on at once to what belongs to it
export const FALSE_NAGA_KIT = {
  movement: 'pools',
  close: { range: 62, moves: ['falseNagaBite', 'falseNagaPeck'] },
  skills: [],
  beats: {
    calm: [
      'hotShots',
      'bladeTail',
      'droneCall',
      'bladeTail',
      'leapCall',
      'hotShots',
      'bladeTail',
      'leapCall',
      'droneCall',
    ],
    turned: ['bladeTail', 'droneCalls', 'leapCalls'],
    last: ['bladeTail', 'hotShots', 'droneCalls', 'leapCalls', 'bladeTail', 'overload'],
  },
  // shares of its health. `due`: the turn, then the end of each beat after it, the last where the
  // overload begins. `kept`: what it cannot be struck under in each beat, or a rest in it, so that the
  // later ones are seen; a beat still leaves it a `part` to lose (sim/bosses/beats.js)
  marks: {
    due: [0.6, 0.53, 0.45, 0.37, 0.3],
    kept: { beat: [0.5, 0.38, 0.33, 0.2, 0.16], rest: [0.42, 0.38, 0.24, 0.2, 0.16] },
    part: 0.07,
  },
  ultimate: { move: 'overload', below: 0.3 },
  phaseTwo: { below: 0.6, hurries: 24, opener: 'slabsGo' },
};
